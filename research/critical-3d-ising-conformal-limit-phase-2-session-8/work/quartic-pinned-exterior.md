# Endpoint migration, reversible averaged IIC laws, and the remaining tail sector

Date: 2026-10-28, America/Los_Angeles (2026-10-29, UTC).
Twelfth exploration batch, starting from
`main@b9a2b376ce246b89cb4991a86884643f8e1ee4e7`.
Status: author derivations using the inherited results specified below;
not independently reviewed or formally certified. No literature-priority
claim is made.

## 1. What is paid

**Concurrent continuation.** The companion
[weighted splitting-concentration theorem][QC] and
[current-limit identification theorem][CI], completed later in this
batch, now prove deterministic-endpoint local-IIC uniqueness,
finite separated-end product mixing, and physical/own-sign scalar
matching for this fixed-g model. Therefore the ordinary pinned and
source-averaged limits discussed below coincide in the combined
proof. In particular the reversible identities PE22--PE24 hold for
the unique selected IIC law. The present note preserves its separate
endpoint-migration derivation and identifies the conclusions that
this derivation alone supplied. Selection uniqueness does **not**
by itself prove tail triviality or an ergodic theorem for PE23.
The nonzero endpoint-bias floor PE35 remains in force.

Fix the actual nearest-neighbor quartic model at its critical free
state in three dimensions, with fixed \(g>0\) and \(\beta=\beta_c(g)\).
This note advances the one-fixed-source current problem through an
exact positive endpoint operation.

* Adding two source labels at the existing endpoint is exactly a
  mixture of the original current and currents whose endpoint has
  moved by one edge, with one edge count inserted. This is a quartic
  moment recurrence, not a deletion rule for local tangles.
* A size bias by a positive local radial multiplier, followed by a
  count removal, moves the endpoint with its correct two-point
  weight. Every prescribed finite walk has a telescoping version.
  In any subsequential pinned current limit, the expectations of all
  these walk weights are universal. The random endpoint bias itself
  stays at a strictly positive local TV distance from the unweighted
  law at every fixed g; it cannot be replaced by its limiting mean.
* Actual two-source laws averaged over a receding mesoscopic source
  box have subsequential limits reversible for an explicit local
  count-addition/count-removal and rerooting kernel. These are
  **source-averaged IIC limits**. Their existence does not identify
  a deterministic-endpoint IIC limit or prove uniqueness.
* The kernel's zero Dirichlet cost forces every bounded invariant
  observable into the current tail. This keeps the full local radial
  multiplier and all count multiplicities. The remaining invariant
  ambiguity is not an omitted local compensation term.
* QMC's complete exterior comparison passes to all such limits and
  to ordinary pinned subsequential IICs. Far from the pinned source,
  any fixed local record becomes independent of the entire tail,
  with the ordinary sourceless local law. Independence of the record
  **at the pinned source** from that tail is still not paid.

No source-label deletion, current-path domination, or general
connectivity-weighted splitting concentration is asserted. The
construction is on raw physical currents; adding a common local
amplitude or tangle kernel does not make the displayed root moves
operations on those enlarged spaces.

### Inherited inputs

We use the fixed-source current limits and pinned subsequential
compactness from [QCP], the all-fixed-order source-uniform count
bounds in QMC5--QMC6, and UD10's relative neighbor-gradient bound.
QMC24--QMC29 provide the complete exterior estimate used in Section 8.
All proofs newly required for the endpoint operation and reversible
limit are given here. Unchanged inputs are not independently re-audited.

## 2. A positive endpoint-migration identity

Use the exact physical-current weights
\[
 \begin{split}
 \rho_g(dt)&=Z_g^{-1}e^{-g(t^2-1)^2}\,dt,
 &M_j&=\int |t|^j\rho_g(dt),\\
 w^A(n)&=\prod_e\frac{\beta^{n_e}}{n_e!}
             \prod_v M_{d_v(n)+A_v},
 &\partial n&=\partial A,\\
 \mathsf P^A&=w^A/Z^A,
 &Z^A/Z^0&=H_A=\langle\phi_A\rangle.
 \end{split}
 \tag{PE1}
\]
Initially work on a finite graph, with distinct vertices x,y, and
write \(A=\delta_x+\delta_y\). We use \(\delta_e\) for one unit of
count on edge e. All count changes below are performed only when
the resulting counts are nonnegative.

Integration by parts against the quartic prior gives, for every
integer \(k\ge0\),
\[
 4g(M_{k+4}-M_{k+2})=(k+1)M_k.
 \tag{PE2}
\]
At x the current degree d is odd and at least one. Set
\[
 q_x(n)=\frac{M_{d_x(n)+3}}{M_{d_x(n)+1}},\qquad
 c_{xz}(n)=n_{xz}\frac{M_{d_x(n)-1}}{M_{d_x(n)+1}},\qquad
 c_x(n)=\sum_{z\sim x}c_{xz}(n).
 \tag{PE3}
\]
The rate is zero when \(n_{xz}=0\). PE2 implies the exact identity
\[
 q_x(n)>1,\qquad c_x(n)=4g\,[q_x(n)-1].
 \tag{PE4}
\]
For a neighbor z different from y, deleting one count on xz moves
the source from x to z. The only changed onsite moment index is
at x: it falls from d+1 to d-1. At z its degree falls by one
and its new source index rises by one, so those changes cancel.
Consequently
\[
 c_{xz}(n)w^{x+y}(n)=\beta\,w^{z+y}(n-\delta_{xz}).
 \tag{PE5}
\]
Here and below superscripts such as x+y denote integer source maps.
The same equality holds for z=y: the new map is 2y, and the two
labels at y are retained. In both cases the map
\(n\mapsto n-\delta_{xz}\) is a bijection between the permitted
positive-count states and all currents with the indicated new
source map.

Combining PE4 and PE5 gives the positive, configuration-by-configuration
identity
\[
 \boxed{
 w^{3x+y}(n)=w^{x+y}(n)
       +\frac{\beta}{4g}
           \sum_{z\sim x:n_{xz}>0}w^{z+y}(n-\delta_{xz}).}
 \tag{PE6}
\]
Thus, writing \(T_{xz}n=n+\delta_{xz}\),
\[
 \boxed{
 \mathsf P^{3x+y}
  =\frac{\displaystyle
       \mathsf P^{x+y}
       +\frac{\beta}{4g}\sum_{z\sim x}
          \frac{G(z,y)}{G(x,y)}(T_{xz})_*\mathsf P^{z+y}}
       {\displaystyle 1+\frac{\beta}{4g}
                      \sum_{z\sim x}\frac{G(z,y)}{G(x,y)}}.}
 \tag{PE7}
\]
The diagonal convention is \(G(y,y)=\langle\phi_y^2\rangle\),
so no Ising identity \(\phi_y^2=1\) has entered.

For every bounded measurable F of the current,
\[
 \boxed{
 E^{x+y}[c_{xz}(n)F(n-\delta_{xz})]
   =\beta\frac{G(z,y)}{G(x,y)}E^{z+y}F.}
 \tag{PE8}
\]
The formula first follows by summing PE5 on a finite graph. For a
cylinder F it passes to the fixed-source infinite-volume laws by
local convergence and uniform count moments. Its two sides define
finite measures on the full countable-product current space;
equality for all cylinder sets therefore gives PE8 for every bounded
measurable F. The corresponding nonnegative identity follows by
monotone convergence.

### The actual bias and the endpoint selection

One must distinguish the original law from the law on which an
endpoint move is made. First bias \(\mathsf P^{x+y}\) by
\(c_x/E^{x+y}c_x\). Conditional on n, choose xz with probability
\(n_{xz}/d_x(n)\), and remove one count there. The resulting
mixture chooses its new endpoint z with probability
\[
 \frac{G(z,y)}{\sum_{w\sim x}G(w,y)}
 \quad\text{and then has current law }\mathsf P^{z+y}.
 \tag{PE9}
\]
This is an exact probability kernel statement. Applying the same
edge choice under the *unbiased* source current need not give PE9.
The law is not obtained by revealing and deleting an arbitrary
source path.

## 3. Universal endpoint moments and finite-walk weights

On the infinite cubic lattice UD10 implies, for every fixed z-x,
\[
 \frac{G(z,y)}{G(x,y)}\longrightarrow1
 \quad\text{as }|y-x|_\infty\longrightarrow\infty,
\]
uniformly in the direction of y. Indeed the finite number of
neighbor-ratio errors in UD10 tends to zero. Hence PE8 gives
\[
 \boxed{
 E^{x+y}c_{xz}\longrightarrow\beta,
 \qquad
 E^{x+y}q_x\longrightarrow1+\frac{3\beta}{2g}.}
 \tag{PE10}
\]
If amplitudes are sampled from their exact conditional current
kernel, \(E[r_x^2\mid n]=q_x(n)\) at the existing source x.
Thus the pinned amplitude second moment in every subsequential
IIC limit is the same displayed constant. This is an endpoint
statement under the positive sourced amplitude/current law; it
is not the ordinary critical second moment.

Let \(\gamma=(v_0=x,v_1,\ldots,v_\ell=z)\) be any fixed nearest-neighbor
walk, with repeated vertices and edges allowed. Assume y is not a
vertex of this fixed walk. Starting from n, perform the prescribed
count removals in order, moving the distinguished source at each
step. Let \(n^{(j)}\) denote the current after j removals, and define
\[
 R_\gamma(n)=
 \prod_{j=0}^{\ell-1}
 \left[
  n^{(j)}_{v_jv_{j+1}}
  \frac{M_{d_{v_j}(n^{(j)})-1}}
       {M_{d_{v_j}(n^{(j)})+1}}
 \right].
 \tag{PE11}
\]
If any requested count is absent, set the entire product to zero
and stop. Until that happens, the moving vertex has one source,
odd degree at least one, and no fixed source. Let \(m_\gamma\) be
the edge-occupation count of the walk. Iterating PE5 telescopes
all intermediate source normalizers and all radial moment factors:
\[
 \boxed{
 E^{x+y}\!\left[R_\gamma(n)F(n-m_\gamma)\right]
   =\beta^\ell\frac{G(z,y)}{G(x,y)}E^{z+y}F.}
 \tag{PE12}
\]
The allowed path may have loops; those loops do not get erased.
No factorization of the individual random rates is asserted.
For a closed walk z=x the normalizer ratio in PE12 is exactly one,
at every volume containing the walk and both sources.

For each fixed walk, all powers of \(R_\gamma\) have a uniform
integrable envelope over the two-source laws. To check this rather
than assume bounded rates, moment log-convexity and PE2 give
\[
 \frac{M_{m+2}}{M_m}
 \le\frac{1+\sqrt{1+(m+1)/g}}2,\qquad m\ge0.
 \tag{PE13}
\]
Together with PE4, this bounds each total removal rate by
\(C_g\sqrt{1+d_v}\). During a fixed removal word, degrees only
decrease, so a finite product of fixed powers of the initial
local degrees bounds every power of PE11. QMC6 pays those
moments uniformly. The same argument handles a fixed number
of additions in later sections.

It follows that every ordinary pinned subsequential current limit
\(\lambda\) at x satisfies
\[
 \boxed{E_\lambda R_\gamma=\beta^{|\gamma|}}
 \tag{PE14}
\]
for every fixed walk starting at x, and inherits the complete
closed-walk identity from PE12. These universal moments constrain
pinned limits; this family has not been proved to determine their
whole local distributions.

## 4. A consistent family of endpoint phases

It is useful to retain what PE12 says before assuming uniqueness.
Fix a receding sequence \(y_j\), and extract a simultaneous local
subsequence for every law
\(\mathsf P^{0+y_j-a}\), \(a\in\mathbb Z^3\). The countable diagonal
extraction is possible by QMC6. Denote its limits by \(\lambda^a\).
All of them are genuine pinned subsequential limits. The transport
identities alone do not identify them. The later companion CI theorem
does identify every \(\lambda^a\) with its unique
\(\mathsf P^{0\infty}\); this section first records the identities
without using that additional input.

For a unit vector e let \(\tau_e\) recenter the old vertex e at
zero: \((\tau_en)_{uv}=n_{u+e,v+e}\). Define rooted operations
\[
 A_en=\tau_e(n+\delta_{0e}),\qquad
 D_en=\tau_e(n-\delta_{0e}),\qquad
 c_e(n)=n_{0e}\frac{M_{d_0(n)-1}}{M_{d_0(n)+1}}.
 \tag{PE15}
\]
D_e is used only when \(n_{0e}>0\). Every \(\lambda^a\) has odd
degree at zero and even degree elsewhere. Both operations preserve
that one-source parity condition after rerooting.

Passing PE8 through the simultaneous limit and using UD10 gives
\[
 \boxed{(D_e)_*(c_e\lambda^a)=\beta\lambda^{a+e}.}
 \tag{PE16}
\]
The inverse of D_e on its domain is \(A_{-e}\); thus equivalently
\[
 c_e\lambda^a=\beta(A_{-e})_*\lambda^{a+e}.
 \tag{PE17}
\]
This is an identity of finite measures with total mass \(\beta\),
not an identity of unweighted probability laws. Its iterates are
PE12 after the corresponding recenterings. Different walks with
the same endpoint give the same transported endpoint phase, with
the explicit \(\beta^{|\gamma|}\) normalization. Closed walks give
local current-change identities within a single phase.

PE16 exhibits the nonconstant rate \(c_e\) required for an actual
endpoint move. Before invoking CI it also allows distinct phases
on the two sides. CI removes that phase ambiguity but does not
turn \(c_e\) into a constant or remove the change of measure.

## 5. Reversible source-averaged IIC laws exist

### 5.1 An actual finite-source averaging experiment

Let \(r=|y|_\infty\), let \(L=\lfloor r^{1/8}\rfloor\), and
assume r is large. Average the actual infinite-volume two-source
laws over root positions \(x\in B_L\), with their two-point weights,
and recenter each root at zero:
\[
 \begin{split}
 Z_{y,L}&=\sum_{x\in B_L}G(x,y),\\
 \overline\lambda_{y,L}
   &=\frac1{Z_{y,L}}\sum_{x\in B_L}G(x,y)
                         \mathsf P^{0+y-x}.
 \end{split}
 \tag{PE18}
\]
Thus the remote endpoint is sampled from the actual finite box
\(y-B_L\); there is no conditioning on an event of an already
sampled current. These are exogenous mixtures of the kind permitted
in QMC.

With p=4 in UD10, every path of length at most \(3(L+1)\) between
y and \(y-x\) stays at radius comparable to r. Therefore
\[
 \sup_{x\in B_{L+1}}
 \left|\log\frac{G(y-x)}{G(y)}\right|
 \le C_g L\log(2+r)r^{-1/4}=o(1).
 \tag{PE19}
\]
The same conclusion holds for any chosen \(L\to\infty\) satisfying
\(L\log r\,r^{-1/p}\to0\) for some p>3. The explicit power 1/8
is just a convenient admissible choice.

Uniform source-degree moments give local tightness of PE18.
Every subsequential limit \(\overline\lambda\) is supported on
finite counts with odd degree at zero and even degree elsewhere.
The support component of zero is infinite: for each fixed box,
source parity forces a path to its exterior before the limit,
and that finite-edge event passes to the limit. This justifies
calling \(\overline\lambda\) a source-averaged IIC law.

Such a limit belongs to the closed convex hull of ordinary pinned
subsequential IIC laws. It is not being asserted to arise from one
deterministic receding endpoint sequence. Neither the average nor
its limit is claimed to be unique.

### 5.2 Exact adjoint operations and the disappearing box boundary

On an unrooted current with sources x,y, add one count on xz and
move the distinguished source x to z. Its reverse is a count
removal at the new root. Directly from PE1,
\[
 \beta\,w^{x+y}(n)
 =w^{z+y}(n+\delta_{xz})\,
   (n_{xz}+1)
       \frac{M_{d_z(n)}}{M_{d_z(n)+2}},
 \quad x,z\ne y.
 \tag{PE20}
\]
The reverse rate is exactly PE3 evaluated at the new source z.
Thus the constant rate \(\beta\) for addition and the rate c
for removal are adjoint under the unnormalized source-current
measure. This identity passes to infinite volume on cylinder
pairs by the same moment argument as PE8.

For bounded cylinder functions f,h, internal moves from
\(x\in B_L\) to \(x+e\in B_L\) cancel exactly in PE18. The
only discrepancy is the symmetric difference of \(B_L\) and
\(B_L+e\). PE8 with F=1 pays its removal rates by the adjacent
source correlations. PE19 then gives
\[
 \left|
  \beta E_{\overline\lambda_{y,L}}[f(n)h(A_en)]
   -E_{\overline\lambda_{y,L}}
             [c_{-e}(n)h(n)f(D_{-e}n)]
 \right|
 \le \frac{C_g\beta}{L}\|f\|_\infty\|h\|_\infty.
 \tag{PE21}
\]
No independence of the source and the current was inserted after
sampling: the correlation-weighted mixture in PE18 is kept exactly.
The uniform degree moments pay the unbounded reverse rate when
passing to a subsequential local limit. Hence
\[
 \boxed{
 \beta\int f(n)h(A_en)\,d\overline\lambda
   =\int c_{-e}(n)h(n)f(D_{-e}n)\,d\overline\lambda.}
 \tag{PE22}
\]
Cylinder pairs determine the finite measures on the product current
space, and \(E_{\overline\lambda}c_e=\beta\) by PE10. Thus PE22
extends to every pair of bounded measurable functions.

In particular PE22 is a detailed-balance identity for the explicit
jump kernel
\[
 \mathcal Lf(n)=\sum_{|e|_1=1}
  \{\beta[f(A_en)-f(n)]
             +c_e(n)[f(D_en)-f(n)]\}.
 \tag{PE23}
\]
Terms with zero removal rate are zero without evaluating D_e.
Its total expected rate is \(12\beta\), so all displayed
integrals of bounded functions are finite. We need only the
reversible kernel and its Dirichlet form here, not a separate
claim about a pathwise construction of an infinite-volume process.

## 6. The exact Dirichlet form and its tail restriction

For bounded real f, PE22 gives
\[
 \begin{split}
 \mathcal E(f,f)
  &:=-\int f\mathcal Lf\,d\overline\lambda\\
  &=\frac12\sum_e E_{\overline\lambda}
      \{\beta[f(A_en)-f(n)]^2
                     +c_e(n)[f(D_en)-f(n)]^2\}\\
  &=\boxed{\beta\sum_e E_{\overline\lambda}
                          [f(A_en)-f(n)]^2.}
 \end{split}
 \tag{PE24}
\]
This is a positive form on the full raw-current observable space.
It includes the complete quartic moment ratios. It is unrelated
to replacing the physical model by the ordinary Ising-current
worm rule, whose moment ratios would be one.

### 6.1 The local current specification has full parity-compatible support

For a finite edge set F, condition on all exterior counts.
Let \(b_v\) be the exterior degree incident to v. Whenever the
remote endpoint is outside \(V(F)\), the conditional weights on F
are proportional to
\[
 \mathbf1_{\{d_v(m)+b_v+\mathbf1_{v=0}\ \mathrm{even}\}}
 \prod_{e\in F}\frac{\beta^{m_e}}{m_e!}
 \prod_{v\in V(F)}M_{d_v(m)+b_v+\mathbf1_{v=0}}.
 \tag{PE25}
\]
The parity constraints apply to vertices in \(V(F)\). Every
admissible count assignment has strictly positive weight, and
the normalizer is finite: the finite-dimensional quartic integral
with finitely many fixed exterior-degree powers has quartic tails.
This specification depends on the exterior only through finitely
many incident counts. For a bounded local function its conditional
expectation is a bounded function of these finitely many discrete
coordinates. Thus the conditional-expectation identity passes
through local convergence to every ordinary pinned IIC limit and
to PE18's averaged limits. This proves the needed specification
and its full support without an infinite-volume uniqueness claim.

### 6.2 Zero-cost observables are tail measurable

Let \(\mathscr T_n=\bigcap_F\sigma(n_e:e\notin F)\), with completed
sigma-fields, be the current tail. Then
\[
 \boxed{
  f\text{ bounded and }\mathcal E(f,f)=0
       \quad\Longrightarrow\quad
             f\text{ is }\mathscr T_n\text{-measurable}.}
 \tag{PE26}
\]
Here is the finite-modification argument. PE24 forces invariance
under every addition-and-rerooting A_e. PE22 transports null sets,
and PE24's first line also forces invariance under D_e whenever
the corresponding count is positive. A countable intersection
therefore gives invariance under every finite legal word of these
operations on one full-measure set. A closed lattice walk returns
the root to zero and adds its full integer occupation current;
its reversed deletion word removes that occupation whenever it
is present.

Now hold the exterior of a finite F fixed and take two admissible
inside assignments m,m'. Their difference has even incidence at
every vertex. In particular m+m' has even incidence. Choose a
finite connected edge set T containing F and joining it to zero.
The current
\(m+m'+2\mathbf1_T\) is connected after isolated zero-count
edges are omitted, has even incidence everywhere, and has a
closed Euler walk starting at zero. Add that walk's occupation.
Next remove a closed Euler walk with occupation
\(2m+2\mathbf1_T\). The removals are legal: the first modification
has left at least \(2m+2\mathbf1_T\) on those edges. The final
configuration differs from the original only by replacing m
with m'. Both finite words preserve f. If T has edges already
in F, the same arithmetic applies with their multiplicities
added; no edge is counted as a set-valued source.

PE25 gives every admissible m positive conditional probability.
Consequently, for almost every exterior record, f has the same
value for every admissible inside assignment. It is therefore
measurable outside F. Exhausting finite F proves PE26.

A bounded ambient tail function that is also unchanged by lattice
translations has zero form in PE24: A_e is a finite count change
followed by a translation. Thus nontrivial translation-invariant
tail data, if present, really can lie in the invariant sector.
PE26 does not prove that the tail is trivial. No spectral gap,
strict contraction, or mixing rate for PE23 has been established.

## 7. What the endpoint transfer does and does not give near a pinned source

PE6 resolves the exact even augmentation at an *existing* odd
endpoint by neighboring endpoint laws and a local count insertion.
This complements QMC30--QMC35, whose even insertion was in a
source-free bulk region. The two operations have different reference
laws and cannot be interchanged.

For example, let F depend only on counts outside a fixed
neighborhood containing the star of x. The inserted count in PE7
does not change F, so the finite-source identity becomes
\[
 E^{3x+y}F
 =\frac{\displaystyle
       E^{x+y}F+\frac{\beta}{4g}\sum_{z\sim x}
              \frac{G(z,y)}{G(x,y)}E^{z+y}F}
       {\displaystyle1+\frac{\beta}{4g}\sum_{z\sim x}
              \frac{G(z,y)}{G(x,y)}}.
 \tag{PE27}
\]
This holds for the complete such exterior sigma-field. It is a
positive representation with all normalizers paid; it does not
say that the neighboring-source complete exterior laws coincide.
Their weights tend to constants by UD10. Before invoking CI the
local limits could also occupy different phases in PE16; CI now
identifies those local limits, without asserting uniform convergence
against every event of the unbounded exterior.

Similarly, PE14's universal walk-weight moments do not by themselves
pay the variance of an annular average of AQS splitting densities.
The latter contain an augmented global tangled-connection factor,
not a deterministic word of raw count removals. The path-dependent
product R_gamma must not be replaced by its expectation within
such a correlated factor.

## 8. Far-bulk records and the entire IIC tail

There is a useful new consequence of the already proved complete
exterior comparison. Let \(\lambda\) be any ordinary pinned
subsequential IIC law, or any limit of exogenous mixtures of
\(\mathsf P^{0+y}\) whose entire endpoint supports recede to infinity.
This includes PE18. Let K be a fixed observation shape and use
only its raw-current record \(n_{D(u+K)}\). Let
\(\mathscr O_N(u)\) be counts on edges both of whose endpoints
are outside \(u+B_N\). Choose u so that \(|u|_\infty>N\), with
N large enough to separate the local record from that exterior.
Then QMC25, centered at u, gives
\[
 \boxed{
 \left\|\mathcal L_\lambda(n_{D(u+K)},\mathscr O_N(u))
  -\mathcal L_{\mathsf P^0}(n_{D(K)})
                         \otimes\mathcal L_\lambda(\mathscr O_N(u))
                 \right\|_{\rm TV}
       \le\xi_{1,K}(N).}
 \tag{PE28}
\]
The notation on the left denotes the complete countable exterior
record, not a worst-case conditional exterior law. To justify the
passage, fix N,u first and test finitely many exterior coordinates.
The pinned source zero and every sufficiently remote endpoint lie
outside \(u+B_N\), so QMC25 applies before the limit. Local TV
convergence passes the finite-coordinate inequality. Exhausting
those exterior coordinates by QMC29 gives PE28. Uniformity in
the exogenous source permits the same argument for mixtures.

Every current-tail event belongs to the completion of
\(\mathscr O_N(u)\), so data processing gives, for any event
T in \(\mathscr T_n\) with \(\lambda(T)>0\),
\[
 \boxed{
 \left\|\mathcal L_{\lambda(\cdot\mid T)}(n_{D(u+K)})
                -\mathcal L_{\mathsf P^0}(n_{D(K)})\right\|_{\rm TV}
       \le\frac{\xi_{1,K}(N)}{\lambda(T)}.}
 \tag{PE29}
\]
For example, choose \(N=\lfloor|u|_\infty/2\rfloor\) as u
recedes. Since \(\xi_{1,K}(N)\to0\), every fixed positive-probability
tail conditioning has the same ordinary local bulk limit. The
same statement holds for finitely many selected tail labels, with
their full joint record retained, directly from PE28. There is no
uniform relative bound after conditioning on events whose
probability vanishes faster than this absolute variation cost.

The pinned source remains outside the source-free local comparison.
Consequently PE28--PE29 cannot be used with u=0 to conclude that
the endpoint law is independent of its tail. A possible invariant
of PE23 is therefore forced into a sector that is invisible to
fixed far-bulk local tests but may still be visible at the pinned
source or under a rare connectivity bias. Eliminating that sector
would be substantive additional work.

## 9. The endpoint bias does not vanish at infinity

The universal means in PE10 do not make q or the removal rate
constant. There is a fixed-g lower bound on their remaining
fluctuation, uniform over all pinned subsequential limits and over
the source-averaged limits above.

Write
\[
 q(d)=\frac{M_{d+3}}{M_{d+1}},\qquad d\ge1\text{ odd},
 \qquad m_q=1+\frac{3\beta}{2g}.
 \tag{PE30}
\]
Strict log-convexity of the nondegenerate quartic absolute moment
sequence implies \(q(d+2)>q(d)\). To see strictness directly,
Cauchy--Schwarz for \(|t|^{(d+1)/2}\) and
\(|t|^{(d+5)/2}\) is strict because \(|t|^2\) is not constant
under the positive continuous prior.

Fix the edge e from zero to its first coordinate neighbor. Let
\(C_d\) be any source-uniform upper bound on the mean degree from
QMC6, and choose an integer \(L\ge\max\{2,4C_d\}\). Define
\[
 \begin{split}
 p&=\frac1{2L},\\
 \kappa&=\min\!\left\{1,
              \frac{\beta^2M_2^2}{(L+1)(L+2)}\right\}>0,\\
 \delta&=\min_{\substack{1\le d\le L\\d\text{ odd}}}
                          [q(d+2)-q(d)]>0.
 \end{split}
 \tag{PE31}
\]
These constants depend only on the fixed model, not on the
subsequence or its limiting law.

Adding two counts on e preserves every source parity. Its exact
local weight ratio, for a pinned law whose other source is away
from e, is
\[
 J_en=n+2\delta_e,\qquad
 R_e(n)=\frac{\beta^2}{(n_e+1)(n_e+2)}
       \frac{M_{d_0+3}}{M_{d_0+1}}
       \frac{M_{d_{e_1}+2}}{M_{d_{e_1}}}.
 \tag{PE32}
\]
For every local event E,
\(\mathsf P(J_eE)=E[\mathbf1_E R_e]\).
This is a bijective count change on its image; it follows either
from PE1 before the limit or from the full-support specification
PE25 afterward. Moment log-convexity gives both moment ratios
at least \(M_2\). On \(\{d_0+d_{e_1}\le L\}\) this proves
\(R_e\ge\kappa\).

Under any pinned limit \(\lambda\), Markov's inequality and the
choice of L give
\(\lambda(d_0+d_{e_1}\le L)\ge1/2\). There are at most L possible
odd values of \(d_0\) on that event, so some d has
\[
 \lambda(d_0=d,\ d_0+d_{e_1}\le L)\ge p.
\]
PE32 maps this event to a subset of \(\{d_0=d+2\}\) with mass at
least \(\kappa p\). Thus q has two separated values, at distance
at least \(\delta\), with probabilities at least p and
\(\kappa p\). Using two independent copies for the variance, and
\(p|a-m|+\kappa p|b-m|\ge\kappa p|a-b|\) for any real m, gives
\[
 \boxed{
 \operatorname{Var}_\lambda(q(d_0))\ge\kappa p^2\delta^2,
 \qquad E_\lambda|q(d_0)-m_q|\ge\kappa p\delta.}
 \tag{PE33}
\]
PE10 pays \(E_\lambda q(d_0)=m_q\), including under all the
averages used above.

Define the two exact positive biased probability laws
\[
 \lambda^{\rm even}=\frac{q(d_0)}{m_q}\lambda,
 \qquad
 \lambda^{\rm move}=\frac{4g[q(d_0)-1]}{6\beta}\lambda.
 \tag{PE34}
\]
The first is the local limit after adding two labels at the
existing source; the second is the actual bias used for endpoint
migration. Their densities depend only on the root star, so their
full TV distances from \(\lambda\) already equal the corresponding
root-star TV distances. PE33 implies
\[
 \boxed{
 \|\lambda^{\rm even}-\lambda\|_{\rm TV}
       \ge\frac{\kappa p\delta}{2m_q}>0,
 \qquad
 \|\lambda^{\rm move}-\lambda\|_{\rm TV}
       \ge\frac{g\kappa p\delta}{3\beta}>0.}
 \tag{PE35}
\]
The limits of the augmented laws in PE34 follow from local
convergence and the fixed moments of q, so no new choice of a
thermodynamic state is involved.

These are local fixed-g obstructions to dropping the random
endpoint bias. They do not obstruct scalar matching of normalized
macroscopic fields, where local fluctuations can be negligible.
They also do not contradict QMC's removal of an even bulk insertion
from a **distant exterior**: PE35 observes the same site as an
existing odd source and its additional source labels.

## 10. Remaining target and provenance

The positive endpoint recurrence, its walk transport, the reversible
source-averaged construction, the tail restriction, and the strictly
positive local endpoint-bias floor are the new results of this note. They retain the actual fixed-g current and
its full radial moment sequence. They do not require a hardening
limit, an auxiliary resolvent prior, or an identification with
ordinary pair-Ising currents.

An additional structural question is whether the rooted invariant
sector identified by PE24--PE26 is trivial for the selected actual
IIC law. Controlling its endpoint-observable means was an alternative
route to scalar matching; the companion CI theorem now pays scalar
matching through splitting concentration and endpoint products.
This is different from proving an ordinary bulk law: PE28 already
pays that law after every fixed positive-probability tail
conditioning. One must control the endpoint or the relevant
connection-weighted selection itself.

The later companion QC theorem pays concentration of the complete
total-current splitting density Y, and CI uses it to pay the
deterministic-endpoint local-IIC, finite separated-end product, and
physical/own-sign scalar conclusions. Concentration of AQS's distinct
raw-pair variable X is not being inferred. Tail triviality of the
rooted kernel, comparison of different fixed critical models, and
the original full conformal-limit target remain separate questions.

[QCP]: quartic-current-projection.md
[AQS]: augmented-quartic-splitting.md
[QMC]: quartic-multisource-comparison.md
[UD]: unrestricted-source-decoupling.md

[QC]: quartic-splitting-concentration.md
[CI]: quartic-current-limit-identification.md
