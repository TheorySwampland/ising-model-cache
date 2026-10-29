# The existing geometric boundary chart: an infrared proof and sharp law-change budgets

Date: 2026-10-28 (America/Los_Angeles). Research base:
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5` on cache `main`.
The root guide and this unit's complete entry were read. This is a
forward exploratory derivation. It is not an independent review or a
solution of the full conformal-limit problem.

**Provenance correction before publication.** The starting repository
already contains [session 2, balaban-boundary-mode.md][BM]. Its
BM1--BM12 construct the geometric rank-`O(epsilon^{-2})` chart using
explicit neutral-face flows. BM10 gives a sub-Gaussian bound with
variance proxy proportional to the patch side, and BM11 explicitly
bounds the **total** source variance. Its BM13--BM49 additionally give
multiresolution coordinates, nonlinear typical-record charts, and
source-tilt extensions. Those results were missed in the initial
roadmap-based reading and are credited here in full. The geometry,
total-covariance bound, and immediate predictor consequence below
are not new results of this unit.

The added content is an alternative Fourier/Neumann derivation and
explicit corollaries for **arbitrary full-law likelihood or relative
entropy budgets**, including a full-law source-compression
cost. These corollaries use the preexisting variance-sensitive BM10
directly. The initial weaker logarithmic law-change loss has been
removed because BM10 makes it unnecessary.

## 1. Inherited chart and the added law-change formulation

Let `mu=mu^f_{beta_c}` be the original infinite-volume, zero-field,
nearest-neighbor Ising state on `Z^3`. For a cube of side `m`, let `B`
be its boundary-observable vector as in the retained-action note, and
let `Sigma_m=Cov_mu(B)` denote its **total** covariance. In this note
`Sigma_m` is a covariance matrix, not the separator vertex set denoted
by the same letter in some earlier manuscripts.

Partition each of the six faces into rectangles of side lengths at
most an integer `ell`, and project onto functions constant on each
rectangle. This gives an explicit geometry-only orthogonal projection
`P_{m,ell}` such that

\[
 \boxed{
 \operatorname{rank}P_{m,\ell}
 \le6\left\lceil\frac{m-1}{\ell}\right\rceil^2,
 \qquad
 \|(I-P_{m,\ell})\Sigma_m(I-P_{m,\ell})\|_{\rm op}
 \le C\ell.
 }
 \tag{IC1}
\]

In particular, for every `0<epsilon<=1`, a geometry-only projection
of rank at most `C epsilon^{-2}` controls the discarded quadratic
response by `epsilon m`, uniformly in `m`. This is the already
established mode reduction [BM1--BM12][BM], here also obtained by
signed Fourier domination and a planar Neumann argument. Neither
proof infers a Loewner comparison from the arbitrary-field
entrywise Ding--Song--Sun inequality.

Let `R` be the actual exterior spin record and
`H(R)=Cov_mu(B|R)`. Total covariance gives

\[
 \Sigma_m=E_\mu H(R)
          +\operatorname{Cov}_\mu(E_\mu[B\mid R]).
 \tag{IC2}
\]

Both terms are positive semidefinite. Thus the same explicit projection
controls **both** the averaged conditional response and the covariance
of the predictor, with their sum bounded by (IC1). This consequence
already follows from the total-variance bound in BM11; displaying it
separately here does not make it a new mode theorem. It does not
identify the predictor's law.

The added formulation uses BM10 to control every full-spin law
`nu=w mu`, even if its conditional kernels change. With
`c_beta=5 beta_c/4`, either of the following budgets is sufficient:

\[
 \boxed{
 \|(I-P_{m,\ell})\operatorname{Cov}_\nu(B)(I-P_{m,\ell})\|_{\rm op}
 \le
 \begin{cases}
 4c_\beta\ell R_2,
       &\|w\|_{L^2(\mu)}\le R_2,\\[1mm]
 4c_\beta\ell\,[D_0+\tfrac12\log2],
       &D(\nu\Vert\mu)\le D_0.
 \end{cases}
 }
 \tag{IC3}
\]

Thus rank at most `C(R_2/epsilon)^2`, or respectively
`C((D_0+1)/epsilon)^2`, suffices for an `epsilon m` bound.
The decomposition (IC2), computed under `nu`, then controls both
new positive pieces as well. The candidate law needs no separate
conditional fluctuation envelope. No claim is made that the actual
interscale laws satisfy one of these budgets.

All scale-independent assertions concern the outer normalization
`Sigma_m/m`, equivalently `B/sqrt(m)`. They do not establish the
unknown field exponent in the target problem. Section 8 makes this
restriction explicit.

## 2. The exact model and the signed infrared input

Set

\[
 I_m=\{1,\ldots,m-1\}^3,\qquad
 S_m=\{u\notin I_m:u\sim x\text{ for some }x\in I_m\}.
\]

Each `u in S_m` has exactly one neighbor `x(u)` in `I_m`, so

\[
 B_u=\beta_c\sigma_{x(u)}.
 \tag{IC4}
\]

Different face labels can have the same interior neighbor near an
edge or corner. They are kept as distinct coordinates; the proof below
allows these repetitions. There are `6(m-1)^2` boundary labels.

Use the lattice Laplacian symbol and Green kernel

\[
 \lambda_d(k)=2\sum_{j=1}^d(1-\cos k_j),\qquad
 G_3(x)=\int_{[-\pi,\pi]^3}
       \frac{e^{ik\cdot x}}{\lambda_3(k)}\frac{dk}{(2\pi)^3}.
 \tag{IC5}
\]

The needed public input is the following signed form, with a finite
constant `C_IR` whose harmless convention-dependent factor is not
optimized:

\[
 \operatorname{Var}_\mu\!\left(\sum_x v_x\sigma_x\right)
 \le C_{\rm IR}\sum_{x,y}v_xG_3(x-y)v_y
 \quad\text{for every finitely supported real }v.
 \tag{IC6}
\]

Its primary origin is Gaussian domination of Fröhlich--Simon--Spencer
[IR]. For precise limit details one may use Aizenman--Duminil-Copin--
Sidoravicius [ADCS], Proposition 1.3 and the **HTML numbering**
(3.14)--(3.19): the torus signed quadratic form has a zero-mode term;
the Green kernels converge; that term vanishes for `beta<beta_c`;
and free two-point functions converge from below as `beta` tends to
`beta_c`. At subcritical temperature the periodic and free
thermodynamic limits are the same unique state. Thus the torus signed
inequality first passes to that state and then passes, term by term in
a finite signed quadratic form, to `mu`. This proves (IC6).

No finite-free/periodic entrywise GKS comparison is applied to signed
coefficients. The equality of the subcritical limiting states is what
permits the signed passage. An alternative for the patch-complement
sources below is to use their zero total sum, which kills the torus
zero mode exactly, and critical uniqueness from [ADCS], Corollary 1.5
and Proposition B.1.

For a fixed finite matrix, (IC6) is genuine Loewner domination. It is
only asserted here for the homogeneous infinite-volume reference
state. It is not a bound on the actual Hessian at every record, nor a
claim for arbitrary real backgrounds or arbitrary finite free boxes.

## 3. Restricting the three-dimensional Green energy to a plane

Let `q` be a finitely supported real function on `Z^2`, placed in one
coordinate plane in `Z^3`. Its Green energy is

\[
 \mathcal E(q)=\int_{[-\pi,\pi]^2}
  |\widehat q(k)|^2 W(k)\frac{dk}{(2\pi)^2},
 \qquad
 W(k)=\int_{-\pi}^{\pi}
  \frac{dt/(2\pi)}{\lambda_2(k)+2(1-\cos t)}.
 \tag{IC7}
\]

The substitution `u=tan(t/2)` evaluates the last integral:

\[
 W(k)=\frac1{\sqrt{\lambda_2(k)(\lambda_2(k)+4)}}
 \le\frac1{2\sqrt{\lambda_2(k)}}.
 \tag{IC8}
\]

The singularity at zero is integrable in two dimensions. Plane
translation and changes of coordinate orientation leave this energy
unchanged.

### 3.1 The full plane-square operator has norm at most its side

If `q` is supported on an `n` by `n` square, then
`|qhat(k)|<=n||q||_2`. Split the integral at `|k|=1/n`. Since
`lambda_2(k)` is comparable to `|k|^2` on the Brillouin zone, the
integral of `W` in the inner disk is at most `C/n`; its contribution
is at most `Cn||q||_2^2`. Outside that disk, `W<=Cn`, and Parseval
bounds the remaining contribution by the same quantity. Hence

\[
 \mathcal E(q)\le C n\|q\|_2^2.
 \tag{IC9}
\]

This elementary Fourier estimate will also supply the unconditional
source fluctuation envelope in Section 6. It does not use a spatial
pointwise Green-kernel estimate.

### 3.2 Patch-mean-zero sources improve the side to the patch size

Partition the square into disjoint rectangular patches whose side
lengths are at most `ell`. Suppose `q` has sum zero on every patch.
On each nontrivial patch solve its discrete Neumann equation

\[
 -\Delta^{\rm N}_{\rm patch}u=q,
 \qquad\sum_{\rm patch}u=0.
\]

The first nonzero Neumann eigenvalue is at least `c ell^{-2}`. For
completeness, the path eigenvectors are
`cos(pi j(i-1/2)/n)` with eigenvalues `4 sin^2(pi j/(2n))`;
direct substitution verifies this formula. Rectangle eigenvalues are
the sums of the two path eigenvalues. The inequality
`sin t>=2t/pi` on `[0,pi/2]` gives the claimed lower bound. A
singleton patch has zero source and needs no equation.

Let `h` be the edge gradient of `u` on internal patch edges and zero
on every edge joining different patches. Extend it by zero outside the
square. Its full-lattice divergence is `q`, and

\[
 \|h\|_2^2
 =\sum_{\rm patches}\langle q,
             (-\Delta^{\rm N}_{\rm patch})^{-1}q\rangle
 \le C\ell^2\|q\|_2^2.
 \tag{IC10}
\]

Fourier Cauchy--Schwarz applied to this divergence gives

\[
 \int\frac{|\widehat q(k)|^2}{\lambda_2(k)}
              \frac{dk}{(2\pi)^2}
 \le\|h\|_2^2.
 \tag{IC11}
\]

Combining (IC8), Cauchy--Schwarz in momentum space, Parseval, and
(IC10)--(IC11) proves

\[
 \boxed{
 \mathcal E(q)
 \le\tfrac12
       \left(\int|\widehat q|^2\right)^{1/2}
       \left(\int\frac{|\widehat q|^2}{\lambda_2}\right)^{1/2}
 \le C\ell\|q\|_2^2.
 }
 \tag{IC12}
\]

Both integrals in the middle expression use normalized Haar measure.
The cancellation on each patch, rather than a pointwise correlation
upper bound, is responsible for the gain from `m` to `ell`.

## 4. Six faces, a deterministic projection, and the spectral count

Write a boundary direction as six face components `q_1,...,q_6`.
The physical spin source in `q dot B` is the sum of the six
plane-supported sources `beta_c q_j`, shifted to their inner faces.
Since `G_3` is a positive quadratic form,

\[
 \mathcal E_3\!\left(\sum_{j=1}^6v_j\right)
 \le6\sum_{j=1}^6\mathcal E_3(v_j).
 \tag{IC13}
\]

This also follows pointwise from
`|sum_j vhat_j|^2<=6 sum_j |vhat_j|^2` in its Fourier integral.
In particular it handles overlapping edge and corner labels without
discarding any cross-face covariance.

Partition each face by consecutive coordinate intervals of length
`ell`, with a possibly shorter final interval. Let `P_{m,ell}` be
the orthogonal projection onto the direct sum of constants on all
patches. A vector in its orthogonal complement has zero sum on every
patch. Apply (IC6), (IC12), and (IC13) to obtain (IC1). Applying
(IC9) instead yields the full bound

\[
 \|\Sigma_m\|_{\rm op}\le C m.
 \tag{IC14}
\]

For an error `epsilon m`, take `ell` proportional to `epsilon m`,
with its proportionality constant smaller than the reciprocal of the
constant in (IC1). If rounding gives `ell<1`, use the identity
projection; in that case `6(m-1)^2<=C epsilon^{-2}`. Otherwise the
rank bound in (IC1) is also at most `C epsilon^{-2}`. Thus

\[
 \boxed{
 \#\{j:\lambda_j(\Sigma_m)>\epsilon m\}
 \le C\epsilon^{-2}.
 }
 \tag{IC15}
\]

The min--max principle proves this directly from (IC1). Equivalently,
after enlarging the constant for the few largest eigenvalues,
`lambda_j(Sigma_m)<=Cm j^{-1/2}`. The same conclusions hold for
each positive matrix in (IC2).

The projection here is geometric, not spectral. Accordingly (IC1)
bounds the discarded **quadratic block** `Q Sigma_m Q`, where
`Q=I-P`; it does not claim
`||Sigma_m-P Sigma_m P||<=C ell`. Positivity only immediately
controls the cross block by `C sqrt(m ell)`. The eigenvalue count
(IC15) is nevertheless valid. This distinction matters when using
the result as a matrix approximation rather than as a bound on
discarded source directions.

Nor does fixed-rank quadratic control bound the trace of the discarded
covariance uniformly in `m`. Statements about the entire boundary
vector in Euclidean mean-square distance require additional estimates.

## 5. What the actual record average buys

Under the original `mu`, the DLR kernel inside `I_m` given its entire
exterior is the finite Ising cube with the actual adjacent spins fixed.
Thus `H(R)` in (IC2) is exactly the Hessian appearing in the earlier
retained-action derivation, at the actual binary record and zero
interior background.

Taking total covariance proves, with `Q=I-P_{m,ell}`,

\[
 \begin{aligned}
 &Q\,E_\mu H(R)\,Q\succeq0,\qquad
 Q\operatorname{Cov}_\mu(E[B\mid R])Q\succeq0,\\
 &Q\left[E_\mu H(R)+\operatorname{Cov}_\mu(E[B\mid R])\right]Q
       \preceq C\ell I.
 \end{aligned}
 \tag{IC16}
\]

Consequently one projection works for the averaged response of any
number of intermediate conditional integrations, and for the final
predictor covariance, at this same outer scale. This follows by
splitting total variance into the corresponding orthogonal
martingale increments; their positive matrices sum to a part of
`Sigma_m`. No depth factor is introduced.

The abstract Walsh family in the earlier retained-action note does
not contradict (IC16). That family need not be the conditional
covariance decomposition of a homogeneous Ising state obeying the
signed Fourier bound (IC6). Conversely, (IC16) does not rule out
record-specific strong rotations on rare records. For a fixed
deterministic `q` in the geometric complement, Markov gives

\[
 \Pr_\mu\{q^{\mathsf T}H(R)q>\tau m\|q\|_2^2\}
 \le\frac{C\ell}{\tau m},
 \tag{IC17}
\]

but no union bound over all record-adapted directions is asserted.
The direction must remain fixed before averaging.

## 6. Sharp full-law budgets from the preexisting neutral-source bound

### 6.1 The variance-sensitive input is already BM10

For every deterministic \(q\perp\operatorname{ran}P_{m,\ell}\), the
preexisting [BM10][BM] gives the stronger bound

\[
 E_\mu e^{tq\cdot B}
 \le \exp\{t^2d_q^2/2\},
 \qquad d_q^2=c_\beta\ell\|q\|_2^2,
 \qquad c_\beta=5\beta_c/4.
 \tag{IC18}
\]

The original note states the construction on square patches. The
same outward flow, with depth \(\ell\), works for rectangles whose
two side lengths are at most \(\ell\): the Neumann gap used in its
tangential energy is still at least \(4/\ell^2\). The normal and
tangential energies remain at most \(\ell\|q\|^2\) and
\(\ell\|q\|^2/4\), respectively. Thus the same constant applies to
the final shorter rectangles used here. This is a direct extension
of its construction, not a new geometric mechanism.

Spin-flip symmetry centers \(X=q\cdot B\). The two elementary
consequences needed for full-law perturbations are

\[
 E_\mu X^4\le16d_q^4,\qquad
 E_\mu e^{X^2/(4d_q^2)}\le\sqrt2 .
 \tag{IC19}
\]

The first follows by integrating the Chernoff tail
\(\Pr(|X|>t)\le2e^{-t^2/(2d_q^2)}\). The second is Gaussian
integration of (IC18) and is already recorded as BM19.
Zero directions are treated separately and give zero response.

### 6.2 Arbitrary likelihood and entropy perturbations

Let \(\nu=w\mu\), \(w\ge0\), \(E_\mu w=1\), with no Gibbs,
association, or conditional-kernel hypothesis on \(\nu\).
If \(\|w\|_2\le R_2\), then

\[
 \operatorname{Var}_\nu X
 \le E_\nu X^2
 \le \|w\|_2(E_\mu X^4)^{1/2}
 \le4R_2d_q^2.
 \tag{IC20}
\]

If instead \(D(\nu\Vert\mu)\le D_0\), the entropy variational
inequality applied to \(X^2/(4d_q^2)\) and (IC19) gives

\[
 \operatorname{Var}_\nu X
 \le E_\nu X^2
 \le4d_q^2[D_0+\tfrac12\log2].
 \tag{IC21}
\]

Here \(X\) is a bounded local spin observable, so the variational
inequality has no truncation or integrability gap. Taking the
supremum over unit vectors in the geometric complement proves
(IC3). The estimates also bound the squared discarded mean
\((E_\nu X)^2\).

For an entropy budget, choose the relative patch side of order
\(\epsilon/(D_0+1)\). The rank is at most
\(C((D_0+1)/\epsilon)^2\), uniformly in \(m\); for a likelihood
budget it is at most \(C(R_2/\epsilon)^2\). Take the identity
projection if the required patch size falls below one.

For every retained sigma-algebra, total covariance under \(\nu\)
splits into two positive matrices. Therefore the same result
controls both \(E_\nu\operatorname{Cov}_\nu(B\mid R)\) and
\(\operatorname{Cov}_\nu(E_\nu[B\mid R])\), and every nested
martingale allocation at the same outer scale. These claims use
the new law's own predictor and conditional covariance. There is
no candidate conditional sub-Gaussian hypothesis: the only
fluctuation envelope used is the inherited reference-law BM10.

The existing BM33 covers bounded original source tilts and
nonlinear charts. The present contribution is the explicit
arbitrary-full-law likelihood/entropy formulation (IC20)--(IC21)
and its application to total, conditional, and predictor covariance.
It is a corollary of the preexisting neutral-source bound.

### 6.3 Full-law entropy cost of compressing a weak boundary source

There is a concrete source family for which the entropy budget is
paid and the discarded coordinates can be removed at full-law cost.

First obtain the coarse global proxy, for all real boundary
amplitudes \(v\). Ding--Song--Sun [DSS], Corollary 1.3/(1.4),
applied in enclosing finite free boxes and then passed to the
fixed-local-source limit, gives entrywise
\(\operatorname{Cov}_{\mu_v}(B_u,B_z)
 \le\operatorname{Cov}_\mu(B_u,B_z)\).
For a signed direction \(q\), take absolute coefficients before
using this comparison. Equations (IC6), (IC9), and (IC13) give
\(\operatorname{Var}_{\mu_v}(q\cdot B)\le Am\|q\|_2^2\),
uniformly in \(v\). This passage does not extend signed infrared
Loewner domination to arbitrary fields.

Normalize \(C=B/\sqrt{Am}\), and set

\[
 \psi(v)=\log E_\mu e^{v\cdot C},\qquad
 d\mu^v=e^{v\cdot C-\psi(v)}d\mu .
\]

The preceding bound implies
\(0\preceq D^2\psi(v)\preceq I\) for every real \(v\).
Since \(\psi(0)=0\),

\[
 D(\mu^v\Vert\mu)
 =v\cdot D\psi(v)-\psi(v)
 =\int_0^1 t\,v^{\mathsf T}D^2\psi(tv)v\,dt
 \le\tfrac12\|v\|_2^2 .
 \tag{IC22}
\]

Let \(P=P_{m,\ell}\), \(Q=I-P\), \(\|v\|_2\le r\), and
\(v_s=Pv+sQv\). Orthogonality gives \(\|v_s\|\le r\).
Applying (IC21) with \(D_0=r^2/2\) to each \(\mu^{v_s}\)
and using the exact exponential-family Bregman identity yields

\[
 \begin{aligned}
 &D(\mu^v\Vert\mu^{Pv})+D(\mu^{Pv}\Vert\mu^v)\\
 &\quad=\int_0^1
     \operatorname{Var}_{\mu^{v_s}}(Qv\cdot C)\,ds\\
 &\quad\le C\,\frac{\ell}{m}(1+r^2)\|Qv\|_2^2.
 \end{aligned}
 \tag{IC23}
\]

This is a full-spin-law comparison for this specified source
family. By data processing it also bounds the sum of relative
entropies between any common measurable retained-record marginals.
It is stronger in scope than a conditional-kernel-only replacement
cost. It is not contraction between arbitrary retained laws:
both measures are explicitly prescribed weak source tilts of
the same original state.

### 6.4 Relation to the generic transfer lemma

The earlier draft used a global \(Am\) envelope together with a
small variance and [AM8--AM12][AM], producing an unnecessary
logarithmic loss here. That generic argument remains valid for
the broader reference laws covered by its own hypotheses.
For this homogeneous reference law and these geometric
complements, inherited BM10 gives the stronger envelope
\(c_\beta\ell\), so (IC20)--(IC23) are the appropriate estimates.

## 7. Explicit identification of coordinate spaces across scales

This section spells out the patch labels of the preexisting
multiresolution construction BM13--BM18; it does not claim a new
interscale coordinate construction.

Let a fixed integer `J` divide `m-1`, put `ell=(m-1)/J`, and
divide each face into its `J` by `J` square patches. There are
exactly `6J^2` orthonormal basis vectors

\[
 e^{(m)}_{s,a,b}(u)=\ell^{-1}
    \mathbf 1\{u\text{ belongs to patch }(s,a,b)\},
 \qquad s\in\{1,\ldots,6\},\quad 1\le a,b\le J.
 \tag{IC24}
\]

The labels `(face,a,b)` identify these subspaces isometrically for
all compatible cube sizes. Their normalized boundary coordinates are

\[
 Z^{(m)}_{s,a,b}
 =\frac{e^{(m)}_{s,a,b}\cdot(B-E_\mu B)}{\sqrt m},
 \qquad
 \|Q\Sigma_mQ/m\|_{\rm op}\le C/J.
 \tag{IC25}
\]

No eigenvector transport, eigenvalue gap, or record-dependent basis
choice is required. Unequal final rectangles permit a version for
arbitrary sizes with the same estimates; restricting to divisible
sizes makes the common labels exact and sufficient for this stated
identification.

This is an algebraic identification of coordinate spaces, not an
identification of their probability laws. In particular it does not
compare the laws of `Z^{(m)}` and `Z^{(2m)}`, prove an RG semigroup
on those coordinates, or show contraction of their higher responses.

## 8. What remains outside the result

The preexisting boundary-mode result already pays a specific version
of the roadmap's first gap: at the infrared boundary-response
normalization, the actual zero-field law has a finite-dimensional
geometric source chart, including nonlinear conditional responses
on its stated good-record class. The added statements here make
that same projection usable throughout explicit full-law likelihood
and entropy neighborhoods, and pay a full-law entropy cost for
compressing the specified weak boundary-source family. They do not
replace or reestablish the prior nonlinear chart.

Four limitations are essential.

1. The control is at the outer normalization `B/sqrt(m)` or
   `H/m`. It does not select the target exponent. For example, if
   one instead scales a boundary coefficient vector by
   `m^{Delta-1}` for a hypothetical `Delta>1/2`, the estimate with
   fixed `J` becomes
   `C m^{2Delta-1}/J` for its discarded covariance. The infrared
   estimate alone is therefore not uniform at that stronger
   normalization.
2. The averages concern the actual homogeneous infinite-volume state
   and the likelihood or entropy classes explicitly described above. No
   pointwise all-record projector, arbitrary-background Loewner
   bound, or simultaneous finite-free-box estimate is asserted.
3. Quadratic control does not determine the laws of the retained
   coordinates, their mixed higher cumulants, or the macroscopic
   predictor. The full-law isometry obstruction in
   [observable-quotient.md](observable-quotient.md) remains relevant.
4. Nothing here shows that two successive critical coarse laws have
   a uniformly bounded likelihood ratio, identifies their critical
   tangent class, or proves the genuine source-rescaling contraction
   O1. The same geometric labels do not provide those dynamical
   comparisons.

Thus full-sequence uniqueness, fixed nonzero pure-power amplitude,
non-Gaussianity, and full conformal covariance remain open.

## 9. Provenance

The signed infrared input and its limiting prescriptions were read
in the primary sources [IR] and [ADCS]. Equation references to ADCS
above use its HTML rendering; the PDF rendering numbers the displayed
formulas in Section 3.3 one lower. The arbitrary-field comparison
used only in the global envelope is [DSS].

The initial source reading followed the roadmap to the older
retained-action note. Before publication, the already present
[balaban-boundary-mode.md][BM] was read in full at the starting
base commit. That revealed and corrected the following overlap:

* BM1--BM12 already prove the geometric rank bound, a stronger
  variance-sensitive source MGF bound, the total-variance bound,
  and the nested-stage allocation. The predictor quadratic
  consequence is immediate from its BM11 and total covariance.
* BM13--BM32 already construct deterministic multiresolution
  coordinates and nonlinear typical-record source charts.
* BM33 already extends those charts to bounded original source
  tilts, and BM37--BM49 give further all-record centered-source
  control and response-record reconstruction.

Accordingly the plane-resolvent proof in Sections 2--4 is recorded
as an alternative derivation of an inherited result. The explicit
arbitrary-full-law likelihood/entropy estimates (IC20)--(IC21)
and global weak-source entropy comparison (IC23) are the added
corollaries. Their main input is inherited BM10, not a new
geometric mode theorem. The generic transfer lemma in
[adaptive-mode-budget.md][AM] is useful under its broader
hypotheses, but its logarithmic loss is unnecessary here.

No exhaustive literature-priority claim is made. The novelty
boundary above is a comparison with the relevant preexisting
repository work, not a claim of first publication.

[IR]: https://math.caltech.edu/SimonPapers/65.pdf
[ADCS]: https://arxiv.org/html/1311.1937v3
[DSS]: https://arxiv.org/html/2107.09243v3
[AM]: adaptive-mode-budget.md
[BM]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md
