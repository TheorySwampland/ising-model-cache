# Static hardening with a linear-volume cost for every completion state

**Seventeenth-batch continuation.** [RLT](radial-locality-transport.md) refines the complete radial integral into a bounded-field action with an actual local half-oscillation envelope and an averaged physical-boundary surface term. Its source sandwich improves fixed-local original-Ising comparison to \(C_K[L^2/g+m_I^+(L-K-1)]\) and supplies smaller full-field/entire-source windows, without truncating the action or imposing bounded physical exterior amplitudes.

**Sixteenth-batch continuation.** [PTC](parameter-tube-completion.md), PTC1–PTC22, extends the exact radial comparison to spatial hardness and alphabet variation and to explicitly mistuned couplings. The radial cost remains \(\sum_{x\in D}g_x^{-1}\), while the thermal cost uses the critical-Ising covariance quadratic form; localized oscillation control needed to improve the radial cost, and all-state control for unbounded combined site alphabets, remain unpaid.

**Fifteenth-batch continuation.** [SCB](source-weighted-completion-boundary.md), SCB1–SCB30, retains the exact radial comparison and pays boundary transport through its weighted plus/minus mean. Its all-state cutoff needs \(m_I^+(L_n-K_n-1)\le\eta_n/(Cn)\) and \(g\ge C\max\{|\Lambda_{L_n}|/\eta_n,n^2/\eta_n^2\}\), giving fixed-\(L^p\) full-field transport, common Gaussian marginal envelopes and entire sources without a small Gaussian norm of the difference. Under the still-unproved boundary power hypothesis, \(g\ge e^{C_\kappa n}\) pays every fixed pure-power entire source; SCH's cheaper law-and-moment band remains distinct.

Date: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch.
Starting main: 72fac8dfd3ce22046613bbb7708529c565556f4f.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations using the explicitly scoped BP, CH and
UCH inputs below; not independent review, formal certification
or a priority claim.

The all-state bridge UCH used an approximate Ising DLR equation
and an exponentially costly finite heatbath Poisson equation.
The present note removes that exponential-volume cost. Exact
integration of the interior radii gives a stronger static
comparison:
\[
 \|\nu_s|_{\Lambda_K}-\mu_I|_{\Lambda_K}\|_{\rm TV}
 \le {C|\Lambda_L|\over g}
       +|\Lambda_K|m_I^+(L-K-1),\qquad L>K+1.
\]
It is uniform over every positive-quadrature order and every
critical Gibbs state of that completion. The original Ising
boundary modulus is retained.

Two details matter. The positive quadrature integrates the
first radial moment exactly, so its mean displacement is
\(O(g^{-1})\), although its fluctuations are \(O(g^{-1/2})\).
Also the exterior physical amplitudes need not be bounded:
they become arbitrary fields on one boundary layer of the
comparison Ising box. Conditioning the spins on that layer
leaves an ordinary critical Ising specification inside it.

The new comparison uses the complete radial integral. No
finite-order truncation of the effective sign action, completion
FK monotonicity, critical mixing estimate or new critical
boundary-decay theorem is inserted.

The original law-and-all-fixed-moment target also admits a
cheaper separate band than the strong Gaussian/entire-source
comparison. Its unconditional cutoff is specified through the
same Ising boundary modulus. Under an explicitly hypothetical
power bound for that modulus, hardness
\(g(R)\ge e^{C(\log R)^2}\) suffices simultaneously for every
fixed target amplitude, exponent and moment order.

## 1. Models and the already paid radial inputs

Use the positive Gaussian radial quadrature \(Q_{g,N}\) of UCH1,
its symmetrized physical prior, and
\(\beta_{g,N}=\beta_c^{[N]}(g)\). Let
\(\mathcal G_{g,N}^{\rm c}\) be all Gibbs states at that
coupling, without translation or spin-flip assumptions.
Write \(r_x=|\phi_x|\), \(s_x=\operatorname{sign}\phi_x\)
and \(u_x=r_x-1\).

For sufficiently large \(g\), the retained BP/CH/UCH estimates
are
\[
 \begin{gathered}
 |\beta_{g,N}-\beta_I|\le C/g,\qquad
 0<\beta_{g,N}\le \beta_+,\\
 Q_{g,N}u=O(g^{-1}),\qquad
 Q_{g,N}e^{g u^2/2}\le C,\\
 \sup_{\nu\in\mathcal G_{g,N}^{\rm c},\,x}
       E_\nu e^{c g u_x^2}\le C,\qquad
 \sup_{\nu,x}E_\nu|\phi_x|^4\le C .
 \end{gathered}
 \tag{SCH1}
\]
Constants are independent of \(N\), the state and the site.
The first-moment statement uses
\(Q_{g,N}r=\rho_g r=1+O(g^{-1})\), including \(N=1\).
It is stronger than an absolute first-moment error.

The designated actual continuous critical free state is
included by \(N=\infty\), \(Q_{g,\infty}=\rho_g\).
This notation does not enlarge the claim to arbitrary
untempered continuous Gibbs states.

Every use of independence below concerns an exact product
of the single-site prior inside a finite DLR integral.
The radii in the interacting Gibbs state are not independent.

## 2. A uniform one-site exponential estimate at arbitrary linear field

Let \(Q=Q_{g,N}\), \(u=r-1\), and \(\bar u=Qu\).
The first two prior estimates in SCH1 imply
\[
 Q e^{t(u-\bar u)}\le e^{C t^2/g},
                    \qquad t\in\mathbb R .
 \tag{SCH2}
\]
For completeness, use an independent \(u'\). Jensen gives
\(Qe^{t(u-Qu)}\le E e^{t(u-u')}\).
The difference is symmetric and has
\(E|u-u'|^{2j}\le j!(C/g)^j\).
Expand its hyperbolic cosine and use
\((2j)!\ge(j!)^2\). Summing bounds the series by
\(e^{Ct^2/g}\). This is a consequence of the given Gaussian
tail, not a log-concavity premise for the finite quadrature.

Fix \(v_0<\infty\). After enlarging the lower threshold for
\(g\), uniformly for every \(a\in\mathbb R\) and
\(|v|\le v_0\),
\[
 \boxed{
 \left|\log Qe^{a u+v u^2}\right|
                  \le {C_{v_0}\over g}(1+a^2).}
 \tag{SCH3}
\]
The bound is uniform even when \(a\) is an exterior-field
value with no pointwise bound.

Here is the proof. The Gaussian tail gives
\(\log Qe^{2v_0u^2}\le C v_0/g\) once \(g\) is sufficiently
large relative to \(v_0\). One can integrate the tail:
\(Qe^{tu^2}=1+t\int_0^\infty e^{tq}Q(u^2>q)\,dq\).
Cauchy--Schwarz and SCH2 therefore give
\[
 \log Qe^{a u+v u^2}
 \le a\bar u+{Ca^2\over g}+{C_{v_0}\over g}.
\]
In the opposite direction, Jensen gives
\[
 \log Qe^{a u+v u^2}
       \ge a\bar u+vQu^2
       \ge -{C\over g}(|a|+v_0).
\]
Use \(|\bar u|\le C/g\), \(Qu^2\le C/g\), and
\(|a|\le(1+a^2)/2\).

This estimate retains all radial moments through an
exponential envelope. It is not an asymptotic expansion
that discards a remainder at fixed \(g\).

## 3. Integrate the interior radii before comparing the signs

Let \(D=\Lambda_L=\{x:|x|_\infty\le L\}\) and fix an arbitrary
exterior physical configuration \(\psi=\phi_{D^c}\).
There are finitely many relevant exterior coordinates.
Set \(\beta=\beta_{g,N}\) and
\[
 h_x=\beta\sum_{\substack{y\sim x\\y\notin D}}\psi_y,
                           \qquad x\in D.
 \tag{SCH4}
\]
The field \(h\) is supported on the outermost layer
\(S_L=D\setminus\Lambda_{L-1}\), and can be arbitrarily
large or have arbitrary signs.

The finite physical DLR kernel has sign marginal proportional
to
\[
 \int \exp\left\{
   \beta\sum_{\{x,y\}\subset D}r_xr_y s_xs_y
            +\sum_{x\in D}h_xr_xs_x\right\}
                       \prod_{x\in D}Q(dr_x).
\]
Thus, putting \(r=1+u\), its exact sign weight is
\[
 \begin{split}
 &\exp\left\{\beta\sum_{\{x,y\}\subset D}s_xs_y
                         +\sum_{x\in D}h_xs_x\right\}
                       \mathcal R_D(s;h),\\
 &\mathcal R_D(s;h)=
 Q^{\otimes D}\exp\left\{
      \sum_{x\in D}a_x(s,h)u_x
       +\beta\sum_{\{x,y\}\subset D}u_xu_y s_xs_y\right\},\\
 &a_x(s,h)=\beta\sum_{\substack{y\sim x\\y\in D}}s_xs_y
                                      +h_xs_x .
 \end{split}
 \tag{SCH5}
\]
All edge sums count each unoriented edge once. In particular
\[
 |a_x(s,h)|\le6\beta_++|h_x|,
 \qquad
 \left|\beta\sum_{\{x,y\}\subset D}u_xu_y s_xs_y\right|
                \le3\beta_+\sum_{x\in D}u_x^2 .
 \tag{SCH6}
\]
The upper and lower bounds factor under the product prior:
\[
 \prod_xQe^{a_xu-3\beta_+u^2}
       \le\mathcal R_D(s;h)
       \le\prod_xQe^{a_xu+3\beta_+u^2}.
\]
Apply SCH3 with \(v_0=3\beta_+\) to obtain the complete
log-action estimate
\[
 \boxed{
 \sup_s|\log\mathcal R_D(s;h)|
        \le {C\over g}
               \left(|D|+\sum_{x\in D}h_x^2\right).}
 \tag{SCH7}
\]

Let \(\pi_{I,D}^{h}\) denote Ising in \(D\), with internal
coupling \(\beta_I\), free graph boundary, and external
field \(h\) as above. This reference law has exactly the
same field \(h\), not a field with the exterior radii
silently replaced by one. The completion's conditional
sign law has density proportional to \(e^{V_D(s;h)}\)
relative to \(\pi_{I,D}^{h}\), where
\[
 \begin{split}
 V_D(s;h)
  &=(\beta-\beta_I)\sum_{\{x,y\}\subset D}s_xs_y
                                      +\log\mathcal R_D(s;h),\\
 \sup_s|V_D(s;h)|
  &\le A_D(h):={C\over g}
                   \left(|D|+\sum_{x\in D}h_x^2\right).
 \end{split}
 \tag{SCH8}
\]
The thermal displacement costs \(O(|D|/g)\) by SCH1.
The interaction remainder in SCH7 is exact.

### 3.1 A bounded log-weight oscillation gives a linear TV cost

For a finite law \(\pi\), let
\(\pi_t=e^{tV}\pi/\pi(e^{tV})\), \(0\le t\le1\).
For an event \(E\),
\[
 \left|\frac d{dt}\pi_t(E)\right|
      =|\operatorname{Cov}_{\pi_t}(\mathbf1_E,V)|
      \le \frac14\operatorname{osc}V.
\]
Indeed the two conditional means of \(V\), inside and
outside \(E\), differ by at most \(\operatorname{osc}V\),
while \(\pi_t(E)(1-\pi_t(E))\le1/4\). Consequently
\[
 \|\pi_1-\pi_0\|_{\rm TV}
       \le \min\{1,\operatorname{osc}V/4\}.
 \tag{SCH9}
\]
This avoids bounding the density by \(e^{2\|V\|_\infty}\).

Write \(\gamma_{g,N,D}^{\psi,s}\) for the exact conditional
sign law from the physical DLR kernel. SCH8--SCH9 give
\[
 \boxed{
 \|\gamma_{g,N,D}^{\psi,s}-\pi_{I,D}^{h(\psi)}\|_{\rm TV}
              \le\min\{1,A_D(h(\psi))/2\}.}
 \tag{SCH10}
\]
The harmless constant in \(A_D\) can be enlarged below.

There is also a finite symmetric relative-entropy bound.
Since
\[
 D(\pi_1\Vert\pi_0)+D(\pi_0\Vert\pi_1)
       =\int_0^1\operatorname{Var}_{\pi_t}V\,dt
       \le\frac14(\operatorname{osc}V)^2,
\]
the two conditional laws in SCH10 have symmetric
relative entropy at most \(A_D(h)^2\). This is a
conditional kernel comparison with the field \(h\) fixed.

### 3.2 Average the boundary fields only after the deterministic comparison

Let \(\nu\in\mathcal G_{g,N}^{\rm c}\).
The field in SCH4 satisfies
\[
 E_\nu\sum_{x\in D}h_x^2\le C|\partial_{\rm in}D|,
 \qquad
 E_\nu\left(|D|+\sum_{x\in D}h_x^2\right)^2
                                             \le C|D|^2.
 \tag{SCH11}
\]
The first bound uses the uniform second moments in SCH1
and the bounded number of neighbors. The second follows
from the uniform fourth moments and
\((\sum_{j=1}^m b_j)^2\le m\sum_j b_j^2\).
No moment factorization is used.

Define the mixture
\[
 \bar\pi_D^\nu
       =\int\pi_{I,D}^{h(\psi)}\,\nu(d\psi_{D^c}).
\]
Disintegrating the physical DLR equation and applying SCH10
gives
\[
 \boxed{
 \|\nu_s|_D-\bar\pi_D^\nu\|_{\rm TV}
                           \le {C|D|\over g}.}
 \tag{SCH12}
\]
The right side may be capped at one. This is uniform
over all orders and all critical states.

For clarity, one can retain the exterior record as an
extra coordinate in this comparison: its marginal is
\(\nu|_{D^c}\) in both laws, and only the conditional
interior sign kernel is replaced. The averaged symmetric
relative entropy of these two augmented laws is bounded by
\[
 {C|D|^2\over g^2}.
 \tag{SCH13}
\]
Projection gives the same upper bound for the two interior
sign mixtures. This statement does not compare the full
completion law with an infinite Ising law in relative
entropy.

## 4. The arbitrary boundary fields cost only one lattice layer

Put \(D^-=\Lambda_{L-1}\).
Since \(h\) is supported on \(S_L=D\setminus D^-\),
conditioning \(\pi_{I,D}^h\) on the signs \(\zeta\) on
that layer leaves
\[
 \mathcal L_{\pi_{I,D}^{h}}(s_{D^-}\mid s_{S_L}=\zeta)
                          =\pi_{I,D^-}^{\zeta}.
 \tag{SCH14}
\]
The right side is ordinary critical Ising with the usual
unit sign boundary. Neither the size nor the signs of
\(h\) enter its specification.

Let
\[
 m_I^+(r)=E_{\Lambda_r,\beta_I}^{+}\sigma_0 .
\]
The original critical Ising uniqueness input in CH implies
\(m_I^+(r)\downarrow0\). No power rate is assumed.

The usual attractive grand coupling sandwiches
\(\pi_{I,D^-}^{\zeta}\) and the restriction of \(\mu_I\)
between the finite plus and minus states. At a site
\(x\in\Lambda_K\), its disagreement probability is at most
\[
 E_{\pi_{I,D^-}^{+}}\sigma_x
                      \le m_I^+(L-K-1).
 \tag{SCH15}
\]
To see that one coupling works at all these sites,
couple the finite heatbath chains for all fixed sign
boundaries with the same clocks and uniforms, also
sampling the boundary induced by \(\mu_I\). Order is
preserved and a stationary coupling exists on this
finite space. Its plus/minus marginals give the
displayed sitewise disagreement bound. This uses no
mixing-time estimate. A finite probability kernel can
be chosen measurably as a function of the boundary data.

Condition first on the outer layer in SCH14, use this
coupling, and then average its boundary distribution.
A union bound, followed by SCH12, proves
\[
 \boxed{
 \|\nu_s|_{\Lambda_K}-\mu_I|_{\Lambda_K}\|_{\rm TV}
 \le {C|\Lambda_L|\over g}
          +|\Lambda_K|m_I^+(L-K-1),\qquad L>K+1.}
 \tag{SCH16}
\]
This improves both the volume dependence and the power
of hardness in UCH12. The all-state and all-order
quantifiers are unchanged.

### 4.1 A common sitewise coupling pays weighted exponential transport

There is a useful stronger coupling statement behind
SCH16. For each exterior record, maximally couple its
completion sign kernel with \(\pi_{I,D}^{h}\). Glue this
to the boundary-layer coupling above, and then average.
Recover the completion radii by their actual conditional
law. Extend the resulting finite coupling to the complete
two configurations by regular conditional distributions.

The resulting marginals are exactly \(\nu\) and \(\mu_I\).
For every \(x\in\Lambda_K\), simultaneously,
\[
 \mathbb P(s_x\ne\sigma_x)\le b_{K,L,g},
 \qquad
 b_{K,L,g}:=
 \min\left\{1,{C|\Lambda_L|\over g}
                          +m_I^+(L-K-1)\right\}.
 \tag{SCH17}
\]
Only the final union bound in SCH16 multiplies the
boundary error by \(|\Lambda_K|\).

For deterministic scalar or Hilbert coefficients \(h_x\)
supported in \(\Lambda_K\), put
\(A(h)=\sum_x\|h_x\|\). The same complete-configuration
coupling gives
\[
 \boxed{\begin{split}
 \left\|\left\|\sum_xh_x(\phi_x-\sigma_x)\right\|\right\|_{\psi_2}
 &\le C A(h)\left[
       g^{-1/2}
          +{1\over\sqrt{\log(1+1/b_{K,L,g})}}\right],\\
 \left\|\sum_xh_x(\phi_x-\sigma_x)\right\|_{L^p}
 &\le C A(h)\left[\sqrt p\,g^{-1/2}
                                +b_{K,L,g}^{1/p}\right],
                                      \qquad p\ge1 .
 \end{split}}
 \tag{SCH18}
\]
The second term is zero when \(b=0\).
For the proof, write
\(\phi_x-\sigma_x=s_xu_x+(s_x-\sigma_x)\).
UCH3 bounds the first term's \(\psi_2\) norm by
\(C/\sqrt g\). A Bernoulli event of probability \(q\)
has
\[
 \|2\mathbf1_E\|_{\psi_2}
         ={2\over\sqrt{\log(1+1/q)}},\qquad
 \|2\mathbf1_E\|_p=2q^{1/p}.
\]
Apply the triangle inequality to each weighted site
error. No independence is required.

This improves UCH14's local transport budget: the
boundary probability inside the logarithm has no extra
factor \(|\Lambda_K|\). The outer coefficient \(A(h)\)
remains, as it must for this absolute weighted estimate.

In particular the arbitrary-state sign means satisfy
\[
 |E_\nu s_x|\le2b_{K,L,g},\qquad
 |E_\nu\phi_x|\le Cg^{-1/2}+2b_{K,L,g},
                        \qquad x\in\Lambda_K .
 \tag{SCH19}
\]
This is a quantitative bound on possible critical-state
asymmetry as \(g\) grows. It does not assert uniqueness
of each finite-alphabet critical model.

### 4.2 Polynomial buffers are now available without a mixing hypothesis

For fixed \(K\), take \(L=\lfloor g^\theta\rfloor\),
\(0<\theta<1/3\), once \(L>K+1\). SCH16 gives
\[
 \|\nu_s|_{\Lambda_K}-\mu_I|_{\Lambda_K}\|_{\rm TV}
 \le C g^{3\theta-1}
             +|\Lambda_K|m_I^+(\lfloor g^\theta\rfloor-K-1).
 \tag{SCH20}
\]
For example \(\theta=1/6\) gives an explicit \(g^{-1/2}\)
bulk cost and a boundary buffer of order \(g^{1/6}\).
UCH's Poisson estimate only permitted a logarithmic
buffer in the corresponding unconditional formula.

If, as a separate hypothesis, one had
\(m_I^+(r)\le C_\kappa(1+r)^{-\kappa}\), then choosing
\(\theta=1/(3+\kappa)\) yields for fixed \(K\)
\[
 \sup_{N,\nu}
 \|\nu_s|_{\Lambda_K}-\mu_I|_{\Lambda_K}\|_{\rm TV}
              \le C_{K,\kappa}g^{-\kappa/(3+\kappa)} .
 \tag{SCH21}
\]
This is a conditional implication. The present work
does not establish its boundary-decay premise.

## 5. An improved all-state field cutoff

Use UCH15's common original-Ising normalizer
\[
 v_{I,a}=E_{\mu_I}\left(\sum_xf_0(ax)\sigma_x\right)^2,
 \qquad
 \Psi_{\nu,a}(f)=v_{I,a}^{-1/2}\sum_xf(ax)\phi_x ,
 \qquad
 \Psi_{I,a}(f)=v_{I,a}^{-1/2}\sum_xf(ax)\sigma_x .
 \tag{SCH22}
\]
Here \(f_0\ge0\) is smooth, compactly supported and at
least one on \([-2,2]^3\). Retain GT's \(H_{-s}\),
\(P(f)\) and \(S_4(f)\) conventions.

Let \(0<\eta_n\le1\), \(\eta_n\to0\). Define
\[
 \begin{gathered}
 V_{I,n}=E_{\mu_I}\left(\sum_{x\in\Lambda_n}\sigma_x\right)^2,
 \qquad R_n=\eta_n^{-1},\quad K_n=\lceil4nR_n\rceil,\\
 M_n=|\Lambda_{K_n}|,\qquad
 d_n=\eta_n\sqrt{V_{I,n}},\qquad
 \delta_n=\exp[-64M_n^2/d_n^2].
 \end{gathered}
 \tag{SCH23}
\]
Choose an integer \(L_n>K_n+1\) such that
\[
 m_I^+(L_n-K_n-1)\le\delta_n/2.
\]
Then choose
\[
 \boxed{
 \widetilde G_n\ge
 \max\left\{
   g_0,n,\ {2C|\Lambda_{L_n}|\over\delta_n},
                   \left({4CM_n\over d_n}\right)^2
      \right\},
 \qquad G_n=\max_{2\le j\le n}\widetilde G_j .}
 \tag{SCH24}
\]
The constants include those in SCH17--SCH18.

For every \(g\ge G_n\), the coupling in SCH18 has
local \(\ell^1(\Lambda_{K_n})\) error of \(\psi_2\) norm
at most \(d_n/2\): its radial term is at most \(d_n/4\),
and
\(2M_n/\sqrt{\log(1+1/\delta_n)}\le d_n/4\).
Only the inverse of the original Ising boundary function
is noneffective in the construction.

This replaces UCH19's
\(|\Lambda_{L_n}|e^{C|\Lambda_{L_n}|}/\sqrt g\)
condition by the linear condition
\(|\Lambda_{L_n}|/g\le C\delta_n\).
The boundary selection also no longer pays an extra
factor \(M_n\).

For every real \(0<a\le1/2\), put \(n=\lceil1/a\rceil\).
Uniformly in \(g\ge G_n\), every \(N\ge1\), and every
critical completion state, the complete configurations
can be coupled so that
\[
 \boxed{
 \|\Psi_{\nu,a}(f)-\Psi_{I,a}(f)\|_{\psi_2}
                  \le C\eta_n S_4(f),\qquad
 \left\|\|\Psi_{\nu,a}-\Psi_{I,a}\|_{-5}\right\|_{\psi_2}
                  \le C\eta_n .}
 \tag{SCH25}
\]
The actual continuous critical free law is included.

The passage from the local bound to SCH25 is exactly
the parameter-free argument of UCH Section 5.2, whose
hypotheses are now supplied by SCH24. To make the
normalization and tail costs explicit:

- Positivity and the plateau of \(f_0\) give
  \(v_{I,a}\ge V_{I,n}\), since \(an\le2\).
- Ising GHS gives a common Gaussian envelope for every
  source of coefficients bounded by one in \(\Lambda_n\),
  normalized by \(\sqrt{V_{I,n}}\). The local coupling
  adds at most \(d_n/\sqrt{V_{I,n}}\le1\).
- Every translate of an arbitrary completion state is
  still in the same state class. The resulting marginal
  cube envelope is therefore uniform at all positions.
- Split a Schwartz source at physical radius \(R_n\).
  The central coupling costs \(C\eta_n\|f\|_\infty\);
  the two tails cost \(CP((1-\zeta(\cdot/R_n))f)
  \le C\eta_nS_4(f)\).
- GT19's \(S_4(e_\gamma)\le C(1+|\gamma|)^3\) and the
  \(O((1+|\gamma|)^2)\) Hermite multiplicity give the
  displayed \(H_{-5}\) bound and marginal Gaussian
  \(H_{-19/4}\) tails.

In particular
\[
 \begin{gathered}
 \|\Psi_{\nu,a}(f)\|_{\psi_2}
       +\|\Psi_{I,a}(f)\|_{\psi_2}\le CP(f),\\
 E e^{\|\Psi_{\nu,a}\|_{-19/4}^2/A^2}
       +E e^{\|\Psi_{I,a}\|_{-19/4}^2/A^2}\le4 .
 \end{gathered}
 \tag{SCH26}
\]
No completion GHS theorem was needed.

## 6. What transfers under the improved cutoff

All conclusions UCH21--UCH29 now hold with the smaller
sufficient cutoff SCH24. These are consequences of
SCH25--SCH26; their unchanged parameter-free transport
arguments are not independently re-audited.

For the reference bump, with
\(M_{\nu,a}=\sum_x f_0(ax)\phi_x\),
\[
 {E_\nu M_{\nu,a}\over\sqrt{v_{I,a}}}=O(\eta_n),
 \quad
 {E_\nu M_{\nu,a}^2\over v_{I,a}}=1+O(\eta_n),
 \quad
 {\operatorname{Var}_\nu M_{\nu,a}\over v_{I,a}}
                                      =1+O(\eta_n).
 \tag{SCH27}
\]
Thus own second-moment or centered-variance normalization
and full centering preserve the field accuracy.
The source envelopes also imply uniform \(O(\eta_n)\)
errors for entire generating functions on bounded
complex Schwartz sets and every fixed source derivative.

For real source actions
\(U(Y)=t\cdot Y+\frac12Y^\mathsf T K Y\) within UCH23's
strict common Gaussian margin, the actual tilted
full-field comparison is
\[
 W_p^{H_{-5}}\left(
   \mathcal L(\Psi_{\nu,a})^U,\mathcal L(\Psi_{I,a})^U
             \right)\le C_{p,U}\eta_n^{1/p}.
 \tag{SCH28}
\]
Tilted mixed moments and \(W_1\) have error \(O(\eta_n)\).
Unrestricted positive quadratic or quartic tilts are
not included.

Choosing \(\eta_n=e^{-n}\) makes this one improved
hardness band independent of a proposed fixed amplitude
\(c>0\) and exponent \(1/2<\Delta<1\). Since
\(v_{I,a}\le Ca^{-5}\),
\[
 \left\|\left\|
   ca^{3-\Delta}\sum_x(\phi_x-\sigma_x)\delta_{ax}
              \right\|_{-5}\right\|_{\psi_2}
       \le C_c a^{1/2-\Delta}e^{-\lceil1/a\rceil}.
 \tag{SCH29}
\]
The entire-source difference is at most
\(C d_a e^{-n}e^{C d_a^2}\), with
\(d_a\le C_c a^{1/2-\Delta}\), and tends to zero because
\(2\Delta-1<1\). All fixed mixed moments agree
asymptotically, without assuming bounded target variance.
This transfers a possible limit and its moments; it
does not construct a limiting field or choose \(c,\Delta\).

Combining with GT's independently selected alphabet
cutoff still gives the alternative
\[
 N\ge N_n\quad\hbox{or}\quad g\ge G_n,
 \tag{SCH30}
\]
now with \(G_n\) from SCH24. Both branches compare a
completion with the actual critical model at the same
hardness. The actual-quartic HH condition \(a^2g\to\infty\)
is not thereby assigned to every completion state.

## 7. A transparent conditional boundary-rate implication

The improved cutoff exposes what a quantitative
original-Ising boundary estimate would buy.

Suppose separately that
\[
 m_I^+(r)\le C_\kappa(1+r)^{-\kappa}
                            \quad\hbox{for some }\kappa>0.
 \tag{SCH31}
\]
The coarse original-Ising lower susceptibility used in
CIP39 gives \(V_{I,n}\ge c n^4\). Therefore
\[
 {M_n^2\over d_n^2}\le C n^2\eta_n^{-8}.
\]
For SCH24 one may take
\(L_n=K_n+2+\lceil(2C_\kappa/\delta_n)^{1/\kappa}\rceil\).
Its logarithm is at most
\(C_\kappa[\log(K_n+2)+\log(1/\delta_n)+1]\).
The remaining conditions in SCH24 are then all paid by
\[
 \boxed{
 G_n=\left\lceil
  \exp\left\{C_\kappa
          \max_{2\le j\le n}(1+j^2\eta_j^{-8})\right\}
                  \right\rceil .}
 \tag{SCH32}
\]
The constant may be enlarged to include the fixed lower
hardness threshold. This is a sufficient choice, not an
optimal threshold.

For example \(\eta_n=n^{-q}\) would permit
\(G_n=\lceil e^{C_{\kappa,q}n^{2+8q}}\rceil\).
For the single fixed-power band \(\eta_n=e^{-n}\),
one obtains \(G_n=\lceil e^{C_\kappa n^2e^{8n}}\rceil\).
These are explicit consequences of the displayed
hypothesis; SCH31 is not proved here.

The absence of an exponential *volume* factor is a real
improvement even without SCH31: arbitrary polynomial
buffers in \(g\) with exponent less than \(1/3\) are
available in SCH20. However, the strong \(\psi_2\)
full-field criterion still asks for very small mismatch
probability, and the original critical boundary modulus
still has to be paid.

## 8. A cheaper band for the original law-and-moment target

The original problem asks for a field law and every fixed
mixed moment. It does not require a vanishing \(\psi_2\)
difference or uniform entire functions before tightness
has been established. The sitewise \(L^p\) estimate in
SCH18 gives a much less expensive sufficient band for
exactly these comparisons.

For real \(R=1/a\ge e^2\), put
\[
 \ell_R=\log R,\qquad
 H_R=e^{\ell_R^2},\qquad
 K_R=\lceil4RH_R\rceil,\qquad
 \epsilon_R=e^{-\ell_R^2}.
 \tag{SCH33}
\]
Choose \(L_R>K_R+1\) with
\[
 m_I^+(L_R-K_R-1)\le\epsilon_R/2,
\]
and require
\[
 \boxed{
 g\ge\mathcal G(R):=
 \max\left\{
   g_0,\ e^{2\ell_R^2},\
               {2C|\Lambda_{L_R}|\over\epsilon_R}
       \right\}.}
 \tag{SCH34}
\]
One can choose \(L_R\), and hence \(\mathcal G(R)\),
nondecreasing. The selection uses only the original
Ising boundary function. It is independent of a proposed
fixed \(c>0\), \(1/2<\Delta<1\), of the moment order,
the completion alphabet and the critical state.

Define the fixed-power fields
\[
 \Phi_{\nu,R}=cR^{\Delta-3}\sum_x\phi_x\delta_{x/R},
 \qquad
 \Phi_{I,R}=cR^{\Delta-3}\sum_x\sigma_x\delta_{x/R}.
\]
Under SCH34, one coupling of the complete configurations
satisfies, for every fixed \(p\ge1\),
\[
 \boxed{
 \|\Phi_{\nu,R}-\Phi_{I,R}\|_{L^p(H_{-5})}
 \le C_{p,c}R^\Delta
       \exp\left[-{\ell_R^2\over\max(p,2)}\right].}
 \tag{SCH35}
\]
The right side tends to zero faster than every inverse
power of \(R\). Constants may depend on the fixed
conventions, and the bounded-source version also on the
corresponding Schwartz seminorms. The comparison holds
for every real \(R\), not only an integer subsequence.

### 8.1 Core and tails without a prior target-variance premise

Use the coupling in SCH17 for \(K_R,L_R\). Its site
mismatch probability is at most \(\epsilon_R\).
Choose a smooth physical cutoff \(\zeta(\cdot/H_R)\),
equal to one on the cube of radius \(H_R\) and supported
on twice that cube.

For the central source, the absolute coefficient sum is
\[
 cR^{\Delta-3}\sum_x
       |f(x/R)\zeta(x/(RH_R))|
                 \le CcR^\Delta P(f).
\]
SCH18 therefore gives central \(L^p\) error at most
\[
 C_{p,c}R^\Delta
        [g^{-1/2}+\epsilon_R^{1/p}]P(f).
\]
Notice that the absolute sum is bounded by the complete
Schwartz source sum. It does not grow with the very
large chosen support \(K_R\).

The tails do not require a coupling estimate. The
uniform one-site moments in SCH1 give, separately
for each marginal,
\[
 \left\|
  cR^{\Delta-3}\sum_x
    f(x/R)[1-\zeta(x/(RH_R))]\phi_x
                    \right\|_p
       \le C_{p,c}R^\Delta H_R^{-1}S_4(f);
\]
the Ising tail has the same bound. This is the
\(P((1-\zeta(\cdot/H_R))f)\le CH_R^{-1}S_4(f)\)
estimate used in UCH, now without variance normalization.

By SCH33--SCH34,
\(g^{-1/2},H_R^{-1}\le e^{-\ell_R^2}\).
For \(p\ge2\), sum the source estimate in the Hermite
norm:
\[
 \left\|\|T\|_{-5}\right\|_p
 \le
 \left[
   \sum_\gamma(1+|\gamma|)^{-10}
                     \|T(e_\gamma)\|_p^2
 \right]^{1/2}.
\]
The sum of \(S_4(e_\gamma)^2\) with these weights is
finite by GT19. For \(1\le p<2\), use the \(p=2\)
bound. This proves SCH35.

The same elementary absolute-source estimate gives
the marginal, potentially growing, bounds
\[
 \|\Phi_{\nu,R}\|_{L^p(H_{-5})}
       +\|\Phi_{I,R}\|_{L^p(H_{-5})}
                       \le C_{p,c}R^\Delta .
 \tag{SCH36}
\]
No boundedness of the target variance is assumed or
deduced from this display.

### 8.2 All fixed moments and laws use the same band

For fixed real Schwartz tests \(f_1,\ldots,f_k\),
telescope the product and apply Holder using SCH35
in source form and SCH36. This yields
\[
 \boxed{
 \left|E_\nu\prod_{i=1}^k\Phi_{\nu,R}(f_i)
       -E_{\mu_I}\prod_{i=1}^k\Phi_{I,R}(f_i)\right|
 \le C_{k,c,\mathbf f}R^{k\Delta}
       \exp\left[-{\ell_R^2\over\max(k,2)}\right]
          \longrightarrow0 .}
 \tag{SCH37}
\]
The same \(\mathcal G(R)\) works for every fixed \(k\).
It was not selected after the moment order was known.

Since the field difference tends to zero in probability
in \(H_{-5}\), it also does so in tempered distributions.
Any full or subsequential field-law limit of either
family transfers to the other; SCH37 transfers its
mixed-moment convergence. Equivalently their bounded
Lipschitz distance for the truncated \(H_{-5}\) metric
tends to zero, without a premise that either field
family is already tight.

If the separate boundary hypothesis SCH31 holds,
choose explicitly
\[
 L_R=K_R+2+
          \left\lceil(2C_\kappa/\epsilon_R)^{1/\kappa}\right\rceil .
\]
Its logarithm is bounded by
\(\max(1,\kappa^{-1})\ell_R^2+O_\kappa(\ell_R+1)\).
Thus the single condition
\[
 \boxed{
 g(R)\ge \exp[C_\kappa(\log R)^2]
       \quad\hbox{for all sufficiently large real }R}
 \tag{SCH38}
\]
is sufficient for SCH35--SCH37, uniformly over all
orders and critical states. The constant can be chosen
without knowing the fixed \(c,\Delta,k\).
This is a conditional quasipolynomial hardening band.
The unconditional version is the explicit inverse-boundary
schedule SCH33--SCH34.

This weaker band is tailored to the original law and
all-fixed-moment target. The \(\psi_2\) error, entire
fixed-power source agreement and admissible tilted-law
statements in Sections 5--6 are not assigned to it.
Rare mismatch events can be harmless for every fixed
polynomial moment while remaining costly for an
exponential source. The stronger cutoff remains available
when those stronger conclusions are needed.

## 9. Scope and the remaining problem

The new result is a complete static conditional-kernel
comparison with averaged cost \(C|D|/g\), a one-layer
reduction of arbitrary physical boundary fields, and
the improved all-order, all-state local and full-field
hardening interface.

There is no infinite sum of an effective sign action
in this proof. There is no dynamical inverse, no
assumption of an attractive completion sign law and
no estimate after imposing a bounded exterior-radii
event. All generated interactions are retained inside
the exact radial integral SCH5.

The original critical Ising boundary modulus remains
unquantified by this note. Efficient fixed prescribed
hardening windows for every completion state, fixed
hardness cross-prior universality, the homogeneous
infrared scale construction and the original
non-Gaussian conformal-limit proposition remain open.

### Sources and read scope

- [UCH](uniform-completion-hardening.md), UCH1--UCH5:
  the exact completion family, uniform critical bracket,
  prior centered moments and all-state radial Gaussian
  bound. The relevant beginning was read directly.
  UCH Section 3.2 and Sections 4--10 were read for the
  Ising boundary interface and complete field/tilt
  transfer being improved. The old Poisson argument
  is not independently re-audited.
- [CH](completion-compactified-hardness.md), CH24--CH29:
  the all-state joint quartic bound and arbitrary-state
  critical Ising uniqueness passage. Those sections
  were read directly; their unchanged proofs are adopted.
- [GT](global-completion-transport.md), its field statement
  and the parameter-free Hermite/source/tilt operations
  as used in UCH: the normalization convention and
  field statement were read directly. The already
  adopted UCH implementation is reused.
- [CIP](compactified-current-projection.md), Section 9.2
  around CIP39: the coarse \(V_{I,n}\ge cn^4\) input,
  used only for the conditional explicit display SCH32.
- SCH2--SCH21 gives the new static derivation. No
  external mixing or new boundary-magnetization theorem
  is used.

