# The actual trace as an avoidance response of two original currents

Date: 2026-10-29 (America/Los_Angeles). Eleventh exploration batch.
Starting repository snapshot: `40a552f42f1e9cab3f39244c310d57bcc18f3796`.
The unit entry was read in full. These are author-level exploratory
derivations, without independent review, formal verification, or a
claim of literature priority. The original conformal-limit problem
remains open.

**Twelfth-batch continuation.** [Rooted current transport](rooted-current-transport.md),
RT14--RT22, proves that nearest-neighbor zero avoidance is equivalent
to zero avoidance for both axial and face-diagonal roots, and then
for every fixed root pair. It also gives exact Poisson root-edge
marginals and improved asymptotic constant bounds. No avoidance
probability is proved zero. [Growing stress collars](current-stress-local-transport.md),
CT24b--CT24c, links this collision question to the growth of the
separate scalar source-contact coefficient.

**Thirteenth-batch continuation.** [Collision geometry](rooted-collision-geometry.md),
RG1, now proves that either the axial or the face-diagonal
zero-avoidance condition alone is equivalent to the
nearest-neighbor condition, hence to every fixed pair.
Either one would activate both the trace and all fixed local-even
field consequences below. The weighted trace condition remains a
separate, potentially weaker sufficient target, and no rooted
collision probability has been proved zero.

**Fourteenth-batch continuation.** [Plane spectral response](plane-spectral-response.md),
PS2 and PS16a--PS16b, provides a separate sufficient route:
zero plane spectral atom is equivalent to \(\chi(R)=o(R^2)\)
and to \(\sum_{|x|\le R}G(x)^2=o(R)\). The coefficientwise
thermal envelope then gives the trace deficit and all fixed
centered local-even \(a^2\)-field conclusions, including the
previously stated moment and source comparisons. M0 is needed
when magnetic sources are included. The atom is not proved zero,
and no equivalence with the rooted collision conditions or a
converse from the trace deficit is asserted. PS26--PS35 also
records the distinct averaged spectral dipole response; the
pointwise normal-height ratio remains open.

## 1. Outcome and inputs

The actual axial trace in [JW](joint-retained-stress-source.md), JW25,
has a positive response representation using two original long currents.
It does not require an extra sourceless current or a change of source law.
There are four consequences.

1. Its susceptibility deficit is exactly a weighted avoidance deficit
   for the two crossed pairings. A local completion argument gives a
   strict uniform improvement of the ordinary Wick upper bound.
2. The public original-Ising local-current limit and mixing theorems
   reduce a sufficient condition for the deficit to one specified
   probability for two currents rooted at distance two. Only a one-sided
   use of local convergence is made; a nonlocal connection limit is not
   assumed in dimension three.
3. Disjoint potential connections in the actual parity completion
   give an exponential bound, a finite-window certificate, and an
   explicit sufficient condition on the limiting rooted law.
4. The resulting trace modulus directly controls the complete
   pressure-corrected one-tensor mean-source error. An analogous
   nearest-neighbor rooted condition makes every fixed local-even
   field with coefficient $a^2$ vanish in the original state.

The probability conditions in items 2--4 are **not proved to hold**.
The strict improvement in item 1 is a constant improvement, not a
new decay exponent.

We use the critical infinite-volume free nearest-neighbor Ising state
$\mu$ from the problem, and $G(x,y)=\mu(\sigma_x\sigma_y)$.
The inherited infrared estimate is
$G(x,y)\le C(1+|x-y|)^{-1}$. The source comparison and its exact
necessity test are JW18--JW30a. The coefficientwise thermal comparison
is [EC](even-core-thermal-envelope.md), EC13--EC18.

Two public current inputs are used at their stated dimension-three
scope: Panis, [*The incipient infinite cluster of the FK-Ising model
in dimensions $d\ge3$ and the susceptibility of the high-dimensional
Ising model*](https://arxiv.org/html/2406.15243v2), Theorem 2.5, gives
qualitative mixing between a fixed inner window and an arbitrarily
distant exterior for finitely many original sourced currents;
Theorem 3.1 gives their local limits when remote endpoints tend to
infinity, uniformly over their directions. The finite switching
identity is its Lemma 2.3. These results concern the original Ising
model. We do not use the paper's $d>4$ localization of global avoidance,
nor the additional $d\ge4$ conclusions of Proposition 3.3.

The exact parity/completion representation is already recorded in
session 3's [native geometry][NG], NG1--NG3, with its earlier sources
credited there. It is reused below, not registered as a new result.
All other proofs in this note are given explicitly.

## 2. A finite-graph identity with both crossed pairings

Work first in a finite free box $H$. Write

\[
Z_H^A=\sum_{\partial n=A}\prod_{e\in E(H)}
                         \frac{\beta_c^{n_e}}{n_e!},
\qquad
\mathbb P_H^{uv,wz}=\mathbb P_H^{\{u,v\}}
                           \otimes\mathbb P_H^{\{w,z\}}.
\tag{TC1}
\]

Each current in this product has exactly its displayed two sources.
For four distinct sites $a,b,c,d$, define the two positive quantities

\[
\begin{split}
K_H(ac;bd)&=G_H(a,c)G_H(b,d)
     \mathbb P_H^{ac,bd}(a\not\leftrightarrow b),\\
K_H(ad;bc)&=G_H(a,d)G_H(b,c)
     \mathbb P_H^{ad,bc}(a\not\leftrightarrow b).
\end{split}
\tag{TC2}
\]

Connectivity in TC2 is in the support of $n_1+n_2$ on the whole
finite graph. Then

\[
\boxed{
\operatorname{Cov}_{\mu_H}(\sigma_a\sigma_b,\sigma_c\sigma_d)
                         =K_H(ac;bd)+K_H(ad;bc).}
\tag{TC3}
\]

**Proof.** In the ensemble with source sets $\{a,b,c,d\}$ and
$\varnothing$, switching gives

\[
G_H(a,b)G_H(c,d)
=\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle_H
        \mathbb P_H^{abcd,\varnothing}(a\leftrightarrow b).
\tag{TC4}
\]

Every component of the union meets the four-source set in an even
number of vertices. On $\{a\not\leftrightarrow b\}$ the source
partition is therefore exactly $ac\mid bd$ or $ad\mid bc$.
Switching once more on each of these two disjoint events changes
the source allocation to respectively $(ac,bd)$ and $(ad,bc)$,
without changing the union-dependent event. Division by
$(Z_H^\varnothing)^2$ proves TC3. In particular there is no factor
two in front of either term. Both probabilities describe avoidance,
not the connection event in the usual negative fourth-cumulant
formula. This proof also shows why four distinct labels are convenient.
We separate the finitely many overlapping trace pairs below. $\square$

Discarding the probabilities recovers the usual positive Wick upper
bound. Keeping them identifies precisely what improvement is needed.

## 3. Exact parity completion and a strict microscopic improvement

Set $t=\tanh\beta_c$ and $p=t^2$. For $\zeta_i=\{e:n_{i,e}
\text{ is odd}\}$, direct summation of the edge weights gives

\[
\mathbb P_H^A(\zeta=F)
 =\frac{t^{|F|}\mathbf1_{\{\partial F=A\}}}
        {\sum_{\partial F'=A}t^{|F'|}}.
\tag{TC5}
\]

Conditional on each parity graph, the edge counts are independent.
A parity-odd edge is occupied. A parity-even count is zero with
probability $\operatorname{sech}\beta_c$. Consequently, if
$O=\zeta_1\cup\zeta_2$, the support of the original sum has the
exact conditional law

\[
\operatorname{supp}(n_1+n_2)\ \overset{\rm law}=\ O\cup\mathcal B,
\qquad
\mathcal B\sim\operatorname{Ber}(p)^{E(H)},
\qquad\mathcal B\perp(\zeta_1,\zeta_2).
\tag{TC6}
\]

All parity components are retained, including components with no
source. $\mathcal B$ is the even part of the same two currents in a
support coupling; it is not a third current, an FK configuration,
or an independently changed Ising model.

Suppose $a=-e_i,b=e_i,c=y-e_j,d=y+e_j$, and $|y|_\infty\ge3$.
In the first crossed law, the parity graph $O$ connects $a$ to $c$
and $b$ to $d$. This follows already from the two-source parity
constraint of each individual graph. If these two components meet,
the conditional avoidance probability is zero. Otherwise the paths

\[
(-e_i,0,e_i),\qquad(y-e_j,y,y+e_j)
\tag{TC7}
\]

are two ways of joining the distinct source components. Each uses
at most two edges missing from $O$, and their missing-edge sets
are disjoint. Conditional on $O$, each path is completed with
probability at least $p^2$, independently of the other path's
completion. The same argument works for the other crossed law.
Thus

\[
\boxed{
\operatorname{Cov}_{\mu_H}(\sigma_{-e_i}\sigma_{e_i},
              \sigma_{y-e_j}\sigma_{y+e_j})
\le (1-p^2)^2\,
 \bigl[G_H(-e_i,y-e_j)G_H(e_i,y+e_j)
      +G_H(-e_i,y+e_j)G_H(e_i,y-e_j)\bigr].}
\tag{TC8}
\]

Exhausting $H$ proves the same inequality for $\mu$. The factor is
$ (1-\tanh^4\beta_c)^2<1 $. If each local pair is a nearest-neighbor
edge and the two edges are disjoint, the same proof gives
$(1-p)^2=(1-\tanh^2\beta_c)^2$ instead. No current mixing or
critical exponent is used for these constant improvements.

The improvements do not imply an $o(1)$ factor. Repeating an
overlapping endpoint completion trial would falsely count the
same Bernoulli variables several times; independent opportunities
must use disjoint missing edges.

## 4. The actual trace criterion in the original current law

Recall the specified density

\[
\tau_x=\frac{\beta_c}{2}\sum_{i=1}^3
                         (1-\sigma_{x-e_i}\sigma_{x+e_i}),
\qquad
\chi_\tau(R)=\sum_{|y|_\infty\le R}
                         \operatorname{Cov}_\mu(\tau_0,\tau_y).
\tag{TC9}
\]

All covariances in this sum are nonnegative. For $|y|_\infty\ge3$,
TC3 gives

\[
C_{\tau,H}(y)=\frac{\beta_c^2}{4}
     \sum_{i,j=1}^3\{K_H(-e_i,y-e_j;e_i,y+e_j)
                    +K_H(-e_i,y+e_j;e_i,y-e_j)\},
\tag{TC10}
\]

where the longer notation records the two source pairs. There are
18 nonnegative terms, with their actual physical two-point weights.
For fixed real $R\ge3$, let $\mathfrak M_{R,H}$ be the finite
measure on $(y,i,j,\pi,n_1,n_2)$ with $3\le|y|_\infty\le R$,
$\pi\in\{1,2\}$, whose term has mass

\[
\frac{\beta_c^2}{4R}
             G_H(a,c_\pi)G_H(b,d_\pi)\,
                  d\mathbb P_H^{ac_\pi,bd_\pi},
\quad
(c_1,d_1)=(y-e_j,y+e_j),\quad(c_2,d_2)=(y+e_j,y-e_j).
\tag{TC11}
\]

The original infrared bound and $G_H\le G$ imply
$\mathfrak M_{R,H}(1)\le C$, uniformly in $R,H$. Indeed, each
weight is $O((1+|y|)^{-2})$ and its sum is $O(R)$.
TC10 then gives the exact identity

\[
\boxed{
\frac{\chi_\tau(R)}R
=\frac1R\sum_{|y|_\infty\le2}C_\tau(y)
 +\lim_{H\uparrow\mathbb Z^3}
       \mathfrak M_{R,H}(\mathbf1_{\{a\not\leftrightarrow b\}}).}
\tag{TC12}
\]

For each fixed $R$ the limit exists because its entire finite sum
equals a sum of spin covariances. The formula does not require
exchanging a nonlocal current event with a local weak limit.
The first term is $O(R^{-1})$. Therefore the JW30/JW30a scalar
condition is **equivalent** to the vanishing of the second term
as $R\to\infty$, with the displayed order of limits.

This is different from the macroscopic four-separated-source
connection budget used for a Binder lower bound. Here the two
roots at each end stay a fixed microscopic distance apart, the
source weights are TC11, and the event is avoidance. A positive
Binder budget does not by itself estimate TC12.

## 5. A canonical rooted-current sufficient condition

For $L\ge2$, consider two independent original critical current
limits rooted at $-e_1$ and $e_1$, with their other sources at infinity:

\[
\mathbb P_{\rm ax}^{\infty}
  :=\mathbb P^{(-e_1)\infty,(e_1)\infty}.
\]

Existence of this probability law on local integer-count events is
the cited public theorem. Define

\[
\theta_{{\rm ax},L}
 :=\mathbb P_{\rm ax}^{\infty}
       (-e_1\not\leftrightarrow e_1\text{ using only edges of }B_L),
\qquad
\theta_{\rm ax}:=\lim_{L\to\infty}\theta_{{\rm ax},L}.
\tag{TC13}
\]

The probabilities decrease with $L$. Thus $\theta_{\rm ax}$ is
precisely the probability that the roots remain disconnected in
the complete union. Cubic symmetry makes the corresponding
quantity the same for every axial orientation. It is a number
for the fixed original model, not a parameter chosen at each scale.

Let

\[
\mathcal W_\tau(y)=\frac{\beta_c^2}{4}\sum_{i,j=1}^3
 \bigl[G(-e_i,y-e_j)G(e_i,y+e_j)
      +G(-e_i,y+e_j)G(e_i,y-e_j)\bigr].
\tag{TC14}
\]

Then

\[
\boxed{
\limsup_{|y|_\infty\to\infty}
             \frac{C_\tau(y)}{\mathcal W_\tau(y)}
                       \le\theta_{\rm ax}^{\,2}.}
\tag{TC15}
\]

All denominators are positive. No asymptotic ratio of displaced
two-point functions is required.

**Proof.** Fix $L$. In a finite source-current sample from the
first crossed pairing, global avoidance implies both

\[
E_{i,L}=\{-e_i\not\leftrightarrow e_i\text{ in }B_L\},\qquad
F_{j,L,y}=\{y-e_j\not\leftrightarrow y+e_j
                                    \text{ in }y+B_L\}.
\tag{TC16}
\]

The second implication uses that each individual current connects
its own two sources in the finite graph. For the other crossed
pairing the two endpoint labels are exchanged and the same
implication holds. First exhaust the free outer box. TC3 then
bounds each crossed contribution by its two-point weight times
the probability of the local event $E_{i,L}\cap F_{j,L,y}$ under
the infinite-volume fixed-source law.

The cited local-current limit gives
$\mathbb P(E_{i,L})\to\theta_{{\rm ax},L}$. Translate by $-y$
and reverse the source pairs to obtain the same limit for
$\mathbb P(F_{j,L,y})$. Both limits are uniform outside large
endpoint boxes. The cited inner/exterior mixing theorem, applied
to two independent currents at once, gives

\[
\mathbb P^{ac_\pi,bd_\pi}
                 (E_{i,L}\cap F_{j,L,y})
                =\theta_{{\rm ax},L}^{\,2}+o_L(1),
\qquad |y|_\infty\to\infty,
\tag{TC17}
\]

uniformly over the finite list $i,j,\pi$. The moving right window
lies in the permitted distant exterior. In particular, the two
remote sources need not be macroscopically separated from each
other. Sum the positive crossed terms, divide by TC14, then take
$|y|\to\infty$ and finally $L\to\infty$. This proves TC15. $\square$

Only upper bounds by local events were used. An equality between
a limit of finite-endpoint **global** avoidance probabilities and
$\theta_{\rm ax}^2$ has not been established. Nor does the proof
say that $\theta_{\rm ax}$ vanishes.

In particular,

\[
\boxed{
\theta_{\rm ax}=0
\quad\Longrightarrow\quad
C_\tau(y)=o(\mathcal W_\tau(y))
\quad\Longrightarrow\quad
\chi_\tau(R)=o(R).}
\tag{TC18}
\]

For the last implication, split the sum at any fixed sufficiently
large radius, and use $\sum_{|y|\le R}\mathcal W_\tau(y)\le CR$.
This is through all real radii. The rooted collision condition is
sufficient; it is not asserted to be necessary for the integrated
deficit. For example, the entire Wick-weight sum could already be
$o(R)$ without that condition.

## 6. Finite disjoint completion opportunities

The preceding rooted condition has an explicit geometric sufficient
condition which retains the complete original parity background.
Fix a finite vertex window $W$ containing two roots $a,b$ and reveal
$O|_{E(W)}$. If $a,b$ are already connected, set $J_W(O)=+\infty$.
Otherwise let $C_a^W,C_b^W$ be their distinct parity components in
the window. For a nearest-neighbor path $P$ in $W$ between these
components, put $D(P)=E(P)\setminus O$. It is nonempty. Define

\[
J_W(O)=\max_{\mathscr P}
       \sum_{P\in\mathscr P}p^{|D(P)|},
\tag{TC19}
\]

where $\mathscr P$ ranges over finite path families with pairwise
disjoint sets $D(P)$. Paths can use any already-open parity
components, including unmarked ones. Shared parity edges do not
destroy independence; shared missing edges do.

Conditionally on $O$, the events that all edges in each $D(P)$
open in the completion are independent and have probabilities
$p^{|D(P)|}$. Any one completed path connects the roots. Therefore

\[
\boxed{
\mathbb P(a\not\leftrightarrow b\text{ in }W\mid O)
 \le\prod_{P\in\mathscr P}(1-p^{|D(P)|})
 \le e^{-J_W(O)}.}
\tag{TC20}
\]

In particular, if $N_{\ell,W}(O)$ is the maximum number of such
paths with at most $\ell$ missing edges and disjoint missing-edge
sets, then

\[
J_W(O)\ge p^\ell N_{\ell,W}(O),\qquad
\mathbb P(a\not\leftrightarrow b\text{ in }W\mid O)
                  \le e^{-p^\ell N_{\ell,W}(O)}.
\tag{TC21}
\]

Use the value $+\infty$ for $N_{\ell,W}$ if the roots already
connect in $O$. Every quantity here is a finite function of
parities in $W$. Optimizing the finite path family is legitimate
because it is done before revealing the independent completion.

The parity/completion coupling passes to the rooted local limit
on every finite window, with the same independent Bernoulli
variables. Hence, for axial roots and $W=B_L$,

\[
\theta_{{\rm ax},L}
\le E_{{\rm ax},{\rm parity}}^\infty e^{-J_{B_L}}
\le \mathbb P_{{\rm ax},{\rm parity}}^\infty
                  (N_{\ell,B_L}\le M)+e^{-p^\ell M}.
\tag{TC22}
\]

Here the parity law is exactly the parity projection of the two
independent rooted current limits, not two independently sampled
FK clusters. Thus either of the following would suffice:

\[
J_{B_L}\longrightarrow\infty\text{ in probability},
\quad\text{or, for some fixed }\ell,\quad
N_{\ell,B_L}\longrightarrow\infty\text{ in probability}.
\tag{TC23}
\]

These are unproved geometric conditions. They specify finite,
local quantities whose growth would pay TC18. The completion
being independent does not make the parity components independent
of their own sources or supply the growth in TC23.

There is also a direct finite-endpoint, source-weighted version
without any rooted limit. In the finite box, use complete parity
components and let $N_{\ell,H}$ count the corresponding bridges
between $a,b$. For every integer $M\ge0$, TC11--TC12 and TC21 give

\[
\frac{\chi_\tau(R)}R
 \le\frac CR+
       \limsup_{H\uparrow\mathbb Z^3}
            \mathfrak M_{R,H}(N_{\ell,H}\le M)
       +C e^{-p^\ell M}.
\tag{TC24}
\]

The measure in this formula is projected to its actual two parity
graphs when evaluating the count. The probabilities are not
renormalized after conditioning on a particular pairing or a
selected encounter. If the middle quantity tends to zero for
every fixed $M$, then first $R\to\infty$ and then $M\to\infty$
proves the trace deficit. More generally $M=M(R)$ can be used
if the displayed two errors have been estimated together.

## 7. An explicit modulus for the mean-source error

The qualitative local limits have a useful modulus form without
assigning them an invented rate. For fixed $L$, let
$\delta_L(N)\downarrow0$ bound, uniformly over $|y|_\infty\ge N$
and the finite list of crossed source configurations, the absolute
error in TC17. Take $N\ge2L+3$. The preceding proof gives

\[
\frac{\chi_\tau(R)}R
 \le C\left\{\frac NR+
                 \theta_{{\rm ax},L}^{\,2}+\delta_L(N)\right\},
\qquad R\ge N.
\tag{TC25}
\]

The near sum costs $CN$ by the original Wick/infrared bound,
and the remaining Wick sum costs $CR$. All constants are
independent of $R,N,L$, apart from the specified mixing modulus.

For a fixed smooth compact tensor test $h$, use the notation of JW:
$X_a$ is the joint magnetic/local-even source, $Y_a=KX_a$,
$c_a=\nu(\log Ke^{X_a}-Y_a)$, and
$\widehat{\mathcal T}_a^I=K\mathcal T_a^0-\mu\mathcal T_a^0$.
The original source neighborhood, its Hölder reserve, and M0 for
the magnetic part are exactly those of that note. Splitting $h$
into tracefree and scalar parts, JW19--JW20 imply

\[
\begin{split}
&\left|e^{-c_a}\mu[\widehat{\mathcal T}_a^I(h)e^{X_a}]
                 -\nu[\widehat{\mathcal T}_a^I(h)e^{Y_a}]\right|\\
&\hspace{12mm}\le C_{h,\mathcal K}
       \left\{a^{1/2}+
             \sqrt{a\,\chi_\tau(C_h/a)}\right\}\\
&\hspace{12mm}\le C_{h,\mathcal K}
       \left\{a^{1/2}+\sqrt{aN}
           +\theta_{{\rm ax},L}+\sqrt{\delta_L(N)}\right\}.
\end{split}
\tag{TC26}
\]

The first inequality uses only the variance identity for the
scalar trace and the weighted defect bound JW15. Conditional
expectation contracts its $L^2$ norm. $\mathcal K$ denotes a
fixed source compact with the original reserve. Uniform bounds
on enlarged complex compacts give all fixed source derivatives.

Under $\theta_{\rm ax}=0$, choose $L$, then $N$, and only then
send $a\downarrow0$. This pays the complete one-insertion
mean-source replacement through all meshes. The same order of
choices is available after any fixed number of source derivatives.
No polynomial rate in $a$ is asserted. The quadratic-source
formula JW32/JW40 remains valid without TC18 or TC23.

## 8. A nearest-neighbor collision condition removes every fixed even field

There is a parallel consequence which has a wider observable scope.
Define

\[
\theta_{{\rm nn},L}
 =\mathbb P^{0\infty,e_1\infty}
       (0\not\leftrightarrow e_1\text{ in }B_L),
\qquad \theta_{\rm nn}=\lim_{L\to\infty}\theta_{{\rm nn},L}.
\tag{TC27}
\]

Applying the proof of TC15 to two distant nearest-neighbor bonds
shows that their connected covariance is bounded by
$\theta_{{\rm nn},L}^2+o_L(1)$ times its complete crossed Wick
sum, uniformly over the finite orientation list. Therefore

\[
\boxed{
\theta_{\rm nn}=0\quad\Longrightarrow\quad
\left\|a^2\sum_xh(ax)(F_x-\mu F)\right\|_2\longrightarrow0
\quad\text{for every fixed bounded local even }F
\text{ and }h\in C_c^\infty.}
\tag{TC28}
\]

**Proof.** EC13--EC18 bounds the absolute covariance of two
translated copies of $F$ by a fixed nonnegative sum of translated
nearest-neighbor energy covariances. Each such covariance obeys
the two-window bound just derived. The finitely many bounded
shifts only change the near-region radius and fixed constants.
After multiplying by $a^4$ and summing against $|h(ax)h(ay)|$,
the near contribution is $O(aN)$ and the far contribution is
$O(\theta_{{\rm nn},L}^2+\delta_{F,L}(N))$. Choose $L,N,a$ in
that order. This proves TC28 without a magnetic normalization
premise or a pointwise spin exponent. $\square$

The inherited [even Laplace estimate](even-core-laplace-control.md)
is uniform on a fixed source neighborhood. Its exponential moment
bound and TC28 imply convergence to zero in every fixed $L^q$
and convergence of all finite joint even-field transforms on
smaller complex neighborhoods. With the inherited M0 magnetic
envelope, the same Hölder argument gives

\[
\mu\exp\!\left\{\Phi_a(H)+\sum_\alpha s_\alpha
       a^2\sum_xh_\alpha(ax)(F_{\alpha,x}-\mu F_\alpha)\right\}
              -\mu e^{\Phi_a(H)}\longrightarrow0,
\tag{TC29}
\]

locally uniformly on the original magnetic/even source domains,
with all fixed derivatives. This is a conditional removal of
the specified $a^2$ even fields; it does not identify their
nontrivial thermal normalization or a continuum stress tensor.
In particular TC28 applies to $F=\tau$, so
$\theta_{\rm nn}=0$ also suffices for JW30a. No equivalence
between $\theta_{\rm nn}=0$ and $\theta_{\rm ax}=0$ is claimed.

## 9. Scope and next estimate

The new exact interface is TC12. The new unconditional estimate
is TC8, with its finite-energy completion factor and no exponent
gain. TC15 identifies a canonical original-current obstacle:
does the two-root axial current limit have zero avoidance
probability? The bridge counts TC19--TC24 make one sufficient
mechanism finite and local. Current local mixing pays the
separation of the two endpoint windows, but does not itself
make either rooted avoidance probability vanish.

The latest session-8 [physical response][PR], PR25--PR27, was read
at the starting snapshot. Its power-rate comparison concerns
remote **even** source packets and a fixed source-free physical
window. It is not an estimate of the two odd roots in TC13.
The same snapshot's quartic local-IIC theorem has constants at
fixed quartic strength. Neither result is substituted for the
public original-Ising theorem used here or for TC23.

Nothing here proves a positive anomalous dimension, a signed
stress cancellation, the trace's critical deficit, a Binder
lower bound, or any part of the full-limit quantifiers beyond
the explicitly conditional comparisons. The exact hard-spin
model and the original free-state prescription are unchanged.

[NG]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-geometry.md
[PR]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/pinned-current-physical-response.md
