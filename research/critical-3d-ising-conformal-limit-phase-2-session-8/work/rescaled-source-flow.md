# Extensive physical scores and their source counterterm under scalar decimation

Date: 2026-10-28 (America/Los_Angeles). Research snapshot:
`b5775d1ec486153a2fba37a7ec23cbb7b6e922b5` on `main`.
The root AGENTS and this unit's complete ENTRY were read. This is a
forward exploratory derivation, not an independent audit or a claim
that the conformal scaling-limit problem is solved.

## 1. Outcome and adopted scope

An extensive finite-range density score has a changing-kernel response
that can be paid without its total oscillation. For an exact scalar
decimation of fixed period L, the response of the hidden conditional
source is an explicit **linear source counterterm** plus an error
bounded by a constant times the squared microscopic source norm:

\[
 \dot\Gamma_F(w;\eta)
 =\sum_{x\in V}w_x a_{F,x}(\eta)+\mathcal E_F(w;\eta),\qquad
 \sup_\eta|\mathcal E_F(w;\eta)|
 \le \tfrac12 C_{L,R}M\sum_xw_x^2.
 \tag{RS1}
\]

Here F is a sum of local densities of range R and sup norm at most M.
The constant is independent of the number of those densities, the
ambient finite volume, the retained record, and every real linear
source background. The coefficients a are bounded exponentially
quasilocal functions of the retained record. If F is even, they are
odd, whereas the retained density score is even.

After grouping the counterterm into L-cells and genuinely changing the
physical mesh from a to La, the additional deterministic smooth-source
error is O(C_L M L b(a) a^(-2)). For b(a)<=C a^(9/4), the two paid
errors are therefore

\[
 O_{L,R,f}\bigl(M[a^{3/2}+L a^{1/4}]\bigr).
 \tag{RS2}
\]

At a proposed normalization b(a)=c a^(3-Delta), with Delta<1, they are
O(M[a^(3-2Delta)+L a^(1-Delta)]). These are summable at geometric
meshes for every fixed L. No existence or tightness at that proposed
normalization is inferred.

The retained action score and the odd source counterterm remain. The
counterterm is not asserted to be a scalar multiple of the retained
spin, and the retained action score is not shown to contract. Thus RS1
pays a previously uncontrolled part of the actual density tangent,
rather than supplying O1 by dropping the changing kernel.

The essential imported result is session 2's fixed-period hidden mass
bound [HF13][HF]. Its proof depends on the local current-surgery input
and periodic sharpness stated there. This manuscript adopts that
exploratory dependency in its exact scope; it does not upgrade it to
an independently established theorem. The already existing scalar
source-flow and source-experiment estimates [SD9--SD18][SD], and the
inverse-pressure transfer [DT14--DT23][DT], are not rederived here.

## 2. Actual finite-volume conditional setup

Fix L>=2 and retain the original spins at L Z^3. Let V be a finite
subset of the hidden graph

\[
 \Omega_L=\mathbb Z^3\setminus L\mathbb Z^3.
\]

At a retained record eta and any additional original-spin boundary
prescription, K_eta is the actual Ising law on V. Its hidden pair
couplings lie in [0,beta_c]; its fields can be arbitrary real numbers.
Record-induced fields and further real source backgrounds are included
in these fields. All comparisons below are uniform over those choices.

Write the local perturbation as

\[
 F=\sum_{u\in I} f_u,\qquad
 \operatorname{supp}f_u\subseteq B_R(u),\qquad
 \sup_u\|f_u\|_\infty\le M,
 \tag{RS3}
\]

where I is a finite set of original lattice sites, with at most one
density at each site. Several interaction terms may be grouped into
one f_u; M then bounds the corresponding local interaction density.
The f_u may depend on retained as well as hidden spins. At a fixed
record, their hidden support is contained in V intersect B_R(u).
Densities with no hidden dependence contribute no kernel derivative.
No sign, monotonicity, or pair-interaction assumption is imposed on F.
In particular F can be a signed even multispin score. The initial law
K_eta, not its finite nonzero F-tilt, is the pair Ising law used below.

HF13 supplies a symmetric common zero-field majorant G_L(x,y), with
G_L(x,x)=1, and finite chi_L,xi_L>=1, such that finite hidden graphs,
bond reductions, and further pins obey the same pin-influence and
covariance bounds, and

\[
 \sup_x\sum_yG_L(x,y)\le\chi_L,\qquad
 \sup_x\sum_{|x-y|_1\ge r}G_L(x,y)
 \le\chi_L e^{-r/\xi_L}\quad(r\ge0).
 \tag{RS4}
\]

One can use the infinite-volume zero-field hidden covariance or the
periodic dominating model in HF13. Distances are ambient lattice
distances. No intrinsic-distance statement is needed.

## 3. From spin pinning to local-function mixing

We give the short deduction needed to handle general local scores.
Ding--Song--Sun Theorem 1.1 implies that changing a single pinned spin
at y from - to + changes the mean of a hidden spin at x by at most
2 G_L(x,y). All other pinned spins are held fixed. Deleting them gives
another hidden subgraph with induced real fields, so RS4 still applies.

The monotone coupling of the two conditional laws consequently has
disagreement probability at x at most G_L(x,y). If U is a bounded
function supported on A, changing its expectation costs at most
2 ||U||_infinity times the sum of these probabilities over A. Telescope
the pins in a second finite set B. Conditioning first on B and using
the range bound for the resulting conditional expectation gives the
convenient, nonoptimized inequality

\[
 |\operatorname{Cov}_K(U,V_0)|
 \le4\|U\|_\infty\|V_0\|_\infty
         \sum_{x\in A,y\in B}G_L(x,y),
 \tag{RS5}
\]

for V_0 supported on B. This is initially proved for disjoint supports.
For overlapping supports the trivial covariance bound and G_L(x,x)=1
give the same inequality. In particular, with d=dist(A,B),

\[
 |\operatorname{Cov}_K(U,V_0)|
 \le4\|U\|_\infty\|V_0\|_\infty
       \min\{|A|,|B|\}\chi_L e^{-d/\xi_L}.
 \tag{RS6}
\]

The proof uses only single-spin pinning, monotone coupling and the
entrywise zero-field comparison. It does not assert a signed Loewner
comparison at arbitrary fields, and it does not require a Dobrushin
row norm smaller than one.

## 4. A summable three-point kernel for an extensive local score

For any three bounded variables A,B,C,

\[
 \kappa(A,B,C)
 =\operatorname{Cov}(A,BC)
   -E B\operatorname{Cov}(A,C)
   -E C\operatorname{Cov}(A,B).
 \tag{RS7}
\]

Use this identity with each of f_u,sigma_x,sigma_y as the isolated
variable. If S_u is the hidden support of f_u, define

\[
 d_* =\max\{\operatorname{dist}(S_u,\{x,y\}),
             \operatorname{dist}(x,S_u\cup\{y\}),
             \operatorname{dist}(y,S_u\cup\{x\})\}.
\]

RS6 bounds the three versions of RS7 by
16 ||f_u||_infinity chi_L exp(-d_*/xi_L). Empty S_u gives zero.
Let

\[
 D(u,x,y)=\max\{|u-x|_1,|u-y|_1,|x-y|_1\}.
\]

Among three points with diameter D, some point is at distance at least
D/2 from the other two. Replacing u by S_u loses at most R. Hence
d_*>=D/2-R and

\[
 |\kappa_K(f_u,\sigma_x,\sigma_y)|
 \le16\|f_u\|_\infty\chi_L e^{R/\xi_L}
                         e^{-D(u,x,y)/(2\xi_L)}.
 \tag{RS8}
\]

This includes coincident spin positions and overlapping supports.
It is a three-point connected bound deduced from the actual all-record
mixing estimate, not an assumed CFT three-point asymptotic.

Put S(t)=sum_{z in Z^3} exp(-|z|_1/t), which is at most C(1+t)^3.
Since D(u,x,y)>=(|x-u|_1+|x-y|_1)/2, summing RS8 gives

\[
 \sup_x\sum_y|\kappa_K(F,\sigma_x,\sigma_y)|
 \le M C_{L,R},\qquad
 C_{L,R}=16\chi_L e^{R/\xi_L}S(4\xi_L)^2.
 \tag{RS9}
\]

Indeed the left side is bounded by the sum of the absolute local
cumulants, and the u,y sums factor after the displayed diameter bound.
The same bound holds for column sums. The Schur estimate therefore
proves, for arbitrary signed coefficient vectors w,v,

\[
 |\kappa_K(F,\sigma(w),\sigma(v))|
 \le M C_{L,R}\|w\|_2\|v\|_2.
 \tag{RS10}
\]

There is no factor |I|. This is the improvement over applying a bound
with osc(F) to an extensive perturbation. The hidden mass constants
remain period dependent.

## 5. The changing conditional kernel, kept explicitly

Define K_{t,eta}=e^(tF)K_eta/K_eta(e^(tF)). For a source W=sigma(w)
on the hidden spins, put

\[
 \Gamma_{t,w}(\eta)=\log K_{t,\eta}(e^W),\qquad
 \dot\Gamma_F(w;\eta)
 =\left.\partial_t\Gamma_{t,w}(\eta)\right|_{t=0}.
\]

Exact differentiation gives

\[
 \dot\Gamma_F(w;\eta)=K_{\eta,w}F-K_\eta F,
 \qquad
 a_{F,x}(\eta)=\operatorname{Cov}_{K_\eta}(F,\sigma_x),
 \tag{RS11}
\]

where K_{eta,w}=e^W K_eta/K_eta(e^W). Along the real source path
s w, differentiation twice gives

\[
 \frac{d^2}{ds^2}K_{\eta,sw}F
 =\kappa_{K_{\eta,sw}}(F,W,W).
\]

Every law on this path still has the original hidden pair graph and
only a changed real field. RS10 therefore applies uniformly in s.
Taylor's integral formula, with weight 1-s, proves RS1. No expansion
in t beyond its first derivative, and no smallness restriction on w,
is used in this estimate. Small microscopic w makes its paid error
small; the coefficient a itself can carry an order-one field response.

For later use, RS6 also gives

\[
 \sup_{\eta,x}|a_{F,x}(\eta)|
 \le M A_{L,R},\qquad
 A_{L,R}=4\chi_L e^{R/\xi_L}S(\xi_L).
 \tag{RS12}
\]

The sum defining a has an infinite-volume limit for any uniformly
bounded local-density family: sum_u Cov(f_u,sigma_x) is absolutely
convergent in the massive conditional law. This does not assert that
the unconditioned extensive F or its critical source response has an
infinite-volume limit.

## 6. Quasilocality and parity of the two output scores

The coefficient a retains its complete record dependence. It is
nevertheless exponentially quasilocal, with explicit dependence on
the imported mass constants. For a single retained-site flip at y,
split the change of Cov_K(F,sigma_x) into the explicit change of the
f_u and the change of the conditional fields.

Only densities with |u-y|_1<=R change explicitly. RS6 bounds that
part by
8 M chi_L |B_R| exp(2R/xi_L) exp(-|x-y|_1/xi_L).
The field change is 2 beta_c at each of at most six hidden neighbors
z of y. Integrate its derivative kappa(F,sigma_x,sigma_z). The
unsummed version of RS8 yields

\[
 |\kappa_K(F,\sigma_x,\sigma_z)|
 \le16M\chi_L e^{R/\xi_L}S(4\xi_L)
                                  e^{-|x-z|_1/(4\xi_L)}.
\]

Consequently there is a displayed finite choice

\[
 B_{L,R}=8\chi_L|B_R|e^{2R/\xi_L}
   +192\beta_c\chi_L e^{(R+1/4)/\xi_L}S(4\xi_L)
\]

for which

\[
 |a_{F,x}(\eta^y)-a_{F,x}(\eta)|
 \le M B_{L,R}e^{-|x-y|_1/(4\xi_L)}.
 \tag{RS13}
\]

Telescoping over all changes outside radius r gives a tail bounded by
M B_{L,R} S(8 xi_L) exp(-r/(8 xi_L)). This also supplies an all-record
version of the infinite conditional coefficient.

For the retained action score, set g_u(eta)=K_eta f_u(eta). It has
sup norm at most M. The same direct-change and field-interpolation
argument, now using only RS6, gives

\[
 |g_u(\eta^y)-g_u(\eta)|
 \le 2M\mathbf1_{\{|u-y|_1\le R\}}
 +48\beta_cM\chi_L e^{(R+1)/\xi_L}e^{-|u-y|_1/\xi_L}.
 \tag{RS14}
\]

Thus the extensive retained score sum_u g_u has a bounded-density
quasilocal representation. One may telescope each g_u against records
fixed outside successive ambient balls to obtain a complete local
potential with exponentially summable diameter weights. Such a
representation keeps every generated many-spin term. Its constants
depend on L and R; no small norm is asserted.

At zero field with free boundary, suppose each f_u is even under the
simultaneous flip of hidden and retained spins. Then

\[
 g_u(-\eta)=g_u(\eta),\qquad
 a_{F,x}(-\eta)=-a_{F,x}(\eta).
 \tag{RS15}
\]

This follows by flipping the hidden conditional law along with the
record. Even total F can be represented by even densities by replacing
each density with its spin-flip symmetrization. Arbitrary fixed real
backgrounds preserve the bounds but generally remove this parity.

These statements provide a concrete tangent class produced by an
actual local perturbation: an even quasilocal action density together
with an odd quasilocal observable density. They do not identify its
critical subspace with a finite list of magnetic, thermal and
normalization directions.

## 7. Genuine mesh change and a uniform smooth-source error

For physical mesh a use w_x=b(a)f(ax), with b(a)>0. Fix, for example,

\[
 \mathcal N(f)=\sup_{z\in\mathbb R^3}(1+|z|)^6
                        (|f(z)|+|\nabla f(z)|)<\infty.
\]

The estimates below are uniform over a bounded N-ball. For a<=1,
lattice summation gives sum_x w_x^2<=C b(a)^2 a^(-3) N(f)^2.
Partition the original lattice into the exact cells
B_z=Lz+{0,...,L-1}^3 used by scalar decimation, and define

\[
 \bar a_{F,z}(\eta)=L^{-3}
       \sum_{x\in B_z\cap V}a_{F,x}(\eta),\qquad
 \|\bar a_{F,z}\|_\infty\le M A_{L,R}.
 \tag{RS16}
\]

Then the coarse source counterterm at physical mesh La is

\[
 C_{F,a,L}(f;\eta)
 =L^3b(a)\sum_z f(aLz)\bar a_{F,z}(\eta).
 \tag{RS17}
\]

Both the factor L^3 and the physical mesh La are specified. The
observable at a coarse site is the odd quasilocal density bar a; it
is not silently replaced by eta_z.

If aL<=1, the mean-value theorem and RS12 show

\[
 \begin{aligned}
 \sup_\eta\left|
   \sum_{x\in V}b(a)f(ax)a_{F,x}(\eta)
       -C_{F,a,L}(f;\eta)\right|
 &\le C M A_{L,R} Lb(a)a^{-2}\mathcal N(f),\\
 \sup_\eta|\dot\Gamma_F(w;\eta)-C_{F,a,L}(f;\eta)|
 &\le C M\left[
 C_{L,R}b(a)^2a^{-3}\mathcal N(f)^2
 +A_{L,R}Lb(a)a^{-2}\mathcal N(f)\right].
 \end{aligned}
 \tag{RS18}
\]

For the first line, each displacement inside a cell is at most 3L in
l1 distance. The weighted gradient bound is stable along its physical
segment when aL<=1; summing its envelope costs C a^(-3). This is a
deterministic uniform-record estimate. The second line combines it
with RS1.

At pressure normalization the adopted magnetic-pressure bound gives
b(a)<=C a^(9/4), proving RS2. At b(a)=c a^(3-Delta), RS18 gives

\[
 C_{L,R,f,c}M
       [a^{3-2\Delta}+L a^{1-\Delta}],\qquad \Delta<1.
 \tag{RS19}
\]

For any fixed L and a_n=a_0 rho^n with 0<rho<1, these errors have
finite sum. For growing L(a), RS18 is the exact condition that must
be paid; no useful polynomial growth bound on C_{L,R} or A_{L,R}
has been imported. A slow qualitative diagonal is possible because
the constants are finite at each fixed period, but it does not prove
scale-uniform strong-law dynamics.

## 8. Full response identity and finite physical interpolation

Let mu be the actual finite original Ising law, T its retained map,
nu=T_*mu and K its conditional kernel. For a full linear source X_w,
including its retained part, put Gamma_w=log K(e^(X_w)). Define

\[
 g_F=KF-\mu F,\qquad
 d\nu^{\Gamma_w}=\frac{e^{\Gamma_w}}{\nu(e^{\Gamma_w})}\,d\nu.
\]

The exact changing-kernel identity OQ9 in the companion
[observable-quotient note][OQ] gives

\[
 \mathcal L_{\mu,F}(w)
 =\nu^{\Gamma_w}(g_F)-\nu(g_F)
   +\nu^{\Gamma_w}(\dot\Gamma_F(w)).
 \tag{RS20}
\]

Using RS18 therefore proves

\[
 \boxed{
 \left|\mathcal L_{\mu,F}(b(a)f(a\cdot))
 -\{\nu^{\Gamma_w}(g_F)-\nu(g_F)}
 -\nu^{\Gamma_w}(C_{F,a,L}(f))\right|
 \le \epsilon_{a,L,R,f}M,
 }
 \tag{RS21}
\]

where epsilon is the bracket in RS18, including its absolute constant.
This is a density-perturbation response estimate, uniform in ambient
volume. It keeps the exact sourced retained law; no comparison with
an independently chosen coarse law is hidden in the notation.

There is a finite two-law version on a legitimate pair-Ising path.
Let mu_t, 0<=t<=1, be a differentiable family of original finite pair
Ising laws whose hidden couplings stay in [0,beta_c]. Its score
F_t=partial_t H_t is assumed to have range R and local-density bound
M(t), with integral M(t)dt finite. All record-induced real fields are
allowed. Differentiate log mu_t(e^(X_w)) and apply RS21 at each t.
After integration, the log-MGF difference is

\[
 \begin{aligned}
 \log\mu_1(e^{X_w})-\log\mu_0(e^{X_w})
 =\int_0^1\bigl[
   \nu_t^{\Gamma_{t,w}}(g_{F_t,t})-\nu_t(g_{F_t,t})
   +\nu_t^{\Gamma_{t,w}}(C_{F_t,a,L,t}(f))\bigr]dt
   +\mathfrak R,\\
 |\mathfrak R|\le\epsilon_{a,L,R,f}\int_0^1M(t)\,dt.
 \end{aligned}
 \tag{RS22}
\]

The path need not be critical. An arbitrary finite multispin tilt is
not covered by RS22, because HF13 has not been proved along that path.
For such a score RS21 remains a valid derivative at the original
pair-Ising law. In particular evenness alone cannot justify integrating
the bound through a multispin interpolation.

For nested exact decimations, the retained score satisfies the exact
tower relation E[E[F|R_L]|R_(LM)]=E[F|R_(LM)]. At any fixed terminal
period, RS21 may be applied directly with that period and the same
original local-density F. This avoids accumulating an artificial
factor equal to the number of integrations. The constants are those
of the terminal hidden graph, not those of the first round.

## 9. What is now paid and what remains

Previously the general fiber-score estimate carried osc(F), which can
be proportional to the ambient volume. RS9 replaces it by a local
density norm and yields a source-square error for the actual extensive
physical tangent. RS18 additionally pays the genuine physical mesh
change in its odd source counterterm. This is useful for thermal and
finite-range multispin tangent directions, and for matching a local
effective-action perturbation to its observable renormalization.

The two unsuppressed terms in RS21 have deliberately been retained.
The first is the response of the true coarse critical law to its even
quasilocal action score. The second is a full odd quasilocal observable
whose relation to the magnetic direction has not been proved. Either
can contain the difficult scaling information. Their estimates require
the strong retained-law evolution; neither a small hidden remainder
nor parity supplies a strict transverse contraction.

RS21 is uniform at finite volume. It does not assert convergence of
the separate retained critical responses when that volume tends to
infinity. It does not construct density-space projections Pi, establish
entry into an invariant RG neighborhood, choose an exponent, or prove
non-Gaussianity or conformal covariance. It identifies the precise
remaining pair of retained response objects after a paid, actual
source-and-density tangent transformation.

## 10. Sources

- [HF13--HF16][HF], source blob
  `3e7948838f2947970c6559d6a148845fc96e2a71`: adopted fixed-period
  hidden-graph mass, arbitrary-real-field scope, exact conditional
  kernels, and terminal-period recanonicalization. Its local-surgery
  and periodic-sharpness dependencies remain part of the assumption.
- Ding--Song--Sun, [Theorem 1.1][DSS]: single-spin pin influence with
  arbitrary real fields on the same finite ferromagnetic graph. The
  primary text was read for this use. RS5--RS10 are deductions here.
- [Scalar decimation][SD], SD9--SD18: already established source-flow
  and full source-experiment estimates, expressly distinguished from
  the changing-density tangent estimate here.
- [Decimation drift transfer][DT], DT14--DT23: existing physical-mesh
  and inverse-pressure conventions; no new normalizer theorem is
  claimed in this manuscript.
- [Observable quotient][OQ], OQ8--OQ9: the exact kernel derivative and
  full response identity. RS21 pays its previously extensive factor
  under the new local-density and fixed-period mass hypotheses.

[HF]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md
[SD]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-scalar-decimation.md
[DT]: ../../critical-3d-ising-conformal-limit-phase-2-session-6/work/decimation-drift-transfer.md
[OQ]: observable-quotient.md
[DSS]: https://arxiv.org/html/2107.09243v3
