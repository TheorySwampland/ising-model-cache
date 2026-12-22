# Nonlinear contact actions and the scalar sources they translate

Date: 2026-10-28 (America/Los_Angeles). Seventh exploration batch,
starting from `main@d544628bd040d602f735c20fbd9ace3ccf9d4d3a`.
The complete [ENTRY.md](../ENTRY.md) and repository guide were reread.
These are author-level exploratory derivations, without independent
review, formal certification, or a literature-priority claim.

**Eighth-batch continuation.** [Compensated contact actions](compensated-contact-actions.md)
removes the mixed-spin-parity obstruction below by an explicit odd quadratic
counterterm. Subtracting the conditional cumulant polynomial through fixed
order $p\ge3$ approximates the complete normalized nonlinear kernel in total
variation by $O(a^{p-2})$ and in both relative entropies by $O(a^{2p-4})$.
The joint source comparison then needs ordinary M0, with finite scalar
translations retained. Explicit even contacts prescribe all three full oriented
bond-energy translations. These statements concern the specified compensated
action; the uncompensated action below still has its retained field.


**Ninth-batch continuation.** [Fixed-strength contact transport](fixed-strength-contact-transport.md)
pays a small fixed microscopic strength using growing conditional cumulant
compensation, and records the resulting generally nontrivial magnetic amplitude
for even contacts. A separate odd-contact scale $a^3/b_a$ produces a finite
magnetic-field translation. These explicit normalized-kernel constructions do
not justify discarding the uncompensated retained action analyzed below.


## 1. Result and its relation to the preceding batch

The preceding [moderate contact experiment][moderate] treated the
single-site odd innovation with an action coefficient of order $a$.
This note allows any fixed bounded nonlinear contact centered under
one parity's conditional product law. Contacts may overlap. Their
**spin-flip parity** determines which observables need a deterministic
source translation.

After an explicit quadratic pressure subtraction and, for even
contacts, a bounded cubic pressure subtraction, the retained action
is a specified $a^2$-normalized even field. The complete joint
magnetic/local-even source experiment is transported with error
$O(a^{1/2})$ for odd contacts and $O(a)$ for even contacts. This is a
finite action result; it does not follow merely from a contact CLT.

For an even contact, every magnetic source has zero deterministic
translation, but a fixed local-even field generally has a nonzero
limiting translation. An explicit quadratic innovation has an
$a^2$ field tending to zero in the original state and to a nonzero
deterministic field after this tilt. Under target-power M0, magnetic
experiments still agree. Thus the original centering of a scalar
contact cannot be carried through a finite action change unchanged.

Mixing odd and even contacts is a separate problem. A final example
generates an actual odd retained action at coefficient $a^2$, which
is not even tight in the original critical state. The homogeneous
spin-flip parity assumption below is substantive.

Session 8's [block source comparison][block] treats more general
overlapping contacts and complete specifications, but its small
squared-source budget does not vanish at coefficient $a$. Its
BC1--BC12 and current result summary were inspected. The new ingredient
here is the explicit conditional cumulant expansion at this larger
scale, together with its scalar source translations. No result about
the quartic model or a changed retained marginal is imported.

## 2. Exact model and fixed contact

Throughout, $\mu$ is the original zero-field critical free
nearest-neighbor Ising state on $\mathbb Z^3$. Put

\[
I=\{x:x_1+x_2+x_3\text{ is even}\},\qquad
K=\mu[\,\cdot\mid\sigma_{I^c}],\qquad \mu=\nu K.
\tag{NA1}
\]

Under $K$, the spins in $I$ are independent Bernoulli variables,
with $m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)$ and
$q_x=1-m_x^2\ge q_*:=\operatorname{sech}^2(6\beta_c)>0$.
Choose a fixed bounded real local record $N_0$ satisfying

\[
KN_0=0,\qquad N_0(-\sigma)=\varepsilon N_0(\sigma),
\qquad \varepsilon\in\{-1,+1\}.
\tag{NA2}
\]

Translate it by $x\in I$ to obtain $N_x$. The support, norm, and
number of contact types are fixed independently of the mesh. For
example, $N=F-KF$ is permitted when $F$ is a bounded local record of
one spin-flip parity. The conditional expectation is still local:
only the finitely many retained neighbors of its integrated spins
are added to its support.

For real Schwartz $w$, set

\[
A_a=a\sum_{x\in I}w(ax)N_x,\qquad
Z_a(t)=\mu e^{tA_a},\qquad
d\mu_{a,t}=Z_a(t)^{-1}e^{tA_a}d\mu.
\tag{NA3}
\]

All sums are absolutely convergent at each fixed $a>0$. The
infinite-volume state and its actual conditional specification are
used throughout. Finite-support truncation of test profiles is only
an intermediate device.

For magnetic and scalar sources use

\[
\Phi_a(f)=b_a\sum_x f(ax)\sigma_x,\qquad
\mathcal E_a^F(h)=a^2\sum_xh(ax)(F_x-\mu F),
\tag{NA4}
\]

where $F$ is bounded, local, and even. Fixed periodic masks may be
inserted in the scalar sums. Assume M0,
$\mu\Phi_a(\rho)^2\le M$, for one fixed nonzero nonnegative smooth
bump. The already adopted same-mesh bounds give

\[
b_a\le C_Ma^2,\qquad
b_a\le C_Ma^{13/6},\qquad b_a/a^2=O(a^{1/6}).
\tag{NA5}
\]

The stronger bound is the reflected-current normalization input
recorded with its primary source in MT3a of [the preceding note][moderate].
It is only needed to remove an odd contact's magnetic translation.
The odd oscillation envelope [QM5--QM6][odd] and the local-even
Laplace bound [EA][laplace] will be used with uniformly bounded
Schwartz families and finitely many periodic phases.

## 3. Conditional cumulants and their summable expansion

Let $\kappa_k^K$ denote cumulants under the conditional product law.
Two contact labels are adjacent if their supports in $I$ intersect.
Given the retained configuration, this is a dependency graph of
fixed degree. Dependence on common retained spins creates no extra
edge: those spins have been conditioned on.

We use the bounded dependency-graph cumulant estimate of
Féray--Méliot--Nikeghbali, [Theorem 9.8 and Section 9.4][cumulants].
For bounded summands $Y_i$, maximal dependency degree $D$, and
$A=\sup_i\|Y_i\|_\infty$, it gives

\[
|\kappa_k(\textstyle\sum_iY_i)|
\le 2^{k-1}k^{k-2}(D+1)^{k-1}A^{k-1}
                         \sum_i\mathbb E|Y_i|.
\tag{NA6}
\]

For complex coefficients, split real and imaginary parts and use
multilinearity; only an absolute constant to the power $k$ changes.
This published combinatorial bound applies uniformly to every
retained configuration. For weights of size $O(a)$ and Schwartz
$\ell^1$ norm $O(a^{-2})$, its cumulant series from degree four
onward is bounded by

\[
\sum_{k\ge4}\frac{C^k k^{k-2}}{k!}a^{k-3}=O(a).
\tag{NA7}
\]

The same bound holds after adding finitely many sources from NA4:
their local coefficients are $O(b_a+a^2)=O(a^2)$. The local logarithm
initially agrees with its Taylor series at zero. NA6 gives a common
analytic continuation of that series over any fixed parameter ball
when $a$ is small; exponentiating and the identity theorem show it
is the actual conditional partition function there. This proves the
needed conditional zero-free statement, without a Lee--Yang claim
about the changed law. NA6's $\ell^1$ form makes these estimates
uniform in profile truncation, so they pass to Schwartz profiles.

Define the following exact finite-mesh quantities:

\[
\begin{split}
P_a&=\frac12\mu\kappa_2^K(A_a)=\frac12\mu A_a^2,\\
V_a&=\frac12\{\kappa_2^K(A_a)-\mu\kappa_2^K(A_a)\},\\
C_a&=\frac16\mu\kappa_3^K(A_a)=\frac16\mu A_a^3.
\end{split}
\tag{NA8}
\]

Here $KA_a=0$ is used in both unconditional equalities. Conditional
cumulants vanish on disconnected dependency tuples. Consequently
$V_a$ is a finite sum of centered local-even records with coefficient
$a^2$ and profiles $w(\cdot)w(\cdot+ar)$. Similarly
$\kappa_3^K(A_a)$ is a finite sum of local records of parity
$\varepsilon$, with coefficient $a^3$ and triple-product profiles.
All shifts $r$ are in fixed finite sets. In particular $C_a=0$ for
odd contacts, and $C_a=O(1)$ for even contacts.

The even Laplace budgets for $V_a$ obey

\[
\mathfrak q_a\le Ca^2\chi_{C/a},\qquad
\mathfrak v_a\le CaB_{C/a}.
\tag{NA9}
\]

They are uniformly bounded by the original infrared estimate. Fix
a small $T_0>0$ and a small complex scalar-source neighborhood so
that all uses of Hölder below have the required reserve of these
exponential moments. Magnetic sources may range over any fixed
complex ball. Under target-power M0 with $1/2<\Delta<1$, both
budgets tend to zero, and every fixed $t$ and scalar-source ball is
eventually allowed.

The cubic fluctuation has the bounds

\[
\left\|\frac16\kappa_3^K(A_a)-C_a\right\|_p
\le C_p r_\varepsilon(a),\qquad
r_{-1}(a)=a^{1/2},\quad r_{+1}(a)=a.
\tag{NA10}
\]

For odd contacts this is the odd oscillation estimate applied to
$a^3$-weighted local odd records: the squared proxy is
$O(a^6\sum_{x,y}W(ax)W(ay)G(x-y))=O(a)$.
For even contacts it is $a$ times a bounded $a^2$ even field.
Both arguments also give the exponential-weighted version
$\mu[|R|^p e^{c|R|}]=O(r_\varepsilon(a)^p)$ for fixed $p,c$.
Combining NA7--NA10 gives

\[
\log K e^{tA_a}
=t^2(P_a+V_a)+t^3C_a+R_a(t),
\quad
\|R_a(t)\|_p\le C_{p,T}r_\varepsilon(a).
\tag{NA11}
\]

The same exponential-weighted bounds hold uniformly on fixed
complex $t$ balls. No independence of the overlapping $N_x$ was
asserted; their finite conditional dependency graph is essential.

## 4. The complete source expansion and its translations

Write

\[
X_a(z,s)=\sum_jz_j\Phi_a(f_j)
            +\sum_ks_k\mathcal E_a^{F^k}(h_k),\qquad
D_a(X)=\mu[A_aX_a].
\tag{NA12}
\]

The functional $D_a$ is linear in the source parameters. It is a
finite-range response: $\mu(N_x\sigma_y)=0$ if $y$ is retained or
is outside the integrated support of $N_x$, and
$\mu(N_xF_y)=0$ when the integrated supports are disjoint. These
vanishings follow by conditioning on $I^c$, with $KN_x=0$.

Expanding the conditional logarithms through third order and
subtracting the expansion containing only $X$ gives

\[
\begin{split}
\log K e^{tA_a+X_a}-\log K e^{X_a}
={}&\frac{t^2}{2}\kappa_2^K(A_a)
 +\frac{t^3}{6}\kappa_3^K(A_a)
 +t\kappa_2^K(A_a,X_a)\\
&+\frac{t^2}{2}\kappa_3^K(A_a,A_a,X_a)
 +\frac t2\kappa_3^K(A_a,X_a,X_a)+O_\infty(a).
\end{split}
\tag{NA13}
\]

Connected triples have a fixed number of offsets. Thus the last
two displayed mixed terms have deterministic bounds

\[
C a^{-3}\{a^2(b_a+a^2)+a(b_a+a^2)^2\}=O(a).
\tag{NA14}
\]

For the centered quadratic mixed term, there are four cases.

| Contact parity | Magnetic source | Local-even source |
| --- | --- | --- |
| Odd | $(b_a/a)$ times centered $a^2$ even records: $O_{L^p}(b_a/a)$ | $a^3$ local odd sums: $O_{L^p}(a^{1/2})$ |
| Even | $a$ times $b_a$-normalized local odd records: $O_{L^p}(a)$ under M0 | $a$ times centered $a^2$ even records: $O_{L^p}(a)$ |

Every entry has the corresponding exponential-weighted bound.
For example, the magnetic covariance is a finite sum of
$ab_aw(ax)f(a(x+r))K(N_x\sigma_{x+r})$. Its conditional record has
the opposite parity to $N$. The scalar covariance has coefficient
$a^3$ and the same parity as $N$. Subtracting the unconditional mean
gives exactly the records in the table. NA5 then bounds the first
entry by $O(a)$. We obtain

\[
\boxed{
\log K e^{tA_a+X_a}-\log K e^{X_a}
=t^2(P_a+V_a)+t^3C_a+tD_a(X)+R_a(t,X),}
\tag{NA15}
\]

with the NA10 error and its exponential-weighted version, locally
uniformly in the declared complex source parameters.

The deterministic translations have transparent limits. If $N$
is odd, its scalar translations vanish exactly, while

\[
D_a(\Phi_a(f))
=\frac{b_a}{a^2}\left\{
\frac12\sum_r\mu(N_0\sigma_r)\int wf+O(a)\right\}
=O(a^{1/6}).
\tag{NA16}
\]

The sum over $r$ is finite. If $N$ is even, every magnetic
translation vanishes exactly, and for an unmasked even record $F$

\[
D_a(\mathcal E_a^F(h))
=a^3\sum_{x\in I,r}w(ax)h(a(x+r))\mu(N_0F_r)
\longrightarrow \frac12 c_{N,F}\int wh,
\quad c_{N,F}:=\sum_r\mu(N_0F_r).
\tag{NA17}
\]

With periodic masks, the same exact sum is used and its limit is
the corresponding finite cell average. No local approximation of
the contact coefficient is needed to define the finite-mesh shift.

### Theorem NA1: finite action and source transport

Within the exponential budget stated after NA9,

\[
e^{-t^2P_a-t^3C_a}Z_a(t)
=\mu e^{t^2V_a}+O(r_\varepsilon(a)),
\tag{NA18}
\]

and for real $|t|\le T_0$,

\[
\boxed{
\mu_{a,t}e^{X_a-tD_a(X)}
=\frac{\mu e^{X_a+t^2V_a}}{\mu e^{t^2V_a}}
                       +O(r_\varepsilon(a)).}
\tag{NA19}
\]

Every fixed mixed source derivative obeys the same error on smaller
complex balls. The retained marginal of $\mu_{a,t}$ differs in
$L^2(\nu)$ density by $O(r_\varepsilon(a))$ from
$e^{t^2V_a}\nu/\nu e^{t^2V_a}$.

**Proof.** Exponentiate NA11 or NA15 and integrate over the original
retained marginal $\nu$. Since $V_a$ is retained-measurable,
$\nu[e^{t^2V_a}Ke^{X_a}]=\mu e^{X_a+t^2V_a}$ exactly. The remainder
estimate, $|e^R-1|\le |R|e^{|R|}$, Hölder, and the original
magnetic/even exponential envelopes pay the error. For real $t$,
$\mu e^{t^2V_a}\ge1$ by Jensen. Normalize the two numerators to get
NA19 and the stated density estimate. Cauchy's formula on slightly
larger parameter balls gives all fixed source derivatives. This
argument never uses attractiveness of the contact-tilted law. ∎

At ordinary variance normalization, the even action $V_a$ remains
part of the comparison. At target-power M0,
$b_a=c a^{3-\Delta}$ with $1/2<\Delta<1$, it tends to zero in every
fixed moment and fixed exponential transform. Thus odd contacts
preserve the original joint experiments, whereas even contacts
preserve them **after** the scalar translations NA17 are removed.
All fixed mixed moments transfer. The uniform Schwartz-seminorm
bounds give the same joint distribution-valued subsequential
comparison by the negative-Hilbert compactness argument used in
[the contact Gaussian theorem][noise]. Neither original existence
nor uniqueness of such a limit is established here.

For magnetic sources alone, $t^2V_a$ is a fixed-range even action of
coefficient $O(a^2)$. The inherited [finite even-action comparison][finite]
gives its localized Green budget $O(a^2\chi_{C/a})$. Under
target-power M0 this is $O(a^{2\Delta-1})$. Consequently an even
contact has the improved magnetic comparison

\[
\left|\partial_z^\alpha
\{\mu_{a,t}e^{\sum_jz_j\Phi_a(f_j)}
-\mu e^{\sum_jz_j\Phi_a(f_j)}\}\right|
\le C_{\alpha,T,t}(a+a^{2\Delta-1}).
\tag{NA20}
\]

For odd contacts the previous $a^{1/2}+a^{1-\Delta}+a^{2\Delta-1}$
bound results instead. These are conditional consequences of
target-power M0, not a proof of that premise.

## 5. Explicit even contact: a vanishing field acquires a finite mean

Set $e=e_1$ and choose

\[
N_x=\xi_x\xi_{x+2e},\qquad x\in I,
\quad \xi_x=\sigma_x-m_x,\qquad
\gamma=\mu(q_0q_{2e})\ge q_*^2>0.
\tag{NA21}
\]

These are overlapping quadratic contacts, even under spin flip.
Conditional independence shows $K(N_xN_y)=0$ for $x\ne y$: one
endpoint then occurs only once. Similarly, among triple products,
only $x=y=z$ survives. A collection of three distinct edges of the
one-dimensional distance-two chains has a degree-one endpoint;
the case of two equal edges also has such an endpoint. Since
$K\xi_x^3=-2m_xq_x$,

\[
\begin{split}
P_a&=\frac{\gamma a^2}{2}\sum_{x\in I}w(ax)^2,\\
V_a&=\frac{a^2}{2}\sum_{x\in I}w(ax)^2
                      (q_xq_{x+2e}-\gamma),\\
C_a&=\frac23a^3\sum_{x\in I}w(ax)^3
                      \mu(m_0m_{2e}q_0q_{2e}).
\end{split}
\tag{NA22}
\]

No sign or nonvanishing assertion is needed for the last expectation.
The scalar contact field

\[
\mathcal N_a(h)=a^2\sum_{x\in I}h(ax)N_x
\tag{NA23}
\]

has mean zero and variance $\gamma a^4\sum_Ih(ax)^2=O(a)$ in
the original law. Its translation in NA19 is exactly

\[
tD_a(\mathcal N_a(h))
=t\gamma a^3\sum_{x\in I}w(ax)h(ax)
\longrightarrow \frac{t\gamma}{2}\int wh.
\tag{NA24}
\]

In fact this deterministic limit holds under $\mu_{a,t}$ even
without target-power M0, for $t$ in the allowed fixed neighborhood.
Under the retained scalar tilt in NA19 the conditional mean of
$\mathcal N_a$ is still zero and its conditional variance is
uniformly $O(a)$; its higher conditional moments have the same
vanishing bounds by the finite dependency graph. The density has
the required fixed moments. Applying NA19 and its derivatives to
the contact field therefore gives convergence of every fixed moment
to NA24, jointly with the retained-tilted slow fields where those
have subsequential limits.

Thus even under target-power M0, which makes the original $a^2$
local-even fields vanish, their original centering is not preserved
by this action change. The magnetic source comparison NA20 and the
nonzero contact-field translation coexist in the exact Ising model.

## 6. Microscopic separation and the bounded cubic pressure term

Let

\[
\gamma_N=\sum_{r\in I}\mu(N_0N_r).
\tag{NA25}
\]

The sum is finite by conditional centering and disjoint integrated
supports. If $\gamma_N>0$ and $w\ne0$, then

\[
P_a\sim\frac{\gamma_N}{4a}\int w^2,
\qquad \mu A_a=0,\quad\operatorname{Var}_\mu A_a=2P_a.
\tag{NA26}
\]

The real logarithm of NA18 and its fixed $t$ derivatives give

\[
\begin{split}
\log Z_a(t)&=t^2P_a+t^3C_a+\log\mu e^{t^2V_a}
                                     +O(r_\varepsilon(a)),\\
\mu_{a,t}A_a&=2tP_a+O(1),\qquad
\operatorname{Var}_{\mu_{a,t}}A_a=2P_a+O(1).
\end{split}
\tag{NA27}
\]

For the logarithmic derivatives, the analytic bounds on a larger
disk and the positive real denominator provide a uniform local
complex zero-free neighborhood, as in MT11. The event
$\operatorname{sgn}(t)A_a>|t|P_a$ then proves

\[
\|\mu_{a,t}-\mu\|_{\mathrm{TV}}\ge1-C_ta
\quad(t\ne0),
\tag{NA28}
\]

with total variation in $[0,1]$. This requires $\gamma_N>0$;
contacts that are lattice differences can have zero summed intensity
and are not covered by this assertion.

Writing $L_a(t)=\log\mu e^{t^2V_a}$, the two entropies are

\[
\begin{split}
D(\mu\Vert\mu_{a,t})
 &=t^2P_a+t^3C_a+L_a(t)+O(r_\varepsilon(a)),\\
D(\mu_{a,t}\Vert\mu)
 &=t^2P_a+2t^3C_a+tL_a'(t)-L_a(t)+O(r_\varepsilon(a)).
\end{split}
\tag{NA29}
\]

For odd contacts $C_a=0$, recovering the preceding result. For even
contacts, the bounded cubic pressure can survive even when
target-power M0 makes $L_a$ and its derivatives vanish. Omitting
this term would give an incorrect $o(1)$ entropy expansion.

## 7. Why mixing spin-flip parities needs a new argument

Choose a retained neighbor $y=x+e_1$. The two bounded contacts

\[
N_x^-=\xi_x,\qquad N_x^+=\xi_x\sigma_y/q_x
\tag{NA30}
\]

have odd and even spin-flip parity, respectively. Both are centered
under $K$, and their exact conditional covariance is
$K(N_x^-N_x^+)=\sigma_y$. For the mixed action

\[
A_a(u,v)=a\sum_{x\in I}\xi_x
       \{u w_-(ax)+v w_+(ax)\sigma_{x+e_1}/q_x\},
\tag{NA31}
\]

conditional independence gives a quadratic term containing

\[
uv\,a^2\sum_{x\in I}w_-(ax)w_+(ax)\sigma_{x+e_1}.
\tag{NA32}
\]

It is an actual magnetic action on the retained parity, not a
centered local-even field. Relative to NA4 its coefficient is
$a^2/b_a$, which diverges at least as $a^{-1/6}$ under NA5.
There is no bounded-source use of NA19 for this term.

There is also a direct normalization-independent obstruction. Take
$w_-=w_+=w$, nonnegative and bounded below on a physical cube.
The critical lower cube variance used in NA5 also holds, up to a
constant, for a single parity. To see this, map every cube site to
a neighboring site of the desired parity, with bounded multiplicity;
GKS gives $G(z+e)\ge G(e)G(z)$ for a unit shift, and two such
comparisons bound each original pair by a constant times its mapped
pair. Applying the full cube bound inside a slightly smaller cube
therefore yields

\[
\operatorname{Var}_\mu\left(
a^2\sum_{x\in I}w(ax)^2\sigma_{x+e_1}\right)
\ge c a^{-1/3}.
\tag{NA33}
\]

The zero-field fourth-moment bound for a nonnegative linear spin
sum is at most three times its variance squared. Paley--Zygmund
then gives a fixed positive probability of size at least
$c a^{-1/6}$. Thus the retained odd action in NA32 is not tight.
This does not by itself identify the mixed action's limiting law or
prove failure of magnetic convergence. It proves that the paid
even-action reduction for one homogeneous spin-flip parity does
not extend to arbitrary mixtures without an additional magnetic
counterterm or a different source regime.

The whole construction remains one-parity conditional integration
with fixed supports. Simultaneous actions whose contact centers use
both lattice parities, growing contact supports, and the signed
stress/thermal matching problem remain separate obligations.

[moderate]: moderate-contact-tilts.md
[noise]: contact-gaussian-sector.md
[odd]: quasilocal-odd-matching.md
[laplace]: even-core-laplace-control.md
[finite]: finite-even-perturbations.md
[block]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/block-contact-source-flow.md
[cumulants]: https://arxiv.org/pdf/1304.2934v4
