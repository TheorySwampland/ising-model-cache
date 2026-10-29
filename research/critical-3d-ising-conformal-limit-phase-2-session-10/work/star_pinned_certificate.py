#!/usr/bin/env python3
"""Exact certificate for a 7-site central-pin Ising bootstrap obstruction.

Standard library only. Rational functions of t=tanh(beta) are verified over
[1/5,1/4] by Bernstein polynomial coefficients, never by endpoint sampling.

The constructed family satisfies the listed finite constraints and has zero
distinct-source third cumulants when the CENTER is pinned. It is NOT asserted
to extend to a Gibbs measure on Z^3. In fact, a valid GHS inequality after a
NONCENTRAL pin is violated at t=1/5 and explicitly reported below.

Run: UV_CACHE_DIR=/tmp/ising-uv uv run --no-project python \
       star_pinned_certificate.py --output star_pinned_certificate.json

No solver, floating-point arithmetic, or external data is used by this file.
"""

from fractions import Fraction as F
from math import comb

def trim(a):
 a=list(a)
 while len(a)>1 and a[-1]==0:a.pop()
 return tuple(a or [F(0)])
def add(a,b):return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def neg(a):return tuple(-x for x in a)
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 o=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):o[i+j]+=x*y
 return trim(o)
def divrem(a,b):
 a=list(trim(a));b=trim(b)
 if b==(0,):raise ZeroDivisionError
 q=[F(0)]*max(1,len(a)-len(b)+1)
 while len(a)>=len(b) and a!=[0]:
  k=len(a)-len(b);v=a[-1]/b[-1];q[k]+=v
  for i,w in enumerate(b):a[k+i]-=v*w
  a=list(trim(a))
 return trim(q),trim(a)
def gcd(a,b):
 while b!=(0,):a,b=b,divrem(a,b)[1]
 return tuple(x/a[-1] for x in a)
def exactdiv(a,b):
 q,r=divrem(a,b)
 assert r==(0,), (a,b,r)
 return q

def aspoly(x):return (F(x),)

class R:
 def __init__(self,n=0,d=1):
  n=trim(n if isinstance(n,(list,tuple)) else aspoly(n));d=trim(d if isinstance(d,(list,tuple)) else aspoly(d))
  if d==(0,):raise ZeroDivisionError
  if n==(0,):self.n,self.d=(F(0),),(F(1),);return
  g=gcd(n,d);n=exactdiv(n,g);d=exactdiv(d,g);lc=d[-1]
  self.n=tuple(x/lc for x in n);self.d=tuple(x/lc for x in d)
 def __add__(a,b):
  b=b if isinstance(b,R) else R(b)
  return R(add(mul(a.n,b.d),mul(b.n,a.d)),mul(a.d,b.d))
 __radd__=__add__
 def __neg__(a):return R(neg(a.n),a.d)
 def __sub__(a,b):return a+-toR(b)
 def __rsub__(a,b):return toR(b)+-a
 def __mul__(a,b):
  b=toR(b);return R(mul(a.n,b.n),mul(a.d,b.d))
 __rmul__=__mul__
 def __truediv__(a,b):
  b=toR(b);return R(mul(a.n,b.d),mul(a.d,b.n))
 def __rtruediv__(a,b):return toR(b)/a
 def __pow__(a,k):
  o=R(1)
  while k:
   if k&1:o=o*a
   a=a*a;k>>=1
  return o
 def __eq__(a,b):
  b=toR(b);return a.n==b.n and a.d==b.d
 def __hash__(a):return hash((a.n,a.d))
 def at(a,t):return peval(a.n,t)/peval(a.d,t)
 def __repr__(a):return 'R('+str(a.n)+','+str(a.d)+')'

def toR(a):return a if isinstance(a,R) else R(a)
def peval(a,x):
 v=F(0)
 for q in reversed(a):v=v*x+q
 return v

def bernstein(a,l,u):
 n=len(a)-1;c=[F(0)]*(n+1)
 for j,aj in enumerate(a):
  for k in range(j+1):c[k]+=aj*comb(j,k)*l**(j-k)*(u-l)**k
 return [sum(c[i]*F(comb(k,i),comb(n,i)) for i in range(k+1)) for k in range(n+1)]

def nonnegative_poly(a,l,u,depth=0):
 bs=bernstein(a,l,u)
 if min(bs)>=0:return {'depth':depth,'min_bernstein':min(bs)}
 if depth>=12:raise AssertionError(('not certified',l,u,min(bs),a))
 mid=(l+u)/2
 x=nonnegative_poly(a,l,mid,depth+1);y=nonnegative_poly(a,mid,u,depth+1)
 return {'depth':max(x['depth'],y['depth']),'min_bernstein':min(x['min_bernstein'],y['min_bernstein'])}

def certify(a,l=F(1,5),u=F(1,4)):
 a=toR(a)
 if a.n==(0,):return {'zero':True,'depth':0}
 sign=1 if peval(a.d,(l+u)/2)>0 else -1
 nd=tuple(sign*x for x in a.d);nn=tuple(sign*x for x in a.n)
 den=nonnegative_poly(nd,l,u)
 assert den['min_bernstein']>0
 num=nonnegative_poly(nn,l,u)
 return {'zero':False,'depth':max(den['depth'],num['depth']),'min_numerator_bernstein':str(num['min_bernstein']),'min_denominator_bernstein':str(den['min_bernstein']),'degree_n':len(nn)-1,'degree_d':len(nd)-1}

from itertools import product
from collections import defaultdict
import json

D=defaultdict(list)
for eta in product((-1,1),repeat=6):
 a=sum(eta[i]==eta[i+1]==1 for i in (0,2,4));b=sum(eta[i]==eta[i+1]==-1 for i in (0,2,4));c=3-a-b
 D[(max(a,b),min(a,b),c)].append(eta)
keys=sorted(D)
t=R((F(0),F(1)));r=F(3,10)
A=2*t/(1+t*t)
B=2*A/(1+A*A)
C=(1+t)**6-(1-t)**6;C=C/((1+t)**6+(1-t)**6)
p0=R(F(8,125))+t/10
D11=5*(A-2*B)/3;D12=C-2*B/3
D21=A-6*r;D22=2*r-C
R1=r-2*B/3+5*B*p0/3
R2=2*r**3-r+4*r*p0
determinant=D11*D22-D12*D21
x4=(R1*D22-D12*R2)/determinant
x5=(D11*R2-R1*D21)/determinant
x3=1-F(5,2)*p0-5*x4-x5
p=[p0,4*x4,F(3,2)*p0,x3,x4,x5]

def generate_moments():
 out={};cache={}
 for mask in range(128):
  spec=[]
  for key in keys:
   arr=D[key];su=F(0);field=0
   for eta in arr:
    prod=1
    for i in range(6):
     if mask&1<<(i+1):prod*=eta[i]
    if mask&1:
     field=abs(sum(eta));prod*=1 if sum(eta)>0 else (-1 if sum(eta)<0 else 0)
    su+=prod
   spec.append((su/len(arr),field))
  spec=tuple(spec)
  if spec not in cache:
   val=R(0)
   for xx,(co,k) in zip(p,spec):val+=xx*co*({0:R(1),2:A,4:B,6:C}[k])
   cache[spec]=val
  out[mask]=cache[spec]
 return out
m=generate_moments()
assert m[0]==1 and m[3]==r
assert m[6]==m[10]
assert m[15]==r*(m[6]+2*m[10])-2*r**3
assert m[43]==3*r*m[10]-2*r**3
checks=[]
for k,v in zip(keys,p):checks.append(('orbit_probability_'+str(k),v))
checks.append(('edge_square',R(r)-(t+t**3)/(1+t**4)))
checks.append(('perp_square',m[10]-2*t*t/(1+t**4)))
for mask in range(1,128):
 if mask.bit_count()%2==0:
  checks.append(('star_deletion_'+str(mask),m[mask]-t**((mask>>1).bit_count())))
# all GKS1 and GKS2 on full star, not merely those in initial LP
for mask in range(128):checks.append(('GKS1_'+str(mask),m[mask]))
gks_cache={}
for a in range(128):
 for b in range(a,128):
  spec=(m[a^b],m[a],m[b])
  if spec not in gks_cache:gks_cache[spec]=m[a^b]-m[a]*m[b]
  checks.append(('GKS2_'+str(a)+'_'+str(b),gks_cache[spec]))
# conditional covariances and all repeated/distinct GHS on six leaves
for i in range(1,7):
 for j in range(i,7):
  checks.append(('pincov_'+str(i)+'_'+str(j),m[(1<<i)^(1<<j)]-r*r))
  for k in range(j,7):
   ik=(1<<i)^(1<<k);jk=(1<<j)^(1<<k);ij=(1<<i)^(1<<j)
   mask=1^(1<<i)^(1<<j)^(1<<k)
   checks.append(('centralPinGHS_'+str(i)+'_'+str(j)+'_'+str(k),r*(m[ij]+m[ik]+m[jk])-m[mask]-2*r**3))
# Full configuration probabilities, exact central Gibbs specification.
from itertools import combinations
prob={}
for sig in product((-1,1),repeat=7):
 eta=sig[1:]
 a=sum(eta[i]==eta[i+1]==1 for i in (0,2,4));b=sum(eta[i]==eta[i+1]==-1 for i in (0,2,4));key=(max(a,b),min(a,b),3-a-b)
 field=sum(eta);tk={0:R(0),2:A,4:B,6:C}[abs(field)]
 if field<0:tk=-tk
 prob[sig]=p[keys.index(key)]/len(D[key])*(1+sig[0]*tk)/2

# MTP2 local squares characterize the lattice condition for a strictly positive Boolean distribution.
fkg_cache={}
for i,j in combinations(range(7),2):
 rest=[k for k in range(7) if k not in(i,j)]
 for record in product((-1,1),repeat=5):
  pp={}
  for vi,vj in product((-1,1),repeat=2):
   sig=[0]*7;sig[i]=vi;sig[j]=vj
   for k,value in zip(rest,record):sig[k]=value
   pp[vi,vj]=prob[tuple(sig)]
  spec=(pp[1,1],pp[-1,-1],pp[1,-1],pp[-1,1])
  if spec not in fkg_cache:fkg_cache[spec]=spec[0]*spec[1]-spec[2]*spec[3]
  checks.append(('MTP2_'+str(i)+'_'+str(j)+'_'+str(record),fkg_cache[spec]))

# Complete site and diagonal reflection matrices split by each fixed-plane assignment.
# Every principal minor of each block is checked, including structural zero minors.
def det(mat):
 n=len(mat)
 if n==0:return R(1)
 if n==1:return mat[0][0]
 return sum(((-1)**j)*mat[0][j]*det([row[:j]+row[j+1:] for row in mat[1:]]) for j in range(n))
minor_cache={};rp_block_count=0
for kind,plus,minus,fixed in [('axis',[1],[2],[0,3,4,5,6]),('diagonal',[1,4],[3,2],[0,5,6])]:
 configs=list(product((-1,1),repeat=len(plus)))
 for record in product((-1,1),repeat=len(fixed)):
  block=[]
  for u in configs:
   row=[]
   for v in configs:
    sig=[0]*7
    for k,value in zip(fixed,record):sig[k]=value
    for k,value in zip(plus,u):sig[k]=value
    for k,value in zip(minus,v):sig[k]=value
    row.append(prob[tuple(sig)])
   block.append(row)
  rp_block_count+=1
  assert all(block[i][j]==block[j][i] for i in range(len(block)) for j in range(len(block)))
  for k in range(1,len(block)+1):
   for indices in combinations(range(len(block)),k):
    principal=tuple(tuple(block[i][j] for j in indices) for i in indices)
    if principal not in minor_cache:minor_cache[principal]=det([list(row) for row in principal])
    checks.append(('RP_'+kind+'_'+str(record)+'_'+str(indices),minor_cache[principal]))
# Bond-reflection kernel on the retained overlap {0,e1}: eigenvalues 1/2 and r/2.
checks.append(('RP_bond',R(r)))

results={};namecounts={};identicalzero=0
for name,val in checks:
 if val not in results:
  results[val]=certify(val)
 namecounts[name.split('_')[0]]=namecounts.get(name.split('_')[0],0)+1
summary={'interval_t':['1/5','1/4'],'r':'3/10','variables':6,'orbit_keys':keys,'total_checks':len(checks),'unique_rational_checks':len(results),'exact_zero_rational_functions':sum(v['zero'] for v in results.values()),'max_subdivision_depth':max(v['depth'] for v in results.values()),'check_counts':namecounts,'max_numerator_degree':max(v.get('degree_n',0) for v in results.values()),'max_denominator_degree':max(v.get('degree_d',0) for v in results.values()),'rp_blocks':rp_block_count,'samples':{str(a):[str(v.at(a)) for v in p] for a in (F(1,5),F(1,4))}}
# Additional pin choices are not part of the certified nonnegative list.
# Record a precise violated valid constraint, rather than silently treating
# central-pin GHS as all-pin GHS.
q_leaf=m[6];h_leaf=m[30]
other_pin_budget=-h_leaf+3*q_leaf*q_leaf-2*q_leaf**3
countervalue=other_pin_budget.at(F(1,5))
assert countervalue==F(-1743153902974915879,148772147699707031250)
assert countervalue<0
summary['status']='exact central-pin hierarchy obstruction; not an infinite-volume Ising law'
summary['central_offdiagonal_covariance_certificate']=results[m[6]-r*r]
assert F(summary['central_offdiagonal_covariance_certificate']['min_numerator_bernstein'])>0
summary['other_pin_GHS_countercondition']={
 'parameter_t':'1/5',
 'pin':'e1',
 'source_sites':['-e1','e2','-e2'],
 'expression':'-h+3*q^2-2*q^3; q=E(two distinct leaves), h=E(four distinct leaves)',
 'q':str(q_leaf.at(F(1,5))),
 'h':str(h_leaf.at(F(1,5))),
 'value':str(countervalue),
 'excluded_constraint':'GHS after a noncentral plus pin'}
import argparse
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',help='Optional path for the JSON report.')
args=parser.parse_args()
report=json.dumps(summary,indent=2)+'\n'
print(report,end='')
if args.output:
 from pathlib import Path
 Path(args.output).write_text(report)

