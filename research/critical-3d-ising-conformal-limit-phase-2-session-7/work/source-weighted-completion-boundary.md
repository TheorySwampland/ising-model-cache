# Source-weighted boundary transport for all-state completion hardening

**Sixteenth-batch continuation.** [PTC](parameter-tube-completion.md), PTC1–PTC22, retains the complete radial density while allowing sitewise hardness/order variation and explicit edge-coupling errors. Arbitrary-field Ising covariance domination pays thermal errors through a quadratic covariance form or a source-specific bilinear form; a uniform error costs \(O(\epsilon L^{5/2})\). The optimized entire-source schedule \(\eta_n=e^{-\sqrt n\ell(n)}\), \(\ell(n)\to\infty\), covers every still-admissible fixed exponent \(1/2<\Delta\le3/4\); the original boundary modulus and the stated bounded-alphabet/free-limit state restrictions remain explicit.

Date: 2026-10-29, America/Los_Angeles. Fifteenth exploration batch.
Starting main: 63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations using the retained SCH/UCH inputs and
the explicitly scoped Ising correlation inequality below; not
independent review, formal certification or a priority claim.

The original critical Ising boundary modulus is still unpaid.
A recent primary source explicitly records polynomial one-arm
upper bounds in dimension three as an open problem, for both
infinite-volume and wired-box FK-Ising. Its high-dimensional
theorem cannot supply SCH31.

Nevertheless, the boundary need not be paid through a separate
rare-disagreement estimate at every site. A monotone plus/minus
coupling has a nonnegative weighted disagreement mass whose
mean is the weighted boundary magnetization, and whose upper
tail has a Gaussian envelope at the ordinary Ising variance
scale. The exact radial comparison also has a useful
weighted-density bound. Together these give a substantially
smaller all-state cutoff for full-field transport and entire
sources.

The new cutoff requires a boundary mean of order
\(\eta_n/n\), instead of SCH23's exponentially small
sitewise mismatch budget. It gives all fixed \(L^p\)
field errors and common Gaussian *marginal* envelopes.
It does not assert a vanishing Gaussian Orlicz norm of
the field difference. Entire sources only need the former
two statements.

## 1. Exact model and retained inputs

Use the critical positive-quadrature family of SCH1:
every finite order \(N\ge1\), every Gibbs state
\(\nu\in\mathcal G_{g,N}^{\rm c}\), and coupling
\(\beta_{g,N}=\beta_c^{[N]}(g)\).
No translation or spin-flip symmetry of \(\nu\) is assumed.
The notation \(N=\infty\) includes only the designated
actual continuous critical free state.

Write \(\phi_x=s_x(1+u_x)\).
For sufficiently large \(g\), uniformly in the above
choices and in \(x\), the inherited estimates include
\[
 E_\nu e^{cgu_x^2}\le C,\qquad
 |\beta_{g,N}-\beta_I|\le C/g.
 \tag{SCB1}
\]
The original critical free Ising law is \(\mu_I\), its
two-point function is \(G_I(x,y)\), and
\(m_I^+(r)=E_{\Lambda_r,\beta_I}^{+}\sigma_0\downarrow0\).

For \(D=\Lambda_L\), let \(D^-=\Lambda_{L-1}\), and fix
the exterior physical record \(\psi=\phi_{D^c}\).
SCH4--SCH10 supply an exact comparison with Ising in
\(D\) at coupling \(\beta_I\), with boundary-layer fields
\[
 h_x(\psi)=\beta_{g,N}
       \sum_{\substack{y\notin D\\y\sim x}}\psi_y.
\]
Denote that Ising law by \(\pi_D^{h(\psi)}\).
The conditional completion sign law has density
\[
 r_\psi(s)=
 \frac{e^{V_D(s;\psi)}}{\pi_D^{h(\psi)}e^{V_D(\cdot;\psi)}},
 \qquad
 \sup_s|V_D(s;\psi)|
 \le A_D(\psi):=\frac Cg
                  \left(|D|+\sum_xh_x(\psi)^2\right).
 \tag{SCB2}
\]
The action and the density in this formula are complete;
there is no truncation in \(g^{-1}\).
Conditioning \(\pi_D^{h(\psi)}\) on its outermost layer
leaves ordinary critical Ising on \(D^-\) with a sign
boundary, regardless of the amplitudes or signs of \(h\).

## 2. A weighted plus/minus disagreement has Gaussian upper tails

Fix nonnegative weights \(w_x\), supported in
\(\Lambda_K\subset D^-\), and put
\[
 B_D(w)=\sum_xw_x E_{D^-,\beta_I}^{+}\sigma_x,\qquad
 V_I(w)=\sum_{x,y}w_xw_yG_I(x,y).
 \tag{SCB3}
\]
These are a boundary *mean* and an ordinary infinite-volume
variance. They are not an assertion about the covariance of
a completion state.

Use one attractive grand coupling of the finite plus and
minus laws, any prescribed sign-boundary Ising law, and the
restriction of \(\mu_I\). For the latter, first sample its
exterior and then use its finite DLR kernel.
Both intermediate configurations lie between
\(\sigma^-\) and \(\sigma^+\). Define
\[
 T_w=\frac12\sum_xw_x(\sigma_x^+-\sigma_x^-)\ge0.
\]
Spin-flip symmetry of the two extremal finite marginals gives
\[
 E T_w=B_D(w).
 \tag{SCB4}
\]

A standard Ising correlation inequality for nonnegative
fields says
\[
 \operatorname{Cov}_{D^-,\beta_I,\mathsf h}
                      (\sigma_x,\sigma_y)
 \le E_{D^-,\beta_I}^{\rm f}(\sigma_x\sigma_y)
 \le G_I(x,y),\qquad \mathsf h\ge0.
\]
It is restated as Proposition 2.5 of [E-G-P-S] below.
The plus boundary is a nonnegative boundary field.
Applying the inequality along its added source \(tw\),
\(t\ge0\), and integrating the second derivative of the
log partition function gives
\[
 E\exp\left(t\sum_xw_x\sigma_x^+\right)
 \le \exp\left(t B_D(w)+\frac{t^2}2 V_I(w)\right).
 \tag{SCB5}
\]
This is the usual positive-source Gaussian consequence of
GHS; the covariance formulation is enough here.

No special coupling inequality is needed beyond
Cauchy--Schwarz:
\[
 \begin{split}
 E e^{tT_w}
 &\le
 \left(Ee^{t\sum_xw_x\sigma_x^+}
       Ee^{-t\sum_xw_x\sigma_x^-}\right)^{1/2}\\
 &=Ee^{t\sum_xw_x\sigma_x^+}.
 \end{split}
\]
Thus, for every \(t\ge0\),
\[
 \boxed{
 E e^{tT_w}\le
 \exp\left(t B_D(w)+\frac{t^2}2V_I(w)\right).}
 \tag{SCB6}
\]
In particular the result does not assume independence
among sitewise disagreements or identify their support
with a particular FK construction.

Let \(B>0\) satisfy \(\sqrt{V_I(w)}\le B\), and suppose
\(B_D(w)\le \epsilon B\), \(0<\epsilon\le1\).
For fixed \(p\ge1\), define
\[
 \Theta_p(\epsilon)
   =\epsilon^{1/p}
          [\log(e/\epsilon)]^{(p-1)/(2p)}.
\]
Then
\[
 \boxed{\|T_w\|_p\le C_p B\Theta_p(\epsilon),
              \qquad \|T_w\|_1=B_D(w).}
 \tag{SCB7}
\]
For the proof use
\[
 \mathbb P(T_w>t)
 \le \min\left\{\frac{\epsilon B}{t},
          \exp\left[-\frac{(t-\epsilon B)_+^2}{2B^2}\right]
        \right\}.
\]
Split the tail integral for \(E T_w^p\) at
\(t=C_p B\sqrt{\log(e/\epsilon)}\).
The first-moment bound pays
\(C_p\epsilon B^p[\log(e/\epsilon)]^{(p-1)/2}\)
below this threshold; a sufficiently large \(C_p\)
pays the Gaussian tail above it. For \(p=1\), use
SCB4 directly.

For arbitrary real coefficients \(q_x\) on this support,
take \(w_x=|q_x|\). In the same coupling,
\[
 \left|\sum_xq_x(\sigma_x^\zeta-\sigma_x)\right|
                      \le 2T_{|q|},
 \tag{SCB8}
\]
where \(\sigma^\zeta\) has any sign-boundary law and
\(\sigma\) has marginal \(\mu_I\).
This estimate is simultaneous for all coefficient lists.

There is also a uniform Gaussian envelope for
\(X^\zeta=\sum_xq_x\sigma_x^\zeta\):
\[
 \|X^\zeta\|_{\psi_2}
 \le C\left[\sqrt{V_I(|q|)}+B_D(|q|)\right].
 \tag{SCB9}
\]
Indeed SCB8 gives
\(|X^\zeta|\le|\sum q_x\sigma_x|+2T_{|q|}\).
The first term has the ordinary zero-field Ising Gaussian
envelope, with variance bounded by \(V_I(|q|)\);
SCB6 controls the second term's positive tail.
Cauchy--Schwarz bounds the positive exponential of
their sum, and the corresponding tail integral gives
SCB9. The bound is uniform in \(\zeta\), so remains
true for every mixture of sign-boundary kernels.

The exact boundary mean can be retained in applications.
A simpler sufficient bound is
\[
 B_D(|q|)
 \le m_I^+(L-K-1)\sum_x|q_x|.
 \tag{SCB10}
\]
The next steps use this coarse version only to give a
transparent scale schedule.

## 3. A weighted radial-density comparison

Retain the exterior coordinate in the two laws
\[
 \Pi(d\psi,ds)
   =\nu(d\psi_{D^c})\pi_D^{h(\psi)}(ds),\qquad
 Q(d\psi,ds)=r_\psi(s)\Pi(d\psi,ds).
 \tag{SCB11}
\]
The interior sign marginal of \(Q\) is exactly \(\nu_s|_D\).
Put \(\alpha=|D|/g\) and assume \(\alpha\le1\).

The exponential radial input in SCB1 strengthens the
averaged log-action estimate:
\[
 \boxed{
 E_\Pi|r_\psi(s)-1|^2\le C\alpha^2,\qquad
 E_\nu e^{2A_D(\psi)}\le C.}
 \tag{SCB12}
\]
The constants are uniform in \(D,N,\nu\) and all sufficiently
large \(g\).

Here is the required boundary averaging. Each exterior
site in the one-step boundary is used a bounded number
of times, and \((1+u)^2\le2+2u^2\). If that exterior
layer has \(b\le C|D|\) sites, then
\[
 A_D(\psi)\le C\alpha(1+U),\qquad
 U=\frac1b\sum_{\text{exterior layer}}u_y^2.
\]
Convexity, without independence, gives
\(E_\nu e^{cgU}\le C\).
After increasing the fixed lower threshold \(g_0\),
\[
 E_\nu A_D^2e^{4A_D}\le C\alpha^2,\qquad
 E_\nu e^{2A_D}\le C.
\]
SCB2 implies
\(e^{-2A_D}\le r_\psi\le e^{2A_D}\) and hence
\(|r_\psi-1|\le2A_D e^{2A_D}\). This proves SCB12.
No cutoff on the exterior amplitudes has been imposed.

For a central source \(X(s)=\sum_xq_xs_x\), the reference
conditional law \(\pi_D^{h(\psi)}\) has the uniform envelope
SCB9 after conditioning its outermost layer.
Consequently the exact completion sign source has
\[
 \|X(s)\|_{\psi_2(Q)}
 \le C\left[\sqrt{V_I(|q|)}+B_D(|q|)\right].
 \tag{SCB13}
\]
To see this directly, choose the Gaussian constant in
SCB9 large enough that its squared exponential expectation
is uniformly bounded under every conditional reference
law. Multiplication by \(r_\psi\le e^{2A_D(\psi)}\)
and SCB12 preserve that bound after averaging the exterior.

For each \(\psi\), maximally couple the conditional
completion sign law with \(\pi_D^{h(\psi)}\).
Denote the two sign configurations by \(s,\bar s\).
For every fixed \(p\ge1\), the weighted unmatched mass
in this coupling gives
\[
 \begin{split}
 E|X(s)-X(\bar s)|^p
 &\le 2^{p-1}
       E_\Pi\left[|r_\psi-1|\,|X|^p\right]\\
 &\le C_p\alpha
          \left[\sqrt{V_I(|q|)}+B_D(|q|)\right]^p .
 \end{split}
 \tag{SCB14}
\]
The first line follows by coupling the two residual
probability masses after their common part is removed.
The two residual moment integrals sum to the displayed
\(|r_\psi-1|\) integral. The second line uses SCB12
and the \(2p\)-moment bound from SCB9.

Thus the bulk event costs its probability times an
Ising-scale source moment. It no longer costs the
deterministic absolute source size to the \(p\)-th
power. The underlying whole-configuration maximal
coupling is the same for every source.

Glue this coupling to SCB8 for the reference Ising
mixture, recover the completion radii with their actual
conditional law, and extend both configurations to
their complete marginals. SCB1 also gives
\[
 \left\|\sum_xq_x(\phi_x-s_x)\right\|_{\psi_2}
                  \le \frac C{\sqrt g}\sum_x|q_x|.
 \tag{SCB15}
\]
For \(B\ge\sqrt{V_I(|q|)}\) and
\(B_D(|q|)\le\epsilon B\le B\), the resulting coupling
therefore satisfies
\[
 \boxed{
 \left\|\sum_xq_x(\phi_x-\sigma_x)\right\|_p
 \le C_p\left[
     B\{\alpha^{1/p}+\Theta_p(\epsilon)\}
       +g^{-1/2}\sum_x|q_x|\right].}
 \tag{SCB16}
\]
For \(p=1\), the boundary contribution is exactly bounded
by \(2B_D(|q|)\), and the bulk term is \(C\alpha B\).
Both marginal source laws have a Gaussian envelope of
size \(C[B+g^{-1/2}\sum|q_x|]\).
There is no assertion that their *difference* has a
small Gaussian Orlicz norm.

## 4. Full fields with a boundary-mean budget

Retain UCH15's common original-Ising normalization:
\[
 \begin{gathered}
 v_{I,a}=E_{\mu_I}\left(\sum_x f_0(ax)\sigma_x\right)^2,\qquad
 \Psi_{\nu,a}(f)=v_{I,a}^{-1/2}\sum_x f(ax)\phi_x,\\
 \Psi_{I,a}(f)=v_{I,a}^{-1/2}\sum_x f(ax)\sigma_x,\qquad
 n=\lceil1/a\rceil .
 \end{gathered}
 \tag{SCB17}
\]
As before, \(f_0\ge0\) is smooth, compactly supported
and at least one on \([-2,2]^3\).
Use
\[
 P(f)=\sum_{z\in\mathbb Z^3}
           \sup_{x\in z+[0,1]^3}|f(x)|,\qquad
 S_4(f)=\sup_x(1+|x|)^4|f(x)|.
\]
The inherited cube comparison and CIP's coarse
susceptibility lower bound give
\[
 \begin{gathered}
 v_{I,a}\ge V_{I,n}
 :=E_{\mu_I}\left(\sum_{x\in\Lambda_n}\sigma_x\right)^2
 \ge c n^4,\\
 v_{I,a}^{-1}\sum_{x,y}|f(ax)f(ay)|G_I(x,y)
                       \le C P(f)^2,\qquad
 v_{I,a}^{-1/2}\sum_x|f(ax)|\le C nP(f).
 \end{gathered}
 \tag{SCB18}
\]
The last estimate is the absolute coefficient sum
\(Cn^3P(f)\) divided by \(\sqrt{V_{I,n}}\ge cn^2\).
No particular critical exponent is inserted.

Fix \(0<\eta_n\le e^{-1}\), \(\eta_n\to0\), and set
\[
 H_n=\eta_n^{-1},\qquad K_n=\lceil4nH_n\rceil .
\]
Choose an integer \(L_n>K_n+1\) with
\[
 m_I^+(L_n-K_n-1)\le \frac{\eta_n}{C_0 n},
\]
where \(C_0\) includes the constants in SCB18. Choose
\[
 \boxed{
 \widetilde G_n\ge
 \max\left\{g_0,n,\,
       \frac{C_0|\Lambda_{L_n}|}{\eta_n},\,
       \frac{C_0n^2}{\eta_n^2}\right\},\qquad
 G_n=\max_{2\le j\le n}\widetilde G_j .}
 \tag{SCB19}
\]
The only noneffective choice is through the same
original-Ising boundary function as before.
Every real \(a\le1/2\), every \(g\ge G_n\), every finite
quadrature order, and every completion critical state
are included, as is the designated continuous free state.

For the central source cut off at physical radius
\(H_n\), SCB18--SCB19 give
\[
 \alpha\le C\eta_n,\qquad
 B_D(|q|)\le C\eta_nP(f),\qquad
 g^{-1/2}\sum|q_x|\le C\eta_nP(f),
 \tag{SCB20}
\]
where \(q_x=v_{I,a}^{-1/2}f(ax)\zeta(ax/H_n)\).
Here \(\zeta\) is one on the unit cube and supported
on twice that cube, so the source lies in \(\Lambda_{K_n}\).

The same estimates for arbitrary coefficients bounded
by one on a cube of radius \(n\), now normalized by
\(\sqrt{V_{I,n}}\), give a common Gaussian cube envelope
for the completion. Translating the cube translates a
state within the same allowed class. Summing cubes
therefore gives the common whole-source envelope
\[
 \boxed{
 \|\Psi_{\nu,a}(f)\|_{\psi_2}
       +\|\Psi_{I,a}(f)\|_{\psi_2}\le CP(f).}
 \tag{SCB21}
\]
This envelope was obtained from the Ising reference and
the weighted exact density; it does not presume GHS
for a finite-alphabet completion.

The two tails, treated separately in their marginals,
cost
\[
 CP((1-\zeta(\cdot/H_n))f)
                   \le C\eta_n S_4(f)
\]
in Gaussian norm. The complete-configuration coupling
used for the central source can be extended once for
all tails. SCB16 then proves, for every fixed \(p\ge1\),
\[
 \boxed{
 \|\Psi_{\nu,a}(f)-\Psi_{I,a}(f)\|_p
                    \le C_p\Theta_p(\eta_n)S_4(f),\qquad
 \|\Psi_{\nu,a}(f)-\Psi_{I,a}(f)\|_1
                    \le C\eta_nS_4(f).}
 \tag{SCB22}
\]
The first display is also valid at \(p=1\), since
\(\Theta_1(\eta)=\eta\).

Let \(q=\max(p,2)\).
The inherited Hermite estimate
\(S_4(e_\gamma)\le C(1+|\gamma|)^3\) and its multiplicity
bound give
\[
 \boxed{
 \left\|\|\Psi_{\nu,a}-\Psi_{I,a}\|_{-5}\right\|_p
                    \le C_p\Theta_q(\eta_n).}
 \tag{SCB23}
\]
For \(p\ge2\), apply Minkowski to the squared Hermite
sum and SCB22. For \(p<2\), use the \(p=2\) estimate.
The same summation of SCB21 supplies the familiar
Gaussian marginal envelopes
\[
 E_\nu e^{\|\Psi_{\nu,a}\|_{-19/4}^2/A^2}
       +E_{\mu_I}e^{\|\Psi_{I,a}\|_{-19/4}^2/A^2}\le4 .
 \tag{SCB24}
\]
These fields are therefore uniformly tight in \(H_{-5}\).
The marginal envelopes and the small fixed-\(L^p\)
coupling have been established separately.

## 5. Entire sources do not require a small Gaussian norm of the difference

For fixed real Schwartz tests \(f_1,\ldots,f_m\), write
\(Y=(\Psi(f_1),\ldots,\Psi(f_m))\).
For bounded complex source vectors \(z\), use
\[
 |e^A-e^B|\le |A-B|(e^{\operatorname{Re}A}
                                   +e^{\operatorname{Re}B})
\]
and Cauchy--Schwarz. SCB21--SCB22 yield
\[
 \boxed{
 \sup_{\|z\|_1\le H}
  |E_\nu e^{z\cdot Y_\nu}-E_{\mu_I}e^{z\cdot Y_I}|
 \le C_{\mathbf f}\,
       H\Theta_2(\eta_n)e^{C_{\mathbf f}H^2}.}
 \tag{SCB25}
\]
The formula is interpreted as zero at \(H=0\).
Cauchy's formula on a slightly enlarged source polydisc
gives every fixed entire-source derivative.
Alternatively, product telescoping and the common
Gaussian moments show that each fixed mixed moment
differs by at most \(C_{\mathbf f,k}\Theta_2(\eta_n)\).

In particular the reference-bump mean is \(O(\eta_n)\)
and its second moment and centered variance, relative
to \(v_{I,a}\), are \(1+O(\Theta_2(\eta_n))\).
Own second-moment normalization, centered-variance
normalization and full centering preserve the
convergence conclusions and common marginal envelopes.
The resulting fixed-\(L^p\) errors remain bounded by
\(C_p\Theta_{\max(p,2)}(\eta_n)\).

This note does not assign SCH25's vanishing
\(\psi_2\)-norm of the *difference* to SCB19.
It establishes the field and source conclusions
directly from a cheaper pair of properties.
Rare high discrepancies can prevent convergence in
that stronger Orlicz norm while allowing SCB23--SCB25.

## 6. One band pays every fixed pure-power target and its entire sources

Choose the single sequence \(\eta_n=e^{-n}\).
For any fixed \(c>0\) and \(1/2<\Delta<1\), put
\[
 \Phi_{\nu,a}=ca^{3-\Delta}\sum_x\phi_x\delta_{ax},
 \qquad
 \Phi_{I,a}=ca^{3-\Delta}\sum_x\sigma_x\delta_{ax}.
\]
The ordinary Ising infrared bound gives
\(v_{I,a}\le Ca^{-5}\), hence the conversion factor
\[
 d_a=ca^{3-\Delta}\sqrt{v_{I,a}}
                   \le C_c a^{1/2-\Delta}.
\]
For every fixed \(p<\infty\), \(q=\max(p,2)\), SCB23 gives
\[
 \boxed{
 \|\Phi_{\nu,a}-\Phi_{I,a}\|_{L^p(H_{-5})}
 \le C_{p,c}a^{1/2-\Delta}
       e^{-n/q}(1+n)^{(q-1)/(2q)}
       \longrightarrow0 .}
 \tag{SCB26}
\]
The same cutoff \(G_n\) was selected without knowing
\(c,\Delta,p\), the alphabet or the critical state.

Use SCB25 with source radius \(Hd_a\). For every fixed
finite list of Schwartz tests and fixed \(H<\infty\),
the pure-power entire-source difference is at most
\[
 C_{\mathbf f,H}\,
 d_a e^{-n/2}(1+n)^{1/4}e^{C_{\mathbf f,H}d_a^2}
                 \longrightarrow0 .
 \tag{SCB27}
\]
The exponent \(d_a^2=O(a^{1-2\Delta})\) is \(o(n)\)
because \(\Delta<1\).
The same argument on enlarged polydiscs gives all
fixed source derivatives and therefore all mixed
Schwartz moments.

These statements do not assume that either pure-power
family is already tight. They transfer any full or
subsequential law limit and its moments; they do not
construct such a limit, identify an amplitude, or prove
non-Gaussianity or conformal covariance.

## 7. What a boundary power would now buy

Keep the separate hypothesis
\[
 m_I^+(r)\le C_\kappa(1+r)^{-\kappa},
                           \qquad \kappa>0.
 \tag{SCB28}
\]
Under this hypothesis one may take
\[
 L_n=K_n+2+
       \left\lceil(C_\kappa C_0n/\eta_n)^{1/\kappa}\right\rceil.
\]
Consequently SCB19 is paid by the running maximum of
\[
 C_\kappa\left[
     1+n^3\eta_n^{-4}
       +n^{3/\kappa}\eta_n^{-(1+3/\kappa)}
       +n^2\eta_n^{-2}\right].
 \tag{SCB29}
\]
For \(\eta_n=n^{-q}\), \(q>0\), this is a polynomial
sufficient hardness band for the variance-normalized
field and entire-source comparison.

For the single universal pure-power choice
\(\eta_n=e^{-n}\), a sufficient condition is simply
\[
 \boxed{g\ge \exp(C_\kappa n),\qquad n=\lceil1/a\rceil .}
 \tag{SCB30}
\]
Thus, **conditionally on SCB28**, one exponential-in-radius
hardness band pays SCB26--SCB27 for every fixed target
amplitude, exponent and moment order, uniformly in all
completion orders and critical states.

This improves the strong entire-source route supplied
by SCH24/SCH32. SCH's weaker law-and-all-fixed-moment
quasipolynomial band remains cheaper and is retained;
the new claim is that entire sources can be paid without
first paying a small Gaussian norm of the difference.
SCB28 itself remains unproved.

## 8. Scope, obstruction, and sources

The unconditional advance is SCB19, with its explicit
inverse-boundary selection, together with full-field
transport, marginal Gaussian envelopes and entire-source
comparison. The weighted mean \(B_D(w)\) can be retained
instead of its coarse bound SCB10 whenever sharper
geometric information is available.

[E-G-P-S, after Theorem 1.12](https://arxiv.org/html/2510.23423v1#S1.SS1.SSS2)
explicitly leaves polynomial one-arm upper bounds in
dimension three open for both infinite-volume and wired
FK-Ising. The wired quantity is the relevant finite plus
magnetization under Edwards--Sokal. The same paper's
dimension-three one-arm result is a conditional *lower*
bound; neither it nor the \(d\ge4\) wired theorem supplies
SCB28. This is a specific published obstacle, not a claim
that the absence of a search result proves impossibility.

No completion FK monotonicity or completion GHS theorem
was used. All attraction and Gaussian covariance estimates
were used for ordinary Ising after conditioning away the
outer layer. The physical exterior amplitudes remain
untruncated, and the exact radial density remains intact.

The original boundary-rate problem, efficient hardness
windows independent of its inverse modulus, fixed-hardness
universality and the actual homogeneous infrared construction
remain open.

### Sources and read scope

- [SCH](static-completion-hardening.md), read in full:
  SCB1--SCB2 retain its complete radial integration,
  uniform all-order/all-state scopes and conditional
  boundary-layer reduction. Its old coupling budget
  is improved, not independently re-audited.
- [UCH](uniform-completion-hardening.md), beginning through
  UCH5 read directly: exact state class and the radial
  Gaussian bound. Its full-field conventions and the
  inherited cube/Hermite operations are retained as
  recorded in SCH Sections 5--6.
- [GT](global-completion-transport.md), definitions and
  Hermite/source formulas located directly; their
  unchanged parameter-free operations are reused.
- [CIP](compactified-current-projection.md), CIP39 as
  already adopted in SCH32: \(V_{I,n}\ge cn^4\).
- D. van Engelenburg, C. Garban, R. Panis and F. Severo,
  [*One-arm exponents of the high-dimensional Ising model*,
  arXiv:2510.23423v1](https://arxiv.org/html/2510.23423v1)
  [E-G-P-S]. The definitions, the discussion following
  Theorem 1.12, Remark 2.1, Propositions 2.3 and 2.5,
  and the stated dimensional scope of the wired upper
  bound were opened directly. Proposition 2.5 restates
  the ordinary Ising covariance domination used in
  SCB5. No high-dimensional conclusion is extrapolated
  to dimension three.

