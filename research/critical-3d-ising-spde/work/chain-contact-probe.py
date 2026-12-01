# /// script
# dependencies = ["numpy"]
# ///
"""Archive independent-group joint mask laws and pair them on identical physical sites."""
import argparse
import csv
import json
import struct
import subprocess
import tempfile
from pathlib import Path
import numpy as np

OUT=Path(__file__).resolve().parents[1]/"output"
PREFIX="chain-contact-probe"
SCENARIOS=("axial","staggered","face")
ROOTS=((0,8,3,11),(0,4,7,11),(0,3,8,11))
WINDOWS=("middle-internal","middle-all","box-internal")
LIMITS=(1,1.5,2,4,np.inf,np.inf)
SELECT=("1","1.5","2","4","any","physical")
FIELDS=("interval","forward","route","odd","integer","with_vacodd","with_vacuum",
        "attainable","forced","side1","side2","side3","side4")
JOINT=("route","odd","integer","with_vacuum")
DTYPE=np.dtype([("length","<f8"),("mask","<u2",14)])
GROUPS=64

def path(s):
    return OUT/f"{PREFIX}.{s}"

def window(scenario,name):
    exclude=set(ROOTS[scenario]) if name!="middle-all" else set()
    return [i for i in (range(12) if name=="box-internal" else range(4,8)) if i not in exclude]

def mask_table(sites):
    masks=np.arange(4096,dtype=np.uint16)
    out=np.zeros(4096,dtype=np.int32)
    for index,site in enumerate(sites):
        out+=((masks>>site)&1)<<index
    return out

def archive(file,scenario):
    with file.open("rb") as f:
        assert f.read(8)==b"CTRP1201"
        n,c=struct.unpack("<II",f.read(8))
    if c!=scenario or n%GROUPS or file.stat().st_size!=16+2*n*DTYPE.itemsize:
        raise ValueError("incomplete production binary")
    records=np.memmap(file,offset=16,mode="r",dtype=DTYPE,shape=(2,GROUPS,n//GROUPS))
    packed={"size":n,"sample":np.array(records[:,:2,:64])}
    for name in WINDOWS:
        sites=window(scenario,name);table=mask_table(sites);count=1<<len(sites)
        hist=np.zeros((2,GROUPS,len(LIMITS),len(FIELDS),count),dtype=np.uint32)
        joint=np.zeros((2,GROUPS,len(LIMITS)-1,len(JOINT),count**2),dtype=np.uint32) if name!="box-internal" else None
        for side in range(2):
            for group in range(GROUPS):
                row=records[side,group]
                raw=table[row["mask"][:,1:]]
                restricted=raw&raw[:,:1]
                for k,limit in enumerate(LIMITS):
                    selected=row["length"]<=limit
                    m=raw[selected].copy() if k==len(LIMITS)-1 else restricted[selected]
                    if k==len(LIMITS)-1:m[:,0]=count-1
                    for j in range(len(FIELDS)):
                        hist[side,group,k,j]=np.bincount(m[:,j],minlength=count)
                    if joint is not None and k<len(LIMITS)-1:
                        for index,field in enumerate(JOINT):
                            code=m[:,0]+count*raw[selected,FIELDS.index(field)]
                            joint[side,group,k,index]=np.bincount(code,minlength=count**2)
        packed[name]=hist
        if joint is not None:packed[name+"-joint"]=joint
    np.savez_compressed(path(f"{SCENARIOS[scenario]}.npz"),**packed)

def leave(h):
    full=h.sum(axis=0,dtype=np.float64)
    return np.concatenate((full[None,:],full-h),axis=0)

def population(h):
    """Disjoint-pair complement, and the first two moments of the number of common sites."""
    a,b=map(leave,h);num=a.shape[1];d=num.bit_length()-1
    t=b.copy()
    for k in range(d):
        for i in range(0,num,2<<k):
            t[:,i+(1<<k):i+(2<<k)]+=t[:,i:i+(1<<k)]
    mass=a.sum(axis=1)*b.sum(axis=1)
    hit=np.einsum("ij,ij->i",a,b.sum(axis=1)[:,None]-t[:,::-1])
    bits=(np.arange(num)[:,None]>>np.arange(d)&1).astype(float)
    v=(a@bits)*(b@bits)
    mean=v.sum(axis=1);second=mean.copy()
    for i in range(d):
        for j in range(i):
            pair=bits[:,i]*bits[:,j]
            second+=2*(a@pair)*(b@pair)
    return mass,hit,mean,second,(a@bits,b@bits)

def simultaneous(h,D):
    """Both a shared interval site and a (possibly different) shared root site in this window."""
    a,b=map(leave,h)
    size=a.shape[1];mask=D-1
    z=b.copy()
    d=size.bit_length()-1
    for k in range(d):
        t=z.reshape((z.shape[0],-1,2,1<<k));t[:,:,1,:]+=t[:,:,0,:]
    x=np.arange(size);i=x&mask;g=x//D
    total=b.sum(axis=1)[:,None]
    accepted=total-z[:,(mask^i)+D*mask]-z[:,mask+D*(mask^g)]+z[:,size-1-x]
    return np.einsum("ij,ij->i",a,accepted)

def ratio(a,b):
    return np.divide(a,b,out=np.full_like(a,np.nan),where=b>0)

def measure(row,name,x):
    row[name]=x[0]
    s=x[1:]
    row[name+"_se"]=np.sqrt((len(s)-1)*np.mean((s-s.mean())**2)) if np.all(np.isfinite(s)) else np.nan

def write(name,rows):
    with path(name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)

def summarize():
    primary=[];detailed=[];gates=[];check=[]
    for index,name in enumerate(SCENARIOS):
        data=np.load(path(name+".npz"));n=int(data["size"])
        normal=np.r_[n,np.repeat(n-n//GROUPS,GROUPS)].astype(float)**2
        for w in WINDOWS:
            arr=data[w];D=arr.shape[-1]
            for k,s in enumerate(SELECT):
                base={"case":name,"window":w,"heat_max":s}
                values={field:population(arr[:,:,k,j]) for j,field in enumerate(FIELDS)}
                mass,t,tm,ts,_=values["interval"]
                row=base.copy()
                measure(row,"P_both_short",mass/normal)
                measure(row,"P_candidate",t/normal)
                measure(row,"candidate_given_short",ratio(t,mass))
                measure(row,"candidate_count",tm/normal)
                for field in ("route","odd","integer","with_vacodd","with_vacuum","attainable","forced"):
                    measure(row,field,ratio(values[field][1],t))
                for label,lower,upper in (("source_even","odd","integer"),("vac_odd","integer","with_vacodd"),
                        ("vac_even","with_vacodd","with_vacuum"),("total_vac","integer","with_vacuum"),
                        ("sidebridge_only","attainable","with_vacuum"),("route_minus_odd","odd","route")):
                    measure(row,label,ratio(values[upper][1]-values[lower][1],t))
                primary.append(row)
                for index2,field in enumerate(FIELDS):
                    z=base|{"stage":field}
                    m,h,one,two,_=values[field]
                    measure(z,"P_hit",h/normal);measure(z,"given_candidates",ratio(h,t))
                    measure(z,"first_moment",one/normal);measure(z,"second_moment",two/normal)
                    measure(z,"PZ",ratio(one*one,two*normal))
                    key=w+"-joint"
                    if key in data and k<len(LIMITS)-1 and field in JOINT:
                        hh=simultaneous(data[key][:,:,k,JOINT.index(field)],D)
                        measure(z,"anywhere_in_window_given_candidates",ratio(hh,t))
                    else:
                        z["anywhere_in_window_given_candidates"]=z["anywhere_in_window_given_candidates_se"]=np.nan
                    detailed.append(z)
                g=base.copy()
                for u in ("with_vacuum","odd","integer"):
                    measure(g,u+"_candidate_site_mean",values[u][2]/normal)
                tails=["with_vacuum","side1","side2","side3","side4"]
                aa,bb=zip(*(values[l][4] for l in tails))
                aa=list(aa);bb=list(bb)
                A=[aa[j]-aa[j+1] for j in range(4)]+[aa[4]]
                B=[bb[j]-bb[j+1] for j in range(4)]+[bb[4]]
                for thresh in (1,2,3,4):
                    moment=sum((A[i]*B[j]).sum(axis=1) for i in range(5) for j in range(5) if i+j>=thresh)
                    measure(g,"sidebridge_ge"+str(thresh),ratio(moment,values["with_vacuum"][2]))
                gates.append(g)
                diag=base.copy()
                difference=values["forward"][1]-values["odd"][1]
                measure(diag,"forward_minus_inverse",difference/normal)
                check.append(diag)
    write("summary.csv",primary);write("stage.csv",detailed);write("bridge.csv",gates);write("check.csv",check)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=("sample","archive","summarize"));p.add_argument("--size",type=int,default=1<<20)
    p.add_argument("--case",type=int,choices=range(3));p.add_argument("--binary",type=Path,default=Path("/tmp/chain-contact-probe"))
    p.add_argument("--input",type=Path);a=p.parse_args()
    if a.mode=="summarize":summarize();return
    if a.mode=="archive":
        if a.case is None or a.input is None:p.error("archive needs --case and --input")
        archive(a.input,a.case);return
    for k in (range(3) if a.case is None else (a.case,)):
        with tempfile.TemporaryDirectory(prefix="chain-contact-") as tmp:
            f=Path(tmp)/"reports.bin"
            with f.open("wb") as dst:subprocess.run([a.binary,str(a.size),str(k),"binary"],stdout=dst,check=True)
            archive(f,k)
    if a.case is None:summarize()

if __name__=="__main__":main()
