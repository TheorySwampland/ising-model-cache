# /// script
# dependencies = ["numpy","python-flint"]
# ///
"""Resolve the next square cross-section using its exact D4/flip orbit compression."""
import csv,gzip,importlib.util,io,resource,subprocess,sys,tempfile,time
from pathlib import Path
import numpy as np
def mod(key):
    p=Path(__file__).with_name("ghost-noise-window-probe-"+key+".py");s=importlib.util.spec_from_file_location("gnw_"+key,p)
    u=importlib.util.module_from_spec(s);sys.modules[s.name]=u;s.loader.exec_module(u);return u
base=mod("run");ana=mod("analysis")
def solve(W,field):
    g=base.Geo(f"similar-w{W}",W,W,4*W,W/2.,4);profile=np.asarray(base.profiles(g));weights=profile@field
    with tempfile.TemporaryDirectory(prefix="ghost-noise-window-wide-") as d:
        ip=Path(d)/"profile";ip.write_text("\n".join(format(a,".17g") for a in weights)+"\n")
        before=resource.getrusage(resource.RUSAGE_CHILDREN);tic=time.monotonic()
        raw=subprocess.check_output(["/tmp/ghost-noise-window-probe-wide",str(W),str(g.wz),format(base.checked_double((-2*base.ball(base.BETA)).exp()),".17g"),str(ip)],text=True)
        after=resource.getrusage(resource.RUSAGE_CHILDREN);elapsed=time.monotonic()-tic
    vals=sorted(csv.DictReader(io.StringIO(raw)),key=lambda r:int(r["x"])+W*(int(r["y"])+W*int(r["z"])))
    a=np.array([[float(r['g']),float(r['h'])] for r in vals])
    return g,profile,a,after.ru_utime+after.ru_stime-before.ru_utime-before.ru_stime,elapsed
def main():
    ref=[v for v in ana.inputs() if v[0]["key"]=="similar-w4"][0];cost=[];out=[]
    for W in (4,5):
        for name,source in [("double",(1.,.5,4.**-5)),("A",(1.,0.,0.))]:
            g,w,m,c,t=solve(W,source);err1=err3=""
            if W==4:
                _,_,G,H=ref;cubic=np.array([p*source[i]*source[j]*source[k] for p,(i,j,k) in zip(ana.PERM,ana.TRIP)])
                err1=np.max(abs(m[:,0]-G@source));err3=np.max(abs(m[:,1]-H@cubic))
                assert err1<1.e-10 and err3<1.e-8
            cost.append(dict(W=W,z=g.wz,mode=name,states=1<<(W*W),cpu=c,wall=t,g_crosscheck=err1,h_crosscheck=err3))
            for i,row in enumerate(m):out.append(dict(W=W,mode=name,x=i%W,y=i//W%W,z=i//(W*W),A=w[i,0],B=w[i,1],H=w[i,2],g=row[0],h=row[1]))
            ana.write("wide-timing.csv",cost);ana.write("wide-marked.csv.gz",out)
            print(W,name,"seconds",round(c,2),"check",err1,err3,flush=True)
if __name__=="__main__":main()
