# Ordered normalized contact flows preserve the slow fields

Date: 2026-10-28 (America/Los_Angeles). Seventh exploration batch,
starting at `d544628bd040d602f735c20fbd9ace3ccf9d4d3a`.
The complete session-9 ENTRY and repository exploration guide were read.
These are author-level exploratory derivations, without independent
review, formal certification, or a literature-priority claim.

**Eighth-batch continuation.** [Compensated contact actions](compensated-contact-actions.md)
extends exact conditional normalization to overlapping nonlinear contacts on
one lattice parity. A finite local cumulant compensation approximates that
nonproduct kernel as an entire spin law and pays its joint slow-source response
under M0. This complements the ordered independent-site kernels below; it does
not extend their logarithmic word window or assert stability after arbitrary
previous updates.


## 1. Result and the distinction from an action tilt

The [moderate contact calculation][moderate] integrates a one-parity
action of coefficient $a$. Its conditional normalizer contains a
retained even field of coefficient $a^2$, which need not vanish under
the bounded magnetic variance premise M0. Here that **exact conditional
normalizer is retained at every update**. This defines a finite ordered
change of the spin law and removes that particular reweighting
mechanism.

For any fixed word of shifted heatbath half-sweeps, including alternating
parities, the resulting joint magnetic/even field experiments agree
with the original ones up to $O(a^{1/6})$ under M0. The conclusion holds
for every fixed real shift parameter. It extends to a specified
logarithmically growing number of half-sweeps. Every fixed source
derivative and joint tempered-distribution subsequential limit is
preserved.

At the same time, a last nonzero shift separates the full endpoint spin
law from the original one by total variation $1-O(a)$. Both directed
endpoint relative entropies are at least $c/a$ and at most $Cn/a$, where
$n$ is the number of updates. The exact ordered path law has more precise
entropy asymptotics. Thus microscopic separation is compatible with a
paid continuum source comparison already at ordinary variance
normalization.

This is a statement about explicitly defined, generally nonequilibrium
kernel-composed laws. It is **not** a theorem about the simultaneous
unnormalized contact action on both parities. No altered Gibbs law is
silently substituted for an intermediate retained marginal.

Session 8's [block-contact source theorem][block], BC1--BC8, and
[continuous score source theorem][continuous], Sections 1--4, were
inspected. They control source changes of a fixed Gibbs law, including
complete nonlinear source experiments. The argument here instead uses
an ordered finite-time Markov construction, its exact compensators, and
a coupling to a stationary unshifted path. Those results are credited
as neighboring interfaces, not invoked as a small-cost estimate at the
larger coefficient $a$.

During integration, session 2's concurrent [resampling-path note][resampling]
was read through its introduction and first transition bounds. It also
uses the stationary exact trajectory to bookkeep conditional replacement
costs. That shared principle is credited here. Its local-reference record
kernels and rarity budgets differ from OF1; the present hard-spin path
has entropy of order $n/a$, with its vanishing slow-field error paid by
the separate causal-cone coupling below.

## 2. Exact original model and the ordered kernels

Let $\mu$ be the prescribed zero-field critical free Ising state on
$\mathbb Z^3$, at the fixed nearest-neighbor coupling $\beta_c$. For a
parity $I$ and a real Schwartz function $u$, define the kernel
$K_{I,a u}$ as follows. Retain all spins outside $I$; independently
resample the spins in $I$ with means

\[
 \tanh\bigl(\beta_c H_x+a u(ax)\bigr),
 \qquad H_x=\sum_{y\sim x}\sigma_y.
 \tag{OF1}
\]

The zero-shift kernel $K_{I,0}$ is the actual conditional heatbath
kernel, so $\mu K_{I,0}=\mu$. A half-sweep is one application of OF1;
two consecutive half-sweeps need not use different parities.

Choose a word $(I_j,u_j)_{j=1}^n$. The profiles may vary with the mesh
and update number in a fixed bounded subset of the real Schwartz
space. A fixed finite collection of profiles with arbitrary bounded
real coefficients is included. Write

\[
 \mu_a^{[n]}=\mu K_{I_1,a u_1}\cdots K_{I_n,a u_n},
 \qquad
 Q_a^u=\mathcal L(\sigma^0,\ldots,\sigma^n),
 \tag{OF2}
\]

for the endpoint and path laws. Let $Q_a^0$ use the same parity word
with every shift set to zero. Under $Q_a^0$, each time marginal is
exactly $\mu$. All constructions are on the original infinite state.
For finite $n$, each output coordinate depends on finitely many initial
coordinates and independent uniforms, so no infinite-volume dynamics
limit is needed.

Keep the original normalization

\[
 \Phi_a(f)=b_a\sum_xf(ax)\sigma_x,
 \qquad \mu\Phi_a(\rho)^2\le M,
 \tag{OF3}
\]

for one fixed nonzero nonnegative compact smooth bump. This is M0. The
same-mesh Gaussian envelope and the reflected-current normalization
input adopted in [MT3--MT3a][moderate] give

\[
 b_a^2\le C M a^{13/3},\qquad b_a/a^2\le C\sqrt M\,a^{1/6}.
 \tag{OF4}
\]

No critical exponent is assumed. For a fixed bounded local spin-even
record $F$, use the original centered field

\[
 E_a^F(h)=a^2\sum_xh(ax)(F_x-\mu F).
 \tag{OF5}
\]

Fixed periodic masks are allowed. The original fields OF5 have a
common exponential neighborhood by the [even Laplace theorem][even].
The odd comparison [QM5--QM6][odd] and the original infrared bound
$G(x)\le C/(1+|x|)$ will be used below.

Set

\[
 D=\max\{1,6\tanh\beta_c\},\qquad
 B_n=\sum_{k=0}^{n-1}D^k.
 \tag{OF6}
\]

The logarithmic window means $1\le n=n(a)\le c\log(1/a)$, where
$c\log D<1/6$ if $D>1$; for $D=1$, every fixed finite $c$ is allowed.
In this window $a^{1/6}B_n\to0$. All bounds below are uniform over
the declared profile family and parity words.

## 3. A stationary reference coupling with a finite causal cone

Start both paths with the same $\sigma^0\sim\mu$. At every update and
site, use the same fresh uniform random variable for the shifted and
unshifted Bernoulli thresholds. Call the coupled outputs
$\sigma^{u,j}$ and $\sigma^{0,j}$. Conditional on the common initial
configuration, the collection of update uniforms is independent.

For the one-site threshold $p(B)=(1+\tanh B)/2$, changing one neighboring
spin changes $p$ by at most $\tanh\beta_c$, uniformly in any additional
field. Also $|p(B+s)-p(B)|\le |s|/2$. Therefore the disagreement
probabilities, conditional on the initial configuration, satisfy

\[
 p_j(x)\le\tanh\beta_c\sum_{y\sim x}p_{j-1}(y)
                    +\frac a2|u_j(ax)|\quad(x\in I_j),
 \qquad p_j(x)=p_{j-1}(x)\quad(x\notin I_j).
 \tag{OF7}
\]

Iterating this positive inequality, with $p_0=0$, proves

\[
 p_n(x)\le C a B_n W(ax),\qquad an\le1,
 \tag{OF8}
\]

where $W$ is a fixed rapidly decreasing envelope. To see that the
constant is uniform in $n$, first retain the supremum of all profiles
over lattice shifts of radius $n$. The physical shifts have radius
at most one; bounded Schwartz seminorms then dominate that supremum
by one common envelope. OF6 bounds the recursion whether or not a
particular half-sweep updates $x$.

For a record supported in a fixed ball of radius $r$, the difference

\[
 Z_x=F_x(\sigma^{u,n})-F_x(\sigma^{0,n})
 \tag{OF9}
\]

depends, conditional on the initial configuration, only on uniforms
in a spatial cone of radius at most $n+r$. Thus $Z_x$ and $Z_y$ are
conditionally independent when their cones are disjoint. A residue
class coloring uses at most
$L_n\le C_r(1+n)^3$ colors. Moreover $|Z_x|\le2\|F\|_\infty$ and
$\Pr(Z_x\ne0\mid\sigma^0)\le C_F aB_nW(ax)$.

Here is the elementary concentration bound used for this conditional
array. If $|Z_x|\le C$, $\Pr(Z_x\ne0)\le p_x$, and variables in each
of $L$ colors are independent, Hölder across the colors and the
one-variable exponential series give

\[
 \log E\exp\left[t\sum_xc_x(Z_x-EZ_x)\right]
 \le C t^2 L\sum_xc_x^2p_x
                 \exp\bigl(C|t|L\|c\|_\infty\bigr).
 \tag{OF10}
\]

Indeed $E|Z_x-EZ_x|^k\le C^k p_x$ for $k\ge2$; apply this at
parameter $Lt c_x$, multiply within each color, and take its
$L$th root. Finite sums prove OF10 first, and the summable profiles
permit passage to the full lattice. The corresponding Bernstein
moment bound is

\[
 \left\|\sum_xc_x(Z_x-EZ_x)\right\|_p
 \le C_p\left[(L\sum_xc_x^2p_x)^{1/2}
                           +L\|c\|_\infty\right].
 \tag{OF11}
\]

The same estimates hold with a fixed exponential of the absolute
value inserted into the moment, provided the displayed small
parameters stay bounded. These are conditional estimates uniform
in the initial spin configuration.

## 4. Magnetic transport and the cancellation needed for even fields

### 4.1 Magnetic fields

For a magnetic test, the absolute conditional mean difference is at
most $C b_a a^{-2} B_n$ by OF8. Applying OF10--OF11 with coefficients
$b_a f(ax)$ gives

\[
 \|\Phi_a(f;\sigma^{u,n})-\Phi_a(f;\sigma^{0,n})\|_p
 \le C_p\left[
       \frac{b_a}{a^2}B_n
       +\frac{b_a}{a}\sqrt{B_nL_n}
       +b_aL_n\right].
 \tag{OF12}
\]

Compatible fixed exponential moment bounds follow from OF10 and the
same bound on the conditional mean. In the logarithmic window, the
first term dominates the other two. OF4 then makes this magnetic
error $O(a^{1/6}B_n)$.

### 4.2 The conditional mean of an even record

An absolute disagreement estimate alone would leave an order-one
mean for OF5. Its spin parity supplies the missing cancellation.
Scale every shift by a common real parameter $\lambda\in[0,1]$,
and put

\[
 T_x(\lambda;\sigma^0)
   =E[F_x(\sigma^{\lambda u,n})\mid\sigma^0].
 \tag{OF13}
\]

Only the update variables in the backward cone of $x+\operatorname{supp}F$
matter for this expectation. There are at most $C_r(1+n)^4$ such
site-time updates. The logarithmic derivative of each transition
probability is

\[
 a u_j(ay)\bigl(\sigma_y^j
       -\tanh(\beta_cH_y^{j-1}+\lambda a u_j(ay))\bigr),
 \tag{OF14}
\]

and its second logarithmic derivative is bounded in absolute value
by $a^2u_j(ay)^2$. Differentiating this finite causal-cone path
probability therefore gives the uniform Taylor expansion

\[
 T_x(1)-T_x(0)
   =a\sum_{j,z}u_j(a(x+z))V_{j,z,x}(\sigma^0)
                    +O\bigl(a^2(1+n)^8W(ax)^2\bigr).
 \tag{OF15}
\]

There are at most $C_r(1+n)^4$ terms. Each $V_{j,z,x}$ is the
zero-shift conditional expectation of $F_x$ times the corresponding
heatbath innovation, with the factor $a u_j$ removed. It is bounded
by $2\|F\|_\infty$, supported within distance $n+r$ of $x$, and
**spin-odd**, since $F$ is even and the innovation is odd. Its total
coordinate oscillation is at most $C_F(1+n)^3$. Translation by a
fixed parity class makes each such record translation covariant;
the finite periodic masks add only a fixed multiplicity.

Multiply OF15 by $a^2h(ax)$ and sum. For each fixed $(j,z)$, the
inherited odd oscillation estimate bounds the variance proxy of its
$a^3$-weighted field by

\[
 C a^6(1+n)^6\sum_{x,y}W_1(ax)W_1(ay)G(x-y)
          \le C a(1+n)^6.
 \tag{OF16}
\]

The shifts $az$ stay in a bounded physical ball when $an\le1$.
The original infrared bound proves the last inequality uniformly
for the resulting weighted profiles. Hölder across the at most
$C(1+n)^4$ terms gives a Gaussian proxy $Ca(1+n)^{14}$ for their
sum. Consequently the conditional mean of the complete even-field
difference obeys

\[
 \left\|E[E_a^F(h;\sigma^{u,n})
          -E_a^F(h;\sigma^{0,n})\mid\sigma^0]\right\|_p
 \le C_p\left[(1+n)^7\sqrt a+a(1+n)^8\right].
 \tag{OF17}
\]

The first term has its stated sub-Gaussian envelope; the second is a
pointwise deterministic remainder. No matching rate for a growing
local record, and no correlation estimate under a changed retained
law, is used.

### 4.3 Conditional noise and the complete even-field estimate

Use OF10--OF11 with $c_x=a^2h(ax)$ for the centered part left after
OF17. Its Bernstein variance budget is at most $Ca^2B_nL_n$, and
its scale parameter is at most $Ca^2L_n$. Thus

\[
 \|E_a^F(h;\sigma^{u,n})-E_a^F(h;\sigma^{0,n})\|_p
 \le C_p\left[(1+n)^7\sqrt a+a(1+n)^8
                   +a\sqrt{B_nL_n}+a^2L_n\right].
 \tag{OF18}
\]

All fixed exponential-weighted moments obey the same vanishing
scale in the logarithmic window. In that window, OF12 and OF18
together are bounded by

\[
 \varepsilon_{a,n}
    =C\left[\frac{b_a}{a^2}B_n+(1+n)^7\sqrt a\right]
    \le C_M\left[a^{1/6}B_n+(1+n)^7\sqrt a\right]
       \longrightarrow0.
 \tag{OF19}
\]

For OF18, its noise and remainder are dominated by the right side
of OF19 in the declared logarithmic window. One can retain OF12
and OF18 directly for other time windows; no larger window is
asserted here.

## 5. Complete source, moment, and field comparison

For fixed Schwartz tests and finitely many fixed local even records,
put

\[
 X_a(z,s)=\sum_jz_j\Phi_a(f_j)+\sum_ks_kE_a^{F^k}(h_k).
 \tag{OF20}
\]

On every fixed complex magnetic-source ball and a sufficiently small
fixed common complex even-source neighborhood,

\[
 \boxed{\left|\partial_z^\alpha\partial_s^\gamma
       \left(\mu_a^{[n]}e^{X_a(z,s)}-\mu e^{X_a(z,s)}\right)\right|
       \le C_{\alpha,\gamma}\varepsilon_{a,n}.}
 \tag{OF21}
\]

The bounds are uniform for the fixed-word and logarithmic-word
regimes above. To prove the undifferentiated assertion, evaluate
the two sources in the coupling. The unshifted endpoint has law
$\mu$. The inequality
$|e^{X+Y}-e^X|\le e^{\operatorname{Re}X}|Y|e^{|Y|}$,
Hölder, OF12--OF19, and the original magnetic/even exponential
envelopes give the stated error. Choose the even-source neighborhood
strictly inside the original Laplace neighborhood to reserve the
Hölder moments. Every fixed derivative follows from Cauchy's
formula on slightly larger source sets.

No smallness restriction on the fixed real update coefficients is
needed: they enter the bounded Schwartz family, and their microscopic
fields are $a u_j$. This differs from omitting the conditional
normalizers and then trying to control the resulting even action.

The same coupling proves the field statement. The estimates above
are controlled by continuous Schwartz seminorms, uniformly over the
declared time window. Choose a stronger Hilbert-Schwartz norm with
Hilbert--Schmidt embedding into the seminorm-controlling space, and
sum the squared coupling estimates along an orthonormal basis.
The joint field difference tends to zero in a fixed negative Hilbert
space, hence in the common $\mathcal S'$ realization. Tightness and
joint subsequential limits transfer, as do every fixed mixed moment
by OF21. This uses the same negative-Hermite passage as the
[contact Gaussian theorem][noise], Section 6.3.

In particular, at actual fixed-bump variance normalization the
ordered endpoints preserve every already existing joint
magnetic/even subsequential limit. No fixed pure-power exponent or
full-law uniqueness is concluded.

## 6. Exact path likelihood and the retained compensators

At update $j$, evaluated on its input retained configuration, write

\[
 \begin{split}
 A_{j,a}&=a\sum_{x\in I_j}u_j(ax)(\sigma_x^j-m_x),\\
 C_{j,a}&=\sum_{x\in I_j}
 \left[\log\frac{\cosh(\beta_cH_x+a u_j(ax))}
                     {\cosh(\beta_cH_x)}-a u_j(ax)m_x\right].
 \end{split}
 \tag{OF22}
\]

Then, exactly,

\[
 \frac{dQ_a^u}{dQ_a^0}
       =\exp\left\{\sum_{j=1}^n(A_{j,a}-C_{j,a})\right\}.
 \tag{OF23}
\]

Each factor has conditional expectation one under the reference
transition, so the partial products form an exponential martingale
on path space. At every fixed mesh the Schwartz sums are absolutely
convergent, giving positive finite densities. The compensators are
not optional. For one step only, the endpoint density is exactly
$e^{A_{1,a}-C_{1,a}}d\mu$. For several steps, OF23 is a path identity;
it is not the product of endpoint densities evaluated on one final
spin configuration.

With $q_x=1-m_x^2$ and $\bar q=\mu q_0$, the compensator is

\[
 \begin{split}
 C_{j,a}&=P_{j,a}+V_{j,a}
          -\frac{a^3}{3}\sum_{x\in I_j}u_j(ax)^3m_xq_x+O(a),\\
 P_{j,a}&=\frac{a^2\bar q}{2}\sum_{x\in I_j}u_j(ax)^2,\\
 V_{j,a}&=\frac{a^2}{2}\sum_{x\in I_j}u_j(ax)^2(q_x-\bar q).
 \end{split}
 \tag{OF24}
\]

This is the same local expansion as MT7, now retained along the
ordered history. Under the stationary reference path each cubic
term is $O_{L^p}(\sqrt a)$, so the sum of expansion errors is
$O_{L^p}(n\sqrt a)$. This last observation is not used to discard
the exact compensators or to infer a growing-time density bound.
The source comparison used the coupling instead.

### Path entropy asymptotics

The exact path chain rule and OF24 give

\[
 \begin{split}
 D(Q_a^0\Vert Q_a^u)&=\sum_{j=1}^nP_{j,a}+O(an),\\
 D(Q_a^u\Vert Q_a^0)&=\sum_{j=1}^nP_{j,a}+O\bigl(a(1+n)^9\bigr).
 \end{split}
 \tag{OF25}
\]

The first formula uses stationarity of every unshifted time marginal,
$\mu V_{j,a}=0$, and oddness of $m_xq_x$, which also removes the
mean cubic term. The fourth-order Taylor remainder sums to $O(a)$
per update.

For the second formula, the one-site conditional entropy equals
$s\ell_x'(s)-\ell_x(s)$, where
$\ell_x(s)=\log[\cosh(\beta_cH_x+s)/\cosh(\beta_cH_x)]-s m_x$.
It is $s^2q_x/2-2s^3m_xq_x/3+O(s^4)$. For any bounded local even
record $F$, apply the causal-cone path differentiation used in OF15
to its expectation, with all preceding shifts multiplied by a
common $\lambda$. The derivative at zero vanishes by spin-flip
symmetry, and the second derivative is bounded by
$Ca^2(1+j)^8$. Thus

\[
 |\mu_a^{[j-1]}F-\mu F|\le Ca^2(1+j)^8
       \quad(F\text{ even}),\qquad
 |\mu_a^{[j-1]}O|\le Ca(1+j)^4
       \quad(O\text{ odd}).
 \tag{OF26}
\]

Use this for $F=q_x$ and $O=m_xq_x$, uniformly in $x$; the update
profile weights remain summable. The $q$ contribution beyond
$P_{j,a}$ is $O(a(1+j)^8)$, the cubic contribution is
$O(a(1+j)^4)$, and the fourth-order contribution is $O(a)$.
Summing gives OF25. This proof uses only bounded local records,
causal locality, and spin-flip symmetry, not M0. The error in each
path entropy tends to zero on the logarithmic window.

## 7. The endpoint remains microscopically distinguishable

Suppose the final profile is one fixed nonzero $u\in\mathcal S$;
more generally a uniformly bounded profile family with a uniform
positive $L^2$ lower bound suffices. Denote the final parity by $I$,
and define on the endpoint spin configuration

\[
 A_a=a\sum_{x\in I}u(ax)(\sigma_x-m_x),\qquad
 S_a=a^2\sum_{x\in I}u(ax)^2\asymp a^{-1}.
 \tag{OF27}
\]

Under $\mu$, conditional centering and independence give
$\mu A_a=0$ and $\operatorname{Var}_\mu A_a=\bar q S_a$.
Under $\mu_a^{[n]}$, the final conditional law given $I^c$ is
exactly the shifted product kernel, regardless of every preceding
update and of its retained marginal. For small enough $a$, let
$q_*=\operatorname{sech}^2(6\beta_c+1)>0$. The mean-value theorem
then gives, uniformly in that retained configuration,

\[
 E[A_a\mid I^c]
   =a\sum_{x\in I}u(ax)
       [\tanh(\beta_cH_x+a u(ax))-\tanh(\beta_cH_x)]
       \ge q_* S_a,
 \qquad \operatorname{Var}(A_a\mid I^c)\le S_a.
 \tag{OF28}
\]

The event $A_a>q_*S_a/2$ therefore has original probability $O(a)$
and endpoint probability $1-O(a)$ by Chebyshev. In the convention
where total variation lies in $[0,1]$,

\[
 \boxed{\|\mu_a^{[n]}-\mu\|_{\mathrm{TV}}\ge1-Ca.}
 \tag{OF29}
\]

The bound is independent of the preceding retained marginal and
does not require the logarithmic window. A final zero-shift update
need not have this property; for example, it can undo an immediately
preceding shifted update on the same parity. The last-nonzero-profile
hypothesis is material.

### Endpoint entropy bounds require the conditional chain rule

OF29 alone does not give a lower bound of order $a^{-1}$ for relative
entropy. Instead use the exact terminal conditional kernels. Write
$\mu=\nu K_{I,0}$ and $\mu_a^{[n]}=\nu'K_{I,a u}$. For each retained
configuration, each directed one-site Bernoulli relative entropy
is at least $q_*s^2/2$, where $s=a u(ax)$: both are Bregman
remainders of $\log\cosh$, whose second derivative on the relevant
interval is at least $q_*$. Conditional independence and the entropy
chain rule hence give

\[
 \begin{split}
 D(\mu_a^{[n]}\Vert\mu)
    &=D(\nu'\Vert\nu)+E_{\nu'}D(K_{I,a u}\Vert K_{I,0})
       \ge \tfrac12q_*S_a,\\
 D(\mu\Vert\mu_a^{[n]})
    &=D(\nu\Vert\nu')+E_\nu D(K_{I,0}\Vert K_{I,a u})
       \ge \tfrac12q_*S_a.
 \end{split}
 \tag{OF30}
\]

Conversely, every conditional directed entropy at every update is
at most $C a^2\sum_xu_j(ax)^2\le C/a$, uniformly in the input
configuration, since $(\log\cosh)''\le1$. The path chain rule and
data processing to the endpoint prove

\[
 \boxed{\frac c a\le
       D(\mu_a^{[n]}\Vert\mu),\ D(\mu\Vert\mu_a^{[n]})
                 \le\frac{Cn}{a}.}
 \tag{OF31}
\]

For one update, the two endpoint entropies are exactly the respective
path entropies, and both equal $P_{1,a}+O(a)$. For several updates,
OF25 is only a path asymptotic; an endpoint equality with the sum of
the path costs is not claimed.

## 8. What this does and does not settle

The exact normalized contact factors generate a class of explicit
ordered perturbations whose joint slow fields can be compared under
M0 alone, while their microscopic endpoint laws separate. The proof
does not assume attractiveness, a spectral gap, or a critical
correlation inequality for any changed intermediate law. It uses a
stationary reference path, finite causal cones, and original-law odd
oscillation control.

The time window is short enough that the elementary disagreement
growth can be paid. It is not a construction of macroscopic critical
Glauber dynamics, and no claim of optimality for its logarithmic
bound is made. A simultaneous unnormalized action on both parities,
an equilibrium critical curve for the endpoint law, the signed
thermal direction, and the raw stress Ward residual remain separate
problems. The original full critical conformal-limit target remains
open.

[moderate]: https://github.com/TheorySwampland/ising-model-cache/blob/2b082f4daefcc7c6e6f7c627d61372c318f9f889/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/moderate-contact-tilts.md
[even]: https://github.com/TheorySwampland/ising-model-cache/blob/2b082f4daefcc7c6e6f7c627d61372c318f9f889/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/even-core-laplace-control.md
[odd]: https://github.com/TheorySwampland/ising-model-cache/blob/2b082f4daefcc7c6e6f7c627d61372c318f9f889/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/quasilocal-odd-matching.md
[noise]: https://github.com/TheorySwampland/ising-model-cache/blob/2b082f4daefcc7c6e6f7c627d61372c318f9f889/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/contact-gaussian-sector.md
[block]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/block-contact-source-flow.md
[continuous]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/continuous-score-source-flow.md
[resampling]: https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-resampling-path.md
