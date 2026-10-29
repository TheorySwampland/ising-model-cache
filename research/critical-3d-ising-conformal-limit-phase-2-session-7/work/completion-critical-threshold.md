# A one-sided infinite critical threshold for positive completions

**Twelfth-batch continuation.** [CH](completion-compactified-hardness.md) combines this note's compact-prior witnesses and positive quadrature bounds with CS's lower certificates, after exact weak-hardness rescaling. The result is uniform relative critical-threshold convergence over every positive hardness, together with all-state local endpoint limits. [GT](global-completion-transport.md) retains a qualitative observation-scale cutoff for the corresponding own-critical full fields.

**Eleventh-batch continuation.** [bond-parameter-comparison.md](bond-parameter-comparison.md), BP29–BP39, proves uniform \(O(g^{-1})\) hardening of every quadrature critical point and an explicit uniform \(O(\sqrt g)\) weak-hardness upper bound. Combined with CS, these give \(\sup_{g>0}|\beta_c^{[N]}(g)-\beta_c(g)|\to0\). This is absolute convergence, with no effective order rate. [completion-entire-transport.md](completion-entire-transport.md) gives the distinct own-critical entire-field comparison uniformly over all completion Gibbs states on compact hardness intervals.

**Tenth-batch continuation.** [completion-subcritical-stability.md](completion-subcritical-stability.md), CS1–CS55, pays the missing lower bound: \(\beta_c^{[N]}(g)\to\beta_c(g)\) for every fixed \(g>0\), uniformly on compact positive hardness intervals. It also proves subcritical susceptibility and \(\ell^1\) two-point-kernel convergence. The mechanism transfers the actual quartic mixed-field covariance bound on every allowed completion block boundary, then uses overlapping-block contraction; it assumes no quadrature GHS or DSS property. CS40–CS55 additionally prove local convergence at the completions' own infinite critical points and a qualitative all-real-mesh full-field diagonal with all mixed Schwartz moments. The one-sided theorem and finite upper witnesses below remain inputs.

Date: 2026-10-29, UTC. Ninth exploration batch.
Starting revision: `acebc241cb3cc1fc21336081b420549786dfc6c3`.
Status: author derivations using the explicitly scoped published inputs
below; not independently reviewed or formally certified. No priority
claim is made.

## 1. The actual threshold, and the new conclusion

Keep the exact positive quadrature model of
[reflection-positive-completion.md](reflection-positive-completion.md)
(RC), with radial prior and its positive Gaussian quadrature

\[
 \rho_g(dr)=z_g^{-1}e^{-g(r^2-1)^2}\mathbf1_{r>0}\,dr,
 \qquad Q_{g,N}=\sum_{j=1}^Np_{j,N}\delta_{r_{j,N}}.
 \tag{CT1}
\]

Its physical one-site law gives mass \(p_{j,N}/2\) to each of
\(\pm r_{j,N}\). The interaction is exactly
\(\beta\sum_{\langle x,y\rangle}\phi_x\phi_y\) on
\(\mathbb Z^3\), with each nearest-neighbor edge counted once.
No generated interaction is removed or replaced by a pair envelope.

Write \(\beta_c^{[N]}(g)\) for its **infinite free-state physical
susceptibility threshold**, as in RC. At each fixed \(N\), the
smallest and largest positive nodes are finite and nonzero, so this is
also its sign susceptibility threshold. No bound on those extreme
nodes uniform in \(N\) is used here.

The new result is

\[
 \boxed{\quad
  \limsup_{N\to\infty}\beta_c^{[N]}(g)\le\beta_c(g)
  \qquad\text{for every fixed }g>0.
 \quad}
 \tag{CT2}
\]

This is a conclusion about the completion's own infinite critical
threshold. It does not identify that threshold with a finite-pressure
calibration root. The reverse inequality and a rate in
\(\beta-\beta_c(g)\) remain unproved.

For sufficiently large \(g\), UQ's complete-action estimate also gives
an explicit alphabet cutoff once a strict finite quartic witness is
specified. In the notation below, that cutoff is

\[
 N\ge
 \max\left\{1,\left\lceil
   \frac{\log(C|D|/\eta)}{\log(g/A)}
 \right\rceil\right\}
 \quad\Longrightarrow\quad \beta_c^{[N]}(g)<\beta.
 \tag{CT3}
\]

Here \(D\) is a fixed finite ambient free box, and \(\eta>0\) is
the relative gap of a physical quadratic moment above the lattice
Gaussian bound. Both are actual finite-volume quantities; their
choice is given in Sections 4–5. The constants in CT3 do not depend on
the quadrature order.

The mechanism is a finite witness of order: an ordered quartic block
has variance of order its volume squared, while any compact-prior
completion at or below its own susceptibility threshold has the
universal infrared quadratic bound. Finite physical approximation
transfers a strict violation of that bound.

## 2. A subcritical infrared bound for arbitrary compact scalar priors

This section concerns any nontrivial even probability measure
\(\rho\) of compact support in \(\mathbb R\), with the same
nearest-neighbor ferromagnetic interaction. In particular, it applies
separately to every physical law from CT1. A Griffiths–Simon,
Lee–Yang, GHS or random-current property of \(\rho\) is not assumed.

Let

\[
 c_{\rho,\beta}(x,y)
   =\langle\phi_x\phi_y\rangle^0_{\rho,\beta},\qquad
 \chi_\rho(\beta)=\sum_xc_{\rho,\beta}(0,x),\qquad
 \beta_\chi(\rho)=\inf\{\beta>0:\chi_\rho(\beta)=\infty\}.
 \tag{CT4}
\]

The even monomial GKS inequalities hold for an arbitrary even scalar
prior. Consequently free correlations increase with the volume and
with the nonnegative couplings. Their finite-volume limits define the
translation-invariant free state. Compact support makes its local
moment problem determinate. These are the usual scalar Ginibre/GKS
facts, not GHS; see [MSW, Section 2].

Use the lattice Laplacian convention

\[
 (\mathcal Lf)(x)=\sum_{y\sim x}(f(x)-f(y)),\qquad
 \lambda(k)=2\sum_{i=1}^3(1-\cos k_i),
\]

and, for a real finitely supported profile \(w\), set

\[
 \mathcal E(w)
 =\langle w,\mathcal L^{-1}w\rangle
 =\int_{[-\pi,\pi]^3}
       \frac{|\widehat w(k)|^2}{\lambda(k)}
                \frac{dk}{(2\pi)^3}.
 \tag{CT5}
\]

The integral is finite in dimension three, including when
\(\sum w\ne0\).

**Lemma CT-I.** For every such \(\rho\),

\[
 \boxed{\quad
  \left\langle\left(\sum_xw_x\phi_x\right)^2
       \right\rangle^0_{\rho,\beta}
  \le\frac1\beta\mathcal E(w),
  \qquad 0<\beta\le\beta_\chi(\rho).
 \quad}
 \tag{CT6}
\]

For a nonnegative \(w\) supported in a finite free graph
\(D\subset\mathbb Z^3\), the finite-volume quadratic moment is
bounded by the same right side.

### 2.1 The torus estimate has no dependence on the support radius

On an even side-length torus \(T\), rewrite the exact physical
measure as

\[
 \exp\left\{-\frac\beta2
                \sum_{\langle x,y\rangle}(\phi_x-\phi_y)^2\right\}
       \prod_{x\in T}\widetilde\rho_\beta(d\phi_x),
 \qquad
 \widetilde\rho_\beta(dq)\propto e^{3\beta q^2}\rho(dq).
 \tag{CT7}
\]

For a real displacement \(u\), let \(Z_T(u)\) be the same integral
with every difference replaced by
\(\phi_x-\phi_y+u_x-u_y\). Reflection Cauchy–Schwarz gives

\[
 Z_T(u)^2\le Z_T(u^+)Z_T(u^-),
 \tag{CT8}
\]

where \(u^\pm\) are obtained by reflecting one half of the torus
onto the other. To see the applicable positivity, a crossing term is
the product kernel
\(\exp\{\beta(\phi_x+u_x)(\phi_y+u_y)\}\), after its two
diagonal terms have been assigned to the respective halves. Its
power expansion is a sum of reflected products with nonnegative
coefficients.

Here is the standard maximum argument in this normalization. Fix
\(\sum u_x=0\). Compact spin support implies \(Z_T(u)\to0\)
as \(\|u\|\to\infty\), so a maximum is attained. Among
maximizers choose one minimizing the number of nearest-neighbor edges
with unequal displacement values. If such an edge exists, reflect
through a bond plane crossing it. The sum of those edge counts for
\(u^+\) and \(u^-\) is strictly less than twice the original
count. By CT8 both reflected configurations are again maximizers,
and one has smaller count, a contradiction. Additive recentering of
\(u^\pm\) changes neither the integral nor the edge count. Therefore

\[
 Z_T(u)\le Z_T(0).
 \tag{CT9}
\]

This is the Gaussian-domination argument of [FILS, Section 4,
Theorem 4.6 and the following reflection proof]. The displayed
derivation spells out its application to the exact compact scalar
prior, rather than importing an Ising-only infrared statement.

For \(\sum_xh_x=0\), substitute
\(u=-\beta^{-1}\mathcal L_T^{-1}h\) in CT9 and differentiate
the resulting exponential-moment inequality at zero. It gives

\[
 \left\langle\left(\sum_xh_x\phi_x\right)^2\right\rangle_T
   \le\frac1\beta\langle h,\mathcal L_T^{-1}h\rangle.
 \tag{CT10}
\]

Let \(z_T=\langle(|T|^{-1}\sum_T\phi_x)^2\rangle_T\).
Translation invariance separates the constant mode, giving, for any
fixed finitely supported \(w\) embedded in \(T\),

\[
 \left\langle\left(\sum_xw_x\phi_x\right)^2\right\rangle_T
 \le (\sum_xw_x)^2 z_T
    +\frac1{\beta|T|}\sum_{k\in T^*,\ k\ne0}
                         \frac{|\widehat w(k)|^2}{\lambda(k)}.
 \tag{CT11}
\]

The constant is exactly \(1/\beta\) with CT7's edge convention.
The largest allowed spin entered only the existence of a finite-torus
maximizer, not this constant. Thus CT10–CT11 are uniform over \(N\)
for CT1.

### 2.2 The torus/free identification is a separate necessary step

One cannot delete \(z_T\) merely from the finiteness of free
susceptibility without identifying the relevant limiting state.
The needed published input is the following precise part of
[BLP, Theorem (a), pp. 272–274]: for an even compact scalar prior and
translation-invariant ferromagnetic finite-range interaction, at
every inverse temperature where the thermodynamic pressure is
differentiable, all periodic Gibbs states belong to the class
\(\Delta_+\) specified there. For a connected nearest-neighbor
interaction, the edge parities generate all finite even parities;
in particular all translation-invariant Gibbs states agree on the
two-point functions. The theorem allows general discrete priors.
Rescaling any fixed compact support to \([-1,1]\) preserves its scope.

Call such a temperature regular. Pressure convexity leaves at most
countably many nonregular temperatures. At a regular
\(\beta<\beta_\chi(\rho)\), every torus subsequential limit is a
translation-invariant Gibbs state and therefore has the same
two-point function as the free state. Bounded spins imply that the
whole torus sequence converges on these moments.

The nonnegative Fourier spectral weights of a torus covariance give,
for any fixed cube \(B_R\),

\[
 0\le z_T
 \le\frac1{|B_R|^2}
       \left\langle\left(\sum_{x\in B_R}\phi_x\right)^2
                 \right\rangle_T.
 \tag{CT12}
\]

Take the torus size to infinity first. Since free correlations are
nonnegative and \(\chi_\rho(\beta)<\infty\),

\[
 \limsup_T z_T
   \le\frac{\chi_\rho(\beta)}{|B_R|}
       \xrightarrow[R\to\infty]{}0.
 \tag{CT13}
\]

The nonzero-mode sum in CT11 converges to CT5. Its singularity is
integrable in dimension three; the contribution from
\(0<|k|<r\) is bounded by \(C_wr\), uniformly in the large
torus size. This proves CT6 at the regular subcritical temperatures.

### 2.3 Removing the exceptional temperatures and including the threshold

For every fixed pair of sites,

\[
 c_{\rho,\beta}(x,y)
   =\sup_{D\ni x,y}\langle\phi_x\phi_y\rangle^0_{D,\rho,\beta}
 \tag{CT14}
\]

is left-continuous in \(\beta>0\). Indeed the finite-volume
functions are continuous and increasing, and, for \(\beta_j\uparrow
\beta\), interchange of the two suprema gives
\(\sup_j\sup_D c_{D,\beta_j}=\sup_D c_{D,\beta}\).
This uses neither uniqueness nor sharpness for the compact-prior
model.

For any \(0<\beta\le\beta_\chi(\rho)\), choose regular
\(\beta_j<\beta\) increasing to \(\beta\). All have finite
susceptibility. Pass to the limit in CT6, one pair at a time for the
fixed finite profile. This proves CT6 also at the endpoint and at
every formerly exceptional temperature. The finite free-volume
assertion follows from GKS and the nonnegative coefficients
\(w_xw_y\).

Thus the conclusion has **no exceptional-temperature qualification**.
The proof did not assert a GHS inequality, finite-set sharpness
criterion, or magnetization/susceptibility threshold equivalence for
the completion.

## 3. A finite certificate that the completion is above its threshold

For any of the compact-prior models in Section 2 define

\[
 V_{\rho,D,\beta}(w)
   =\left\langle\left(\sum_xw_x\phi_x\right)^2
                  \right\rangle^0_{D,\rho,\beta}.
\]

The contrapositive of CT6 is the strict finite certificate

\[
 \boxed{\quad
   w\ge0,\qquad
   V_{\rho,D,\beta}(w)>\beta^{-1}\mathcal E(w)
       \quad\Longrightarrow\quad \beta_\chi(\rho)<\beta.
 \quad}
 \tag{CT15}
\]

This is a supercritical witness, not a subcritical contraction
criterion. Its right side uses the Green operator on the infinite
lattice, with the profile supported in the displayed finite free
graph. The physical two-point function, including the on-site term,
is retained.

## 4. The complete UQ error gives an explicit witness cutoff

Fix positive coupling and complex-source bounds for which UQ applies,
and take \(g\ge g_0>A\). Put \(\epsilon_N=(A/g)^N\). On a
fixed finite free graph \(D\), UQ23 compares the normalized physical
source functions of the exact quartic and completion models:

\[
 |M_{Q,D}(h)-M_{g,D}(h)|
 \le 2e^d(e^d-1)M_{g,D}(\operatorname{Re}h),
 \qquad d=C_0|D|\epsilon_N.
 \tag{CT16}
\]

All fields here are physical, both models have the same actual
coupling \(\beta\), and the estimate uses the entire action and
physical-source correction.

Let \(w\ge0\) be nonzero and supported in \(D\), and abbreviate

\[
 V=V_{g,D,\beta}(w),\qquad
 S^2=\max\{V,H^{-2}\|w\|_\infty^2\}.
 \tag{CT17}
\]

At \(h=zw/S\), \(|z|\le1\), the site sources lie inside UQ's
fixed disk. The actual quartic GHS bound gives
\(M_{g,D}(\operatorname{Re}(zw/S))\le e^{1/2}\), also for a
negative real part by spin-flip symmetry. For \(d\le1\), apply
Cauchy's formula twice in \(z\) to CT16. With one fixed constant,

\[
 \boxed{\quad
  |V_{Q,D,\beta}(w)-V_{g,D,\beta}(w)|
       \le C|D|\epsilon_NS^2.
 \quad}
 \tag{CT18}
\]

Only the reference quartic model has supplied a Gaussian/GHS source
bound. No such assertion is made about the completion.

Suppose the actual quartic finite data have the strict gap

\[
 \eta=
 \frac{V_{g,D,\beta}(w)-\beta^{-1}\mathcal E(w)}{S^2}>0.
 \tag{CT19}
\]

Then \(\eta\le1\), and

\[
 C|D|\epsilon_N\le\eta/2
 \quad\Longrightarrow\quad
 V_{Q,D,\beta}(w)>\beta^{-1}\mathcal E(w)
 \quad\Longrightarrow\quad \beta_c^{[N]}(g)<\beta.
 \tag{CT20}
\]

Increasing the constant to include \(d\le1\) gives CT3. Once
\((\beta,D,w,\eta)\) has been fixed, the same certificate works for
all orders above that cutoff. No monotonicity of the sequence
\(\beta_c^{[N]}(g)\) is required or asserted.

## 5. Ordered quartic fields furnish the witnesses

Fix \(g>0\) and \(\beta>\beta_c(g)\). For the actual quartic
model, the equality of the magnetic, long-range-order and
susceptibility thresholds and the invariant-state structure theorem
imply

\[
 c_{g,\beta}(x,y)
   =\langle\phi_x\phi_y\rangle^+_{g,\beta}
   \ge m_g(\beta)^2>0.
 \tag{CT21}
\]

Here the first equality is for the free state's even correlations,
and the last inequality is FKG in the plus state. These are facts
about the quartic model from [GPPS, Theorem 1.2 and Proposition C.1].
They are not transferred as structural assertions about \(Q_{g,N}\).

Take \(w_L=\mathbf1_{B_L}\). An elementary Fourier split at
\(|k|=L^{-1}\) gives

\[
 \mathcal E(w_L)\le CL^5,
 \qquad
 V_{g,\infty,\beta}(w_L)
    \ge m_g(\beta)^2|B_L|^2.
 \tag{CT22}
\]

For the first estimate, use \(|\widehat w_L|\le|B_L|\le CL^3\)
and \(\lambda(k)\ge c|k|^2\) in the inner ball. Outside it use
\(\lambda(k)^{-1}\le CL^2\) and Parseval,
\(\int|\widehat w_L|^2=|B_L|\). Both pieces cost \(CL^5\).

Choose \(L\) large enough that

\[
 m_g(\beta)^2|B_L|^2>
   4\max\{\beta^{-1}\mathcal E(w_L),H^{-2}\}.
 \tag{CT23}
\]

Increasing free ambient boxes converge monotonically on this fixed
quadratic moment. Hence there is a finite box \(D\supset B_L\)
such that

\[
 V_{g,D,\beta}(w_L)>
       \tfrac12m_g(\beta)^2|B_L|^2
       >2\beta^{-1}\mathcal E(w_L),
 \qquad V_{g,D,\beta}(w_L)>H^{-2}.
 \tag{CT24}
\]

Thus CT19 has \(S^2=V\) and \(\eta>1/2\). In the large-
\(g\) regime, CT3 now reduces to the sufficient cutoff

\[
 N\ge\max\left\{1,
   \left\lceil\frac{\log(C|D|)}{\log(g/A)}\right\rceil\right\}
 \quad\Longrightarrow\quad\beta_c^{[N]}(g)<\beta.
 \tag{CT25}
\]

The ambient box \(D\) is selected after the source block is fixed.
No estimate equating an ordered infinite-volume block with a free
box of the same size is presumed. In particular, CT25 is not a
claimed closed-form rate in \(\beta-\beta_c(g)\): a quantitative
bound on this ambient capture scale has not been supplied.

## 6. Qualitative finite-graph convergence works at every hardness

The large-hardness action expansion is not needed for the qualitative
part of CT2. Positive Gaussian quadrature itself supplies enough
integrability for every fixed \(g>0\).

For \(0<c<g\), the Hermite interpolation remainder used in UQ2–UQ4
applies to \(f(r)=e^{cr^4}\) on \([0,\infty)\): its
\(2N\)-th derivative is nonnegative there, as is seen from its power
series. Therefore

\[
 \boxed{\quad
   \sup_N Q_{g,N}(e^{cr^4})
       \le\rho_g(e^{cr^4})<\infty,
   \qquad 0<c<g.
 \quad}
 \tag{CT26}
\]

The same argument gives
\(Q_{g,N}(e^{ar})\le\rho_g(e^{ar})\) for every \(a\ge0\).
For clarity, moment matching directly proves weak convergence without
an unquoted moment-problem result. If \(K=2N-1\), the exponential
Taylor tail satisfies, for \(a,r\ge0\),

\[
 \sum_{j>K}\frac{(ar)^j}{j!}\le 2^{-K-1}e^{2ar}.
\]

Subtract the common degree-\(K\) Taylor polynomial from the two
characteristic functions. It follows that

\[
 |Q_{g,N}(e^{iur})-\rho_g(e^{iur})|
       \le2^{-K}\rho_g(e^{2|u|r})\xrightarrow[N\to\infty]{}0.
 \tag{CT27}
\]

Thus \(Q_{g,N}\Rightarrow\rho_g\), and their symmetrized
physical one-site laws converge as well.

On a fixed finite graph, the unnormalized interaction/source factor
is

\[
 W(\phi)=\exp\left\{
    \beta\sum_{\langle x,y\rangle}\phi_x\phi_y
                  +\sum_xh_x\phi_x\right\}.
\]

For every fixed polynomial \(P\), fixed bounded source, and fixed
coupling, Young's inequality gives constants \(q>1\) and
\(C_{D,P,\beta,h,g}<\infty\) such that

\[
 |P(\phi)W(\phi)|^q
   \le C_{D,P,\beta,h,g}
                   \exp\{c\sum_{x\in D}|\phi_x|^4\},
 \qquad 0<c<g.
 \tag{CT28}
\]

Indeed \(|\phi_x\phi_y|\le(\phi_x^2+\phi_y^2)/2\), and
each quadratic, linear and fixed polynomial growth term is absorbed
by an arbitrarily small positive multiple of \(|\phi_x|^4\)
plus a constant. CT26 makes CT28 integrable uniformly over the
product quadrature priors. Product weak convergence and this uniform
integrability therefore give convergence of both partition functions
and all polynomial numerators. The limiting partition function is
strictly positive. In particular,

\[
 \lim_{N\to\infty}V_{Q_{g,N},D,\beta}(w)
        =V_{g,D,\beta}(w)
 \quad\text{for every fixed }g>0,D,\beta,w.
 \tag{CT29}
\]

Apply CT29 to the strict witness CT24. For all sufficiently large
\(N\), its completion satisfies CT15, so
\(\beta_c^{[N]}(g)<\beta\). This holds for every
\(\beta>\beta_c(g)\), proving CT2 for all fixed \(g>0\).
The proof takes the ambient volume first as fixed data, then takes
the quadrature order to infinity; it does not interchange the two
infinite limits without a finite witness.

## 7. What this pays, and what remains

For the large-hardness unit regime, CT2 combines with UQ37 to give

\[
 \beta_c(g)-Cg^{-2}
 \le\liminf_N\beta_c^{[N]}(g)
 \le\limsup_N\beta_c^{[N]}(g)
 \le\beta_c(g).
 \tag{CT30}
\]

Equivalently, the positive part of the completion's critical shift
tends to zero at fixed \(g\). A possible persistent negative shift
inside the retained \(O(g^{-2})\) envelope is not ruled out.

The finite criterion CT15 and explicit error CT18 identify where a
further quantitative theorem would enter. On the ordered side, a
uniform quantitative quartic capture scale would turn CT25 into a
bound in the distance from criticality. On the disordered side, one
would need an actual phase-stability or finite-set contraction
argument for the exact completion family. Small complete-action
error, pressure convergence, and a transferred finite quartic
susceptibility witness do not on their own give that missing
subcritical statement. In particular, the Simon–Lieb/Griffiths–Simon
criterion available for the quartic reference has not been applied
to an arbitrary quadrature prior.

A concrete continuation is the positive radial-prior interpolation
\(\rho_t=(1-t)\rho_g+tQ_{g,N}\). Its conditional sign model is
still ferromagnetic Ising, and its radial marginal retains the
association mechanism in NG/TC. The unpaid estimate is the response
to its complete local even score, controlled by physical thermal
response or a subcritical susceptibility. An edge-removal estimate
for a separate sign interaction cannot simply be inserted here:
subtracting a constant sign pair coupling \(J_0>0\) changes the
conditional Ising edge to \(\beta r_xr_y-J_0\), which can be
negative for the small radii allowed by the actual interpolating
prior. No generalized correlation-order conclusion follows from
that operation without an additional argument.

All conclusions concern the full positive completion. They supply
neither two-sided \(\beta_c^{[N]}\to\beta_c\), an
\(O((A/g)^N)\) infinite threshold shift, fixed-alphabet universality,
nor a solution of the original three-dimensional Ising conformal
limit problem.

## Sources and inherited inputs

- **RC/UQ:** [reflection-positive-completion.md](reflection-positive-completion.md)
  and [uniform-quadrature-completion.md](uniform-quadrature-completion.md),
  especially UQ2–UQ4, UQ16, UQ23 and UQ37. The earlier author-proof
  status is retained. CT26 is a new application of the same fully
  stated Hermite remainder, without a hardening expansion.
- **BLP:** J. Bricmont, J. L. Lebowitz and C. E. Pfister,
  *Periodic Gibbs States of Ferromagnetic Spin Systems*,
  Journal of Statistical Physics **24** (1981), 269–277,
  [DOI: 10.1007/BF01007648](https://doi.org/10.1007/BF01007648).
  Theorem (a), its compact-support remark, and the proof on
  pp. 272–274 were read in the
  [full-paper reproduction](https://www.scribd.com/document/70243097/bricmont-pfister-183-2).
  The indexed author-hosted PDF was unavailable during this retrieval.
  Only the regular-temperature part of the theorem is used; its
  separate low-temperature expansion assumptions are not imported.
- **FILS:** J. Fröhlich, R. Israel, E. H. Lieb and B. Simon,
  *Phase Transitions and Reflection Positivity. I. General Theory and
  Long Range Lattice Models*, Communications in Mathematical Physics
  **62** (1978), 1–34,
  [DOI: 10.1007/BF01940327](https://doi.org/10.1007/BF01940327),
  [primary paper](https://www.math.caltech.edu/SimonPapers/93.pdf).
  Section 4, Theorem 4.6 and its following reflection argument are
  the published Gaussian-domination mechanism. The complete torus
  argument in the physical normalization needed here is included
  above.
- **MSW:** J. Madrid, B. Simon and D. Wells,
  *Comparison of Ising models under change of a priori measure*,
  [arXiv:2201.10128v1, Section 2](https://arxiv.org/html/2201.10128v1).
  This supplies the general even scalar GKS scope, with no GHS
  inference.
- **GPPS:** T. S. Gunaratnam, C. Panagiotis, R. Panis and F. Severo,
  *Random tangled currents for \(\varphi^4\): translation invariant
  Gibbs measures and continuity of the phase transition*,
  [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2),
  Theorem 1.2, Section 1.3 and Proposition C.1. These establish the
  ordered quartic input and the equivalence of its threshold
  definitions, not corresponding assertions for a finite alphabet.

The new deductions are the compact-prior free-state bound CT6 with
its explicit regular-temperature passage, the finite certificate
CT15, its complete-action cutoff CT18–CT25, and the all-hardness
one-sided quadrature threshold limit CT2/CT26–CT29.
