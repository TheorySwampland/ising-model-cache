# /// script
# dependencies = ["numpy"]
# ///
"""Contract marked transfer tensors, including all true nearest-neighbour comparison edges."""
import argparse,csv,gzip,io,itertools,math,os
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/"output"
def path(s):return OUT/f"ghost-noise-window-probe.{s}"
def read(s):
    stream=gzip.open(path(s),"rt") if s.endswith(".gz") else path(s).open()
    with stream:return list(csv.DictReader(stream))
def write(s,rows):
    if not rows:return
    target=path(s);buf=io.StringIO();w=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator="\n")
    w.writeheader();w.writerows(rows);tmp=target.with_name(target.name+".tmp")
    content=buf.getvalue().encode();tmp.write_bytes(gzip.compress(content,compresslevel=3,mtime=0) if s.endswith(".gz") else content);tmp.replace(target)
TRIP=list(itertools.combinations_with_replacement(range(3),3))
PERM=[(1 if a==c else 3 if a==b or b==c else 6) for a,b,c in TRIP]
LABELS="ABH"
NU=0.221654626
def edges(x,y,z,bc):
    ij=[];direction=[]
    for k in range(z):
        for j in range(y):
            for i in range(x):
                u=i+x*(j+y*k)
                for axis,(ok,v) in enumerate(((i+1<x or bc=="tube",((i+1)%x)+x*(j+y*k)),
                     (j+1<y or bc=="tube",i+x*(((j+1)%y)+y*k)),(k+1<z,u+x*y))):
                    if ok:ij.append((u,v));direction.append(axis)
    return np.asarray(ij).T,np.asarray(direction)
def inputs():
    geometries=read("geometry.csv");profiles=read("profiles.csv.gz");marked=read("tensor.csv.gz")
    for m in geometries:
        key=m["key"];x,y,z=(int(m[k]) for k in ("Lx","Ly","Lz"))
        select=lambda vals:sorted((q for q in vals if q["geo"]==key),key=lambda q:int(q['x'])+x*(int(q['y'])+y*int(q['z'])))
        pp=select(profiles);raw=select(marked)
        W=np.array([[float(q[k]) for k in LABELS] for q in pp]);S=W.sum(0)
        G=2*np.array([[float(q["p"+k]) for k in LABELS] for q in raw])
        H=[]
        for a,b,c in TRIP:
            names="p"+LABELS[a]+LABELS[b]+LABELS[c]
            n=np.array([float(q[names]) for q in raw])
            H.append(8*n-S[a]*S[b]*G[:,c]-S[a]*S[c]*G[:,b]-S[b]*S[c]*G[:,a])
        yield m,W,G,np.column_stack(H)
def parameters(m):
    K=int(m["K"]);e=Q(1,K**5);geo=m["key"]
    pars=[("double",Q(1,2),e)]
    if geo.startswith(("similar","point","tube","free-planes","halo","distance")):
        pars += [("double",Q(1,2),Q(0)),("double",Q(1),e),("uniform",Q(0),Q(1))]
    if geo in ("similar-w2","similar-w3","similar-w4","tube-planes-K4","free-planes-K4","point-K4","distance-K8"):
        pars+=[("double",Q(1,2),Q(1,2**n)) for n in (30,24,20,16,12,8,6,4)]
        pars+=[("double",Q(2),2*e),("double",Q(0),e),("single",Q(0),Q(0))]
    if geo=="check-2x2x3":pars+=[("double",Q(1),e),("double",Q(1,2),Q(0)),("uniform",Q(0),Q(1))]
    return list(dict.fromkeys(pars))
def slug(q):return str(q.numerator) if q.denominator==1 else f"{q.numerator}d{q.denominator}"
def coefficients(kind,ratio,epsilon):
    if kind=="uniform":return np.array([0.,0.,1.])
    return np.array([1.,float(ratio),float(epsilon)])
def physical(m,W,G,H,beta,kind,ratio,eps):
    x,y,z=(int(m[k]) for k in ('Lx','Ly','Lz'));R=float(m['R']);K=int(m['K']);geo=m['key']
    a=coefficients(kind,ratio,eps);w=W@a
    if beta==0:
        G=W.copy();mixed2=W.T@W
        H=np.column_stack([G[:,i]*mixed2[j,k]+G[:,j]*mixed2[i,k]+G[:,k]*mixed2[i,j]-2*G[:,i]*G[:,j]*G[:,k] for i,j,k in TRIP])
    g=G@a;h=H@np.array([p*a[i]*a[j]*a[k] for p,(i,j,k) in zip(PERM,TRIP)])
    V=np.dot(w,g);m4=np.dot(w,h);d=3-m4/(V*V)
    c=np.ones_like(g);pos=g>0;c[pos]=.5*(h[pos]/(V*g[pos])-1)
    positive=w>0;n=int(positive.sum());np1=int((W[:,2]>0).sum())
    pi=w*g/V
    if n==1:c[positive]=0.  # The single spin has d=2 and no comparison edge.
    if (n>1 and np.min(c[positive])<=0) or abs(pi.sum()-1)>1.e-11:raise ArithmeticError("invalid fixed-source normalization")
    ya=W[:,0]*g;yb=W[:,1]*g;pa=ya/ya.sum() if ya.sum()>0 else np.zeros_like(ya);pb=yb/yb.sum() if yb.sum()>0 else np.zeros_like(yb)
    ca=np.dot(pa,c);cb=np.dot(pb,c);delta=cb-ca if ya.sum()>0 and yb.sum()>0 else float("nan")
    ij,axis=edges(x,y,z,m['bc']);i,j=ij;q=positive[i]&positive[j];i,j,axis=i[q],j[q],axis[q]
    energy=R*R*n*pi[i]*pi[j]*(c[i]-c[j])**2/(c[i]*c[j])
    det=h[i]*g[j]-h[j]*g[i];form=R*R*n*w[i]*w[j]/V**2*det**2/((h[i]-V*g[i])*(h[j]-V*g[j]))
    if not np.allclose(energy,form,rtol=2.e-6,atol=1.e-19):raise ArithmeticError("inconsistent edge determinant formula")
    label=np.zeros(len(w),int);label[W[:,0]>0]=1;label[W[:,1]>0]=2
    eA=(label[i]==1)&(label[j]==1);eB=(label[i]==2)&(label[j]==2)
    eAB=label[i]*label[j]==2;e0=(label[i]==0)&(label[j]==0);face=((label[i]==0)^(label[j]==0))
    assert np.all(eA.astype(int)+eB+eAB+e0+face==1)
    total=energy.sum();S=W.sum(0)
    va=np.dot(W[:,0],G[:,0]);vb=np.dot(W[:,1],G[:,1]);cab=np.dot(W[:,0],G[:,1]);va4=np.dot(W[:,0],H[:,0])
    Da=3-va4/va**2;db=3-np.dot(W[:,1],H[:,TRIP.index((1,1,1))])/vb**2
    m31=np.dot(W[:,1],H[:,0]);m22=np.dot(W[:,1],H[:,TRIP.index((0,0,1))])
    mp31=(3*va*cab-m31)/(va**1.5*vb**.5);mp22=(va*vb+2*cab*cab-m22)/(va*vb)
    ratio=float(ratio);ind_d=(1+ratio**4)/(1+ratio**2)**2*Da
    ind_delta=(1-ratio**2)/(2*(1+ratio**2))*Da
    key=f"{geo}-{'b0' if beta==0 else 'bc'}-{kind}-s{slug(Q(str(ratio)))}-e{slug(eps)}"
    base=dict(case=key,geo=geo,bc=m['bc'],shape=m['shape'],R=R,K=K,epsilon=float(eps),ratio=ratio,beta=beta,Lx=x,Ly=y,Lz=z)
    result=dict(**base,N=n,N_positive_floor=np1,edges=len(i),variance=V,source_total=float(np.dot(a,S)),d=d,d_phi=Da,d_B=db,
          corrAB=cab/math.sqrt(va*vb),mixed31=mp31,mixed22=mp22,variance_over_single=V/va,
          predicted_d=ind_d,predicted_gap=ind_delta,c_strong=ca,c_weak=cb,gap=delta,
          gap_minus_prediction=delta-ind_delta,min_c=float(c[positive].min()),max_c=float(c[positive].max()),weighted_c_error=np.dot(pi,c)-(1-d/2),
          V_raw=total/(R*R),V_amp=total,V_fixed_N=total*np1/n,V_per_Binder=total/d,
          E_strong=energy[eA].sum(),E_weak=energy[eB].sum(),E_between=energy[eAB].sum(),E_interface=energy[face].sum(),E_bridge=energy[e0].sum(),
          E_x=energy[axis==0].sum(),E_y=energy[axis==1].sum(),E_z=energy[axis==2].sum(),
          R_max_dc=R*np.max(np.abs(c[i]-c[j]),initial=0.),mirror_g=abs(cab-np.dot(W[:,1],G[:,0])))
    root=[dict(**base,x=t%x,y=t//x%y,z=t//(x*y),A=W[t,0],B=W[t,1],H=W[t,2],w=w[t],g=g[t],h=h[t],c=c[t],
               pi=pi[t],pA=pa[t],pB=pb[t]) for t in range(len(w))]
    if abs(result["weighted_c_error"])>3e-11:raise ArithmeticError("root cumulant contraction")
    return result,root
def main():
    summary=[];roots=[]
    for meta,W,G,H in inputs():
        for kind,r,e in parameters(meta):
            for beta in ([NU,0.] if meta['key'] in ("similar-w2","similar-w3","similar-w4","point-K4","tube-planes-K4","check-2x2x3") else [NU]):
                result,rr=physical(meta,W,G,H,beta,kind,r,e)
                summary.append(result);roots.extend(rr)
    write("exact.csv",summary);write("roots.csv.gz",roots)
    print(len(summary),"complete magnetic laws;",len(roots),"root profiles")
if __name__=="__main__":main()
