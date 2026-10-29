# Odd observable control and a nonlinear physical-kernel comparison

Date: 2026-10-28 (America/Los_Angeles). Third direction-8 exploration
batch, starting from main
b83eb6c751a756325e393432cc83e0efe33dc5e1.
The complete unit ENTRY.md was reread. This is an exploratory
derivation, not an independent review or a claim of literature novelty.

## 1. Result and the retained-law boundary

The companion [nonlinear conditional note][CT] proves that the
complete hardening sign action has, after conditioning one original
checkerboard parity, a uniformly weak hidden specification throughout
its finite interpolation from Ising. Its actual conditional-mean
change is small, odd, and exponentially quasilocal. This note pays
that odd observable under the **actual original critical law**.

Let \(\mu=\nu K_0\) be the prescribed critical Ising state, with its
retained-parity marginal \(\nu\). Let \(K_1\) be an endpoint kernel
from CT, and form the source-independent full law
\[
 \widehat\mu=\nu K_1.
 \tag{NF1}
\]
The endpoint can be the exact soft sign conditional kernel. The
retained marginal in NF1 is still the original Ising marginal.
It is not silently replaced by the soft sign marginal.

With \(\epsilon\) the complete local perturbation size in CT, at
pressure normalization \(b_a=P^{-1}(a^3)\) the new conclusions are:

- The source log-MGF difference between \(\widehat\mu\) and \(\mu\)
  is \(O_{\mathcal B}(\epsilon)\), uniformly over the whole physical
  observation scale and any bounded weighted source ball \(\mathcal B\).
- Their source-tilted retained marginals have symmetric KL
  \(O_{\mathcal B}(\epsilon^2)\).
- Zero-source reconstruction kernels give two-way source-experiment
  symmetric-KL errors
  \(O_{\mathcal B}(\epsilon^2+b_a^2a^{-3})\).
- A common coupling of the two full fields satisfies
  \[
  \left\|\|\widehat\Phi_a-\Phi_a\|_{\mathcal H_1^*}\right\|_{L^p}
  \le C_p(\epsilon+b_a a^{-3/2})
  \tag{NF2}
  \]
  in one fixed weighted negative Sobolev space, for every finite p.

For the hardening endpoint, the adopted session-7 critical-shift
estimate gives \(\epsilon_g=O(g^{-1})\), so any \(g(a)\to\infty\)
pays this entire conditional sector. There is no additional
volume-dependent hardening rate here.

The full physical soft sign state is \(\nu_gK_g\), whereas the lift
being compared is \(\nu_IK_g\). Their difference remains exactly a
retained-law difference. This note does not prove homogeneous
hardening universality, select a thermal calibration, or establish O1.

## 2. Precise inputs from the nonlinear conditional theorem

Let I be the hidden parity and R the retained parity. For each record
\(\eta\), write \(m_{j,x}=K_{j,\eta}\sigma_x\), \(j=0,1\), and
\(d_x=m_{1,x}-m_{0,x}\). CT17--CT25 supply, for constants uniform
over volume and all sufficiently small complete perturbations,

\[
 \begin{aligned}
 &d_x(-\eta)=-d_x(\eta),\qquad \|d_x\|_\infty\le C\epsilon,\\
 &\operatorname{osc}_y d_x\le C\epsilon e^{-\alpha|x-y|_1},
       \quad x\in I,\ y\in R,\\
 &\Gamma_{1,h}-\Gamma_{0,h}
      =A_h+E_h,\qquad
       A_h(\eta)=\sum_{x\in I}h_xd_x(\eta),\qquad
       \|E_h\|_\infty\le C\epsilon\|h_I\|_2^2.
 \end{aligned}
 \tag{NF3}
\]

Here \(\Gamma_{j,h}=h_R\cdot\eta+\log K_{j,\eta}(e^{h_I\cdot\sigma_I})\).
The full nonlinear remainder is retained. The source h may be signed.
CT12 also bounds every real-source conditional Hessian in operator
norm by a fixed constant, which can be taken as 2 for the chosen
neighborhood. In particular

\[
 \log K_{j,\eta}
   e^{t\sum_{x\in I}h_x(\sigma_x-m_{j,x})}
 \le C t^2\|h_I\|_2^2/2
 \tag{NF4}
\]
for all real t, all records, and \(j=0,1\). The same covariance
bound remains valid at arbitrary real source backgrounds.

For the exact hardening sign action, CT26--CT28 verify these inputs
from the complete connected-support norm in session 7's LE4.
No fixed-period hidden critical-gap input and no Walsh conversion
is used. The original critical retained law itself need not mix
rapidly.

## 3. The inherited convex comparison and its spatial application

We explicitly credit the elementary comparison from session 7,
[quartic-transfer.md][QT], QT9--QT15. If a sign law is associated
and spin-flip symmetric, F is odd, and
\[
 \tfrac12\operatorname{osc}_yF\le c_y,\qquad c_y\ge0,
\]
then, for every convex real function \(\varphi\),
\[
 E\varphi(F)\le E\varphi\!\left(\sum_yc_y\sigma_y\right).
 \tag{NF5}
\]
This includes all \(L^p\) and exponential comparisons.

For clarity, its mechanism is that
\(U=(L+F)/2\) and \(V=(L-F)/2\), \(L=\sum c_y\sigma_y\),
are increasing odd functions. Association makes their joint law
positively quadrant dependent. Comparing with independent copies
of the two marginals, convexity gives
\[
 E\varphi(U-V)\le E\varphi(U'-V')
 =E\varphi(U'+V')\le E\varphi(U+V).
 \tag{NF6}
\]
The equality uses symmetry of the independent V'. The two inequalities
follow by integrating the mixed derivative of
\(\varphi(u-v)\) or \(\varphi(u+v)\) against the nonnegative
quadrant-dependence function. Smooth approximation covers general
convex functions. Summable oscillations allow uniform finite-coordinate
approximation in the countable case. This is the prior QT proof,
recalled to delimit the input rather than counted as new.

We use two simple consequences for the actual Ising state. First,
increasing nonnegative coefficients of a linear spin sum increases
its convex expectation. Interpolating a coefficient, its derivative
is \(E[\sigma_y\varphi'(L)]\ge0\): both factors are increasing and
\(E\sigma_y=0\). Approximation handles nondifferentiable convex
functions. Second, stationarity and convexity show
\[
 E\varphi\!\left(\sum_z k_z S_z\right)
 \le E\varphi(\|k\|_1S_0)
 \tag{NF7}
\]
when \(k_z\ge0\) and the \(S_z\) are translates of the same spin
sum; apply Jensen with weights \(k_z/\|k\|_1\). No independence
of the translates is needed.

For any real absolutely summable h, NF3 bounds the half-oscillations
of \(A_h\) by the positive convolution
\[
 c_y=\frac{C\epsilon}{2}
      \sum_{x\in I}|h_x|e^{-\alpha|x-y|_1},\qquad y\in R.
\]
Apply NF5 to the actual retained marginal, embed this positive
linear statistic into the full original Ising state, and enlarge
the coefficients to the full convolution over all lattice sites.
NF7 and translation invariance now give

\[
 \boxed{
 E_\nu\varphi(A_h)
 \le E_\mu\varphi(C_\alpha\epsilon\,\sigma(|h|)),
 \qquad
 \|A_h\|_{L^p(\nu)}
 \le C_\alpha\epsilon\|\sigma(|h|)\|_{L^p(\mu)} .
 }
 \tag{NF8}
\]

Thus a small odd quasilocal mean change is paid relative to an
actual magnetic observable, not by \(\sum|h_x|\). NF8 is the
application of the inherited comparison to the new nonlinear
conditional-mean bound. It uses association and stationarity of
the original state; neither is imposed on the altered hidden kernel.

## 4. A fixed weighted source space at pressure normalization

Here is an explicit way to make the source constants uniform.
Write
\[
 \mathcal N_4(f)=\sup_z(1+|z|)^4|f(z)|,\qquad
 h_{a,x}=b_a f(ax),\quad P(b_a)=a^3,\quad 0<a\le a_0\le1.
 \tag{NF9}
\]

The pressure-source estimate is already established in
[source-growth.md][SG]. The following elementary derivation records
the weighted norm actually used. For a finite source set B, positive
field monotonicity bounds each magnetization in a source \(u1_B\)
by the homogeneous magnetization at u. Integration gives
\[
 \log E_\mu e^{u\sum_{x\in B}\sigma_x}\le |B|P(u),
 \qquad u\ge0.
 \tag{NF10}
\]
Use \(B=\{x:|ax|_\infty\le R\}\), \(R\ge1\), and
\(u=s b_a\), \(0\le s\le1\). Convexity of P gives
\(P(sb_a)\le sP(b_a)=sa^3\), so the right side is at most
\(CR^3s\). Choosing \(s=R^{-3}\), and using spin flip, proves
\[
 \left\|b_a\sum_{|ax|_\infty\le R}\sigma_x\right\|_2\le CR^3.
 \tag{NF11}
\]
For example, the centered second moment is bounded by
\(2s^{-2}(E e^{sB_R}-1)\).

Decompose \(|f|\) into dyadic shells. Positive-coefficient convex
monotonicity bounds each shell's \(L^2\) norm by the enclosing
ball, while Minkowski and NF11 sum
\(\sum_{n\ge0}2^{-4n}2^{3n}<\infty\). Hence
\[
 \sup_a\|\sigma(|h_a|)\|_2\le C\mathcal N_4(f).
 \tag{NF12}
\]
The GHS inequality along a nonnegative source ray, with spin flip
for the negative ray, bounds its log MGF by one half its variance
times \(t^2\). It follows that
\[
 E_\mu e^{t\sigma(|h_a|)}
 \le e^{Ct^2\mathcal N_4(f)^2},\qquad
 \|\sigma(|h_a|)\|_p\le C_p\mathcal N_4(f).
 \tag{NF13}
\]
Finite-source truncations and the variance bound justify the infinite
absolutely summable source. Signed original sources obey the same
bound by NF5. Combining NF8 and NF13,
\[
 \boxed{
 E_\nu e^{tA_{h_a}}
 \le e^{C t^2\epsilon^2\mathcal N_4(f)^2},\qquad
 \|A_{h_a}\|_p\le C_p\epsilon\mathcal N_4(f).
 }
 \tag{NF14}
\]

Set
\[
 \mathcal H_0=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\},
 \quad
 \|f\|_{\mathcal H_0}=\|\langle z\rangle^4f\|_{H^2},
 \quad \langle z\rangle=(1+|z|^2)^{1/2}.
 \tag{NF15}
\]
Sobolev evaluation controls \(\mathcal N_4\) by this norm, and
\[
 \sum_x|f(ax)|^2\le Ca^{-3}\|f\|_{\mathcal H_0}^2.
 \tag{NF16}
\]
All estimates below are uniform on a fixed \(\mathcal H_0\) ball
of radius r, restricted to real sources. They apply in particular
to the required real Schwartz tests.

## 5. Nonlinear log-source and retained-experiment comparison

Abbreviate \(h=h_a\), \(\Gamma_j=\Gamma_{j,h}\),
\(B_h=\Gamma_1-\Gamma_0=A_h+E_h\), and
\[
 Z_j=\nu(e^{\Gamma_j}),\qquad
 d\nu_j^h=Z_j^{-1}e^{\Gamma_j}\,d\nu.
 \tag{NF17}
\]
These are the retained source laws of \(\mu=\nu K_0\) and
\(\widehat\mu=\nu K_1\), respectively.

For \(\|f\|_{\mathcal H_0}\le r\), NF3 and NF14 give
\[
 \|A_h\|_p\le C_{p,r}\epsilon,\qquad
 \|E_h\|_\infty\le C_r\epsilon b_a^2a^{-3}.
 \tag{NF18}
\]
The quantity \(b_a^2a^{-3}\) is uniformly bounded and tends to zero;
the inherited pressure lower bound gives \(b_a\le Ca^{9/4}\).

The original sourced retained density has a uniformly bounded
\(L^q(\nu)\) norm for each fixed \(q\ge1\):
\[
 \nu(e^{q\Gamma_0})\le\mu(e^{qX_h})\le C_{q,r},
 \qquad Z_0\ge1.
 \tag{NF19}
\]
The first inequality is conditional Jensen. NF14 and Hölder give
the same bounds for \(e^{\Gamma_1}\). More generally, for
\(\Gamma_t=(1-t)\Gamma_0+t\Gamma_1\), \(0\le t\le1\),
\[
 \nu(e^{q\Gamma_t})\le C_{q,r},\qquad
 Z_t=\nu(e^{\Gamma_t})\ge1.
 \tag{NF20}
\]
For the lower bound, conditional Jensen gives
\(\Gamma_j\ge K_jX_h\); both conditional means are odd in the
record and have zero \(\nu\)-mean. Thus \(\nu(\Gamma_t)\ge0\).
These arguments keep the true sourced retained weights.

Interpolation and Cauchy--Schwarz now imply
\[
 \boxed{
 |\log\widehat\mu(e^{X_h})-\log\mu(e^{X_h})|
 =\left|\int_0^1\nu_t^h(B_h)\,dt\right|
 \le C_r\epsilon.
 }
 \tag{NF21}
\]
Indeed NF20 bounds the density in \(L^2\) and NF18 bounds \(B_h\)
in \(L^2\). Similarly,
\[
 \begin{aligned}
 D(\nu_1^h\|\nu_0^h)+D(\nu_0^h\|\nu_1^h)
 &=\int_0^1\operatorname{Var}_{\nu_t^h}(B_h)\,dt\\
 &\le C_r\|B_h\|_{L^4(\nu)}^2
 \le C_r\epsilon^2 .
 \end{aligned}
 \tag{NF22}
\]
This controls the entire family of sourced retained laws, not only
one quadratic source coefficient. Neither calculation uses a small
global microscopic likelihood ratio between \(\widehat\mu\) and \(\mu\).

## 6. Source-independent channels in both directions

Let \(T_j\) retain the original R spins and resample the hidden
parity from \(K_j\), independently of the source. Then
\[
 \mu T_1=\widehat\mu,\qquad\widehat\mu T_0=\mu.
 \tag{NF23}
\]
Write \(\mu_h\) and \(\widehat\mu_h\) for their normalized full
source tilts. NF4 at every source background bounds either
direction of \(D(K_j^h\|K_j)\) by \(C\|h_I\|_2^2/2\).
The entropy chain rule, NF22, and the appropriate sourced marginal
in each conditional average therefore give
\[
 \boxed{
 \begin{aligned}
 D_{\rm sym}(\mu_hT_1,\widehat\mu_h)
 &\le C_r\epsilon^2+C\|h_I\|_2^2,\\
 D_{\rm sym}(\widehat\mu_hT_0,\mu_h)
 &\le C_r\epsilon^2+C\|h_I\|_2^2.
 \end{aligned}}
 \tag{NF24}
\]
Here \(D_{\rm sym}(P,Q)=D(P\|Q)+D(Q\|P)\).
Consequently the TV reconstruction error, uniformly on the same
source ball, is at most
\[
 C_r(\epsilon+b_a a^{-3/2}).
 \tag{NF25}
\]
The kernels are fixed before the source is chosen. These are
two-way approximations of the declared statistical experiments,
not contractions of different retained zero-source marginals.

## 7. A common full-field coupling in one fixed space

Draw \(\eta\sim\nu\), then draw the two hidden configurations
independently from \(K_0^\eta\) and \(K_1^\eta\). Keep the same
retained spins. The field difference decomposes as
\[
 \widehat\Phi_a(f)-\Phi_a(f)=A_{h_a}(\eta)+N_a(f),
 \tag{NF26}
\]
where, conditionally on \(\eta\), N is centered with Gaussian
proxy \(C b_a^2\sum_xf(ax)^2\), by NF4 and conditional independence.
NF14 therefore gives
\[
 \|\widehat\Phi_a(f)-\Phi_a(f)\|_p
 \le C_p(\epsilon+b_a a^{-3/2})\|f\|_{\mathcal H_0}.
 \tag{NF27}
\]
This bound concerns the coupling just specified and the exact full
spin fields, not only a selected finite list of coordinates.

For a fixed Hilbert-valued version, take
\[
 \mathcal H_1=\{f:\langle z\rangle^8f\in H^6(\mathbb R^3)\},
 \qquad
 \|f\|_{\mathcal H_1}=\|\langle z\rangle^8f\|_{H^6}.
 \tag{NF28}
\]
The inclusion \(\mathcal H_1\hookrightarrow\mathcal H_0\) is
Hilbert--Schmidt. One direct verification identifies an
\(\mathcal H_1\) orthonormal basis with
\(e_j=\langle z\rangle^{-8}u_j\), where \(u_j\) is an H6 basis.
The H0 norm is the H2 norm of
\(\langle z\rangle^{-4}u_j\). For every derivative of order at
most two, the squared norm of derivative evaluation on H6 is a
finite constant independent of the point. Expanding the H2
derivatives and integrating the squared derivatives of
\(\langle z\rangle^{-4}\) gives
\[
 \sum_j\|e_j\|_{\mathcal H_0}^2<\infty.
\]
Tonelli and NF27 for p=2 prove the dual squared-norm estimate.
For p>=2 apply Minkowski in \(L^{p/2}\) to the sum of squared
coordinates; p<2 follows by Jensen. Thus
\[
 \boxed{
 \left\|\|\widehat\Phi_a-\Phi_a\|_{\mathcal H_1^*}\right\|_{L^p}
 \le C_p(\epsilon+b_a a^{-3/2}),\qquad 1\le p<\infty.
 }
 \tag{NF29}
\]
The finite expectation of the basis sum gives an actual
\(\mathcal H_1^*\)-valued version of the difference. Evaluation on
the dense Schwartz subspace identifies it with the original
tempered-distribution difference.

When \(\epsilon=\epsilon(a)\to0\), NF29 transfers all distributional
subsequential limits between the two fields. NF13, NF27, and product
telescoping also transfer every fixed mixed Schwartz moment.
The limit may still be zero or depend on the subsequence.

For a candidate pure-power normalization, the same proof remains
valid with the actual positive-source moment envelope on the right
of NF8. Uniform boundedness of that envelope is then an additional
hypothesis; the pressure argument is not silently replaced by an
unproved target-normalized variance theorem.

## 8. Application to the exact hardening kernel

Take \(\beta_0=\beta_I\), \(\beta_g=\beta_c(g)\), and let \(K_g\)
be the conditional sign kernel of the actual infinite-volume
critical soft state, as identified in CT26--CT29. The complete
hardening action and the current session-7 critical comparison give
\[
 \epsilon_g=|\beta_c(g)-\beta_I|+g^{-1}=O(g^{-1}).
 \tag{NF30}
\]
Let \(\widehat\mu_g=\nu_IK_g\). For every \(g(a)\to\infty\),
\[
 \begin{aligned}
 \sup_{\|f\|_{\mathcal H_0}\le r}
 |\log\widehat\mu_g(e^{\Phi_a(f)})
       -\log\mu_I(e^{\Phi_a(f)})|
 &\le C_r/g,\\
 \left\|\|\widehat\Phi_{a,g}-\Phi_{a,I}\|_{\mathcal H_1^*}\right\|_p
 &\le C_p(g^{-1}+a^{3/4}).
 \end{aligned}
 \tag{NF31}
\]
These are uniform over the physical observation volume and all real
meshes; they do not require the much faster hardening rates needed
by a comparison of the true retained laws. No posterior FKG
assumption on \(K_g\) is used.

For the actual soft sign law \(\mu_g^{\rm sign}=\nu_gK_g\), retain
the exact \(\Gamma_{g,h}\). Equation NF21 gives the reduction
\[
 \boxed{
 \log\mu_g^{\rm sign}(e^{X_h})-\log\mu_I(e^{X_h})
 =
 \log\nu_g(e^{\Gamma_{g,h}})
       -\log\nu_I(e^{\Gamma_{g,h}})
       +O_r(g^{-1}).
 }
 \tag{NF32}
\]
This locates all unsuppressed model dependence in a two-retained-law
comparison using one common exact source family. The associated
source-kernel change has been paid nonlinearly.

NF32 is not a bound on its first difference. The two retained laws
can contain the full critical thermal response. The radial
soft-field/own-sign matching is a further, separately paid
session-7 step; NF31 by itself compares sign fields only.

## 9. A sharper actual-law mesh cost for the prior odd source density

The same argument applies to the odd quasilocal density
\(a_{F,x}\) in [rescaled-source-flow.md][RS], RS12--RS15.
At a fixed terminal period L its oscillations have a summable
exponential envelope, with constants \(C_{L,R}M\). Thus its
pressure-normalized smeared observables have uniform moments
and exponential envelopes under the actual retained Ising law.
The density need not be proportional to a single retained spin.

For the original cells \(B_z=Lz+\{0,\ldots,L-1\}^3\), the mesh
replacement difference is
\[
 E_{a,L}(f)=b_a\sum_z\sum_{x\in B_z}
       [f(ax)-f(aLz)]\,a_{F,x}.
 \tag{NF33}
\]
The sum is over the hidden sites where \(a_{F,x}\) is defined.
For \(aL\le1\), a mean-value estimate gives a positive smooth
envelope \(\psi_f\), with weighted norm controlled by a weighted
C1 norm of f, such that
\[
 |f(ax)-f(aLz)|\le C aL\,\psi_f(ax).
\]
Applying NF8 to this odd sum and then the original pressure
moment bounds proves
\[
 \|E_{a,L}(f)\|_p\le C_{p,L,R,f}M\,aL.
 \tag{NF34}
\]
One may take a fixed polynomially decaying envelope with exponent
greater than three; the dyadic argument NF10--NF13 applies
directly. This avoids requiring an envelope to be Schwartz.

Under a bounded original real-source tilt, the exact retained
density has bounded \(L^2\) norm by conditional Jensen as in NF19.
Hölder therefore pays the same \(O_{L,R}(M aL)\) cost in the
source-tilted expectation. Combined with RS1, the actual averaged
error after retaining the even action score and odd source density is
\[
 O_{L,R,f}\left(M[b_a^2a^{-3}+aL]\right)
 =O_{L,R,f}\left(M[a^{3/2}+aL]\right).
 \tag{NF35}
\]
This improves the older deterministic all-record mesh bound
\(O(M L b_a a^{-2})\). NF35 is an **actual-law averaged** statement;
the stronger quantifier of the older all-record estimate is not
claimed for this improved rate. Constants remain period dependent.

## 10. Remaining research task and provenance

The finite nonlinear hidden class, the generated odd observable,
and its source experiment are now paid at one physical elimination.
What remains is the same-law-versus-two-law distinction made in
the first batch: keeping the exact old retained law is substantive.
NF32 exposes the remaining true retained-law difference rather than
absorbing it into a conditional error.

An arbitrary second elimination of the strong retained multispin
law does not inherit the first parity's small influence matrix.
No finite critical basis, thermal calibration, repeated invariant
class, contraction factor, or attraction theorem is constructed.
The full conformal-limit proposition remains open.

Inputs and ownership:

- [CT], CT17--CT25 and CT26--CT29: the newly proved complete
  nonlinear hidden neighborhood, odd mean-change envelope, and
  all-record source-square remainder. Its exact hardening-action
  input remains an adopted repository exploratory result.
- [QT], QT9--QT15: the preexisting convex comparison from association
  and spin flip. NF5--NF8 recall and apply that method; it is not
  claimed as new.
- [SG]: original pressure-source conventions, positive-field
  comparison, and the critical magnetic lower bound. NF10--NF16
  spell out a convenient fixed weighted source space.
- [RS], RS12--RS21: the prior odd quasilocal source density and
  exact response identity; NF34--NF35 improve its averaged mesh cost.
- [Local information flow][LI]: the preceding mean-matched
  source-independent reconstruction mechanism. NF22--NF29 extend it
  to a controlled nonzero conditional-mean difference supplied by
  an actual finite nonlinear physical perturbation.
- Session 7 [critical-boundary-comparison.md][BC]: the current
  \(O(g^{-1})\) critical shift used in NF30. The conditional theorem
  and comparison also hold with the explicit
  \(|\beta_g-\beta_I|+g^{-1}\) parameter.

[CT]: compensated-thermal-score.md
[QT]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-transfer.md
[SG]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md
[RS]: rescaled-source-flow.md
[LI]: local-information-flow.md
[BC]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-boundary-comparison.md

