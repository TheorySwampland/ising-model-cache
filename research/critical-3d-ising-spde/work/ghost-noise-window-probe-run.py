# /// script
# dependencies = ["python-flint"]
# ///
"""Freeze the actual smooth window and compute complete one-root tensors for finite free prisms."""
import argparse,csv,gzip,io,math,os,resource,subprocess,tempfile,time
from dataclasses import dataclass,asdict
from fractions import Fraction as Q
from pathlib import Path
from flint import arb,ctx
ctx.prec=160
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/"output"
def path(s):return OUT/f"ghost-noise-window-probe.{s}"
BETA=Q("0.221654626")
def ball(x):
    x=Q(x);return arb(x.numerator)/x.denominator
def checked_double(q):
    x=float(q.mid())
    if q==0:return 0.
    if not abs(ball(Q.from_float(x))-q)<abs(q)*ball(Q(1,2**51)):raise ArithmeticError("source precision")
    return x
def bb(t):
    if abs(t)>=1:return arb(0)
    return (1-1/(1-ball(t)**2)).exp()
@dataclass
class Geo:
    key:str
    wx:int;wy:int;wz:int;R:float;K:int
    mx:int=0;my:int=0;mz:int=0
    shape:str="bump";bc:str="free"
    def dims(self):return self.wx+2*self.mx,self.wy+2*self.my,self.wz+2*self.mz
def cases():
    g=[Geo(f"similar-w{w}",w,w,4*w,w/2,4) for w in (2,3,4)]
    g+= [Geo(f"distance-K{k}",4,4,2*(k+4),2.,k) for k in (2,3,6,8,12,16)]
    g+= [Geo(f"point-K{k}",3,3,k+5,1.,k) for k in (2,4,8,12,16,24)]
    g+= [Geo("halo-w2-xy",2,2,8,1.,4,1,1,0),Geo("halo-w2-full",2,2,8,1.,4,1,1,2),Geo("halo-w2-deepz",2,2,8,1.,4,1,1,6),
         Geo("halo-w3-transverse",3,3,12,1.5,4,0,1,2),Geo("halo-w3-z",3,3,12,1.5,4,0,0,4),
         Geo("tube-planes-K4",4,4,17,2.,4,0,0,0,"planes","tube"),Geo("tube-planes-K8",4,4,25,2.,8,0,0,0,"planes","tube"),
         Geo("free-planes-K4",4,4,17,2.,4,0,0,0,"planes","free"),Geo("tube-bump-w4",4,4,16,2.,4,0,0,0,"bump","tube"),
         Geo("check-2x2x3",2,2,3,1.,2,shape="planes")]
    return g
def profiles(g,exact=False):
    X,Y,Z=g.dims();R=Q(str(g.R));K=g.K
    source=[]
    for z in range(Z):
        for y in range(Y):
            for x in range(X):
                xs,ys,zs=x-g.mx,y-g.my,z-g.mz
                inside=0<=xs<g.wx and 0<=ys<g.wy and 0<=zs<g.wz
                if not inside:source.append((arb(0),arb(0),arb(0)) if exact else (0.,0.,0.));continue
                xx=(2*xs-g.wx+1)/(2*R);yy=(2*ys-g.wy+1)/(2*R);center=Q(2*zs-g.wz+1,2*R)
                if g.shape=="planes":a,b=int(center==-Q(K,2)),int(center==Q(K,2))
                else:
                    xy=bb(xx)*bb(yy);a=xy*bb(center+Q(K,2));b=xy*bb(center-Q(K,2))
                source.append((arb(a),arb(b),arb(1)) if exact else (checked_double(arb(a)),checked_double(arb(b)),1.))
    return source
def main(executable):
    groups=cases();metadata=[];srcdata=[];tensor=[]
    u=checked_double((-2*ball(BETA)).exp())
    for g in groups:
        X,Y,Z=g.dims();src=profiles(g)
        meta=dict(**asdict(g),Lx=X,Ly=Y,Lz=Z,slice_states=1<<(X*Y))
        with tempfile.TemporaryDirectory(prefix="ghost-noise-window-") as folder:
            sf=Path(folder)/"weights";sf.write_text("".join(f"{a:.17g} {b:.17g} {h:.17g}\n" for a,b,h in src))
            before=resource.getrusage(resource.RUSAGE_CHILDREN);tic=time.monotonic()
            data=subprocess.check_output([executable,str(X),str(Y),str(Z),format(u,".17g"),g.bc,str(sf)],text=True)
            after=resource.getrusage(resource.RUSAGE_CHILDREN)
        elapsed=time.monotonic()-tic;duration=after.ru_utime+after.ru_stime-before.ru_utime-before.ru_stime
        meta.update(cpu=duration,wall=elapsed);metadata.append(meta)
        for i,(a,b,h) in enumerate(src):
            srcdata.append(dict(geo=g.key,x=i%X,y=i//X%Y,z=i//(X*Y),A=a,B=b,H=h))
        lines=list(csv.DictReader(io.StringIO(data)));assert len(lines)==X*Y*Z
        for r in lines:tensor.append(dict(geo=g.key,**r))
        print(g.key,X,Y,Z,"time",round(duration,3),flush=True)
        # Publish completed geometries atomically so independent flow or verification work can start.
        for target,rr in (("geometry.csv",metadata),("profiles.csv.gz",srcdata),("tensor.csv.gz",tensor)):
            out=io.StringIO();w=csv.DictWriter(out,fieldnames=list(rr[0]),lineterminator="\n");w.writeheader();w.writerows(rr)
            content=out.getvalue().encode();dest=path(target);tmp=dest.with_name(dest.name+".tmp")
            tmp.write_bytes(gzip.compress(content,compresslevel=3,mtime=0) if target.endswith(".gz") else content);tmp.replace(dest)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--binary",default="/tmp/ghost-noise-window-probe");a=p.parse_args();main(a.binary)
