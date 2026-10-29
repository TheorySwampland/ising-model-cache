#!/usr/bin/env python3
"""Exact physical-graph witness and quadratic collar arithmetic.

This computes two induced nearest-neighbor Z^3 ferromagnets.  The seven-site
star is interior, with all six neighbors of every interior spin present.
It does not run an LP, reuse an old checker, or test the analytic theorems.
"""

from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict
from pathlib import Path
import argparse
import json


def mul(xs):
    out=1
    for x in xs:out*=x
    return out


def add(a,b):return tuple(x+y for x,y in zip(a,b))
def distance(a,b):return sum(abs(x-y) for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))


def geometry():
    leaves=[tuple(s if j==axis else 0 for j in range(3))
            for axis in range(3) for s in (1,-1)]
    interior={(0,0,0),*leaves}
    support=interior|{add(x,e) for x in interior for e in leaves}
    corners=set(product((-1,1),repeat=3))
    larger=support|corners
    assert (len(interior),len(support),len(larger))==(7,25,33)
    for x in interior:
        assert all(add(x,e) in support for e in leaves)
    edges0=[(x,y) for x,y in combinations(sorted(support),2) if distance(x,y)==1]
    edges1=[(x,y) for x,y in combinations(sorted(larger),2) if distance(x,y)==1]
    assert (len(edges0),len(edges1))==(36,60)
    pairs=[(i,j) for i,j in combinations(range(6),2) if dot(leaves[i],leaves[j])==0]
    edge_sites=[add(leaves[i],leaves[j]) for i,j in pairs]
    assert len(pairs)==len(set(edge_sites))==12
    incidence=[[j for j,x in enumerate(edge_sites) if distance(x,v)==1] for v in sorted(corners)]
    assert all(len(js)==3 for js in incidence)
    axial=support-interior-set(edge_sites)
    assert len(axial)==6
    assert all(sum(distance(x,y)==1 for y in larger)==1 for x in axial)
    return leaves,pairs,incidence,{
        'interior_sites':7,'common_support_sites':25,'larger_volume_sites':33,
        'edges_smaller':36,'edges_larger':60,'common_boundary_sites':18,
        'added_cube_corners':8,'integrated_pendant_axial_sites':6,
        'every_interior_site_has_all_six_neighbors':True,
    }


def shell_orbits():
    groups=defaultdict(list)
    for eta in product((-1,1),repeat=6):
        a=sum(eta[i]==eta[i+1]==1 for i in (0,2,4))
        b=sum(eta[i]==eta[i+1]==-1 for i in (0,2,4))
        groups[(max(a,b),min(a,b),3-a-b)].append(eta)
    keys=sorted(groups)
    assert [len(groups[k]) for k in keys]==[8,24,12,12,6,2]
    return keys,groups


def compute(t):
    leaves,pairs,incidence,geo=geometry()
    keys,groups=shell_orbits()
    p,q=t.numerator,t.denominator
    configurations=[]
    for zeta in product((-1,1),repeat=12):
        vertex_weight=mul(q*q+p*p*sum(zeta[i]*zeta[j] for i,j in combinations(js,2))
                          for js in incidence)
        assert vertex_weight>0
        configurations.append((zeta,vertex_weight))
    small_weights=[];large_weights=[]
    for key in keys:
        eta=groups[key][0]
        center_weight=mul(q+p*x for x in eta)+mul(q-p*x for x in eta)
        smaller=center_weight*mul(q*q+p*p*eta[i]*eta[j] for i,j in pairs)
        exterior=0
        for zeta,vertex_weight in configurations:
            exterior+=vertex_weight*mul((q+p*zeta[e]*eta[i])*(q+p*zeta[e]*eta[j])
                                       for e,(i,j) in enumerate(pairs))
        larger=center_weight*exterior
        small_weights.append(len(groups[key])*smaller)
        large_weights.append(len(groups[key])*larger)
    marginals=[[F(v,sum(ws)) for v in ws] for ws in (small_weights,large_weights)]
    requested={'r':3,'q_o':6,'q_p':10,'u_A':15,'u_B':43}
    orbit_moments={name:[] for name in requested}
    for name,mask in requested.items():
        for key in keys:
            total=F(0)
            for eta in groups[key]:
                plus=mul(q+p*x for x in eta);minus=mul(q-p*x for x in eta)
                value=F(plus-minus,plus+minus) if mask&1 else F(1)
                value*=mul(eta[j] for j in range(6) if mask&(1<<(j+1)))
                total+=value
            orbit_moments[name].append(total/len(groups[key]))
    moments=[{name:sum(a*b for a,b in zip(vec,marginal)) for name,vec in orbit_moments.items()}
             for marginal in marginals]
    for m in moments:
        m['K_A']=m['r']*(m['q_o']+2*m['q_p'])-m['u_A']-2*m['r']**3
        m['K_B']=3*m['r']*m['q_p']-m['u_B']-2*m['r']**3
    delta=moments[1]['r']-moments[0]['r']
    assert delta>0
    avg={key:(moments[0][key]+moments[1][key])/2 for key in requested}
    marginal_KA=avg['r']*(avg['q_o']+2*avg['q_p'])-avg['u_A']-2*avg['r']**3
    marginal_KB=3*avg['r']*avg['q_p']-avg['u_B']-2*avg['r']**3
    lifted_KA=(moments[0]['K_A']+moments[1]['K_A'])/2
    lifted_KB=(moments[0]['K_B']+moments[1]['K_B'])/2
    dqo=moments[1]['q_o']-moments[0]['q_o']
    dqp=moments[1]['q_p']-moments[0]['q_p']
    assert lifted_KA-marginal_KA==delta*(dqo+2*dqp-6*avg['r']*delta)/4
    assert lifted_KB-marginal_KB==delta*(3*dqp-6*avg['r']*delta)/4
    v=2+2*avg['r']
    source_replica_second=( (2+2*moments[0]['r'])**2+(2+2*moments[1]['r'])**2 )/2
    assert source_replica_second-v*v==delta*delta
    replica_binder=3-4*v/source_replica_second
    marginal_binder=3-4/v
    assert replica_binder-marginal_binder==4*delta*delta/(v*(v*v+delta*delta))>0
    return {
        'geometry':geo,'t':str(t),'orbit_keys':keys,
        'shell_marginals':marginals,'star_moments':moments,
        'r_difference':delta,'pair_factorization_defect':delta*delta/4,
        'source_X':'sigma_0 + sigma_e1','source_denominator_defect':delta*delta,
        'source_replica_binder_minus_marginal_binder':replica_binder-marginal_binder,
        'lifted_K_A_minus_marginal_K_A':lifted_KA-marginal_KA,
        'lifted_K_B_minus_marginal_K_B':lifted_KB-marginal_KB,
        'decimal_display':{
            'r_smaller':float(moments[0]['r']),'r_larger':float(moments[1]['r']),
            'r_difference':float(delta),'pair_factorization_defect':float(delta*delta/4),
            'source_denominator_defect':float(delta*delta),
            'lifted_K_A_minus_marginal_K_A':float(lifted_KA-marginal_KA),
            'lifted_K_B_minus_marginal_K_B':float(lifted_KB-marginal_KB),
        },
    }


def collar_arithmetic():
    umax=F(1,16);smax=F(129,128);sqrt3_upper=F(7,4)
    assert smax*smax>1+umax*umax and sqrt3_upper**2>3
    variance_lower=1-4*umax*smax
    denominator_error_upper=4*umax*umax*smax*smax
    fourth_upper=3+8*sqrt3_upper*umax*smax**3
    assert variance_lower>F(7,10)
    assert denominator_error_upper<F(1,60)
    assert fourth_upper<4
    assert 4*smax*smax<F(17,4)
    assert F(49,100)-F(1,60)>F(9,20)
    binder_coefficient=F(4)*F(17,4)/(F(49,100)*F(9,20))
    assert binder_coefficient==F(34000,441)<80
    return {'u_upper':umax,'s_upper':smax,'one_copy_second_moment_lower':variance_lower,
            'second_moment_factorization_error_upper_at_u_max':denominator_error_upper,
            'one_copy_fourth_moment_upper':fourth_upper,
            'binder_self_factorization_coefficient':F(80),
            'checked_intermediate_coefficient':binder_coefficient}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',help='Optional JSON certificate path')
    args=parser.parse_args()
    out={'status':'PASS: exact physical-graph mixture witness and collar arithmetic',
         'physical_witness':compute(F(1,5)),
         'source_collar_arithmetic':collar_arithmetic(),
         'scope':'No critical parameter enclosure, all-scale collar estimate, or de Finetti theorem is checked by this script.'}
    report=json.dumps(out,indent=2,default=str)+'\n'
    if args.output:Path(args.output).write_text(report)
    print(report,end='')


if __name__=='__main__':main()
