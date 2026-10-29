# Transporting the complete conditional kernels of positive completions

**Eleventh-batch continuation.** [completion-entire-transport.md](completion-entire-transport.md), ET1–ET57, supplies a separate qualitative infinite-model comparison at the completions' own critical points: all critical Gibbs states, compact hardness intervals, quadratic-exponential full-field coupling, entire sources and actual source tilts. No logarithmic alphabet rate at own criticality is claimed. [bond-parameter-comparison.md](bond-parameter-comparison.md), BP39, proves global uniform absolute critical-threshold convergence. The explicit finite-box alphabet bounds below remain a different quantitative construction.

**Tenth-batch continuation.** [calibration-variation.md](calibration-variation.md), CV32–CV41, proves uniform critical susceptibility divergence over the compact softness family, including the hard-spin endpoint. Its uniform version of CK32 pays the shrinking-source pressure criterion for arbitrary moving hardness \(g_L\ge g_0\), with the same \(5/2+\zeta\) alphabet coefficient and calibrated physical-field errors. [completion-subcritical-stability.md](completion-subcritical-stability.md) separately proves convergence of the completions' own critical thresholds; this is distinct from identifying the finite pressure roots below.

Date: 2026-10-29, UTC. Ninth exploration batch.
Starting revision: `acebc241cb3cc1fc21336081b420549786dfc6c3`.
Status: author derivations, not independently reviewed or formally
certified. The original conformal-limit proposition remains open.

## 1. Result and scope

The physical comparison in
[uniform-quadrature-completion.md](uniform-quadrature-completion.md)
(UQ) paid the complete action error times the ambient volume. The
sign comparison in
[positive-completion-comparison.md](positive-completion-comparison.md)
(PC) instead paid that error times the square root of a susceptibility
sum. The latter estimate can also control the **physical** field, at
fixed hardness, by transporting the complete conditional amplitude
kernels. Every conditional cumulant and the full nonlinear conditional
mean are retained.

Write
\[
 \epsilon=(A/g)^N,
 \qquad \varrho_D=\epsilon
      \sqrt{\operatorname{Var}_{g,D}\!\left(\sum_{x\in D}\phi_x\right)}.
 \tag{CK1}
\]
Here \(N\ge1\) is the number of positive quadrature radii and \(g\ge g_0>A\).
All finite models below use the same actual pair couplings and a fresh
free graph. For \(\varrho_D\) small, the finite physical characteristic
functions, normalized by an actual quartic source variance, differ by
\(C_t(\varrho_D+\epsilon)\). Each fixed normalized mixed moment differs by
\[
 C_p\left[\epsilon+
   \varrho_D\{1+\log(1/\varrho_D)\}^{p/2}\right].
 \tag{CK2}
\]
The constants are independent of the graph size, \(g\), and \(N\).
The source profiles and moment order are held fixed in each assertion.
There is no physical total-variation assertion: one field is discrete
and the other continuous.

At the actual quartic critical coupling, put \(n=\lceil a^{-1}\rceil\).
A sufficient all-real-mesh window for matching full physical fields is
\[
 n^{5/2}(A/g(a))^{N(a)}\longrightarrow0.
 \tag{CK3}
\]
This permits fixed hardness. It improves UQ's physical \(n^3\epsilon\)
window and removes PC-F's additional \(g\to\infty\) requirement for a
comparison made through raw signs. It does not assume that the nonlinear
conditional mean has become a scalar multiple of the sign.

A second consequence pays pressure calibrations with a source tending
to zero. At fixed \(g\), use \(h_L=L^{-1/2}\) and
\[
 N_L=\max\left\{1,
  \left\lceil\frac{(5/2+\zeta)\log L}{\log(g/A)}\right\rceil\right\},
 \qquad \zeta>0.
 \tag{CK4}
\]
The finite pressure root from TC then lies within
\(C_gL^{-2-\zeta}\) of \(\beta_c(g)\), and its physical moments match
the critical quartic moments, with the complete source and thermal
errors paid. The old vanishing-source coefficient \(9/2+\zeta\) is
therefore unnecessary. These are finite calibration roots; this note
does not identify a fixed completion's infinite critical point.

## 2. Exact kernels and the estimates used

Let \(D\) be a finite simple graph of degree at most \(d_0\), and let
each present edge satisfy \(b\le J_e\le B\), where \(b>0\). The graph
may be disconnected. Let \(\nu\) be the actual quartic sign marginal
and \(\mu\) the sign marginal of its exact positive Gaussian-quadrature
completion, at zero physical source. Both are symmetric and MTP2 by
PC3. Let \(L_g(s,h)\) and \(L_Q(s,h)\) denote the logarithms of the
unnormalized amplitude integrals at a fixed complete sign record \(s\).
Their difference is the full UQ action difference
\[
 \Delta(s,h)=L_Q(s,h)-L_g(s,h).
 \tag{CK5}
\]
Spin-independent normalization constants have no effect below.
Choose a fixed complex source polydisc, for example \(|h_x|\le2\),
with a little extra margin. Fix once the larger support exponent and
the common constants \(A,g_0\) required by UQ14--UQ15 on this domain.
The argument does not increase \(A\) as the moment order grows: the
analytic domain is fixed and Cauchy's constants may depend on that
order.

Put
\[
 m_x^g(s)=\partial_{h_x}L_g(s,0),\qquad
 m_x^Q(s)=\partial_{h_x}L_Q(s,0),\qquad d_x=m_x^Q-m_x^g.
\]
The support expansion and its source derivatives give
\[
 \begin{split}
 \sup_{s,x,\ |h|_\infty\le1}
    \sum_y|\partial_{h_x}\partial_{h_y}\Delta(s,h)|&\le C\epsilon,\\
 \sup_x\sum_y e^{\lambda d_D(x,y)}\delta_y d_x&\le C_\lambda\epsilon,\\
 \sup_x\sum_y e^{\lambda d_D(x,y)}\delta_y m_x^g&\le C_\lambda.
 \end{split}
 \tag{CK6}
\]
Here \(\delta_yF=\tfrac12\sup|F(s^{y,+})-F(s^{y,-})|\).
The kernels vanish across distinct graph components. These inequalities
hold for arbitrary sign records. Both \(d_x\) and \(m_x^g\) are odd.

For the first line, each differentiated connected support contributes
at most a fixed Cauchy constant times its norm; summing \(y\) costs
one support cardinality, absorbed in the enlarged exponential support
weight. The same argument applied to SM9--SM12 gives, on this complex
polydisc,
\[
 \sup_{s,x}\sum_y|\partial_{h_x}\partial_{h_y}L_g(s,h)|\le C/g.
 \tag{CK7}
\]
Consequently the corresponding bound for \(L_Q\) is also \(C/g\),
because \(\epsilon\le A/g\). No quadrature node is bounded individually.
This uses the uniform distributional bound UQ8 and the complete UQ
action, not a Gaussian approximation to either conditional kernel.

For a real source \(u\), the conditional centered cumulants therefore
satisfy, for either kernel and \(k\ge2\),
\[
 |\kappa_k(X_u-E[X_u\mid s]\mid s)|
  \le C_k g^{-1}\|u\|_2^2\|u\|_\infty^{k-2}.
 \tag{CK8}
\]
To see this, differentiate the conditional log-MGF twice along \(zu\).
Its absolute value is at most \(Cg^{-1}\|u\|_2^2\) on
\(|z|\le c/\|u\|_\infty\), by the symmetric row bound and the Schur
estimate. Cauchy's formula for the remaining \(k-2\) derivatives gives
CK8. Mixed conditional moments follow by polarization or by a common
positive source envelope. The \(k=2\) bound has no maximum-weight loss.
This is also a direct uniform-in-\(N\) conditional-noise estimate, but
the proof of the main comparison does not delete that noise.

## 3. Gaussian envelopes for the conditional means in both sign laws

Let \(w\ge0\), \(w\ne0\), and write
\[
 v=\operatorname{Var}_{g,D}X_w,\qquad
 v_\delta=\operatorname{Var}_{g,D}X_\delta,
 \qquad \delta_x=C_0\epsilon\quad(x\in D).
 \tag{CK9}
\]
Choose \(C_0\) large enough for PC's half-log-odds comparison.
Then \(v_\delta\le C\varrho_D^2\), and PC gives
\[
 \|\mu-\nu\|_{\rm TV}=:\eta\le C\varrho_D,
 \qquad
 E_\mu e^{tS_c}\le
       \exp\{C t^2 V_{g,D}(c)+C v_\delta\}quad(c\ge0).
 \tag{CK10}
\]
The same estimate without \(v_\delta\) holds under \(\nu\).
This is inherited from the attractive sign coupling, its entropy
estimate, and actual quartic GHS. GHS is not assigned to the completion.

We need CK10 also for odd nonlinear conditional means. Suppose an odd
function \(F\) satisfies
\[
 \delta_yF\le c_y:=\sum_xw_xK_{xy},\qquad
 \sup_x\sum_yK_{xy}\epsilon_*^{-d_D(x,y)}\le B_F.
\]
Here \(\epsilon_*>0\) is the uniform actual-quartic FK insertion
constant in BO21. QT10's convex comparison, valid for each associated
symmetric sign law, bounds \(E e^{tF}\) by \(E e^{tS_c}\).
BO24 with \(p=1\), and the physical/sign variance comparison BO5,
give
\[
 V_{g,D}(c)\le C B_F^2 v.
\]
For clarity, BO24 first bounds the sign variance of \(S_c\) by
\(B_F^2\) times that of \(S_w\); BO5 then converts both to physical
variances. Thus, when \(v_\delta\le1\),
\[
 E_\mu e^{tF/\sqrt v}+E_\nu e^{tF/\sqrt v}
       \le C\exp(CB_F^2t^2).
 \tag{CK11}
\]
Use CK6 with \(\lambda>\log(1/\epsilon_*)\). For any finite list
\(|u_i|\le w\), CK11 applies to
\[
 M_i=\sum_xu_i(x)m_x^g(s),\qquad
 D_i=\sum_xu_i(x)d_x(s)
\]
with \(B_{M_i}\le C\) and \(B_{D_i}\le C\epsilon\). In particular

\[
 \|M_i/\sqrt v\|_p\le C\sqrt p,\qquad
 \|D_i/\sqrt v\|_p\le C\epsilon\sqrt p
 \quad(p\ge1)
 \tag{CK12}
\]
under both sign marginals. The same bounds hold for fixed real linear
combinations, with the corresponding coefficient sum in the constant.
These are finite-graph bounds; translation invariance of the finite
box is not used.

## 4. Transport the kernels before comparing their sign marginals

For \(z\in\mathbb C^m\), set
\[
 h_x(z)=v^{-1/2}\sum_i z_i u_i(x),\qquad
 f_g(s,z)=\exp\{L_g(s,h(z))-L_g(s,0)\},
\]
and define \(f_Q\) similarly. Restrict initially to a fixed polydisc
\(|z|_1\le R\) for which \(R\|w\|_\infty/\sqrt v\le1/2\).
The precise identity is
\[
 \log f_Q(s,z)-\log f_g(s,z)
   =v^{-1/2}\sum_i z_iD_i(s)+T_s(z),
 \qquad
 |T_s(z)|\le C\epsilon |z|_1^2\|w\|_2^2/v.
 \tag{CK13}
\]
Indeed integrate the Hessian in CK6 twice along the complex segment
from \(0\) to \(h(z)\). The zeroth-order action difference cancels
exactly, rather than being bounded by \(|D|\epsilon\).
Quartic GKS and the positive one-site variance give
\(v\ge c\|w\|_2^2\), uniformly along the large-\(g\) family.
Consequently \(|T_s(z)|\le C_R\epsilon\).

Similarly, CK7 gives
\[
 f_g(s,z)=\exp\left\{v^{-1/2}\sum_i z_iM_i(s)+U_s(z)\right\},
 \qquad |U_s(z)|\le Cg^{-1}|z|_1^2\|w\|_2^2/v.
 \tag{CK14}
\]
All conditional cumulants are present in \(T_s\) and \(U_s\); the
quadratic bounds control their entire analytic sums on this domain.

Let \(Z_s=v^{-1/2}\sum_i z_iD_i+T_s\).
The inequality \(|e^z-1|\le |z|e^{|z|}\), Cauchy--Schwarz,
CK11--CK14, and \(\|Z_s\|_2\le C_R\epsilon\) imply
\[
 \sup_{|z|_1\le R}E_\mu|f_Q(s,z)-f_g(s,z)|
       \le C_R\epsilon.
 \tag{CK15}
\]
For example the second Cauchy--Schwarz factor is bounded by the
Gaussian exponential moments of the finitely many \(M_i/\sqrt v\)
and \(D_i/\sqrt v\); their bounds do not contain the graph volume.
The same conclusion holds with \(E_\nu\) in place of \(E_\mu\).
Cauchy differentiation now gives an \(O_p(\epsilon)\) difference
between every averaged normalized conditional mixed moment.

For a purely imaginary source \(z=it\), a sharper direct argument is
useful. Since \(|f_g(s,it)|\le1\), the first term of CK13 is purely
imaginary, and \(|e^{iy}-1|\le|y|\),
\[
 E_\mu|f_Q(s,it)-f_g(s,it)|\le C_t\epsilon.
 \tag{CK16}
\]
This statement compares exact characteristic functions of the two
conditional physical distributions. It requires neither a coupling
with zero radial difference nor a limit theorem for the noise.

## 5. Finite physical laws, moments and analytic source functions

Split the source difference exactly as
\[
 E_\mu f_Q-E_\nu f_g
       =E_\mu(f_Q-f_g)+(E_\mu-E_\nu)f_g.
 \tag{CK17}
\]
The first term was just paid. For imaginary sources, the second is
at most \(2\eta\). For complex sources on the stated polydisc, CK14
and CK11 bound the second moments of \(f_g\) under both marginals.
A maximal coupling of those marginals and Cauchy--Schwarz therefore
bound the second term by \(C_R\sqrt\eta\). Thus
\[
 \begin{split}
 |E_Qe^{i\sum_i t_iX_{u_i}/\sqrt v}
       -E_ge^{i\sum_i t_iX_{u_i}/\sqrt v}|
     &\le C_t(\epsilon+\eta),\\
 \sup_{|z|_1\le R}|E_Qe^{\sum_i z_iX_{u_i}/\sqrt v}
       -E_ge^{\sum_i z_iX_{u_i}/\sqrt v}|
     &\le C_R(\epsilon+\sqrt\eta).
 \end{split}
 \tag{CK18}
\]
The second line is an entire-source comparison on each admissible
fixed compact set. Any fixed compact set becomes admissible for the
macroscopic profiles used below.

For a sharper polynomial bound, let \(P_g(s)\) be the conditional
expectation of a degree-\(p\) normalized mixed source product.
The conditional centering expansion, together with CK8 (or CN5 for
the actual quartic kernel), gives
\[
 |P_g(s)|\le C_p\left(1+\sum_i|M_i(s)|/\sqrt v\right)^p.
 \tag{CK19}
\]
The expression on the right has a Gaussian-tail envelope under both
sign marginals by CK11. Truncate it at radius
\(K_p\sqrt{1+\log(1/\eta)}\). On the truncation the total-variation
error is at most \(C_p\eta[1+\log(1/\eta)]^{p/2}\); the tails have
the same or a smaller bound after increasing \(K_p\). Combine this
with the derivative consequence of CK15:
\[
 \left|E_Q\prod_{i=1}^p\frac{X_{u_i}}{\sqrt v}
       -E_g\prod_{i=1}^p\frac{X_{u_i}}{\sqrt v}\right|
 \le C_p\left[\epsilon+
       \eta\{1+\log(1/\eta)\}^{p/2}\right].
 \tag{CK20}
\]
Take the second term to be zero at \(\eta=0\), and use a bounded
continuation when \(\eta>1/2\). Odd total moments are exactly zero.
CK2 follows from CK10, for small \(\varrho_D\).

These arguments also give, whenever \(v_\delta\le1\),
\[
 \|X_u^Q\|_p\le C_p\sqrt{V_{g,D}(|u|)}\quad(p<\infty).
 \tag{CK21}
\]
One direct proof combines the CK11 envelope for \(M_u^Q=M_u+D_u\)
with CK8 and the conditional moment--cumulant formula. The ratios
\(\|u\|_2/\sqrt{V_{g,D}(|u|)}\) and
\(\|u\|_\infty/\sqrt{V_{g,D}(|u|)}\) are bounded uniformly.
This proof does not infer completion GHS from a few matched moments.

For \(u=w\), CK20 at \(p=2\) also compares the variances. When its
right side tends to zero, replacing the common quartic variance by
the completion's own variance costs the same vanishing factor in
every fixed moment. This does not replace a required fixed pure-power
normalization in the original problem.

## 6. Physical critical fields at the entropy window

Return to the cubic lattice and set the common coupling to
\(\beta_c(g)\). Choose a fixed nonnegative \(f_0\in C_c^\infty\)
which is at least one on \([-2,2]^3\), and use the infinite actual
quartic normalization
\[
 v_a=\operatorname{Var}_{g(a)}\sum_x f_0(ax)\phi_x.
 \tag{CK22}
\]
Let \(\chi_g(r)=\sum_{\|x\|_\infty\le r}G_g(x)\), and define the
slightly sharper intrinsic parameter
\[
 e_a=\epsilon_a n^{3/2}\sqrt{\chi_{g(a)}(n)},\qquad
 \epsilon_a=(A/g(a))^{N(a)},\qquad n=\lceil a^{-1}\rceil.
 \tag{CK23}
\]
Suppose \(e_a\to0\) and take
\[
 L(a)=\left\lceil n e_a^{-1/3}\right\rceil.
 \tag{CK24}
\]
The completion is the physical \(2N(a)\)-valued model in \(D_{L(a)}\),
with fresh free boundary and zero extension outside. The quartic
comparison field is the infinite critical physical field. Both use
the common normalization \(v_a^{-1/2}\).

**Theorem CK-F.** Under CK23--CK24 both families are tight in a common
negative Hermite Hilbert space, have the same possible
\(\mathcal S'(\mathbb R^3)\) limits along all real meshes, and their
mixed moments at every fixed finite list of Schwartz tests differ by
a quantity tending to zero. For compact tests the characteristic-function
error is
\[
 C_{t,f}\bigl(e_a^{1/6}+\epsilon_a\bigr)=O_{t,f}(e_a^{1/6}).
 \tag{CK25}
\]

### Proof and the scale payments

The uniform sliding infrared estimate QB14 and free-volume GKS give,
for \(L\ge n\),
\[
 V_{g,D_L}(\mathbf1)
   \le C L^3\chi_g(2L)
   \le C(L/n)^5 n^3\chi_g(n).
 \tag{CK26}
\]
Thus \(\varrho_{D_L}\le C e_a(L/n)^{5/2}\le C e_a^{1/6}\).
In particular the entropy hypothesis \(v_\delta\le1\) eventually
holds. This calculation uses actual quartic correlations; it assigns
no infrared bound to a completion at the wrong critical parameter.

For each fixed compact source vector, its envelope variance in the
finite quartic graph is at most \(C_fv_a\), and the normalized maximum
source coefficient tends to zero. The same proof as CK18--CK21 works
with \(v_a\) in place of \(v\), with constants depending on these
envelopes. CK18 pays the finite physical comparison. QB's actual
physical boundary coupling pays an additional
\(C_{t,f}\sqrt{n/L}=C_{t,f}e_a^{1/6}\). This proves CK25.

For a total degree \(2k\), the separate costs can be kept as
\[
 C_{k,f}\left[
  \epsilon_a+e_a^{1/6}\{1+\log(1/e_a)\}^{k}
  +e_a^{1/3}\{1+\log(1/e_a)\}^{k-1}\right].
 \tag{CK27}
\]
The second term comes from CK20; the third is QB5 with its actual
variance deficit \(O(n/L)\). Odd moments vanish. A complete conditional
mean-to-sign projection is not among these costs.

For completeness, the full-field upgrade uses the same explicit
cube and Hermite construction as UQ-F, but with CK21 as its new
finite-completion input. For a Schwartz test \(f\), put
\(\mathcal P(f)=\sum_{j\in\mathbb Z^3}\sup_{j+[0,1]^3}|f|\).
Each physical unit-cube source has actual infinite quartic variance
at most \(C v_a\), by positive-source comparison and translation
invariance. Free-volume GKS and CK21 then give
\[
 \|v_a^{-1/2}X_f^Q\|_p+
 \|v_a^{-1/2}X_f^g\|_p\le C_p\mathcal P(f).
 \tag{CK28}
\]
This includes cubes meeting the free boundary. The same bound makes
Schwartz tails small in every fixed \(L^p\), uniformly in the mesh.
For the three-dimensional Hermite functions \(e_\alpha\), the inherited
estimate \(\mathcal P(e_\alpha)\le C(1+|\alpha|)^3\) makes the
second moment in \(\mathscr H_{-5}\) uniformly bounded. Its compact
embedding into \(\mathscr H_{-6}\) gives common tightness. Compact-source
comparison, followed by the CK28 tail estimate, proves the stated
full-law and all-Schwartz-moment conclusions. The same analytic bounds
give convergence of the source-MGF differences on each fixed compact
set of finitely many Schwartz source coordinates.

### Explicit alphabets and a conditional exponent improvement

The uniform infrared upper bound \(\chi_g(n)\le Cn^2\) makes CK3
sufficient. Given \(\zeta>0\), choose
\[
 N(a)=\max\left\{1,
  \left\lceil\frac{(5/2+\zeta)\log n}
                        {\log(g(a)/A)}\right\rceil\right\},
 \qquad L(a)=\left\lceil n^{1+\zeta/3}\right\rceil.
 \tag{CK29}
\]
Then \(\epsilon_a n^{5/2}\le n^{-\zeta}\), both the finite-law
and boundary characteristic costs are \(O(n^{-\zeta/6})\), and all
the moment errors vanish. At fixed \(g\), the physical alphabet has

\[
 2N(a)\le
   \frac{(5+2\zeta)\log n}{\log(g/A)}+2.
 \tag{CK30}
\]
The order changes with the mesh. This is an approximation theorem,
not fixed-alphabet universality or construction of a limiting law.

If the **actual quartic** positive bump is already tight at a proposed
normalization \(c a^{3-\Delta}\), actual GHS and Paley--Zygmund imply
\(v_a\le C a^{-6+2\Delta}\). The positive bump and source comparison
then give \(\chi_g(n)\le Cn^{3-2\Delta}\), exactly as in SW.
Consequently the intrinsic sufficient window becomes
\[
 (A/g(a))^{N(a)} n^{3-\Delta}\longrightarrow0.
 \tag{CK31}
\]
This uses a specified one-sided tightness premise before comparison;
it does not produce \(\Delta\), and it is not inferred circularly
from the completion. Under the already established CK-F window,
tightness at any deterministic normalization on either side bounds
its conversion factor from \(v_a^{-1/2}\): CK20 gives a nondegenerate
variance and CK21 a fourth-moment bound on the completion side, so
Paley--Zygmund applies on that side too. A convergent field and all
its moments therefore transfer at that same normalization.

## 7. A shrinking pressure source with the smaller alphabet

This section fixes \(g\ge g_0\). Write \(G_L=D_L\), let \(n_L=|G_L|\),
and let
\[
 F_L(\beta,h)=n_L^{-1}
    \log E_{g,G_L,\beta}e^{h\sum_{x\in G_L}\phi_x}.
\]
The following elementary joint-limit observation strengthens the
finite pressure criterion used in
[thermal-completion-response.md](thermal-completion-response.md) (TC):

\[
 \boxed{\quad
 \frac{F_L(\beta_c(g),h_L)}{h_L^2}\longrightarrow\infty
 \quad\hbox{for every }h_L>0\hbox{ with }h_L\to0.
 \quad}
 \tag{CK32}
\]

**Proof.** The critical free-box averaged susceptibility
\(V_R/n_R\to\infty\), where \(V_R=\operatorname{Var}_{g,G_R}
\sum\phi_x\), was paid in TC37 from infinite critical susceptibility
divergence and GKS on fixed interior subboxes. Given \(K<\infty\),
first choose one fixed box \(G_R\) with \(V_R/(2n_R)>4K\).
Finite-volume analyticity at zero gives
\(F_R(\beta_c(g),h)/h^2\to V_R/(2n_R)\); hence this quotient is
at least \(2K\) on some fixed punctured interval \(0<h<h_R\).
Pack disjoint translates of \(G_R\) in \(G_L\). With interbox edges
deleted their normalized source partition functions multiply.
Restoring those ferromagnetic edges increases the log-MGF, by actual
quartic GKS at nonnegative physical source. Thus
\[
 F_L(\beta_c(g),h)\ge
   \frac{\text{number of covered sites}}{n_L}
       F_R(\beta_c(g),h).
 \tag{CK33}
\]
The covered fraction tends to one at this fixed \(R\). For every
eventually small \(h_L\), CK33 is eventually at least \(K h_L^2\).
Since \(K\) was arbitrary, CK32 follows. No Taylor remainder is
taken on the growing box. The order is: choose \(K\), then a fixed
subbox and its small source interval, and finally let \(L\) grow.

Take \(h_L=L^{-q}\), with \(0<q\le1/2\). CK32 eventually pays
TC34's criterion \(F_L\ge4Mh_L^2\). TC's actual thermal lower
response and uniform completion pressure error therefore give the
unique calibration root in the prescribed positive coupling interval,
\[
 F^Q_L(\widehat\beta_L,h_L)
     =F_L(\beta_c(g),h_L),\qquad
 |\widehat\beta_L-\beta_c(g)|\le C\epsilon_L L^q.
 \tag{CK34}
\]
For CK4 and the stated choice \(q=1/2\),
\[
 |\widehat\beta_L-\beta_c(g)|\le C_gL^{-2-\zeta}.
 \tag{CK35}
\]
Only the explicit expression \(C\epsilon_LL^q\) in CK34 is used.

The finite thermal comparison HF49, paid in the **actual quartic**
model before changing its prior, has parameter
\[
 \vartheta_L=C|\widehat\beta_L-\beta_c(g)|\chi_{0,L}
       \le C\epsilon_L L^{2+q},\qquad \chi_{0,L}\le CL^2.
 \tag{CK36}
\]
When this tends to zero, the finite quartic variance at
\(\widehat\beta_L\) is comparable to its critical variance, including
the total-spin upper bound \(CL^5\). Apply CK18--CK21 on that very
finite graph at \(\widehat\beta_L\). The full degree-\(p\) physical
moment ledger, using the critical reference variance, is
\[
 C_p\left[
  \epsilon_L+
  \epsilon_LL^{5/2}
     \{1+\log(1/(\epsilon_LL^{5/2}))\}^{p/2}
  +\epsilon_LL^{2+q}\right].
 \tag{CK37}
\]
Thus CK4 with \(q=1/2\) gives
\(C_{p,g}L^{-\zeta}(1+\log L)^{p/2}\). The characteristic-function
error also tends to zero by HF's actual thermal source comparison
and CK18's completion comparison.
The reference remains the original critical quartic field.

For full fields, choose any deterministic \(L(a)\) with
\(L(a)/\lceil a^{-1}\rceil\to\infty\), for example
\(L(a)=\lceil a^{-1}\rceil^2\), and use CK4 and \(h_L=L^{-1/2}\)
in that box. QB pays its boundary, while CK21 and the finite thermal
comparison pay the cube and Hermite bounds. The calibrated physical
completion and the infinite critical quartic field then have the same
possible full-field laws and all mixed Schwartz moments. One may also
take \(L(a)=\lceil n\log(2+n)\rceil\) if a slower boundary rate is
acceptable.

The argument is at fixed hardness. At moving \(g\), critical
susceptibility divergence and the fixed-subbox choice in CK32 have
not been made uniform; the explicit finite criterion must still be
checked. No “vanishing source implies own criticality” inference is
made for a simultaneously changing finite alphabet and volume.

## 8. What has and has not been paid

The entire conditional kernel is now transported at order
\(\epsilon\), while the sign-law part retains PC's susceptibility
entropy cost. The cancellation of \(\Delta(s,0)\) in CK13 is the
specific reason the ambient factor \(|D|\epsilon\) disappears.
Replacing that cancellation by a bound on the unnormalized partition
function would recover the older, weaker UQ window.

This does not bound the genuine bulk response when hardness changes
at fixed strength. It does not concentrate NG's one-cluster coefficient,
make the actual quartic nonlinear mean a scalar sign, or prove a
common scaling exponent. Both comparison fields in CK-F may still
have multiple subsequential limits. The own-critical completion
question is treated separately in the ninth-batch threshold note.

### Dependencies and provenance

- UQ14--UQ15: the complete source action and its uniform-order
  derivatives and sign oscillations. The positive quadrature model
  is kept exactly, with all \(N\) radii.
- PC3, PC14--PC20: sign MTP2, magnetic coupling, entropy, and Gaussian
  source envelopes. The underlying comparison is Holley's finite
  attractive coupling; the elementary proof is in PC.
- SM9--SM14 and CN5: the actual conditional source Hessian and
  conditional moments. CK8 proves the needed uniform completion
  version from UQ rather than importing an unavailable completion GHS.
- QT9--QT10 and BO21--BO27: convex association comparison, graphwise
  endpoint transport, and physical/sign variance comparison.
- QB3, QB5, QB14 and its physical Hilbert coupling: actual-critical
  boundary capture and the sliding infrared estimate. The inherited
  Phase-1 reflected-current input retains its recorded author-proof
  status; it has not been independently re-audited here.
- TC34--TC35, TC37 and HF49: finite pressure inversion, critical
  averaged susceptibility divergence, and the actual-quartic finite
  thermal resolvent. CK32 gives the new arbitrary-shrinking-source
  tiling argument; CK37 pays the resulting smaller alphabet.

These are new combinations and derivations with the stated inherited
inputs, without a literature-priority claim.
