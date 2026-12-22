# A moderate heatbath-contact tilt leaves an explicit even action

Date: 2026-10-28 (America/Los_Angeles). Sixth exploration batch, starting
from main at `c2dee357a8aec69ab20467a588e44bd14622b964`. The complete
[ENTRY.md](../ENTRY.md) was reread. This is an author derivation using
the previously recorded moment bounds; no independent review or
literature-priority claim is made.

**Seventh-batch continuation.** [Nonlinear contact actions](nonlinear-contact-actions.md)
extends this calculation to fixed overlapping contacts of one spin-flip
parity. Even contacts can translate $a^2$ scalar fields by finite constants;
the cubic pressure and mixed-parity magnetic action are explicit.
[Ordered contact flows](ordered-contact-flows.md) instead retains the exact
conditional normalizer at every update, allowing alternating lattice
parities and a logarithmic update window under M0 alone. These two finite
changes of law have different retained actions and source translations.

## 1. Result and the scale being tested

A contact that disappears as a linear observable need not disappear
when exponentiated in the action. Session 8's [observable quotient][ho],
HO21--HO25, already records the multiplication obstruction and the
first action/source tangent. Our [contact Gaussian theorem][noise]
identifies fixed contact families at their $a^{3/2}$ fluctuation scale.
Neither result by itself treats the larger action coefficient $a$ used
below.

For a one-parity heatbath innovation, exact conditional integration
identifies the action left at that scale. After a deterministic
normalization of order $a^{-1}$, it is one specified $a^2$-normalized
even field, with an $O(a^{1/2})$ error. This gives a finite action/source
transport theorem, rather than only its derivative at zero.

Under the original target-power M0 premise, that even field vanishes
and the magnetic drift vanishes. All fixed joint magnetic/even source
experiments then have the same limit before and after the contact
tilt. At the same time, the two complete microscopic spin laws have
total variation tending to one and relative entropies of order
$a^{-1}$. A comparison of full spin configurations is therefore much
stronger than the continuum-field comparison relevant here.

At ordinary variance normalization, the even action is retained; it
is not assumed to vanish. No signed thermal matching coefficient,
critical exponent, or stress Ward identity is obtained.

**Concurrent interface.** Session 8's new [block-contact source flow][block]
extends whole-source contact comparison to overlapping conditional block
innovations, with cost proportional to block volume times the squared
microscopic source norm. Its stated result and BC1--BC8 were inspected
before publication. The present coefficient $a$ has squared source norm
of order $a^{-1}$, so that small-error condition is not being invoked.
The exact retained action, its slow-field comparison, and the explicit
microscopic separating statistic below are the additional conclusions.

## 2. Exact model, tilt, and source conventions

Let $\mu$ be the prescribed critical, zero-field, nearest-neighbor
free Ising state. Write

\[
I=\{x:x_1+x_2+x_3\text{ is even}\},\qquad
H_x=\sum_{y\sim x}\sigma_y,
\quad m_x=\tanh(\beta_cH_x),
\quad q_x=1-m_x^2,
\quad \xi_x=\sigma_x-m_x.
\tag{MT1}
\]

Let $\nu$ denote the marginal on $I^c$. Conditional on it, the spins
in $I$ are independent, with means $m_x$. All $m_x,q_x$ for $x\in I$
depend only on the retained spins. Put $\bar q=\mu q_0>0$.

For a fixed real Schwartz profile $w$, define

\[
\begin{split}
A_a&=a\sum_{x\in I}w(ax)\xi_x,\\
P_a&=\frac{a^2\bar q}{2}\sum_{x\in I}w(ax)^2,\\
V_a&=\frac{a^2}{2}\sum_{x\in I}w(ax)^2(q_x-\bar q),\\
Z_a(t)&=\mu e^{tA_a},\qquad
d\mu_{a,t}=Z_a(t)^{-1}e^{tA_a}d\mu\quad(t\in\mathbb R).
\end{split}
\tag{MT2}
\]

Every sum is absolutely convergent at a fixed mesh. The original
state is never replaced by a finite free-boundary approximation.
The conditional specification in (MT1) is the one being integrated.

Use the same magnetic normalization as before:

\[
\Phi_a(f)=b_a\sum_xf(ax)\sigma_x,\qquad
\mu\Phi_a(\rho)^2\le M
\tag{MT3}
\]

for one fixed nonzero nonnegative smooth compact bump. This is M0
on the mesh set in question. The adopted same-mesh comparison in
[matched scalar response][matched] gives the Gaussian envelope for
every fixed Schwartz source and $b_a^2\le CMa^4$.

**Stronger normalization input adopted during integration.** Session 2's
[reflected-current bound][boundary], BL5--BL11, proves
$\chi_R\ge cR^{4/3}$ and
$\operatorname{Var}(\sum_{B_R}\sigma)\ge cR^{13/3}$ for every integer
$R$ in this same critical free state. Its published input is
[Duminil-Copin--Panis, Theorem 1.3, equation (1.13)][reflected], with
infinite sharp length at criticality; that theorem and the stated
infrared/MMS hypotheses were checked directly. The pressure premise
introduced later in the session-2 note is not used.

The nonnegative bump $\rho$ is bounded below on a fixed physical cube.
Positivity of $G$ and an interior translated integer cube therefore give
$\operatorname{Var}(\sum_x\rho(ax)\sigma_x)\ge c_\rho a^{-13/3}$
for every small real $a$. In particular,

\[
b_a^2\le C_\rho M a^{13/3},\qquad
b_a/a^2\le C_\rho\sqrt M\,a^{1/6}\longrightarrow0.
\tag{MT3a}
\]

The simpler $O(a^2)$ bound for $b_a$ suffices in the proofs below;
(MT3a) removes the possible limiting magnetic drift.

For any fixed bounded local spin-even record $F$, write

\[
\mathcal E_a^F(h)=a^2\sum_xh(ax)(F_x-\mu F).
\tag{MT4}
\]

Fixed periodic masks are allowed in this definition, including the
parity mask in $V_a$. The [even Laplace theorem][laplace] gives
uniform exponential moments in a neighborhood of zero for any
finite family of these fields, with budgets

\[
\mathfrak q_a\le Ca^2\chi_{C/a},\qquad
\mathfrak v_a\le CaB_{C/a}.
\tag{MT5}
\]

Both are bounded by the infrared estimate. Thus there is a fixed
$T_0>0$ for which $e^{T_0^2|V_a|}$ has as many fixed moments as
needed below, after decreasing $T_0$. For joint even sources choose
their parameter neighborhood so that the combined exponential
budget is still strictly inside that bound. Magnetic parameters
may range over any fixed complex ball.

This small-$t$ restriction is an actual hypothesis under M0 alone.
Under target-power M0 with $\Delta>1/2$, both budgets in (MT5)
tend to zero, and every fixed $t$ and every fixed even-source ball
are eventually allowed.

## 3. Conditional integration identifies the retained action

At $x\in I$ the conditional cumulant generating function is

\[
\ell_x(s)
=\log\frac{\cosh(\beta_cH_x+s)}{\cosh(\beta_cH_x)}-s m_x
=\frac{s^2q_x}{2}-\frac{s^3m_xq_x}{3}+O(s^4).
\tag{MT6}
\]

The remainder is uniform in the finitely many values of $H_x$ and
for complex $s$ in a fixed small disk. With $s=ta w(ax)$, the exact
conditional logarithm is therefore

\[
\begin{split}
K_a(t)&:=\log\mu[e^{tA_a}\mid I^c]
=t^2P_a+t^2V_a+R_a(t),\\
R_a(t)&=-\frac{t^3a^3}{3}
\sum_{x\in I}w(ax)^3m_xq_x+R_a^{(4)}(t),\\
|R_a^{(4)}(t)|&\le C_Ta^4\sum_x|w(ax)|^4\le C_Ta,
\qquad |t|\le T.
\end{split}
\tag{MT7}
\]

The cubic record $m_xq_x$ is odd. The inherited odd oscillation
envelope, recorded in [quasilocal matching][odd], QM5--QM6, and
$G(x)\le C/(1+|x|)$ imply

\[
\left\|a^3\sum_{x\in I}w(ax)^3m_xq_x\right\|_p
\le C_p a^{1/2},
\quad
\mu\exp\!\left(s a^3\sum_{x\in I}w(ax)^3m_xq_x\right)
\le e^{C_ws^2a}.
\tag{MT8}
\]

The estimate uses
$a^6\sum_{x,y}|w(ax)|^3|w(ay)|^3G(x-y)\le Ca$;
finite shifts in the local oscillation comparison change only the
constant. It works on all real meshes and with the parity mask.
Consequently $R_a(t)=O_{L^p}(a^{1/2})$ for every fixed $p$, with
uniform exponential control on bounded $t$ sets. In particular,
$\mu[|R_a|^p e^{c|R_a|}]=O(a^{p/2})$ for fixed $p,c$.

### Proposition MT1: pressure and retained-law comparison

Within the exponential budget just specified,

\[
e^{-t^2P_a}Z_a(t)=\mu e^{t^2V_a}+O(a^{1/2}),
\tag{MT9}
\]

uniformly in a fixed complex $t$ disk. For real $t$, let
$\nu_{a,t}$ be the retained marginal of $\mu_{a,t}$, and put

\[
d\nu^{V}_{a,t}
=\frac{e^{t^2V_a}}{\nu e^{t^2V_a}}d\nu.
\]

Then

\[
\left\|\frac{d\nu_{a,t}}{d\nu}
-\frac{d\nu^{V}_{a,t}}{d\nu}\right\|_{L^2(\nu)}
\le C_Ta^{1/2}.
\tag{MT10}
\]

In particular the retained marginals are $O(a^{1/2})$ apart in total
variation. This conclusion concerns the retained marginal, not the
complete spin law.

**Proof.** Conditional independence gives
$e^{-t^2P_a}Z_a(t)=\nu e^{t^2V_a+R_a(t)}$ exactly.
Use $|e^r-1|\le|r|e^{|r|}$, (MT8), and Hölder with the even-field
exponential envelope. This proves (MT9) and the corresponding
$L^2$ numerator bound after reserving sufficiently many exponential
moments. For real $t$, Jensen gives $\nu e^{t^2V_a}\ge1$, and
the other centered denominator is within $O(a^{1/2})$ of it.
Normalizing gives (MT10). The same proof holds for finite-support
truncations of $w$ with uniform constants, then passes to the
Schwartz sum. ∎

For real $t$ on smaller compact intervals, one may take logarithms:

\[
\log Z_a(t)=t^2P_a+\log\mu e^{t^2V_a}+O(a^{1/2}).
\tag{MT11}
\]

Every fixed $t$ derivative obeys the same error. To justify this
without assuming a complex zero-free theorem for the tilted law,
use (MT9) and the uniform analytic derivative bounds for
$\mu e^{t^2V_a}$ on a larger disk. Its real values are at least one.
Each compact real interval therefore has a uniform complex
neighborhood where this function, and then the left side of (MT9),
stay away from zero. Cauchy's formula applies there.

## 4. Restoring the integrated spins and transporting observables

Write $\mu=\nu K_0$. Under the contact tilt the conditional product
kernel becomes $K_t$, with one-site means

\[
m_x(t)=\tanh(\beta_cH_x+ta w(ax)).
\tag{MT12}
\]

The centering $-ta w m_x$ changes only the retained marginal. Thus
$\mu_{a,t}=\nu_{a,t}K_t$ exactly, while
$\nu^V_{a,t}K_0$ is exactly the scalar-tilted original law
$e^{t^2V_a}\mu/\mu e^{t^2V_a}$.

Given the retained spins, couple $K_t$ and $K_0$ using one independent
uniform random variable per site of $I$ and the two Bernoulli
thresholds. This works for signed $w$ as well. Call the two resulting
full configurations $\sigma'$ and $\sigma$.

### Magnetic field drift

For a real Schwartz test $f$, define the deterministic quantity

\[
d_a(t;f)=ta b_a\bar q\sum_{x\in I}w(ax)f(ax).
\tag{MT13}
\]

The conditional mean difference of the magnetic fields satisfies

\[
\begin{split}
\mathbb E[\Phi_a(f;\sigma')-\Phi_a(f;\sigma)\mid I^c]
&=d_a(t;f)
 +ta b_a\sum_{x\in I}w(ax)f(ax)(q_x-\bar q)
 +O_T(b_a/a).
\end{split}
\tag{MT14}
\]

The centered sum is $(tb_a/a)$ times a fixed $a^2$ even field.
Since $b_a/a=O(a)$ under M0, its every fixed $L^p$ norm is $O(a)$,
as is the last term. Conditional Hoeffding for the independent
uniform variables bounds the centered coupling fluctuation by a
Gaussian proxy $C b_a^2\sum_xf(ax)^2=O(a)$. Hence

\[
\|\Phi_a(f;\sigma')-\Phi_a(f;\sigma)-d_a(t;f)\|_p
\le C_{p,T}a^{1/2},
\tag{MT15}
\]

with a compatible exponential envelope. This deliberately uses
only the ordinary bounded-difference estimate; no rare-disagreement
improvement is needed.

### Every fixed local even field

For a local even $F_x$, differentiation of its finite conditional
product expectation at zero gives

\[
(K_tF_x)-(K_0F_x)
=ta\sum_{y\in(x+\operatorname{supp}F)\cap I}
w(ay)(K_0[F_x\xi_y])+O_T(a^2W(ax)),
\tag{MT16}
\]

where $W$ is a fixed rapidly decreasing envelope after multiplying
by the test profile. The finitely many conditional records
$K_0[F_x\xi_y]$ are bounded, local, and odd under simultaneous spin
flip of the retained configuration. After multiplying by $a^2h(ax)$
and summing, the first term is a finite sum of $a^3$-weighted local
odd fields. Its every fixed $L^p$ norm is $O(a^{1/2})$ by (MT8)'s
argument, and the remainder is $O(a)$.

Changing one of the conditional uniform variables affects only
finitely many translates of $F$. Conditional bounded differences
therefore gives a Gaussian proxy $Ca^4\sum_xW(ax)^2=O(a)$ for the
centered coupling difference. It follows that

\[
\|\mathcal E_a^F(h;\sigma')-\mathcal E_a^F(h;\sigma)\|_p
\le C_{p,T}a^{1/2}.
\tag{MT17}
\]

The same conclusion holds for each fixed periodic mask. Splitting
into its finitely many residue classes leaves only finitely many
local odd coefficient records. All estimates in (MT15)--(MT17) hold
under $\nu_{a,t}$ as well: its density has the fixed moments supplied
by (MT7), (MT8), and the reserved even Laplace budget. Hölder then
preserves the $a^{1/2}$ rate.

### Theorem MT2: complete source transport

For fixed Schwartz tests and fixed bounded local even records, set

\[
X_a(z,s)=\sum_jz_j\Phi_a(f_j)
+\sum_ks_k\mathcal E_a^{F^k}(h_k).
\]

For real $|t|\le T_0$, every fixed complex magnetic source ball,
and a sufficiently small common complex even-source neighborhood,

\[
\boxed{
\mu_{a,t}\exp\!\left(X_a(z,s)-\sum_jz_jd_a(t;f_j)\right)
=\frac{\mu e^{X_a(z,s)+t^2V_a}}{\mu e^{t^2V_a}}
+O(a^{1/2}).}
\tag{MT18}
\]

The error is uniform on those parameter sets. Every fixed mixed
source derivative has the same error on smaller balls.

**Proof.** First replace $\nu_{a,t}K_0$ by $\nu^V_{a,t}K_0$ using
the $L^2$ density estimate (MT10), the magnetic Gaussian envelope,
and the even Laplace bounds. Next use the coupling above to replace
$K_0$ by $K_t$, subtracting (MT13). The inequality
$|e^{X+Y}-e^X|\le e^{\operatorname{Re}X}|Y|e^{|Y|}$,
Hölder, and (MT15)--(MT17) bound this change by $Ca^{1/2}$.
The conditional Gaussian envelopes and the odd/even bounds for the
conditional means supply the required exponential moments of $Y$.
This proves the entire magnetic and locally analytic even-source
comparison. Apply Cauchy's formula to slightly larger source balls
for the derivatives. ∎

All fixed moment estimates above are controlled by continuous
Schwartz seminorms of the tests. Choosing a stronger Hilbert-Schwartz
norm with a Hilbert--Schmidt embedding, and summing the squared
estimates in an orthonormal basis, gives the corresponding coupling
error in a fixed negative Hilbert space. Thus the same comparisons
apply to joint tempered-distribution subsequential limits, using the
negative-Hermite argument already recorded in [the contact theorem][noise],
§6.3. The scalar-tilted original laws are tight whenever the original
joint fields are tight, by their uniformly bounded density moments.

## 5. Consequences at the two normalizations

### Variance normalization: keep the scalar tilt, with vanishing drift

At actual variance normalization, M0 is automatic. The coefficient
$\ell_a=b_a/a^2$ is bounded, and Riemann summation over one parity
gives

\[
d_a(t;f)=\frac{t\bar q}{2}\ell_a\int wf+o(1).
\tag{MT19}
\]

Along a subsequence where the original joint fields, $V_a$, and
their fixed moments converge, (MT18) identifies the tilted limit by
weighting the original joint limiting law by
$e^{t^2V}/\mathbb E e^{t^2V}$. Indeed (MT3a) gives
$\ell_a\to0$ and $d_a(t;f)=O(a^{1/6})$ under M0 itself.
There is no limiting deterministic shift. The joint exponential
bounds justify this passage and every fixed mixed moment. The
remaining scalar $V$ is not asserted to vanish unconditionally.
Keeping the exact finite-mesh drift in (MT18) retains its sharper
$O(a^{1/2})$ centered comparison; omitting that drift gives the
uniform $O(a^{1/6})$ uncentered comparison under M0.

### Target-power M0: the slow fields are unchanged

Suppose the same original state obeys M0 at

\[
b_a=c a^{3-\Delta},\qquad \tfrac12<\Delta<1.
\tag{MT20}
\]

The even Laplace budgets obey
$\mathfrak q_a=O(a^{2\Delta-1})$ and
$\mathfrak v_a=O(a^{\Delta-1/2})$. Hence $V_a\to0$ in every finite
$L^p$ with convergence of all fixed exponential transforms, while
$d_a(t;f)=O(a^{1-\Delta})\to0$. Formula (MT18) therefore gives

\[
\mu_{a,t}e^{X_a(z,s)}-\mu e^{X_a(z,s)}\longrightarrow0
\tag{MT21}
\]

on every fixed complex source ball, for every fixed real $t$.
Every fixed mixed moment transfers. Any original full-field limit
is preserved, with the same normalization and all its established
properties. This does not prove that the original field has such a
limit or establish the M0 premise (MT20).

For magnetic sources alone there is a sharper explicit rate. The
action $t^2V_a$ is a fixed-range even perturbation with coefficient
profile $O(a^2w^2)$. The [finite even-action comparison][finite],
FP24--FP27, and the translated Schwartz-box estimate in [EA29a--c][laplace]
give its localized Green potential

\[
\zeta_a\le C_ta^2\chi_{C/a}
\le C_tM a^5/b_a^2=O(a^{2\Delta-1}).
\tag{MT22}
\]

Finite-support truncations first satisfy that theorem; the summable
Schwartz profiles pass to the limit with the displayed uniform
budget. Combining it with (MT18) and (MT19) gives, on fixed complex
magnetic source balls and for every fixed derivative,

\[
\left|\partial_z^\alpha
\left(\mu_{a,t}e^{\sum_jz_j\Phi_a(f_j)}
-\mu e^{\sum_jz_j\Phi_a(f_j)}\right)\right|
\le C_{\alpha,T,t}
\left(a^{1/2}+a^{1-\Delta}+a^{2\Delta-1}\right).
\tag{MT23}
\]

The finite-strength comparison is inherited; its use after the exact
moderate-contact integration is the new application. No GHS or
Lee--Yang property of the contact-tilted law is assumed.

## 6. The complete microscopic laws nevertheless separate

Assume $w$ is nonzero and $t\ne0$ is in the allowed real range.
Parity Riemann summation gives

\[
P_a\sim\frac{\bar q}{4a}\int_{\mathbb R^3}w(x)^2\,dx.
\tag{MT24}
\]

Conditional centering and independence give exactly

\[
\mu A_a=0,\qquad \operatorname{Var}_\mu A_a=2P_a.
\tag{MT25}
\]

Differentiating (MT11), and using the bounded derivatives of its
even-field term, yields

\[
\mu_{a,t}A_a=2tP_a+O(1),\qquad
\operatorname{Var}_{\mu_{a,t}}A_a=2P_a+O(1).
\tag{MT26}
\]

The event $\operatorname{sgn}(t)A_a>|t|P_a$ has original probability
$O(a)$ and tilted probability $1-O(a)$ by Chebyshev. With total
variation normalized to take values in $[0,1]$,

\[
\boxed{\|\mu_{a,t}-\mu\|_{\rm TV}\ge1-C_ta.}
\tag{MT27}
\]

The two directed relative entropies also have exact leading order:

\[
\begin{split}
D(\mu\Vert\mu_{a,t})&=\log Z_a(t)=t^2P_a+O(1),\\
D(\mu_{a,t}\Vert\mu)&=t\partial_t\log Z_a(t)-\log Z_a(t)
=t^2P_a+O(1).
\end{split}
\tag{MT28}
\]

Under target-power M0 the $O(1)$ remainders here are $o(1)$, since
$\mu e^{t^2V_a}\to1$ uniformly on fixed complex $t$ disks, including
derivatives. The entropy conclusion is not being used to infer
(MT27); the explicit separating statistic (MT25)--(MT26) proves it.

Thus a microscopic action of coefficient $a$ can be invisible to
all the stated slow-field experiments and still change almost every
configuration-level statistical test capable of measuring $A_a$.
The retained $q$-field in (MT7) specifies the reason for the larger
scale and the condition under which it becomes invisible.

## 7. Limits of this contact experiment

Only one parity is tilted, so its conditional product law can be
integrated exactly. Simultaneous contact actions on both parities,
growing supports, or arbitrary nonlinear contact products require
additional control and are not included. The fixed-$t$ range under
M0 alone is restricted by the even exponential budget. No claim is
made that a large scalar tilt preserves criticality or that a null
linear contact may be discarded from an arbitrary action.

The result gives a concrete finite action/source correspondence and
shows why a demand for microscopic total-variation closeness can
miss a valid continuum comparison. It does not choose the signed
thermal projection of $D+\kappa T$, identify the original stress,
or close its Ward residual.

[ho]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/heatbath-observable-quotient.md
[noise]: https://github.com/TheorySwampland/ising-model-cache/blob/759aefbf2c0f279aa57abd45a9f76de1020e1005/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/contact-gaussian-sector.md
[laplace]: https://github.com/TheorySwampland/ising-model-cache/blob/759aefbf2c0f279aa57abd45a9f76de1020e1005/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/even-core-laplace-control.md
[matched]: https://github.com/TheorySwampland/ising-model-cache/blob/759aefbf2c0f279aa57abd45a9f76de1020e1005/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/matched-scalar-response.md
[odd]: https://github.com/TheorySwampland/ising-model-cache/blob/759aefbf2c0f279aa57abd45a9f76de1020e1005/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/quasilocal-odd-matching.md
[finite]: https://github.com/TheorySwampland/ising-model-cache/blob/759aefbf2c0f279aa57abd45a9f76de1020e1005/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/finite-even-perturbations.md
[boundary]: https://github.com/TheorySwampland/ising-model-cache/blob/1ea8efde0e28fa41e1b2ce3ea51363e964b1cf6c/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md
[reflected]: https://arxiv.org/html/2404.05700v2
[block]: https://github.com/TheorySwampland/ising-model-cache/blob/dfdf11dfcdcd4cdb95b8234ee7bff6d70e52a0fc/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/block-contact-source-flow.md
