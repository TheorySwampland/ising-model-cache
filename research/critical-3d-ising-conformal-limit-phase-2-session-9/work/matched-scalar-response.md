# Fixed odd matching in the scalar anisotropy response

Date: 2026-10-28 (America/Los_Angeles). Third exploration batch, starting
from `main@019237b81ace44cb09e2da689831736680094289`.
Status: source adoption and author derivation, without a new independent
review or a novelty claim.

**Fourth-batch continuation.** The [even-core envelope](even-core-thermal-envelope.md)
now controls the retained even record coefficientwise by a positive local
thermal response, including every magnetic source derivative. The
[finite-perturbation note](finite-even-perturbations.md) gives an elementary
fixed-range comparison, with the concurrent broader session-6 theorem
explicitly credited. The [quasilocal extension](quasilocal-odd-matching.md)
completes the fixed-local matching map in the summable-oscillation norm and
allows uniformly controlled mesh-dependent families under the original
critical law. None of these statements identifies the one signed thermal
coefficient required to cancel the actual even core.

## 1. Outcome and correction of the continuation boundary

The second batch left matching of the fixed odd record $B$ as an
unresolved step. A broader source search in this continuation located
an inherited theorem that already covers it. This note applies that
theorem to the particular $B$ and temperature record derived here.
It does not claim a new general local-odd projection theorem.

For the original critical free nearest-neighbor Ising state, there
are fixed finite real coefficients $\lambda_B$ and $\lambda_{qH}$
such that, at actual variance normalization,

$$
\Psi_R(B,g)-\lambda_B\Phi_R(g)\longrightarrow0,
\qquad
\Psi_R(qH,g)-\lambda_{qH}\Phi_R(g)\longrightarrow0
\tag{MS1}
$$

in every finite $L^p$, for every fixed Schwartz test $g$, on all
sufficiently large real scales. The same implication holds at the
problem's power normalization when its one-bump second moment is
bounded. Matching is qualitative: no power rate is asserted.

Consequently the explicit odd insertion in the scalar response is
one spin-amplitude term. The unknown response is now the retained
**even** scalar core. Its convergence, temperature cancellation, and
relation to the stress trace remain unproved.

The strongest combined formula is

$$
\boxed{
\operatorname{Cov}(P_w+\kappa E_w,F)
=\operatorname{Cov}(D_w+\kappa C_{E,w},F)
+\lambda_\kappa\sum_j
  \mu[F_j\Phi_R(wf_j)]+o(1),
\quad
\lambda_\kappa=\lambda_B+\frac\kappa2\lambda_{qH}.}
\tag{MS2}
$$

It holds for fixed bounded smooth cylinders and for every fixed
polynomial cylinder. An entire-source version and all fixed source
derivatives hold as well. The finite contact/profile error before
matching is $O(R^{-1})$; the total error in (MS2) is only $o(1)$,
because the inherited projection has no quantitative convergence
rate in three dimensions.

## 2. Precisely adopted original-model theorem

The full frozen source
[Local odd observable and the spin field](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md)
was read in this continuation. Its statement, bounded parity
insertion, two-distant-insertion argument, and bulk passage give
the following original-model input.

For every fixed finite-support real spin-odd observable $O$, there
is a finite linear functional $\lambda_O$ such that, for two fixed
such observables $O,V$,

$$
\frac{\mu[O\,\tau_xV]}{G(x)}
\longrightarrow\lambda_O\lambda_V
\quad\text{uniformly as }|x|\longrightarrow\infty,
\qquad \lambda_{\sigma_y}=1.
\tag{MS3}
$$

The functional is invariant under fixed lattice translations and
the cubic symmetries. For $\widehat O=O-\lambda_O\sigma_0$,

$$
\mu[\widehat O\,\tau_x\widehat O]=o(G(x)),\qquad
|\mu[\widehat O\,\tau_x\widehat O]|\le C_OG(x)
\quad\text{for every }x.
\tag{MS4}
$$

The source derives these statements from Panis's current mixing
and local IIC limit. The primary
[Theorem 2.5 and Theorem 3.1](https://arxiv.org/html/2406.15243v2#S2.SS1)
were also read directly: their stated dimension range includes
$d=3$, their temperature range includes $\beta_c$, and their local
events include finite current parities. No high-dimensional
susceptibility asymptotic or nonlocal connectivity limit is used.

Here is the coefficient convention, retained to make the adoption
concrete. For an odd finite set $A$, choose a finite edge set $F_A$
with $\partial F_A=A\triangle\{0\}$. With $t=\tanh\beta_c$ and
current parity $\eta_e$, the inherited exact finite-current identity
gives

$$
\lambda_{\sigma_A}
=\mathbf E^{0\infty}
  \prod_{e\in F_A}t^{1-2\eta_e}.
\tag{MS5}
$$

The product is bounded above and below by positive finite constants.
The definition is independent of the paths, because it is identified
with the original spin-correlation ratio. A finite odd Walsh expansion
defines $\lambda_O$ by linearity. For general signed $O$, its coefficient
may be positive, negative, or zero. It is not an expectation under a
positive probability law on arbitrary odd spin observables.

The source's fixed-local higher-moment domination, or the inherited
oscillation comparison used in
[analytic scalar response](analytic-scalar-response.md), supplies
uniform moments at the magnetic normalization. These ingredients
already prove fixed-odd bulk field matching. The application below
also records a direct residual estimate for the present normalization.

## 3. Same-normalization residual bound

For a chosen nonzero positive reference bump $\rho$, put

$$
V_R=\mu\left[\left(\sum_x\rho(x/R)\sigma_x\right)^2\right],
\qquad \bar b_R=V_R^{-1/2}.
\tag{MS6}
$$

One fixed bump controls every fixed Schwartz test by translated-box
comparison. The established critical two-point lower bound yields
$V_R\ge c_\rho R^4$, so $\bar b_R^2R^3\le C/R$.
These facts were already used in the second batch; the stronger
susceptibility lower estimate appearing in the frozen source is
unnecessary here.

More generally use any $b_a$ on a specified mesh set, with

$$
\mu[\Phi_a(\rho)^2]\le M,\qquad
\Phi_a(f)=b_a\sum_xf(ax)\sigma_x.
\tag{MS7}
$$

For a fixed $O$ define the actual residual covariance modulus

$$
\epsilon_O(L)=
\sup_{|z|_\infty>L}
\frac{|\mu[\widehat O\,\tau_z\widehat O]|}{G(z)}.
\tag{MS8}
$$

It is finite and tends to zero by (MS4). Splitting the covariance
sum into $|z|\le L$ and $|z|>L$ gives, for every fixed Schwartz $g$,

$$
\boxed{
\|\Psi_a(O,g)-\lambda_O\Phi_a(g)\|_2^2
\le C_g\left[M\epsilon_O(L)
   +C_O b_a^2a^{-3}(1+L)^3\right].}
\tag{MS9}
$$

For the far sum use the nonnegative covariance envelope
$\mu[\Phi_a(|g|)^2]\le C_gM$. For each near displacement,
$\sum_x|g(ax)g(a(x+z))|\le\sum_x|g(ax)|^2\le C_ga^{-3}$
by Cauchy--Schwarz and integer translation. Boundedness of the
fixed local record handles all collisions and gives the near
term in (MS9).

Thus $b_a^2a^{-3}\to0$ and (MS7) suffice. In the original critical
model (MS7) itself implies $b_a^2a^{-3}\le CMa$, using the same
$V_{1/a}\ge ca^{-4}$ bound. At the target power this also follows
directly from $b_a^2a^{-3}=c^2a^{3-2\Delta}$.

First let $a\to0$ at fixed $L$, then $L\to\infty$. The inherited
uniform higher moments and interpolation upgrade the resulting
$L^2$ convergence to every finite $L^p$. This proves (MS1), with
the same $\lambda_O$ for all tests, normalizations and subsequences
covered by (MS7). No lower bound on $\lambda_O$ is required.

At variance normalization one may retain the explicit but
non-effective modulus

$$
\omega_{O,g}(R)^2
=C_g\inf_{L\ge1}
\left[\epsilon_O(L)+C_O(1+L)^3/R\right]
\longrightarrow0.
\tag{MS10}
$$

The absence of a known rate for $\epsilon_O$ prevents replacing
$\omega$ by a stated power of $R^{-1}$. In particular this theorem
does not control a residual multiplied by an additional $R$ or
$R^2$.

## 4. Application to the actual scalar and temperature records

Keep the notation of
[retained scalar response](retained-scalar-response.md) and
[temperature compensation](scalar-response-counterterms.md):

$$
\begin{split}
H_u&=\sum_{v\sim u}\sigma_v,
&m_u&=\tanh(\beta_cH_u),&q_u&=1-m_u^2,\\
D_x&=\sum_\alpha(L_\alpha m(x))^2+\frac16\sum_{u\sim x}q_u,
&B&=-2qm-2\sum_\alpha[L_\alpha,q]L_\alpha m.
\end{split}
\tag{MS11}
$$

Here $H$ denotes the neighbor sum, not a tensor. Both $B$ and $qH$
are fixed bounded local odd observables. Their supports and
coefficients do not grow with $R$. They are consequently within
the exact scope of (MS3)--(MS9).

For real compact smooth $w$, define

$$
E_w=\sum_{\{u,v\}:u\sim v}\frac{w_u+w_v}{2}\sigma_u\sigma_v,
\quad h_u^w=\frac12\sum_{v\sim u}(w_u+w_v)\sigma_v,
\quad C_{E,w}=\frac12\sum_um_uh_u^w.
\tag{MS12}
$$

For fixed real $\kappa$, put

$$
S_{w,\kappa}=P_w+\kappa E_w,
\quad C_{w,\kappa}=D_w+\kappa C_{E,w},
\quad O_\kappa=B+\frac\kappa2qH.
\tag{MS13}
$$

The second-batch response formula, extended to entire sources in
the companion analytic note, separates $S$ from $C$ by inserting
$\Psi_a(O_\kappa,wf_j)$. Replace that insertion using (MS9).
For $F\in C_b^2$, bounded first derivatives and Cauchy--Schwarz
give (MS2). All constants are uniform for $\kappa$ in a fixed
compact interval. A bounded mesh-dependent $\kappa_a$ is also
allowed with the coefficient $\lambda_{\kappa_a}$ on the right;
one fixed limiting coefficient requires convergence of
$\kappa_a$ or another explicit condition.

### Only three local amplitudes are needed

The contact calculation in
[contact representatives](contact-representatives.md) further
reduces the coefficient. Set

$$
C=\sum_\alpha L_\alpha^2-I.
\tag{MS14}
$$

Its center coefficient is zero; its coefficients are $1/6$ at
$\pm2e_i$ and $-1/6$ at $\pm e_i\pm e_j$, $i<j$.
The record $B$ differs from $U=2qC\sigma$ by a finite sum of
lattice differences and valid conditional contacts. Such terms
have zero $\lambda$: a fixed difference has equal amplitudes
on its two translates, and a contact
$(\sigma_y-m_y)g$ with $g$ independent of $\sigma_y$ has exactly
zero correlation with every sufficiently remote spin.
Therefore

$$
\lambda_B=\lambda_U.
\tag{MS15}
$$

Define three original-model local amplitudes

$$
a_{\rm ax}=\lambda_{q_0\sigma_{2e_1}},\qquad
a_{\rm diag}=\lambda_{q_0\sigma_{e_1+e_2}},\qquad
a_{\rm nn}=\lambda_{q_0\sigma_{e_1}}.
\tag{MS16}
$$

Cubic invariance and the six axial and twelve diagonal stencil
sites give

$$
\boxed{
\lambda_B=2a_{\rm ax}-4a_{\rm diag},\qquad
\lambda_{qH}=6a_{\rm nn},\qquad
\lambda_\kappa=2a_{\rm ax}-4a_{\rm diag}+3\kappa a_{\rm nn}.}
\tag{MS17}
$$

These are finite deterministic coefficients, each defined by
(MS5) after a finite Walsh expansion. No numerical evaluation,
sign assertion, or nonzero denominator is supplied. In particular
one cannot choose $\kappa$ by dividing by $a_{\rm nn}$ without
first establishing that it is nonzero.

Replacing $q$ by its ordinary mean also requires a correction.
Writing $\bar q=\mu q$ gives exactly

$$
\lambda_B=-2\bar q+
\lambda_{\,2(q-\bar q)C\sigma}.
\tag{MS18}
$$

The centered even coefficient $q-\bar q$ need not have zero
spin amplitude after multiplication by the nearby odd record.
Ordinary centering is not this operator projection.

### A finite-scale calibration using the original spins

At the fixed reference variance normalization, $\mu[\Phi_R(\rho)^2]=1$.
The coefficient can therefore be calibrated from a finite-scale
original-model covariance:

$$
\lambda_{O,R}
=\mu[\Psi_R(O,\rho)\Phi_R(\rho)]
=\frac{\sum_{x,y}\rho(x/R)\rho(y/R)\mu[O_x\sigma_y]}{V_R}.
\tag{MS18a}
$$

This is the least-squares coefficient for that one reference probe,
with no division by an unknown or possibly vanishing odd amplitude.
By (MS9) and Cauchy--Schwarz,

$$
|\lambda_{O,R}-\lambda_O|
\le\|\Psi_R(O,\rho)-\lambda_O\Phi_R(\rho)\|_2
\longrightarrow0.
\tag{MS18b}
$$

For every other fixed Schwartz $g$, the residual after using
$\lambda_{O,R}$ is bounded by the residual for $\lambda_O$ plus
$|\lambda_{O,R}-\lambda_O|\,\|\Phi_R(g)\|_2$, hence still vanishes.
Thus the same fixed reference calibration works asymptotically for
all fixed tests, as a consequence of the inherited projection.
Smallness of one regression residual alone is not being used to
infer control of all other profiles. Formula (MS18a) specifies a
concrete finite-scale coefficient; no numerical evaluation has
been made in this batch.

## 5. Entire sources, all moments, and amplitude compensation

For fixed $f_1,\ldots,f_k$, let $X_a=(\Phi_a(f_j))_{j=1}^k$.
The companion analytic note proves a compact-complex-source
remainder of order
$\delta_a=a\sqrt M+b_a^2a^{-3}$ before fixed-odd matching.
After (MS9), for every fixed $T<\infty$,

$$
\begin{split}
\sup_{\|z\|_1\le T}\bigg|
&\operatorname{Cov}(S_{w,\kappa},e^{z\cdot X_a})
-\operatorname{Cov}(C_{w,\kappa},e^{z\cdot X_a})\\
&-\lambda_\kappa\sum_jz_j
 \mu[e^{z\cdot X_a}\Phi_a(wf_j)]
\bigg|\longrightarrow0.
\end{split}
\tag{MS19}
$$

Indeed, the extra error is bounded by the $L^2$ residual in
(MS9) times the Gaussian exponential envelope for
$e^{z\cdot X_a}$. That envelope is uniform on each compact
complex-source set. Cauchy estimates on a slightly larger
polydisc give convergence of every fixed source derivative,
uniformly on smaller compact sets.

For a multi-index $\nu$ this yields

$$
\boxed{
\operatorname{Cov}(S_{w,\kappa},X_a^\nu)
-\operatorname{Cov}(C_{w,\kappa},X_a^\nu)
=\lambda_\kappa\sum_j\nu_j
\mu[X_a^{\nu-e_j}\Phi_a(wf_j)]+o(1).}
\tag{MS20}
$$

If the tests are compactly supported and $w=1$ on all their
supports, the sum is exactly
$|\nu|\mu[X_a^\nu]$. Thus the controlled term has the common
Euler amplitude coefficient $\lambda_\kappa$ for every fixed
moment degree. This coefficient is not identified with the
scaling dimension or a conformal Ward charge.

At finite mesh, varying the observable to first order by

$$
F_t=F\bigl((\Phi_a(f_j)-t\lambda_\kappa
                         \Phi_a(wf_j))_{j=1}^k\bigr)
\tag{MS21}
$$

cancels the amplitude term in the response to the bounded
finite-support score $S_{w,\kappa}$. The remaining derivative
is $\operatorname{Cov}(C_{w,\kappa},F)+o(1)$ in the paid regimes.
This is a first-order response statement. It neither changes the
field specified in the original problem nor proves a finite-source
critical deformation, an exchange of differentiation and scaling
limits, or a differentiable critical surface.

Along any field-law subsequence at variance normalization, all
the fixed odd fields in (MS1) converge jointly with all fixed
mixed moments to their indicated multiples of the same spin
field. This is inherited fixed-local matching. Neither $S$ nor
$C$ is inserted into that tight random-field vector: their
unscaled scalar responses remain unbounded or unestimated by the
present arguments.

## 6. Remaining limit

The fixed-odd matching question recorded after the second batch
is paid by the inherited theorem and its application above.
The surviving task is to estimate the actual even scalar
$D_w+\kappa C_{E,w}$ in the declared response topology, and to
determine whether a common temperature compensation gives the
required trace/Ward behavior. The scalar-fusion and actual-center
notes provide explicit forms of the two-field part of that task.

There is no effective matching rate, no completeness statement
for growing local operator families, no full stress construction,
and no all-scale uniqueness or conformal-limit theorem. The
fixed-local projection must not be multiplied by an extra inverse
mesh power without a new bound. Those distinctions remain even
though the specific bounded odd records here are now matched.
