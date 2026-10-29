#!/usr/bin/env python3
"""Exploratory six-orbit LP with rational-vector reflection cuts.

Requires scipy. This solver is for discovery only. A floating-point result
is not a certified bound; use star_pinned_certificate.py for the exact final
feasible family and its explicitly recorded omitted constraint.

Example: UV_CACHE_DIR=/tmp/ising-uv uv run --no-project --with scipy python \
  star_pinned_lp.py --t 1/5 --r 3/10 --objective combined

The LP fixes the nearest-neighbor moment r to make central-pin GHS linear.
That fixation is an exploration parameter, not a bound on the actual Ising
correlation. All-pin and pin-edge-deletion GHS are not imposed here.
"""

from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import numpy as np
from scipy.optimize import linprog

D=defaultdict(list)
for eta in product((-1,1),repeat=6):
 a=sum(eta[i]==eta[i+1]==1 for i in (0,2,4)); b=sum(eta[i]==eta[i+1]==-1 for i in (0,2,4)); c=3-a-b
 D[(max(a,b),min(a,b),c)].append(eta)
keys=sorted(D)

def tanh(k,t):
 if k<0:return -tanh(-k,t)
 return ((1+t)**k-(1-t)**k)/((1+t)**k+(1-t)**k)

def moments(t):
 m={}
 for mask in range(128):
  co=[]
  for key in keys:
   su=F(0)
   for eta in D[key]:
    x=F(1)
    for i in range(6):
     if mask & 1<<(i+1):x*=eta[i]
    if mask&1:x*=tanh(sum(eta),t)
    su+=x
   co.append(su/len(D[key]))
  m[mask]=co
 return m

def minus(a,b):return [x-y for x,y in zip(a,b)]
def sumv(*vs):return [sum(v[i] for v in vs) for i in range(6)]
def mul(a,c):return [x*c for x in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))

def solve(t,r,which=0):
 m=moments(t)
 row=[];rhs=[];names=[]
 # lower bounds from ferromagnetic edge deletion to the 6-leaf star
 for mask in range(1,128):
  if mask.bit_count()%2:continue
  n=(mask>>1).bit_count()
  row.append(m[mask]);rhs.append(t**n);names.append('GKSstar'+str(mask))
 # exact square deletion lower bound for each perpendicular shell pair
 gp=6; go=2|4
 L2=2*t*t/(1+t**4)
 row.append(m[2|8]);rhs.append(L2);names.append('GKSsquareperp')
 # edge GKS2 uses fixed nearest-neighbor r, hence stays linear
 for i in range(1,7):
  edge=1|(1<<i)
  for b in range(128):
   row.append(minus(m[edge^b],mul(m[b],r)));rhs.append(F(0));names.append("EdgeGKS2_"+str(edge)+"_"+str(b))
 # conditional covariance and GHS
 for mask in (2|4,2|8):
  row.append(m[mask]);rhs.append(r*r);names.append('PinCov'+str(mask))
 ta=sumv(mul(m[2|4],r),mul(m[2|8],2*r),mul(m[1|2|4|8],-1))
 tb=sumv(mul(m[2|8],3*r),mul(m[1|2|8|32],-1))
 for typ,tv in enumerate((ta,tb)):
  row.append(tv);rhs.append(2*r**3);names.append('PinGHS'+str(typ))
 obj=(ta,tb)[which]
 eq=[m[0],m[1|2]];beq=[F(1),r]
 res=linprog(np.array(obj,float),A_ub=-np.array(row,float),b_ub=-np.array(rhs,float),A_eq=np.array(eq,float),b_eq=np.array(beq,float),bounds=[(0,None)]*6,method='highs')
 if not res.success:return None,res.message
 p=res.x
 # check complete pair GKS for candidate moments
 vals={mask:float(dot(co,p)) for mask,co in m.items()}
 bad=[]
 for a in range(128):
  for b in range(a,128):
   gap=vals[a^b]-vals[a]*vals[b]
   if gap<-1e-8:bad.append((gap,a,b))
 return res,(m,row,rhs,names,eq,beq,obj)


from itertools import combinations
import json,contextlib,io

def config_coefs(t,s):
 eta=s[1:]
 a=sum(eta[i]==eta[i+1]==1 for i in (0,2,4));b=sum(eta[i]==eta[i+1]==-1 for i in (0,2,4));key=(max(a,b),min(a,b),3-a-b)
 co=[F(0)]*6
 co[keys.index(key)]=(1+s[0]*tanh(sum(eta),t))/2/len(D[key])
 return co

def rp_matrices(t):
 mats=[];names=[]
 for kind,plus,minus,fixed in [('axis',[1],[2],[0,3,4,5,6]),('diag',[1,4],[3,2],[0,5,6])]:
  vals=list(product((-1,1),repeat=len(plus)))
  for record in product((-1,1),repeat=len(fixed)):
   mat=[]
   for a in vals:
    row=[]
    for b in vals:
     s=[0]*7
     for i,si in zip(fixed,record):s[i]=si
     for i,si in zip(plus,a):s[i]=si
     for i,si in zip(minus,b):s[i]=si
     row.append(config_coefs(t,s))
    mat.append(row)
   mats.append(mat);names.append(kind+str(record))
 return mats,names

def run(t,r,maxiter=50,which=0,verbose=True):
 with contextlib.redirect_stdout(io.StringIO()):initial,info=solve(t,r,min(which,1))
 if initial is None:return {'status':'base_infeasible','t':str(t),'r':str(r)}
 m,row,rhs,names,eq,beq,obj=info
 offset=2*r**3
 if which==2:
  ta=sumv(mul(m[6],r),mul(m[10],2*r),mul(m[15],-1))
  tb=sumv(mul(m[10],3*r),mul(m[43],-1))
  obj=sumv(mul(ta,3),mul(tb,2));offset=10*r**3
 mats,mnames=rp_matrices(t)
 mn=[np.array(x,float) for x in mats]
 history=[]
 for step in range(maxiter):
  res=linprog(np.array(obj,float),A_ub=-np.array(row,float),b_ub=-np.array(rhs,float),A_eq=np.array(eq,float),b_eq=np.array(beq,float),bounds=[(0,None)]*6,method='highs')
  if not res.success:
   return {'status':'cut_infeasible','t':str(t),'r':str(r),'steps':step,'cuts':history}
  worst=0.;added=0
  for mat,M,name in zip(mats,mn,mnames):
   ev,ve=np.linalg.eigh(M@res.x)
   for value,v in zip(ev,ve.T):
    worst=min(worst,value)
    if value < -1e-9:
     vf=[F(float(x)).limit_denominator(100000) for x in v]
     c=[sum(vf[a]*mat[a][b][k]*vf[b] for a in range(len(vf)) for b in range(len(vf))) for k in range(6)]
     row.append(c);rhs.append(F(0));names.append('RP_'+name)
     history.append({'name':name,'vector':list(map(str,vf))});added+=1
  if added==0:
   vals={a:float(dot(co,res.x)) for a,co in m.items()}
   gks=min(vals[a^b]-vals[a]*vals[b] for a in range(128) for b in range(a,128))
   output={'status':'converged','t':str(t),'r':str(r),'which':which,'min_pin_budget':res.fun-float(offset),'worst_eig':worst,'steps':step,'numcuts':len(history),'gks2_gap':gks,'p':list(res.x),'cuts':history}
   return output,(res,(m,row,rhs,names,eq,beq,obj))
 return {'status':'maxiter','t':str(t),'r':str(r),'last_min_pin_budget':res.fun-float(offset),'worst_eig':worst}



if __name__ == '__main__':
 import argparse
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--t',default='1/5',help='Rational tanh(beta).')
 parser.add_argument('--r',default='3/10',help='Rational fixed nearest-neighbor moment.')
 parser.add_argument('--objective',choices=['type-a','type-b','combined'],default='combined')
 parser.add_argument('--max-iterations',type=int,default=50)
 args=parser.parse_args()
 result=run(F(args.t),F(args.r),args.max_iterations,{'type-a':0,'type-b':1,'combined':2}[args.objective])
 report=result[0] if isinstance(result,tuple) else result
 report['arithmetic']='floating-point exploratory LP; not a certificate'
 report['omitted']='noncentral-pin GHS and GHS after deleting a pin edge'
 print(json.dumps(report,indent=2))
