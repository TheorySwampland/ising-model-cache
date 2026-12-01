# /// script
# dependencies = ["python-flint"]
# ///
"""Certified complete second moment of a single calibrated Neumann pin in a free Ising box."""
import argparse
import csv
import gzip
import json
import math
import struct
import subprocess
from functools import cache
from pathlib import Path

from flint import arb, arb_mat, ctx, fmpq_mat
ctx.prec=160
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output'
SC='tilted-local-pin-probe'
K=128
EDGE=1<<36
READ=1<<28
BIN=1<<15
LOW=21642000
UP=22940000
BDEN=100000000
STAR=arb(221654626)/10**9
GRID=32
CASES=[((2,2,2),'flat',0),((2,2,2),'ramp',0),((2,2,3),'ramp',0),((2,2,3),'ramp',8),
       ((3,3,3),'flat',0),((3,3,3),'flat',13),((3,3,3),'ramp',0),((3,3,3),'ramp',18)]
def label(d):return 'x'.join(map(str,d))
def case_id(d,probe,x):return f'{label(d)}-{probe}-{x}'
def enclosure(a):
    if a.is_zero():return (0.,0.)
    return (math.nextafter(float(a.lower()),-math.inf),math.nextafter(float(a.upper()),math.inf))
def floorlow(a):return int(a.lower().floor().unique_fmpz())
def ceilhigh(a):return int(a.upper().ceil().unique_fmpz())
def decimalgrid(j,steps=GRID):return (arb(LOW)*steps+arb(UP-LOW)*j)/(BDEN*steps)
def rows(s):return [list(map(int,line.split(','))) for line in s.splitlines() if line]
def add_curve(a,k,v):
    a[k+'_lo'],a[k+'_hi']=enclosure(v)
def load_prior():
    with gzip.open(OUT/'ghost-thermal-probe.integer.csv.gz','rt') as f:
        return {r['box'][:-5]:r['raw'] for r in csv.DictReader(f) if r['box'].endswith('-free')}
def initial(raw,d,probe,dos):
    lines=[s.split(',') for s in raw.splitlines()]
    ids=[list(map(int,v[2:])) for v in lines if v[0]=='P'];energy=[list(map(int,v[1:])) for v in lines if v[0]=='E']
    n=math.prod(d);s=[(d[2]-1+i//(d[0]*d[1])) if probe=='ramp' else 1 for i in range(n)]
    total=sum(s);dost=rows(dos);assert sum(v[2] for v in dost)==1<<(n-1)
    coeff=[]
    for e,*v in energy:
        cutcount=v[0];sp=[cutcount-2*v[3+2*j] for j in range((len(v)-3)//2)]
        legs=[sum(weight*(cutcount if i==j else sp[ids[i][j]]) for j,weight in enumerate(s)) for i in range(n)]
        coeff.append((e,v[0],legs))
    groups={e:([0]*5) for e,_,_ in coeff}
    for e,t,count in dost:
        for k in (0,2,4):groups[e][k]+=count*t**k
    for e,z,leg in coeff:assert groups[e][0]==z and sum(v*w for v,w in zip(leg,s))==groups[e][2]
    def evaluate(beta):
        u=(-2*beta).exp();pows=[u**e for e,_,_ in coeff]
        z=sum(w*q[1] for w,q in zip(pows,coeff))
        U=[sum(w*v[2][i] for w,v in zip(pows,coeff))/(z*total) for i in range(n)]
        v=sum(weight*f for weight,f in zip(s,U))/total
        fourth=sum(w*groups[q[0]][4] for w,q in zip(pows,coeff))/(z*total**4)
        mass=[weight*f/(total*v) for weight,f in zip(s,U)]
        assert (sum(mass)-1).contains(0)
        return dict(V=v,U=U,pi=mass,fourth=fourth,D=3-fourth/v**2)
    return s,evaluate

def laplacian(d):
    n=math.prod(d);a=[[0]*n for _ in range(n)]
    for i in range(n):
        c=(i%d[0],(i//d[0])%d[1],i//(d[0]*d[1]))
        for x,l,step in zip(c,d,(1,d[0],d[0]*d[1])):
            if x+1<l:
                j=i+step;a[i][i]+=1;a[j][j]+=1;a[i][j]-=1;a[j][i]-=1
    return a
@cache
def resistance(d,x):
    a=laplacian(d);ix=[i for i in range(len(a)) if i!=x]
    b=fmpq_mat([[a[i][j] for j in ix] for i in ix]).inv()
    return arb(max(b[i,i] for i in range(len(ix))))/K
def covariance(L,mass,x):
    return arb_mat([[K*z+(mass[i]+int(i==x) if i==j else 0) for j,z in enumerate(row)]
                    for i,row in enumerate(L)]).inv()
def make_model(d,s,x,grid,original,band):
    n=len(s);L=laplacian(d);eta=resistance(d,x);cl=(1-eta)**2/2;ch=eta+1/(2-eta)
    specs=[dict(weights=None,bonds=None,bare=None) for _ in range(2)]
    intervals=list(zip(grid,grid[1:])) if band else [(grid[0],grid[0])]
    for t,(left,right) in enumerate(intervals):
        l,m,h=(original(left),original((left+right)*.5),original(right)) if band else (original(left),)*3
        if band:
            differences=[]
            for j,w in enumerate(s):
                lo=w*l['U'][j]/(sum(s)*h['V']);hi=w*h['U'][j]/(sum(s)*l['V'])
                a=m['pi'][j]-lo;b=hi-m['pi'][j]
                differences.append(((a+b+abs(a-b))/2).abs_upper())
            # Total mass is exactly one. Subtracting the midpoint of the possible products
            # in the resolvent identity pays half their oscillation.
            error=sum(differences)*(ch**2-cl**2)/2
        else:error=arb(0)
        C=covariance(L,m['pi'],x);A=sum(s)
        for up,model in enumerate(specs):
            shift=error if up else -error
            rnd=ceilhigh if up else floorlow;select=max if up else min
            weights=[max(0,rnd(READ*w*(C[j,x]+shift)/A)) for j,w in enumerate(s)]
            bonds=[max(0,rnd(EDGE*s[i]*s[j]*(C[i,j]+shift)/A**2)) for i in range(n) for j in range(i+1,n)]
            bare=rnd(EDGE*(C[x,x]+shift))
            for k,z in [('weights',weights),('bonds',bonds)]:
                model[k]=z if model[k] is None else [select(x,y) for x,y in zip(model[k],z)]
            model['bare']=bare if model['bare'] is None else select(model['bare'],bare)
    return specs
def rawmodel(native,d,model):
    inp=' '.join(map(str,model['weights']+model['bonds']))
    return subprocess.check_output([str(native),'augment',*map(str,d)],input=inp,text=True)
def sum_hist(hist,beta,V,upper):
    ctr=2/(EDGE*V);err=(2/(BIN*V))**2/2
    p=(-2*beta).exp();g=(-2/(BIN*V)).exp()
    emax=max(h[0] for h in hist);bmax=max(h[1] for h in hist)
    up=[p**k for k in range(emax+1)];down=[arb(1)]
    for b in range(bmax):down.append(down[-1]*g)
    z=z0=y=y0=arb(0)
    for e,b,count,rem,square,sqrem in hist:
        w=up[e]*down[b];z+=w*(count-ctr*rem);z0+=w*count
        y+=w*(square-ctr*sqrem);y0+=w*square
    assert z>0 and y>0
    return ((y+err*y0)/z if upper else y/(z+err*z0))/(READ**2)
def direct_small(d,s,x,original,beta):
    n=len(s);v=original(beta)['V'];mass=original(beta)['pi'];A=sum(s)
    C=covariance(laplacian(d),mass,x);edges=[(i,j) for i,row in enumerate(laplacian(d)) for j in range(i) if row[j]<0]
    wj=[(i,j,-2*C[i,j]*s[i]*s[j]/(A*A*v)) for i in range(n) for j in range(i)]
    tx=[s[i]*C[i,x]/A for i in range(n)];z=y=arb(0)
    for state in range(0,1<<n,2):
        spin=[1-2*((state>>i)&1) for i in range(n)]
        w=(-2*beta*sum(spin[i]!=spin[j] for i,j in edges)+sum(h for i,j,h in wj if spin[i]!=spin[j])).exp()
        z+=w;y+=w*sum(a*b for a,b in zip(spin,tx))**2
    return C[x,x]+y/(v*z)
def pin_case(d,probe,x,raw,dos,archive,native=None):
    s,evaluate=initial(raw,d,probe,dos);values={}
    def original(t):
        key=t.str(43)
        if key not in values:values[key]=evaluate(t)
        return values[key]
    n=len(s);result=[];curve=[]
    for run,grid in [('interval',[decimalgrid(j) for j in range(GRID+1)]),('nominal',[STAR])]:
        specs=make_model(d,s,x,grid,original,run=='interval')
        entry=archive.setdefault(run,{})
        if native:
            entry['models']=specs;entry['tables']=[rawmodel(native,d,v) for v in specs]
        else:assert specs==entry['models']
        hist=[rows(h) for h in entry['tables']]
        assert all(sum(q[2] for q in h)==1<<(n-1) for h in hist)
        lo_v=[];hi_v=[];lo_d=[];hi_d=[];lo_ratio=[];hi_ratio=[]
        for cell,(left,right) in enumerate(zip(grid,grid[1:]) if run=='interval' else [(STAR,STAR)]):
            l=original(left);h=original(right);vlo=l['V'];vhi=h['V']
            low=arb(specs[0]['bare'])/EDGE+sum_hist(hist[0],left,vhi,False)/vhi
            high=arb(specs[1]['bare'])/EDGE+sum_hist(hist[1],right,vlo,True)/vlo
            dl=3-h['fourth']/vlo**2;dh=3-l['fourth']/vhi**2
            assert dl>0 and high<1
            rl=(1-high)/dh;rh=(1-low)/dl
            lo_v.append(enclosure(low)[0]);hi_v.append(enclosure(high)[1]);lo_d.append(enclosure(dl)[0]);hi_d.append(enclosure(dh)[1])
            lo_ratio.append(enclosure(rl)[0]);hi_ratio.append(enclosure(rh)[1])
            curve.append(dict(case=case_id(d,probe,x),run=run,cell=cell,var_lo=lo_v[-1],var_hi=hi_v[-1],D_lo=lo_d[-1],D_hi=hi_d[-1]))
        row=dict(box=label(d),probe=probe,pin=x,method='full native posterior',temperature=run,cells=max(1,len(grid)-1),
                 orbits=1<<(n-1),var_lo=min(lo_v),var_hi=max(hi_v),gap_lo=math.nextafter(1-max(hi_v),-math.inf),
                 gap_hi=math.nextafter(1-min(lo_v),math.inf),D_lo=min(lo_d),D_hi=max(hi_d),
                 gap_over_D_lo=min(lo_ratio),gap_over_D_hi=max(hi_ratio),effective_resistance_over_K=enclosure(resistance(d,x))[1])
        if run=='nominal' and n<=12:
            true=direct_small(d,s,x,original,STAR);add_curve(row,'direct_arb',true)
            assert row['var_lo']<=row['direct_arb_lo']<=row['direct_arb_hi']<=row['var_hi']
        result.append(row)
    return result,curve
TRANSFER=[((3,3,3),'flat',0),((4,4,4),'flat',0),((2,2,12),'flat',0)]
TGRID=16
def transfer_input(native,d,probe,beta):
    u=(-2*beta).exp();u64=float(u)
    assert abs(arb(u64)/u-1)<arb(2)**-51
    return subprocess.check_output([str(native),'transfer',*map(str,d),probe],input=str(int.from_bytes(struct.pack('>d',u64),'big')),text=True)
def magnet_law(raw):
    lines=[r.split(',') for r in raw.splitlines()];n=len(lines)-1
    mass=[];mag=[]
    for j,(key,value) in enumerate(lines):
        assert int(key)==j
        v=float(value);assert v>=0 and math.isfinite(v)
        # All contributing spin weights are positive; a relative allowance covers every bin.
        vv=arb(v,math.ldexp(v,-40)) if v else arb(0)
        mass.append(vv);mag.append((1-arb(2)*j/n)**2)
    z=sum(mass);var=sum(t*w for t,w in zip(mag,mass))/z
    fourth=sum(t*t*w for t,w in zip(mag,mass))/z
    return mass,mag,var,fourth
def scalar_second(law,temperature,V):
    mass,mag,_,_=law;w=[p*(temperature*m/(2*V)).exp() for p,m in zip(mass,mag)]
    return sum(p*t for p,t in zip(w,mag))/(V*sum(w))
def scalar_box(d,probe,x,archive,native):
    out=[];curves=[];eta=resistance(d,x);cl=(1-eta)**2/2;ch=eta+1/(2-eta)
    bl=(1-eta)/2;bh=1/(2-eta)
    for label,grid in [('interval',[decimalgrid(j,TGRID) for j in range(TGRID+1)]),('nominal',[STAR])]:
        if native:archive[label]=[transfer_input(native,d,probe,t) for t in grid]
        assert len(archive[label])==len(grid)
        laws=[magnet_law(s) for s in archive[label]]
        records=[]
        for t,(low,high) in enumerate(zip(laws,laws[1:]) if label=='interval' else [(laws[0],laws[0])]):
            vlo,vhi=low[2],high[2];vl=arb(1)/2+bl**2*scalar_second(low,cl,vhi)
            vh=bh+bh**2*scalar_second(high,ch,vlo)
            dl=3-high[3]/vlo**2;dh=3-low[3]/vhi**2;assert dl>0
            records.append([enclosure(vl)[0],enclosure(vh)[1],enclosure(dl)[0],enclosure(dh)[1],
                            enclosure((1-vh)/dh)[0] if vh<1 else enclosure((1-vh)/dl)[0],enclosure((1-vl)/dl)[1]])
            curves.append(dict(case=case_id(d,probe,x)+'-transfer',run=label,cell=t,var_lo=records[-1][0],var_hi=records[-1][1],
                               D_lo=records[-1][2],D_hi=records[-1][3]))
        value=list(zip(*records));a,b=min(value[0]),max(value[1])
        out.append(dict(box='x'.join(map(str,d)),probe=probe,pin=x,method='whole-support scalar bounds',temperature=label,
                        cells=max(1,len(grid)-1),orbits='',var_lo=a,var_hi=b,gap_lo=math.nextafter(1-b,-math.inf),
                        gap_hi=math.nextafter(1-a,math.inf),D_lo=min(value[2]),D_hi=max(value[3]),
                        gap_over_D_lo=min(value[4]),gap_over_D_hi=max(value[5]),
                        effective_resistance_over_K=enclosure(eta)[1]))
    return out,curves

def magnet_bin_second(law,model,V,upper):
    # Complete extrema over the larger set with the same number of negative spins/cross edges.
    weights=sorted(model['weights']);bonds=sorted(model['bonds']);n=len(weights)
    def sums(a):
        values=[0]
        for x in a:values.append(values[-1]+x)
        return values
    ws=sums(weights);js=sums(bonds);num=den=arb(0)
    for k,p in enumerate(law[0]):
        lo=ws[-1]-2*(ws[-1]-ws[n-k]);hi=ws[-1]-2*ws[k]
        minimum=min(lo*lo,hi*hi) if lo*hi>0 else 0
        maximum=max(lo*lo,hi*hi)
        nc=k*(n-k);elo=js[nc];ehi=js[-1]-js[len(bonds)-nc]
        small=(-2*ehi/(EDGE*V)).exp();large=(-2*elo/(EDGE*V)).exp()
        num+=p*(maximum*large if upper else minimum*small)
        den+=p*(small if upper else large)
    return num/(READ**2*V*den)
def cut_box(d,probe,x,archive,native):
    assert probe=='flat';n=math.prod(d);s=[1]*n;out=[];curve=[]
    for name,steps in [('interval',TGRID),('nominal',0)]:
        raw=archive[name];grid=[decimalgrid(j,steps) for j in range(steps+1)] if steps else [STAR]
        mids=[(a+b)/2 for a,b in zip(grid,grid[1:])]
        if native:
            archive[name+'_legs']=[]
            for beta in grid+mids:
                q=(-2*beta).exp();u=float(q);assert abs(arb(u)/q-1)<arb(2)**-51
                val=subprocess.check_output([str(native),'legs',*map(str,d),probe],input=str(int.from_bytes(struct.pack('>d',u),'big')),text=True)
                archive[name+'_legs'].append(val)
        og={}
        for beta,text in zip(grid+mids,archive[name+'_legs'],strict=True):
            legs=[arb(float(v.split(',')[1]),2.**-37) for v in text.splitlines()]
            assert len(legs)==n and all(leg>0 for leg in legs)
            var=sum(legs)/n;og[beta.str(43)]=dict(U=legs,V=var,pi=[leg/(n*var) for leg in legs])
        laws=[magnet_law(v) for v in raw]
        for beta,law in zip(grid,laws):assert (og[beta.str(43)]['V']-law[2]).contains(0)
        models=make_model(d,s,x,grid,lambda t:og[t.str(43)],bool(steps))
        hits=[]
        for cell,(l,h) in enumerate(zip(laws,laws[1:]) if steps else [(laws[0],laws[0])]):
            vlo,vhi=l[2],h[2]
            lo=arb(models[0]['bare'])/EDGE+magnet_bin_second(l,models[0],vhi,False)
            hi=arb(models[1]['bare'])/EDGE+magnet_bin_second(h,models[1],vlo,True)
            dl=3-h[3]/vlo**2;dh=3-l[3]/vhi**2;assert dl>0 and hi<1
            hits.append([enclosure(lo)[0],enclosure(hi)[1],enclosure(dl)[0],enclosure(dh)[1],enclosure((1-hi)/dh)[0],enclosure((1-lo)/dl)[1]])
            curve.append(dict(case=case_id(d,probe,x)+'-cut',run=name,cell=cell,var_lo=hits[-1][0],var_hi=hits[-1][1],D_lo=hits[-1][2],D_hi=hits[-1][3]))
        v=list(zip(*hits));a,b=min(v[0]),max(v[1])
        out.append(dict(box=label(d),probe=probe,pin=x,method='whole-support cut bounds',temperature=name,cells=max(1,steps),
                        orbits='',var_lo=a,var_hi=b,gap_lo=math.nextafter(1-b,-math.inf),gap_hi=math.nextafter(1-a,math.inf),
                        D_lo=min(v[2]),D_hi=max(v[3]),gap_over_D_lo=min(v[4]),gap_over_D_hi=max(v[5]),
                        effective_resistance_over_K=enclosure(resistance(d,x))[1]))
    return out,curve

def crosscheck_transfer(d,data,archive):
    prior=data['prior'][label(d)];source=data['dos'][label(d)+'-flat'];weights,evaluate=initial(prior,d,'flat',source)
    n=len(weights);exact=rows(source)
    for run,grid in [('interval',[decimalgrid(j,TGRID) for j in range(TGRID+1)]),('nominal',[STAR])]:
        pts=grid+[(l+r)/2 for l,r in zip(grid,grid[1:])]
        for beta,raw in zip(pts,archive[run+'_legs'],strict=True):
            og=evaluate(beta)['U']
            for j,line in enumerate(raw.splitlines()):
                native=arb(float(line.split(',')[1]),2.**-37)
                assert native.contains(og[j])
        for beta,raw in zip(grid,archive[run],strict=True):
            u=(-2*beta).exp();power=[u**j for j in range(max(r[0] for r in exact)+1)]
            counts={}
            for e,m,num in exact:counts[m]=counts.get(m,arb(0))+2*num*power[e]
            values=magnet_law(raw)[0]
            for m,real in counts.items():
                cells={(n-m)//2,(n+m)//2}
                assert sum(values[i] for i in cells).contains(real)

def write_csv(name,rows):
    with (OUT/f'{SC}.{name}').open('w',newline='') as f:
        cols=list(dict.fromkeys(k for row in rows for k in row));w=csv.DictWriter(f,cols,lineterminator='\n');w.writeheader();w.writerows(rows)
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--native',type=Path);parser.add_argument('--replay',action='store_true')
    args=parser.parse_args();apath=OUT/f'{SC}.input.json.gz'
    config=dict(stiffness=K,prior_interval=[LOW,UP,BDEN],nominal=[221654626,10**9],edge_scale=EDGE,
                read_scale=READ,bin_scale=BIN,grid=GRID,transfer_grid=TGRID)
    if args.native:
        prior=load_prior();boxes={label(d) for d,_,_ in CASES};data={'parameters':config,'prior':{k:prior[k] for k in sorted(boxes)},'dos':{},'case':{}}
    elif args.replay:
        with gzip.open(apath,'rt') as f:data=json.load(f)
        assert data['parameters']==config
    else:parser.error('use --native <kernel> or --replay')
    summary=[];curves=[]
    for d,probe,x in CASES:
        key=case_id(d,probe,x);dk=label(d)+'-'+probe
        if args.native and dk not in data['dos']:
            data['dos'][dk]=subprocess.check_output([str(args.native.resolve()),'density',*map(str,d),probe],text=True)
        table,curve=pin_case(d,probe,x,data['prior'][label(d)],data['dos'][dk],data['case'].setdefault(key,{}),args.native.resolve() if args.native else None)
        summary+=table;curves+=curve;print(key,*[(r['var_lo'],r['var_hi']) for r in table],flush=True)
    for d,probe,x in TRANSFER:
        ar=data.setdefault("transfer",{}).setdefault(case_id(d,probe,x),{})
        table,curve=scalar_box(d,probe,x,ar,args.native.resolve() if args.native else None)
        summary+=table;curves+=curve
        tight,tc=cut_box(d,probe,x,ar,args.native.resolve() if args.native else None)
        summary+=tight;curves+=tc
        if d==(3,3,3):crosscheck_transfer(d,data,ar)
        for a,b in zip(table,tight):assert a['var_lo']<b['var_lo']<b['var_hi']<a['var_hi']
        print("full support",case_id(d,probe,x),*[(r['var_lo'],r['var_hi']) for r in tight],flush=True)
    if args.native:
        with gzip.open(apath,'wt',compresslevel=9) as f:json.dump(data,f,separators=(',',':'))
    write_csv('csv',summary);write_csv('cell.csv',curves)
if __name__=='__main__':main()
