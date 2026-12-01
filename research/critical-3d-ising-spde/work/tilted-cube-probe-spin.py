# /// script
# dependencies = ["numpy"]
# ///
"""Replay independent CFTP origins, archive the actual six oriented source-spin records, and check calibration."""
import argparse,csv,hashlib,os,resource,subprocess,tempfile,time
from pathlib import Path
import numpy as np

BASE=Path(__file__).resolve().parents[1]
STEM="tilted-cube-probe-spin"
OUT=Path(os.environ.get("TILTED_SPIN_OUTPUT",BASE/"output"))
PLAN={9:(32,512,4,8,64,1024,4),17:(32,512,4,8,64,1024,4),25:(32,512,4,8,64,512,4)}
LABELS=("low_x","high_x","low_y","high_y","low_z","high_z")


def side(L):
    def b(p,q):
        on=np.abs(p)<q;v=np.zeros_like(p,dtype=float);t=p[on]/q
        v[on]=np.exp(1-1/(1-t*t));return v
    coordinates=np.indices((L,L,L)).reshape(3,-1).T
    x,y,z=coordinates.T
    weights=b(4*(2*x+1)-L,L)*b(5*(2*y+1-L),2*L)*b(5*(2*z+1-L),2*L)
    return coordinates[weights>0],weights[weights>0]


def magnetic_moments(pack,w):
    bits=np.unpackbits(np.arange(256,dtype=np.uint8)[:,None],axis=1,bitorder="little")
    pad=np.pad(w,(0,(-len(w))%8)).reshape(-1,8)
    table=pad@bits.T;result=[]
    for group in pack:
        y=2*table[np.arange(len(pad)),group].sum(-1)-w.sum()
        v=y*y;result.append((y.mean(),v.mean(),(v*v).mean(),abs(y).max()))
    return np.array(result)


def stat(v):
    return float(v.mean()),float(v.std(ddof=1)/np.sqrt(len(v)))


def jk_binder(v,q):
    n=len(v);a=v.mean();b=q.mean()
    delete=3-(n*b-q)/(n-1)/((n*a-v)/(n-1))**2
    return float(3-b/a**2),float(np.sqrt((n-1)*np.mean((delete-delete.mean())**2)))


def read(tmp,key,dtype,shape):
    values=np.fromfile(tmp/key,dtype=dtype)
    return values.reshape(shape)


def symmetric_leg(L,c,g):
    orb={}
    for k,(x,y,z) in enumerate(c):
        disp=sorted((abs(2*y+1-L),abs(2*z+1-L)))
        orb.setdefault((x,*disp),[]).append(k)
    gs=g.copy()
    for ids in orb.values():gs[:,ids]=g[:,ids].mean(axis=1,keepdims=True)
    return gs


def publish(L,native,plan,available):
    cg,ct,cs,skip,eg,et,es=plan
    def cap():
        limit=max(2,int(available));resource.setrlimit(resource.RLIMIT_CPU,(limit,limit))
    with tempfile.TemporaryDirectory(prefix=STEM) as root:
        tmp=Path(root)
        c,w=side(L);n=len(c);nb=(n+7)//8
        p=subprocess.Popen([native,str(L),*(str(x) for x in plan),str(tmp)],stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE,text=True,preexec_fn=cap)
        while not (tmp/"cal.ready").exists() and p.poll() is None:time.sleep(.1)
        if (tmp/"cal.ready").exists():
            g=read(tmp,"g","<f8",(cg,n));v,q=read(tmp,"stats","<f8",(cg,2)).T
            assert np.max(abs(g@w-v))<1.e-10*v.mean()
            dest=OUT/f"{STEM}.cal-L{L}.npz";scratch=dest.with_suffix(".tmp")
            with scratch.open("wb") as f:
                np.savez_compressed(f,L=L,beta=.221654626,coords=c.astype(np.int16),w=w,cal_g=g,
                    cal_g_sym=symmetric_leg(L,c,g),cal_v=v,cal_m4=q,cal_ids=64+np.arange(cg))
            scratch.replace(dest);print("calibrated",L,dest.name,flush=True)
        stdout,stderr=p.communicate()
        if p.returncode:raise RuntimeError((p.returncode,stdout,stderr))
        cpu=float(stdout.strip())
        cp=read(tmp,"calpack","u1",(cg,ct,6,nb))
        ep=read(tmp,"evalpack","u1",(eg,et,6,nb))
        g=read(tmp,"g","<f8",(cg,n));raw=read(tmp,"stats","<f8",(cg,2));v,q=raw.T
        gf=read(tmp,"full","<f8",(cg,L,L,L))
        re=read(tmp,"pairs","<u4",(cg,n*(n+1)//2))
        i,j=np.triu_indices(n);gp=re[:,j*(j+1)//2+i].copy()
        gd=6*(ct//skip)
        mm=np.zeros((n,n));mm[i,j]=gp.mean(axis=0)/gd;mm[j,i]=mm[i,j]
        assert np.all(gp[:,i==j]==gd) and np.min(g)>0 and np.max(abs(g@w-v))<1.e-10*v.mean()
        selected_gf=gf[:,c[:,0],c[:,1],c[:,2]]
        # The sparse whole-grid FK leg and the sparse two-point bank must agree group by group.
        gi=np.empty((n,n));contract=[]
        for matrix in gp:
            gi[i,j]=matrix/gd;gi[j,i]=gi[i,j];contract.append(gi@w)
        assert np.max(abs(selected_gf-np.array(contract)))<5.e-11*w.sum()
        if n%8:
            assert not np.any(ep[...,-1]>>(n%8)) and not np.any(cp[...,-1]>>(n%8))
        gs=symmetric_leg(L,c,g)
        cal_raw=magnetic_moments(cp,w);eval_raw=magnetic_moments(ep,w)
        scratch=OUT/f"{STEM}.L{L}.tmp";destination=OUT/f"{STEM}.L{L}.npz"
        old=read(tmp,"depth","<i4",(cg+eg,))
        with scratch.open("wb") as f:
            np.savez_compressed(f,L=L,beta=.221654626,coords=c.astype(np.int16),w=w,orientations=LABELS,
                packed=ep,cal_packed=cp,eval_ids=np.arange(eg),cal_ids=64+np.arange(cg),eval_cftp_depth=old[cg:],cal_cftp_depth=old[:cg],
                cal_g=g,cal_g_sym=gs,cal_g_full=gf,cal_v=v,cal_m4=q,cal_G_counts=gp,cal_G_denominator=gd,cal_G=mm,
                cal_raw_moments=cal_raw,eval_raw_moments=eval_raw,cal_stride=cs,eval_stride=es,cal_fk_skip=skip,
                raw_moment_columns=("mean_X","mean_X2","mean_X4","max_absolute_X"),native_cpu_seconds=cpu)
        scratch.replace(destination)
        d,derr=jk_binder(v,q);er,erse=jk_binder(eval_raw[:,1],eval_raw[:,2])
        return dict(L=L,support=n,cal_groups=cg,cal_ticks=ct,cal_stride=cs,cal_fk_skip=skip,
            eval_groups=eg,eval_ticks=et,eval_stride=es,eval_configurations=eg*et,eval_face_records=6*eg*et,
            cpu_seconds=cpu,raw_V=stat(v)[0],raw_V_se=stat(v)[1],raw_M4=stat(q)[0],raw_M4_se=stat(q)[1],
            FK_D=d,FK_D_se=derr,eval_raw_V=stat(eval_raw[:,1])[0],eval_raw_V_se=stat(eval_raw[:,1])[1],
            eval_raw_D=er,eval_raw_D_se=erse,file=destination.name,sha256=hashlib.sha256(destination.read_bytes()).hexdigest())


def main():
    p=argparse.ArgumentParser();p.add_argument("L",nargs="*",type=int);p.add_argument("--exe",type=Path)
    p.add_argument("--diagnose",action="store_true");args=p.parse_args()
    if args.diagnose:
        rows=[]
        for L in args.L or PLAN:
            with np.load(OUT/f"{STEM}.L{L}.npz") as bank:
                w=bank["w"];V=bank["cal_v"].mean();packed=bank["packed"]
                bits=np.unpackbits(np.arange(256,dtype=np.uint8)[:,None],axis=1,bitorder="little")
                table=np.pad(w,(0,(-len(w))%8)).reshape(-1,8)@bits.T
                series={key:[] for key in ("squared_Y","Hubbard_weight","absolute_Y_gt_2")}
                for group in packed:
                    y=(2*table[np.arange(len(table)),group].sum(-1)-w.sum())/np.sqrt(V);z=y*y
                    for key,v in zip(series,(z,np.exp(z/2),z>4)):series[key].append(v.mean(axis=1))
                for key,v in series.items():
                    x=np.stack(v);mean=x.mean();gm=x.mean(axis=1);se=gm.std(ddof=1)/np.sqrt(len(x));sd=x.std(ddof=1)
                    lag=np.mean((x[:,1:]-mean)*(x[:,:-1]-mean))/sd**2
                    rows.append(dict(L=L,observable=key,physical_times=x.size,independent_origins=len(x),
                        mean=mean,group_se_given_calibration=se,lag_one=lag,group_ESS_in_time_units=(sd/se)**2))
        dest=OUT/(STEM+".diagnostic.csv");tmp=dest.with_suffix(".tmp")
        with tmp.open("w") as h:
            wr=csv.DictWriter(h,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)
        tmp.replace(dest)
        return
    with tempfile.TemporaryDirectory(prefix=STEM) as t:
        native=args.exe or Path(t)/"spin"
        if not args.exe:
            subprocess.run(["c++","-std=c++17","-O3","-Wno-return-type",str(Path(__file__).with_suffix(".cpp")),"-o",str(native)],check=True)
        ledger=OUT/(STEM+".index.csv")
        runs=list(csv.DictReader(ledger.open())) if ledger.exists() else []
        for L in (args.L or PLAN):
            if any(int(r["L"])==L for r in runs):continue
            used=sum(float(r["cpu_seconds"]) for r in runs);r=publish(L,native,PLAN[L],238-used);runs.append(r)
            tmp=ledger.with_name(ledger.name+".tmp")
            with tmp.open("w") as s:
                wr=csv.DictWriter(s,fieldnames=r);wr.writeheader();wr.writerows(runs)
            tmp.replace(ledger);print("sealed",L,r["file"],r["cpu_seconds"],flush=True)
if __name__=="__main__":
    main()
