# Nonuniform cooling, optimal positive sources, and a complete-cut obstruction

Date: 2026-10-28 (America/Los_Angeles). Baseline: `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. This continues [thermal-compensation.md](thermal-compensation.md). The finite-model estimates and optimization statements below have proofs. They do not prove PS, a pressure variance lower bound, or an asymptotic critical exponent.

## 1. Outcome

Nonuniform cooling admits an exact covariance-weighted optimization. Two estimates show which straightforward versions cannot produce a missing scale factor.

First, for `A=B_R`, `N=|A|`, `F=S_A` and `V=Var_mu(F)` in the original infinite-volume critical free state,

\[
\boxed{
b_x:=\operatorname{Cov}_{\mu}(F,\sigma_x)
\le\frac{V}{(R+1)^3}\le\frac{8V}{N}
\quad(x\in\mathbb Z^3).
}
\tag{NC1}
\]

Consequently the optimal nonnegative magnetic profile supported in `A`, with any prescribed `ell^p` norm, improves *linear-response efficiency* over the uniform profile by at most `8^(1/p)`. This is uniform in the radius. It requires no critical exponent, pointwise correlation asymptotic, or reflection positivity.

Second, a natural locally compensated GHS algorithm cannot make a complete separating cut cheaply merely by changing its shape. If `B_R subset U subset B_(2R-1)`, cooling every interface edge of `U` from `beta_c` to zero while using the universal local GHS compensation of Section 5 forces

\[
\boxed{
\sum_{x\in U}H_x(1)\ge cR,
\qquad
\frac{\sqrt{V_R}}{|B_R|}\sum_{x\in U}H_x(1)
\ge c'\frac{\sqrt{V_R}}{R^2}.
}
\tag{NC2}
\]

The constants are independent of the separating set and of the order in which its edges are cooled. A further, explicitly imported published reflected-current inequality implies the actual all-radius bound `V_R>=c R^(13/3)`. Consequently this algorithm has dimensionless source charge at least `c R^(1/6)` in the original three-dimensional model. Its failure to produce a bounded charge is therefore unconditional: no critical exponent or variance-growth hypothesis is needed. Section 5 records precisely the additional input used for this quantitative upgrade; (NC1)--(NC2) themselves do not use it.

These statements leave open target-specific compensation using the actual mixed energy-spin response, partial cooling without a complete cut, and estimates that retain the third-cumulant deficit rather than compensating its GHS upper bound.

## 2. A translation argument for the block covariance profile

Write `G(z)=mu(sigma_0 sigma_z)`. Spin flip gives zero means, and ferromagnetism gives `G>=0`. Since `A=-A`,

\[
b_x=\sum_{z\in A}G(x-z)=\sum_{z\in A}G(x+z).
\]

For the translated block `x+A`,

\[
\operatorname{Cov}_{\mu}(S_A,S_{x+A})
=\sum_{w\in B_{2R}}n_A(w)G(x+w),
\qquad
n_A(w)=\prod_{i=1}^3(2R+1-|w_i|).
\tag{NC3}
\]

Here `n_A(w)` is the exact number of ordered pairs in `A` with difference `w`. For `w in A`, it is at least `(R+1)^3`. Positivity of every summand yields

\[
\operatorname{Cov}_{\mu}(S_A,S_{x+A})
\ge(R+1)^3 b_x.
\]

Translation invariance makes the two block variances equal to `V`, so Cauchy--Schwarz bounds the left side by `V`. This proves (NC1). Notice that the conclusion is valid for every `x`, including points outside the observation block.

The proof only uses positivity of the covariance and translation invariance of the state. It does not assume that the correlation is monotone along every lattice ray.

## 3. Exact optimization of a positive magnetic increment

Consider any finite Ising measure with nonnegative sources and ferromagnetic couplings. Let `F` be a nonnegative linear combination of spins. At that measure define `b_x=Cov(F,sigma_x)>=0`, and let `D` be the allowed source support. Suppose `b_D` is nonzero. A nonnegative source increment `v` supported in `D` changes `E F`, to first order, by `sum_(D) b_x v_x`.

For `1<p<infinity`, set `q=p/(p-1)`. The smallest `ell^p(D)` norm of a nonnegative increment producing response at least `a>=0` is

\[
\boxed{
\inf_{v\ge0:\,\sum b_xv_x\ge a}\|v\|_p
=\frac{a}{\|b_D\|_q}.
}
\tag{NC4}
\]

For `a>0` the optimizer is

\[
v_x=\frac{a\,b_x^{q-1}}{\sum_{y\in D}b_y^q}.
\tag{NC5}
\]

Hölder proves the lower bound; direct substitution proves equality. At `p=1`, concentrate the increment at a maximizer of `b_x`; at `p=infinity`, a constant increment `a/sum_D b_x` is optimal.

Apply this to the original free critical state, `F=S_A`, and `D=A`. Then

\[
\sum_{x\in A}b_x=V,
\qquad
\|b_A\|_q\le 8^{1/p}\frac{V}{N^{1/p}},
\tag{NC6}
\]

where the second statement follows from `sum b_x^q <= (8V/N)^(q-1) sum b_x`. The uniform increment has cost `a N^(1/p)/V`. Therefore

\[
1\le
\frac{\text{uniform increment cost}}{\text{optimal increment cost}}
\le8^{1/p}.
\tag{NC7}
\]

The endpoint interpretations give the same inequality at `p=1,infinity`. In particular the source exponent `p=4/3` gives an improvement bounded by the constant `8^(3/4)`, independently of `R`.

This is a statement about actual linear response, not an assertion that an `ell^p` field cost equals pressure or relative entropy. Its implication for the exploration is narrower and rigorous: optimizing a profile against the undeformed bulk covariance cannot by itself provide an extra power of the radius.

There is also a nonlinear upper bound. For any finite nonnegative source `H`, write `mu_H` for the corresponding tilt of `mu`. GHS along `tH`, followed by (NC1), gives

\[
\begin{split}
\mu_H(F)
&=\int_0^1\sum_x H_x\operatorname{Cov}_{\mu_{tH}}(F,\sigma_x)\,dt\\
&\le\sum_x H_x b_x
\le\frac{8V}{N}\|H\|_1.
\end{split}
\tag{NC8}
\]

The support of `H` need not lie in `A` for the last inequality. If its support is in `A`, (NC6) instead gives

\[
\mu_H(F)\le 8^{1/p}\frac{V}{N^{1/p}}\|H\|_p.
\tag{NC9}
\]

These inequalities follow by finite free exhaustion if needed. A finite nonnegative source does not require an infinite uniform field.

## 4. The target-specific cooling problem and a path-independent cost

Let `rho_t` be a finite plus-boundary Ising measure, with an absolutely continuous path of internal couplings `J_e(t)` and sources `H_x(t)>=0`. Suppose the couplings are nonincreasing and put `r_e(t)=-dot J_e(t)>=0`. For `F=S_A`, define

\[
c_{xy}(t)=\operatorname{Cov}_{\rho_t}(F,\sigma_x\sigma_y),
\qquad b_x(t)=\operatorname{Cov}_{\rho_t}(F,\sigma_x).
\]

All these quantities are nonnegative by GKS. Differentiation gives the exact response balance

\[
\frac{d}{dt}\rho_t(F)
=-\underbrace{\sum_{xy}r_{xy}(t)c_{xy}(t)}_{a(t)}
 +\sum_x b_x(t)\dot H_x(t).
\tag{NC10}
\]

At a fixed point of the path, (NC4)--(NC5) therefore solve the minimal positive magnetic increment needed to offset the cooling loss `a(t)`, for the chosen support and norm. The coefficients must be the covariances of the actual current measure `rho_t`. Replacing them by the undeformed critical covariances is not an identity.

No global bound on the integral of these optimal costs follows from the pointwise optimization. In particular, if there is **no compensating magnetic source** and the terminal coupling graph disconnects every vertex of `A` from the actual plus boundary, spin flip in the disconnected component gives `rho_1(F)=0`. Hence

\[
\boxed{
\int_0^1 a(t)\,dt=\rho_0(F).
}
\tag{NC11}
\]

The integrated scalar covariance loss is exactly the original plus block mean, regardless of the chosen cut or cooling order. Optimizing this integral alone cannot give an independent bound for that same mean. An effective deformation must change the magnetic efficiency `b(t)`, exploit a better relation between `a(t)` and `b(t)`, or stop before a complete cut.

## 5. Universal local compensation and its complete-cut lower bound

A natural way to compensate cooling without solving the target-specific optimization is to use GHS site by site. Set

\[
\dot H_x(t)=\sum_{y:\,xy\text{ cooled}}r_{xy}(t)m_y(t),
\qquad m_y(t)=\rho_t(\sigma_y),
\qquad H_x(0)=0.
\tag{NC12}
\]

For any site `z`, GHS gives

\[
\operatorname{Cov}_{\rho_t}(\sigma_z,\sigma_x\sigma_y)
\le m_y(t)\operatorname{Cov}_{\rho_t}(\sigma_z,\sigma_x)
 +m_x(t)\operatorname{Cov}_{\rho_t}(\sigma_z,\sigma_y).
\]

Substitution in the derivative formula proves

\[
\frac{d}{dt}\rho_t(\sigma_z)\ge0
\quad\text{for every }z.
\tag{NC13}
\]

For a prescribed finite cooling path, the compensation ODE is well defined: its right side is smooth in the finite sources and is bounded by `sum_y r_xy(t)`. In particular it cannot blow up on a finite path with finite total edge decrements. Every generated source is nonnegative.

Now start from the ordinary critical plus measure in `B_(2R)` at zero bulk source. Choose any finite set

\[
B_R\subset U\subset B_{2R-1},
\qquad
\Gamma=\{xy:\ x\in U,\ y\notin U,\ x\sim y\}.
\tag{NC14}
\]

Every edge in `Gamma` is an internal edge of `B_(2R)`. Cool each of them completely from `beta_c` to zero; arbitrary monotone orders are allowed. Extra cooling of other internal edges does not weaken the following lower bound.

For any `y in B_(2R)`, plus-domain comparison gives

\[
m_y(0)\ge m_{4R}(0),
\]

because the original box is contained in `y+B_(4R)`. By (NC13), the same lower bound holds for `m_y(t)` throughout the compensated path. Each interface edge with inner endpoint `x in U` therefore contributes at least `beta_c m_(4R)(0)` to the accumulated source at `x`. Consequently

\[
\sum_{x\in U}H_x(1)
\ge\beta_c m_{4R}(0)|\Gamma|.
\tag{NC15}
\]

There are at least `2(2R+1)^2` interface edges in each coordinate direction: every coordinate line whose other two coordinates lie in `[-R,R]` intersects `U` and has both an entrance and an exit, since `U` is finite and contains `B_R`. Thus

\[
|\Gamma|\ge6(2R+1)^2.
\tag{NC16}
\]

The standard actual-model lower bound `m_L(0)>=c/L` finishes the argument. For completeness, it follows directly from the classical magnetic lower bound `M(h)>=c_0 h^(1/3)` and the infrared estimate `chi_L<=C L^2`. Turning off the uniform source inside `B_L` and using GHS gives

\[
M(h)\le m_L(0)+h\chi_L.
\]

Taking `h=epsilon L^-3` with fixed sufficiently small `epsilon>0` gives `m_L(0)>=c/L`; adjust the constant for finitely many small radii. These are precisely the inputs and comparison also used in [P1, Section 3.1]. Applying this at `L=4R` in (NC15)--(NC16) proves (NC2).

The natural dimensionless positive-source charge for the block is

\[
\mathfrak c_R(H)=\frac{\sqrt{V_R}}{|B_R|}\|H\|_1.
\tag{NC17}
\]

A uniform source `1/sqrt(V_R)` on `B_R` has charge one. By (NC8), a source with bounded charge has block mean at most a fixed multiple of `sqrt(V_R)` in the original free law.

At the terminal complete cut, the component `U` has free outer boundary and nonnegative source `H|_U`. Its remaining couplings are at most the original couplings. GKS bounds its block mean by the original infinite free measure tilted by that same source. Hence bounded charge of the compensated cut would indeed be sufficient for bounded `u_R`.

### Reflected-current input and an unconditional power cost

Adopt the precise published reflected-current input used in [boundary-load.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md), BL5--BL11. In dimension three, at the critical inverse temperature and below the sharp length, which is infinite here, Duminil-Copin--Panis [P3, Theorem 1.3, equation (1.13)] supplies

\[
g(n)\ge\frac{c}{\chi_{4n}+n H_{4n}},
\qquad
g(k)=G(k e_1),\quad
H_R=\sum_{k=0}^{R}(k+2)g(k).
\]

Its accompanying MMS comparison and the infrared bound give `H_(4n)<=C sqrt(chi_(4n))`: split the sum at a radius of order `sqrt(chi_(4n))`, use `g(k)<=C/(k+1)` before the cutoff, and `sum_(k<=4n)(k+1)^2 g(k)<=C chi_(4n)` after it. The infrared bound also gives `chi_(4n)<=C n^2`. Therefore

\[
g(n)\ge\frac{c}{n\sqrt{\chi_{4n}}},
\qquad
\chi_{4n}\ge c n^3g(n),
\]

so `chi_R>=cR^(4/3)` at every integer radius, after adjusting the constant. Restricting one spin label and the displacement to `B_(floor(R/2))` yields

\[
V_R\ge |B_{\lfloor R/2\rfloor}|\chi_{\lfloor R/2\rfloor}
\ge c R^{13/3}.
\]

This is the same deduction, with the same original free state and box conventions, as BL5--BL11; no new exponent assumption is being attached. Substituting it in (NC2) proves the quantitative corollary

\[
\boxed{
\mathfrak c_R(H|_U)\ge c R^{1/6}
}
\tag{NC18}
\]

for **every** universal GHS-compensated complete cut described in (NC12)--(NC14), uniformly in its shape and cooling order. This holds at all sufficiently large integer radii, and hence on every pressure-record radius sequence. A fixed constant budget cannot be obtained from this algorithm even by selecting a favorable subsequence.

The extra reflected-current theorem is used only for the power `1/6` in (NC18). The covariance-profile estimate, exact source optimizer, path identity and lower bound in (NC2) remain valid without that theorem. The conclusion excludes the specified algorithm, not bounded `u_R` itself: its charge bound was a sufficient method, and an excessively costly construction does not lower-bound the actual boundary mean.

If, as an explicitly hypothetical diagnostic, `G(x)` were comparable to `|x|^{-(1+eta)}` with `0<=eta<1`, then `V_R` would be comparable to `R^(5-eta)`, and this lower bound on the charge would grow as `R^((1-eta)/2)`. No such pointwise comparison is assumed for the unconditional inequality (NC2).

## 6. Remaining route

The favorable part of nonuniform cooling is real: equation (NC10) has an exact positive-source optimizer. The limitations are also specific. The original bulk covariance profile has no hidden gain growing with radius, a complete unforced cut has a fixed integrated scalar loss, and the universal GHS compensation of a full cut has the all-radius lower source cost (NC18). The reflected-current input turns the last obstruction into an actual `R^(1/6)` divergence, rather than a conditional scaling diagnostic.

The remaining useful choices are therefore partial cooling that already creates sufficient attenuation, or target-specific compensation that exploits the actual three-spin cumulant deficit. The latter can allow some local magnetizations to decrease, so the monotonicity argument behind (NC15) no longer applies. A scale-uniform estimate for that method is still missing; this note does not replace it with a claim of typicality or a change of variance denominator.

## Source ledger

- The translation estimate (NC1), the positive-source optimization, the path identity and the complete-cut cost bound are derived in this note.
- [thermal-compensation.md](thermal-compensation.md), TC7--TC13: the exact mixed energy-spin response and the GHS deficit to retain in a target-specific construction.
- [scalar-boundary-entropy.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md), SB1--SB16: the original free-state variance and its connection to ordinary outer-boundary FK mass.
- P1: D. van Engelenburg, C. Garban, R. Panis and F. Severo, *One-arm exponents of the high-dimensional Ising model*, [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), Theorem 1.1 and Section 3.1. The one-arm lower bound used above is valid in dimension three; no high-dimensional upper bound is used.
- P2: H. Duminil-Copin and V. Tassion, *A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model*, [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3), Proposition 2.3 and Section 2.6, for the classical critical magnetic lower bound in the stated dimensionless source convention.
- P3: H. Duminil-Copin and R. Panis, *New lower bounds for the (near) critical Ising and phi4 models' two-point functions*, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.3 / (1.13), with its critical sharp-length scope, MMS comparison and infrared bound. [boundary-load.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md), BL5--BL11, derives `chi_R>=cR^(4/3)` and `V_R>=cR^(13/3)` from these inputs. This additional reflected input is used for (NC18), not for (NC1)--(NC17).
- GHS/GKS and the critical infrared susceptibility bound are the same actual-model inputs used in the adopted scalar-boundary note. The argument for (NC1) itself uses only positivity and translation invariance, rather than the infrared bound.
