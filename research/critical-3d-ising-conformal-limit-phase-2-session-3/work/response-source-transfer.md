# Whole-time nonlinear response under changes of the positive source

Date: 2026-10-29 UTC. Baseline:
`ising-model-cache/main@51f508d6adac2c2e2b56461c02457646da5acf4b`.
Status: author derivation; no independent review or publication-novelty
claim. Other research units are used read-only.

## 1. Result and relation to the existing work

An ordered deterministic source deletion that loses a fraction
`delta` of the original variance changes the **entire positive
nonlinear response-time law** by at most `3 delta/2` in total-variation
distance, when each observable uses its own variance normalization.
There is also a comparison in the **same original field clock**:
the full variation of the two positive response measures is at most
`3 delta/2`, without renormalizing the remaining source's total mass.

Consequently actual sparse source masks preserve every moving response
window, with error proportional to the omitted weighted volume. There
is no division by the Binder deficit and no restriction to a bounded
range of field strengths. Section 5 transfers the almost-full window
of [crossover-response.md, CR21](crossover-response.md) directly in the
original clock. Section 6 applies the same theorem to session 6's
Gaussian source masks. Smooth physical changes of scale have a uniform
local total-variation modulus as well.

The ordered Lee--Yang zero theorem and the inverse-zero `ell^1`
comparison are **inherited**, not new. They are proved in the Phase 1
[source-weight comparison, equations (3) and (6)][old-order]. Its
equations (10)--(12) already give a joint source/zero probability law
and its endpoint barycenter; [local Lee--Yang response, equation
(13)][old-local] extends that barycenter to every lattice site. Those
marked spectral identities are not claimed here. The addition is the
globally integrable response-kernel estimate below and its use to
transfer the positive whole-time law through the original model's
source changes.

These comparisons pay a change of observable. They supply no positive
lower bound on response captured at a fixed time. In particular,
omitting source weights on interfaces does not delete the interactions
across those interfaces.

## 2. A theorem with both field clocks specified

Work first with nonzero finite nonnegative sources `u,w` in the
prescribed critical nearest-neighbor infinite-volume free state `mu`.
The same statements hold before taking the free-volume limit in a
connected finite box. Put

\[
 S_w=\sum_iw_i\sigma_i,\qquad V_w=E S_w^2>0,
 \qquad F_w(z)=\log E e^{zS_w}.
 \tag{ST1}
\]

For a positive common multiplier `c`, define the finite measure

\[
 \mathcal R_c[w](dt)
   =-\frac{d^3}{dt^3}F_w(ct)\,dt,\qquad t>0.
 \tag{ST2}
\]

GHS makes this measure nonnegative. Tilting a bounded nonconstant
random variable concentrates at its essential supremum, so its tilted
variance tends to zero. Therefore

\[
 \mathcal R_c[w]((0,\infty))=c^2V_w.
 \tag{ST3}
\]

The probability law
\(P_w=\mathcal R_{V_w^{-1/2}}[w]\) is precisely the response-time law
\(\mathcal L(\Theta_w)\) from CR7. Multiplication of all coefficients
of `w` by a positive constant leaves `P_w` unchanged. More generally,
\(\mathcal R_c[w]/(c^2V_w)\) is the law of
\(\Theta_w/(c\sqrt{V_w})\).

For finite signed measures, write
\(\|\lambda\|_{\rm var}=|\lambda|((0,\infty))\). For probability
measures, \(d_{\rm TV}(P,Q)=\frac12\|P-Q\|_{\rm var}\), equivalently
the supremum of event-probability differences.

**Theorem ST-A.** If `0<=u<=w` and both sources are nonzero, then

\[
 \boxed{\quad
 \|\mathcal R_c[w]-\mathcal R_c[u]\|_{\rm var}
       \le\frac32c^2(V_w-V_u).
 \quad}
 \tag{ST4}
\]

Set \(r=V_u/V_w\) and \(\delta=1-r\). In the original clock
\(c=V_w^{-1/2}\), put \(Q_u=\mathcal R_c[u]\), which has mass `r`.
Then

\[
 \boxed{\quad
 \|P_w-Q_u\|_{\rm var}\le\frac32\delta,
 \qquad
 d_{\rm TV}(P_w,Q_u/r)\le\frac54\delta.
 \quad}
 \tag{ST5}
\]

In the two separately standardized clocks,

\[
 \boxed{\qquad d_{\rm TV}(P_w,P_u)\le\frac32\delta.\qquad}
 \tag{ST6}
\]

The probability bound can always be capped by one. Neither conclusion
depends on the number of sites, the scale, or a Binder lower bound.

### Proof: ordered zeros and an integrable kernel

Let \(\rho_j(w)>0\) be the positive imaginary zero heights of
\(E e^{zS_w}\), ordered with multiplicity. The inherited bounded-source
Lee--Yang product and source ordering give

\[
 E e^{zS_w}=\prod_j\left(1+\frac{z^2}{\rho_j(w)^2}\right),
 \qquad 2\sum_j\rho_j(w)^{-2}=V_w,
 \qquad
 \rho_j(w)\le\rho_j(u)\quad(u\le w).
 \tag{ST7}
\]

The source ordering is not a claim about increasing couplings. Its
finite-graph input is the strict multivariate Lee--Yang theorem:
at a real zero all nonzero coordinate derivatives have the same sign,
so every positive source increase moves each simple raw zero inward.
The strict input follows from Srivastava--Szegedy's Theorem 2 and
Lemma 3 [P1]. The old proof passes ordered zeros, with multiplicity,
through the free-volume limit by locally uniform convergence. We use
that already established theorem at exactly this scope.

For `a>0` define

\[
 k(a,t)=4t a^2\frac{3-at^2}{(1+at^2)^3},\qquad t>0.
 \tag{ST8}
\]

Differentiating the logarithm of ST7 gives the density of
\(\mathcal R_c[w]\) as \(\sum_j k(c^2\rho_j(w)^{-2},t)\).
Each summand is signed. Only the complete density is nonnegative,
by GHS. There is no use of an individual root summand as a
probability density.

The two elementary integral identities that make the comparison
global in time are

\[
 \int_0^\infty |k(a,t)|\,dt=\frac52a,
 \qquad
 \partial_a k(a,t)
       =24ta\frac{1-at^2}{(1+at^2)^4},
 \tag{ST9}
\]

and

\[
 \begin{split}
 \int_0^\infty|\partial_a k(a,t)|\,dt
   &=12\int_0^\infty\frac{|1-x|}{(1+x)^4}\,dx\\
   &=12\left(\frac5{24}+\frac1{24}\right)=3.
 \end{split}
 \tag{ST10}
\]

In ST9 the substitution `x=at^2` gives
\(2a\int_0^\infty |3-x|/(1+x)^3\,dx=5a/2\).
Thus the response series converges absolutely in `L^1(dt)`. The
fundamental theorem of calculus and Tonelli applied to ST10 give

\[
 \|k(a,\cdot)-k(b,\cdot)\|_{L^1(0,\infty)}
          \le3|a-b|.
 \tag{ST11}
\]

This also holds if one coefficient is zero, by defining `k(0,t)=0`
and using ST9. Hence for any two summable nonnegative coefficient
sequences,

\[
 \left\|\sum_jk(a_j,\cdot)-\sum_jk(b_j,\cdot)\right\|_1
           \le3\sum_j|a_j-b_j|.
 \tag{ST12}
\]

For the common multiplier, ST7 makes
\(c^2\rho_j(u)^{-2}\le c^2\rho_j(w)^{-2}\), and the sum of their
differences is \(c^2(V_w-V_u)/2\). ST12 proves ST4.
The first assertion of ST5 is its specialization. Normalizing the
mass `r` costs exactly
\(\|Q_u/r-Q_u\|_{\rm var}=1-r=\delta\); the triangle inequality
then proves the second assertion.

For ST6 write
\[
 a_j=\frac{\rho_j(u)^{-2}}{V_u},\qquad
 b_j=\frac{\rho_j(w)^{-2}}{V_w}.
\]
Both sums equal `1/2`, and `b_j>=r a_j`. Thus
`b=r a+d` with `d>=0` and \(\sum_jd_j=\delta/2\), giving

\[
 \sum_j|a_j-b_j|\le\delta.
 \tag{ST13}
\]

This is exactly the old inverse-zero comparison, equation (6).
ST12 gives \(\|P_u-P_w\|_{\rm var}\le3\delta\), proving ST6.
The estimates are uniform in the finite free volume; alternatively
the argument above applies directly to its established infinite-state
product. This completes the proof.

### Absolutely summable sources

The theorem also holds for nonzero `ell^1` nonnegative sources, such
as a Gaussian profile at a fixed lattice scale. To justify this
extension, truncate both sources on the same increasing boxes.
The random variables converge uniformly in the spin configuration,
and their variances and the first three tilted derivatives converge
on every bounded real interval. GHS passes to the limit. For any
bounded random variable, its real tilt concentrates at its essential
supremum: compare the events below `s-epsilon` and above
`s-epsilon/2`, where `s` is that supremum. Its tilted variance
therefore tends to zero, even when the supremum has no atom.

Consequently all limiting positive response measures have the masses
in ST3. Pointwise density convergence and convergence of the total
masses imply `L^1` convergence by the nonnegative version of
Scheffe's lemma. All the inequalities pass to this limit. No
infinite-support zero labeling or atom at the all-plus configuration
is needed for this extension.

## 3. A general common-envelope comparison

The ordered theorem also compares sources that are not ordered. For
two nonzero nonnegative summable sources `u,w`, put
\(z_i=\max(u_i,w_i)\) and use the zero-field covariance form
\(\langle a,Gb\rangle=E(S_aS_b)\). Applying ST6 through `z` gives

\[
 \begin{split}
 d_{\rm TV}(P_u,P_w)
 &\le\frac32\left(\frac{V_z-V_u}{V_z}
                         +\frac{V_z-V_w}{V_z}\right)\\
 &\le\frac{3\langle |u-w|,Gz\rangle}{V_z}.
 \end{split}
 \tag{ST14}
\]

Indeed
\(V_z-V_u=\langle z-u,G(z+u)\rangle
\le2\langle z-u,Gz\rangle\), and similarly for `w`; the sum
of the two removed coefficient vectors is `|u-w|`. The same argument
with ST4 gives, for any common multiplier,

\[
 \|\mathcal R_c[u]-\mathcal R_c[w]\|_{\rm var}
           \le3c^2\langle |u-w|,Gz\rangle.
 \tag{ST15}
\]

Since `P_(a u)=P_u` for `a>0`, ST14 can be applied after any convenient
positive rescaling of one source. It does not require a lower bound
on each nonzero source coefficient.

For an ordered mask `u=(1-eta)w`, where `0<=eta_i<=1`, it is useful
to retain the exact covariance budget

\[
 d_i=\eta_iw_i,\qquad
 q=\frac{\langle d,Gw\rangle}{V_w}.
 \tag{ST16}
\]

Positivity of the covariance between `S_d` and the remaining source
gives \(0\le V_d\le\langle d,Gw\rangle\). Therefore
\(\delta=2q-V_d/V_w\le2q\), and ST5--ST6 yield

\[
 \boxed{\quad
 \|P_w-\mathcal R_{V_w^{-1/2}}[u]\|_{\rm var}\le3q,
 \qquad d_{\rm TV}(P_w,P_u)\le3q.
 \quad}
 \tag{ST17}
\]

If the common-clock remaining measure is divided by its mass, its
total-variation distance from `P_w` is at most `5q/2`.
The budget `q` is the removed mass of the original source-pair law's
one-endpoint marginal. These are deterministic source comparisons in
the original state.

## 4. Actual compact profiles and physical changes of scale

Fix a nonzero nonnegative compact continuous `f` and let
\(w_{R,i}=f(i/R)\). Choose a fixed bounded physical box `K`
containing its support. Let `u_R` be any nonzero nonnegative lattice
source supported in `R K`, with a fixed coefficient upper bound `A`.
The constant `A` may also be enlarged to dominate `f`.

For \(\chi_R=\sum_{\|x\|_\infty\le R}G(x)\), the elementary block
estimates already proved in [source-separation.md, SS9--SS13](source-separation.md)
give

\[
 V_{w_R}\ge c_fR^3\chi_R,
 \qquad
 \sup_{i\in RK}(Gz_R)_i\le C_{K,A}\chi_R,
 \quad z_R=u_R\vee w_R.
 \tag{ST18}
\]

Only positivity, translation invariance and positive definiteness
enter these bounds. In particular no pointwise critical exponent or
pressure-variance lower bound is assumed. Since `V_z>=V_w`, ST14
now gives the actual-lattice estimate

\[
 \boxed{\quad
 d_{\rm TV}(P_{u_R},P_{w_R})
       \le C_{f,K,A}R^{-3}\sum_i|u_{R,i}-f(i/R)|.
 \quad}
 \tag{ST19}
\]

ST15 gives the identical right side, with another fixed constant,
for the full variation of the response measures in the common
original multiplier \(c_R=V_{w_R}^{-1/2}\).

For a mask `u_R=(1-eta_R)w_R`, define its weighted volume fraction

\[
 \rho_R=R^{-3}\sum_i\eta_{R,i}f(i/R).
 \tag{ST20}
\]

The same row bound gives `q_R<=C_f rho_R`. Thus both conclusions
in ST17 have error `C_f rho_R`. For example, delete every lattice
site within integer distance `h_R>=1` of the coordinate planes in
a grid of spacing `ell_R`, where `h_R<=ell_R/4` and `ell_R<=R`.
Counting sites in a fixed bounding box gives, uniformly in the grid
offset,

\[
 \rho_R\le C_f\left(\frac{h_R}{\ell_R}+\frac{h_R}{R}\right).
 \tag{ST21}
\]

There are `O(R/ell_R+1)` strips in each coordinate direction,
each containing `O(h_R R^2)` sites; their union proves ST21.
For `ell_R` of order `R^alpha` and `h_R=O(R^beta)`, with
`0<=beta<alpha<1`, this error is summable on geometric scales.
This entire range concerns **deterministic masks**. It makes no
claim about the additional selector-information budget required by
record-adaptive masks in session 6.

For a smooth compact `f`, the same theorem compares physical scales.
For `1/2<=lambda<=2`, use the source
\(u_{R,i}=f(i/(\lambda R))\). A fixed compact set contains both
supports, and the mean-value theorem gives
\(R^{-3}\sum_i|f(i/(\lambda R))-f(i/R)|
\le C_f|\log\lambda|\). Thus

\[
 \boxed{\quad
 d_{\rm TV}(P_{f,\lambda R},P_{f,R})
       \le C_f|\log\lambda|,
       \qquad \tfrac12\le\lambda\le2.
 \quad}
 \tag{ST22}
\]

The notation `P_(f,R)` uses that scale's own actual variance.
The constants are uniform for all sufficiently large real `R`,
including lattice rounding. No regular variation of that variance
has been used. Smooth source translations over a bounded physical
range have the analogous modulus, by ST19 and the same mean-value
argument.

The bound ST22 is local continuity in logarithmic physical scale.
Its sum along a chain reaching arbitrarily large scales need not
be finite. Therefore it does not prove tightness of the response
times or convergence of their laws.

## 5. Moving windows, including the original crossover window

All the estimates above hold for the entire time axis. In particular,
if `u_R=(1-eta_R)w_R`, any Borel set `E_R` may depend on the lattice
scale and may lie at times tending to infinity:

\[
 \begin{split}
 |P_{u_R}(E_R)-P_{w_R}(E_R)|&\le3q_R,\\
 |\mathcal R_{V_{w_R}^{-1/2}}[u_R](E_R)-P_{w_R}(E_R)|
                  &\le3q_R.
 \end{split}
 \tag{ST23}
\]

For the original compact source, retain the quantities from CR17--CR21:
`B_R` is its standardized Binder deficit, `W_R` its standardized
hard support, \(\eta_R^{\rm mag}=m_c(H_R)\to0\), and

\[
 L_R=(\eta_R^{\rm mag})^{1/4}/\sqrt{B_R},
 \qquad U_R=W_R\sqrt{\eta_R^{\rm mag}}.
 \tag{ST24}
\]

The superscript distinguishes this magnetic small parameter from the
source mask. Applying ST23 to the exact original interval gives

\[
 \boxed{\quad
 \mathcal R_{V_{w_R}^{-1/2}}[u_R]([L_R,U_R])
       \ge1-\frac32\sqrt{\eta_R^{\rm mag}}-3q_R,
 \qquad
 P_{u_R}([L_R,U_R])
       \ge1-\frac32\sqrt{\eta_R^{\rm mag}}-3q_R.
 \quad}
 \tag{ST25}
\]

The first measure has mass `1-delta_R` and uses exactly the original
`b_R` in the field `t b_R u_R`; the second is a probability measure
in the remaining source's own standardized clock. The common-clock
measure divided by its mass satisfies the same lower bound.

This transfer needs only `q_R=o(1)`. It does not require
`q_R=o(B_R)` or require recalculating the Binder deficit of the
masked source. Moreover, in the common clock the source coefficients,
the single-site fields, and the zero-field one-spin covariance rows
can only decrease under deletion. Thus the original bound
\(\sup_{t\le U_R}tM_R\le A_f\sqrt{\eta_R^{\rm mag}}\)
remains valid for the masked source's rows. The source-interface
change preserves almost all nonlinear response while paying its
actual small-row regime.

If \(\sum_jq_{R_j}<\infty\) on a geometric sequence, ST23 also
gives
\[
 \sum_j|P_{u_{R_j}}(E_j)-P_{w_{R_j}}(E_j)|<\infty
 \tag{ST26}
\]
for any sequence of measurable time windows. Equivalently one can
choose maximal couplings of the time laws with only finitely many
unequal pairs almost surely. This is a coupling of scalar time laws;
it does not construct a coupling of Ising fields, source triples,
current trajectories or pin records.

## 6. Gaussian source masks from session 6

Let \(\psi_R(i)=e^{-|i|^2/(2R^2)}\), and let
`u_R=(1-eta_R)psi_R` be any deterministic nonzero remaining source.
Session 6's [sparse-source-normalization.md, GM6--GM9][gaussian-mask]
proves directly in the original critical state that

\[
 \sup_i (G\psi_R)_i\le\frac{V_{\psi_R}}{\kappa_RR^3},
 \quad \kappa_R\ge\kappa_*>0,
 \quad q_R\le\frac{\rho_R}{\kappa_R},
 \quad \rho_R=R^{-3}\sum_i\eta_{R,i}\psi_R(i).
 \tag{ST27}
\]

For provenance, GM6 follows from the Gaussian autocorrelation bound
\(A_R(z)\ge\kappa_RR^3\psi_R(z)\) and Cauchy--Schwarz for the
covariance of the Gaussian source with any lattice translate. Its
normalizing variance is the actual Gaussian-source variance; no
pressure-normalized noncollapse is assumed. All Gaussian weighted
sums converge absolutely. The extension after ST13 therefore applies,
and ST17 gives

\[
 \boxed{\quad
 d_{\rm TV}(P_{u_R},P_{\psi_R})\le\frac{3\rho_R}{\kappa_R},
 \qquad
 \|\mathcal R_{V_{\psi_R}^{-1/2}}[u_R]-P_{\psi_R}\|_{\rm var}
            \le\frac{3\rho_R}{\kappa_R}.
 \quad}
 \tag{ST28}
\]

GM9 already controls the relative variance, and GM14 controls every
fixed even mixed moment. ST28 adds simultaneous control of the
positive nonlinear response over all strengths, including every
scale-dependent time window. This is an analytical consequence of
that proved mask budget, not a new sparsification geometry.

If a mask is selected by a spin-dependent record, the resulting
observable generally is not a deterministic positive linear source.
Conditioning on that record also changes the Ising law. Neither the
Lee--Yang source-order theorem nor ST28 can be applied to that
observable solely from the selector's entropy bound. An independent
random mask can be averaged if the theorem's budget holds per output,
but this does not cover a spin-correlated selector.

## 7. Consequence for the remaining fixed-time problem

For any masks with `q_R->0`, fixed-time capture, asymptotic tightness of the
time-law family, and escape of all probability beyond each fixed
time are preserved by ST23. For example,

\[
 \liminf_{R\to\infty}P_{u_R}((0,T])
      =\liminf_{R\to\infty}P_{w_R}((0,T])
      \qquad(0<T<\infty),
 \tag{ST29}
\]

and the corresponding equality holds for `limsup`. The same statement
holds for the common-clock positive measures. A deterministic sparse
source interface therefore cannot by itself create a fixed-time
capture floor; it can transfer a floor proved by another mechanism.

This is the precise useful interface to a multiscale argument. One
may first remove deterministic source interfaces with a summable
weighted-volume cost and then work on that altered observable. A
subsequent claim of independence, mass generation, or boundary
screening still has to concern the actual Gibbs interactions and
retained law. None follows from the source omission. Similarly,
ST22's local modulus has no summable intrinsic scale-drift bound.
Those are the current obstructions to deriving a fixed-time lower
bound from this comparison alone.

Total variation pays bounded time observables, not unbounded time
moments. In the original compact-source family, CR24--CR25 already
show that the response time has mean `W_R` while its ratio to `W_R`
tends to zero in probability. No uniform integrability follows here.
In particular one cannot infer a bound on a mean-time difference
from ST23 or transfer the hard-support mean identity with that error.

Finally this note controls time marginals. It does not compare the
joint time-and-three-source response tensors of the two observables.
The full original-field-to-pin transfer in
[nonlinear-response-measure.md](nonlinear-response-measure.md) remains
a separate theorem, with its own hypotheses and exact source labels.
No positive Binder floor, prescribed four-box interaction floor,
or non-Gaussian scaling limit is established by ST4--ST29.

## Sources and scope of reuse

- **[O1]** Phase 1 [source-weight-zero-comparison.md][old-order],
  pinned at `ising-model@ad44e35149b82033b1705c47aabe30227b469c73`,
  blob `9d3c73581f8353047f93e81fc516665cca420c7c`. Equations
  (3), (6) supply ordered raw zeros and the normalized inverse-zero
  `ell^1` bound. Equations (10)--(12) are the prior marked-source
  spectrum and centered-velocity identities.
- **[O2]** Phase 1 [local-lee-yang-response.md][old-local], at the
  same commit, blob `bc0b49c9bae37464bab9ce40a2b45bfe0979f885`.
  Its equation (13) already includes source coordinates outside
  the support. The note supplies stricter infinite-state local
  results than needed for ST7.
- **[O3]** Session 6 [sparse-source-normalization.md][gaussian-mask],
  read at cache commit `51f508d6adac2c2e2b56461c02457646da5acf4b`,
  blob `38c9ac75e73ebefca2fedcaf06fcc973143363fb`.
  Only the proved deterministic Gaussian-source row and variance
  estimates GM6--GM9 are adopted. Its entropy-adaptive statements
  are not substituted for deterministic Lee--Yang sources.
- **[P1]** Piyush Srivastava and Mario Szegedy,
  *A simplified proof of a Lee--Yang type theorem* (2014),
  [author-hosted full PDF](https://www.tifr.res.in/~piyush.srivastava/docs/lee-yang-proof.pdf),
  Theorem 2 and Lemma 3; arXiv:1407.5991v1. The author copy was
  read in this batch after the arXiv fetch was disabled. It is the
  strict finite-graph input credited in [O1], not a statement of
  the present whole-time transfer theorem.
- **[P2]** Joel L. Lebowitz, *GHS and other Inequalities*,
  *Communications in Mathematical Physics* **35** (1974), 87--92,
  [full PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf),
  equation (1.8). This supplies the third-cumulant sign for
  nonnegative external fields. It does not assert positivity of
  the individual rational root kernels in ST8.

[old-order]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/source-weight-zero-comparison.md
[old-local]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/local-lee-yang-response.md
[gaussian-mask]: https://github.com/TheorySwampland/ising-model-cache/blob/51f508d6adac2c2e2b56461c02457646da5acf4b/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/sparse-source-normalization.md
