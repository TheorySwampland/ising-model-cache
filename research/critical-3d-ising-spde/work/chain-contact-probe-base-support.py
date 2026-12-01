"""Validate the vertex-set calculation by summing positive weights over all 2^20 edge supports."""
import argparse
import csv
import gzip
import subprocess
import tempfile
from decimal import Decimal as D
from pathlib import Path

BASE=Path(__file__).resolve()
OUT=BASE.parents[1]/"output"
TAG="chain-contact-probe-base"
KINDS=("odd","integer","integer_vacuum")
CASES=("long","short")


def rows(name):
    return csv.DictReader((OUT/(TAG+"."+name+".csv")).read_text().splitlines())


def save(name,data):
    with (OUT/(TAG+"."+name+".csv")).open("w") as f:
        writer=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(data)


def run(source):
    with tempfile.TemporaryDirectory(prefix=TAG) as tmp:
        exe=Path(tmp)/"support"
        subprocess.run(["c++","-std=c++20","-O3",str(BASE.with_suffix(".cpp")),"-o",str(exe)],check=True)
        with source.open("w") as stream:
            subprocess.run([str(exe)],stdout=stream,check=True)


def compare(path):
    with gzip.open(OUT/(TAG+".roots.csv.gz"),"rt") as f:
        reference={(r["case"],r["kind"],arm,int(r["vertices"])):D(r[arm])
                for r in csv.DictReader(f) for arm in ("a","b")}
    targets={r["case"]:r for r in rows("strict") if r["kind"]=="odd"}
    audit=[];posterior=[]
    with path.open() as f:
        for r in csv.reader(f):
            if r[0]=="posterior":
                _,i,na,nb,*values=r
                case=CASES[int(i)];p_possible,p_sure,best,pz,actual,first,second,bonf,strong=map(D,values)
                for key,x in (("hit",actual),("first",first),("second",second)):
                    err=abs(x-D(targets[case][key]))
                    audit.append(dict(case=case,kind="odd",test="conditional_U_average_"+key,error=err))
                assert p_sure<=best<=actual and pz<=actual<=p_possible
                posterior.append(dict(case=case,window_mask=targets[case]["vertex_mask"],classes_a=na,classes_b=nb,
                    some_possible=p_possible,some_certain=p_sure,best_single_expectation=best,
                    conditional_paley=pz,physical_hit=actual,first=first,second=second,
                    best_bonferroni_subset=bonf,best_of_bonferroni_and_paley=strong))
            else:
                _,i,j,k,mask,z=r
                key=CASES[int(i)],KINDS[int(k)],"ab"[int(j)],int(mask)
                reference[key] -= D(z)
    for case in CASES:
        for kind in KINDS:
            error=max(abs(v) for k,v in reference.items() if k[:2]==(case,kind))
            audit.append(dict(case=case,kind=kind,test="all_single_arm_exact_vertex_masks",error=error))
    assert max(D(a["error"]) for a in audit)<D("5e-14"),audit
    save("support-check",audit);save("posterior",posterior)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--raw",type=Path);a=p.parse_args()
    if a.raw:
        compare(a.raw)
    else:
        with tempfile.TemporaryDirectory(prefix=TAG) as tmp:
            target=Path(tmp)/"one.csv";run(target);compare(target)
