# /// script
# dependencies = ["numpy>=2,<3", "scipy>=1.12,<2"]
# ///
"""Measure random and spatial field rectangles by Walsh transforms on small Ising boxes."""

import argparse
from itertools import product
import math
import os
from pathlib import Path
import runpy

for key in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from scipy.special import ndtri, roots_hermitenorm
from scipy.stats import qmc


HERE = Path(__file__).resolve().parent
OLD = runpy.run_path(str(HERE/"quenched-probe.py"))
NOISE = runpy.run_path(str(HERE/"annealed-probe.py"))["noise_operator"]
SHAPES = ((2, 2, 2), (2, 2, 3))
NAMES = ("N", "J_iid", "J_space", "J_balanced", "iid/N", "space/N", "balanced/N",
         "single_nonlinearity/N", "two_sites/N", "three_sites/N", "four_or_more_sites/N")


def walsh(terms):
    f = np.array(terms, dtype=float, copy=True, ndmin=2)
    n = f.shape[1].bit_length()-1
    for i in range(n):
        pairs = f.reshape(len(f), -1, 2, 1 << i)
        plus = (pairs[:, :, 1, :] + pairs[:, :, 0, :])/2
        minus = (pairs[:, :, 1, :] - pairs[:, :, 0, :])/2
        pairs[:, :, 0, :] = plus
        pairs[:, :, 1, :] = minus
    return f


class Box:
    def __init__(self, shape, beta):
        self.p = OLD["Probe"](shape, beta)
        self.mu = np.exp(self.p.log_mu)
        self.y = self.p.X @ self.p.u
        self.masks = np.arange(len(self.mu))
        self.degree = np.array([m.bit_count() for m in range(len(self.mu))])
        sites = list(product(*(range(k) for k in shape)))
        self.left = sum(1 << i for i, x in enumerate(sites) if x[0] == 0)
        self.right = len(self.mu)-1-self.left
        self.cross = ((self.masks & self.left) != 0) & ((self.masks & self.right) != 0)
        self.odd_right = self.degree[self.masks & self.right] % 2 != 0
        count = self.p.n
        balanced = math.comb(count, count//2)
        self.balanced_odd = np.array([
            sum(math.comb(k, j)*math.comb(count-k, count//2-j)
                for j in range(1,min(k,count//2)+1,2) if count//2-j <= count-k) / balanced
            for k in range(count+1)])
        self.popcount = np.eye(count+1)[self.degree]

    def endpoint_means(self, c, d, t=1.):
        # Along each site the two physical fields differ by a signed increment
        # around a common midpoint; binary noise computes every choice at once.
        logits = (math.sqrt(t)*c) @ self.p.X.T + self.p.log_mu
        prior = np.exp(logits-logits.max(axis=1, keepdims=True))
        sw = np.tanh(d*np.sqrt(t*self.p.w))
        return NOISE(prior*self.y, sw)/NOISE(prior, sw)

    def sign(self, t=1.):
        f = self.endpoint_means(np.zeros((1,self.p.n)),np.ones((1,self.p.n)),t)[0]
        squares = walsh(f)[0]**2
        A = squares @ self.popcount
        n = self.p.n
        balanced_miss = np.array([math.comb(n-k,n//2)/math.comb(n,n//2) if k<=n//2 else 0
                                  for k in range(n+1)])
        J = np.sum((1.-2.**(1.-np.arange(2,n+1)))*A[2:])
        cut = squares @ self.cross
        balanced = (1-2*balanced_miss[2:]) @ A[2:]
        return f, A, np.array([J,cut,balanced])

    def gaussian_block(self, repeat, power):
        n = self.p.n
        seed = np.random.SeedSequence([73219,*self.p.shape,repeat]).generate_state(1)[0]
        points = qmc.Sobol(2*n, scramble=True, bits=52, seed=int(seed)).random_base2(power)
        normals = ndtri(points)
        # These independent midpoint and half-difference fields give two
        # independent N(0,I) endpoints. All selector signs are integrated.
        center, difference = normals[:, :n]/math.sqrt(2), normals[:, n:]/math.sqrt(2)
        total = np.zeros(1 + n+1 + n)
        singleton = 1 << np.arange(n)
        for j in range(0,len(points),16):
            c, d = center[j:j+16], difference[j:j+16]
            f = walsh(self.endpoint_means(c, d))
            f[:, 0] -= (c @ self.p.u)/2
            f[:, singleton] -= d*self.p.u/2
            square = f**2
            even_cross = (self.degree % 2 == 0) & self.odd_right
            total[0] += 4*square[:, even_cross].sum()
            total[1:n+2] += square.sum(axis=0) @ self.popcount
            total[n+2:] += np.sum(c*f[:, :1] + d*f[:, singleton], axis=0)
        return total/len(points)


def gaussian_summary(box, blocks):
    n, r = box.p.n, len(blocks)
    means = blocks.mean(axis=0)
    C, slopes = means[1:n+2], blocks[:, n+2:]
    total = slopes.sum(axis=0)
    slope2 = (total @ total - (slopes**2).sum())/(r*(r-1))
    N = np.sum(C) - slope2
    iid = 2*np.sum(C[2::2])
    fixed = means[0]
    balanced = 4*C[2::2] @ box.balanced_odd[2::2]
    # C(z) = A((1+z)/2). All support energies from order two up equal those
    # of the physical response because its subtraction was exactly linear.
    A = np.array([2.**k*sum((-1)**(j-k)*math.comb(j,k)*C[j] for j in range(k,n+1))
                  for k in range(n+1)])
    return np.r_[N,iid,fixed,balanced,iid/N,fixed/N,balanced/N,
                 (N-A[2:].sum())/N,A[2]/N,A[3]/N,A[4:].sum()/N]


def weak(box):
    p = box.p
    x, y = p.X, box.y
    Wick = p.u[:,None,None]*p.K[None,:,:]
    T = (Wick+Wick.swapaxes(0,1)+Wick.swapaxes(0,2)
         -np.einsum("s,si,sj,sk->ijk",box.mu*y,x,x,x,optimize=True))
    energy = T**2/6
    i,j,k = np.indices(T.shape)
    m = (1 << i) | (1 << j) | (1 << k)
    counts = box.degree[m]
    L = np.bincount(counts.ravel(), weights=energy.ravel(), minlength=4)
    gaussian_iid = (L[2]/2+3*L[3]/4)/energy.sum()
    gaussian_cut = np.sum(energy*box.cross[m])/energy.sum()
    sign_cut = np.sum(energy*box.cross[m]*(counts==3))/L[3]
    return L[1:], gaussian_iid, gaussian_cut, sign_cut


def balanced_ranks(box, f, A, J):
    pure = walsh(f)[0]**2
    pure[box.degree<2] = 0.
    for i in range(box.p.n):
        pairs = pure.reshape(-1,2,1<<i)
        pairs[:,1,:] += pairs[:,0,:]
    N = A[2:].sum()
    all_splits = N-pure-pure[::-1]
    balanced = all_splits[box.degree==box.p.n//2]
    np.testing.assert_allclose([all_splits.mean(),balanced.mean()],J[[0,2]],atol=2e-14,rtol=0)
    count = np.count_nonzero(balanced<=J[1]+2e-15)
    return balanced.min()/N, balanced.max()/N, count, len(balanced)


def check():
    box = Box(SHAPES[0],OLD["BETA"])
    f, A, J = box.sign()
    idx = box.masks
    mixed = (idx[:,None] & box.left) | (idx[None,:] & box.right)
    contrast = f[:,None]+f[None,:]-f[mixed]-f[mixed.T]
    np.testing.assert_allclose(np.mean(contrast**2)/4,J[1],atol=2e-15,rtol=0)
    rng = np.random.default_rng(538)
    c,d = rng.normal(size=(2,box.p.n))
    cube = box.endpoint_means(c[None,:],d[None,:])[0]
    direct = cube + cube[idx^(len(idx)-1)] - cube[idx^box.left] - cube[idx^box.right]
    weight = walsh(cube)[0]**2
    np.testing.assert_allclose(np.mean(direct**2)/4,
                               4*np.sum(weight[(box.degree%2==0)&box.odd_right]), atol=2e-14,rtol=0)
    assert abs(A[3:].sum()-.0008734) < 5e-8
    base = Box(SHAPES[0],0.)
    _, A0, J0 = base.sign()
    assert max(np.abs(J0))<1e-28 and A0[2:].sum()<1e-28
    raw = np.array([base.gaussian_block(j,8) for j in range(12)])
    estimates = gaussian_summary(base,raw)
    independent = OLD["independent"](8,1.)["nonlinear"]
    z,weights = roots_hermitenorm(128)
    weights /= math.sqrt(2*math.pi)
    plus = (z[:,None]+z[None,:])/math.sqrt(2)
    minus = (z[:,None]-z[None,:])/math.sqrt(2)
    double = (np.tanh(plus)+np.tanh(minus))/math.sqrt(2)-np.tanh(z)[:,None]
    same_site = weights @ (double**2) @ weights
    print(f"independent spins: exact sign J=N=0; Gaussian J={estimates[1]:.3g}, "
          f"Gaussian single-site nonlinear N={independent:.10f}, RQMC={estimates[0]:.8f}, "
          f"one-site rotation contrast={same_site:.11f}")
    if max(np.abs(estimates[1:4])) > 1e-26 or abs(estimates[0]-independent) > 0.0015:
        raise ArithmeticError("independent-site rectangle or nonlinear signal failed")
    assert independent<same_site<2*independent
    print("All sign corner pairs and the Gaussian endpoint-selector identity passed.")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("sign","gaussian","weak","check"))
    parser.add_argument("--repeats", type=int, default=24)
    parser.add_argument("--power", type=int, default=9)
    args = parser.parse_args()
    if args.repeats<3 or args.power<1:
        parser.error("require three or more independent scrambles and positive power")
    if args.action=="check":
        check()
    else:
        for shape in SHAPES:
            box = Box(shape,OLD["BETA"])
            if args.action=="sign":
                f,A,J = box.sign()
                print(shape,"A by order",A[1::2],"N",A[2:].sum(),"J iid/space/balanced",J,
                      "fractions",J/A[2:].sum(), "balanced min/max, rank and count",
                      balanced_ranks(box,f,A,J))
            elif args.action=="weak":
                print(shape,"L one/two/three sites; Gaussian iid, space; sign space",weak(box))
            else:
                raw = np.array([box.gaussian_block(j,args.power) for j in range(args.repeats)])
                central = gaussian_summary(box,raw)
                leave = np.array([gaussian_summary(box,np.delete(raw,j,axis=0))
                                 for j in range(len(raw))])
                se = np.sqrt((len(raw)-1)/len(raw)*np.sum((leave-leave.mean(axis=0))**2,axis=0))
                print(shape)
                for key,value,error in zip(NAMES,central,se,strict=True):
                    print(f"{key:24s} {value:.10g} +/- {error:.2g}")
