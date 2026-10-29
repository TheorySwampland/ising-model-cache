# Conditional white noise under fixed-strength contact transport

Date: 2026-10-28 (America/Los_Angeles). Tenth exploration batch,
starting from `main@0b0279a3e709174b94e363dde490f7096df736fb`.
The preceding own-unit publication is
`b2c4eaf1beab10d122b1e41e585ef6ad4ede2864`.
The complete entry and repository guide were reread. These are author
derivations, not an independent review, formal certification, or a
literature-priority claim.

## 1. Result and relation to the earlier contact Gaussian sector

The earlier [contact Gaussian sector][CN] treats fixed local contacts
under the original hard-spin law. Its conditional product structure
gives a finite covariance range. Here the spins on the integrated
parity are allowed to interact through a fixed small nonlinear contact
action. Their conditional covariance need not have finite range.

The [fixed-strength construction][FS] nevertheless supplies uniform
connected-cluster and conditional source bounds. The companion
[joint-source construction][JS] completes the even-record estimates
needed for their random covariance coefficients. Together these give
the following new result.

Center each integrated spin by its **exact inhomogeneous conditional
mean**. Its field at normalization $a^{3/2}$ converges, on every real
mesh, to Gaussian white noise with an explicit spatially varying
intensity. The conditional generating function itself converges in
every fixed $L^p$ of the original retained law, at rate $O(a)$. This
pays joint independence against arbitrary retained tests with a
bounded conjugate moment. Against the actual observed magnetic and
centered local-even fields, the joint factorization error is
$O(a^{1/2})$; the magnetic-only error is $O(a^{2/3})$ under the
recorded M0 normalization consequence.

The intensity can change at fixed contact strength. In the explicit
example with magnetic multiplier derivative $Z'(0)=1/2$, its derivative
is the negative original nearest-neighbor spin correlation. This is
a change in the microscopic conditional noise, alongside a controlled
change of the slow magnetic amplitude. Neither phenomenon estimates
the retained signed stress.

## 2. Exact law, centering, and the covariance density

Use the unchanged original critical hard-spin state and one fixed
checkerboard parity:

\[
\mu=\nu K,\qquad I=\{x:x_1+x_2+x_3\text{ is even}\},\quad J=I^c.
\tag{WN1}
\]

Let $N_x^\alpha$ be a fixed finite dictionary of bounded local,
spin-flip-even records with $KN_x^\alpha=0$, translated by $x\in I$.
Choose smooth Schwartz profiles $u^\alpha$, with their supremum in
the sufficiently small box specified in FS and JS. Put

\[
A_{a,u}=\sum_{\alpha,x\in I}u^\alpha(ax)N_x^\alpha,\qquad
K_{a,u}=\frac{e^{A_{a,u}}K}{Ke^{A_{a,u}}},\qquad
\Lambda_{a,u}=\nu K_{a,u}.
\tag{WN2}
\]

At each mesh the action is absolutely summable. The retained marginal
is exactly the original $\nu$. Overlap between the contact supports is
allowed. All constants below are uniform on a smaller fixed contact
parameter box and on bounded families of the stated profiles.

Define

\[
m_x^{a,u}(\eta)=K_{a,u}\sigma_x,\qquad
\Psi_a^u(f)=a^{3/2}\sum_{x\in I}f(ax)
                         (\sigma_x-m_x^{a,u}(\eta)).
\tag{WN3}
\]

This is exact conditional centering, so $K_{a,u}\Psi_a^u(f)=0$.
Replacing $m_x^{a,u}$ by a frozen homogeneous mean in WN3 is not
justified by its pointwise $O(a)$ error: absolute summation at this
normalization would give $O(a^{-1/2})$. No such replacement is made.

For a homogeneous contact parameter $c$, FS defines a unique small
conditional kernel $K_c$ by its uniformly convergent anchored series.
Its conditional covariance and summed covariance density are

\[
C_{xy}^c(\eta)=\operatorname{Cov}_{K_c}(\sigma_x,\sigma_y),
\qquad Q_c(\eta)=\sum_{y\in I}C_{0y}^c(\eta),\qquad
\gamma(c)=\frac12\nu Q_c.
\tag{WN4}
\]

The sum converges absolutely, uniformly in $\eta$. The factor $1/2$
is the density of the integrated parity. Write

\[
\mathcal V_u(f,g)=\int_{\mathbb R^3}
                    \gamma(u(r))f(r)g(r)\,dr.
\tag{WN5}
\]

For real parameters $\gamma$ is real analytic. After reducing the
strength box if necessary,

\[
\gamma(0)=\frac12\mu q_0,\qquad
\frac{q_*}{4}\le\gamma(c)\le C,\qquad
q_*=\operatorname{sech}^2(6\beta_c)>0.
\tag{WN6}
\]

The positivity in WN6 is proved below by continuity of the actual
covariance sum; it is not inferred from a sign for each conditional
off-diagonal covariance.

## 3. Conditional source estimates with a cubic remainder

FS12 gives a uniform covariance-row bound on a fixed complex box of
local source coefficients. Its proof also permits a fixed finite
dictionary of bounded local observation labels $F_x^\beta$: append
these labels to the same dependency graph and increase its fixed
degree bound. Labels depending only on $\eta$ have zero conditional
covariance and cause no difficulty. Thus, if $Y_\ell$ is such a
bounded label and $z_\ell$ is a small complex source,

\[
\sup_\ell\sum_k\left|
\partial_{z_\ell}\partial_{z_k}
\log K_{a,u}e^{\sum_mz_mY_m}\right|\le C.
\tag{WN7}
\]

All statements are first for finite source sums. The weighted
first-root bound of FS passes to Schwartz sums. Conditional logarithms
are defined by the convergent cumulant series on this common
zero-free source box.

For $S_z=\sum_\ell z_\ell Y_\ell$, apply WN7 to
$F(t)=\log K_{a,u}e^{tS_z}$. Its second derivative obeys
$|F''(t)|\le C\sum|z_\ell|^2$ throughout a complex disc of radius
$c/\|z\|_\infty$. A Cauchy estimate on a smaller disc, followed by
Taylor's integral remainder, gives

\[
\begin{split}
\log K_{a,u}e^{S_z}
&=K_{a,u}S_z+\frac12
       \operatorname{Var}_{K_{a,u}}(S_z)+R_{a,u}(z),\\
|R_{a,u}(z)|&\le
C\|z\|_\infty\sum_\ell|z_\ell|^2.
\end{split}
\tag{WN8}
\]

Here the variance denotes the analytic bilinear covariance, without
complex conjugation. For complex source vectors the bound follows
from symmetry of the Hessian and
$2|z_\ell z_k|\le |z_\ell|^2+|z_k|^2$. The estimate concerns the
conditional weakly interacting kernel, not a changed-law critical
correlation inequality.

In particular, for $f$ in any fixed complex Schwartz family,

\[
\log K_{a,u}e^{\Psi_a^u(f)}
=\frac12 V_a^u(f,f)+O(a^{3/2}),
\quad
V_a^u(f,g)=a^3\sum_{x,y\in I}f(ax)g(ay)C_{xy}^{a,u}.
\tag{WN9}
\]

The error in WN9 is uniform in every retained configuration: the
source supremum is $O(a^{3/2})$ and its squared sum is $O(1)$.

## 4. The covariance is an even record with a summable carrier

Two consequences of the connected series will be needed beyond
the unweighted row bound. With some fixed $\kappa>0$,

\[
\sup_x\sum_y e^{\kappa|x-y|_\infty}|C_{xy}^{a,u}|\le C,
\qquad
\left|\sum_y C_{xy}^{a,u}
       -Q_{u(ax)}(\tau_x\eta)\right|\le Ca.
\tag{WN10}
\]

For the first assertion, expand each covariance with its two marked
spin labels. A nonzero order-$k$ term has a connected carrier of
length at most $L(k+2)$ and its summed absolute coefficient is
bounded by $C(k+2)^d(C_0\epsilon)^k$. The factor
$e^{\kappa L(k+2)}$ is absorbed by reducing the contact box. For
the second, replace every action coefficient $u^\alpha(az)$ in
that term by $u^\alpha(ax)$. A telescoping product and the mean
value theorem cost at most a further polynomial in $k$ times
$a\sup|\nabla u|$. The resulting series is summable. This argument
is uniform in $x$ and $\eta$ and also applies to fixed parameter
derivatives on a smaller box.

Each order-$k$ term in $Q_c$ is an even function of the retained
spins, because the action is spin-flip even and the two marked
observations are odd. Its retained support lies in a nearest-neighbor
tree with at most $L(k+2)$ edges. Conditional expectations merely
add the six neighbors of the finitely many averaged spins. A
connected carrier is obtained by adjoining a bounded number of
edges per contact or marked label; a ball of volume $O(k^3)$ is
not required.

For completeness, the even-record criterion used in JS is the
following. Decompose $O=\sum_\Gamma O_\Gamma$, with $O_\Gamma$
even and supported in a finite tree $T_\Gamma$ through its anchor.
Let $n_\Gamma=|E(T_\Gamma)|$, $p_\beta=1-e^{-2\beta_c}$ and
$c_\beta=2/p_\beta-1$. It suffices that

\[
\sum_\Gamma(n_\Gamma+1)e^{\kappa n_\Gamma}
       (2c_\beta)^{n_\Gamma+1}\|O_\Gamma\|_\infty<\infty.
\tag{WN11}
\]

Indeed, the total absolute Walsh coefficient of a function on
$n+1$ vertices is at most $2^{n+1}\|O\|_\infty$. Each even Walsh
set is the odd boundary of a subset of its carrier tree. The
original Edwards--Sokal inverse uses the product of edge variables
$2\omega_e/p_\beta-1$, each of norm at most $c_\beta$. Summing
the edge oscillations, with their distance weights, gives WN11.
The original [even Laplace estimate][EA] then applies to sums of
these lifts. No inverse is asserted under the changed conditional
or retained law.

The two-marked coefficient bound above proves WN11 for $Q_c$, and
for every fixed derivative in $c$, provided
$C_0\epsilon(2c_\beta e^\kappa)^L<1$ with fixed slack. It also
proves analyticity in this carrier norm. At $c=0$ the kernel is
the original conditional product and $Q_0=q_0$. Its nonconstant
terms have total norm $O(|c|)$, proving WN6 on a smaller box.

The masked and spatially varying version of the same FK lift,
proved in JS, gives for every fixed $p<\infty$ and Schwartz $w$

\[
\left\|a^2\sum_{x\in I}w(ax)
  \big[Q_{u(ax)}(\tau_x\eta)-\nu Q_{u(ax)}\big]
\right\|_{L^p(\nu)}\le C_p.
\tag{WN12}
\]

It gives a common small real exponential neighborhood as well.
This uses the original critical infrared bounds in EA; it requires
no M0 premise and no quantitative decay under a deformed law.

## 5. A conditional generating-function limit at rate a

Apply WN10 to replace $g(ay)$ by $g(ax)$ in WN9. The weighted
covariance-row moment and a Schwartz envelope bound the error by
$Ca$. Freeze the coefficients using the second part of WN10.
This proves

\[
V_a^u(f,g)=a^3\sum_{x\in I}f(ax)g(ax)
                        Q_{u(ax)}(\tau_x\eta)+O(a).
\tag{WN13}
\]

Its centered part has $L^p(\nu)$ norm $O(a)$ by WN12. The mean
is a parity Riemann sum for WN5, with error $O(a)$ on the fixed
smooth profile family. Therefore

\[
\boxed{\quad
\|V_a^u(f,g)-\mathcal V_u(f,g)\|_{L^p(\nu)}\le C_p a.
\quad}
\tag{WN14}
\]

Both the finite-mesh covariance and its deterministic limit are
bounded uniformly on compact source families by WN10. Exponentiating
WN9 consequently yields

\[
\boxed{\quad
\left\|K_{a,u}e^{\Psi_a^u(f)}
       -e^{\mathcal V_u(f,f)/2}\right\|_{L^p(\nu)}
\le C_p a.
\quad}
\tag{WN15}
\]

The result is convergence of the conditional transform in every
fixed $L^p$, not almost-sure convergence for every retained record.
For any retained test $B_a(\eta)$ with bounded $L^{p'}(\nu)$ norm,
$1/p+1/p'=1$, Holder gives the stronger useful formulation

\[
\left|\Lambda_{a,u}[B_a e^{\Psi_a^u(f)}]
       -e^{\mathcal V_u(f,f)/2}\nu B_a\right|
\le C_p a\|B_a\|_{p'}.
\tag{WN16}
\]

In particular $B_a$ may depend on the mesh or the entire retained
configuration. No support or locality assumption on $B_a$ is used
after its moment budget has been established.

## 6. Joint comparison with the actual observed slow fields

Let $F^1,\ldots,F^m$ be fixed bounded local even records, translated
over all anchors. Define their exact deterministic mean shifts by

\[
D_{a,u}^{F}(h)=a^2\sum_xh(ax)
                   [\Lambda_{a,u}F_x-\mu F],
\qquad
\widetilde{\mathcal E}_{a,u}^{F}(h)
=a^2\sum_xh(ax)(F_x-\mu F)-D_{a,u}^{F}(h).
\tag{WN17}
\]

Thus $\widetilde{\mathcal E}$ is centered in the exactly normalized
law. Its mean before subtraction can be of order $a^{-1}$; the
first-gradient finite term identified in JS is also included in
WN17. Put

\[
L_a=\Phi_a(H_z)+\sum_\beta t_\beta
                  \widetilde{\mathcal E}_{a,u}^{F^\beta}(h_\beta),
\qquad \Phi_a(H)=b_a\sum_xH(ax)\sigma_x.
\tag{WN18}
\]

Use M0 and its adopted consequence $b_a\le C_Ma^{13/6}$.
Magnetic and noise parameters range over arbitrary fixed complex
compact sets. The local-even parameters lie in the fixed small
neighborhood of JS, with a fixed Holder reserve. JS proves the
needed original-retained exponential envelope for $K_{a,u}L_a$;
WN7 also bounds its conditional source remainder. Hence all
exponentials used below are uniformly integrable on these domains.

Apply WN8 to the combined observation dictionary: spin labels have
white-noise coefficients $a^{3/2}f$ and magnetic coefficients $b_aH$,
and the even labels have coefficients $a^2t_\beta h_\beta$.
In the difference between the logarithms with and without the
noise source, the conditional mean of the noise is exactly zero.
The pure slow-source quadratic term cancels. The two cross terms
have the respective absolute bounds

\[
C b_a a^{-3/2},\qquad Ca^{1/2}.
\tag{WN19}
\]

These follow from WN7 by Cauchy--Schwarz over label positions.
The combined cubic remainder is $O(a^{3/2})$: its largest source
coefficient is $O(a^{3/2})$, while the squared sum is $O(1)$.
The same bound applies to the smaller source without the noise.

The remaining random quadratic coefficient is WN9. Replace it by
WN5 using WN14 and Holder against the preceding uniform exponential
envelope. This proves

\[
\boxed{\quad
\Lambda_{a,u}e^{\Psi_a^u(f)+L_a}
=e^{\mathcal V_u(f,f)/2}\Lambda_{a,u}e^{L_a}
 +O(a^{1/2}).
\quad}
\tag{WN20}
\]

The comparison is with the actual slow experiment in the same
deformed law; it does not replace its thermal fields by original
ones. Before simplifying with M0, the error is bounded by
$C(a+a^{3/2}+b_a a^{-3/2}+a^{1/2})$. If no even observation is
present, the last term is absent and

\[
\Lambda_{a,u}e^{\Psi_a^u(f)+\Phi_a(H_z)}
=e^{\mathcal V_u(f,f)/2}\Lambda_{a,u}e^{\Phi_a(H_z)}
 +O(a^{2/3}).
\tag{WN21}
\]

For noise alone, WN15 gives the stronger $O(a)$ rate without M0.
All fixed derivatives in the noise, magnetic and even-source
parameters follow by Cauchy estimates on slightly larger compact
sets inside the same prescribed domains. The connected-series
bounds also pay fixed action-parameter derivatives on smaller
analytic boxes. They do not pay derivatives whose orders grow
with the mesh.

The magnetic amplitude map in FS now gives

\[
\Lambda_{a,u}e^{\Psi_a^u(f)+\Phi_a(H_z)}
=e^{\mathcal V_u(f,f)/2}
       \mu e^{\Phi_a(Z(u(\cdot))H_z)}+o(1).
\tag{WN22}
\]

The last error includes the inherited qualitative odd matching.
No algebraic rate is assigned to WN22. WN20, by contrast, has
its stated quantitative rate before that matching step.

## 7. Finite compensation and full-field convergence

FS14--FS18 give the finite local compensated law
$\mu_{a,u}^{[p_a]}$ and the exact density ratio

\[
\frac{d\mu_{a,u}^{[p_a]}}{d\Lambda_{a,u}}
=\frac{e^{R_{a,p_a}}}{\nu e^{R_{a,p_a}}},\qquad
\|R_{a,p_a}\|_\infty=:\delta_{a,p_a}=O(a^q).
\tag{WN23}
\]

Both laws have the same conditional kernel $K_{a,u}$, so WN3 is
the exact conditional centering for both. Their bounded density
ratio and the uniform exponential envelopes add $O(\delta_{a,p_a})$
to WN20--WN22. Exact centering WN17 continues to be with respect
to $\Lambda_{a,u}$; replacing it by the compensated-law mean costs
the same order by the already bounded first moments. Any fixed
desired polynomial accuracy is available with $p_a=O(\log(1/a))$.

For real parameters, conditional centering and WN10 imply

\[
\Lambda_{a,u}|\Psi_a^u(f)|^2
\le C a^3\sum_{x\in I}|f(ax)|^2
\le C\sum_{|\alpha|\le2}\|\partial^\alpha f\|_{L^2}^2.
\tag{WN24}
\]

The last inequality is the scaled local $H^2$ sampling bound in
three dimensions, summed over mesh cells; its constants are uniform
for $0<a\le1$. In the Hermite basis the right side grows only
polynomially with the mode number. Summation with a sufficiently
large inverse Hermite weight and compact embedding into a slightly
weaker such space give tightness in $\mathcal S'(\mathbb R^3)$,
as in CN Section 6.3. The density bound in WN23 gives the same
tightness for the compensated law.

WN15 identifies the limiting characteristic functional uniquely.
Thus $\Psi_a^u$ converges on the full real-mesh family to the real
Gaussian random distribution $W_u$ with covariance

\[
\mathbb E[W_u(f)W_u(g)]=\mathcal V_u(f,g).
\tag{WN25}
\]

Along any joint subsequence on which the slow fields converge,
WN20 identifies a product law with $W_u$. Every fixed mixed moment
factors, by the same compact exponential bounds. This conclusion
does not assume uniqueness or conformal covariance of the slow
field. WN16 also records the direct conditional-transform statement,
which is stronger than independence from any one specified finite
list of retained observables.

## 8. An explicit nonconstant noise intensity

Take the even contact used in FS,

\[
N_x=\frac{(\sigma_x-m_x)\sigma_{x+e_1}}{q_x},\qquad x\in I.
\tag{WN26}
\]

For a homogeneous coefficient $c$, the conditional kernel remains
a product, because the multiplier and $q_x$ depend only on $J$.
Its mean and variance are

\[
m_x^c=\tanh\left(h_x+c\frac{\sigma_{x+e_1}}{q_x}\right),\qquad
q_x^c=1-(m_x^c)^2,
\qquad \gamma(c)=\frac12\mu q_0^c.
\tag{WN27}
\]

Consequently

\[
\boxed{\quad
\gamma'(0)=-\mu[m_0\sigma_{e_1}]
           =-\mu[\sigma_0\sigma_{e_1}]<0,
\qquad Z'(0)=\frac12.
\quad}
\tag{WN28}
\]

The first equality differentiates the explicit variance, the second
is original one-site conditioning, and strict positivity of the
nearest-neighbor correlation follows already from the positive
single-edge coupling and ferromagnetic monotonicity. No numerical
value of $\beta_c$ or correlation is used. A fixed small profile
therefore changes both the slow magnetic amplitude and the
independent conditional white-noise intensity, in different specified
ways.

## 9. Scope and continuation

The conditional covariance-row expansion and the exact finite
compensation are inherited from FS. The general original contact
Gaussian mechanism is inherited from CN. The connected-carrier
even norm and its spatially varying source application are supplied
by JS. The new additions here are the interacting conditional
covariance density, its rate-$a$ conditional transform limit, its
quantitative joint factorization under fixed-strength kernels and
their finite compensations, and the explicit intensity derivative.

Current session-5 [block Gaussian source experiments][BG], BG1--BG8,
were consulted at `e452aaf074acf517e4fafc26c3fc84aec0c2c291`
(blob `8b418066d5dbf0faec1774b16235b62f034528d6`). That construction
retains original block-boundary spins and exact unfrozen means,
and pays a real finite-source experiment with Gaussian energy marks
at the actual running thermal normalizations. The present result
uses a weakly interacting one-parity conditional kernel, proves a
white-noise field limit with the stated complex source factorization,
and keeps the $a^2$ even-source domain. Its proof uses FS, CN and JS
as identified above; no estimate under the session-5 reconstructed
law is imported.

The contact box may be smaller than the magnetic-only FS box,
because the original even FK lift must be summable. The action
is spin-flip even and conditioned on one fixed parity. Arbitrary
strengths, arbitrary changed retained marginals, and simultaneous
unnormalized two-parity actions are outside the statement.

This theorem identifies a noise component that can be separated
before discussing stress tightness. It neither bounds the remaining
retained tensor nor promotes qualitative magnetic matching to an
enhanced descendant estimate. The original fixed-model conformal
scaling-limit problem remains open.

[CN]: contact-gaussian-sector.md
[FS]: fixed-strength-contact-transport.md
[JS]: fixed-strength-joint-sources.md
[EA]: even-core-laplace-control.md
[BG]: ../../critical-3d-ising-conformal-limit-phase-2-session-5/work/block-gaussian-source-experiment.md
