#!/usr/bin/env python3
"""Exact certificate checker for the 56-mass replica-star experiment.

Only the Python standard library is needed.  The accompanying JSON contains
three rational feasible laws and a rational lower-bound dual.  This script
reconstructs the model rows, not the numerical optimization that found them.
The model and inequality-theorem inputs are explained in replica-star-gap.md.
"""
from fractions import Fraction as F
from itertools import product, combinations, combinations_with_replacement, permutations
from collections import defaultdict
from functools import lru_cache
import json

T=F(1,5)
groups=defaultdict(list)
for eta in product((-1,1),repeat=6):
    a=sum(eta[j]==eta[j+1]==1 for j in (0,2,4))
    b=sum(eta[j]==eta[j+1]==-1 for j in (0,2,4))
    groups[(max(a,b),min(a,b),3-a-b)].append(eta)
keys=sorted(groups)
def H(k,t=T):
    if k<0:return -H(-k,t)
    return ((1+t)**k-(1-t)**k)/((1+t)**k+(1-t)**k)
mom={}
for mask in range(128):
    vals=[]
    for key in keys:
        total=F(0)
        for eta in groups[key]:
            v=H(sum(eta)) if mask&1 else F(1)
            for j in range(6):
                if mask&(1<<(j+1)):v*=eta[j]
            total+=v
        vals.append(total/len(groups[key]))
    mom[mask]=tuple(vals)
classes=list(dict.fromkeys(mom.values()))
mc={a:classes.index(v) for a,v in mom.items()}
zero=classes.index((F(0),)*6)
assert mc[0]==0
columns=list(combinations_with_replacement(range(6),3))
orbits=[list(set(permutations(c))) for c in columns]
@lru_cache(None)
def lift(factors):
    out=[]
    factors=list(factors)+[0]*(3-len(factors))
    for ps in orbits:
        out.append(sum(product_value(classes[f][o] for f,o in zip(factors,p)) for p in ps)/len(ps))
    return tuple(out)
def product_value(items):
    v=F(1)
    for z in items:v*=z
    return v
def term(poly,coef,*masks):
    ids=[mc[a] for a in masks]
    if zero in ids:return
    ids=tuple(sorted(c for c in ids if c))
    poly[ids]=poly.get(ids,F(0))+coef
    if not poly[ids]:del poly[ids]
def keypoly(poly):return tuple(sorted(poly.items()))
def row(poly):
    out=[F(0)]*len(columns)
    for fs,v in poly.items():
        for j,z in enumerate(lift(fs)):out[j]+=v*z
    return tuple(out)
def pair(i,j):return (1<<i)^(1<<j)
def pin(i,a,b,c,field=False):
    m,u,v=pair(i,a),pair(i,b),pair(i,c)
    x,y,z=pair(a,b),pair(a,c),pair(b,c)
    w=(1<<i)^(1<<a)^(1<<b)^(1<<c)
    p={}
    for coef,ms in [(1,(m,z)),(1,(u,y)),(1,(v,x)),(-1,(w,)),(-2,(m,u,v))]:term(p,F(coef),*ms)
    if field:
        for coef,ms in [(1,(m,w)),(-1,(m,m,z)),(1,(m,u,y)),(1,(m,v,x)),(-2,(x,y))]:term(p,T*coef,*ms)
    return p
def multiply(p,cl):
    if cl==zero:return {}
    if cl==0:return dict(p)
    return {tuple(sorted(k+(cl,))):v for k,v in p.items()}

def rows(localize=False,global_positive=False):
    saved={}
    def add(p,name):
        rr=row(p)
        if any(rr) and rr not in saved:saved[rr]=name
    for a in range(1,128):
        if a.bit_count()%2:continue
        p={};term(p,1,a);term(p,-T**((a>>1).bit_count()),0)
        add(p,'star_'+str(a))
    for a,lower,name in [(pair(0,1),(T+T**3)/(1+T**4),'square_edge'),(pair(1,3),2*T*T/(1+T**4),'square_perp')]:
        p={};term(p,1,a);term(p,-lower,0);add(p,name)
    p={};term(p,1,pair(1,3));term(p,-1,pair(1,2));add(p,'site_RP')
    gks={}
    for a in range(128):
        for b in range(a,128):
            p={};term(p,1,a^b);term(p,-1,a,b)
            if p:gks.setdefault(keypoly(p),(p,f'GKS2_{a}_{b}'))
    for p,name in gks.values():
        add(p,name)
        if localize:
            for cl in range(len(classes)):
                if cl in (0,zero):continue
                pp=multiply(p,cl);add(pp,name+'_m'+str(cl))
                pm=dict(p)
                for k,v in pp.items():pm[k]=pm.get(k,F(0))-v
                add(pm,name+'_1minus_m'+str(cl))
    if global_positive:
        nonzero=[cl for cl in range(len(classes)) if cl!=zero]
        for fs in combinations_with_replacement(nonzero,3):
            add({tuple(cl for cl in fs if cl):F(1)},'global_GKS1_'+str(fs))
    for i in range(7):
        others=[j for j in range(7) if j!=i]
        for a,b,c in combinations_with_replacement(others,3):add(pin(i,a,b,c),f'GHS_{i}_{a}_{b}_{c}')
        for a in others:
            if i!=0 and a!=0:continue
            for b,c in combinations_with_replacement(others,2):add(pin(i,a,b,c,True),f'field_{i}_{a}_{b}_{c}')
    return list(saved),list(saved.values())

def auxiliary(tau):
    total=F(0);mass={key:F(0) for key in keys}
    for key in keys:
        for eta in groups[key]:
            for center in (-1,1):
                v=product_value(1+T*center*s for s in eta)
                v*=product_value(1+tau*eta[j]*eta[k] for j,k in combinations(range(6),2))
                mass[key]+=v;total+=v
    return [mass[key]/total for key in keys]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def full_mass(case):
    p=[F(0)]*56
    seen=set()
    for col,value in case['masses']:
        j=columns.index(tuple(col))
        assert j not in seen
        seen.add(j)
        p[j]=F(value)
    assert min(p)>=0 and sum(p)==1
    return p


def equality_rows(fixed,marginal):
    eq=[tuple(F(1) for _ in columns)];rhs=[F(1)]
    if fixed=='r':
        eq.append(lift((mc[3],)));rhs.append(F(3,10))
    else:
        for j in range(5):
            eq.append(tuple(F(c.count(j),3) for c in columns))
            rhs.append(marginal[j])
    return eq,rhs


def verify_case(case,rr,names,marginal,objective):
    p=full_mass(case)
    eq,rhs=equality_rows(case['fixed'],marginal)
    assert all(dot(a,p)==b for a,b in zip(eq,rhs))
    slacks=[dot(a,p) for a in rr]
    assert min(slacks)>=0
    assert len(rr)==case['row_count']
    assert sum(v==0 for v in slacks)==case['active_row_count']
    assert min(v for v in slacks if v)>0
    value=dot(objective,p)
    assert value==F(case['objective'])
    return p,{
        'nonzero_masses':sum(v>0 for v in p),
        'constraint_rows':len(rr),
        'active_rows':sum(v==0 for v in slacks),
        'objective_exact':str(value),
        'objective_decimal_display':float(value),
    }


def product_mass(marginal):
    return [F(len(perms))*product_value(marginal[j] for j in col)
            for col,perms in zip(columns,orbits)]


def shell_probability(p,ordered):
    col=tuple(sorted(ordered));j=columns.index(col)
    return p[j]/len(orbits[j])/product_value(len(groups[keys[o]]) for o in ordered)


def main():
    from pathlib import Path
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate',default=str(Path(__file__).with_suffix('.json')))
    parser.add_argument('--report',help='Optional path for the verification summary')
    args=parser.parse_args()
    data=json.loads(Path(args.certificate).read_text())
    assert data['version']==1 and F(data['t'])==T
    assert data['orbit_keys']==[list(k) for k in keys]
    assert data['columns']==[list(c) for c in columns]
    reps=[next(a for a in mom if mc[a]==j) for j in range(len(classes))]
    assert reps==data['moment_class_representatives']
    marginal=auxiliary(F(data['auxiliary_tau']))
    assert marginal==list(map(F,data['auxiliary_marginal']))
    vals={a:dot(v,marginal) for a,v in mom.items()}
    assert vals[3]==F(data['auxiliary_r'])
    assert F(299,1000)<vals[3]<F(301,1000)
    assert vals[6]==vals[10] and vals[15]==vals[43]
    assert vals[3]>(T+T**3)/(1+T**4)
    assert vals[10]>2*T*T/(1+T**4)

    base_rows,base_names=rows(False,False)
    strong_rows,strong_names=rows(True,True)
    objective=row(pin(0,1,2,3))
    assert objective in base_rows and objective in strong_rows
    pbase,base_report=verify_case(data['base_fixed_marginal'],base_rows,base_names,marginal,objective)
    pstrong,strong_report=verify_case(data['strengthened_fixed_marginal'],strong_rows,strong_names,marginal,objective)
    pmean,mean_report=verify_case(data['strengthened_mean_r_only'],strong_rows,strong_names,marginal,objective)
    assert dot(objective,pbase)==0 and dot(objective,pmean)==0
    assert dot(objective,pstrong)<F(1,1000)
    # The objective's own ordinary GHS row is the zero lower-bound dual.

    dual=data['strengthened_fixed_marginal']['dual']
    lookup=dict(zip(strong_names,strong_rows))
    lam={name:F(v) for name,v in dual['inequality_multipliers']}
    assert len(lam)==len(dual['inequality_multipliers'])
    assert all(v>0 for v in lam.values())
    yy=list(map(F,dual['equality_multipliers']))
    eq,rhs=equality_rows('auxiliary',marginal)
    assert len(yy)==len(eq)
    lower=F(dual['lower'])
    assert lower==F(9,10000) and dot(yy,rhs)==lower
    residual=[objective[k]-sum(v*a[k] for v,a in zip(yy,eq))
              -sum(v*lookup[name][k] for name,v in lam.items()) for k in range(56)]
    assert min(residual)>F(49,1000000)
    assert min(residual)==F(dual['minimum_residual'])

    independent=product_mass(marginal)
    assert sum(independent)==1
    product_K=vals[3]*(vals[6]+2*vals[10])-vals[15]-2*vals[3]**3
    assert product_K==F(data['independent_product_K'])
    assert dot(objective,independent)==product_K>F(7,500)
    assert product_K-dot(objective,pstrong)>F(13,1000)

    violations=[(name,dot(a,pbase)) for name,a in zip(strong_names,strong_rows) if dot(a,pbase)<0]
    assert len(violations)==data['base_fixed_marginal']['strengthening_violation_count']
    example_name,example_value=data['base_fixed_marginal']['example_violated_row']
    example=dot(lookup[example_name],pbase)
    assert example==F(example_value)<-F(1,100)

    # Explicit cross-copy MTP2 failure, before central-spin heat-bath factors.
    # In each of copies 1 and 2, five fixed positive leaves give orbit 5 when
    # the sixth is +, and orbit 3 when it is -.  Copy 3 uses orbit 0.
    wpp=shell_probability(pbase,(5,5,0))
    wmm=shell_probability(pbase,(3,3,0))
    wpm=shell_probability(pbase,(5,3,0))
    wmp=shell_probability(pbase,(3,5,0))
    mtp2=wpp*wmm-wpm*wmp
    assert wmm==0 and wpm==wmp>0 and mtp2==-wpm**2<0

    # Three known-coefficient factorization rows repair both objectives.
    rr=mc[3];qo=mc[6];qp=mc[10]
    repairs=[lift(tuple(sorted(fs))) for fs in [(rr,qo),(rr,qp),(rr,rr,rr)]]
    targets=[vals[3]*vals[6],vals[3]*vals[10],vals[3]**3]
    for a,b in zip(repairs,targets):assert dot(a,independent)==b
    for k in range(56):
        assert objective[k]==repairs[0][k]+2*repairs[1][k]-2*repairs[2][k]-lift((mc[15],))[k]
    boundary_errors=[dot(a,pbase)-b for a,b in zip(repairs,targets)]
    assert boundary_errors[0]+2*boundary_errors[1]-2*boundary_errors[2]==-product_K

    report={
        'status':'PASS: exact rational feasible laws and dual certificate',
        'parameter_scope':{'t':'1/5','auxiliary_tau':data['auxiliary_tau'],'physical_marginal_enclosure':False},
        'variables':56,'moment_classes_including_zero_and_one':len(classes),
        'base_fixed_marginal':base_report,
        'strengthened_fixed_marginal':strong_report,
        'strengthened_mean_r_only':mean_report,
        'dual':{'certified_lower':str(lower),'nonzero_inequality_multipliers':len(lam),
                'minimum_residual':str(min(residual))},
        'independent_product':{'response':str(product_K),'decimal_display':float(product_K)},
        'base_strengthening_violation_count':len(violations),
        'base_global_GKS1_example':{'row':example_name,'value':str(example),'decimal_display':float(example)},
        'base_cross_copy_MTP2':{'shell_determinant':str(mtp2),'negative':True,'zero_diagonal_orbit':[0,3,3],
                              'positive_off_diagonal_orbit':[0,3,5]},
        'base_boundary_factorization_errors':list(map(str,boundary_errors)),
        'known_marginal_repair':'three objective-specific factorization equalities verified',
        'scope':'The algebra and finite inequalities are certified. The auxiliary marginal is not a claimed lattice marginal.'
    }
    result=json.dumps(report,indent=2)+'\n'
    if args.report:Path(args.report).write_text(result)
    print(result,end='')


if __name__=='__main__':main()
