# Magnetic pressure as an exact source-growth interface

Date: 2026-10-27. Branch: source-growth. Scope: the original nearest-neighbor
ferromagnetic Ising model and its prescribed infinite-volume free state; no
claim of a solution of the full scaling-limit problem.

The repository `AGENTS.md`, this unit's `ENTRY.md`, `input/problem.md`, and
`input/README.md` were read in full before this work. Relevant Frontier entries
were read selectively. The frozen Phase 1 source
`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/source-audit.md`
was read at commit `ad44e35149b82033b1705c47aabe30227b469c73`.
That source already proves the constant-block pressure comparison and records
the missing matching pressure amplitude. The additions developed here are the
arbitrary-source comparison, its sharp scalar criterion, pressure-inverse
normalization with compactness and moment transfer, and the finite plus-box
interface below. No novelty relative to the mathematical literature is claimed.

## 0. Results and limitations

Write (P(h)=p(h)-p(0)) for the homogeneous magnetic pressure increment, with
the magnetic field (h) appearing directly in the Gibbs exponential. For every
finitely supported real lattice source (h_x), the following bound holds:

\[
 \log\mathbb E_{\mu_{\beta_c}^{\mathrm f}}
       \exp\!\left(\sum_xh_x\sigma_x\right)
 \leq \sum_x P(|h_x|).
 \tag{SG1}
\]

This follows from single-site chessboard estimates on dyadic tori, followed by
a positive-source GKS comparison with free boxes. It is stronger than replacing
the source by its maximum on a containing box.

For arbitrary normalizers (b_a>0), define

\[
 \Phi_a(f)=b_a\sum_x\sigma_xf(ax),\qquad
 K_a=a^{-3}P(b_a).
 \tag{SG2}
\]

Convexity and GHS turn the *one-number* premise

\[
 K:=\sup_{a\in\mathcal A}K_a<\infty
 \tag{SG3}
\]

into the discrete source bound

\[
 \log\mathbb E e^{t\Phi_a(f)}
 \leq K\left(|t|\|f\|_{1,a}+t^2\|f\|_{2,a}^2\right),
 \quad
 \|f\|_{r,a}^r=a^3\sum_x|f(ax)|^r.
 \tag{SG4}
\]

Every distributional subsequential limit therefore has the Laplace bound
required in the proposed RP1 application. At the *prelimit*, with discrete
norms and all finitely supported lattice profiles, (SG3) is also necessary up
to a universal constant. This equivalence must not be asserted for a
limit-only premise: thermodynamic and ultraviolet limits need not commute.

There is an unconditional way to arrange (SG3):

\[
                 b_a=P^{-1}(a^3).
 \tag{SG5}
\]

It gives tightness in \(\mathcal S'(\mathbb R^3)\), uniformly bounded moments
of every fixed smeared observable, and all mixed-moment convergence along
every convergent subsequence. Its limits obey

\[
 \log\mathbb E e^{t\Phi(f)}
 \leq |t|\|f\|_1+t^2\|f\|_2^2.
 \tag{SG6}
\]

**Unpaid:** a nonzero limit, a unique limit without subsequences, and the
required pure power (b_a=c a^{3-\Delta_\sigma}). The normalization (SG5)
does not discharge any of those obligations. If pressure is regularly varying
at zero with index (p<2), every *nonzero* such limit is non-Gaussian; see
Section 6. Regular variation itself is not established here for the target.

## 1. Thermodynamic conventions and elementary pressure properties

On a finite graph with nonnegative couplings, set

\[
 Z_J(\mathbf h)=\sum_\sigma
 \exp\left(\sum_{\{x,y\}}J_{xy}\sigma_x\sigma_y+
                 \sum_xh_x\sigma_x\right).
\]

For the cubic lattice (J_{xy}=\beta_c\) on nearest-neighbor edges. The
finite-range thermodynamic limit defines

\[
 P(h)=\lim_{L\to\infty}|\Lambda_L|^{-1}
       \log\frac{Z^{\mathrm f}_{\Lambda_L}(h)}
                    {Z^{\mathrm f}_{\Lambda_L}(0)}.
 \tag{SG7}
\]

Free and periodic boundaries give the same limit: the logarithm of either
partition function changes by at most the total absolute coupling across the
changed boundary edges, which is (O(L^2)).

(P) is even, convex, (P(0)=0), and (0\leq P(h)\leq |h|). GKS
comparison to independent spins gives

\[
                    P(h)\geq\log\cosh h.
 \tag{SG8}
\]

In particular (P) is continuous, strictly increasing on ([0,\infty)),
and unbounded. Thus (SG5) exists and tends to zero with (a\downarrow0).

For a finite torus let (P_L) denote the analogous pressure increment per
site. GHS implies that its homogeneous magnetization (M_L=P_L') is concave
for (h\geq0), with (M_L(0)=0). Hence

\[
 P_L(h)=\int_0^hM_L(s)\,ds\geq\frac h2 M_L(h),
\]

so (P_L(h)/h^2) is nonincreasing. Passing the resulting inequalities to the
thermodynamic limit avoids differentiating (P) at zero. Convexity supplies
the complementary small-dilation bound. For (b>0), (s\geq0),

\[
 P(bs)\leq P(b)\begin{cases}s,&0\leq s\leq1,\\s^2,&s\geq1.
                         \end{cases}
 \leq P(b)(s+s^2).
 \tag{SG9}
\]

No critical exponent, polynomial decay, or pressure regular-variation
assumption enters (SG9).

## 2. Exact finite-torus chessboard inequality

Take \(T_L=(\mathbb Z/L\mathbb Z)^3\), with dyadic (L\geq4), and its
zero-field nearest-neighbor Ising measure. It is reflection positive across
bond planes. Explicitly, a crossing edge contributes

\[
 e^{\beta_c\sigma_x\sigma_{\theta x}}
 =\cosh\beta_c\,
   (1+\tanh\beta_c\,\sigma_x\sigma_{\theta x}),
\]

a sum of reflected products with nonnegative coefficients. The internal
weights also split into reflected halves. This gives a positive semidefinite
reflection bilinear form and therefore its Cauchy--Schwarz inequality.

For nonnegative single-site observables (F_x(\sigma_x)), repeat this
Cauchy--Schwarz inequality along the dyadic subdivisions in each coordinate.
The single-site chessboard estimate is

\[
 \mathbb E_{T_L}\prod_{x\in T_L}F_x(\sigma_x)
 \leq\prod_{x\in T_L}
 \left[\mathbb E_{T_L}\prod_{y\in T_L}F_x(\sigma_y)
                                                    \right]^{1/|T_L|}.
 \tag{SG10}
\]

The successive reflections disseminate each original site observable over
the entire torus; every original site appears with final exponent
(1/|T_L|). A scalar spin is unchanged by the reflection. Taking
(F_x(\sigma)=e^{h_x\sigma}>0) gives, for arbitrary signed (h_x),

\[
 \log\frac{Z_{T_L}(\mathbf h)}{Z_{T_L}(0)}
       \leq\sum_{x\in T_L}P_L(h_x).
 \tag{SG11}
\]

This is the exact finite-lattice inequality used below. In particular its
right side contains the homogeneous pressure at each local source value;
there is no boundary-area error and no covariance-operator norm.

## 3. Passage to the specified infinite free state

Fix a finite source support before taking enclosing volumes to infinity.
At zero field, all spin-product expectations are nonnegative by GKS. Expand

\[
 e^{\sum_xh_x\sigma_x}
 =\prod_x\cosh h_x\prod_x(1+\sigma_x\tanh h_x).
\]

Termwise absolute values show that replacing (mathbf h) by
(|\mathbf h|) can only increase its expectation.

For a nonnegative source, adding a ferromagnetic edge can only increase the
partition-function ratio. Indeed,

\[
 \partial_{J_{uv}}
 \log\frac{Z_J(\mathbf h)}{Z_J(0)}
 =\frac{\operatorname{Cov}_{J,0}
      (\sigma_u\sigma_v,e^{\sum_xh_x\sigma_x})}
          {\mathbb E_{J,0}e^{\sum_xh_x\sigma_x}}\geq0.
 \tag{SG12}
\]

The last inequality follows by the same product expansion and the second
GKS inequality for spin products. Enclose the fixed support in a dyadic free
box, add its periodic edges, and apply (SG11). Along a growing sequence of
such boxes, the free expectation tends to the state's defining local
expectation, while (P_L(s)\to P(s)) for each of the finitely many source
values. This proves (SG1).

For a Schwartz source, (sum_x|h_x|<\infty) at each fixed mesh. Truncate
the source and use bounded convergence, since the exponential is bounded
by (e^{\sum_x|h_x|}). By (SG9) the pressure sum is also finite. Thus
(SG1) holds for the sources in (SG2), including noncompact Schwartz tests.

### Sharpness among local source envelopes

For a rectangular box (B), the DLR conditional weight differs from the
free weight by a boundary interaction bounded by
(\beta_c|\partial_eB|). Therefore

\[
 e^{-2\beta_c|\partial_eB|}
 \frac{Z_B^{\mathrm f}(h)}{Z_B^{\mathrm f}(0)}
 \leq\mathbb E_\mu e^{hS_B}
 \leq e^{2\beta_c|\partial_eB|}
 \frac{Z_B^{\mathrm f}(h)}{Z_B^{\mathrm f}(0)}.
 \tag{SG13}
\]

Consequently, for a van Hove sequence of boxes,

\[
       |B|^{-1}\log\mathbb E_\mu e^{hS_B}\longrightarrow P(h).
 \tag{SG14}
\]

Any proposed separable bound
(\log\mathbb E e^{\sum h_x\sigma_x}\leq\sum_x Q(h_x)), valid for all
finite sources with (Q(0)=0), must satisfy (Q(h)\geq P(h)). Set
(h_x=h\mathbf1_B(x)) and use (SG14). Thus the local envelope in (SG1) is
sharp in this precise thermodynamic sense.

## 4. The exact normalized-pressure premise

Substitute (h_x=t b_a f(ax)) in (SG1), then use (SG9). This proves (SG4).
The slightly sharper envelope is

\[
 \log\mathbb E e^{t\Phi_a(f)}
 \leq K_a a^3\sum_x\max\{|t f(ax)|,t^2f(ax)^2\}.
 \tag{SG15}
\]

There is a converse with the correct quantifiers. Suppose for every mesh in
(\mathcal A) and every finitely supported lattice profile (u_x),

\[
 \log\mathbb E e^{b_a\sum_xu_x\sigma_x}
       \leq C a^3\sum_x(|u_x|+u_x^2).
 \tag{SG16}
\]

Taking (u_x=\mathbf1_B(x)), letting (B\uparrow\mathbb Z^3) at fixed
(a), and applying (SG14), gives (P(b_a)\leq2Ca^3). Hence

\[
 \text{(SG16) uniformly in (a,u)}\quad\Longleftrightarrow\quad
          \sup_a a^{-3}P(b_a)<\infty,
 \tag{SG17}
\]

up to the displayed constants.

It would be incorrect to replace the discrete norms in (SG16) by continuum
norms for *all* tests at a fixed mesh: a smooth spike can retain its value
at a lattice site while its continuum (L^1,L^2) norms tend to zero.
Continuum norms arise only after the mesh limit for each fixed test.

For the desired pure-power normalization (b_a=c a^{3-\Delta}), put

\[
                     p=\frac3{3-\Delta}.
\]

Since (a^3=(b_a/c)^p), (SG3) is precisely an upper bound

\[
                        P(b_a)\leq C b_a^p
 \tag{SG18}
\]

on the sampled small fields. If all sufficiently small real meshes are
included, this is the homogeneous pressure upper bound at every sufficiently
small positive field. The desired (Delta\in(1/2,1)) corresponds to
(p\in(6/5,3/2)). Thus this route does not produce the unknown exponent
or its matching amplitude for free.

For a law (Phi) already obtained as a limit, (SG3) is sufficient for
its Laplace growth. It is not proved necessary for that limit law: passing
to (Phi) first and then taking a large observation box reverses the two
limits in the necessity argument above.

## 5. Unconditional pressure-inverse normalization

Use (SG5), so (K_a=1). For real (f), put
(A_a=\|f\|_{1,a}), (B_a=\|f\|_{2,a}). Spin-flip symmetry and (SG4)
give, by Chernoff optimization,

\[
 \mathbb P\{|\Phi_a(f)|\geq A_a+r\}
          \leq2\exp\!\left(-\frac{r^2}{4B_a^2}\right),
 \qquad r\geq0.
 \tag{SG19}
\]

When (B_a=0), the source is zero and the claim is interpreted directly.
For (n\geq1), integration of this tail and Minkowski give the explicit
moment estimate

\[
 \|\Phi_a(f)\|_{L^n}
 \leq A_a+2B_a\,[2\Gamma(n/2+1)]^{1/n}.
 \tag{SG20}
\]

For example, the second-moment norm is at most (A_a+2\sqrt2 B_a).

For (0<a\leq1) and a Schwartz seminorm
(q_N(f)=\sup_x(1+|x|)^N|f(x)|), with (N>3), elementary cube comparison
gives

\[
            A_a+B_a\leq C_N q_N(f).
 \tag{SG21}
\]

Equations (SG20)--(SG21) give a uniform continuous quadratic bound on the
covariance and equicontinuity at zero of the characteristic functionals.
The nuclear-space tightness criterion therefore yields tightness of these
laws in (mathcal S'). Equivalently, dominate (q_N) by a sufficiently
strong Hermite-Sobolev norm, choose a stronger norm whose inclusion is
Hilbert--Schmidt, and sum the covariance estimates on an orthonormal basis.
This bounds a negative Hermite-Sobolev second moment uniformly; a further
compact inclusion gives tightness in (mathcal S').

Along any convergent subsequence, the vector
((\Phi_a(f_1),\ldots,\Phi_a(f_n))) converges in distribution. By (SG20)
all its coordinate moments of order (2n), and higher if needed, are uniformly
bounded. Hölder therefore makes the product
(\prod_{i=1}^n\Phi_a(f_i)) uniformly integrable. Its expectation converges
to the corresponding finite mixed moment of the limiting field. This proves
the full moment quantifier **along convergent subsequences**, not convergence
of the whole family.

For each fixed real Schwartz (f), discrete Riemann sums in (SG4) tend to
the continuum norms. Portmanteau applied to the nonnegative continuous
function (X\mapsto e^{tX(f)}) proves (SG6), without needing exponential
uniform integrability. The sharper integral envelope from (SG15) also passes.

### What this normalization does not accomplish

The identities (P(b_a)=a^3) concern homogeneous-field thermodynamic
pressure. They give no lower bound for the variance of one fixed compact
physical source. Nondegeneracy would require, for example,

\[
 \liminf_{a\downarrow0}
       b_a^2\sum_{x,y}f(ax)f(ay)G(x-y)>0
 \tag{SG22}
\]

for a specified nonzero nonnegative test. Neither (SG1) nor the definition
of (b_a) implies (SG22). The two-limit issue in Section 4 is exactly why
the homogeneous pressure identity cannot be substituted for this local
variance lower bound.

Under a separate power asymptotic (P(h)\sim A h^p), one obtains
(b_a\sim A^{-1/p}a^{3/p}). Under regular variation with a nonconstant
slowly varying factor, one generally gets an extra inverse slowly varying
normalization. Existence of an index does not establish the constant-amplitude
pure power required by the problem.

## 6. A regular-variation upgrade of the pressure normalization

Assume, only in this section,

\[
       \lim_{h\downarrow0}\frac{P(sh)}{P(h)}=s^p
       \quad\text{for every }s>0,
       \qquad 1\leq p<2.
 \tag{SG23}
\]

Let (b_a=P^{-1}(a^3)) and (Q_a(s)=P(b_as)/P(b_a)). The exact comparison
is now

\[
 \log\mathbb E e^{t\Phi_a(f)}
                  \leq a^3\sum_xQ_a(|t f(ax)|).
 \tag{SG24}
\]

The (Q_a) are nondecreasing and converge pointwise to the continuous
function (s^p), including at zero. A finite grid and monotonicity give
uniform convergence on each compact (s)-interval. The uniform bound
(Q_a(s)\leq\max(s,s^2)) controls the spatial Schwartz tails. First
truncate to a fixed physical box, use uniform convergence and Riemann sums,
and then remove the truncation. The right side of (SG24) tends to

\[
                         |t|^p\int_{\mathbb R^3}|f(x)|^p\,dx.
\]

Consequently every subsequential limit obeys

\[
              \log\mathbb E e^{t\Phi(f)}
                    \leq |t|^p\|f\|_p^p.
 \tag{SG25}
\]

If some (Phi(f)) has positive variance and were Gaussian, its log-mgf
would be a positive quadratic in (t), contradicting (SG25) for large
(|t|). Hence every nonzero limit is non-Gaussian. This conclusion does
not assume scale invariance or a pure-power field normalization. The
missing hypotheses remain (SG23) and nondegeneracy.

## 7. A finite plus-box pressure bound with no surface penalty

Let (B_R=[-R,R]^3\cap\mathbb Z^3), and define

\[
 m_R^+=\langle\sigma_0\rangle_{B_R,\beta_c,0}^{+},
 \qquad
 \chi_R=\sum_{y\in B_R}G(y),
 \quad G(y)=\mathbb E_\mu\sigma_0\sigma_y.
 \tag{SG26}
\]

For (t\geq0), let (m_R^+(t)) use the same plus boundary and homogeneous
interior field (t). Infinite-volume magnetization is bounded above by
(m_R^+(t)). Also,

\[
 \frac{d}{dt}m_R^+(t)
 =\sum_{y\in B_R}\operatorname{Cov}_{B_R,t}^{+}(\sigma_0,\sigma_y)
 \leq\sum_{y\in B_R}G_{B_R}^{\mathrm f}(0,y)
 \leq\chi_R.
 \tag{SG27}
\]

For the first inequality, plus boundary is a nonnegative boundary magnetic
field on the finite free graph. GHS says that increasing any nonnegative
field decreases each truncated two-point function. Reduce both the interior
field and the boundary fields to zero. The second inequality is GKS volume
monotonicity. Integrating twice, first for magnetization and then for pressure,
proves the exact bound

\[
                  P(h)\leq h m_R^++\frac12h^2\chi_R,
                   \qquad h\geq0, R\geq1.
 \tag{SG28}
\]

This uses neither a surface-over-volume approximation nor a simultaneous
volume/field exchange. It is valid for every finite (R). Equivalently,

\[
       P(h)\leq\inf_{R\geq1}
                        \left(hm_R^++\frac12h^2\chi_R\right).
 \tag{SG29}
\]

Take (a=R^{-1}). The pressure budget needed by (SG3) is therefore paid if
both terms on the right of

\[
 R^3P(b_{1/R})\leq
 R^3b_{1/R}m_R^++\frac12 R^3b_{1/R}^2\chi_R
 \tag{SG30}
\]

are bounded. The second term is already controlled by an appropriately
normalized one-bump variance bound on the same mesh. Indeed, positivity of
(G) gives

\[
 \operatorname{Var}_\mu(S_{B_{2R}})
       \geq |B_R|\sum_{z\in B_R}G(z)=|B_R|\chi_R.
 \tag{SG31}
\]

Use (x\in B_R), (y=x+z\in B_{2R}) in the variance sum. A nonnegative
Schwartz bump dominating the physical cube ([-2,2]^3) controls this box
variance by GKS positivity. Thus an existing same-mesh one-bump second-moment
premise leaves the explicit extra obligation

\[
                    \sup_R R^3b_{1/R}m_R^+<\infty.
 \tag{SG32}
\]

For (b_{1/R}=cR^{-(3-\Delta)}), this is the matching upper bound
(m_R^+\leq C R^{-\Delta}). Its rate is not supplied by the qualitative
critical fact (m_R^+\downarrow0).

More generally, hypothetical estimates (m_R^+\leq C R^{-\alpha}),
(\chi_R\leq C R^\gamma), with positive (alpha,\gamma), give by
optimizing (R\asymp h^{-1/(\alpha+\gamma)})

\[
 P(h)\leq C h^{1+\alpha/(\alpha+\gamma)}.
 \tag{SG33}
\]

The expected matching values (alpha=\Delta),
(\gamma=3-2\Delta) recover (3/(3-\Delta)). Formula (SG33) is a
conditional transfer theorem; those rates are not established here.

Without a rate, (SG28) only gives (P(h)=o(h)): choose (R) with small
(m_R^+), then let (h\downarrow0) at that fixed (R). That order provides
no bound for (R^3P(b_{1/R})).

## 8. Obstructions and next useful inputs

The infrared covariance estimate and GHS alone yield a Gaussian bound in a
covariance seminorm. They do not supply an extensive nonlinear source
envelope. The exact reduction (SG17) identifies what the chessboard route
needs instead: a bound on the original homogeneous pressure at the original
normalization.

For an explicit diagnostic, under the standard lattice bound
(G(x)\leq C/(1+|x|)), elementary lattice summation gives

\[
            \mathbb E\Phi_a(f)^2\leq C_f b_a^2 a^{-5}
 \tag{SG34}
\]

for every fixed Schwartz (f). Thus (b_a=o(a^{5/2})) forces all smeared
coordinates to vanish in (L^2). Pressure normalization must be compared
with this scale before asserting a nonzero field. For a hypothesized pressure
power (P(h)\asymp h^p), a strict (p<6/5) would make that normalization
collapse; the borderline (p=6/5) needs amplitude information. This is a
conditional implication, not a new pressure exponent theorem.

The strongest usable outputs of this branch are therefore:

1. (SG1), which retains the whole spatial profile and exact original state.
2. (SG17), which makes the prelimit local-growth premise a sharp one-scalar
   pressure condition.
3. (SG5)--(SG6) and (SG19)--(SG21), an unconditional compact family with full
   subsequential moment transfer, but no nondegeneracy or pure-power claim.
4. (SG28)--(SG32), an exact pressure payment from the same-mesh variance
   budget plus a matching finite plus-box magnetization upper bound.
5. (SG23)--(SG25), a regular-variation route to non-Gaussianity conditional
   only on a nonzero pressure-normalized limit.

These statements do not eliminate the original fixed-power, nondegeneracy,
full-sequence, or conformal-symmetry gaps. A quantitative estimate for the
actual (m_R^+), a direct upper bound for (P(b_a)), or a local variance
lower bound at (b_a=P^{-1}(a^3)) would each be material further input.

## Source trail

- Original problem and state prescription: this unit's `input/problem.md`.
- Earlier constant-block pressure comparison and explicit unpaid amplitude:
  [frozen source-audit.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/source-audit.md).
  Its Sections "Boundary comparison", "Tiling proof", and "Exact pressure
  scale" were read in full. The present arguments preserve its order of
  limits and do not assume its missing upper input.
- Standard finite-graph inputs used explicitly above: GKS correlation
  inequalities, GHS for nonnegative magnetic fields, and the reflection
  Cauchy--Schwarz/chessboard construction. No higher mixed-cumulant coupling
  monotonicity or unproved higher-order sign theorem is used.
- The deductions above are mathematical derivations, not numerical evidence.
  No experiment or external theorem was used to infer an unknown exponent.
