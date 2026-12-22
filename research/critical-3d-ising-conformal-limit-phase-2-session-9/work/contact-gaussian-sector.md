# Local contact noise with a quantitative joint source comparison

Date: 2026-10-28 (America/Los_Angeles). Fifth exploration batch, starting
from `main@15b515e7baef229dc48c925aa722bb5cb84227ca`. The complete
[ENTRY.md](../ENTRY.md) was reread. These are author derivations, without
an additional independent review or a literature-priority claim.

**Seventh-batch continuation.** The larger action coefficient $a$ is treated
for fixed one-parity nonlinear contacts in
[nonlinear contact actions](nonlinear-contact-actions.md), including finite
scalar translations for even contacts. Growing-block conditional predictors
have separate strong and nonlinear-source budgets in
[growing contact replacement](growing-contact-replacement.md). Neither
extension is inferred merely by evaluating this fixed-source Gaussian
theorem at a diverging source parameter.

**Tenth-batch continuation.** [Fixed-strength conditional noise](fixed-strength-contact-noise.md)
allows weak interactions among the integrated spins. With their exact
inhomogeneous conditional means subtracted, the noise has an explicit
spatially varying Gaussian intensity, a conditional-transform error
$O(a)$, and joint slow-source factorization. The complete conditional
covariance sum replaces the finite-range coefficient used here.
Its intensity can vary even when the slow magnetic amplitude is
separately calibrated.

**Twelfth-batch continuation.** [Conditional stress noise](conditional-stress-noise.md),
SN27--SN32, improves the comparison for spin-flip-even contacts:
magnetic-only factorization has error \(O(a)\), while joint
local-even sources retain an explicit order-\(a^{1/2}\) contact
covariance and leave \(O(a)\) error. SN3--SN26 identifies the
actual tensor/residual conditional covariance and its first
random even-field correction, and strengthens the raw
non-tightness to vanishing probabilities in fixed bounded
intervals. The underlying contact Gaussian theorem remains the
one already proved here.

## 1. Inherited result and the extension made here

The frozen [dynamic-locality note][dynamic], read in full, already proves
the exact nearest-neighbor covariance of the bare heatbath force, strict
positivity of its covariance sum, and its unconditional finite-dimensional
white-noise limit. Its equation (20) also proves independence from a
limiting smooth magnetic field under a stated pointwise two-point power
envelope. Those results, including the basic Gaussian-ODE method, are
inherited. They are not new discoveries of this batch.

The extension here has four parts:

1. Any fixed finite family of bounded **block-conditional contacts** is
   allowed, including nonlinear contacts and fixed periodic site masks.
2. The comparison holds jointly with slow local-observable sources in a
   paid exponential-moment neighborhood. For magnetic sources, the
   same-mesh one-bump bound M0 suffices; no pointwise spin power is used.
3. The complete complex generating functions and every fixed derivative
   factorize, with an explicit error. For contacts of one common spin
   parity this error is
   \[
   O\!\left(a+\sum_j|c_{a,j}|a^{-3/2}\right),
   \tag{CN1}
   \]
   where the slow source coefficients are $c_{a,j}$. Magnetic variance
   normalization gives $O(a^{1/2})$.
4. The noise converges as a full tempered distribution. Along any joint
   magnetic/even-core field subsequence, it is independent of that entire
   limiting vector. The even-core application uses the companion
   [local-even Laplace theorem](even-core-laplace-control.md).

The factorization concerns the stated slow observables. It does not make
the noise independent of every bounded function of the original spins;
the noise itself is a function of those spins. No time process, dynamical
scaling limit, or stress Ward identity is constructed.

**Sixth-batch continuation.** The [moderate contact experiment](moderate-contact-tilts.md)
studies a larger action coefficient $a$ on one parity. Exact conditional
integration retains a centered $a^2q$ field and a deterministic magnetic
drift. Under target-power M0 both disappear from slow-field experiments,
although the two complete spin laws have total variation tending to one.
This does not follow by substituting a growing parameter into the
fixed-source Gaussian comparison below.

**Concurrent-source update.** Session 8's [heatbath observable quotient][ho],
HO1--HO13, already treats nonlinear conditional contacts, their exponential
source comparison, and a relative-entropy bound under explicit influence
and coefficient budgets. Those results were inspected during integration.
No novelty is claimed here for nonlinear contact concentration or for the
general observation that contacts disappear at a slower normalization.
The additional conclusion below identifies their own-scale Gaussian law
and its complete joint analytic comparison with the stated slow fields.

## 2. A fixed finite contact family

Let $\mu$ remain the prescribed critical, zero-field, nearest-neighbor
infinite-volume free Ising state. For $\alpha=1,\ldots,k$, choose a finite
block $S_\alpha$ and a bounded real local function $N^\alpha$, with fixed
finite support $K_\alpha\supset S_\alpha$, satisfying

\[
\Pi_{S_\alpha}N^\alpha
:=\mu[N^\alpha\mid\sigma_{S_\alpha^c}]=0.
\tag{CN2}
\]

One may enlarge $K_\alpha$ to contain $S_\alpha^+$. The function may also
depend on finitely many spins farther outside the block; those are fixed
parameters in (CN2). The [finite contact quotient][contacts], C6--C7,
identifies this class with the appropriate finite heatbath-contact span.
Every bounded block innovation $F-\Pi_SF$ is an example.

Write $N_x^\alpha=\tau_xN^\alpha$. If the support of $N_y^\gamma$ misses
$x+S_\alpha$, conditional centering gives
$\mu(N_x^\alpha N_y^\gamma)=0$. Hence all cross-covariance kernels of
the fixed family have finite support. Each record has mean zero.

Let $m_\alpha(x)$ be bounded real functions periodic under one fixed
finite-index translation subgroup $\Lambda\subset\mathbb Z^3$. Put
$P=\mathbb Z^3/\Lambda$ and choose representatives for this finite set.
For real Schwartz tests $h_\alpha$, define

\[
W_a^\alpha(h_\alpha)
=a^{3/2}\sum_xm_\alpha(x)h_\alpha(ax)N_x^\alpha.
\tag{CN3}
\]

The matrix

\[
\gamma_{\alpha\gamma}
=\frac1{|P|}\sum_{r\in P}\sum_{d\in\mathbb Z^3}
m_\alpha(r)m_\gamma(r+d)
\mu(N_0^\alpha N_d^\gamma)
\tag{CN4}
\]

is a finite sum. It is symmetric and positive semidefinite, as follows
also from the finite-mesh covariance limit below. Its entries may vanish;
a contact that is itself a translation difference can have zero
white-noise intensity.

For the selected tests set

\[
\Gamma_{\alpha\gamma}
=\gamma_{\alpha\gamma}\int h_\alpha(z)h_\gamma(z)\,dz,
\qquad
(\Gamma_a)_{\alpha\gamma}
=\mu[W_a^\alpha(h_\alpha)W_a^\gamma(h_\gamma)].
\tag{CN5}
\]

Finite covariance support, periodic Riemann sums, and smoothness give
$\Gamma_a=\Gamma+O(a)$. All statements use all small real meshes.

### 2.1 Uniform noise exponential moments

Color the translated blocks with finitely many colors so that distinct
same-color interiors have no connecting edge and every record's support
misses all other same-color interiors. Conditional on the exterior of
their union, the block spins are independent and each record is centered.
The bounded-variable exponential inequality and Holder over colors give

\[
\mu\exp\left(t\sum_xu_xN_x^\alpha\right)
\le\exp\left(C_\alpha t^2\sum_xu_x^2\right).
\tag{CN6}
\]

This is the inherited coloring argument in [C9--C10][contacts], with the
fixed support enlarged if needed. Another finite Holder step handles the
whole family. Consequently

\[
\sup_{a\le1}\mu\exp\left(T\sum_\alpha|W_a^\alpha(h_\alpha)|\right)
<\infty
\quad\text{for every fixed }T<\infty.
\tag{CN7}
\]

Initially use finite sums. At a fixed mesh, the Schwartz sums converge
absolutely because the records are bounded, so truncation passes these
estimates to the full fields.

## 3. Slow sources and the comparison theorem

Choose finitely many fixed bounded local records $F^j$, real Schwartz
tests $f_j$, and coefficients $c_{a,j}$. Centering $F^j$ is optional. Set

\[
X_a^j=c_{a,j}\sum_yf_j(ay)F_y^j,
\qquad
\delta_a=a^{-3/2}\sum_j|c_{a,j}|\longrightarrow0.
\tag{CN8}
\]

Assume that for some $r>0$ the selected sources have the uniform envelope

\[
\sup_a\mu\exp\left(4r\sum_j|X_a^j|\right)<\infty.
\tag{CN9}
\]

For an arbitrary larger source ball, use (CN9) at its corresponding
radius. Magnetic M0 supplies every fixed radius. For centered local-even
$a^2$ fields, the companion Laplace theorem supplies a fixed neighborhood.

Write

\[
Z_a(z,u)=\mu\exp\left(\sum_jz_jX_a^j+
                   \sum_\alpha u_\alpha W_a^\alpha(h_\alpha)\right).
\tag{CN10}
\]

Suppose first that all $N^\alpha$ have one common spin-flip parity
(all odd or all even). Then for every fixed $T$, uniformly on
$\|z\|_1\le r$, $\|u\|_1\le T$,

\[
\boxed{
\left|Z_a(z,u)-Z_a(z,0)
             \exp\left(\tfrac12u^{\mathsf T}\Gamma_a u\right)\right|
\le C_{r,T}(a+\delta_a).
}
\tag{CN11}
\]

Replacing $\Gamma_a$ by $\Gamma$ preserves this error. Every fixed mixed
derivative in $z,u$ obeys the same estimate on smaller source balls, by
Cauchy's formula. If contacts of both spin parities are included, the
same proof gives $C_{r,T}(a^{1/2}+\delta_a)$; the covariance matrix has
zero entries between the two spin-parity sectors.

The theorem includes a mesh-dependent bounded family inside one fixed
finite-dimensional contact space: the constants can be taken uniform
when supports and sup norms are uniformly fixed. A growing support is
not covered by this assertion.

## 4. A local conditional expansion

The proof retains the actual conditional law. For a finite probability
law $\nu$, a bounded centered $N$, and a complex local perturbation $V$
whose oscillation is at most $\varepsilon$, subtracting one value of $V$
and expanding the two finite exponential sums gives, for small
$\varepsilon$,

\[
\frac{\nu(Ne^V)}{\nu(e^V)}
=\operatorname{Cov}_\nu(N,V)
 +O(\|N\|_\infty\varepsilon^2).
\tag{CN12}
\]

Indeed the denominator after the subtraction differs from one by
$O(\varepsilon)$, its modulus is bounded below, and the centered
numerator is $\nu(NV)+O(\|N\|_\infty\varepsilon^2)$. Thus (CN12) is
uniform in the exterior spin record and also holds for complex sources.

Apply this at $x+S_\alpha$ to the exponent $L_a=z\cdot X_a+u\cdot W_a$.
Only finitely many noise and slow-source records depend on this block.
For fixed parameter balls its conditional oscillation is bounded by

\[
C_{r,T}\left(a^{3/2}+\sum_j|c_{a,j}|\right)
=O(a^{3/2}),
\tag{CN13}
\]

uniformly in $x$. For the weighted error sum one retains the Schwartz
envelopes of the finitely many nearby profiles. Conditional covariances
in (CN12) are finite local functions of the exterior spins; no changed
infinite-volume state or attractive tilted multispin model is assumed.

Define the empirical covariance coefficient

\[
\begin{split}
K_a^{\alpha\gamma}
={}&a^3\sum_x\sum_d
m_\alpha(x)h_\alpha(ax)
m_\gamma(x+d)h_\gamma(a(x+d))\\
&\hspace{12mm}\cdot
\Pi_{x+S_\alpha}(N_x^\alpha N_{x+d}^\gamma).
\end{split}
\tag{CN14}
\]

Only finitely many $d$ have a nonzero conditional covariance: a record
measurable outside $x+S_\alpha$ gives zero. Because the first factor has
zero conditional mean, the displayed conditional expectation is exactly
that conditional covariance. In particular,

\[
\mu K_a^{\alpha\gamma}=(\Gamma_a)_{\alpha\gamma}.
\tag{CN15}
\]

For the slow-source terms the corresponding coefficient is

\[
J_a^{\alpha j}
=a^{3/2}c_{a,j}\sum_{x,y}
m_\alpha(x)h_\alpha(ax)f_j(ay)
\Pi_{x+S_\alpha}(N_x^\alpha F_y^j).
\tag{CN16}
\]

Again only a fixed finite set of $y-x$ contributes, so

\[
\|J_a^{\alpha j}\|_\infty
\le C|c_{a,j}|a^{-3/2}.
\tag{CN17}
\]

Multiply (CN12) by $a^{3/2}m_\alpha(x)h_\alpha(ax)$ and sum over $x$.
The quadratic remainder costs
$O(a^{-3/2}(a^{3/2}+\sum|c_{a,j}|)^2)=O(a^{3/2})$.
Equations (CN7), (CN9), and Holder bound the required exponentials.
The result is

\[
\partial_{u_\alpha}Z_a(z,u)
=\sum_\gamma u_\gamma\mu[e^{L_a}K_a^{\alpha\gamma}]
 +\sum_jz_j\mu[e^{L_a}J_a^{\alpha j}]
 +O_{r,T}(a^{3/2}).
\tag{CN18}
\]

The inequality for a finite truncation has constants independent of its
radius. Absolute Schwartz summability and the same envelopes pass (CN18)
to the infinite lattice. Thus source truncation adds no unrecorded error.

## 5. The covariance coefficients self-average at a paid rate

The [even-core envelope][even], EC29 and EC33, gives for any fixed bounded
local even record $V$ and any fixed Schwartz $g$

\[
\left\|a^3\sum_xg(ax)(V_x-\mu V)\right\|_2\le C_{V,g}a.
\tag{CN19}
\]

The estimate also holds with a bounded periodic mask and for uniformly
bounded Schwartz families. To see the normalization directly, its
covariance is bounded by finitely many translates of $G^2$; the infrared
bound makes the variance of the $a^2$ sum bounded, and the extra factor
$a$ gives (CN19).

If $N^\alpha,N^\gamma$ have the same spin parity, each local coefficient
in (CN14) is even. The conditional map commutes with simultaneous global
spin flip. Therefore

\[
\|K_a^{\alpha\gamma}-(\Gamma_a)_{\alpha\gamma}\|_2
\le C a.
\tag{CN20}
\]

For a coefficient of odd parity, the local-function FKG majorant used in
the inherited [dynamic note][dynamic], together with $G(x)\le C/(1+|x|)$,
instead gives $O(a^{1/2})$. This supplies the mixed-parity variant without
asserting a squared-correlation bound for odd functions.

By (CN7), (CN9), and Cauchy--Schwarz, replacing $K_a$ by its mean inside
the exponential in (CN18) costs $O_{r,T}(a)$. Using (CN17) yields

\[
\partial_{u_\alpha}Z_a(z,u)
=\sum_\gamma u_\gamma(\Gamma_a)_{\alpha\gamma}Z_a(z,u)
 +O_{r,T}(a+\delta_a).
\tag{CN21}
\]

For fixed $u$, apply (CN21) along $tu$, $0\le t\le1$. Multiplication by
$\exp[-t^2u^{\mathsf T}\Gamma_a u/2]$ makes the derivative bounded by
the same error on the fixed parameter ball. Integration proves (CN11).
The proof works for complex $z,u$; it is not an argument only at imaginary
parameters followed by an unsupported analytic continuation.

## 6. Magnetic and even-core applications

### 6.1 Original magnetic sources need only M0

For $F^j=\sigma_0$ and $c_{a,j}=b_a$, the inherited magnetic Gaussian
envelope supplies (CN9) at every fixed radius under M0. The [matched
response note][matched] records that the classical critical lower bound
and M0 imply

\[
b_a^2a^{-3}\le C_\rho M a,
\qquad |b_a|a^{-3/2}=O(\sqrt M\,a^{1/2}).
\tag{CN22}
\]

Hence the full contact/magnetic entire generating functions and all
fixed mixed derivatives factorize with $O(a^{1/2})$ error at actual
variance normalization, on all small real meshes. At a prospective
target power $b_a=c a^{3-\Delta}$, the more explicit error is
$O(a+a^{3/2-\Delta})$ for contacts of one spin parity, conditional on M0.
The noise alone has the improved $O(a)$ entire-source comparison in
(CN11). The bare-force white-noise theorem itself remains inherited.

### 6.2 Joint separation from the natural even scalar fields

For fixed local even $F$, put

\[
\mathcal E_a(F,f)=a^2\sum_xf(ax)(F_x-\mu F).
\tag{CN23}
\]

The companion [Laplace control](even-core-laplace-control.md) supplies
(CN9) for finitely many such fields, jointly with the magnetic vector,
on a fixed neighborhood of the even parameters and every fixed magnetic
source ball. Their coefficient is $c_a=a^2$, so their additional cost in
(CN8) is $a^{1/2}$.

It follows that local contact noise is independent, in every joint
subsequential limit, of both the magnetic field and these even scalar
fields. Every fixed mixed moment factors accordingly. This applies to
$D$, $T$, bounded combinations $D+\kappa T$, and the cube scalar in the
curvature formula. It does not claim that those even fields have a unique
limit or that their unscaled thermal response has been canceled.

### 6.3 Full-field meaning

Finite covariance range or (CN6) gives a common Schwartz-seminorm bound
for $\mu|W_a^\alpha(h)|^2$. The negative-Hermite-space argument in
[analytic scalar response][analytic], Section 6, gives tightness of the
finite contact family as random tempered distributions. The same
argument already applies to the magnetic field under M0 and to the
even fields above.

Equation (CN11) identifies every contact-field subsequential law as the
same centered vector white noise with covariance
$\gamma_{\alpha\gamma}\int h g$. The finite-dimensional Gaussian law
and its characteristic functional determine the distributional law, so
the contact family converges on the full real-mesh family. Along any
joint subsequence of the remaining fields, (CN11) identifies a product
law with that contact noise. The exponential envelopes give all fixed
mixed-moment passage. No uniqueness of the critical magnetic or even
field is needed for this product-law conclusion.

## 7. Both lattice parities of the bare heatbath force

Put $\xi_x=\sigma_x-m_x$, $m_x=\tanh(\beta_cH_x)$,
$q=\mu(1-m_0^2)$, and

\[
d=\mu[(1-m_0^2)\partial_0^B m_{e_1}]>0.
\tag{CN24}
\]

The strict inequality uses finite $\beta_c>0$: both factors are strictly
positive for every spin configuration. The exact inherited covariance is
$q$ at zero, $-d$ at a nearest neighbor, and zero elsewhere. Its sum
$r_0=q-6d>0$ is proved in [dynamic-locality][dynamic], (4)--(9), without
a critical power assumption.

Apply the present theorem with the even and odd site masks. The two
noise fields converge jointly to vector white noise with intensity

\[
\boxed{
\gamma=\frac12
\begin{pmatrix}q&-6d\\-6d&q\end{pmatrix}.
}
\tag{CN25}
\]

The factor $1/2$ is the exact parity density in (CN4), and the negative
off-diagonal entry retains all six nearest-neighbor cross contacts. Its
eigenvalues are $(q-6d)/2$ and $(q+6d)/2$, both positive. Thus the two
parity noises are correlated; their sum has the already known intensity
$r_0$, and their difference has intensity $q+6d$. The whole vector is
asymptotically independent of the magnetic/even-core limits in Section 6.

A short alternative lower bound uses the nonlinear Walsh sector. For
$t=\tanh(2\beta)$, the coefficient of any five-neighbor monomial in
$m_x$ is exactly

\[
a_5(\beta)=\frac{\tanh(6\beta)-4\tanh(4\beta)+5\tanh(2\beta)}{32}
=\frac{t^5}{2(1+t^2)(1+3t^2)}>0.
\tag{CN26}
\]

Condition on all even spins. The odd spins are independent, with
conditional variance at least $q_* =\operatorname{sech}^2(6\beta)$.
In $\sum_xw_x\xi_x$, each five-element subset of an even site's
six-neighbor star has coefficient $-w_xa_5$ in the orthogonal expansion
in centered odd spins. Two distinct nearest-neighbor stars intersect
in at most two sites, so these degree-five subsets are unique. There
are no higher odd degrees in a function of six spins. Conditional
variance therefore gives

\[
\operatorname{Var}\sum_xw_x\xi_x
\ge6a_5(\beta)^2q_*^5\sum_{x\ {\rm even}}w_x^2.
\tag{CN27}
\]

Conditioning on the other parity and taking the larger bound yields
$3a_5(\beta)^2q_*^5\sum_xw_x^2$. Flat growing-box weights in the exact
covariance formula consequently give

\[
r_0\ge3a_5(\beta)^2q_*^5>0\qquad(\beta>0).
\tag{CN28}
\]

This is an additional explicit lower bound, not the first positivity
proof. At $\beta=0$, the inherited formula gives $r_0=1$ directly.
No numerical value of the critical coupling enters these statements.

### 7.1 The actual quadratic anisotropy noise

The [retained-response identity][retained], RS8, has the local even contact

\[
N_x^{\rm quad}
=\frac13\sum_i\xi_{x-e_i}\xi_{x+e_i}
-\frac16\sum_{i<j}\sum_{s,t=\pm1}
                  \xi_{x+se_i}\xi_{x+te_j}.
\tag{CN29}
\]

Its contact block is the six neighbors of $x$. Given the opposite
parity, those spins are independent and each $\xi$ is centered, so
(CN2) holds. The record has radius-two support and even spin parity.
The general theorem therefore applies to the actual quadratic noise,
including both center-parity masks simultaneously, jointly with the
magnetic and even-core fields.

Its same-parity intensity is particularly explicit. Set

\[
A_q=\mu(q_{e_1}q_{-e_1}),\qquad
D_q=\mu(q_{e_1}q_{e_2}),\qquad q_x=1-m_x^2.
\tag{CN30}
\]

Conditional orthogonality of distinct pair products gives
$\mu[(N_0^{\rm quad})^2]=(A_q+D_q)/3$. Two distinct same-parity
stars have a common pair only when their centers differ by a face
diagonal. Each of the twelve such displacements contributes $D_q/36$;
all other same-parity covariances vanish. Thus either center-parity
white-noise component has intensity

\[
\boxed{\gamma_{EE}^{\rm quad}=\gamma_{OO}^{\rm quad}
=\frac{A_q+2D_q}{6}\ge\frac{q_*^2}{2}>0.}
\tag{CN31}
\]

The factor $1/2$ again comes from the center-parity density. The
off-diagonal intensity is retained as the finite original-model sum
$\gamma_{EO}^{\rm quad}=\frac12\sum_{d\ {\rm odd}}
\mu(N_0^{\rm quad}N_d^{\rm quad})$. Only $|d|_1\le3$ can contribute.
No mutual orthogonality or sign for this cross-parity sum is asserted.
Positive semidefiniteness gives
$|\gamma_{EO}^{\rm quad}|\le(A_q+2D_q)/6$.

In particular, the nontrivial microscopic scalar noise in the exact
anisotropy decomposition has a specified Gaussian limit on each parity.
Its independence from the slow core is now a joint analytic statement;
it is compatible with the earlier sharp weak-response subtraction.

## 8. Consequence for the scalar-response program

The exact finite contact dictionary has an identifiable ordinary
Gaussian fluctuation sector at normalization $a^{3/2}$. At magnetic
variance normalization its contribution is smaller by
$b_a a^{-3/2}=O(a^{1/2})$; sharper weak response identities can gain
another magnetic coefficient, as in the preceding scalar-response work.
The microscopic volume-order variances are therefore compatible with
their disappearance from the slow magnetic field and with a separate
nontrivial contact-noise limit.

The new comparison supplies the complete joint source and moment
statement for fixed contact families. It does not identify the finite
contact quotient with the full continuum null space, decide the
particular combined-dictionary certificate for $U$, or select the
signed thermal component of $D+\kappa T$. Growing contact blocks require
tracking the support-dependent constants; the fixed-family theorem
does not silently cover the growing predictors in the previous batch.

[dynamic]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-2/msg/dynamic-locality.md
[contacts]: https://github.com/TheorySwampland/ising-model-cache/blob/add195702d91f7dae77a9241d1560ee972a30d28/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/contact-representatives.md
[even]: https://github.com/TheorySwampland/ising-model-cache/blob/add195702d91f7dae77a9241d1560ee972a30d28/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/even-core-thermal-envelope.md
[matched]: https://github.com/TheorySwampland/ising-model-cache/blob/add195702d91f7dae77a9241d1560ee972a30d28/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/matched-scalar-response.md
[analytic]: https://github.com/TheorySwampland/ising-model-cache/blob/add195702d91f7dae77a9241d1560ee972a30d28/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/analytic-scalar-response.md
[retained]: https://github.com/TheorySwampland/ising-model-cache/blob/add195702d91f7dae77a9241d1560ee972a30d28/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/retained-scalar-response.md
[ho]: https://github.com/TheorySwampland/ising-model-cache/blob/3834f4e5dcebec5918a7cbb658a7b5bc925a9268/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/heatbath-observable-quotient.md
