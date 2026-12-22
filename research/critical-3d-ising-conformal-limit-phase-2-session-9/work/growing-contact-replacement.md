# Growing contact blocks: strong replacement and coefficient costs

Date: 2026-10-28 (America/Los_Angeles). Seventh exploratory batch, read
against `main@d544628bd040d602f735c20fbd9ace3ccf9d4d3a`. The complete
unit entry and root exploration guide were read. Other units remained
read-only. These are author-level derivations, without independent
certification or a claim of literature priority.

**Results.** A conditional innovation on a growing block has a strong
second-moment bound with the susceptibility cost previously obtained
only for a weak source pairing. This pays growing-boundary replacement
in the full distribution topology, and in every fixed magnetic-source
derivative, for blocks of radius \(r=o(R^{2/3})\) at actual variance
normalization. A narrower radius range pays the complete nonlinear
source experiment and all fixed moments. The same argument treats local
even records with a stated, less favorable, one-line covariance bound.

There is also an actual-critical approximation result. Every centered
local record is a uniform limit of finite contact sums. This does not
make the contact representation cheap: a uniform approximation to the
spin channel satisfies an explicit lower bound on its contact and
translation-difference coefficient costs. The all-finite exact
obstruction for the specific \(U\) remains distinct; its critical
exception is not resolved by this note.

**Eighth-batch continuation.** [Surface Poisson contact bounds](surface-poisson-contact-bounds.md)
pays the finite inverse in GR22--GR24 uniformly in every boundary condition:
weighted $L^2$ and supremum coefficient sums have a surface exponential bound.
At a radius of order $\sqrt{\log R}$ they are polynomial in $R$, and the
contact replacement survives one extra magnetic factor $R$, including fixed
local-even source probes. A separate two-copy identity gives larger response-only
radii. The remaining enhanced zero-amplitude condition is stated on the actual
growing boundary predictor; critical uniqueness supplies no quantitative rate
for it.


## 1. Original law, projections, and normalizations

Throughout, \(\mu\) is the original critical, zero-field, unit-coupling,
nearest-neighbor Ising free state on \(\mathbb Z^3\). Write

\[
 G(x-y)=\mu(\sigma_x\sigma_y),\qquad
 \chi(r)=\sum_{|x|_\infty\le r}G(x),\qquad
 B_r=[-r,r]^3\cap\mathbb Z^3.
 \tag{GR1}
\]

The scale \(R\) may be real, with \(\chi(R)=\chi(\lfloor R\rfloor)\)
and integer block radii \(r\); the statements therefore apply to every
real mesh \(a=R^{-1}\downarrow0\).

The finite-range conditional expectation

\[
 P_SF=\mu(F\mid\sigma_{S^c})
 \tag{GR2}
\]

is the actual Gibbs conditional expectation. For a fixed bounded real
local record \(O\) and real Schwartz profile \(h\), take \(r\) at least its
support radius and put

\[
 I_{x,r}=\tau_xO-P_{x+B_r}(\tau_xO),\qquad
 Z_{R,r}(h)=c_R\sum_xh(x/R)I_{x,r}.
 \tag{GR3}
\]

No parity or oddness assumption is needed for the covariance theorem.
The innovation has mean zero. Its local support lies in the union of
the original fixed support and the one-site exterior boundary of its
block. Sums with Schwartz \(h\) are absolutely defined at each fixed \(R\).

Set

\[
 \delta_i(O)=\tfrac12\sup_{\sigma_{i^c}}
             |O(\sigma_i=1)-O(\sigma_i=-1)|,
 \qquad \Omega(O)=\sum_i\delta_i(O),
 \qquad L_O=\sum_i\delta_i(O)\sigma_i.
 \tag{GR4}
\]

The two relevant field coefficients are:

- \(c_R=b_R\), with
  \(b_R^{-2}=\mu[(\sum_x\rho(x/R)\sigma_x)^2]\) for the fixed positive
  reference bump; then \(b_R^2R^3\asymp\chi(R)^{-1}\).
- \(c_R=R^{-2}\) for the retained local-even fields of this unit.

Fixed-dilation susceptibility comparison is the one proved in CQ33 of
[the combined quotient note](combined-contact-quotient.md). We adopt
the already paid original-model bounds

\[
 cR^{4/3}\le\chi(R)\le CR^2,
 \qquad b_R\le CR^{-13/6}.
 \tag{GR5}
\]

Their improved lower bound is the [session-2 boundary-load argument][BL],
already adopted with its primary reflected-current input in MT3a of
[moderate contact tilts](moderate-contact-tilts.md). No pure-power
magnetic normalization or exponent is assumed.

## 2. Conditional expectations contract a monotone covariance envelope

For increasing local functions \(f,g\), conditional FKG gives

\[
 \operatorname{Cov}_\mu(P_Sf,g)
 =\operatorname{Cov}_\mu(f,g)
   -\mu[\operatorname{Cov}_S(f,g)]
 \le\operatorname{Cov}_\mu(f,g).
 \tag{GR6}
\]

The conditional expectation \(P_S\) preserves increasing functions: the
ordinary ferromagnetic conditional law is increasing in its exterior
spins. The original state is associated. Consequently all the
covariances below are nonnegative, and applying (GR6) twice yields

\[
 0\le\operatorname{Cov}_\mu(P_Sf,P_Tg)
 \le\operatorname{Cov}_\mu(P_Sf,g)
 \le\operatorname{Cov}_\mu(f,g).
 \tag{GR7}
\]

The blocks can overlap or coincide. There is no comparison of
conditional covariances for individual boundary configurations.

The functions \(L_O+O\) and \(L_O-O\) are increasing. Therefore their
conditional expectations are increasing as well. Apply FKG to the
four pairs of signs and add the equal-sign and opposite-sign
inequalities, exactly as in CQ28. For local \(O,Q\), this gives

\[
 \begin{split}
 |\operatorname{Cov}_\mu(P_SO,P_TQ)|
 &\le\operatorname{Cov}_\mu(P_SL_O,P_TL_Q)\\
 &\le\operatorname{Cov}_\mu(L_O,L_Q)
 =\sum_{i,j}\delta_i(O)\delta_j(Q)G(i-j).
 \end{split}
 \tag{GR8}
\]

The identity map is permitted in either position. Constants in \(O,Q\)
have no effect because these are covariance inequalities.

Expand two innovations into four covariances and use (GR8). For the
translates of one fixed record,

\[
 |\mu(I_{x,r}I_{y,r})|
 \le4\sum_{i,j}\delta_i(O)\delta_j(O)G(x+i-y-j).
 \tag{GR9}
\]

In addition, if \(|x-y|_\infty>2r+2\), then \(I_{y,r}\) is measurable
outside \(x+B_r\). Conditional centering of \(I_{x,r}\) gives the exact
finite-range statement

\[
 \mu(I_{x,r}I_{y,r})=0
 \quad\text{when }|x-y|_\infty>2r+2.
 \tag{GR10}
\]

This is finite range of the covariance, not independence of all
innovations.

## 3. Strong replacement with the susceptibility budget

Combine (GR9)--(GR10), use
\(2|h_xh_y|\le |h_x|^2+|h_y|^2\), and sum the translated finite-range
kernel. Fixed support shifts are absorbed in a fixed dilation of the
block. The result is

\[
 \boxed{
 \mu|Z_{R,r}(h)|^2
 \le C\Omega(O)^2c_R^2\chi(Cr)
                         \sum_x|h(x/R)|^2
 \le C_h\Omega(O)^2c_R^2R^3\chi(Cr).}
 \tag{GR11}
\]

The proof allows bounded site masks, by inserting the mask into \(h_x\).
It also allows finitely many distinct fixed records and different
block radii, by applying (GR11) separately and the triangle inequality.
There is no Poisson inverse, spectral-gap estimate, or assumption of
weak mixing uniform in a boundary condition.

At actual magnetic variance normalization,

\[
 \|Z_{R,r}(h)\|_2
 \le C_h\Omega(O)
       \sqrt{\frac{\chi(Cr)}{\chi(R)}}
 \le C_h\Omega(O)\frac r{R^{2/3}}.
 \tag{GR12}
\]

Thus \(r=o(R^{2/3})\) is an unconditional sufficient radius range. The
susceptibility-ratio condition is more informative and should be kept
when finer model information is available.

For a fixed local even record at its existing \(R^{-2}\) normalization,

\[
 \|Z_{R,r}(h)\|_2^2\le C_h\Omega(O)^2\frac{\chi(Cr)}R
                       \le C_h\Omega(O)^2\frac{r^2}R.
 \tag{GR13}
\]

Consequently \(r=o(R^{1/2})\) pays strong boundary replacement of the
retained even core, or any fixed thermal counterterm, before a signed
thermal coefficient is selected. The proof uses a \(G\) envelope.
It does **not** show that the sharper fixed-local \(G^2\) envelope
survives a growing conditional projection.

### Full distribution topology

The last bound in (GR11) uses one fixed continuous Schwartz seminorm
\(p(h)\), independently of \(R,r\). Choose a stronger Hilbertian Schwartz
norm \(q\) whose inclusion into the Hilbert space controlling \(p\) is
Hilbert--Schmidt. For a \(q\)-orthonormal basis \((e_n)\),

\[
 \mathbb E\|Z_{R,r}\|_{q'}^2
 =\sum_n\mathbb E|Z_{R,r}(e_n)|^2
 \le C\Omega(O)^2c_R^2R^3\chi(Cr)\sum_np(e_n)^2.
 \tag{GR14}
\]

The series is finite by the choice of \(q\). Such norms can be chosen
from sufficiently high powers of the harmonic oscillator; no
mesh-dependent test space is introduced. Whenever the budget in
(GR11) vanishes, the innovation distribution converges to zero in
mean square in this fixed negative Hilbert space, hence in probability
in \(\mathcal S'\). Every existing joint subsequential distributional limit is
therefore preserved by the boundary replacement.

### A linear insertion into the complete original source experiment

Let \(X_R(z)\) be a fixed finite collection of the original normalized
magnetic and fixed-local odd fields, and, if desired, the local-even
fields in their established complex Laplace neighborhood. The
inherited Gaussian odd-source bound and
[even-core Laplace bound](even-core-laplace-control.md) give
\(\sup_R\mu e^{2\operatorname{Re}X_R(z)}<\infty\) on smaller compact source sets.
Cauchy--Schwarz and (GR11) imply

\[
 \boxed{
 \sup_{z\in K}|\mu[Z_{R,r}(h)e^{X_R(z)}]|
 \le C_K\Omega(O)\sqrt{c_R^2R^3\chi(Cr)}.}
 \tag{GR15}
\]

Cauchy's formula on a slightly larger source set pays every fixed
source derivative with the same rate. In particular all fixed
magnetic polynomial insertions are included. Unlike the preceding
CQ40 argument, (GR15) has no factor \(\exp(Cb_Rr^3)\) and no loss from
a Holder power of \(G\). For \(U\), this directly extends the growing
predictor in CQ37 to \(r=o(R^{2/3})\) for the entire magnetic-source
response, with a new error bounded by the square root of the
susceptibility ratio. The earlier linear-ratio weak bound remains
stronger for bounded smooth cylinders where it applies.

Equation (GR15) contains one innovation insertion. It is not by itself
a comparison of \(\mu e^{X_R+uZ}\) with \(\mu e^{X_R}\).

## 4. Nonlinear source experiments and fixed higher moments

Here a separate exponential budget is retained. Color the block
centers modulo \(2r+3\) in every coordinate. Within one color the
blocks have no connecting NN bonds. Given their complement, their
spins are independent and the corresponding innovations are centered.
Conditional Hoeffding, followed by Holder over the \(N\le(2r+3)^3\)
colors, gives for real \(t\)

\[
 \boxed{
 \mu e^{tZ_{R,r}(h)}
 \le\exp(Ct^2 V_{R,r}),\qquad
 V_{R,r}=\|O\|_\infty^2c_R^2R^3r^3.}
 \tag{GR16}
\]

For finite Schwartz sums the argument is literal; truncation gives
the displayed infinite sum. Each conditional centered variable has
range at most twice the range of \(O\), and the constants depend only
on the fixed profile seminorm. This is the familiar block-color
concentration mechanism, not a newly established susceptibility-scale
exponential inequality.

Put
\(D_R=c_R^2R^3\) and assume \(O\) is nonconstant and fixed. The two paid
bounds are

\[
 \|Z\|_2^2\le C D_R r^2,
 \qquad \mu e^{tZ}\le e^{C t^2 D_Rr^3}.
 \tag{GR17}
\]

For every fixed real \(p>2\), combining the Chebyshev and sub-Gaussian
tails yields

\[
 \boxed{
 \|Z\|_p^p
 \le C_p D_R^{p/2}r^{3p/2-1}
                    [\log(2+r)]^{(p-2)/2}.}
 \tag{GR18}
\]

To see the rate, integrate
\(pt^{p-1}\min\{CD_Rr^2/t^2,\,2\exp[-t^2/(CD_Rr^3)]\}\).
Split at \(t_0^2=C_pD_Rr^3\log(2+r)\). The part below \(t_0\)
is at most \(C_pD_Rr^2t_0^{p-2}\); increasing the fixed constant
in \(t_0\) makes the Gaussian upper tail no larger. This proves
(GR18). For \(1\le p\le2\), (GR11) already suffices.

At actual variance normalization, the sufficient fixed-\(p\) condition is

\[
 \frac{r^{3-2/p}[\log(2+r)]^{1-2/p}}{\chi(R)}\longrightarrow0.
 \tag{GR19}
\]

Using only (GR5), the strict polynomial radius thresholds for \(p=2,4,6\)
are respectively \(2/3, 8/15, 1/2\). These are sufficient bounds, not
optimality claims. They keep the actual \(p\) dependence visible.

### Complete nonlinear comparison in a narrower radius window

Suppose \(V_{R,r}\) is uniformly bounded and the variance budget in
(GR11) tends to zero. The inequality
\(|e^{uZ}-1|\le |u||Z|e^{|u||Z|}\), Cauchy--Schwarz, Holder, and
(GR16) give, uniformly on compact complex \(u,z\) source sets,

\[
 |\mu e^{X_R(z)+uZ}-\mu e^{X_R(z)}|
 \le C_{K,T}\|Z\|_2\exp(C T^2V_{R,r})\longrightarrow0.
 \tag{GR20}
\]

For finitely many innovations, apply the same argument to their
linear combination; Holder retains a uniform exponential proxy.
For even source variables, use a common smaller Laplace neighborhood
allowing the fixed Holder dilations just used; no source is silently
taken outside its paid exponential domain. Thus every fixed joint
source derivative, including derivatives in
the innovation variables, converges. This proves equality of every
fixed mixed moment and the complete source experiment between the
original fields and their boundary predictors, on top of the \(\mathcal S'\)
comparison in (GR14).

Concrete unconditional sufficient choices are

\[
 \begin{array}{c|c|c}
 \text{field coefficient}&\text{radius for full nonlinear comparison}
                          &\text{vanishing variance budget}\\ \hline
 b_R&r\le C_0\chi(R)^{1/3}\quad
       (\text{in particular }r\le C_0R^{4/9})
       &C\chi(R)^{-1/3}\\
 R^{-2}&r\le C_0R^{1/3}&CR^{-1/3}
 \end{array}
 \tag{GR21}
\]

The constants \(C_0\) are fixed. The endpoints in (GR21) are allowed:
the exponential proxy is bounded while the improved variance tends
to zero. For even fields, the original source variables remain in
their existing common local Laplace neighborhood. No claim of an
entire limiting even-field transform outside that neighborhood is
made. A joint magnetic/even replacement uses the smaller relevant
radius window for each respective field.

## 5. Uniform local closure is much larger than an exact finite dictionary

For each fixed boundary configuration and finite \(B_r\), let

\[
 \mathcal L_{B_r}=\sum_{x\in B_r}(P_x-I)
 \tag{GR22}
\]

be the rate-one heatbath generator. At every finite coupling this
finite chain is irreducible. There is a unique conditionally centered
solution \(u_r\) of

\[
 -\mathcal L_{B_r}u_r=O-P_{B_r}O.
 \tag{GR23}
\]

This is a finite-dimensional identity, not a uniform inverse estimate.
Treat the exterior boundary spins as parameters. The Boolean
derivative \(\partial_xu=(u|_{\sigma_x=1}-u|_{\sigma_x=-1})/2\) is independent
of \(\sigma_x\); therefore

\[
 \boxed{
 H_r:=O-P_{B_r}O
 =\sum_{x\in B_r}(\sigma_x-m_x)\partial_xu_r,
 \qquad m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y).}
 \tag{GR24}
\]

All factors have finite support. The finite Poisson representation
behind CQ2 is being used here, with its coefficient cost left explicit.

The original 3D critical NN model has zero spontaneous magnetization
and a unique Gibbs state; the public input is [ADCS, Theorem 1.2 and
Corollaries 1.4--1.5][ADCS]. In particular, for every fixed site \(i\),
the plus-boundary magnetization \(m_r^+(i)\) in \(B_r\) tends to zero.

For odd \(O\), monotone common-clock coupling of the finite-volume laws
with boundaries \(+\), \(\eta\), \(-\eta\), and \(-\) gives

\[
 \|P_{B_r}O\|_\infty
 \le\sum_i\delta_i(O)m_r^+(i)\longrightarrow0.
 \tag{GR25}
\]

Indeed the two middle configurations are between the plus and minus
configurations. Their disagreement probability at \(i\) is at most
\(m_r^+(i)\). The coordinate-oscillation bound controls their difference
in \(O\), while spin-flip symmetry makes the two expectations opposite.
For an arbitrary centered local \(O\), compare any boundary with an
independent boundary sampled from the original state in the same
coupling. The resulting bound has an inessential factor two and also
tends to zero.

Consequently every centered bounded local record is uniformly
approximated by the finite contact sums (GR24), at the **actual
critical coupling**. In particular, this holds for \(U-\lambda\sigma_0\)
for every fixed real \(\lambda\). The generic exact obstruction of
[the preceding note](all-finite-contact-obstruction.md) therefore
cannot be promoted to a positive uniform approximation gap when
supports and coefficient norms are unrestricted.

The order of limits matters. For the spin record, each \(H_r\) is a
contact sum and \(H_r\to\sigma_0\) uniformly as \(r\to\infty\). Yet
(GR12) says that its normalized spatial sum tends to zero whenever
\(r=r(R)=o(R^{2/3})\). Its boundary predictor retains the magnetic field
in that simultaneous limit. Uniform approximation of one local
observable does not commute with a diverging normalized spatial sum.

There is a corresponding norm warning. For every fixed \(r\), the spin
predictor has remote-spin amplitude one, since its difference from
the spin is a finite contact sum. Yet (GR25) makes its supremum norm
tend to zero. The inherited matching amplitude is continuous in the
summed-oscillation norm of
[quasilocal odd matching](quasilocal-odd-matching.md), not in the
supremum norm on the union of all local algebras. Consequently these
growing spin predictors are not precompact in that oscillation norm:
any convergent subsequence would have uniform limit zero and hence
zero amplitude, a contradiction.

## 6. A quantitative coefficient barrier in the spin channel

Let an arbitrary finite representation be

\[
 H=\sum_\ell (\sigma_{x_\ell}-m_{x_\ell})g_\ell
       +\sum_j(\tau_{v_j}F_j-F_j),
 \qquad g_\ell\text{ independent of }\sigma_{x_\ell}.
 \tag{GR26}
\]

The supports and displacement vectors may be arbitrarily large.
Define the actual-state contact cost and the difference cost by

\[
 C_1(H;\mathcal R)=\sum_\ell\mu[q_{x_\ell}|g_\ell|],\qquad
 D_1(H;\mathcal R)=\sum_j|v_j|_1\Omega(F_j),\qquad q_x=1-m_x^2.
 \tag{GR27}
\]

The costs belong to the displayed representation \(\mathcal R\); the
conclusion below holds for every representation and hence after
taking an infimum. In particular a large cancellation between
coefficients does not invalidate the bound.

Choose a fixed smooth nonnegative bump \(w\), equal to one on the unit
cube and compactly supported. Put \(M_L=\sum_yw(y/L)\sigma_y\).
The exact single-site conditional identity gives

\[
 \mu[(\sigma_x-m_x)g\,M_L]=w(x/L)\mu(q_xg).
 \tag{GR28}
\]

All spin terms except the one at the contact center vanish. Thus the
contact contribution is at most \(C C_1\) in absolute value.

For the difference term, FKG with the monotone envelope gives

\[
 |\operatorname{Cov}(F,\sigma_y)|
 \le\sum_i\delta_i(F)G(y-i).
 \tag{GR29}
\]

We use the elementary translated susceptibility bound

\[
 \sup_z\sum_{y\in z+B_{CL}}G(y)\le C'\chi(L).
 \tag{GR30}
\]

For clarity, this follows from the adopted MMS radial comparison and
fixed-dilation susceptibility comparison. If the translated cube is
within distance \(2CL\) of zero, enlarge the centered cube. Otherwise
MMS bounds each summand by the decreasing axial correlation at its
distance, while \(\chi(L)\ge cL^3G(Le_1)\) bounds the resulting cube sum.
The constants do not depend on the translation.

Reindex the spin sum in a translation difference. The source
coefficient changes by at most \(C\min\{1,|v|_1/L\}\), and its support is
in two translates of the fixed bump support. Equations (GR29)--(GR30)
give

\[
 |\mu[(\tau_vF-F)M_L]|
 \le C\frac{|v|_1\Omega(F)}L\chi(L).
 \tag{GR31}
\]

Suppose now that \(\|H-\sigma_0\|_\infty\le\epsilon\). Positivity of the
bump and \(G\), and \(\|M_L\|_\infty\le CL^3\), imply

\[
 \mu(HM_L)\ge\chi(L)-C\epsilon L^3.
 \tag{GR32}
\]

Combining (GR28), (GR31), and (GR32) proves the scale-by-scale tradeoff

\[
 \boxed{
 C_1+\frac{\chi(L)}L D_1
 \ge c\chi(L)-C\epsilon L^3.}
 \tag{GR33}
\]

Choose an integer \(L\) comparable to a sufficiently small fixed
multiple of \(\epsilon^{-3/5}\). The lower bound in (GR5) makes the error
at most half the positive term. Division by \(\chi(L)\) then yields

\[
 \boxed{
 \epsilon^{4/5}C_1+\epsilon^{3/5}D_1\ge c
 \quad\text{for all sufficiently small }\epsilon>0.}
 \tag{GR34}
\]

In particular:

- For contact sums alone, \(C_1\ge c\epsilon^{-4/5}\).
- With both classes allowed, at least one of
  \(C_1\ge c\epsilon^{-4/5}\) and \(D_1\ge c\epsilon^{-3/5}\) holds after
  changing the constants. Thus \(C_1+D_1\ge c\epsilon^{-3/5}\).
- An exact finite representation of the spin would contradict
  (GR33) as \(L\to\infty\). The fixed-spin obstruction itself is
  already consistent with the inherited normalized-bump argument;
  (GR34) adds the quantitative approximation cost.

Since \(C_1\le\sum_\ell\|g_\ell\|_\infty\), this also forces the usual sum of
supremum norms of contact multipliers to diverge in the contact-only
case. No sign assumption on the multipliers or differences was used.

The same argument, with constants depending on the record, applies
to a fixed odd record with a nonzero inherited remote-spin amplitude:
its remote correlation has the fixed sign and a nonzero multiple of
\(G\) outside a fixed radius. The fixed inner contribution is harmless
as \(L\) grows. It supplies no lower bound for \(U-\lambda_U\sigma_0\),
whose magnetic amplitude is zero. No quantitative rate for that
zero-amplitude matching has been created.

## 7. Scope and interfaces

The new strong replacement uses static conditional expectations and
the original covariance. It does not supply a bound on the Poisson
solution in (GR23). This is consistent with session 8's
[growing-corrector obstruction][PC]: its original-NN vector example
shows that a statically null observable can require growing specific
heatbath energy. We do not use that result as a premise. Its
fixed-strength quartic conclusions concern a different actual law.

The [uniform resolvent projection result][UP] was inspected for scope.
Its compact family consists of distinct critical models, each with
its own variance normalization. No cross-model law identification or
resolvent theorem is needed here. Likewise the session-10
[core-tilt obstruction][CT] concerns deliberately changed core laws;
the conditional contraction (GR6) here uses the original Gibbs law.

The full-source window (GR21), the broader linear-insertion window
(GR12)--(GR15), and the local uniform closure (GR25) have different
quantifiers. None identifies the signed thermal coefficient, estimates
the original stress residual, resolves the exact critical exception
for \(U\), proves a fixed pure-power normalization, or constructs the
full non-Gaussian conformal limit.

[BL]: https://github.com/TheorySwampland/ising-model-cache/blob/1ea8efde0e28fa41e1b2ce3ea51363e964b1cf6c/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md
[ADCS]: https://arxiv.org/pdf/1311.1937
[PC]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/block-projection-closure.md
[UP]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/uniform-resolvent-projection.md
[CT]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-10/work/response-core-tilt-obstruction.md
