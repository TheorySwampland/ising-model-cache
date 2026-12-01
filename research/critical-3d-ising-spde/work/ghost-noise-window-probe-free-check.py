# /// script
# dependencies = ["numpy","scipy"]
# ///
import csv,gzip,hashlib,importlib.util,struct,subprocess,sys
from pathlib import Path
import numpy as np
p=Path(__file__).with_name("ghost-noise-window-probe-free-analysis.py")
s=importlib.util.spec_from_file_location("free_summary",p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def main():
    rr=[]
    for R in (1,2,3):
        L=8*R+1;N=L**3;fname=m.ROOT/"output"/f"forest-policy-probe.paths-L{L}.bin.gz";nb=(N+7)//8
        raw=subprocess.check_output(["/tmp/ghost-noise-window-probe-free","audit",str(R),"32"])
        original=[]
        with gzip.open(fname,"rb") as f:
            assert f.read(8)==b"FPATH01\n"
            for i in range(32):
                for j in range(4):
                    dims=struct.unpack("<4i",f.read(16));assert dims==(L,i,j,N)
                    bits=f.read(nb)
                    if j==0:original.append(bits)
                    f.read(4*N+8*(N-1))
        assert b"".join(original)==raw
        rr.append(dict(R=R,L=L,original_configurations=32,matched_bytes=len(raw),
                       replay_sha256=hashlib.sha256(raw).hexdigest(),source=fname.name))
    m.save("replay.csv",rr)
    check=[]
    for symmetric in (False,True):
        a=1. if symmetric else .5;bank,roots,*_=m.load(1,"equal-" if symmetric else "")
        obs=bank[:,0];c=obs[:,4]
        vals=[obs[:,0]-(1+a*a+2*a*c),obs[:,2]-1,obs[:,3]-1,
              obs[:,5]-(1+a*c),obs[:,6]-(a+c),obs[:,7]-(1+3*a*a+(3*a+a**3)*c),
              obs[:,8]-(3*a+a**3+(1+3*a*a)*c)]
        err=max(np.max(abs(x)) for x in vals)
        assert err<1.e-10,err
        check.append(dict(ratio=a,R=1,groups=len(obs),groupwise_single_spin_moment_error=err))
    m.save("check.csv",check)
if __name__=="__main__":main()
