# /// script
# dependencies = ["numpy"]
# ///
"""Verify the selected original spin fields and full posterior paths, and index all completed raw records."""
import csv,gzip,hashlib,struct
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[1]/"output"
def path(s):return root/f"forest-policy-probe.{s}"
def rows(s):
    with path(s).open() as f:return list(csv.DictReader(f))
def validate(L,count):
    names=("equal","cavity1","cavity2","cavity4");store=path(f"paths-L{L}.bin.gz")
    N=L**3;maximum=0.;raw={}
    with gzip.open(path(f"deep-L{L}.csv.gz"),"rt") as f:
        for r in csv.DictReader(f):
            if int(r["rep"])>=32:break
            raw[int(r["rep"]),r["policy"]]=(float(r["q_m2"]),float(r["v"]))
    with gzip.open(store,"rb") as f:
        assert f.read(8)==b"FPATH01\n"
        for i in range(count):
            q0=None
            for j,policy in enumerate(names):
                side,rep,idx,n=struct.unpack("<4i",f.read(16));assert (side,rep,idx,n)==(L,i,j,N)
                bits=f.read((N+7)//8)
                if q0 is None:q0=bits
                else:assert q0==bits
                spin=np.unpackbits(np.frombuffer(bits,dtype=np.uint8),bitorder="little")[:N]
                mag=2*int(spin.sum())-N;order=np.frombuffer(f.read(4*N),dtype="<i4")
                assert np.array_equal(np.sort(order),np.arange(N)) and order[0]==0
                lj=np.frombuffer(f.read(8*(N-1)),dtype="<f8");assert np.isfinite(lj).all()
                theta=np.tanh(np.exp(lj));v=1.;h=1.
                for t in theta:h=1+t*h;v+=2*h-1
                oq,ov=raw[i,policy];assert abs(mag*mag/N-oq)<1.e-10
                maximum=max(maximum,abs(v/N-ov)/ov)
        assert f.read()==b""
    assert maximum<3.e-12
    return maximum
def main():
    out=[]
    def put(s,L,n,kind,err=""):
        q=path(s);out.append(dict(file=q.name,L=L,kind=kind,records=n,bytes=q.stat().st_size,sha256=hashlib.sha256(q.read_bytes()).hexdigest(),max_path_chi_relative_error=err))
    for r in rows("plan.csv"):
        L=int(r["L"]);put(f"leaf-L{L}.csv.gz",L,3*int(r["CFTP_sites_configurations"]),"paired leaves")
        put(f"ref-L{L}.csv.gz",L,int(r["independent_reference_CFTP"]),"independent stationary reference chains")
    for r in rows("deep-plan.csv"):
        L=int(r["L"]);n=int(r["foregrounds"]);k=min(32,n)
        put(f"deep-L{L}.csv.gz",L,4*n,"paired local policies and geometry")
        put(f"paths-L{L}.bin.gz",L,4*k,"full original spin field, ordered sites and log couplings",validate(L,k))
    with path("archive.csv").open("w") as f:
        w=csv.DictWriter(f,fieldnames=out[0].keys());w.writeheader();w.writerows(out)
    print("verified",len(out),"raw archives")
if __name__=="__main__":main()
