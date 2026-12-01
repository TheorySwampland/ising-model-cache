# /// script
# dependencies = ["numpy"]
# ///
"""Summarize the directionally marked symmetric 5x5 free-section transfer without inferring unmeasured coefficients."""
import csv,gzip,importlib.util,math,sys
from pathlib import Path
import numpy as np
q=Path(__file__).with_name('ghost-noise-window-probe-analysis.py');ss=importlib.util.spec_from_file_location('ghost_window_analysis2',q)
base=importlib.util.module_from_spec(ss);sys.modules[ss.name]=base;ss.loader.exec_module(base)
def main():
    records=base.read('wide-marked.csv.gz');out=[];roots=[]
    for w in (4,5):
        rows=[r for r in records if int(r['W'])==w and r['mode']=='double'];n=w*w*4*w
        field=np.array([[float(r[c]) for c in 'ABH'] for r in rows]);X=field@np.array([1.,.5,4**-5])
        g,h=np.array([[float(r[k]) for k in ('g','h')] for r in rows]).T
        raw=[r for r in records if int(r['W'])==w and r['mode']=='A']
        ga,ha=np.array([[float(r[k]) for k in ('g','h')] for r in raw]).T;gb=ga.reshape(-1,w*w)[::-1].ravel()
        A,B,H=field.T;V=np.dot(X,g);d=3-np.dot(X,h)/V**2
        vA=np.dot(A,ga);dA=3-np.dot(A,ha)/vA**2;corr=np.dot(B,ga)/vA
        c=(h/(V*g)-1)/2;pi=X*g/V;pa=A*g;pb=B*g;pa/=pa.sum();pb/=pb.sum()
        ca=np.dot(pa,c);cb=np.dot(pb,c);ij,axis=base.edges(w,w,4*w,'free');i,j=ij;R=w/2
        val=R**2*n*pi[i]*pi[j]*(c[i]-c[j])**2/(c[i]*c[j])
        ac=A>0;bc=B>0;core=ac|bc;face=core[i]^core[j]
        out.append(dict(W=w,Lx=w,Ly=w,Lz=4*w,R=R,K=4,epsilon=4**-5,N=n,variance=V,d=d,d_phi=dA,corrAB=corr,
                       gap=cb-ca,predicted_gap=.3*dA,V_amp=val.sum(),V_raw=val.sum()/R**2,E_strong=val[ac[i]&ac[j]].sum(),E_weak=val[bc[i]&bc[j]].sum(),
                       E_interface=val[face].sum(),E_bridge=val[~core[i]&~core[j]].sum(),weighted_c_check=np.dot(pi,c)-(1-d/2)))
        if w==5:
            for k,r in enumerate(rows):
                roots.append(dict(case="similar-w5-bc-double-s1d2-e1d1024",geo="similar-w5",bc="free",shape="bump",R=R,K=4,epsilon=4**-5,ratio=.5,beta=base.NU,
                    Lx=w,Ly=w,Lz=4*w,x=r['x'],y=r['y'],z=r['z'],A=A[k],B=B[k],H=H[k],w=X[k],g=g[k],h=h[k],c=c[k],pi=pi[k],pA=pa[k],pB=pb[k]))
    ref=next(r for r in base.read('exact.csv') if r['case']=='similar-w4-bc-double-s1d2-e1d1024')
    for k in ('V_amp','variance','d_phi','d','corrAB','gap','E_interface'):assert abs(out[0][k]-float(ref[k]))<1.e-9
    base.write('wide.csv',out);base.write('wide-roots.csv.gz',roots)
    print([(v['W'],v['V_amp'],v['d_phi'],v['gap']) for v in out])
if __name__=='__main__':main()
