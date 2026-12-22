# Odd matching in the summable-oscillation completion

Date: 2026-10-28 (America/Los_Angeles). Fourth exploration batch. The complete session-9
`ENTRY.md` was reread. This is a new continuity argument using the
inherited fixed-local projection and odd oscillation comparison;
neither underlying theorem is reproved. No independent review or
literature-priority claim is made.

**Seventh-batch continuation.** [Growing contact replacement](growing-contact-replacement.md)
gives a separate susceptibility-budget comparison for conditional boundary
predictors whose supports grow. The spin predictor tends uniformly to zero
as its block grows, while its fixed-record magnetic amplitude remains one.
It is therefore not precompact in the summed-oscillation norm used here.
The broader strong replacement and narrower nonlinear-source windows do
not assert a uniform rate for arbitrary bounded oscillation-norm families.

**Eighth-batch continuation.** [The linear stress reduction](stress-linear-reduction.md)
exhibits a fixed odd vector of zero magnetic amplitude multiplied by $a^{-1}$.
The qualitative matching below cannot remove that factor. [Surface Poisson
contact bounds](surface-poisson-contact-bounds.md) instead pay an explicit finite
contact replacement and its coefficient norms at a growing logarithmic radius,
leaving a precise boundary-source estimate. No rate for the remaining predictor
or uniform matching for an uncontrolled growing family is inferred.


**Ninth-batch continuation.** [Fixed-strength contact transport](fixed-strength-contact-transport.md)
constructs an analytic family of conditional mean changes with exponential
oscillation tails from anchored connected cumulants. It pays spatially varying
parameters before using the matching below and realizes the resulting magnetic
amplitude map by finite local compensation. [The stress-vector polynomial](stress-vector-chain-defect.md)
still has a derivative-scale obligation; its first and third FK colors are not
removed by qualitative matching. Their full-spin projections need not be local.


## 1. Result and the normalization kept fixed

Let $\mu$ be the specified critical free nearest-neighbor Ising state
on $\mathbb Z^3$. For a real continuous function $O$ on the compact
spin space, define

\[
\delta_iO=\frac12\sup_{\sigma}|O(\sigma^{i,+})-O(\sigma^{i,-})|,
\qquad A(O)=\sum_i\delta_iO.
\tag{QM1}
\]

Consider odd quasilocal $O$, meaning that $O(-\sigma)=-O(\sigma)$,
$O$ is continuous in the product topology, and $A(O)<\infty$.
There is a unique continuous linear extension of the fixed-local
spin projection, denoted $\lambda_O$, with

\[
|\lambda_O|\le A(O),\qquad \lambda_{\sigma_0}=1.
\tag{QM2}
\]

Use the same original magnetic normalization throughout:

\[
\Phi_a(g)=b_a\sum_xg(ax)\sigma_x,\qquad
\Psi_a(O,g)=b_a\sum_xg(ax)O_x.
\]

Assume the one-bump bound $\mu[\Phi_a(\rho)^2]\le M$ for one fixed
nonzero nonnegative $\rho\in C_c^\infty$, and
$b_a^2a^{-3}\to0$ on the mesh set in question. Then, for every
fixed Schwartz $g$ and finite $p\ge1$,

\[
\boxed{\Psi_a(O,g)-\lambda_O\Phi_a(g)\longrightarrow0
\quad\text{in }L^p(\mu).}
\tag{QM3}
\]

The convergence is uniform over every $A$-precompact family of such
records. Thus a mesh-dependent record $O_a$ in one such family is
allowed, with its possibly varying coefficient $\lambda_{O_a}$.
Uniformly bounded exponential oscillation tails give a concrete
sufficient compactness condition.

The premise holds unconditionally at the fixed-bump variance
normalization $b_R=V_R^{-1/2}$, $a=R^{-1}$: the actual lower
two-point bound gives $b_R^2R^3=O(R^{-1})$. More generally the same
lower bound makes $b_a^2a^{-3}\to0$ follow from the displayed M0
premise. These facts and the extension of one bump to all Schwartz
tests are already recorded in [matched scalar response][matched].
No new normalization is selected for different records or tests.

The conclusion is a smeared-field projection. We do **not** claim
that the pointwise far-correlation ratio theorem extends to every
summable-oscillation record, or that bounded $A(O_a)$ alone gives
uniform matching for arbitrary growing supports.

## 2. The two inherited inputs

The frozen [fixed-local projection theorem][local] gives a linear,
translation-invariant coefficient $\lambda_O$ for each fixed local
odd $O$. Its residual $\widehat O=O-\lambda_O\sigma_0$ satisfies

\[
\mu[\widehat O_0\widehat O_x]=o(G(x)),\qquad
|\mu[\widehat O_0\widehat O_x]|\le C_OG(x),
\tag{QM4}
\]

uniformly in direction. The source derives this from the stated
three-dimensional current mixing and local IIC theorem, without
assuming a critical exponent. Section 3 of [matched scalar
response][matched] records its same-normalization field passage.

The frozen [odd oscillation comparison][oscillation], Sections 4--5,
gives, for local odd $O$ and real summable weights $u_x$,

\[
\mathbb E\exp\!\left(t\sum_xu_xO_x\right)
\le\exp\!\left[\frac{t^2A(O)^2}{2}
                     \sum_{x,y}|u_xu_y|G(x-y)\right],
\tag{QM5}
\]
\[
\left\|\sum_xu_xO_x\right\|_p
\le C_pA(O)\left[\sum_{x,y}|u_xu_y|G(x-y)\right]^{1/2},
\qquad C_2=1.
\tag{QM6}
\]

That source already proves $|\lambda_O|\le A(O)$ for local $O$.
An equivalent normalization argument is useful here: at the
variance-normalized positive reference bump, (QM6) bounds
$\|\Psi_R(O,\rho)\|_2$ by $A(O)$, while fixed-local matching and
$\|\Phi_R(\rho)\|_2=1$ give the same inequality for $|\lambda_O|$.
Thus this bound does not depend on any matching rate.

## 3. Fair-outside truncations converge in the required norm

Let $\Lambda_L=\{i:|i|_\infty\le L\}$. Define

\[
O_L(\sigma)=\mathbb E_{\mathrm{fair},\,\Lambda_L^c}
                    O(\sigma_{\Lambda_L},\eta_{\Lambda_L^c}).
\tag{QM7}
\]

The averaging here is an auxiliary independent fair-spin product
measure. It is not a conditional expectation under $\mu$ and does
not alter the Ising law. The resulting record is local and odd.
For $T_L(O)=\sum_{i\notin\Lambda_L}\delta_iO$,

\[
\|O-O_L\|_\infty\le2T_L(O),\qquad
\delta_iO_L\le\delta_iO\,\mathbf1_{i\in\Lambda_L},\qquad
\delta_i(O-O_L)\le2\delta_iO.
\tag{QM8}
\]

To prove the first estimate, telescope finite outside changes and
then pass to the limit by continuity; averaging the resulting
uniform bound proves it for (QM7). The oscillation estimate follows
by averaging coordinate differences. For each fixed $i$,
$\delta_i(O-O_L)\le\|O-O_L\|_\infty\to0$. Dominated summation
using the last inequality in (QM8) yields

\[
\boxed{A(O-O_L)\longrightarrow0.}
\tag{QM9}
\]

There is also the elementary quantitative bound

\[
A(O-O_L)\le(2|\Lambda_L|+1)T_L(O).
\tag{QM10}
\]

For example, if $\sum_i e^{c|i|_\infty}\delta_iO\le K$, then

\[
A(O-O_L)\le CK(1+L)^3e^{-cL}.
\tag{QM11}
\]

A pointwise envelope $\delta_iO\le K_0e^{-\alpha|i|_1}$ implies
this bound with, for example, $c=\alpha/2$ and $K=CK_0$.

On continuous odd functions $A$ is a norm: telescoping a global
spin reversal gives $\|O\|_\infty\le A(O)$. A sequence Cauchy
in $A$ therefore has a uniform continuous odd limit; Fatou on its
coordinate oscillations shows convergence in $A$ as well. Together
with (QM9), this identifies the stated class with the $A$-norm
completion of local odd records.

The inherited bound $|\lambda_O|\le A(O)$ consequently gives the
unique extension (QM2), with $\lambda_O=\lim_L\lambda_{O_L}$.
Linearity and invariance under fixed lattice translations and cubic
symmetries extend by continuity. The operator norm is exactly one
because $A(\sigma_0)=\lambda_{\sigma_0}=1$.

Finally, uniform convergence at each fixed mesh permits passing
(QM5)--(QM6) from $O_L$ to $O$. In particular, for
$Q_a^+(g)=b_a^2\sum_{x,y}|g(ax)g(ay)|G(x-y)$,

\[
\boxed{\|\Psi_a(O-O_L,g)\|_p
\le C_pA(O-O_L)\sqrt{Q_a^+(g)}.}
\tag{QM12}
\]

M0 supplies $Q_a^+(g)\le C_{g,\rho}M$ on the same meshes.

## 4. Masked matching and uniformity on compact families

Let $m=(m_x)$ be any real array with $|m_x|\le1$. Write

\[
\Psi_{a,m}(O,g)=b_a\sum_xm_xg(ax)O_x,\qquad
\Phi_{a,m}(g)=b_a\sum_xm_xg(ax)\sigma_x.
\tag{QM13}
\]

For a fixed local $O$, the near/far split using (QM4) gives

\[
\sup_{|m|\le1}
\|\Psi_{a,m}(O,g)-\lambda_O\Phi_{a,m}(g)\|_2^2
\le C_g\left[M\epsilon_O(L)
 +C_Ob_a^2a^{-3}(1+L)^3\right],
\tag{QM14}
\]

where $\epsilon_O(L)\to0$ is the far-covariance modulus from (QM4).
The masks disappear under absolute values. The near sum uses
$\sum_x|g(ax)g(a(x+z))|\le C_ga^{-3}$, independently of $z$;
the far sum is at most $\epsilon_O(L)Q_a^+(g)$. First take
$a\to0$ at fixed $L$, then $L\to\infty$. Uniform higher moments
from (QM6), applied to $\widehat O$ with
$A(\widehat O)\le2A(O)$, upgrade this to every finite $L^p$,
uniformly over all masks.

Define the linear residual map
$\mathcal R_{a,m}^gO=\Psi_{a,m}(O,g)-\lambda_O\Phi_{a,m}(g)$.
Equations (QM2), (QM6), and $|m|\le1$ give

\[
\sup_{a,m}\|\mathcal R_{a,m}^gO\|_p
\le C_{p,g,\rho}\sqrt M\,A(O).
\tag{QM15}
\]

Density (QM9) now proves (QM3), including its masked version, for
every record in the completion. A finite $A$-net and (QM15) give
the stronger statement

\[
\boxed{
\sup_{O\in\mathcal K}\sup_{|m|\le1}
\|\Psi_{a,m}(O,g)-\lambda_O\Phi_{a,m}(g)\|_p\longrightarrow0
\quad\text{for every $A$-precompact $\mathcal K$.}}
\tag{QM16}
\]

Uniform weighted exponential oscillation bounds imply this
precompactness: (QM11) uniformly approximates the family by
bounded subsets of one finite-dimensional local-odd space. More
generally, uniformly bounded $A$ and uniformly vanishing tails
$T_L(O)$ suffice. Indeed, at a fixed smaller radius $J<L$,
$A(O-O_L)\le2|\Lambda_J|T_L(O)+2T_J(O)$; first let $L$ grow,
then $J$ grow, uniformly over the family.

No rate for the local current-mixing modulus has been supplied.
Even under exponential tails, (QM16) is qualitative: taking a
growing truncation radius of order $\log(1/a)$ does not create a
matching rate. Uniformly bounded $A$ without precompactness is
insufficient; drifting translates and macroscopic block averages
are not covered by (QM16).

## 5. The exact parity fraction

Let $E,O$ denote the two lattice parities, and write
$\Phi_{a,E},\Phi_{a,O}$ for their masked spin sums. The fixed local
record $J=\sigma_0-\sigma_{e_1}$ has $\lambda_J=0$. With
$g_{-a}(z)=g(z-ae_1)$, exact reindexing gives

\[
\Psi_{a,E}(J,g)=\Phi_{a,E}(g)-\Phi_{a,O}(g_{-a}).
\tag{QM17}
\]

The left side tends to zero in every finite $L^p$ by (QM14).
The difference $\Phi_{a,O}(g_{-a}-g)$ is $O(a\sqrt M)$ in $L^p$
by (QM6) for the spin and the translated-cube Schwartz bound.
Hence

\[
\Phi_{a,E}(g)-\tfrac12\Phi_a(g)\to0,\qquad
\Phi_{a,O}(g)-\tfrac12\Phi_a(g)\to0.
\tag{QM18}
\]

Combining this with (QM16), for either parity $I$,

\[
\boxed{
\sup_{O\in\mathcal K}
\left\|b_a\sum_{x\in I}g(ax)O_x
             -\frac{\lambda_O}{2}\Phi_a(g)\right\|_p\to0.}
\tag{QM19}
\]

The factor $1/2$ is thus proved with the exact parity mask; it is
not inserted as a Riemann-density heuristic. The full error remains
qualitative, because the first term in (QM17) has no claimed rate.

For each fixed collection of magnetic fields, (QM16)--(QM19) also
pay mixed polynomial insertions and entire magnetic-source
insertions. Cauchy--Schwarz uses the $L^2$ residual and the inherited
Gaussian exponential envelope; Cauchy's formula then gives every
fixed source derivative. The same envelopes permit replacing an
odd insertion inside an exponential: its residual tends to zero
in $L^2$, while exponentials of the original and replacement
insertions have uniformly bounded $L^2$ norms on fixed source balls.

## 6. Application to session 8, under the original law only

The actual [session-8 conditional theorem][conditional], read in
full, gives at zero background

\[
\|d_{g,i}\|_\infty\le C\epsilon_g,
\qquad \operatorname{osc}_y d_{g,i}
\le C\epsilon_g e^{-\alpha|i-y|_1},
\qquad d_{g,i}(-\eta)=-d_{g,i}(\eta).
\tag{QM20}
\]

Apply the present result when the conditional kernels come from a
homogeneous translation-covariant interaction in infinite volume.
Choose the hidden parity $I$ to contain zero and define the
full-spin record $O_g(\sigma)=d_{g,0}(\sigma_{I^c})$. Translation
covariance under parity-preserving shifts gives
$d_{g,i}(\sigma_{I^c})=(O_g)_i(\sigma)$ for $i\in I$.
The mathematical translates at the other parity need not be
interpreted as the same conditional kernel.

Uniform constants in (QM20), with bounded $\epsilon_g$, put these
records in an $A$-precompact family. Moreover

\[
A(O_g)\le C\epsilon_g,
\qquad |\lambda_{O_g}|\le C\epsilon_g.
\tag{QM21}
\]

Thus for any mesh-dependent choice $g=g(a)$ within that family,
evaluating the records under the **original** $\mu$ gives

\[
\boxed{
b_a\sum_{i\in I}f(ai)d_{g(a),i}
-\frac{\lambda_{O_{g(a)}}}{2}\Phi_a(f)
\longrightarrow0\quad\text{in every finite }L^p(\mu).}
\tag{QM22}
\]

The coefficient may vary with $a$; a fixed limiting amplitude
requires its convergence or passage to a subsequence. If
$\epsilon_{g(a)}\to0$, (QM21) and the moment envelope already make
the whole insertion vanish, without needing a matching rate.

### A finite conditional consequence for the explicit hybrid

Let $\nu_0$ be the original retained marginal and
$\widehat\mu_g=\nu_0K_g$ the explicit hybrid using the changed
conditional kernel but retaining $\nu_0$. Session 8's CT25 gives,
for a real source $h_i=b_af(ai)$ and
$D_a=b_a\sum_{i\in I}f(ai)d_{g,i}$,

\[
\left|\log\widehat\mu_g(e^{\Phi_a(f)})
      -\log\mu(e^{\Phi_a(f)+D_a})\right|
\le C\epsilon_g b_a^2a^{-3}.
\tag{QM23}
\]

Here $D_a$ is retained-measurable, so
$\nu_0(e^{\Gamma_{0,h}+D_a})=\mu(e^{\Phi_a(f)+D_a})$ exactly.
Equation (QM22) and the Gaussian envelopes therefore imply

\[
\boxed{
\log\widehat\mu_{g(a)}(e^{\Phi_a(f)})
-\log\mu\!\left(e^{(1+\lambda_{O_{g(a)}}/2)\Phi_a(f)}\right)
\longrightarrow0.}
\tag{QM24}
\]

This displayed hybrid comparison is for real sources, as is the
adopted conditional theorem. Positivity and spin-flip symmetry make
the two original-law exponential expectations at least one, so
convergence of their expectations passes to their logarithms. The
conditional error in (QM23) is $O(\epsilon_g/R)$ at variance
normalization; the additional matching error has no stated rate.

Neither (QM22) nor (QM24) replaces the actual retained law $\nu_g$
by $\nu_0$. Session 8's CT29 keeps that difference explicit. The
present proof gives no matching theorem under $\nu_g$, for
nonuniform families of local score records, or for a nonzero
background that destroys oddness or translation covariance.
Physical soft-spin sources also retain their separate radial
matching requirement. No thermal calibration, critical manifold,
strict renormalization contraction, or conformal limit is obtained.

**Concurrent-source update.** Before publication, session 8's
[actual-law source comparison][actual-law], especially TE17--TE19,
was inspected at `339bf7da1f8b61daac12acbd0fdc34834f2660bb`.
It pays the two actual retained-law source bracket for homogeneous
critical quartic hardening in the window $a^2g\to\infty$, using
the session-7 critical bridge and an additional full-field coupling.
That specialized conclusion is not supplied by the completion
argument above, and the preceding scope restriction is not a claim
that the retained bracket remains unbounded in that paid window.
The present note applies to general compact families of odd records
under the original law, with no hardening limit required for a
fixed small change of conditional kernel.

## Sources and work record

The [fixed-local projection source][local] and [odd oscillation
source][oscillation] were read in full, including their locality
boundaries. The local amplitude bound (QM2), local matching, and
Gaussian envelopes are adopted inputs. The completion, compact-family
uniformity, masked/parity passage, and original-law application are
derived above. The [session-8 source][conditional] was read in full;
its conditional result and its retained-law limitation are both kept.
The original state and all normalization conventions are retained.

[local]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md
[oscillation]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lipschitz-local-odd-moment-comparison.md
[matched]: https://github.com/TheorySwampland/ising-model-cache/blob/756b8757d63a79329b7747cb19a0de676afe130b/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/matched-scalar-response.md
[conditional]: https://github.com/TheorySwampland/ising-model-cache/blob/756b8757d63a79329b7747cb19a0de676afe130b/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/compensated-thermal-score.md
[actual-law]: https://github.com/TheorySwampland/ising-model-cache/blob/339bf7da1f8b61daac12acbd0fdc34834f2660bb/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/true-law-source-experiments.md
