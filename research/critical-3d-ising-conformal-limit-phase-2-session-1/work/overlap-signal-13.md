# Optimal overlap signal and the compact-source bubble criterion

Fourteenth exploration batch for phase-2-session-1. Baseline: `TheorySwampland/ising-model-cache@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. Date: 2026-10-28 (America/Los_Angeles). Author derivation without an independent review. The repository `AGENTS.md` and the unit `ENTRY.md` were read in full, as were [WO](retained-response-12.md) and the frozen GA manuscript. This manuscript pays the exact allocation problem and its compact-source geometry; the companion [signal-collapse-13.md](signal-collapse-13.md) pays the unconditional collapse dichotomy and scale consequences.

## 1. Scope and outcome

There are four analytic results developed in this manuscript.

1. The optimal admissible diagonal Gaussian allocation has an exact positive-cone variational characterization. It is the squared projection of the original replica source onto nonnegative linear combinations of the observed overlaps. Its optimizer makes the existing Gaussian odd linear-projection bound exact.
2. For every fixed nonzero nonnegative compact smooth source, the normalized single-spin source factor is uniformly `O(R^{-1})`. This pays the compact-source version of WO38 rather than importing the Poisson envelope.
3. For observations in any fixed physical-size box containing a source positivity box, the optimal signal is comparable, uniformly in real large `R`, to `chi_R^2/(R^3 B_R)`. Optimization of the diagonal allocation and of the subset within that box cannot remove this ratio.
4. Under an explicitly additional two-sided power-law hypothesis, the same sharp threshold holds even when arbitrarily distant finite observation sets are allowed. A merely existing strictly submarginal exponent gives a positive signal along an unbounded record-scale sequence, without giving an all-scale bound.

None of these statements supplies the positive-time even-response estimate. No scale-uniform non-Gaussian lower bound is claimed without both an original-model signal floor and a compatible actual-posterior estimate.

## 2. Exact finite allocation optimization

Let `I` be finite. Use the original zero-field pair-Ising state and two independent replicas. Set

\[
q_i=\sigma_i\tau_i,\quad X=\sum_xw_x\sigma_x,\quad
C=E X^2>0,\quad g_i=E X\sigma_i,\quad
h_i=g_i^2/C,\quad K_{ij}=G_{ij}^2.
\tag{SG1}
\]

Here `w>=0`, so `h>=0`. The algebra below needs only `K>=0` entrywise, `K` positive semidefinite, and `K_ii=1`. These hold for the actual overlap covariance. Define

\[
\mathcal A_I
=\max\left\{\sum_i a_i h_i^2:
a_i\ge0,\quad D_{\sqrt a}KD_{\sqrt a}\preceq I\right\}.
\tag{SG2}
\]

The diagonal condition implies `a_i<=1`. Thus the feasible set is compact and the maximum exists. `u_i=sqrt(a_i)` is precisely the physical Gaussian allocation strength; source normalization is unchanged.

### Theorem SG-A

For every such `K,h`,

\[
\boxed{
\mathcal A_I
=\max_{v\ge0,\ v\ne0}\frac{(h^Tv)^2}{v^TKv}
=\max_{v\ge0}\{2h^Tv-v^TKv\}.
}
\tag{SG3}
\]

When `h=0`, every displayed optimum is zero. No invertibility of `K` is needed.

**First inequality.** Given a feasible `a`, put `A=sum_i a_i h_i^2` and `v=D_a h`. If `A>0`, then `v` is nonzero and nonnegative,

\[
h^Tv=A,\qquad
v^TKv=(D_{\sqrt a}h)^T(D_{\sqrt a}KD_{\sqrt a})(D_{\sqrt a}h)\le A.
\tag{SG4}
\]

Since `K` is entrywise nonnegative and has unit diagonal, `v^TKv>=||v||_2^2>0`. Its positive Rayleigh quotient is therefore at least `A`.

**Reverse inequality.** Given `v>=0`, set

\[
a_i=\begin{cases}v_i/(Kv)_i,&v_i>0,\\0,&v_i=0.\end{cases}
\tag{SG5}
\]

For active `i`, `(Kv)_i>=v_i>0`, so `a_i<=1`. On that support the nonnegative matrix `M=D_sqrt(a) K D_sqrt(a)` has the positive eigenvector

\[
p_i=\sqrt{v_i(Kv)_i},\qquad Mp=p.
\tag{SG6}
\]

The weighted Schur test, or Perron--Frobenius applied separately to its active support, gives `||M||op<=1`. An entirely direct proof uses
`2 z_i z_j <= (p_j/p_i) z_i^2+(p_i/p_j) z_j^2` in the quadratic form after replacing `z` by `|z|`. Coordinates outside the support have zero rows. Cauchy--Schwarz now yields

\[
\sum_i h_i^2\frac{v_i}{(Kv)_i}
\ge\frac{(\sum_i h_i v_i)^2}{\sum_i v_i(Kv)_i}.
\tag{SG7}
\]

This proves equality with the Rayleigh quotient. The quotient maximum exists after imposing `sum v_i=1`, because its denominator is at least `1/|I|`. Optimizing the radial scale of `v` gives the second equality in SG3.

### Explicit optimizer and zero coordinates

The concave quadratic objective in SG3 is coercive on the nonnegative orthant because `v^TKv>=||v||_2^2` there. A maximizer `v_*` satisfies the exact KKT conditions

\[
Kv_*\ge h,\qquad
v_{*,i}((Kv_*)_i-h_i)=0.
\tag{SG8}
\]

If `v_{*,i}>0`, then `h_i=(Kv_*)_i>=v_{*,i}>0`. Hence

\[
a_{*,i}=\begin{cases}v_{*,i}/h_i,&v_{*,i}>0,\\0,&v_{*,i}=0\end{cases}
\tag{SG9}
\]

is well defined, even with zero entries of `h` or singular `K`. It is the Schur allocation SG5, and

\[
\sum_i a_{*,i}h_i^2=h^Tv_*=v_*^TKv_*=\mathcal A_I.
\tag{SG10}
\]

Thus a positive inverse of `K` is unnecessary. If `K` is invertible and `K^{-1}h>=0`, the constrained solution happens to be `v_*=K^{-1}h` and `A_I=h^TK^{-1}h`. That identity must not be asserted without its sign hypothesis.

### Original-law projection interpretation

Put `T=XX'/C`. Then `ET=0`, `ET^2=1`, and `E(Tq_i)=h_i`. Consequently

\[
E(T-v^Tq)^2=1-2h^Tv+v^TKv.
\tag{SG11}
\]

The finite cone `{v^Tq:v>=0}` is closed in `L^2`. Its metric projection has squared norm `A_I`; equivalently its residual squared norm is `1-A_I`. In particular

\[
\boxed{0\le\mathcal A_I\le1.}
\tag{SG12}
\]

The upper bound also follows from the actual joint covariance `hh^T<=K`. This is a statement under the original two-replica law, with no posterior or independent-bit substitution.

### Exact odd projection for the optimizer

For `a_*` let `d=D_sqrt(a_*) h` and `M=D_sqrt(a_*) K D_sqrt(a_*)`. SG8 implies `Md=d`: on an active coordinate,
`(Md)_i=sqrt(a_i)(Kv_*)_i=sqrt(a_i)h_i`; the other rows vanish. Therefore the first Gaussian linear-projection expression in GA19 is exactly

\[
t d^T(I+tM)^{-1}d=\frac{t}{1+t}\mathcal A_I.
\tag{SG13}
\]

The full conditional odd response can be larger; only the linear-projection lower bound is identified here. This shows that after optimizing the actual allocation, the factor `t/(1+t)` introduces no additional eigenvector mismatch.

## 3. A source-adapted spectral lower bound

Suppose the observed set includes the finite support `S={i:w_i>0}`. On `S` put

\[
v_i=w_i/g_i,\qquad
T_w=D_{\sqrt v}G_SD_{\sqrt v}.
\tag{SG14}
\]

Every `g_i>=w_i>0`. Since `sum_i w_i g_i=C`,

\[
h^Tv=1,\qquad
v^TKv=\operatorname{tr}(T_w^2).
\tag{SG15}
\]

The positive vector `s_i=sqrt(w_i g_i)` obeys `T_w s=s`. The nonnegative symmetric matrix `T_w` is positive semidefinite and has operator norm one. Thus its eigenvalues lie in `[0,1]`, include one, and

\[
\boxed{\mathcal A_S\ge\frac1{\operatorname{tr}(T_w^2)}.}
\tag{SG16}
\]

This gives a concrete source-dependent effective-rank criterion for absolute signal. It does not assert that the trace stays bounded in the critical model. The amplitude multiplying `w` cancels from `v,T_w`.

## 4. A deterministic positive-energy estimate

The following geometric lemma is the ingredient that gives a sharp criterion for all allocations in a physical box. Write `|x|=||x||_infty`. Suppose a translation-invariant nonnegative kernel `H` has an axis function `j(r)=H(r e_1)` that is nonincreasing and satisfies

\[
j(3|x|)\le H(x)\le j(|x|).
\tag{SG17}
\]

Both `H=G` and `H=G^2` obey this for the nearest-neighbor cubic Ising state by the MMS inequalities. Set

\[
S_H(R)=\sum_{x\in\Lambda_R}H(x),\qquad\Lambda_R=[-R,R]^3\cap\mathbb Z^3.
\tag{SG18}
\]

For fixed `c>0`, uniformly for sufficiently large real `R`,

\[
S_H(cR)\asymp_c S_H(R),\qquad
S_H(R)\asymp\sum_{r=0}^{\lfloor R\rfloor}(r+1)^2j(r).
\tag{SG19}
\]

For the second comparison, the upper bound is shell counting; the lower initially gives the same sum with `j(3r)`. Grouping `r=3s,3s+1,3s+2` and using monotonicity bounds the sum with `j(r)` by a fixed multiple of the sum with `j(3s)`. The first comparison follows by the same grouping for any fixed integer dilation dominating `c` or `1/c`. No power-law assumption is involved.

For any nonnegative vector `v` supported in a translate of `Lambda_{LR}`, with `L` fixed, the claim is

\[
\boxed{
\sum_{i,j}v_iH(i-j)v_j
\ge c_L\frac{S_H(R)}{R^3}\left(\sum_i v_i\right)^2.
}
\tag{SG20}
\]

**Proof.** Let `M=sum v_i` and
`P(r)=sum_{|i-j|<=r}v_i v_j`. Partition a containing cube into lattice cubes of side `r+1`. For `0<=r<=floor R`, the number of cubes is at most `C_L R^3/(r+1)^3`; within each cube all pair distances are at most `r`. Cauchy--Schwarz on the cube masses therefore gives

\[
P(r)\ge c_L (r+1)^3R^{-3}M^2.
\tag{SG21}
\]

Let `k(r)=j(3r)` and `N=floor R`. Nonnegativity and SG17 allow the lower kernel

\[
H(i-j)\ge k(N)1_{|i-j|\le N}
+\sum_{r=0}^{N-1}(k(r)-k(r+1))1_{|i-j|\le r}.
\tag{SG22}
\]

Multiply by `v_i v_j`, sum, and use SG21. Summation by parts transforms the bracket into

\[
k(0)+\sum_{r=1}^N[(r+1)^3-r^3]k(r)
\asymp\sum_{r=0}^N(r+1)^2k(r)
\asymp S_H(R).
\tag{SG23}
\]

This proves SG20. The proof retains arbitrary nonnegative weights, including highly sparse supports and boundary-concentrated weights. It does not claim an analogous lower bound for signed vectors.

## 5. Compact source and single-site factor

Let `mu` be the prescribed critical infinite-volume free state and write

\[
G(x)=\mu(\sigma_0\sigma_x),\quad
\chi_R=\sum_{x\in\Lambda_R}G(x),\quad
B_R=\sum_{x\in\Lambda_R}G(x)^2.
\tag{SG24}
\]

Fix a nonzero `f>=0` in `C_c^infty(R^3)` and take

\[
X_R=b_R\sum_x f(x/R)\sigma_x,\qquad b_R>0.
\tag{SG25}
\]

The positive amplitude can be the original fixed-power amplitude; no rescaling of the field is made. Choose `z_0,r,L,m,M` such that `supp f` lies in `z_0+[-L,L]^3`, `f>=m>0` on `z_0+[-r,r]^3`, and `f<=M`. Such a box exists for every nonzero continuous nonnegative `f`. Lattice rounding of the real center `Rz_0` only changes constants for large `R`.

There are constants depending only on `f` and the fixed state such that, for every sufficiently large real `R`,

\[
C_R\asymp_f b_R^2R^3\chi_R,
\qquad \sup_i g_{R,i}\le C_f b_R\chi_R,
\qquad \inf_{i\in I_R}g_{R,i}\ge c_f b_R\chi_R,
\tag{SG26}
\]

where `I_R` is a lattice box of side comparable to `rR` inside the positivity box.

For the upper variance bound, sum the correlation row inside the source support and use SG19. For the lower bound, sum over `x` in a smaller positivity box and all `y=x+z` with `|z|<=rR/4`, keeping both source weights at least `b_R m`. This gives `c b_R^2 R^3 chi_{rR/4}` and SG19 gives SG26. The lower bound on `g` is the same one-row argument. For the global upper bound on `g`, if `i` is within a fixed multiple of `R` of the source, dominate the source differences by `Lambda_{cR}`. If `i` is farther, MMS bounds every correlation by `j(LR)` up to a fixed adjustment of `L`; then `R^3 j(LR)<=C chi_R`, again by SG19 and the lower radial comparison. Thus the supremum really is over all lattice sites, not just the observation box.

Consequently

\[
\sup_i h_{R,i}\le C_f\chi_R/R^3,
\qquad
h_{R,i}\asymp_f\chi_R/R^3\quad(i\in I_R).
\tag{SG27}
\]

The original infrared bound `G(x)<=C/(1+|x|)` gives `chi_R<=CR^2`. Hence

\[
\boxed{\sup_i\frac{\mu(X_R\sigma_i)^2}{\mu(X_R^2)}\le C_f/R.}
\tag{SG28}
\]

This is the compact-source analogue that direction.md explicitly left to be checked. Combining it with WO38 shows that a positive `A_R` requires `||G_{I_R}||op>=cR` for these sources as well. In particular every bounded-spin-covariance observation family loses the original signal.

## 6. Sharp physical-box signal criterion

Let `J_R` be any observation set contained in a fixed physical-size box, meaning a translate of `Lambda_{L_obs R}` with distance `O(R)` from the source. If it contains the positivity box `I_R` from SG26, then

\[
\boxed{
c_f\frac{\chi_R^2}{R^3B_R}
\le\mathcal A_{J_R}
\le C_{f,L_{obs}}\frac{\chi_R^2}{R^3B_R}.
}
\tag{SG29}
\]

The upper bound holds for every subset of the containing physical box, even when it does not contain the positivity box. The constants are uniform for all sufficiently large real `R`.

**Lower bound.** Set `v=1_{I_R}` in SG3. By SG27 its numerator is bounded below by `c chi_R^2`, whereas its denominator is at most `|I_R| B_{cR}<=C R^3 B_R`. Alternatively, the explicit uniform strengths `u_i=B_{cR}^{-1/2}` on `I_R` are feasible by the row-sum bound and attain this order directly.

**Upper bound.** For any `v>=0` supported in the containing physical box, SG27 and SG20 applied to `H=G^2` give

\[
(h_R^Tv)^2\le C_f(\chi_R/R^3)^2(\sum v_i)^2,
\qquad
v^TKv\ge c_{L_{obs}}(B_R/R^3)(\sum v_i)^2.
\tag{SG30}
\]

Take the supremum in SG3. This upper bound covers every diagonal allocation and every sampling pattern inside the box. It explains precisely which collective two-point input is needed: the source susceptibility must be comparable to `sqrt(R^3 B_R)`, not merely divergent.

For each fixed `R`, source and observation supports are finite. The algebraic identities arise already in finite free boxes and pass by convergence of their finite moments. The translation-invariant geometric estimates are then statements in the prescribed infinite-volume state. Nothing here exchanges a varying `R` with an unproved finite-volume scaling limit.

## 7. Conditional power threshold, including distant observations

The following paragraph is a diagnostic under an additional hypothesis, not a proved critical Ising estimate. Suppose, with constants independent of `x`,

\[
c(1+|x|)^{-\alpha}\le G(x)\le C(1+|x|)^{-\alpha},
\qquad 0<\alpha<3.
\tag{SG31}
\]

Let `A_infty(R)` be the supremum of `A_I` over all finite observation sets, with no spatial-range restriction. Then

\[
\boxed{
\mathcal A_\infty(R)\asymp
\begin{cases}
1,&0<\alpha<3/2,\\
1/\log R,&\alpha=3/2,\\
R^{3-2\alpha},&3/2<\alpha<3.
\end{cases}}
\tag{SG32}
\]

The lower bounds follow from SG29 and the elementary asymptotics of `chi_R,B_R`. For the upper bound, the compact-source convolution gives

\[
h_{R,i}\le C R^{-\alpha}
\left(1+|i-Rz_0|/R\right)^{-2\alpha}.
\tag{SG33}
\]

Indeed `C_R` is comparable to `b_R^2 R^{6-alpha}`; near the source `g_i<=C b_R R^{3-alpha}`, while at distance `s>>R`, `g_i<=C b_R R^3 s^{-alpha}`. Partition all sites into a central box and dyadic annuli of radii comparable to `2^kR`. Let `m_k` be the mass of a nonnegative trial vector on the `k`th piece. Drop positive cross-piece terms from its `K` energy and apply SG20 to each piece. Cauchy--Schwarz then gives

\[
\frac{(h_R^Tv)^2}{v^TKv}
\le C R^{3-2\alpha}
\sum_{k\ge0}\frac{2^{(3-4\alpha)k}}{B_{2^kR}}.
\tag{SG34}
\]

If `alpha<3/2`, `B_s` is comparable to `s^{3-2alpha}`, and the sum reduces to a convergent geometric series `sum 2^{-2alpha k}`. At `alpha=3/2`, `B_s` is comparable to `log s`, giving `C/log R`. For `alpha>3/2`, `B_s` stays between fixed positive constants and the sum is geometric. This proves SG32 uniformly over every finite observation set. In particular, arbitrarily distant observations cannot recover a positive optimized signal in the marginal or faster-decay regime of SG31.

The original problem's formal dimension is `Delta_sigma=alpha/2`. SG32 therefore identifies the overlap signal threshold `Delta_sigma=3/4` under SG31. It does not prove the original model has a power law or select its exponent.

## 8. A weaker record-scale sufficiency statement

The all-scale two-sided bound SG31 can be weakened if an unbounded sequence of scales suffices. Write `j(n)=G(n e_1)`. Suppose for some `a<3/2`,

\[
\sup_n (n+1)^a j(n)=\infty.
\tag{SG35}
\]

There are arbitrarily large record values `R` for this sequence, and at such a value

\[
j(r)\le\left(\frac{R+1}{r+1}\right)^a j(R),\qquad0\le r\le R.
\tag{SG36}
\]

MMS and shell counting imply

\[
B_R\le C_a R^3 j(R)^2,\qquad
\chi_R\ge c R^3j(R).
\tag{SG37}
\]

The sum for the first bound converges with the required order because `2-2a>-1`. The second follows by summing the MMS lower bound on `Lambda_{R/3}`. Thus SG29 yields `A_{J_R}>=c_{f,a}>0` along an unbounded sequence of integer scales.

If a critical axis exponent exists with `j(n)=n^{-alpha+o(1)}` and `alpha<3/2`, SG35 follows by choosing `alpha<a<3/2`. Exponent existence alone with strict inequality thus gives a selected-scale signal floor, but this argument does not give all large real scales. For all-scale sufficiency, it is enough to assume the uniform relative bound SG36 with a fixed multiplicative constant for all `r<=R` and all large `R`; that stronger regularity is an extra input.

## 9. Public input and exact remaining task

The primary paper [Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2) was consulted directly. Its footnote 1 states the MMS comparison used in SG17; equation (1.6) gives the original infrared upper bound. Theorem 1.3 is the near-critical lower inequality, Theorem 1.5 proves `eta<=1/2` if the exponent exists in dimension three, and Theorem 1.8 proves divergence of the critical bubble. Remark 1.9 gives `B_{16n}^2>=c log n` in dimension three. These public inputs do not give a strict `eta<1/2`, an all-scale bound on the ratio in SG29, or SG31. In particular bubble divergence alone cannot be replaced by the required positive ratio.

The frozen [GA manuscript](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md) was read in full. GA15--GA20 are the adopted signal definition, feasible covariance condition, and Gaussian odd projection/physical-deficit interface. They do not contain the optimization SG3 or the compact-source geometric criterion SG29. WO33--WO38 supply the previous Schur obstruction, to which SG28 adds the separately justified compact-source factor.

For the chosen dense physical observation class, the two independent remaining estimates can now be written without allocation ambiguity:

\[
\inf_{R\ge R_0}\frac{\chi_R^2}{R^3B_R}>0,
\qquad
\operatorname{Var}E[X_R^2/C_R\mid Y(t)]\le L t^2\mathcal A_{J_R}
\quad(0\le t\le t_0),
\tag{SG38}
\]

with the second inequality using the exact optimizer, or a uniformly comparable explicitly specified allocation, under its actual output law. A useful first success could retain an explicitly unbounded scale set instead of all `R`. Neither inequality is paid by the results in this note. The first is now a two-point concentration problem; the second remains the genuine collective posterior problem. Their simultaneous closure, followed by the remaining nondegeneracy and field-limit obligations, is still required.

