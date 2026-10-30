# A quadratic thermal response controls the complete magnetic source

Date: 2026-10-29, America/Los_Angeles. Sixteenth exploration batch,
starting main be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1. The complete
unit ENTRY.md was read. Other units remain read-only. These are
author derivations, without an independent review or a
literature-priority claim.

## 1. The new comparison and the interface it pays

For a zero-field ferromagnetic pair Ising measure on an arbitrary
finite graph, let
\[
 X=\sum_xw_x\sigma_x,\qquad w_x\ge0,\qquad
 V=\langle X^2\rangle>0,\qquad
 Q=\sum_{\{u,v\}}c_{uv}\sigma_u\sigma_v,\quad c_{uv}\ge0,
 \qquad d_Q=\operatorname{Cov}(Q,X^2).
 \tag{QT1}
\]
The pair score may contain edges with zero initial coupling.
Adding constants to it changes none of the conclusions. There
are no degree, temperature, dimension, or lower-coupling assumptions.
For every real \(t\),
\[
 \boxed{\quad
 0\le\operatorname{Cov}(Q,e^{tX})
 \le\frac{d_Q}{3V}
       \left(e^{2Vt^2}-e^{Vt^2/2}\right)
 \le\frac{t^2}{2}e^{2Vt^2}d_Q.
 \quad}
 \tag{QT2}
\]
In particular the bound remains valid when \(d_Q=0\).
Its right side is the **actual quadratic response of this score**,
not the larger ordinary thermal envelope.

If \(X_j=\sum_xu_{j,x}\sigma_x\) and
\(|u_{j,x}|\le M_jw_x\), put
\[
 Z(\mathbf z)=\sum_{j=1}^m z_jX_j,
 \qquad T(\mathbf z)=\sum_jM_j|z_j|.
\]
For every complex source vector,
\[
 \boxed{\quad
 |\operatorname{Cov}(Q,e^{Z(\mathbf z)})|
 \le\frac{T(\mathbf z)^2}{2}
          e^{2VT(\mathbf z)^2}\,d_Q.
 \quad}
 \tag{QT3}
\]
All fixed mixed source derivatives obey corresponding bounds by
Cauchy's formula on a slightly larger source compact.

The proof applies a published fourth-Ursell monotonicity theorem
after adding one **free** ghost spin. The resulting scalar ODE
pays a missing interface in session 9's thermal-tangent note:
\(\operatorname{Cov}(N_R,e^Z)/n_0(R)\) is uniformly bounded on
every admitted complex source compact. Therefore agreement of
thermal coefficients to \(o(1/n_0)\) now controls their difference
on the complete generating function, as well as on quadratic
probes. The actual compensated response determinants still need
an estimate; their vanishing does not follow from QT3.

A further consequence controls changes of the complete,
own-variance-normalized source law between ordered pair models
by the logarithmic change of one positive reference variance.
Section 7 applies it to a finite free/wired variance certificate
for the original critical Ising law. This is an absolute
finite-volume source error, without a rate in the source scale.

## 2. The precise published input

Camia--Jiang--Newman, *Monotonicity of Ursell functions in the
Ising model*, Theorem 1, states on a finite zero-field
ferromagnetic pair graph that
\[
 (-1)^{k-1}\partial_{J_e}
 u_{2k}(\sigma_{j_1},\ldots,\sigma_{j_{2k}})\ge0.
 \tag{QT4}
\]
Repeated labels are explicitly allowed, including labels at the
ends of the differentiated edge. Couplings may be zero. We use
only \(k=2\), and nonnegative linear combinations of its spin
arguments and differentiated pair directions. The original
Theorem 1 and its scope were read directly in
[arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2),
equation (7), also printed on PDF page 2.

This is a coupling derivative of a fourth cumulant. The usual
sign \(u_4\le0\), or the Gaussian moment bound by itself, would
not justify differentiating that inequality in a coupling.
The monotonicity theorem supplies exactly the stronger input.
It is already used elsewhere in this unit for finite fourth-defect
enclosures; the ghost ODE and full-source consequence here are
different applications.

At nonnegative physical field we also use the finite GKS and GHS
inequalities. In particular a nonnegative magnetic direction has
nonnegative magnetization, decreasing susceptibility, and the
standard Gaussian generating-function upper bound. Their uses
below are displayed explicitly.

## 3. One free ghost turns the fourth-cumulant sign into an ODE

It suffices first to take \(Q=\sigma_u\sigma_v\) and
differentiate its coupling \(J_{uv}\), with all other couplings
fixed. An absent edge can be added at coupling zero. Write
\[
 F(t)=\log\langle e^{tX}\rangle,\qquad
 m(t)=F'(t),\qquad
 R(t)=\partial_{J_{uv}}F(t)
       =\langle Q\rangle_t-\langle Q\rangle_0.
 \tag{QT5}
\]
Here \(\langle\cdot\rangle_t\) is the actual magnetic tilt
by \(tX\). All derivatives commute in finite volume.

For \(t\ge0\), adjoin a spin \(\eta\in\{-1,1\}\) and put
coupling \(tw_x\) on its edge to each site \(x\). Do not pin
\(\eta\). The enlarged law has density proportional to
\[
 \exp\left\{\sum_eJ_e\sigma_{e^-}\sigma_{e^+}
                       +t\eta X\right\}.
 \tag{QT6}
\]
It is a finite, zero-field, ferromagnetic pair law. Conditioning
on \(\eta=+1\) gives the original tilt at \(t\); conditioning
on \(\eta=-1\) gives its spin flip. Consequently its fourth
Ursell function satisfies the exact identity
\[
 \begin{split}
 u_4(\eta,X,X,X)
 &=\langle X^3\rangle_t
                       -3\langle X\rangle_t\langle X^2\rangle_t\\
 &=F'''(t)-2F'(t)^3
   =m''(t)-2m(t)^3.
 \end{split}
 \tag{QT7}
\]
For the first equality, all four single means vanish in the
enlarged zero-field law. Its three pair-product terms are equal.
The source weights in the three copies of \(X\) are nonnegative,
so QT4 applies after their multilinear expansion, with all
coincidences of source and edge labels included.

Differentiate QT7 in the original edge coupling and use QT4:
\[
 R'''(t)-6m(t)^2R'(t)\le0,\qquad t\ge0.
 \tag{QT8}
\]
No cumulant sign at a nonzero-field law has been asserted.
The theorem was applied to the enlarged zero-field law; QT7
then translates its conclusion back to the physical tilt.

Finite GKS and GHS give
\[
 \begin{gathered}
 R'(t)=\operatorname{Cov}_t(Q,X)\ge0,\qquad
 0\le m(t)\le Vt,\qquad F(t)\le Vt^2/2,\\
 R(0)=R'(0)=0,\qquad R''(0)=d_Q\ge0.
 \end{gathered}
 \tag{QT9}
\]
Indeed \(m(0)=0\), \(m'(0)=V\), and GHS gives
\(m''(t)\le0\). The first assertion in QT9 is GKS for the
pair monomial and the nonnegative sum of single spins at the
actual nonnegative field. This sign is needed when replacing
\(m(t)^2\) by \(V^2t^2\) in QT8.

Set \(y=R'\). Then
\[
 y''(t)\le6V^2t^2y(t),\qquad y(0)=0,\qquad y'(0)=d_Q.
 \tag{QT10}
\]
An explicit supersolution with those initial data is
\[
 \overline y(t)=d_Qt\,e^{3Vt^2/2},\qquad
 \overline y''-6V^2t^2\overline y
   =d_Qe^{3Vt^2/2}(9Vt+3V^2t^3)\ge0.
 \tag{QT11}
\]
For clarity, the comparison here does not require a monotonicity
assumption on \(y'\). On every finite time interval, the
operator \(f\mapsto\int_0^t(t-s)6V^2s^2f(s)\,ds\) has a
nonnegative Volterra kernel. Its iterated kernels converge to
the solution kernel of the scalar second-order equation.
Apply them to the nonnegative forcing in
\((\overline y-y)''-6V^2t^2(\overline y-y)\ge0\), with zero
initial value and derivative. This proves
\(y\le\overline y\), including when \(d_Q=0\).

Integrating once, then using QT9, proves
\[
 0\le R(t)\le\frac{d_Q}{3V}(e^{3Vt^2/2}-1),
 \qquad
 \operatorname{Cov}(Q,e^{tX})=e^{F(t)}R(t).
 \tag{QT12}
\]
This gives the first upper bound in QT2. The inequality
\(e^s-1\le se^s\) gives its simpler last bound. Spin-flip
symmetry makes the covariance even in \(t\), so the result
holds for every real \(t\). Summing the pair inequalities
with the coefficients \(c_{uv}\ge0\) proves QT2 for QT1's
complete positive pair score.

The proof makes no assertion that every higher moment has the
optimally differentiated Gaussian bound. Only the source bound
actually obtained from QT8--QT12 is used.

## 4. Complex sources, all fixed source derivatives, and limit passages

For every spin list \(A\), including repeated labels, GKS at
zero field gives \(\operatorname{Cov}(Q,\sigma_A)\ge0\).
Expand the exponential and take absolute values of its source
coefficients. With QT3's coefficient domination this yields
\[
 \begin{split}
 |\operatorname{Cov}(Q,e^{Z(\mathbf z)})|
 &\le\operatorname{Cov}
       \left(Q,\exp\left\{\sum_x
                    \sum_j|z_j||u_{j,x}|\sigma_x\right\}\right)\\
 &\le\operatorname{Cov}(Q,e^{T(\mathbf z)X}).
 \end{split}
 \tag{QT13}
\]
Both comparisons are comparisons of nonnegative Taylor
coefficients at the original zero-field law. They are not
stochastic comparisons of complex-field measures. QT2 proves
QT3. There is no division by a complex partition function.

For a compact polydisc \(K\) and a fixed multi-index \(\alpha\),
apply Cauchy's formula on a slightly enlarged polydisc, using
the same finite family of domination constants \(M_j\). It gives
\[
 \sup_{\mathbf z\in K}
 \left|\partial_{\mathbf z}^{\alpha}
             \operatorname{Cov}(Q,e^{Z(\mathbf z)})\right|
       \le C_{K,\alpha,V,M}\,d_Q.
 \tag{QT14}
\]
Uniformly bounded \(V\)'s give uniform constants. In particular
this controls every fixed mixed-moment response. For real
sources the corresponding logarithmic response is bounded
as well, since the spin-flip-symmetric MGF is at least one.

### Infinite-volume original Ising state

First keep the source support and the pair-score support finite.
Exhaust by free finite graphs. Every term in QT2--QT14 then
converges to its value in the original infinite free state:
all tested spins are bounded, and their number is fixed. The
same inequality holds without differentiating an infinite-volume
Gibbs state in its couplings.

At a fixed source scale, absolutely summable source coefficients
and absolutely summable score coefficients are also allowed.
Truncate them first. Ising boundedness gives uniform convergence
of the source and score functions, and hence of their covariances
and entire source derivatives on fixed compact sets. This proves
the extension by truncation. It applies in particular to the
Schwartz pair-score profiles and compact magnetic sources in
session 9's TT note. No ambient thermodynamic derivative or
critical tangent is involved in this passage.

### Actual quartic thermal coordinate, with stiffness fixed

The same finite theorem holds for the physical quartic pair
model at each fixed positive stiffness, with \(X\) a nonnegative
linear combination of the physical spins and \(Q\) a positive
pair score. CJN's Remark 1 states the Griffiths--Simon extension,
including lattice quartic models. One may retain the single free
Ising ghost while making the sitewise Griffiths--Simon block
approximation for the other spins. The physical pair derivative
becomes a nonnegative sum of block pair derivatives. Moment and
bounded-source convergence, as in the unit's existing physical
quartic correlation-inequality passage, transfers QT4 and GHS.
Quartic tails justify the finite magnetic derivatives and series.
The ghost identities and ODE are otherwise identical.

This extension concerns the **pair thermal coordinate at fixed
single-site law**. It does not control a change of stiffness,
the radial hardening score, or a generated multispin sign action.

## 5. The missing complete-source bound in the thermal-tangent geometry

Use session 9's TT17--TT21 conventions in the stipulated original
critical Ising state. In particular
\(X_0=\Phi_a(f_0)\), \(f_0\ge0\), has variance one;
\(A_R\) is the positive axial pair score and \(N_R\) is the
positive nearest-neighbor pair score on its **actual midpoint
grid**. Their centering constants have no effect. Write
\[
 a_0=\operatorname{Cov}(A_R,X_0^2),\qquad
 n_0=\operatorname{Cov}(N_R,X_0^2),\qquad
 \kappa_R^{\rm var}=a_0/n_0.
 \tag{QT15}
\]
TT already establishes \(n_0\to\infty\) and a fixed positive
upper and lower bound for \(\kappa_R^{\rm var}\). Those results
are inputs here; their proofs are not repeated.

Let a fixed finite magnetic-source family satisfy
\(|f_j|\le M_jf_0\), and put
\(Z=\sum_jz_j\Phi_a(f_j)\). QT3 and the preceding passage give
\[
 \boxed{\quad
 \sup_{\mathbf z\in K}
       |\operatorname{Cov}(N_R,e^Z)|\le C_Kn_0(R),
 \qquad
 \sup_{\mathbf z\in K}
       |\operatorname{Cov}(A_R,e^Z)|\le C_Ka_0(R).
 \quad}
 \tag{QT16}
\]
The constants are independent of the mesh, source normalizer,
and the divergent thermal response. For \(K\) with
\(T(\mathbf z)\le T\), \(C_K=(T^2/2)e^{2T^2}\) is admissible.
QT14 also controls every fixed source derivative of QT16.
This pays the ratio bound explicitly left open after TT34.

Let
\[
 \begin{split}
 \mathcal L_R(k;Z)&=\operatorname{Cov}(-A_R+kN_R,e^Z),\\
 \mathfrak D_R(Z)&=n_0\operatorname{Cov}(A_R,e^Z)
                          -a_0\operatorname{Cov}(N_R,e^Z).
 \end{split}
 \tag{QT17}
\]
The centered bare trace in TT is \(-A_R\), so these use its
actual score and grids. The exact identities are
\[
 \begin{split}
 \mathcal L_R(\kappa_R^{\rm var};Z)
       &=-\mathfrak D_R(Z)/n_0,\\
 \mathcal L_R(k;Z)-\mathcal L_R(\kappa_R^{\rm var};Z)
       &=(k-\kappa_R^{\rm var})\operatorname{Cov}(N_R,e^Z),\\
 \sup_{\mathbf z\in K}
 |\mathcal L_R(k;Z)-\mathcal L_R(\kappa_R^{\rm var};Z)|
       &\le C_K|k-\kappa_R^{\rm var}|n_0.
 \end{split}
 \tag{QT18}
\]
The same estimate holds for every fixed source derivative.

Thus, for families including the reference source \(zX_0\),
one coefficient cancels the complete-source response locally
uniformly if and only if the canonical variance coefficient does.
More explicitly, such cancellation is equivalent to
\[
 \boxed{\quad
 \sup_{\mathbf z\in K}|\mathfrak D_R(Z)|/n_0\longrightarrow0
 \quad\hbox{for every admitted source compact }K.
 \quad}
 \tag{QT19}
\]
For necessity, any successful coefficient \(k_R\) has
\((k_R-\kappa_R^{\rm var})n_0\to0\): take the second source
derivative at zero in the reference experiment, using Cauchy's
formula on a fixed complex disc. QT18 then replaces it by the
canonical coefficient uniformly on every source compact.
Sufficiency follows from QT18's first identity. Replacing
vanishing responses by bounded responses gives the analogous
\(O(1)\) statement and coefficient precision \(O(1/n_0)\).

The equivalence is now a **complete-source** one. It does not say
that the two-source determinants of TT26 suffice: higher magnetic
coefficients in \(\mathfrak D_R\) have not been shown to vanish.
Nor does boundedness of the normalized individual responses in
QT16 force their compensated difference to be small.

### The local collar coefficient retains its amplification factor

TT31 already identifies the local/global coefficient difference
with the calibrated reference exterior divided by \(n_0\), up
to its paid collar error. QT18 upgrades the effect of this
coefficient difference from quadratic probes to all the source
compacts above. It supplies no new bound on that exterior.

In particular, for a finite-separation calibration satisfying
the existing bound
\(|\widehat\kappa-\kappa_L|S_L^{\rm nn}\le\delta_R\), the
complete-source change is bounded by
\[
 \sup_{\mathbf z\in K}
 |\mathcal L_R(\widehat\kappa;Z)-\mathcal L_R(\kappa_L;Z)|
       \le C_K\delta_R\frac{n_0(R)}{S_L^{\rm nn}}.
 \tag{QT20}
\]
This is the same genuine amplification ratio as TT32. It has
not been eliminated, and its required upper bound remains open.

## 6. An integrated comparison for ordered, variance-normalized pair laws

There is also a useful consequence which is nonlinear in the
coupling change. Work first on one finite vertex set, with the
single-site laws fixed. Let \(J_e(s)\) be a piecewise \(C^1\)
nondecreasing ferromagnetic pair path. For fixed source vectors
\(S_j=\sum_xu_{j,x}\sigma_x\), choose
\(S_0=\sum_xw_x\sigma_x\), \(w_x\ge0\),
\(|u_{j,x}|\le M_jw_x\), and set
\[
 v(s)=\langle S_0^2\rangle_s>0,\qquad
 Z_s(\mathbf z)=\frac{\sum_jz_jS_j}{\sqrt{v(s)}},\qquad
 Q_s=\sum_eJ'_e(s)\sigma_{e^-}\sigma_{e^+}.
 \tag{QT21}
\]
Then \(v'(s)=\operatorname{Cov}_s(Q_s,S_0^2)\ge0\) and
\[
 \frac d{ds}\langle e^{Z_s}\rangle_s
  =\operatorname{Cov}_s(Q_s,e^{Z_s})
       -\frac{v'}{2v}\langle Z_s e^{Z_s}\rangle_s.
 \tag{QT22}
\]
QT3 applied to \(S_0/\sqrt v\) controls the first term by
\((T^2/2)e^{2T^2}v'/v\). The second has the uniform bound
\[
 |\langle Z_s e^{Z_s}\rangle_s|
 \le T\left\langle\frac{S_0}{\sqrt v}
                    e^{T S_0/\sqrt v}\right\rangle_s
 \le T^2e^{T^2/2}.
 \tag{QT23}
\]
The first inequality is the same nonnegative-coefficient
argument, now using the first GKS inequality. The second is
GHS magnetization domination and Gaussian MGF domination for
the variance-one positive source. Therefore
\[
 \boxed{\quad
 \left|\langle e^{Z_{s_1}(\mathbf z)}\rangle_{s_1}
             -\langle e^{Z_{s_0}(\mathbf z)}\rangle_{s_0}\right|
 \le B(T)\log\frac{v(s_1)}{v(s_0)},\qquad
 B(T)=\frac{T^2}{2}\left(e^{2T^2}+e^{T^2/2}\right).
 \quad}
 \tag{QT24}
\]
Here \(s_1\ge s_0\) and \(T=T(\mathbf z)\); a uniform upper
bound on \(T\) gives the compact-uniform version. The estimate
is independent of the number of changed edges or the length
of the monotone path. Any pair of ordered nonnegative coupling
arrays is joined by a straight such path. Cauchy's formula gives
the corresponding bound for every fixed normalized moment.

The order assumption matters. A variance calibration normally
increases one interaction while decreasing another. Its signed
score is not a positive pair score, and its constant reference
variance does not make the right side of QT22 vanish. QT24
cannot be applied to infer that its normalized source law is
constant. That transverse signed response is precisely what
QT19 leaves to estimate.

## 7. A variance-only finite-volume certificate for the original source law

Fix a source scale \(R\) and a finite family of compact source
vectors as above in the original critical nearest-neighbor
Ising model. Let \(\Lambda_N\) contain their support. Denote by
\(\mu_N^{\rm f}\) its free law. For \(\mu_N^{\rm w}\), attach
every original boundary-crossing bond to one additional **free**
ghost spin, retaining its original coupling and multiplicity.
This is the symmetric plus/minus boundary mixture on the interior.
Use the zero-mean variances
\[
 v_N^{\rm f}=\mu_N^{\rm f}(S_0^2),\qquad
 v=\mu(S_0^2),\qquad
 v_N^{\rm w}=\mu_N^{\rm w}(S_0^2),\qquad
 0<v_N^{\rm f}\le v\le v_N^{\rm w}.
 \tag{QT25}
\]
The comparison is the usual finite free/ambient/wired even-spin
comparison, also used in this unit's RF21--RF25. It concerns the
symmetric wired law, not the centered variance in a plus law.

To apply QT24 directly to the ambient state, first replace it
by a larger finite free graph. Add its extra vertices as
independent spins and increase the missing pair couplings from
zero to their original values. The source support stays fixed;
this is an ordered finite pair path. QT24 bounds its complete
own-variance-normalized source difference by the logarithm of
the corresponding variance ratio. Then exhaust the larger graph
at this fixed \(R,N\). Boundedness of the finite source and the
positive lower bound \(v_N^{\rm f}\) justify the MGF limit
uniformly on source compacts. This proves
\[
 \boxed{\quad
 \sup_{T(\mathbf z)\le T}
 \left|\mu\exp\left\{\frac{\sum_jz_jS_j}{\sqrt v}\right\}
 -\mu_N^{\rm f}\exp\left\{
                     \frac{\sum_jz_jS_j}{\sqrt{v_N^{\rm f}}}\right\}
 \right|
 \le B(T)\log\frac{v_N^{\rm w}}{v_N^{\rm f}}.
 \quad}
 \tag{QT26}
\]
The same variance ratio controls every fixed mixed source
derivative, with its own explicit Cauchy constant. No fourth-
defect lower bound is needed for this **absolute** source error.
Relative accuracy for a very small fourth deficit is a different
question and retains RF's relative-error requirements.

Consequently the finite stopping test
\[
 \frac{v_N^{\rm w}}{v_N^{\rm f}}\le e^\epsilon
 \tag{QT27}
\]
certifies error at most \(B(T)\epsilon\) on the declared
source compact. Both sides of this test are finite physical
partition-sum variances. At every fixed \(R\), the known
critical equality of free and plus states makes the ratio tend
to one as \(N\to\infty\), so this test eventually terminates.
No rate uniform in growing \(R\), or feasible computational
complexity bound, is asserted. The normalizer in QT26 is the
actual variance normalizer at each endpoint; this certificate
does not replace it by a pure power.

## 8. What is paid and what is still missing

The new ingredient is the source-uniform response estimate QT2,
proved by the enlarged-graph fourth-cumulant monotonicity and
the ODE. It upgrades a genuine quadratic calibration to
complete-source coefficient stability, and it controls ordered
changes of normalized pair laws by a variance ratio. Its
finite-volume certificate concerns the original critical state.

Neither QT16 nor QT24 proves that the thermal ratio converges
with scale. The determinant in QT19, the signed local calibrated
exterior, and QT20's amplification ratio still require estimates.
In the homogeneous pair family \(aE_1+qP_2\), a tangent that
holds a variance constant is a difference of positive pair
scores; applying QT2 separately only bounds its absolute size
by a thermal response. It does not make that difference small.

Likewise the actual quartic hardening path changes the single-site
law. Its radial and remaining interaction scores in PCt18--PCt28
are not exhausted by the positive pair thermal comparison here.
The critical selection and relative pressure-tube obligations in
PH35 remain unchanged. The actual critical secant interval of
SC26--SC28 remains an interval; no derivative, fixed magnetic
amplitude, scale-law convergence, or conformal limit is claimed.

## 9. Source record

* F. Camia, J. Jiang and C. M. Newman,
  [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2),
  Theorem 1, equation (7), and Remark 1; the primary statement
  and its finite-graph/repeated-label scope were read directly.
  Only the fourth-cumulant coupling monotonicity is used in
  the proof, with the Griffiths--Simon extension for the stated
  fixed-stiffness finite quartic application.
* Session 9,
  [thermal-tangent-response.md](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/thermal-tangent-response.md),
  blob 4492d6fa1fd0def17fff5148f283f078d710ae36, read in full:
  TT17--TT21 supply the actual reference normalization and
  divergent thermal denominator; TT26--TT34 isolate the
  quadratic determinant, local/global comparison and missing
  full-source bound. QT16 supplies that last bound, without
  changing those coefficients, grids, or exterior definitions.
* [relative-fourth-deficit-certificates.md](relative-fourth-deficit-certificates.md),
  RF21--RF25: the existing free/ambient/symmetric-wired physical
  enclosure, used here only for the variance bracket and its
  fixed-support limit. The new complete-source capture comes
  from QT24, not from assuming that a fourth-moment estimate
  controls all source orders.
* [local-even-response.md](local-even-response.md), LE17--LE24,
  records the unit's previous complex-source coefficient
  domination and a larger pressure-scale response envelope.
  The same elementary coefficient argument is reproduced in
  QT13; the new budget is the score's own quadratic response.
* [critical-susceptibility-characteristics.md](critical-susceptibility-characteristics.md),
  SC26--SC28, and
  [pressure-calibration-contact.md](pressure-calibration-contact.md),
  PCt18--PCt28, identify the critical-secant and full hardening
  interfaces which this thermal-source bound does not settle.

## Publication refresh: concurrent session-7 source control

Before publication, the repository refresh found session 7's
concurrent commit 6a56fbe713f8f7588c777151852304b29c9372ff, also
descending directly from this batch's starting main. Its
[thermal-merger-moments.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/thermal-merger-moments.md),
blob 6c3001bd63f69fbdf6c4890c897999aacf3af62a, TMM3--TMM11,
uses CJN monotonicity inside a positive quadratic magnetic tilt
to obtain a quadratic-tilt response bound and complete-source
control. Its
[thermal-entire-calibration.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/thermal-entire-calibration.md),
blob 4ca7b05d03204b886052cfa4224f25f3d9f25ec9, TEC5 and TEC8,
then pays the same complete-source coefficient-stability
interface identified after TT34. That concurrent conclusion is
credited here; QT16 makes no priority claim for paying this slot.

The derivation in this note uses the free-ghost identity QT7 and
its scalar ODE comparison QT8--QT12. QT24--QT27 additionally
record the integrated ordered-variance comparison and its
finite free/wired certificate for the complete normalized source
law. The compensated determinant, exterior, and critical tangent
limits remain separate unresolved questions.

