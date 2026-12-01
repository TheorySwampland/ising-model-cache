# /// script
# dependencies = ["numpy"]
# ///
"""Audit actual CFTP-block and report stream starts, including small relative shifts of xoroshiro128++."""
import csv,gzip,hashlib,json
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]/"output"
def f(name):return ROOT/f"forest-policy-probe.{name}"
U=np.uint64
def mix(x):
    x=np.asarray(x,dtype=U)
    with np.errstate(over="ignore"):
        x=x+U(0x9e3779b97f4a7c15);x=(x^(x>>U(30)))*U(0xbf58476d1ce4e5b9)
        x=(x^(x>>U(27)))*U(0x94d049bb133111eb);return x^(x>>U(31))
def rot(x,r):return (x<<U(r)) | (x>>U(64-r))
def main():
    with f("plan.csv").open() as stream:plan=list(csv.DictReader(stream))
    keys=[];ncftp=0;foreground=0;reference=0
    for row in plan:
        L=int(row["L"]);block=max(2,L*L//32)
        for mode,seed in (("ref",int(row["reference_seed"])),("leaf",int(row["foreground_seed"]))):
            with gzip.open(f(f"{mode}-L{L}.csv.gz"),"rt") as z:
                if mode=="leaf":
                    data=np.loadtxt(z,skiprows=1,delimiter=",",usecols=(1,3),dtype=int).reshape((-1,3,2))
                    assert np.all(data==data[:,0:1]);data=data[:,0,:];foreground+=len(data)
                else:
                    data=np.loadtxt(z,skiprows=1,delimiter=",",usecols=(1,2),dtype=int);reference+=len(data)
            rep=data[:,0].astype(U);layers=data[:,1]//block
            assert np.all(data[:,1]==layers*block) and np.all(layers&(layers-1)==0)
            root=mix(U(seed)^mix(rep+U(0x318d61b2))^mix(U(0x159d2f17+L)))
            component=mix(root^U(0xf206a457712b8ea1))
            keys.append(mix(root^U(0x81f9021ad33e575b if mode=="leaf" else 0x3172d9f0178ced69)))
            for k in range(1,int(layers.max())+1):
                sample=component[layers>=k]
                keys.append(mix(sample^mix(U((1<<64)-k))));ncftp+=len(sample)
    supplemental_FK_keys=0
    if f("deep-plan.csv").exists():
        with f("deep-plan.csv").open() as handle:extras=list(csv.DictReader(handle))
        s0=U(int(plan[0]["foreground_seed"]))
        for row in extras:
            L,n=int(row["L"]),int(row["foregrounds"])
            master=mix(s0^mix(np.arange(n,dtype=U)+U(0x318d61b2))^mix(U(0x159d2f17+L)))
            keys.append(mix(master^U(0x4b983fc523d1ea07)));supplemental_FK_keys+=n
    keys=np.concatenate(keys);keys.sort()
    if np.any(keys[1:]==keys[:-1]):raise RuntimeError("reused independent stream key")
    a=mix(keys);b=mix(a);starts=np.sort(a);hits=[]
    for shift in range(1,9):
        y=a^b;a,b=rot(a,49)^y^(y<<U(21)),rot(y,28)
        possible=a[b==mix(a)];hits.append(int(np.isin(possible,starts).sum()))
    assert sum(hits)==0
    f("stream-audit.json").write_text(json.dumps(dict(independent_CFTP_foregrounds=foreground,ref_chains=reference,
        distinct_realized_CFTP_block_starts=ncftp,total_distinct_streams=len(keys),supplemental_conditional_FK_streams=supplemental_FK_keys,
        first_to_eighth_word_shift_collisions=hits,sha256_sorted_seed_keys=hashlib.sha256(keys.astype('<u8').tobytes()).hexdigest(),
        paired_policies_share_report_stream_by_design=True),indent=2)+"\n")
if __name__=="__main__":main()
