# A whole-field source barrier for complete local actions

Date: 2026-10-28 (America/Los_Angeles). Session-5 forward exploration
from `main@cc76a93ecf8eb9eecfefd60f5b6348d2a19e5200`.
The complete unit entry and current state were reread. These are
author derivations, with no independent review or claim that the
original conformal-limit problem has been solved.

## 1. Purpose and exact change of object

The companion [source-adapted action note](source-adapted-action-localization.md)
introduces a smooth penalty for a fixed finite family of physical
probes. This note gives a radial Hilbert-space version. A single
penalty controls every magnetic source in a fixed ball of a positive
Hermite space, and hence all fixed finite Schwartz-source families.
Its cost depends on the actual field's exponential-square budget,
not the microscopic worst-case magnetization.

The underlying complete CA Gibbs interaction is changed. The new
interaction has one additional term supported on the prescribed
finite observation window. It is not translation invariant, and its
support grows with that window. The term is unbounded below, with a
bounded force, and improves confinement. This construction does not
prove the same source bound for the unmodified CA action or produce
a compact, translation-invariant critical action class.

The source operation on the new output law is GT's positive source
surrogate. A positive latent-spin deconvolution of that law is not
asserted. The comparison with the original physical source is made
in the full Gaussian-corrected source metric.

## 2. A finite-dimensional observation in a Hilbert space

Let `H` be a real separable Hilbert space, `J:R^N -> H` a finite-rank
linear map, and

\[
 Y=X+Z_T,\qquad Z_T\sim N(0,T),\qquad T\succ0,
 \qquad P=\mathcal L(Y),\qquad E X=0.
 \tag{HB1}
\]

The Gaussian is independent of the latent vector. Let `Q` be another
positive output law. In the application, it is a finite marginal of
any translation-invariant CA Gibbs state. Put

\[
 r(y)=\|Jy\|_{\mathcal H},\quad
 S=JTJ^*,\quad k_T=\operatorname{Tr}S,
 \quad\delta=H(P,Q),\quad d=\|P-Q\|_{\rm TV}\le\delta,
 \tag{HB2}
\]

with `H^2(P,Q)=integral(sqrt(p)-sqrt(q))^2`. Identify the Hilbert
dual with `H`. For `f in H`, the observation source vector is
`h=J^*f`, and define

\[
 \begin{split}
 w_f(y)&=\exp\{\langle f,Jy\rangle
                    -\tfrac12\langle f,Sf\rangle\},\\
 G_P(f)&=E_Pw_f=E e^{\langle f,JX\rangle}\ge1,\\
 \mathcal H_f^2(P,Q)
       &=\int w_f(y)(\sqrt p-\sqrt q)^2\,dy.
 \end{split}
 \tag{HB3}
\]

The last inequality uses centering and Jensen. The physical source
operation is `C_f^T P=T_(-TJ^*f)(e^(<f,JY>)P/Z_P(f))`. For `P`
this observes the genuinely tilted latent vector with the original
independent noise. For a general `Q` it is the source surrogate.

Assume the one actual-law estimate

\[
 E_P\exp\{r(Y)^2/(8B^2)\}\le C_0,
 \qquad B>0,quad C_0\ge1.
 \tag{HB4}
\]

It implies, for every `u>=0`,

\[
 E_Pe^{u r(Y)}\le C_0e^{2B^2u^2},\qquad
 \sup_{\|f\|\le H}G_P(f)\le G_*:=C_0e^{2B^2H^2}.
 \tag{HB5}
\]

Indeed `ur <= r^2/(8B^2)+2B^2u^2`. No tail assumption on `Q`
appears in HB4.

### Original Ising fields satisfy HB4 uniformly

Take a fixed real Hermite basis `(e_k)`, and define a negative
Hermite norm by
`||F||_(-s)^2=sum_k (1+|k|)^(-2s)|F(e_k)|^2`. For the actual
finite-window block field, FE and NR10--NR15 give Gaussian signed
source bounds for each coordinate:

\[
 E\exp\{u U(e_k)\}\le\exp\{u^2 A_k/2\},\qquad
 A_k\le C(1+\kappa)(1+|k|)^m,
 \tag{HB6}
\]

where `m` is fixed, independent of the physical cutoff, `R`, and
`L<=R`. Choose `s` so that
`B^2=sum_k (1+|k|)^(-2s) A_k` is finite. Gaussian integration gives
`E exp(U(e_k)^2/(8A_k)) <= 2/sqrt(3)`. With
`q_k=(1+|k|)^(-2s)A_k/B^2`, convexity of the exponential gives

\[
 E\exp\{\|U\|_{-s}^2/(8B^2)\}
 \le\sum_k q_k E\exp\{U(e_k)^2/(8A_k)\}
 \le2/\sqrt3.
 \tag{HB7}
\]

Zero `A_k` coordinates vanish and can be omitted. The countable
statement follows by monotone convergence, or by adding the unused
weight to a zero coordinate before taking finite partial sums.
Consequently HB4 has one uniform `B,C_0` whenever the macroscopic
noise coefficient `kappa` stays bounded. This upgrades the inherited
fixed-order Hilbert moment bound to an exponential-square bound for
the actual field. It is not a Gaussian domination assertion for a
Gaussian-conditioned Ising posterior.

The Hilbert index may be increased once to dominate all the fixed
Schwartz seminorms in the field/cutoff bridge below. Every Schwartz
test function then defines a continuous dual source. There is no
claim of uniform control over the union of all unbounded source
balls.

## 3. The radial penalty and its actual-law cost

Fix a source radius `H>=0`, a strictly larger slope `a=H+1`, a
smoothing parameter `eta>0`, and `s_0>=1`. Set

\[
 \begin{split}
 r_\eta(y)&=(r(y)^2+\eta^2)^{1/2},\\
 \lambda&=s_0/(2B),\qquad
 M=\eta+4B^2H+2Bs_0,\\
 \psi(y)&=\lambda^{-1}
             \log(1+e^{\lambda(r_\eta(y)-M)}),\\
 \chi(y)&=e^{-a\psi(y)},\qquad
 Q^\chi(dy)=\chi(y)Q(dy)/z_Q,
 \quad z_Q=E_Q\chi.
 \end{split}
 \tag{HB8}
\]

All functions are positive and smooth, and `0<chi<=1`. Since
`psi >= (r_eta-M)_+`, for every `||f||<=H`,

\[
 w_f(y)\chi(y)\le e^{HM}.
 \tag{HB9}
\]

For the actual law use `1-chi<=a psi` and
`log(1+e^u)<=e^u`. Then `r_eta<=r+eta` and HB5 imply

\[
 \begin{split}
 E_P[w_f(1-\chi)]
 &\le\frac a\lambda e^{-\lambda(M-\eta)}
                         E_Pe^{(H+\lambda)r}\\
 &\le b(s_0):=
 \frac{2aBC_0}{s_0}\exp\{2B^2H^2-s_0^2/2\}.
 \end{split}
 \tag{HB10}
\]

This also bounds `E_P(1-chi)`. The Gaussian correction in `w_f`
only improves this estimate. Since a bounded function in `[0,1]`
has expectation difference at most TV,

\[
 z_Q\ge1-b(s_0)-d.
 \tag{HB11}
\]

The construction pays the full normalization; it does not replace
`Q` by an unnormalized action and ignore its partition function.

## 4. Complete source comparison

Assume `b(s_0)+d<=1/2`. Decompose

\[
 \sqrt p-\sqrt{\chi q/z_Q}
 =(\sqrt p-\sqrt{\chi p})
  +\frac{\sqrt\chi}{\sqrt{z_Q}}(\sqrt p-\sqrt q)
  +(1-z_Q^{-1/2})\sqrt{\chi p}.
 \tag{HB12}
\]

The weighted norm of the first term is at most `sqrt(b)` because
`(1-sqrt(chi))^2<=1-chi`. HB9 bounds the second term, and
`1-z_Q<=b+d` bounds the third. Thus

\[
 \boxed{
 \sup_{\|f\|\le H}\mathcal H_f(P,Q^\chi)
 \le\sqrt b+\sqrt2\,e^{HM/2}\delta
                 +\sqrt{2G_*}\,(b+d).
 }
 \tag{HB13}
\]

This is uniform on the entire Hilbert source ball, not just a
finite source net. There is no `K_L ||h||_1` in the bound.

For example, choose a constant `C_1` depending only on `B,H,C_0`
large enough, and for `0<epsilon<1/4` take

\[
 s_0=\max\{1,\sqrt{2\log(C_1/\epsilon^2)}\},\qquad
 \delta\le c_1\epsilon e^{-HM/2}.
 \tag{HB14}
\]

Choosing `C_1` sufficiently large and `c_1` sufficiently small gives
`b<=epsilon^2/[64(1+G_*)]`, `b+d<=1/2`, and the right side of
HB13 at most `epsilon`. Constants are fixed before `L,R` vary.
The price of uniform source control over zero-source Hellinger is
therefore `exp[O(sqrt(log(1/epsilon)))]` for a fixed source ball.

GT's normalization argument now gives, simultaneously on that ball,

\[
 \begin{split}
 |\sqrt{G_{Q^\chi}(f)}-\sqrt{G_P(f)}|&\le\epsilon,\\
 |\log G_{Q^\chi}(f)-\log G_P(f)|
       &\le2\epsilon/(1-\epsilon),\\
 \|\mathcal C_f^TQ^\chi-\mathcal C_f^TP\|_{\rm TV}
       &\le2\epsilon.
 \end{split}
 \tag{HB15}
\]

All quantities are complete finite-window laws and partition
functions, not entropy or Fisher information divided by volume.

## 5. Unbounded observables and all fixed response orders

The barrier also pays the missing moments of `Q^chi`. For any fixed
`p>=0`, `a-H=1` and HB8 imply

\[
 \sup_y(1+r(y))^p e^{Hr(y)}\chi(y)
       \le C_p(1+M)^p e^{HM}.
 \tag{HB16}
\]

For `r>M`, write `r=M+v` and bound
`(1+M+v)^p e^(-v)`; for `r<=M` the claim is immediate.
Consequently the difference of the corresponding integrals against
`Q` and `P` is at most `2d` times the right side of HB16.
The removed actual-law tail obeys

\[
 E_P[e^{Hr}(1+r)^p(1-\chi)]
 \le \big(E_Pe^{2Hr}(1+r)^{2p}\big)^{1/2}
                   \big(E_P(1-\chi)\big)^{1/2}
 \le C_{p,B,H,C_0}\sqrt b.
 \tag{HB17}
\]

Normalize by HB11. Under HB14,

`d e^(HM)(1+M)^p <= C epsilon e^(HM/2)(1+M)^p -> 0`,

since `M=O(1+sqrt(log(1/epsilon)))`. Therefore all fixed moments
of `r` under `Q^chi`, including their `w_f`-weighted versions, are
bounded uniformly for sufficiently small `epsilon`. Physical
translation changes `Jy` by `Sf`, whose norm is at most `k_T H`.
The same conclusion holds under every natural source surrogate in
HB15 when `k_T` is bounded.

Apply weighted Cauchy--Schwarz to HB13, now using these paid second
moments. Every fixed polynomial of bounded Hilbert probes has
expectation error `O(epsilon)` under the corresponding normalized
source laws. This includes all fixed mixed moments and derivatives
of the corrected source normalizers and their logarithms. Their
Gaussian correction derivatives involve only `S`, which is bounded
when `k_T` is. The source slope margin in `a=H+1` permits the small
extra neighborhoods needed for these derivatives.

This argument first proves moment bounds and then uses Hellinger.
It does not infer unbounded response convergence from TV alone.

## 6. A complete Gibbs interaction and its full force

Suppose `Q` is a global Gibbs state for the complete CA interaction,
and `JY` depends only on its finite window `A`. The global measure
`chi Q/E_Q chi` has the original interaction plus the single term

\[
 \Psi_A(y_A)=\log\chi(y_A)=-a\psi(y_A).
 \tag{HB18}
\]

For each finite conditioning region `Lambda`, its conditional
density is the original Gibbs kernel multiplied by
`chi(y_Lambda eta_(Lambda^c))` and divided by that conditional
integral. This is exactly the DLR kernel with the additional
interaction HB18, including when `Lambda` intersects only part of
`A`. The integral is finite and strictly positive because `chi` is
strictly positive and bounded by one. Thus every original phase
choice produces a valid complete modified Gibbs law.

This added term is not uniformly bounded in output values, so it
does not belong to CA's bounded-interaction norm. Its sign improves
integrability. Its force is bounded, and all contributions of this
single full-window term are included:

\[
 \nabla\Psi_A(y)=
 -a\,\ell(\lambda(r_\eta-M))\frac{J^*Jy}{r_\eta},
 \qquad \ell(u)=\frac{e^u}{1+e^u}.
 \tag{HB19}
\]

In particular,

\[
 \|\nabla\Psi_A\|_2\le a\|J\|_{\rm op},\qquad
 \|T^{1/2}\nabla\Psi_A\|_2^2
       \le a^2 k_T\,\ell(\lambda(r_\eta-M))^2.
 \tag{HB20}
\]

Here the second bound uses
`||JT^(1/2)||_op^2<=Tr(JTJ^*)`. As `ell(u)^2<=e^u`, the same
calculation as HB10 yields

\[
 \sup_{\|f\|\le H} E_P\!left[
       w_f\|T^{1/2}\nabla\Psi_A\|_2^2\right]
 \le a^2 k_T C_0e^{2B^2H^2-s_0^2/2}.
 \tag{HB21}
\]

For clarity about the source shift, the ratio of
`C_f^T(Q^chi)` to `C_f^T Q` is proportional to
`chi(y+TJ^*f)`. Its added source force is consequently
`nabla Psi_A(y+TJ^*f)`, not `nabla Psi_A(y)`. Under the actual
physical source `C_f^T P`, its squared `T`-weighted force has
expectation exactly the left side of HB21 divided by `G_P(f)`.
Since `G_P(f)>=1`, HB21 bounds this genuine translated force.
An untranslated force would require a separate displacement cost.

No unbounded-field cancellation or omitted later factor is used.
The estimate is an actual-law force bound, not a uniform interaction
norm or a contraction theorem for the full critical dynamics.

## 7. Explicit sufficient CA ranges

The zero-source part of QL already gives a sharper Hellinger
comparison than obtaining Hellinger through its final TV bound.
Let `A` fit in a coarse cube of side `a_A`, let `r_0` be a fine
collar radius, and put `ell_A=a_A+2 ceil(r_0/L)`. Combining its
tiling correction, QL9, and QL11 gives

\[
 \delta\le
 \sqrt{\frac{2s(A)}n}
 +\sqrt{\frac{c_*L^2(\ell_A+1)^3}n}
 +\sqrt{2L^3|A|m_+(r_0)},
 \quad c_*=6\log2+18\beta_c.
 \tag{HB22}
\]

Thus, to arrange a prescribed `delta_0`, it suffices to take

\[
 \begin{split}
 m_+(r_0)&\le\delta_0^2/(18L^3|A|),\\
 n&\ge\delta_0^{-2}
       \max\{18s(A),9c_*L^2(\ell_A+1)^3\}.
 \end{split}
 \tag{HB23}
\]

This is a direct use of the already established conditional-KL
bound, not a new review of its proof. It holds for every positive
noise level and every translation-invariant CA phase.

Choose `delta_0` as in HB14. For a fixed Hilbert source ball, the
explicit source-related part of the sufficient action size is

\[
 n\ge C\epsilon^{-2}
       \exp\{O(\sqrt{\log(1/\epsilon)})\}
       \max\{s(A),L^2(\ell_A+1)^3\}.
 \tag{HB24}
\]

The original finite-volume magnetization criterion in HB23 is
still required and may force a very large `r_0`. No polynomial
decay of `m_+`, efficient evaluation of `beta_c`, or range bounded
by the target size is claimed. HB24 removes the separate
exponential cost in microscopic source mass; it does not remove
the critical boundary problem.

## 8. Full-field specialization and exact RG transport

Let `I_R` cover a physical cutoff of radius `A_R`, and take the
same smooth cutoff and actual variance normalization as NR15:

\[
 J_Ry=\frac{s_{L_R}}{s_R}
       \sum_{i\in I_R}y_i\chi_{A_R}(c_i/R)\delta_{c_i/R}
       \in\mathcal H^{-s}.
 \tag{HB25}
\]

For `T=tI`, sum the Gaussian-coordinate variance part of HB6 with
a sufficiently large fixed Hermite exponent. Its fixed seminorm
has polynomial growth on the Hermite basis, so that weighted sum
converges. The definition of the trace then gives

\[
 k_T=\operatorname{Tr}(J_RTJ_R^*)
 \le C t(R/L_R)^3\frac{V(L_R)}{V(R)}
 =C\kappa_R.
 \tag{HB26}
\]

This bound is independent of the growing cutoff and requires no
separate pointwise Hermite-kernel estimate.

Suppose

\[
 \epsilon_R\to0,\quad L_R/R\to0,\quad
 \kappa_R\to0,\quad A_R\to\infty.
 \tag{HB27}
\]

For each `R`, choose its CA range by HB23--HB24 and add HB18.
At zero source, reweighting by a function in `[0,1]` changes `Q`
in TV by at most `1-z_Q`; thus
`TV(Q^chi,P)<=b+2d`. The inherited FE/NR field coupling gives
full-field bounded-Lipschitz convergence of the modified action
law to the actual original field at that same scale.

More precisely, fix a cutoff power `q>0` and increase the Hermite
index once so its positive dual norm controls the FE seminorms
through cutoff order `q`. Uniformly on any fixed dual source ball,

\[
 \begin{split}
 d_{\rm BL}\big(
  \mathcal L_{\mathcal C_f^T Q_R^\chi}(J_RY),
  \mathcal L_{\mu^{\Xi_R(f)}}(\Xi_R)\big)
 \le C_H\left[
   \epsilon_R+L_R/R+\sqrt{\kappa_R}+A_R^{-q}\right].
 \end{split}
 \tag{HB28}
\]

Here `mu^(Xi_R(f))` denotes the genuinely tilted original spin law,
and `Xi_R=s_R^(-1) sum_x sigma_x delta_(x/R)`. The finite-window
step source on the left is the source of `J_RX`. Replacing it by
the smooth whole-space source on the right costs the last three
terms: the FE coupling bounds their difference in every fixed
`L^p`, and HB4/HB7 and DSS bound the exponential weights. The
inequality `|e^u-e^v|<=|u-v|(e^u+e^v)` and Holder pay the
likelihood normalization. This explains the uniform source passage
instead of assuming that source tilting preserves TV.

All fixed mixed probe moments obey the same convergence conclusion,
with an `O(epsilon_R)` action contribution by Section 5. Tightness
comes from TV comparison with the actual field and FE's stronger
Hermite-space bound, not merely from bounded moments in one
infinite-dimensional norm.

If the finite output laws are subsequently passed through any
finite composition of the exact Gaussian RG maps, NR33--NR35 and
GT transport HB13 after the exact source pullback, without an
iteration-depth multiplier. This statement transports the complete
law/source estimate. It does not say that the finite-window radial
potential retains its form, range, or force norm after marginalizing
through RG.

The construction is along all integer `R` with actual `V(R)`
normalization. It establishes neither existence of the original
full-sequence field limit nor a fixed pure power, non-Gaussianity,
OS reconstruction, or conformal covariance.

## Sources and dependencies

1. [FE](gaussian-field-equivalence.md), for the original signed-source
   seminorm bound, Gaussian/original field coupling, and Hermite
   tightness; [NR](noise-adapted-source-renormalization.md), NR10--NR17
   and NR33--NR35, for the complete cutoff and matrix-noise interfaces.
2. [QL](quantitative-action-localization.md), QL3 and QL8--QL12, for
   the complete CA zero-source comparison used in HB22. Its original
   critical-uniqueness input is retained at exactly that scope.
3. [GT](gaussian-source-transport.md), for the corrected source
   operation, normalization bounds, and Gaussian RG contraction.
4. The companion [source-adapted action note](source-adapted-action-localization.md)
   develops the finite-probe cutoff mechanism in parallel and a
   separate original-Ising boundary-source improvement. HB4--HB28
   give the whole-field extension and its full derivation.

No conclusion is based on numerical experiments, an unproved
logarithmic Sobolev inequality at criticality, or treating a Gaussian
posterior as a ferromagnetic pair-interaction model.
