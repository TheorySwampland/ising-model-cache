# Arbitrary suppressive flag insertions on the real positive background

Date: 2026-10-28 (America/Los_Angeles). Forward continuation after
this unit's bf302bbe batch. The full ENTRY was reread. The input
is the original-pair remote-selection comparison in BIS; the
finite avoidance induction below is proved here. No mixing
estimate is assigned to a nonlinear hard-label posterior.

## 1. Result and scope

A bounded positive flag background admits arbitrarily strong
negative flag exponents, including hard good-flag constraints,
on the original retained-good region. The new assertion is
uniform in the number of suppressive factors. Its hypothesis is
a small conditional bad probability in the positive background,
not a small negative exponent.

Every finite avoidance denominator stays positive. Original bad
flags remain rare after every partial soft or hard suppression.
The total real pressure cost is at most one bounded cost per
suppressed site, even when its negative exponent tends to infinity.
Joint bad-flag moments and complete positive marked masses also
remain controlled. Positive and suppressive factors may overlap;
their entire product is kept throughout.

These are normalizer, conditional-chart, and real-pressure
statements. They do not yet give a local action for the signed
pressure or a spatial-mixing theorem for the suppressed spin law.
An exact global rejection representation and a direct complex
domain for summable flag sources are also obtained. The complex
claim is proved from absolute moment bounds, not inferred from
real probability contraction.

## 2. Original data and the actual positive background

Fix the retained interior record tau. Write K for its original
ordinary separator pair kernel, and keep the original zero-source
flags b_x, supported on Gamma_x. The retained-good region and the
constants are those of BPC and BIS:

\[
\begin{gathered}
G=\{x:\ell_x(\tau)\le\delta\},\qquad m=n+1,\qquad
|\Gamma_x|\le6n^2,\\
\epsilon=432\beta_c^2\chi n^2\rho^{m-2},\qquad
\eta=432\beta_c^2\chi n^2\rho^{mr-2},\\
\chi=105,\qquad \rho=2895/2956,\qquad n\ge2.
\end{gathered}
\tag{BSI1}
\]

For a finite positive insertion set Lambda, set

\[
W_+=\exp\!\left\{\sum_{y\in\Lambda}u_y^+b_y\right\},
\qquad 0\le u_y^+\le U_+,\qquad
\mu_+(f)=\frac{K(fW_+)}{K(W_+)}.
\tag{BSI2}
\]

The coefficients may depend on the fixed retained record.
For the BPG application Lambda is contained in G. The
remote-selection comparison used here also allows positive
centers outside G: its proof only needs the displayed amplitude
bound, while target rarity requires target centers in G.

Define

\[
p_0=\delta e^{\eta+2\epsilon+27U_+},\qquad
Q_+=\left[\delta e^{\eta+3\epsilon+27U_+}\right]^{1/8}.
\tag{BSI3}
\]

The following is the precise input from BIS9 and BIS11. If
I is a finite subset of G and g is a nonnegative function whose
raw support has distance at least m from every Gamma_x, x in I,
then, whenever mu_+(g)>0,

\[
\frac{\mu_+(b_xg)}{\mu_+(g)}\le p_0\quad(x\in I),
\qquad
\frac{\mu_+(b_Ig)}{\mu_+(g)}\le Q_+^{|I|},
\qquad b_I=\prod_{x\in I}b_x.
\tag{BSI4}
\]

When Q_+ is at least one the second estimate can simply be
replaced by the trivial probability bound. The useful regime
below has Q_+<1.

In BSI4 all remote positive factors and g are combined into one
nonnegative function in the original pair law. Only positive
factors centered in N_1^\infty(I) pay their bounded log amplitude.
This is why the estimate allows a remote avoidance event of
arbitrarily small probability. It assumes neither independence
of distant flags nor a new DSS estimate after conditioning.

## 3. Soft gates and the finite avoidance theorem

Let J be any finite subset of G. At each x in J choose
v_x in [0,infinity], and define

\[
\begin{gathered}
s_x=1-e^{-v_x}\in[0,1],\qquad
e^{-v_xb_x}:=1-s_xb_x,\\
W_J^-=\prod_{x\in J}(1-s_xb_x),\qquad
Z_J=\mu_+(W_J^-),\qquad
\mu_{+,s}(f)=\frac{\mu_+(fW_J^-)}{Z_J}.
\end{gathered}
\tag{BSI5}
\]

Thus v_x=infinity means the hard factor 1-b_x. Until the
positivity proof below, the final expression in BSI5 is only a
prospective definition.

Choose p in (0,1) such that

\[
\boxed{\quad p_0\le p(1-p)^{26}.\quad}
\tag{BSI6}
\]

One explicit sufficient choice is

\[
p_0\le\frac1{104},\qquad p=2p_0.
\tag{BSI7}
\]

Indeed, (1-2p_0)^26 is at least 1-52p_0 and hence at least 1/2.
The degenerate case p_0=0 has all good target flags zero almost
surely and is immediate; take p_0>0 for the formulas that use p.

Introduce independent uniform variables xi_x, independent of the
entire spin sample under mu_+. Define the failure event

\[
E_x=\{b_x=1,\ \xi_x\le s_x\},\qquad
A_H=\bigcap_{y\in H}E_y^c,\qquad
\mathbb P(A_H)=\mu_+\prod_{y\in H}(1-s_yb_y).
\tag{BSI8}
\]

This auxiliary probability space does not replace the original
interior or separator law by independent spins. Only the gates
are independent.

**Finite avoidance theorem.** Every finite A_H has positive
probability. For every good target x outside H,

\[
\boxed{\quad
\mathbb P(E_x\mid A_H)\le s_xp.
\quad}
\tag{BSI9}
\]

The statement holds simultaneously for every finite set of gates
and all their strengths in [0,1]. In particular, it holds after
removing any subset of the gates or weakening any of them.

**Proof.** First suppose every y in H has coarse sup-norm
distance at least two from x. After integrating out the uniforms,
the avoidance weight is
g_H=product_{y in H}(1-s_yb_y). Its raw support is separated from
Gamma_x by at least m. BSI4 gives, if the denominator is positive,

\[
\mathbb P(E_x\mid A_H)
=s_x\frac{\mu_+(b_xg_H)}{\mu_+(g_H)}
\le s_xp_0.
\tag{BSI10}
\]

Prove positivity and BSI9 by induction on the size of the
conditioning set. At size zero, positivity is trivial and BSI10
with g=1 gives the required bound.

Assume BSI9 for conditioning sets of size strictly below k.
For any H of size k, order its elements. The chain rule expresses
P(A_H) as a product of k terms, each at least 1-s_yp>0 by the
induction hypothesis. Thus every denominator of size k is
positive before any bound conditional on such a denominator is
used.

Now fix x outside H with |H|=k. Split H into H_near, consisting
of centers at coarse distance at most one from x, and H_far.
There are at most 26 near centers, since x is not in H. If
H_near is empty, BSI10 applies directly. Otherwise,

\[
\begin{aligned}
\mathbb P(E_x\mid A_H)
&\le
\frac{\mathbb P(E_x\mid A_{H_{\rm far}})}
     {\mathbb P(A_{H_{\rm near}}\mid A_{H_{\rm far}})}\\
&\le
\frac{s_xp_0}
     {\prod_{y\in H_{\rm near}}(1-s_yp)}
\le \frac{s_xp_0}{(1-p)^{26}}
\le s_xp.
\end{aligned}
\tag{BSI11}
\]

For the middle denominator, order the near centers. At each
step its conditioning set has size at most k-1, so the induction
hypothesis applies. The remote numerator uses BSI10 and the
already proved positivity. This closes the induction without
assuming positivity of an unproved hard avoidance event.
End of proof.

To bound an original flag rather than a gate failure, give its
unused target gate strength one. Consequently
mu_+(b_x | A_H)<=p for x outside H. If x already has its own
gate in H, write r_x for its bad probability with that one gate
removed. Its probability after reinstating the gate is
r_x(1-s_x)/(1-s_xr_x), which is at most r_x. Thus every good
target has probability at most p under mu_(+,s), with its
probability exactly zero when its own gate is hard.

An inhomogeneous version follows from exactly the same proof.
Put p_(0,x)=ell_x exp(eta+2epsilon+L_x), where
L_x=sum_{y in N_1(x)}u_y^+. If chosen p_x in (0,1) satisfy

\[
p_{0,x}\le
p_x\prod_{\substack{y\ne x\\\|y-x\|_\infty\le1}}
                (1-s_yp_y),
\tag{BSI12}
\]

then BSI9 becomes P(E_x | A_H)<=s_xp_x for every partial
collection of the designated gates. Set s_y=0 at sites with no
designated gate. The same condition works for every weakening
of those gates. The homogeneous criterion BSI6 deliberately
works for all choices s_y<=1 at once.

## 4. Exact pressure cost, including the hard limit

Order J as x_1,...,x_N. Let r_j be the probability of b_(x_j)
under the actual law with only the preceding gates imposed.
The avoidance theorem gives 0<=r_j<=p, and the exact chain rule
is

\[
Z_J=\prod_{j=1}^N(1-s_{x_j}r_j),\qquad
\boxed{\quad
\prod_{x\in J}(1-ps_x)\le Z_J\le1.
\quad}
\tag{BSI13}
\]

No product of independent spin probabilities was substituted.
The r_j may depend on the whole preceding suppression set.
In particular these chain-rule terms have not been proved to
form a local action.

The real pressure decrease has the uniform bound

\[
\boxed{
0\le-\log Z_J
\le\sum_{x\in J}-\log(1-ps_x)
\le\frac{p}{1-p}\sum_{x\in J}s_x.
}
\tag{BSI14}
\]

Keep all gates except that at x fixed. If r_x is the bad
probability with the x gate removed, then r_x<=p and

\[
\begin{gathered}
\partial_{s_x}[-\log Z_J]
=\frac{r_x}{1-s_xr_x}
\le\frac{p}{1-ps_x},\\
\partial_{v_x}[-\log Z_J]
=\mu_{+,s}(b_x)
=\frac{r_xe^{-v_x}}{1-r_x+r_xe^{-v_x}}
\le\frac{pe^{-v_x}}{1-p+pe^{-v_x}}.
\end{gathered}
\tag{BSI15}
\]

The derivatives are asserted at finite v_x. Integrating the
last bound from zero to v_x gives
-log(1-p+p exp(-v_x)). The exact additional cost at that
coordinate is -log(1-r_x+r_x exp(-v_x)); it has a finite limit
at v_x=infinity. Thus the worst one-coordinate hardening cost
is -log(1-p), with no upper bound required on v_x.

For an arbitrary finite signed real exponent profile a_x, take
u_x^+=max(a_x,0) and v_x=max(-a_x,0). More generally the
positive and suppressive factors may coexist at the same center.
For either representation, the full pressure identity is

\[
\log K\exp\!\left\{\sum_x(u_x^+-v_x)b_x\right\}
=\log K(W_+)+\log Z_J.
\tag{BSI16}
\]

At hard sites the left side means the exact product convention
of BSI5. The positive term can be treated by BPG when its
separate activity conditions hold. BSI14 is an exact uniform
bound on the remaining real term; it does not prove that term's
spatial locality.

## 5. Joint chart after all suppressions

Let I be any finite subset of G, and split J into

\[
J_{\rm near}=J\cap N_1^\infty(I),\qquad
J_{\rm far}=J\setminus J_{\rm near},\qquad
|J_{\rm near}|\le27|I|.
\tag{BSI17}
\]

The entire far avoidance is an admissible g in BSI4. Its
expectation is positive by the avoidance theorem, so
P(b_I=1 | A_(J_far))<=Q_+^|I|. On the event b_I=1, a target
gate at x in I survives with probability 1-s_x. Dropping the
other near gates only increases this numerator. On the other
hand, imposing all near gates in any order has conditional
probability at least product_(y in J_near)(1-ps_y).
Consequently

\[
\boxed{
\mu_{+,s}(b_I)
\le
Q_+^{|I|}
\frac{\prod_{x\in I\cap J}(1-s_x)}
     {\prod_{y\in J_{\rm near}}(1-ps_y)}.
}
\tag{BSI18}
\]

The count is 27 rather than 26 here because J_near can include
the target centers themselves. The bound remains valid when
I intersects a hard constraint: its numerator is then zero.

In particular, define

\[
\begin{gathered}
Q_{\rm sup}=Q_+(1-p)^{-27},\qquad
a_x=
\begin{cases}
e^{-v_x},&x\in J,\\
1,&x\notin J,
\end{cases}
\qquad q_x=Q_{\rm sup}a_x,\\
\boxed{\quad
\mu_{+,s}(b_I)\le\prod_{x\in I}q_x
\le Q_{\rm sup}^{|I|}.
\quad}
\end{gathered}
\tag{BSI19}
\]

Use Q_sup<1 when a small joint-chart parameter is needed.
Both the number and strength of suppressions away from I have
disappeared from this uniform bound. BSI18 retains their sharper
local strengths when desired.

If a complete positive output kernel M(S,dt) has mass at most
one and H is any common selection with 0<=H<=1, then

\[
\left\|\mu_{+,s}[b_IH(S)M(S,dt)]\right\|_{\rm var}
\le\mu_{+,s}(b_I)\le\prod_{x\in I}q_x.
\tag{BSI20}
\]

All raw compatibility and multispin weights remain inside the
same conditional expectation. A family of disjoint marked sets
can be combined by taking their union I. The assertion is about
their common complete positive mass, not a factorization into
separately normalized marginals. It does not assert BPG's
raw-pin comparison for a newly suppressed reference kernel.

For the balanced BPC threshold delta=sqrt(q_original) and
K_n=kappa log n+O(1), a positive amplitude schedule
U_(+,n)<=u_0 log n+O(1) gives

\[
\begin{gathered}
p_{0,n}\le n^{-\kappa/1024+27u_0+o(1)},\\
Q_{+,n}\le n^{-\kappa/8192+27u_0/8+o(1)},\qquad
u_0<\frac{\kappa}{27648}
\ \Longrightarrow\ p_{0,n}\longrightarrow0.
\end{gathered}
\tag{BSI21}
\]

Thus BSI7 eventually applies and
Q_sup=Q_+(1+O(p_0)), with the same polynomial rarity exponent.
In particular, fixed positive amplitudes and arbitrary negative
amplitudes are allowed for sufficiently large n on the original
good chart. There is no additional negative-amplitude budget.
Other requirements needed for a BPG or BNK application must still
be checked separately; BSI21 is the suppression-chart criterion.

## 6. What the auxiliary variables do and do not provide

Given a complete sample from mu_+, draw its independent gates
and accept the entire sample iff no E_x occurs. The conditional
accepted law is exactly mu_(+,s). Its acceptance probability
is Z_J, and BSI13 gives a positive explicit lower bound.
For N hard sites this lower bound is (1-p)^N, which can still
be exponentially small in N. This is an exact global rejection
representation, not a polynomial-time sampler or a local
resampling algorithm.

The usual tempting positive rewrite is exact,

\[
e^{-vb}=e^{-v}\{1+(e^v-1)(1-b)\},
\tag{BSI22}
\]

but it marks the frequent good event 1-b. The occupied-mass
rarity in the positive BPG construction is then lost.
The avoidance induction instead keeps the rare failure b and
works with its independent thinning gate.

There is also a finite-support comparison that does not grow
with the size of a negative exponent:

\[
\begin{aligned}
\|\mu_{+,s}-\mu_+\|_{\rm TV}
&\le1-Z_J\\
&\le\sum_{x\in J}s_x\mu_+(b_x)
\le p_0\sum_{x\in J}s_x.
\end{aligned}
\tag{BSI23}
\]

For the first inequality, the two density functions 1 and
W_J^-/Z_J have common mass at least W_J^- since
0<=W_J^-<=1 and Z_J<=1. The second inequality is the union
bound for the independent-gate rejection events. The estimate
is useful for a sparse finite change; for a large set it may
be replaced by the trivial upper bound one.

For finite v_x, putting V=sum_x v_xb_x gives the exact identity

\[
\begin{gathered}
D(\mu_+\Vert\mu_{+,s})+
D(\mu_{+,s}\Vert\mu_+)
=\mu_+(V)-\mu_{+,s}(V)
\le p_0\sum_{x\in J}v_x.
\end{gathered}
\tag{BSI24}
\]

At a hard constraint the forward relative entropy can be
infinite, so BSI24 is not carried to that limit. For a purely
hard finite set H the accepted law is mu_+ conditioned on all
its flags being good, and the reverse entropy is exactly

\[
D(\mu_{+,{\rm hard}}\Vert\mu_+)
=-\log\mu_+(b_x=0\text{ for all }x\in H)
\le |H|[-\log(1-p)].
\tag{BSI25}
\]

## 7. Infinite factor limits and the retained law

The preceding theorem is finite in the suppressive factor set
and uniform in its size. If J_N increases to an infinite J,
the spin laws mu_(+,s) with gates restricted to J_N have
subsequential weak limits on the countable spin product space.
All finite target bounds pass to such a limit: b_I has finite
raw support, and every designated target gate is present for
all sufficiently large N. In particular all designated hard
flags vanish almost surely in every such limit.

This proves existence of suppression-exhaustion limit points
with the stated conditional chart. It does not prove that the
limit point is independent of the exhaustion or subsequence.
Although every finite denominator has a positive lower bound,
Z_(J_N) may tend to zero. One therefore cannot define the
limiting law by dividing an infinite product by its presumed
positive expectation. No uniqueness or signed spatial locality
is asserted by this compactness argument.

The background can itself be the canonical positive infinite
kernel constructed in BNK, provided its BPG hypotheses hold.
To see this, first apply the present theorem to each finite
positive-factor approximation. For any fixed finite target and
avoidance set, all numerator and denominator expressions are
finite cylinder expectations. BNK gives their convergence, while
BSI13 gives a denominator bounded below independently of the
positive-factor approximation. The finite suppression formulas
and their ratios therefore pass to that canonical background.
This uses BNK's particular positive-factor limit and does not
claim uniformity over arbitrary nonlinear raw-boundary states.

All estimates remain conditional on the actual retained record.
For finite factors, if the original retained law is nu_int, its
new weight is exactly

\[
K^\tau(W_+)\,Z_J^\tau\,\nu_{\rm int}(d\tau),
\tag{BSI26}
\]

up to the total normalizer and any other specified common
retained factors. Neither of the two factors in BSI26 is
dropped. Uniform BSI19--BSI20 bounds survive averaging with any
actual retained probability law when the target marks include
their good-record indicators. This does not manufacture rarity
of the retained bad-chart region under its reweighted marginal.

## 8. A direct complex domain for flag sources

Fix one of the real normalized laws mu just obtained. For a
finite target family in G, keep the weights q_x from BSI19;
the only input in this section is
mu(b_I)<=product_(x in I)q_x. A hard-constrained site has
q_x=0 and b_x=0 almost surely.

For finitely supported complex fugacities w_x, set

\[
F(w)=\mu\prod_x(1+w_xb_x),\qquad
\mathcal B(w)=\sum_xq_x|w_x|.
\tag{BSI27}
\]

Expanding this finite product and using the positive joint
moment bound gives directly

\[
|F(w)-1|
\le\prod_x(1+q_x|w_x|)-1
\le e^{\mathcal B(w)}-1.
\tag{BSI28}
\]

Consequently

\[
\boxed{
\begin{gathered}
\mathcal B(w)<\log2
\ \Longrightarrow\ F(w)\ne0,\\
|\log F(w)|
\le-\log\!\left(2-e^{\mathcal B(w)}\right).
\end{gathered}}
\tag{BSI29}
\]

The branch is the analytic logarithm equal to zero at w=0:
BSI28 places F in the disk centered at one with radius less
than one. The logarithm bound follows by its convergent
power series.

For countably many sites the same conclusion holds when
sum_x q_x|w_x| is finite. To make the infinite expression
precise, expand in finite subsets. The absolute sum is bounded
by exp(B(w)); hence the product expectations converge
absolutely and locally uniformly in this weighted summable
norm. The corresponding random products converge in L1:
the L1 difference after adding a tail is bounded by
exp(B_prefix)[exp(B_tail)-1]. Equivalently,
sum_x |w_x|b_x is finite almost surely because its expectation
is at most B(w), after omitting the identically absent hard
sites. Thus BSI27 has an actual expectation meaning as well
as an absolutely convergent series.

This is a weighted summable-source domain. For a finite region
with q_x=q>0 it does not contain a fixed nonzero per-site disk
uniformly as the number of sites tends to infinity.

For an explicit derivative consequence let g be a complex
direction with B_g=sum_x q_x|g_x| finite and nonzero. Put
r_0=log(3/2). On the circle |t|=r_0/B_g, BSI28 gives
|F(tg)-1|<=1/2 and |log F(tg)|<=log2. Cauchy's formula gives

\[
\left|
\left.\frac{d^k}{dt^k}\log F(tg)\right|_{t=0}
\right|
\le k!\log2\left(\frac{B_g}{r_0}\right)^k,
\qquad k\ge1.
\tag{BSI30}
\]

These are derivatives in a fugacity direction. They should
not be identified with ordinary repeated derivatives in an
exponential source.

For a bounded direction g with B_g finite, the ordinary flag
observable X_g=sum_x g_xb_x has the source representation
w_x(t)=exp(tg_x)-1. Absolute convergence follows from the same
weighted bound. If R>0 satisfies

\[
R e^{R\|g\|_\infty}B_g\le r_0,
\tag{BSI31}
\]

then mu(exp(tX_g)) is zero-free on a neighborhood of the closed
disk |t|<=R and its logarithm has magnitude at most log2 there.
Thus its ordinary cumulants obey

\[
|\kappa_k(X_g)|
=\left|
\left.\frac{d^k}{dt^k}\log\mu(e^{tX_g})\right|_{t=0}
\right|
\le k!\log2\,R^{-k}.
\tag{BSI32}
\]

For real g this is the standard cumulant of the real random
variable X_g. No inference from a Markov-chain contraction
constant is used in BSI28--BSI32.

There is a different domain for a small finite union event.
Let A be finite and pi_A=mu(exists x in A with b_x=1). The
avoidance theorem gives pi_A<=p|A|, and BSI19 also gives
pi_A<=sum_(x in A)q_x. For arbitrary complex h_x with
Re h_x<=0, the random weight W=exp(sum_(x in A)h_xb_x)
has |W|<=1 and equals one whenever all the A flags are good.
Therefore

\[
\begin{gathered}
\left|\mu\exp\!\left\{\sum_{x\in A}h_xb_x\right\}-1\right|
\le2\pi_A,\\
\pi_A<\tfrac12
\ \Longrightarrow\
\mu\exp\!\left\{\sum_{x\in A}h_xb_x\right\}\ne0,\qquad
|\log\mu(W)|\le-\log(1-2\pi_A).
\end{gathered}
\tag{BSI33}
\]

This covers the whole product of closed left half-planes for
that finite source support, with arbitrary imaginary parts
and arbitrarily strong suppression. The analytic logarithm on
the open half-planes is the branch selected by the disk at one.
Its dependence on the small union probability, rather than a
bound on each negative exponent, is essential.

## 9. Why the real avoidance theorem alone is not complex locality

A finite explicit probability model distinguishes the preceding
claims. Let B be Bernoulli with P(B=1)=a in (1/2,1). Conditional
on B=0, set every flag equal to zero. Conditional on B=1, take
N independent Bernoulli flags of parameter r, where r>0 can
be arbitrarily small.

For every nonempty I,

\[
\mathbb P(b_I=1)=ar^{|I|}\le r^{|I|}.
\tag{BSI34}
\]

Conditioning any other flags to survive arbitrary soft or hard
suppression only decreases the conditional probability of B=1.
Indeed its odds are multiplied by product_y(1-rs_y)<=1.
Thus the bad probability of an unsuppressed target under every
such conditional law is at most ar. Even a remote-avoidance
condition with an empty dependency graph is satisfied. The
joint bound remains at most r^|I| after suppression as well.

Nevertheless its common exponential-source partition is

\[
F_N(h)=1-a+a(1-r+re^h)^N.
\tag{BSI35}
\]

Put c=log((1-a)/a)+i pi. For all sufficiently large N one
zero near the origin is

\[
h_N=\log\!\left(1+\frac{e^{c/N}-1}{r}\right)
=\frac{c}{rN}+O(N^{-2})\longrightarrow0.
\tag{BSI36}
\]

Because Re c<0, these zeros even lie in the suppressive
half-plane for large N. There is no contradiction with
BSI33: the probability of at least one bad flag is
a[1-(1-r)^N], which tends to a>1/2. Nor is there a contradiction
with BSI29: the weighted summable-source budget at these zeros
does not tend to zero.

This latent-mixture model is not the massive original separator
kernel and is not a counterexample to a stronger theorem using
that kernel's additional geometry. It shows exactly that
lopsided real avoidance plus small all-order joint flag moments
does not, by itself, supply a volume-uniform complex neighborhood
of zero or a local signed action. Such a theorem needs further
control of connected complex coefficients or a genuinely signed
local representation.

## 10. Source map and remaining step

- [BPC](balaban-posterior-chart.md), especially BPC11--BPC13:
  original local retained chart and balanced threshold.
- [BIS](balaban-insertion-stability.md), BIS6--BIS11:
  original-pair comparison against arbitrary nonnegative remote
  selections in the actual bounded positive background.
- [BPG](balaban-core-propagation.md): exact all-shape positive
  marked family and the separate positive local-pressure theorem.
- [BNK](balaban-nonlinear-kernel.md), BNK14--BNK15:
  canonical infinite positive-factor hidden kernel, when its
  explicit positive activity conditions hold.

The new completed step is that the actual positive background
can be subjected to any finite collection of arbitrarily strong
good-chart suppressions, with positive denominators, uniform
conditional rarity, explicit joint-chart cost, and saturated
real pressure cost. The most useful remaining step is locality
of this suppressed law or its pressure under simultaneous
positive and negative factors. The finite avoidance induction
does not settle that step, the strong retained-law analysis,
or the critical three-dimensional scaling-limit problem.
