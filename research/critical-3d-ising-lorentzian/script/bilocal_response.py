# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3", "scipy>=1.13,<2"]
# ///
"""Check the signed retarded sum rule against the transfer matrix on four corner spins."""

import argparse

import numpy as np
from scipy.integrate import quad

from energy_window import Cylinder, dense_blocks


def cutoff(u):
    if u <= 1:
        return 1.0
    if u >= 2:
        return 0.0
    a, b = np.exp(-1/(2-u)), np.exp(-1/(u-1))
    return a / (a+b)


def measure(side, beta, times):
    model = Cylinder(side, beta, beta, periodic=False)
    (o, vo), (e, ve) = dense_blocks(model)
    odd = -side * np.log(np.maximum(o/e[-1], 1e-300))
    even = -side * np.log(np.maximum(e/e[-1], 1e-300))
    spin = model.spins[:model.size//2]
    a, b = spin[:, 0], spin[:, side*side-1]
    c, d = spin[:, side-1], spin[:, (side-1)*side]
    ground = ve[:, -1]
    upper = ve.T @ (a*b*ground)
    lower = ve.T @ (c*d*ground)
    legs = [vo.T @ (x*ground) for x in (a,b,c,d)]
    ac, bd = legs[0]*legs[2], legs[1]*legs[3]
    ad, bc = legs[0]*legs[3], legs[1]*legs[2]
    pair_energy = (odd[:,None]+odd[None,:]).ravel()
    pair_mass = (np.outer(ac,bd)+np.outer(ad,bc)).ravel()
    energy = np.r_[even[:-1], pair_energy]
    signed = np.r_[upper[:-1]*lower[:-1], -pair_mass]
    euclidean = -np.exp(-energy) @ signed

    def propagate(x, parity):
        for _ in range(side):
            x = model.step(x,parity)
        return x
    def corr(x,y):
        return (x*ground) @ propagate(y*ground,-1)
    direct = (corr(a,c)*corr(b,d)+corr(a,d)*corr(b,c)
              + (ground @ (a*b*ground))*(ground @ (c*d*ground))
              - (a*b*ground) @ propagate(c*d*ground,1))
    np.testing.assert_allclose(euclidean, direct, rtol=3e-10, atol=1e-13)
    # Quadrature can be grouped by energy; the dropped *total* variation bounds its effect.
    keep = np.abs(signed) > 1e-16
    omitted = np.abs(signed[~keep]).sum()
    levels, idx = np.unique(np.round(energy[keep], 11), return_inverse=True)
    weights = np.bincount(idx, weights=signed[keep])
    print("side beta cutoff raw_deficit retarded error_abs quadrature_estimate")
    for t in times:
        def transform(level):
            f = lambda s: (2/np.pi) * (s/(1+s*s)) * cutoff(s/t)
            if level <= 0:
                return 0,0
            v1,e1 = quad(f,0,t,weight="sin",wvar=level,epsabs=1e-12)
            v2,e2 = quad(f,t,2*t,weight="sin",wvar=level,epsabs=1e-12)
            return v1+v2,e1+e2
        values, errors = np.array([transform(x) for x in levels]).T
        retarded = -(weights @ values)
        bound = (np.abs(weights) @ errors + omitted*np.log1p(4*t*t)/np.pi
                 + np.abs(signed[keep]).sum()*2*t*1e-11)
        print(side, beta, t, *(f"{x:.10g}" for x in (direct,retarded,abs(retarded-direct),bound)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, choices=(2,3), default=3)
    parser.add_argument("--beta", type=float, default=.221654626)
    parser.add_argument("--cutoff", type=float, nargs="+", default=(1,2,4,8))
    args = parser.parse_args()
    if not args.beta>0 or min(args.cutoff)<=0:
        parser.error("coupling and cutoffs must be positive")
    measure(args.side, args.beta, args.cutoff)
