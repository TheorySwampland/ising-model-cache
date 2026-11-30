"""Optimal prediction from the pointwise product of four Ising replicas by integer Walsh sums."""
from fractions import Fraction
from itertools import combinations, permutations
from math import prod


def walsh(values):
    result=list(values)
    step=1
    while step<len(result):
        for i in range(0,len(result),2*step):
            for j in range(i,i+step):
                a,b=result[j],result[j+step]
                result[j],result[j+step]=a+b,a-b
        step*=2
    return result


def test(edges,marks,t=Fraction(1,5),tree=False):
    n=1+max(max(e) for e in edges)
    sites=1<<n
    masks=[(1<<a)|(1<<b) for a,b in edges]
    p,q=t.denominator+t.numerator,t.denominator-t.numerator
    weight=[p**(len(edges)-j)*q**j for j in range(len(edges)+1)]
    z=walsh([weight[sum((s&m).bit_count()==1 for m in masks)] for s in range(sites)])
    a,b,c,d=(1<<v for v in marks)
    z0=z[0]
    moment=z[a^b^c^d]*z0
    wick=z[a^b]*z[c^d]+z[a^c]*z[b^d]+z[a^d]*z[b^c]
    deficit=Fraction(wick-moment,2*z0*z0)
    signed=[z[s^a]*z[s^b]*z[s^c]*z[s^d] for s in range(sites)]
    projected=walsh(signed)
    tv=Fraction(sum(map(abs,projected)),sites*z0**4)
    one=Fraction(max(signed[1<<i] for i in range(n)),z0**4)
    best=Fraction(max(signed),z0**4)
    weights=[signed[1<<i] for i in range(n)]
    scores=[sum(weights)]*sites
    for s in range(1,sites):
        bit=s&-s
        scores[s]=scores[s^bit]-2*weights[bit.bit_length()-1]
    majority=Fraction(sum(v*((q>0)-(q<0)) for v,q in zip(projected,scores)),sites*z0**4)
    assert one<=best<=tv<=deficit
    assert abs(majority)<=tv
    if tree: assert one==tv==deficit

    # The nonnegative Hadamard insertion is checked for every observed product
    # record by evaluating its even and odd test moments before Fourier inversion.
    spectrum=[]
    for s in range(sites):
        if s.bit_count()%2:
            spectrum.append(-2*signed[s])
        else:
            pairs=(z[s^a^b]*z[s^c^d]+z[s^a^c]*z[s^b^d]+z[s^a^d]*z[s^b^c])
            spectrum.append(z[s]**2*(pairs-z[s]*z[s^a^b^c^d]))
    mass=walsh(spectrum)
    assert min(mass)>=0
    assert sum(mass)==2*deficit*sites*z0**4
    assert all(mass[s]-mass[(sites-1)^s]==-4*projected[s] for s in range(sites))
    return deficit,tv,one,best,majority


def grid(x,y,z):
    def index(i,j,k):return (i*y+j)*z+k
    edge=[]
    for i in range(x):
        for j in range(y):
            for k in range(z):
                v=index(i,j,k)
                for a,b,c in ((i+1,j,k),(i,j+1,k),(i,j,k+1)):
                    if a<x and b<y and c<z:edge.append((v,index(a,b,c)))
    return edge,index


if __name__=="__main__":
    h=((1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(-1,1,1,-1))
    assert sum(prod(h[i][p[i]] for i in range(4)) for p in permutations(range(4)))==-8
    for name,edge,marks,tree in [
        ("two forks",[(0,4),(1,4),(4,5),(5,2),(5,3)],(0,1,2,3),True),
        ("square",[(0,1),(1,2),(2,3),(3,0)],(0,1,2,3),False),
        ("tetrahedral graph",list(combinations(range(4),2)),(0,1,2,3),False)]:
        values=test(edge,marks,tree=tree)
        print(name,*(f"{float(z):.8g}" for z in values))
    for length in (2,3,4):
        e,index=grid(2,2,length)
        marks=(index(0,0,0),index(1,1,0),index(1,0,length-1),index(0,1,length-1))
        values=test(e,marks)
        print("2 x 2 x",length,*(f"{float(z):.8g}" for z in values))
