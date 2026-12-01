"""Direct enumeration of every marked quadruple on saved eight-site Hamiltonian paths."""
import csv,gzip,io,itertools,math,subprocess,tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]/"output"
def filename(s):return root/f"forest-policy-probe.{s}"
def main():
    configs=[]
    with gzip.open(filename("small-trace.csv.gz"),"rt") as f:
        for row in csv.reader(f):
            if row[0]=="S":rep,policy=int(row[2]),row[3]
            if row[0]=="P":path=list(map(int,row[1:]))
            if row[0]=="H":configs.append((rep,policy,path,list(map(float,row[1:]))))
    with tempfile.TemporaryDirectory(prefix="forest-policy-path-") as d:
        p=Path(d)/"chain";p.write_text("\n".join(" ".join(map(str,[2,*ids,*link])) for _,_,ids,link in configs)+"\n")
        text=subprocess.check_output(["/tmp/forest-policy-probe-deep","fixed",str(p)],text=True)
    out=[]
    for (rep,policy,ids,link),r in zip(configs,csv.DictReader(io.StringIO(text))):
        N=8;t=[0.]
        for lj in link:t.append(t[-1]-math.log(math.tanh(math.exp(lj))))
        left=[.5 if (i%2)==0 else 0. for i in ids];right=[.5 if i%2 else 0. for i in ids]
        bins=[0.]*4;d=mix=alt=0.
        for i,j,k,l in itertools.product(range(N),repeat=4):
            order=sorted([i,j,k,l]);a,b,c,e=map(t.__getitem__,order);gap=e-a
            w=2*math.exp(-gap-(c-b))/N**2;d+=w
            for m,v in enumerate((.5,1,2,4)):
                if gap<=v:bins[m]+=w
            val=w*left[i]*left[j]*right[k]*right[l];mix+=val
            colors=[left[h]>0 for h in order]
            if colors[0]!=colors[1] and colors[1]!=colors[2] and colors[2]!=colors[3]:alt+=val
        errors=[float(r["d"])-d,float(r["d22"])-mix,float(r["alt22"])-alt]
        errors.extend(float(r[k])-val for k,val in zip(("dspan05","dspan1","dspan2","dspan4"),bins))
        out.append(dict(rep=rep,policy=policy,max_quartet_discrepancy=max(map(abs,errors)),true_d22=mix,true_alternating=alt))
        assert out[-1]["max_quartet_discrepancy"]<1.e-10
    with filename("quartet-check.csv").open("w") as f:
        w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
    print("max full 8^4 marked-quartet difference",max(r["max_quartet_discrepancy"] for r in out))
if __name__=="__main__":main()
