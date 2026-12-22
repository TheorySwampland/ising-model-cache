# IIC identification of complete cluster marks and degree frequencies

**Fourteenth-batch continuation.** [Whole cluster-environment transport](cluster-environment-transport.md) strengthens IM15 to total variation on an explicit growing window and Wasserstein transport of the complete empirical environment law, uniformly over the normalized family. It pays simultaneous adaptive marks chosen once per selected cluster and many sampled-root experiments; at the original Ising endpoint the full-environment total variation remains exactly one. The static squared-source-mass bias is retained.

**Thirteenth-batch continuation.** [QCM](quantitative-complete-marks.md) gives explicit rates for common bounded exponentially localized mark families, their source-mass empirical laws and full-field projections, uniformly over the normalized compactified hardness family and retaining the full remainder. [Compactified current projection](compactified-current-projection.md) includes the pure-quartic IIC endpoint, identifies the weak-endpoint limit of \(g^{1/4}c_g\), and gives uniform within-model physical/own-sign field comparison.

**Date:** 2026-10-29, America/Los_Angeles. Twelfth exploration batch.
**Status:** author deductions from the concurrent and published
inputs specified below, not independent review or a novelty claim.
The complete [ENTRY.md](../ENTRY.md) and root guide were read.
Starting main: 40a552f42f1e9cab3f39244c310d57bcc18f3796.

## 1. What is now identified

The concurrent session-8 [current-limit theorem][CI] proves a
local one-current IIC and a product limit for two endpoint
windows in the actual critical quartic model, at every fixed
\(g>0\). Its own-sign source kernels identify the corresponding
connection-conditioned FK limit. This note draws the resulting
consequences for the cluster marks retained in CC, BD and DG:

- Every bounded bond mark admitting uniform finite-bond
  approximations has a single IIC coefficient.
- Its weighted empirical mean in a cluster selected by the
  actual squared-source-mass bias concentrates at that coefficient.
  This holds for every nonnegative summable source sequence
  whose normalized susceptibility diverges.
- The same coefficient works for signed Schwartz fields, all
  fixed moments, and entire generating functions on compact
  finite source sets. Every hardening order remains present.
- The complete physical coefficient, its quadratic-degree
  representative, and their cluster selection contrasts therefore
  have fixed scalar limits at fixed sufficiently large \(g\).
- A separate published Ising input proves the same conclusion
  directly in the original critical nearest-neighbor Ising model.
  In particular DG's degree histogram and remaining coordinate
  \(U_R\) have deterministic IIC-identified limits.

The original-Ising assertion uses the Ising theorem directly.
It is not obtained by sending \(g\) to infinity in a fixed-\(g\)
quartic statement. No changing-prior universality, scale-Cauchy
field limit, or full conformal limit follows.

## 2. The endpoint product input, with the correct bias

### 2.1 Actual quartic model

Fix \(g>0\), \(\beta=\beta_c(g)\), the critical free state, and
its actual joint Edwards--Sokal law. Write
\[
 \phi_x=r_xs_x,\qquad
 H(y)=E(s_0s_y)=\mathbb P(0\leftrightarrow y),\qquad
 G(y)=E(\phi_0\phi_y).
 \tag{IM1}
\]
The bonds are denoted by \(\omega\), and their law by
\(\mathbb P\). The connection-conditioned law in this note is
\(\mathbb P(\,\cdot\mid0\leftrightarrow y)\). It has no additional
endpoint-radius factors.

CI12--CI13 give a physical source-current limit
\(\mathsf P^{0\infty}\), together with independent limits of two
fixed endpoint windows under \(\mathsf P^{0y}\). These are
proved conclusions of that note: its criterion is discharged by
the complete weighted-shell theorem [QC], QC2 and QC27--QC29.
The extra physical bubble cost in that theorem is retained.
The new finite-current coefficient inequality and all inherited
inputs of CI/QC retain their stated author-derivation status.

Let \(M_j=\int r^j\rho_g^+(dr)\) and \(d_0(n)\) be the current
degree. CI24 defines
\[
 t_s(n)=\frac{M_{d_0(n)}}{M_{d_0(n)+1}},\qquad
 \ell_s=E_{\mathsf P^{0\infty}}t_s\in(0,\infty).
 \tag{IM2}
\]
The own-sign current law for a pair of sources is the physical
current law tilted by \(t_s(n)t_s(\tau_y n)\), with its actual
normalizer. The factors are bounded; their limiting normalizer
is \(\ell_s^2>0\). CI13 therefore passes through this tilt on
any two fixed endpoint windows, after adjoining the source stars.
Its limiting one-endpoint current law is
\[
 d\mathsf P_s^{0\infty}
       =\ell_s^{-1}t_s\,d\mathsf P^{0\infty}.
 \tag{IM3}
\]

The radial kernel at **every** vertex, including the root, is now
\(r^{d_v(n)}\rho_g^+(dr)/M_{d_v(n)}\). On a zero-count edge
the sprinkle probability is \(1-e^{-\beta r_ur_v}\);
positive-count edges are open. These are the own-sign kernels
in [OS], OS5, not the physical source kernel at the root.
OS6 identifies their pair FK marginal exactly with the
connection-conditioned law in IM1.

Let \(\nu_g\) be the FK pushforward of IM3 with those kernels.
For fixed finite edge windows \(F,J\), CI13, the bounded source
tilts, and the conditional independence of disjoint local
kernels prove
\[
 \boxed{
 \mathcal L_{\mathbb P(\cdot\mid0\leftrightarrow y)}
       (\omega_F,\tau_y\omega_{J+y})
       \longrightarrow
       (\nu_g)_F\otimes(\nu_g)_J
       \quad\hbox{in total variation}.}
 \tag{IM4}
\]
The endpoint limit is uniform outside sufficiently large boxes.
Every complete count star needed by a local radial kernel is
included before taking the limit. The statement is for fixed
windows, not arbitrary events in a growing or unbounded exterior.

### 2.2 Original Ising, without a hardening-limit exchange

For the original critical nearest-neighbor Ising law, use
[Panis][Panis], Theorem 1.1, Theorem 2.5 and Proposition 2.6,
in dimension three. These supply the direction-independent FK
IIC \(\nu_I\), sourced current mixing, and the independent
Bernoulli conversion from a sourced current to FK conditioned
connection.

To get the needed two-window statement, condition on the
Bernoulli variables separately in the two disjoint windows.
The two resulting functions of the current lie in \([0,1]\).
Layer-cake integration applies Theorem 2.5's event estimate
to them. Its error tends to zero as the window separation
grows. The marginals converge by Theorem 1.1, so the joint
finite bond law tends to their product. Thus IM4 holds with
\(\nu_I\), \(H=G\), and \(\phi=s=\sigma\).

The primary theorem statements and their dimensional ranges
were opened directly. No quartic assertion uniform in \(g\)
enters this Ising specialization.

In the rest of the note, \(\nu\) means \(\nu_g\) or \(\nu_I\)
in its respective model. Translation covariance always refers
to translating the observable in the ordinary critical law;
the rooted IIC \(\nu\) itself is not asserted translation invariant.

## 3. A positive coefficient functional on complete bond marks

Let \(f\) be a bounded real bond observable at the origin and
write \(f_x(\omega)=f(\tau_x\omega)\). Initially take a finite
bond observable. Define
\[
                         a(f)=\nu(f).
 \tag{IM5}
\]
For finite bond observables \(f,h\), IM4 gives
\[
 \frac{E[s_0s_y f_0h_y]}{H(y)}
    =E[f_0h_y\mid0\leftrightarrow y]
                 \longrightarrow a(f)a(h).
 \tag{IM6}
\]
The first equality is exact conditional cluster coloring.
There is no assumption that either mark is increasing.
Taking \(h=1\) gives the one-endpoint limit.

Allow now any bounded \(f\) with finite-bond approximants
\(f^{[L]}\) satisfying
\[
 \delta_L(f):=\|f-f^{[L]}\|_\infty\longrightarrow0.
 \tag{IM7}
\]
This includes every bounded exponentially bond-local mark
constructed in CC/BD/SX. Uniform approximation, before or
after conditioning on a connection, extends IM6 to any two
such complete marks. In particular no perturbative remainder
has been deleted.

The coefficient map is linear, positive and unital, and
\[
 |a(f)|\le\|f\|_\infty,\qquad
 |a(f)-a(h)|\le\|f-h\|_\infty.
 \tag{IM8}
\]
Thus uniform approximants select one coefficient, with no
separate scalar choice at successive source scales.

Put \(\widehat f=f-a(f)\), and define the exact endpoint modulus
\[
 e_f(L)=\sup_{|y|_\infty>L}
    \left|E[\widehat f_0\widehat f_y
                              \mid0\leftrightarrow y]\right|.
 \quad e_f(L)\longrightarrow0.
 \tag{IM9}
\]
The modulus is bounded by \(4\|f\|_\infty^2\). CI's available
one-endpoint rate is not substituted for this two-endpoint
modulus; its current complete-exterior input is qualitative.

## 4. The exact mass-bias identity pays empirical concentration

Let \(w\ge0\) be nonzero and summable. Finite-support weights
are allowed. Define
\[
 S_w=\sum_xw_xs_x,\quad
 V_w=ES_w^2,\quad
 \chi_w=V_w/\|w\|_2^2,\quad
 W_C=\sum_{x\in C}w_x,
\]
\[
 \mathbb Q_w(d\omega,C)=\frac{W_C^2}{V_w}\mathbb P(d\omega),
 \qquad
 \eta_{C,w}(f)=\frac1{W_C}\sum_{x\in C}w_xf_x(\omega).
 \tag{IM10}
\]
Clusters with \(W_C=0\) have zero \(\mathbb Q_w\)-mass.
This is exactly the CC/BD/DG bias. The denominator is the
sign variance, not the physical variance.

Expanding both cluster sums gives the identities
\[
 E_{\mathbb Q_w}\eta_{C,w}(f)
  =\frac1{V_w}\sum_{x,y}w_xw_y
        E[\mathbf1_{\{x\leftrightarrow y\}}f_x],
\]
\[
 E_{\mathbb Q_w}[\eta_{C,w}(f)\eta_{C,w}(h)]
  =\frac1{V_w}\sum_{x,y}w_xw_y
        E[\mathbf1_{\{x\leftrightarrow y\}}f_xh_y].
 \tag{IM11}
\]
Absolute summability follows from boundedness of the marks,
\(\sum_xw_x<\infty\), and \(H\le1\).

Let \(\chi_H(L)=\sum_{|z|_\infty\le L}H(z)\).
Apply IM11 to \(\widehat f,\widehat f\). For the near
displacements, Cauchy--Schwarz gives
\(\sum_xw_xw_{x+z}\le\|w\|_2^2\). For the far part,
IM9 and nonnegative \(w_xw_yH(y-x)\) apply. Hence
\[
 \boxed{
 E_{\mathbb Q_w}|\eta_{C,w}(f)-a(f)|^2
 \le
 4\|f\|_\infty^2\,\frac{\chi_H(L)}{\chi_w}+e_f(L).
 }
 \tag{IM12}
\]
For any sequence \(w_n\ge0\) with \(\chi_{w_n}\to\infty\),
take \(n\to\infty\) at fixed \(L\), then \(L\to\infty\):
\[
 \boxed{
 \|\eta_{C,w_n}(f)-a(f)\|_{L^p(\mathbb Q_{w_n})}
                    \longrightarrow0,\qquad 1\le p<\infty.}
 \tag{IM13}
\]
For \(p>2\), boundedness by \(2\|f\|_\infty\) upgrades
IM12 by interpolation; \(p\le2\) follows by Jensen.
No regular source shape, gradient estimate or cluster-walk
mixing assumption is needed for IM12--IM13. The source
sequence only has to satisfy the displayed susceptibility
condition. In particular the limit is common to all such
source families.

One may also pass to a full empirical environment law.
Enumerate the finite bond-cylinder indicators as
\((F_j)_{j\ge1}\) and use the metric
\[
 d_{\rm cyl}(\eta,\nu)
       =\sum_{j\ge1}2^{-j}|\eta(F_j)-\nu(F_j)|.
 \tag{IM14}
\]
Minkowski, IM13 and the bounded tail of the sum give
\[
 \|d_{\rm cyl}(\eta_{C,w_n},\nu)\|_{L^p(\mathbb Q_{w_n})}
                       \longrightarrow0.
 \tag{IM15}
\]
This is weak convergence in probability of the empirical
bond-environment distribution on its compact product space.
It is not convergence in total variation of entire environments.
Additional labels recording globally determined selected-cluster
membership are not uniformly local bond functions; IM15 does
not automatically cover those extra labels.

## 5. One coefficient for complete signed fields and all moments

Fix a nonnegative smooth reference bump \(f_0\) which is at
least one on a cube. Write
\[
 V_R^s=E\left(\sum_xf_0(x/R)s_x\right)^2,\qquad
 \Phi_R^f=(V_R^s)^{-1/2}
                       \sum_x s_x f_x\,\delta_{x/R}.
 \tag{IM16}
\]
The superscript \(f\) here denotes a bond mark; test functions
below are denoted by \(u\).

Conditional on bonds, \(s_x=\varepsilon_C\) on each cluster,
with independent fair \(\varepsilon_C\). The cluster coefficient
of \(\sum_xu(x/R)s_xf_x\) is bounded in absolute value by
\(\|f\|_\infty\sum_{x\in C}|u(x/R)|\).
Expanding an even color moment therefore proves
\[
 E_\varepsilon\left|\sum_xu(x/R)s_xf_x\right|^{2p}
 \le \|f\|_\infty^{2p}
       E_\varepsilon\left|\sum_x|u(x/R)|s_x\right|^{2p}.
 \tag{IM17}
\]
CI27--CI29 and OS12 supply the actual sign envelope at fixed
\(g\); ordinary Ising uses its physical Wick bound and the
same cube argument. With
\(\|u\|_{\mathcal H}=\|\langle z\rangle^4u\|_{H^2(\mathbb R^3)}\),
they give
\[
 \|\Phi_R^f(u)\|_p
       \le C\,\|f\|_\infty\sqrt p\,\|u\|_{\mathcal H},
                  \qquad p\ge2.
 \tag{IM18}
\]
The cube envelope applies to absolute sampled coefficients;
it does not require \(|u|\) itself to have two Sobolev
derivatives. Constants may depend on the fixed model.

For the residual \(\widehat f=f-a(f)\), its covariance is
\[
 E[s_xs_y\widehat f_x\widehat f_y]
   =H(y-x)E[\widehat f_x\widehat f_y
                                  \mid x\leftrightarrow y].
 \tag{IM19}
\]
Split a signed Schwartz source variance at a fixed
displacement \(L\). The near contribution is at most
\[
 C_{f,L}(V_R^s)^{-1}\sum_x|u(x/R)|^2=o_R(1).
 \tag{IM20}
\]
The inherited critical susceptibility divergence pays this
last limit; the available lower bound \(V_R^s\ge cR^{13/3}\)
gives the stronger \(O_{f,L,u}(R^{-4/3})\) estimate.
The far contribution is bounded by \(e_f(L)\) times the
normalized absolute-source sign variance, hence by
\(C e_f(L)\|u\|_{\mathcal H}^2\).
First send \(R\to\infty\), then \(L\to\infty\).

This proves, uniformly on bounded Schwartz test sets,
\[
 \|\Phi_R^f(u)-a(f)\Phi_R^1(u)\|_2\longrightarrow0.
 \tag{IM21}
\]
Interpolation using IM18 gives all fixed finite moment orders.
The same argument is simultaneous for any fixed finite family
of marks and tests, under the original common coloring.

Use the three-dimensional Hermite basis \(h_\alpha\) and
\[
 \|T\|_{-6}^2
       =\sum_\alpha(1+|\alpha|)^{-12}|T(h_\alpha)|^2.
 \tag{IM22}
\]
The inherited estimate
\(\|h_\alpha\|_{\mathcal H}\le C(1+|\alpha|)^3\)
and the \(O(n^2)\) multiplicity at order \(n\) make the
IM18 dominating series summable. Dominated summation of
IM21, followed by higher-moment interpolation, gives
\[
 \boxed{
 \|\Phi_R^f-a(f)\Phi_R^1\|_{L^p(\mathscr H_{-6})}
                     \longrightarrow0,\quad1\le p<\infty.}
 \tag{IM23}
\]
All real radii \(R\to\infty\) are included. This identifies
the marked field at the same scale; it does not prove that
the unmarked field has a unique scaling limit.

For any fixed finite list of marked linear sources, IM18
gives uniform exponential integrability on every compact
complex parameter set. The elementary inequality
\[
 |e^A-e^B|\le |A-B|
                  (e^{\operatorname{Re}A}+e^{\operatorname{Re}B})
 \tag{IM24}
\]
and Cauchy--Schwarz therefore transport their entire generating
functions after replacing each marked field by \(a(f)\Phi_R^1\).
Cauchy's formula transports every fixed parameter derivative.
No assertion that the residual's \(\psi_2\) norm tends to zero
is needed or made.

## 6. The fixed-hardness scalar and selection contrast are paid

For sufficiently large fixed \(g\), CC gives a bounded
uniformly bond-local \(\rho_x=E[r_x\mid\omega]\), and pays
the physical residual \(\phi_x-s_x\rho_x\) after source
averaging. Its complete corrected mark \(q\), and BD's
quadratic-degree representative \(q^{[2]}\), have the same
physical replacement property. The scalar theorem therefore
applies to all three marks.

CI25--CI30 independently identify the physical/own-sign
amplitude as \(c_g=\ell_s^{-1}>0\). Uniqueness of a scalar
representative, evaluated on the reference source whose
normalized sign variance is one, gives
\[
 \boxed{
 a_g(\rho)=a_g(q)=a_g(q^{[2]})=c_g=\ell_s^{-1}.}
 \tag{IM25}
\]
Consequently both their empirical variance and any running
source-dependent mean error vanish:
\[
 E_{\mathbb Q_w}|\eta_{C,w}(q^{[2]})-c_g|^p
                 \longrightarrow0.
 \tag{IM26}
\]
The complete \(O(g^{-3})\) coefficient remains inside
\(q^{[2]}\). In BD41's notation, taking the IIC expectation
of its exact expansion gives
\[
 c_g=z_{g,\beta}
       +v^2\left[Z_\beta-\frac32 b_\beta^2\,\nu_g(k_0^2)\right]
       +\nu_g(r^{[3]}),\qquad
 |\nu_g(r^{[3]})|\le C_gv^3.
 \tag{IM27}
\]
The last term is a number, not a deleted fixed-mesh error.
No limit of \(\nu_g(k_0^2)\) as \(g\to\infty\) is inferred
from this fixed-\(g\) identity.

Any bounded complete bond contact whose normalized colored
source tends to zero has IIC coefficient zero. Apply this
to DG9's \(Z_f\), and to the existing degree/intensity and
fixed radial Ward contacts:
\[
 \nu_g(Z_f)=0,\qquad \nu_g(k-I)=0,\qquad
                     \nu_g(F_j)=0
 \tag{IM28}
\]
at every fixed index \(j\) for which the complete bounded
Ward representative has been constructed. Their finite
contact bounds are retained; nothing is asserted uniformly
in a polynomial index tending to infinity.

Session 6's [CMC], CMC29--CMC33, pays the ambient average of
any complete bounded quasilocal mark under this same bias.
For its Gaussian or product-sech sources \(w_R\) and
\(5/12<b<1\), combine that theorem with IM13:
\[
 \boxed{
 \eta_{C,w_R}(f-\overline f_{R^b})
       \longrightarrow \nu_g(f)-E_{\mathbb P}f
               \quad\hbox{in every fixed }L^p(\mathbb Q_R).}
 \tag{IM29}
\]
For \(p>2\), boundedness upgrades the two \(L^2\) conclusions.
This identifies the entire cluster selection contrast.
It is generally nonzero. CMC's example \(f=k-I\) is preserved:
its IIC mean is zero, its ordinary mean is \(-\mathfrak b_g\),
and the contrast tends to \(+\mathfrak b_g\).
For the physical representative the contrast is the fixed
number \(c_g-E_{\mathbb P}q\).

The previous fixed-\(g\) scalar-variance and drifting-mean
gaps are thus closed under the concurrent CI/QC theorem.
They are replaced by an identified IIC amplitude, not by
the ordinary Gibbs mean of the mark.

## 7. Original Ising degree frequencies and DG's coordinate

Apply IM13 directly with the published Ising input of
Section 2.2. Put
\[
 p_j^I=\nu_I(k_0=j),\qquad
 m_2^I=\nu_I(k_0^2),\qquad j=0,\ldots,6.
 \tag{IM30}
\]
For any nonnegative source sequence with diverging
\(\chi_w\), every degree fraction and its quadratic mean
converges in every fixed \(L^p(\mathbb Q_w)\) to these
constants. In particular the entire degree histogram
concentrates; positivity alone was not the missing input.

Now specialize to DG's product-sech source so that its
gradient contacts and its bounded \(U_R\in[0,3]\) apply.
DG20--DG23 give
\[
 \sum_{j=0}^6j^2P_{j,R}
      =z_2^{\rm sq}+c_2^{\rm sq}U_R+o_{L^2}(1),
                  \qquad c_2^{\rm sq}>0.
 \tag{IM31}
\]
The left side tends to \(m_2^I\), so
\[
 \boxed{
 U_R\longrightarrow u_I:=
       \frac{m_2^I-z_2^{\rm sq}}{c_2^{\rm sq}}
       \quad\hbox{in every fixed }L^p(\mathbb Q_R).}
 \tag{IM32}
\]
This use of DG's identity does not require its coloring
mark \(h_x\) to be a uniformly local bond function.
It identifies that particular additional mark through
the already localized quadratic degree statistic.

Consequently DG's explicit affine functions satisfy
\[
 p_j^I=\pi_j(u_I),\qquad
 \sum_j j p_j^I=6p_I,\qquad
                    p_I=1-e^{-2\beta_c^I}.
 \tag{IM33}
\]
Its closed-neighbor records likewise converge to
\[
 c_j^I
   :=\nu_I\!\left(\sum_{y\sim0}(1-\omega_{0y})
                       \mathbf1_{\{k_y=j\}}\right)
   =\frac{2(1-p_I)}{p_I}(j+1)p_{j+1}^I-(6-j)p_j^I,
                  \qquad 0\le j\le5.
 \tag{IM34}
\]
The root has an infinite FK component under \(\nu_I\),
so \(p_0^I=0\). DG24's certified bound now gives the
deterministic inequalities
\[
 \boxed{
 p_j^I\ge\frac1{97200}\quad(1\le j\le6),\qquad
          u_I\in J_{\beta_c^I}\subset[0,3],\quad
          u_I\ge\ell_{\beta_c^I}.}
 \tag{IM35}
\]
DG30 still correctly states that the listed finite-vector
constraints permit all \(u\in[1,3]\). The new result selects
one actual IIC value by two-endpoint factorization. It does
not calculate a closed form or numerical value for \(u_I\),
and it does not assert \(u_I\in[1,3]\).

## 8. Scope and next unpaid mechanism

The fixed-law empirical scalar is now identified, including
its complete higher-order coefficient and its selection
contrast. The source-family mean is common and fixed; a
separate scale-by-scale scalar selection is unnecessary.

These statements still do not bound the critical covariance
of a macroscopic field observable against an **extensive**
bond action. Such a covariance is not the same quantity as
the empirical mean of a mark on one selected cluster.
The complete response remaining in SX therefore needs its
own geometric argument.

Likewise \(a_g(\partial_t\rho)\) is the IIC coefficient of
that fixed-parameter mark when its complete bounded local
construction is available. It has not been identified with
\(\partial_t a_g(\rho)\): differentiating the IIC law itself
is a separate operation. The companion geometric-flow work
uses only fixed-parameter scalarization and separately paid
domination of its integrated response.

IM1--IM35 use fixed-\(g\) endpoint inputs. The late concurrent
continuation below supplies fixed-window rates and qualitative
uniformity on hardness half-lines. Neither statement identifies
macroscopic fields from different critical priors. The original
pure-power non-Gaussian conformal-limit proposition remains open.

## 9. Late concurrent rates and uniform hardness half-lines

During publication, session 8 added [QE] and [CQ] at
fc79a57bdfffa2f19744fa361ed6b80da2e63ecf. QE1--QE28 was read
in full by the root, and CQ in full by the integration researcher.
The following consequences use those author derivations with
their stated inherited inputs. They do not re-audit the splitting
argument or assign growing-window constants that were not proved.

### 9.1 A quantitative empirical law for each fixed local mark

QE17 gives the two-fixed-window physical current endpoint
product in total variation at
\(C_{g,F,J,a}(\log\log N)^{-a}\), every \(0<a<1/2\).
The bounded own-sign tilts in IM2 and the exact product radial/FK
kernels preserve this strict exponent range. For a fixed bounded
finite-window bond mark \(f\), therefore,
\[
 e_{f,g}(L)\le
 C_{g,f,a}[\log\log(e^e+L)]^{-a},\qquad 0<a<1/2 .
 \tag{IM36}
\]
This is a fixed actual quartic model statement. No corresponding
rate is attributed here to the separate published Ising theorem.

The exact current tilt also gives
\(H(y)\le M_1^{-2}G(y)\). The physical infrared upper bound
thus implies \(\chi_H(L)\le C_g(1+L)^2\).
Choose \(L=\chi_w^{1/4}\) in IM12 for sufficiently large
\(\chi_w\). The near term is \(O(\chi_w^{-1/2})\); the
far term has every inverse-double-logarithmic exponent below
one half. Boundedness upgrades the resulting second moment:
\[
 \boxed{
 \|\eta_{C,w}(f)-\nu_g(f)\|_{L^p(\mathbb Q_w)}
 \le C_{g,f,p,b}
       [\log\log(e^e+\chi_w)]^{-b},
 \quad
 0<b<\frac1{2\max\{p,2\}},\quad p\ge1 .}
 \tag{IM37}
\]
For \(p\le2\) use the second-moment bound; for \(p>2\) use
\(|\eta f-\nu_g f|\le2\|f\|_\infty\).
The estimate is uniform over the source \(w\), subject to its
displayed susceptibility, and over bounded balls on a fixed
bond window. It does not require the source to be a dilated bump.

For a complete bounded quasilocal mark, keep a fixed local
approximant \(f^{[M]}\) and
\(\delta_M=\|f-f^{[M]}\|_\infty\). The paid conclusion is
\[
 \|\eta_{C,w}(f)-\nu_g(f)\|_{L^p(\mathbb Q_w)}
 \le 2\delta_M+
 C_{g,f^{[M]},p,b}[\log\log(e^e+\chi_w)]^{-b}.
 \tag{IM38}
\]
Without control of the fixed-window constants as \(M\) grows,
this is a two-budget statement, not an explicit rate for the
complete mark. Every complete remainder remains included.

### 9.2 Uniform empirical laws through the Ising endpoint

CQ26--CQ34 gives qualitative uniform one-current and
two-fixed-endpoint convergence on every compactified half-line
\(g\in[g_0,\infty]\), \(g_0>0\). The limiting law at infinity
is the ordinary critical Ising current. CQ29/CQ34 also gives
continuity and uniform positive bounds for \(\ell_s(g)\), with
\(\ell_s(g)\to1\).

The own-sign endpoint tilt has the common bound
\(t_{s,g}\le1/\inf_{g\ge g_0}M_{1,g}<\infty\).
Multiplying by its two endpoint factors and normalizing preserves
the uniform endpoint product, since the limiting normalizers
are bounded away from zero. Enlarge each fixed bond window
by its incident count stars and apply the same-parameter
radial/FK kernels. Total variation contracts. Finally pass
to any mark family \(f_g\) with a common supremum bound and
a common cylinder-approximation error \(\delta_M\to0\).
No continuity of \(f_g\) in \(g\) is required.

The near/far proof of IM12 is then uniform. For arbitrary
source arrays with
\(\inf_{g\ge g_0}\chi_{w_{R,g},g}\to\infty\), it gives
\[
 \boxed{
 \sup_{g\in[g_0,\infty]}
 \|\eta_{C,w_{R,g}}(f_g)-\nu_g(f_g)\|_{L^p(\mathbb Q_{w_{R,g},g})}
                    \longrightarrow0,\qquad p<\infty .}
 \tag{IM39}
\]
For each fixed near radius, the susceptibility sum has a uniform
bound from the same tilt and infrared comparison. Far separation
is controlled first for the fixed approximants and then by their
common supremum error. Boundedness pays all fixed \(p\).

CQ30/CQ34 supplies the required uniform susceptibility divergence
for the usual dilated reference sources. The identical signed
covariance argument in IM18--IM24 also becomes uniform for these
mark families and Schwartz-bounded sources. This is the input
used by GF36 for the complete derivative marks.

CQ's finite-cover construction supplies no effective uniform
rate in endpoint distance or observation radius. The fixed-model
QE exponents above are not declared uniform in \(g\).
The weak endpoint \(g\downarrow0\), increasing source/window
counts, and the extensive critical action remain outside this
continuation.

### Sources and read scope

- Session 8 [CI], CI1--CI32, read in full, and [QC],
  QC1--QC35, read in full at the pinned commit: actual
  weighted splitting, finite-window deconvolution,
  endpoint products, exact insertion coefficients and
  fixed physical/own-sign matching.
- Session 8 [OS], OS1--OS13: the bounded own-sign source
  tilt, the changed radial kernel and its exact FK
  connection-conditioned marginal. These source-law
  distinctions are retained in IM2--IM4.
- [CC](cluster-coefficient-response.md),
  [BD](bond-observable-response.md), and
  [DG](degree-channel-constraints.md): complete bounded
  mark representatives, contact costs, and the exact
  degree reduction. Unchanged proofs were not re-audited.
- Session 6 [CMC], CMC29--CMC37: ambient concentration
  under the same sampled-root/cluster bias and the
  nonzero contact contrast.
- [Panis], Theorem 1.1, Theorem 2.5 and Proposition 2.6:
  primary Ising statements opened in their actual
  \(d\ge3\) scope. The empirical concentration deduction
  IM10--IM15 is given here, rather than attributed to
  a theorem about arbitrary cluster averages.

[CI]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-current-limit-identification.md
[QC]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-splitting-concentration.md
[OS]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/odd-source-exterior-comparison.md
[CMC]: https://github.com/TheorySwampland/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/connected-mark-concentration.md
[Panis]: https://arxiv.org/html/2406.15243v2
[QE]: https://github.com/TheorySwampland/ising-model-cache/blob/fc79a57bdfffa2f19744fa361ed6b80da2e63ecf/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-endpoint-mixing.md
[CQ]: https://github.com/TheorySwampland/ising-model-cache/blob/fc79a57bdfffa2f19744fa361ed6b80da2e63ecf/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/compact-quartic-projection.md
