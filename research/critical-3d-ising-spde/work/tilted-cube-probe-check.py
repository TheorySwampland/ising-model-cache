# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Verify shared Gaussian read and calibration derivatives against full lattice solves."""
from pathlib import Path
from itertools import product
import csv,importlib.util,json
import numpy as np
from scipy.special import ndtr

f=Path(__file__).with_name("tilted-cube-probe.py")
spec=importlib.util.spec_from_file_location("freecube",f)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def run():
    L=4;N=L**3;k=4;I=np.array([[0,1,1],[0,1,2],[0,2,1],[0,2,2]])
    ix=np.ravel_multi_index(I.T,(L,L,L))
    coords=np.stack(np.unravel_index(range(N),(L,L,L)),axis=1)
    adj=(np.abs(coords[:,None]-coords[None,:]).sum(axis=2)==1).astype(float)
    lap=np.diag(adj.sum(axis=1))-adj
    G=m.green(L,I,k,0);cf=m.green(L,I,k,1/N)
    dense_flat=np.linalg.inv(k/L*lap+np.eye(N)/N)
    flat_err=np.max(abs((dense_flat-1)[np.ix_(ix,ix)]-cf))
    pi=np.array([.18,.23,.27,.32]);v=4.7
    spin=np.array(list(product((-1,1),repeat=4)));w=np.array([.9,.6,.3,1])
    prob=np.exp(.2*(spin[:,0]*spin[:,1]+spin[:,0]*spin[:,2]+spin[:,2]*spin[:,3]));prob/=prob.sum()
    def evaluate(V,p,derivative=False):
        q=np.zeros(N);q[ix]=p
        H=np.linalg.solve(np.eye(4)+G@(np.diag(p)-np.outer(p,p)),G)
        full=np.linalg.inv(k/L*lap+np.diag(q));J=np.eye(4)-np.ones((4,1))*p
        matrix_error=np.max(abs((full[np.ix_(ix,ix)]-1)-J@H@J.T))
        X=spin*w/np.sqrt(V);Y=X.sum(1);h0=X@H;xp=h0@p
        B=np.zeros((len(spin),N));B[:,ix]=X;D=B-Y[:,None]/N
        sigma2=(X@cf*X).sum(1);root=np.sqrt(sigma2)
        mean=((h0*X).sum(1)-Y*xp)/root;var=(h0*X).sum(1)/sigma2
        h= B@full;hf=D@full
        err_m=np.max(abs(np.sum(hf*B,axis=1)/root-mean))
        err_v=np.max(abs(np.sum(hf*D,axis=1)/sigma2-var))
        ell=(h*B).sum(1)/2;wg=prob*np.exp(ell);wg/=wg.sum()
        z=(1-mean)/np.sqrt(var);g=ndtr(z);out=wg@g
        if not derivative:return out
        phi=np.exp(-z*z/2)/np.sqrt(2*np.pi)
        gpi=(-.5*wg*(g-out))@(h[:,ix]**2)+(wg*phi/(root*np.sqrt(var)))@(h[:,ix]*hf[:,ix])
        gpi+=(.5*wg*phi*z/(sigma2*var))@(hf[:,ix]**2)
        gv=wg@(-(g-out)*ell+phi*mean/(2*np.sqrt(var)))
        return out,gv,gpi,max(err_m,err_v,matrix_error)
    _,gv,gpi,formula=evaluate(v,pi,True);e=1.e-5;direction=np.array([.43,-.61,.05,.13])
    dv=(evaluate(v*np.exp(e),pi)-evaluate(v*np.exp(-e),pi))/(2*e)
    dp=(evaluate(v,pi+e*direction)-evaluate(v,pi-e*direction))/(2*e)
    audit=dict(flat_restriction_error=flat_err,dense_conditional_error=formula,
        log_variance_derivative_error=abs(dv-gv),mass_derivative_error=abs(dp-direction@gpi))
    assert max(audit.values())<1.e-8
    m.path("check.json").write_text(json.dumps(audit,indent=2)+"\n")

if __name__=="__main__":run()
