# Fixed-strength compensated contacts and the magnetic amplitude map

Date: 2026-10-28 (America/Los_Angeles). Ninth exploration batch,
starting from `main@cda7b232ea2e2dd6aaf430f2127e4e5f292209d8`.
The preceding own-unit commit is
`408db7da56a9264e8730ca37e3ccd45bbb1349ca`.
The complete unit entry and repository guide were read. These are
author-level exploratory derivations, without independent review,
formal certification, or a literature-priority claim.

**Tenth-batch continuation.** [Fixed-strength joint sources](fixed-strength-joint-sources.md)
supplies the actual retained even representatives, the divergent mean
and finite profile-gradient centering, and an explicit amplitude-one
anisotropic curve. It does not assert thermal preservation.
[Conditional contact noise](fixed-strength-contact-noise.md) gives the
interacting conditional white-noise limit and its changing intensity
under these same fixed-strength kernels and finite compensations.

## 1. What changes at fixed microscopic strength

The [preceding compensation theorem][compensation] uses contact
coefficients of order $a$ and a fixed cumulant degree. Here the
microscopic contact strength can be a fixed sufficiently small
number, independent of the mesh. A compensation degree of order
$\log(1/a)$ then approximates the entire exactly normalized
conditional law with any prescribed polynomial TV accuracy and
the square of that accuracy in both relative entropies. The
compensating interactions have physical range
$O(a\log(1/a))$ and a uniformly bounded exponential interaction
norm. Their construction retains the complete conditional pressure.

For even spin-flip contacts, the magnetic experiment has a precise
description under the original retained marginal. Its test function
is multiplied by an analytic local amplitude
$Z(u)=1+\lambda_{d_u}/2$, where $d_u$ is the change in the homogeneous
conditional mean. The proof pays the conditional nonlinear kernel,
the slowly varying action profile, and the quasilocal matching
uniformly. The last step uses the already established odd matching
theorem, with its qualitative error left unamplified.

This amplitude need not be one. An explicit original-model contact
has $Z'(0)=1/2$. At actual bump-variance normalization, a fixed small
strength changes that bump's variance by the nontrivial factor
$Z(u)^2$. Thus even a compensated contact deformation at microscopic
strength independent of $a$ need not be invisible to the magnetic
field.

There is also an explicit intermediate scale for an odd heatbath
contact. At strength $\epsilon_a=a^3/b_a$, seventh-order compensation
permits an $O(a)$ complete magnetic-source comparison after a finite
deterministic field translation. Joint local-even probes have a paid
triangular transformation: they acquire a specified bounded multiple
of the original magnetic field and a deterministic quadratic shift.
This is a transformation of the observed fields, not a magnetic-source
tilt of the original law.

No fixed-strength local-even source-preservation theorem is claimed.
Such probes can acquire a mean of order $a^{-1}$, and their centered
retained fields can change. The small fixed-strength construction
also does not identify a physical stress deformation or prove a Ward
identity for the raw tensor.

## 2. Original model, contact dictionary, and source normalization

Write the prescribed original critical hard-spin state as

\[
\mu=\nu K,\qquad
I=\{x:x_1+x_2+x_3\text{ is even}\},\quad J=I^c,
\qquad K=\mu[\,\cdot\mid\sigma_J].
\tag{FS1}
\]

Given the retained configuration $\eta=\sigma_J$, the $I$ spins are
independent, with

\[
h_x=\beta_c\sum_{y\sim x}\eta_y,\qquad
m_x=\tanh h_x,\quad q_x=1-m_x^2\ge
q_*:=\operatorname{sech}^2(6\beta_c)>0,\quad
\xi_x=\sigma_x-m_x.
\tag{FS2}
\]

Choose a fixed finite dictionary of real bounded local contacts
$N_0^\alpha$ with $KN_0^\alpha=0$. Translate them by $x\in I$.
Their supports lie within a fixed radius $r_0\ge1$ of the anchor,
and $M=\max(1,\max_\alpha\|N_0^\alpha\|_\infty)$ is fixed.
Contacts may overlap in the integrated spins. All results about
conditional compensation allow both spin-flip parities. The magnetic
amplitude theorem in Sections 5--7 assumes that every contact is
**even under simultaneous spin flip**.

Let $u=(u^\alpha)$ be a fixed real Schwartz profile vector with
small sup norm. More generally it may range over a fixed bounded
Schwartz family of the form $u^\alpha=\epsilon v^\alpha$, with
$\max_\alpha\|v^\alpha\|_\infty\le1$. Put

\[
A_a(u)=\sum_{\alpha,x\in I}u^\alpha(ax)N_x^\alpha,
\qquad
K_{a,u}=\frac{e^{A_a(u)}K}{Ke^{A_a(u)}},\qquad
\Lambda_{a,u}=\nu K_{a,u}.
\tag{FS3}
\]

At each fixed mesh the action is an absolutely convergent bounded
function, although its supremum can grow as $a^{-3}$. The retained
marginal of $\Lambda_{a,u}$ is exactly the original $\nu$. We never
assume that a source-tilted or compensated retained law has the
original correlation inequalities.

For magnetic sources retain the original common normalization

\[
\Phi_a(f)=b_a\sum_x f(ax)\sigma_x,
\qquad X_{a,z}=\Phi_a(H_z),\quad H_z=\sum_jz_jf_j,
\qquad b_a\le C_Ma^{13/6}.
\tag{FS4}
\]

The last bound is the previously adopted consequence of the one-bump
M0 premise, recorded in MT3a of [moderate contact tilts][moderate].
The original odd exponential envelope and quasilocal matching are
QM5--QM6 and QM14--QM19 of [quasilocal odd matching][matching].
Magnetic source parameters range over arbitrary fixed complex compact
sets. All constants below may depend on fixed dictionary data and
bounded Schwartz seminorms, but not on the retained configuration,
the mesh, or the conditional volume.

## 3. Anchored connected cumulants have uniform local budgets

Use the dependency graph whose vertices are all contact labels
$(\alpha,x)$ and the single-spin labels $x\in I$. Two vertices are
adjacent when their supports in the independent $I$ spins intersect.
Shared retained spins are fixed parameters, so they do not create
dependency edges. Let $D\ge2$ bound the number of closed neighbors
in this augmented graph, with room for two marked spin copies. Let
$\ell=2r_0+2$ be a fixed geometric range bound.

The required combinatorial input is the joint-cumulant tree bound
in Féray--Méliot--Nikeghbali, [Theorem 9.11 and Section 9.4,
equation (47)][cumulants]. In normalized form it says

\[
|\kappa^K(Y_1,\ldots,Y_k)|
\le 2^{k-1}\operatorname{ST}(G[Y_1,\ldots,Y_k])
\prod_i\|Y_i\|_\infty.
\tag{FS5}
\]

Repeated labels are connected as in that source. All conditional
product laws satisfy the estimate uniformly. The following spatial
and anchored consequences are derived here; no critical mixing
estimate is used in them.

Choose a small fixed strength ceiling $\epsilon_*>0$ so that

\[
\zeta_*:=4eDM\epsilon_*<1/16.
\tag{FS6}
\]

It can be reduced further below. If
$\epsilon=\sup_{\alpha,r}|u^\alpha(r)|\le\epsilon_*$, write
$\zeta=4eDM\epsilon$. The unanchored estimate, keeping the first
label's $\ell^1$ weight and bounding all others by $\epsilon$, gives

\[
\frac{\|\kappa_k^K(A_a(u))\|_\infty}{k!}
\le C a^{-3}\zeta^k,\qquad k\ge2.
\tag{FS7}
\]

Indeed, root a labeled spanning tree at its first contact. The other
$k-1$ labels have at most $D^{k-1}$ choices along the tree. There
are $k^{k-2}$ trees. The first-label sum is bounded by
$CM\epsilon a^{-3}$. Dividing by $k!$ and using
$k!\ge(k/e)^k$ proves FS7, with slack in FS6. This argument also
proves the absolute sum bound before connected terms are combined.

For a marked spin at the origin, the homogeneous coefficient of
degree $k$ in the conditional mean change is

\[
d_{c,k}(\eta)=\frac1{k!}
\sum_{\lambda_1,\ldots,\lambda_k}
c_{\alpha_1}\cdots c_{\alpha_k}
\kappa^K(\sigma_0,N_{\lambda_1},\ldots,N_{\lambda_k}),
\qquad k\ge1.
\tag{FS8}
\]

Here $c=(c_\alpha)$ is a constant parameter vector and every label
anchor runs over $I$. Only connected tuples touching the marked spin
contribute. Rooting their trees at that spin gives

\[
\sum_{\lambda_1,\ldots,\lambda_k}
\frac{|c_{\alpha_1}\cdots c_{\alpha_k}|}{k!}
\|\kappa^K(\sigma_0,N_{\lambda_1},\ldots,N_{\lambda_k})\|_\infty
\le
\frac{(2DM\|c\|_\infty)^k(k+1)^{k-1}}{k!}
\le e(2eDM\|c\|_\infty)^k.
\tag{FS9}
\]

Every such coefficient is a retained function supported in
$B_{\ell(k+1)}$. Conditional averaging adds only the original
nearest-neighbor dependence of the $m_x$. In particular the sum in
FS8 is finite at every fixed order.

For a retained function define

\[
\|O\|_\kappa=\|O\|_\infty+
\sum_y e^{\kappa|y|_\infty}\delta_yO,
\qquad
\delta_yO=\tfrac12\sup|O(\eta_y=1)-O(\eta_y=-1)|.
\tag{FS10}
\]

Take, for example, $\kappa=(\log2)/(2\ell)$. Support counting in
FS9 yields

\[
\|d_{c,k}\|_\kappa
\le C(k+1)^3e^{\kappa\ell(k+1)}
             (2eDM\|c\|_\infty)^k.
\tag{FS11}
\]

Thus the mean series is analytic in this weighted oscillation norm,
uniformly on a complex parameter box slightly larger than the real
box used in the conclusions. The same bound with the appropriate
products of site-dependent coefficients applies to an inhomogeneous
action. It implies the uniform influence bound
$\delta_y(m_x^{a,u}-m_x)\le C\epsilon e^{-\kappa|y-x|_\infty}$.

There is a useful two-marked-spin version. In any finite conditional
volume, expand the covariance under the weak action and a small
complex linear spin source around $K$. Rooting at $x$, summing the
second marked position $y$, and then the other $k$ labels bounds the
order-$k$ contribution by

\[
\frac{2^{k+1}(k+2)^kD^{k+1}\varepsilon^k}{k!},
\qquad
\varepsilon=\max\{M\epsilon,\sup_x|t_x|\}.
\]

The sum is bounded when $\varepsilon$ is sufficiently small, by the
same factorial estimate. Hence, on a fixed smaller complex box,

\[
\sup_x\sum_y
\big|\partial_{t_x}\partial_{t_y}
       \log Ke^{A_a(u)+\sum_vt_v\sigma_v}\big|\le C.
\tag{FS12}
\]

These derivatives are analytic conditional covariances, not a
positivity statement about a complex law. Integrating the Hessian
along the line from $0$ to $t$, and using symmetry and
$2|t_xt_y|\le|t_x|^2+|t_y|^2$, gives

\[
\boxed{
\log K_{a,u}e^{\sum_{x\in I}t_x\sigma_x}
=\sum_{x\in I}t_xm_x^{a,u}+Q_{a,u}(t),
\qquad |Q_{a,u}(t)|\le C\sum_{x\in I}|t_x|^2,}
\quad m_x^{a,u}=K_{a,u}\sigma_x.
\tag{FS13}
\]

The conditional logarithms used here are justified by convergent
cumulant series. They agree near zero with the usual logarithms;
exponentiation and analytic continuation identify them with the
conditional partition functions throughout the small box, proving
zero-freeness there. The weighted first-label bound in FS7 permits
Schwartz truncations to pass to the limit. For homogeneous actions,
the anchored coefficients are stable once the boundary is beyond
$\ell(k+1)$; their geometric tails give the corresponding
infinite-volume conditional limits independently of $I$-boundary
conditions. No statement about rapid mixing of the retained critical
law $\nu$ is involved.

## 4. A growing finite compensation degree pays fixed strength

Define, for $p\ge2$,

\[
\begin{split}
C_{a,p}(u)&=\sum_{k=2}^p\kappa_k^K(A_a(u))/k!,\\
R_{a,p}(u)&=\log Ke^{A_a(u)}-C_{a,p}(u),\\
S_{a,p}(u)&=A_a(u)-C_{a,p}(u),\qquad
d\mu_{a,u}^{[p]}=\frac{e^{S_{a,p}(u)}}{\mu e^{S_{a,p}(u)}}d\mu.
\end{split}
\tag{FS14}
\]

FS7 gives, including variable $p$,

\[
\delta_{a,p}:=\|R_{a,p}(u)\|_\infty
\le C a^{-3}\frac{\zeta^{p+1}}{1-\zeta}.
\tag{FS15}
\]

The exact density comparison is

\[
\frac{d\mu_{a,u}^{[p]}}{d\Lambda_{a,u}}
=\frac{e^{R_{a,p}}}{\nu e^{R_{a,p}}}.
\tag{FS16}
\]

Both laws have conditional kernel $K_{a,u}$; only the retained
marginal differs. For real parameters with $\delta_{a,p}\le1$,

\[
\boxed{
\|\mu_{a,u}^{[p]}-\Lambda_{a,u}\|_{\rm TV}
\le C\delta_{a,p},\qquad
D(\mu_{a,u}^{[p]}\Vert\Lambda_{a,u})+
D(\Lambda_{a,u}\Vert\mu_{a,u}^{[p]})\le C\delta_{a,p}^2.}
\tag{FS17}
\]

The first estimate follows from the uniform density ratio. For the
second, interpolate the retained density by $e^{sR}$ and use
$\operatorname{Var}_{\nu_s}(R)\le\delta_{a,p}^2$. The conditional
kernels cancel in both entropy chain rules. These arguments concern
the complete spin laws.

For any desired $q>0$, one may choose a single degree for the entire
fixed parameter box,

\[
p_a=\max\left\{2,
\left\lceil\frac{(3+q)\log(1/a)}{\log(1/\zeta_*)}\right\rceil
\right\}.
\tag{FS18}
\]

Then $\delta_{a,p_a}=O(a^q)$, and FS17 gives $O(a^q)$ TV and
$O(a^{2q})$ two-way KL. The degree is independent of the observed
sources and of the action parameter inside the declared box.

The locality statement includes a norm budget. Expand each cumulant
into its connected ordered tuples and regard each summand as a
retained potential on the union of its supports and nearest
neighbors. A degree-$k$ potential has diameter at most
$2\ell(k+1)$. If a given site lies in that support, the first contact
anchor has at most $C(k+1)^3$ possible locations. The first-root
version of FS9 therefore gives, for a fixed positive $\kappa'$ small
enough,

\[
\sup_y\sum_{B\ni y}e^{\kappa'\operatorname{diam}B}
                 \|\mathcal C_{a,p;B}\|_\infty
\le C\sum_{k=2}^p(k+1)^3
       e^{2\kappa'\ell(k+1)}\zeta^k
\le C\epsilon^2.
\tag{FS19}
\]

Here $C_{a,p}=\sum_B\mathcal C_{a,p;B}$, with repeated supports
combined if desired. The bound is uniform in $a,p$ and in the
retained configuration. Constants in a potential can be assigned
the same geometric support. Thus finite compensation at $p_a$ has
microscopic range $O(\log(1/a))$, physical range tending to zero,
and a bounded exponential interaction norm. The untruncated
conditional pressure has the corresponding exponentially summable
interaction expansion. No claim of a ferromagnetic compensated
interaction is made.

The deterministic pressure must be separated correctly. If
$P_{a,p}=\mu C_{a,p}$ and $V_{a,p}=C_{a,p}-P_{a,p}$, then

\[
\log\mu e^{A_a-C_{a,p}}=O(\delta_{a,p}),\qquad
\log\mu e^{A_a-V_{a,p}}=P_{a,p}+O(\delta_{a,p}).
\tag{FS20}
\]

The two normalized laws are identical. The scalar term
$P_{a,p}$ can be of order $\epsilon^2a^{-3}$, and is not silently
discarded from an unnormalized generating function.

For a vanishing strength $\epsilon_a=a^\theta$, a fixed degree is
enough whenever

\[
\theta(p+1)>3,
\qquad \delta_{a,p}=O(a^{\theta(p+1)-3}).
\tag{FS21}
\]

This includes the preceding coefficient-$a$, degree-three estimate.
At a fixed nonzero strength, FS15 instead calls for a growing degree;
the old fixed-degree remainder is not a vanishing complete-law bound.

## 5. Homogeneous conditional means and slow profile freezing

Assume now that the contacts are all spin-flip even. For a constant
small vector $c$, let $K_c$ be the conditional Gibbs kernel on $I$
with those constant contact coefficients, at the same fixed retained
configuration. The anchored expansions above identify its unique
boundary-independent local limits. Define

\[
m_0^c=K_c\sigma_0,\qquad d_c=m_0^c-m_0
=\sum_{k\ge1}d_{c,k}.
\tag{FS22}
\]

The record $d_c$ is odd under global retained spin flip. Equations
FS9--FS11 show analyticity in the norm FS10 and, after decreasing
the parameter box if necessary,

\[
\|d_c\|_\kappa\le C\|c\|_\infty,\qquad
\|d_c-d_{c'}\|_\kappa\le C\|c-c'\|_\infty.
\tag{FS23}
\]

The second estimate follows either by termwise differentiation or
Cauchy bounds on a slightly larger box. In particular the real and
complex parameter families are precompact in the unweighted
oscillation norm used by QM16. This is a controlled quasilocal
family, rather than an arbitrary collection of bounded-norm records.

The inhomogeneous mean has the convergent series obtained from FS8
by inserting the actual coefficients at each contact center. In a
connected order-$k$ tuple touching $x$, every center is within
$\ell(k+1)$ of $x$. Replace each coefficient $u^\alpha(az)$ by
$u^\alpha(ax)$ and telescope the product. The resulting bound is
$Ca\|\nabla u\|_\infty k(k+1)$ times the same summable rooted
majorant with one coefficient removed. Summing over $k$ proves

\[
\boxed{
\sup_{x,\eta}|m_x^{a,u}(\eta)-m_x^{u(ax)}(\eta)|
\le Ca\|\nabla u\|_\infty.}
\tag{FS24}
\]

Thus its contribution to a magnetic source exponent is bounded
pointwise by
$C\|\nabla u\|_\infty |b_a|a^{-2}=O(a^{1/6})$.
This uses the actual same-mesh normalization. There is no assumed
critical decay rate in the profile-freezing step.

Let $\lambda$ be the continuous magnetic-amplitude functional on
the odd oscillation completion from QM2. Define

\[
Z(c)=1+\frac12\lambda_{d_c},\qquad
Z_u(r)=Z(u(r)).
\tag{FS25}
\]

This is an analytic function on the parameter box, with $Z(0)=1$.
For real parameters, the box can be chosen so that
$1/2\le Z(c)\le3/2$. The half factor is the previously proved
parity fraction, not a guessed continuum density. For Schwartz
$u$, both $Z_u$ and $1/Z_u$ are smooth bounded multipliers of
Schwartz tests, with $Z_u-1$ rapidly decaying.

## 6. Uniform matching when the local parameter varies in space

One needs more than applying QM16 to a different record at each
site. The following argument pays that step. For each fixed
Schwartz $f$ and each finite $p$,

\[
b_a\sum_{x\in I}f(ax)d_{u(ax)}(\tau_x\sigma)
-\frac12\Phi_a(f\lambda_{d_{u(\cdot)}})
\longrightarrow0\quad\text{in }L^p(\mu).
\tag{FS26}
\]

Choose a finite parameter net with mesh $\eta$. Partition the
sites according to the nearest net parameter. The associated
indicators are deterministic masks, so QM16 applies separately to
each of the finitely many fixed records. The error in replacing a
parameter by its net point has coordinate oscillations bounded by
$C\eta e^{-\kappa|y|_\infty}$, by FS23. The original odd
oscillation comparison therefore bounds the smeared error by
$C_p\eta\sqrt M$, uniformly in the site partition. The corresponding
amplitude replacement has the same bound because
$|\lambda_{d_c}-\lambda_{d_{c'}}|\le A(d_c-d_{c'})$.
First let $a\to0$ at fixed net, then let $\eta\to0$.

This first yields the masked spin sum with coefficient
$\lambda_{d_{u(ax)}}$. Apply the exact parity-fraction argument
QM18--QM19 to the smooth Schwartz profile
$f(r)\lambda_{d_{u(r)}}$. Its seminorms are uniformly controlled
by the analytic bounds, giving FS26. The same argument is uniform
on compact action-parameter sets and for bounded Schwartz profile
families with the stated derivative bounds.

All fields used in this argument have the required original-state
exponential envelopes. For instance, the coordinate oscillations
of an inhomogeneous odd sum are bounded by

\[
c_y\le C|b_a|\sum_x|f(ax)|e^{-\kappa|x-y|_\infty}.
\]

Association and the original odd comparison bound its exponential
moment by that of $\sum_y c_y\sigma_y$. The same-mesh M0 estimate
and the summable exponential kernel bound the latter uniformly.
This proves exponential uniform integrability without a covariance
claim for the changed spin law. Consequently FS26 also permits
insertion into every fixed original magnetic exponential-source
experiment, uniformly on complex source compact sets.

## 7. Complete magnetic transport at fixed small strength

For every fixed magnetic source family, the exact nonlinear kernel
and its finite compensated approximation satisfy

\[
\boxed{
\begin{split}
\Lambda_{a,u}e^{\Phi_a(H_z)}
&=\mu e^{\Phi_a(Z_uH_z)}+o(1),\\
\mu_{a,u}^{[p_a]}e^{\Phi_a(H_z)}
&=\mu e^{\Phi_a(Z_uH_z)}+o(1).
\end{split}}
\tag{FS27}
\]

The convergence is uniform on the declared compact action boxes and
arbitrary fixed complex magnetic source balls. Every fixed mixed
source derivative is included. Fixed action-parameter derivatives
are also included on smaller boxes, using the analytic extensions
and choosing $p_a$ uniformly over the larger box.

Here is the complete error passage. FS13 first removes the
conditional fluctuation in the observed field with error
$O(b_a^2a^{-3})$, leaving its conditional mean. FS24 replaces that
mean by the locally frozen homogeneous mean with pointwise error
$O(|b_a|a^{-2})$. FS26 then replaces the additional odd record by
its amplitude projection, with a qualitative error $\rho_a\to0$.
Exponential envelopes pay these operations under the original
$\nu$, not under an unproved source comparison for a new marginal.

For completeness, the original conditional mean and the full
original source can be interchanged here without losing a square
root. If $Y_0=K\Phi_a(H_z)$ and
$c(r)=\lambda_{d_{u(r)}}/2$, then, conditionally on $\eta$,
both
$\mu e^{Y_0+\Phi_a(cH_z)}$ and
$\mu e^{\Phi_a((1+c)H_z)}$ have the same linear conditional
exponent. Their conditional log remainders differ by at most
$Cb_a^2a^{-3}$, by FS13 at $u=0$. Therefore the total error for
the exact kernel is bounded by

\[
\rho_a+C\{|b_a|a^{-2}+b_a^2a^{-3}\}
=\rho_a+O(a^{1/6}).
\tag{FS28}
\]

The finite compensated law inserts the uniform retained factor
$e^{R}/\nu e^R=1+O(\delta_{a,p_a})$ before the same original-state
source estimate. Its error is consequently
$\rho_a+O(a^{1/6}+a^q)$. This is a direct bound for unbounded
source exponentials, not a deduction from total variation alone.
Cauchy estimates on larger compact boxes supply the stated
derivatives. No matching error is multiplied by a divergent factor.

The multiplier $Z_u$ is invertible on the chosen real box.
Thus replacing an observed test $f$ by $f/Z_u$ recovers the original
complete magnetic experiment asymptotically. This is a field
redefinition under a specified conditional deformation, not a
construction of a critical surface or of the required conformal
limit.

For spin-even actions whose strength tends to zero, a stronger
quantitative consequence avoids qualitative matching altogether.
The inhomogeneous influence bound after FS11 makes the additional
conditional mean an odd field with oscillation budget $C\epsilon_a$.
Comparing the two conditional source logarithms directly gives

\[
\mu_{a,u_a}^{[p]}e^{\Phi_a(H_z)}
-\mu e^{\Phi_a(H_z)}
=O\!\left(\epsilon_a+b_a^2a^{-3}
                       +a^{-3}\zeta_a^{p+1}\right).
\tag{FS29}
\]

In particular every $\theta>0$ is allowed at
$\epsilon_a=a^\theta$, provided $\theta(p+1)>3$. At fixed small
nonzero strength, FS27 retains the generally nonconstant amplitude
instead. This is the actual difference between the two regimes.

## 8. An explicit nontrivial amplitude and microscopic separation

Take the single even contact

\[
N_x=\frac{\xi_x\sigma_{x+e_1}}{q_x},\qquad x\in I.
\tag{FS30}
\]

Conditionally these actions are independent-site field changes,
even at fixed strength. For a homogeneous coefficient $c$,

\[
m_0^c=\tanh\!\left(h_0+
                 c\frac{\sigma_{e_1}}{q_0}\right),\qquad
\left.\partial_c d_c\right|_{c=0}=\sigma_{e_1}.
\tag{FS31}
\]

The inherited amplitude of a translated spin is one. Thus

\[
Z(c)=1+\frac c2+O(c^2).
\tag{FS32}
\]

To make the nonvanishing assertion precise, select the **actual**
positive-bump variance normalization
$b_a=\operatorname{Var}_\mu(\sum_x\rho(ax)\sigma_x)^{-1/2}$,
where $\rho\ge0$ is nonzero and compactly supported. Choose a smooth
compact action profile equal to the constant $c$ on a neighborhood
of $\operatorname{supp}\rho$. The original variance is exactly one.
FS27 and its second derivative give

\[
\operatorname{Var}_{\Lambda_{a,u}}\Phi_a(\rho)
\longrightarrow Z(c)^2,
\qquad
\operatorname{Var}_{\mu_{a,u}^{[p_a]}}\Phi_a(\rho)
\longrightarrow Z(c)^2.
\tag{FS33}
\]

The means vanish by spin-flip symmetry. For sufficiently small
nonzero $c$, this limit differs from one. M0 alone would permit a
vanishing magnetic experiment, so the variance normalization is
essential to this nonvanishing example.

The same example also gives a strong microscopic separation. For
$u(x)=\epsilon v(x)$ with nonzero real compact profile $v$, the
conditional Bernoulli fields differ by
$u(ax)\sigma_{x+e_1}/q_x$. Both the original and changed fields stay
in a fixed bounded interval. Their one-site Hellinger affinity is
at most $1-c_0u(ax)^2$, uniformly in the retained configuration:
the probability difference is bounded below by a constant times
$|u(ax)|$, and Bernoulli affinity has a quadratic deficit there.
Conditional independence and the common retained marginal imply

\[
\operatorname{Aff}(\mu,\Lambda_{a,u})
\le\exp\!\left[-c_0\sum_{x\in I}u(ax)^2\right]
\le e^{-c\epsilon^2a^{-3}}.
\tag{FS34}
\]

Since $\|P-Q\|_{\rm TV}\ge1-\operatorname{Aff}(P,Q)$,

\[
\|\mu_{a,u}^{[p]}-\mu\|_{\rm TV}
\ge1-e^{-c\epsilon^2a^{-3}}-C\delta_{a,p}.
\tag{FS35}
\]

The exact-kernel relative entropies are separately between
$c\epsilon^2a^{-3}$ and $C\epsilon^2a^{-3}$, by the conditional
Bernoulli entropy chain rule. No TV conclusion is inferred merely
from those entropy lower bounds. The entire compensated law can
therefore be close to the normalized kernel, remain far from the
original microscopic law, and have exactly the amplitude-adjusted
magnetic experiment in FS27.

## 9. An odd-contact crossover produces a finite field translation

This section is a separate explicit product-kernel example, not an
extension of the spin-even amplitude theorem to arbitrary mixed
fixed-strength contacts. Use the same actual positive-bump variance
normalization as in Section 8. The original infrared bound and the
adopted variance lower bound give

\[
c a^{5/2}\le b_a\le C a^{13/6},\qquad
\epsilon_a:=\frac{a^3}{b_a},\qquad
c' a^{5/6}\le\epsilon_a\le C'a^{1/2}.
\tag{FS36}
\]

For a fixed real Schwartz $w$, let

\[
A_{a,t}=t\epsilon_a\sum_{x\in I}w(ax)\xi_x.
\tag{FS37}
\]

The exact normalized kernel is product, with conditional means
$\tanh(h_x+t\epsilon_aw(ax))$. Let

\[
D_{a,t}(f)=b_a\sum_{x\in I}f(ax)
\mu\!\left[\tanh(h_x+t\epsilon_aw(ax))-m_x\right].
\tag{FS38}
\]

This is the exact finite-mesh deterministic mean shift. Under the
exact normalized law $\Lambda_{a,t}$,
$\Lambda_{a,t}\Phi_a(f)=D_{a,t}(f)$, since the retained spins keep
their original mean zero.

For every fixed action-parameter ball and every fixed complex
magnetic source ball,

\[
\boxed{
\Lambda_{a,t}e^{\Phi_a(H_z)-D_{a,t}(H_z)}
=\mu e^{\Phi_a(H_z)}+O(a).}
\tag{FS39}
\]

To see the rate, split
$d_s(\eta)=\tanh(h_0+s)-m_0$ into its odd and even parts in
the retained spins. The odd part starts at order $s^2$ and is a
fixed-local odd record with oscillation norm $O(s^2)$. The even
part starts with $s q_0$. After subtracting its exact original
mean, it is a finite linear combination of centered local-even
records, with coefficients $O(s)$. This uses only the finite
six-neighbor alphabet and is uniform for small complex $s$.

Consequently the extra conditional source exponent after FS38 has
the original-state exponential-weighted bound

\[
O\!\left(\epsilon_a^2+
                   |b_a|\epsilon_a a^{-2}\right)=O(a).
\tag{FS40}
\]

The first term uses the odd envelope. The second is a small
coefficient multiplying the established $a^2$ local-even Laplace
fields; here $b_a\epsilon_a a^{-2}=a$ exactly. Comparing the two
conditional magnetic logarithms adds only
$O(b_a^2a^{-3})=O(a^{4/3})$, by FS13. Original-state Hölder bounds
give FS39, and Cauchy estimates pay all fixed source and action
derivatives. The deterministic shift is subtracted before this
argument; no large uncentered even field is put in the Laplace bound.

Writing $\bar q=\mu q_0>0$, spin-flip symmetry and Taylor expansion
give $\mu d_s=\bar q s+O(s^3)$. Thus

\[
D_{a,t}(f)=t\bar q\,a^3\sum_{x\in I}f(ax)w(ax)
              +O(\epsilon_a^2)
=\frac{t\bar q}{2}\int fw+O(a).
\tag{FS41}
\]

Compensation through degree seven suffices at this scale:

\[
\|R_{a,7}\|_\infty
\le C a^{-3}\epsilon_a^8=O(a).
\tag{FS42}
\]

Therefore $\mu_{a,t}^{[7]}$ has $O(a)$ TV and $O(a^2)$ two-way
KL distance from $\Lambda_{a,t}$, and satisfies FS39 with the same
$O(a)$ error after the exact shift FS38. The unbounded-source
comparison is again proved using the uniform retained density and
the centered exponential budgets, rather than TV alone. Since
this example is conditionally a product, every cumulant counterterm
is a sum of one-star functions; its microscopic range is fixed even
at degree seven.

The action has thus moved the original magnetic field by a finite
deterministic distribution while leaving its centered magnetic
experiment unchanged asymptotically. A source tilt would in general
change the centered fluctuations as well; FS39 is not such a tilt.

### Joint magnetic/local-even transport is triangular

The thermal effect has a precise description even though it need
not vanish. Keep the normalization and odd contact action of this
section, and put

\[
r_a=\frac{a^5}{b_a^2},\qquad
\frac{a^2\epsilon_a}{b_a}=\frac{\epsilon_a^2}{a}=r_a,
\qquad \epsilon_a^2=a r_a,\qquad 0\le r_a\le C.
\tag{FS43}
\]

No convergence or vanishing of $r_a$ is assumed. Let $F$ be any
fixed bounded local even record, with full-anchor field
$\mathcal E_a^F(h)=a^2\sum_xh(ax)(F_x-\mu F)$.

There are two local anchor phases. Write
$I_p=\{y:y_1+y_2+y_3=p\bmod2\}$ and let $K^{(p)}$ integrate
$I_p$, so a field anchored at a site of parity $p$ uses that relative
conditional kernel. Let $K_s^{(p)}$ shift the conditional field at
every integrated site near the support of $F_0$ by the same number
$s$. Define the fixed local records

\[
\begin{split}
G_{F,p}&=\left.\partial_sK_s^{(p)}F_0\right|_{s=0}
=\sum_{y\in I_p}q_yK^{(p)}\partial_yF_0,\\
Q_{F,p}&=\left.\tfrac12\partial_s^2K_s^{(p)}F_0\right|_{s=0}\\
&=-\sum_{y\in I_p}m_yq_yK^{(p)}\partial_yF_0
 +\sum_{\substack{y<z\\y,z\in I_p}}
       q_yq_zK^{(p)}\partial_y\partial_zF_0.
\end{split}
\tag{FS44}
\]

Only sites in the support of $F_0$ occur. The record $G_{F,p}$ is
odd and $Q_{F,p}$ is even under global spin flip. Set

\[
\kappa_F=\tfrac12(\lambda_{G_{F,0}}+\lambda_{G_{F,1}}),
\qquad \tau_F=\tfrac12(\mu Q_{F,0}+\mu Q_{F,1}).
\tag{FS45}
\]

These half factors are the full-anchor phase averages. For a
parity-anchored probe use only its phase with its factor $1/2$.
The exact finite-mesh even mean shift is

\[
D_{a,t}^{F}(h)=a^2\sum_xh(ax)
       \mu[(K_{a,t}-K)F_x]
=\Lambda_{a,t}\mathcal E_a^F(h).
\tag{FS46}
\]

Expansion of the finitely many conditional means in $F$ gives

\[
D_{a,t}^{F}(h)
=t^2r_a\tau_F\int w^2h+O(a).
\tag{FS47}
\]

The remainder is uniform for the fixed parameter and Schwartz
budgets. The exact shift FS46 may be used before taking any limit.

For finitely many such fields, in the established small complex
local-even source neighborhood and every fixed complex magnetic
source ball, one has

\[
\boxed{
\begin{split}
&\Lambda_{a,t}\exp\!\left\{
\Phi_a(H_z)-D_{a,t}(H_z)
 +\sum_\beta s_\beta[
      \mathcal E_a^{F_\beta}(h_\beta)-D_{a,t}^{F_\beta}(h_\beta)]
\right\}\\
&\quad=\mu\exp\!\left\{
\Phi_a\!\left(H_z+t r_a
       \sum_\beta s_\beta\kappa_{F_\beta}w h_\beta\right)
 +\sum_\beta s_\beta\mathcal E_a^{F_\beta}(h_\beta)
\right\}
 +O(a)+r_a\rho_a,
\qquad \rho_a\longrightarrow0.
\end{split}}
\tag{FS48}
\]

The same identity holds for the seventh-order compensated law.
All fixed magnetic/even source derivatives are included. The
matching modulus can be chosen uniformly on the declared parameter
boxes. Because $r_a$ is bounded, it is not an amplified qualitative
error. Thus centered magnetic fields are unchanged, while centered
even fields acquire the specified magnetic contribution. The
corresponding triangular field transformation is invertible by
subtracting that contribution from the centered even probes.

Here are the complete error budgets behind FS47--FS48. At an anchor
of phase $p$, the first two conditional responses of $F$ are
$t\epsilon_aw(ax)G_{F,p}$ and
$t^2\epsilon_a^2w(ax)^2Q_{F,p}$. Freezing the profiles at the
anchor is justified by Taylor expansion at the finitely many
integrated sites. In the $a^2$ smeared field:

- The first response equals $t r_a$ times a $b_a$-normalized
  local-odd field. Its phase-averaged matching coefficient is
  $\kappa_F$, and its first profile error costs $O(a r_a)$ by the
  original odd envelope.
- The quadratic mean is FS47. Its centered part costs
  $O(\epsilon_a^2)$ by the original local-even Laplace bound;
  its profile errors cost $O(\epsilon_a^2)$ even in supremum norm.
- The cubic response is odd and costs
  $O(r_a\epsilon_a^2)$ by the original magnetic normalization.
  The fourth-order and higher remainder costs
  $O(\epsilon_a^4/a)=O(r_a\epsilon_a^2)$ in supremum norm.

By FS43 all displayed errors are $O(a)$. Their exponential-weighted
versions follow from the original odd and local-even envelopes;
all local supports are fixed. The uncentered cubic mean is zero by
spin-flip symmetry. The second-order lattice Riemann-sum error and
the fourth-order mean error are also $O(a)$, proving FS47.

It remains to pay the conditional source fluctuations. For any
fixed joint source $X=\Phi_a(H)+\sum_\beta s_\beta
\mathcal E_a^{F_\beta}(h_\beta)$, the local summands under either
conditional product kernel have bounded dependency degree and
coefficients of order $b_a+a^2$. Consequently

\[
\log K_{a,t}e^X-K_{a,t}X=O_\infty(a),\qquad
\log Ke^X-KX=O_\infty(a).
\tag{FS49}
\]

For real action parameters this is the ordinary bounded
dependency-graph series. Its uniform complex extension follows
equally by expanding about the original product law with the small
odd contact coefficient included, as in FS12. Thus Cauchy bounds
are available on slightly larger action/source boxes.

After FS40 and the preceding thermal expansion, the remaining
source is the original retained mean plus the bounded odd field
in the first bullet. Apply masked odd matching and then interchange
original conditional means with the corresponding full original
sources using FS49. The extra magnetic source in FS48 lies in a
fixed compact set because $r_a$ is bounded. The joint source box
keeps the fixed Hölder reserve already required for the original
magnetic/even envelopes; no new source-dependent smallness condition
on $r_a$ is imposed. Original-state Hölder estimates complete the
comparison. The retained factor of
the seventh-order law differs uniformly from one by $O(a)$, so the
same argument proves its unbounded-source comparison directly.

If the stronger condition $r_a\to0$ is available, matching can be
bypassed: the whole first odd field and quadratic mean have
original-source size $O(r_a)$. Hence, after the magnetic shift,
the unshifted local-even experiment satisfies

\[
\Lambda_{a,t}\exp\!\left\{\Phi_a(H)-D_{a,t}(H)
             +\sum_\beta s_\beta\mathcal E_a^{F_\beta}(h_\beta)\right\}
=\mu\exp\!\left\{\Phi_a(H)
             +\sum_\beta s_\beta\mathcal E_a^{F_\beta}(h_\beta)\right\}
 +O(r_a+a),
\tag{FS50}
\]

again including the seventh-order law and all fixed source
derivatives. This condition is not established unconditionally.

For example, for a full oriented bond
$F_0=\sigma_0\sigma_{e_j}$, the two phases give
$G_{F,0}=q_0\sigma_{e_j}$,
$G_{F,1}=\sigma_0q_{e_j}$ and the corresponding
$Q_{F,0}=-m_0q_0\sigma_{e_j}$,
$Q_{F,1}=-\sigma_0m_{e_j}q_{e_j}$. Translation and reflection
therefore identify the explicit coefficients

\[
\kappa_F=\lambda_{q_0\sigma_{e_j}},\qquad
\tau_F=-\mu(m_0q_0\sigma_{e_j}).
\tag{FS51}
\]

No sign or numerical value of these coefficients, and no limit of
$r_a$, is assigned. FS48 retains them as specified original-model
quantities rather than treating the even probes as automatically
preserved.

## 10. Provenance, relation to parallel work, and remaining scope

The finite-degree conditional compensation and complete-law density
identity come from [CC11--CC18][compensation]; FS15--FS19 add the
fixed-strength degree/range/norm budgets. The anchored conditional
mean and Hessian estimates are new applications of the explicitly
identified joint tree bound. [QM16--QM24][matching] already develops
the magnetic matching of controlled quasilocal mean changes under
the original retained law. The new step here pays an overlapping
nonlinear conditional kernel, produces that controlled family at
fixed small strength, freezes its spatial coefficients, and supplies
a finite local compensated action realizing its experiment.

Session 8's [affine score crossover][affine] was consulted at the
starting revision (blob `7dc44e6933125f632bb6dd51c495205cd9cd5de3`).
Its actual critical quartic odd/even affine action produces a finite
magnetic **source tilt** at a variance-selected strength. FS39 is
an original hard-spin conditional **field translation**, with its
retained marginal fixed. Neither statement is substituted for the
other. Session 2's [local correction][local-correction] (blob
`bc74d3103e158f95e5b38c9797489adcfd368b3e`) constructs exact original
block kernels through a corrected finite-record reference; that
mechanism is a scope comparison, not an input to these cumulant
bounds.

The companion [even contact response range][range] identifies the
finite-dimensional range of actual scalar-source translations at
coefficient $a$. Its fixed-local Gram criterion does not assert
local-even source preservation at the fixed strength used in FS27.
The explicit intermediate-scale triangular comparison FS48 uses the
original [local-even Laplace bound][laplace] and bounded $r_a$;
it does not extend to arbitrary fixed-strength even experiments.
Conversely the analytic magnetic multiplier here does not choose a
thermal matching coefficient or a raw stress normalization.

All strengths in the fixed-strength theorem are restricted to an
explicitly small dictionary-dependent box. Arbitrary order-one
deformations, arbitrary previous changes to the retained marginal,
and simultaneous unnormalized contacts centered on both lattice
parities are not covered. The original signed retained-plus-boundary
stress gate and the complete conformal-limit proposition remain open.

[compensation]: compensated-contact-actions.md
[moderate]: moderate-contact-tilts.md
[matching]: quasilocal-odd-matching.md
[laplace]: even-core-laplace-control.md
[range]: even-contact-response-range.md
[affine]: ../../critical-3d-ising-conformal-limit-phase-2-session-8/work/affine-score-magnetic-crossover.md
[local-correction]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-local-correction.md
[cumulants]: https://arxiv.org/pdf/1304.2934v4
