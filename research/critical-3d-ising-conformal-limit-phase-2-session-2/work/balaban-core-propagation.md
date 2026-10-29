# Activity-weighted propagation of complete raw-marked insertion cores

Date: 2026-10-28 (America/Los_Angeles). Forward derivation from main
63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d, with this unit unchanged
after 1ea8efde0e28fa41e1b2ce3ea51363e964b1cf6c. The complete ENTRY
and repository guide were read. This note develops a new comparison,
without independently auditing the inherited pair-kernel estimate.

## 1. Result and the change of state space

The exact positive insertion gas has a complete local retained action
without a core-size cutoff, under an explicit activity smallness
condition. The condition permits a fixed order-one positive fugacity
when the original good-chart probability is sufficiently small.
It does not require the nonlinear spin amplitude to shrink as n grows.

The change from BER and BUA is essential. A coordinate is now indexed
by **each possible connected polymer shape**, and its occupied state
also records the complete raw separator spins on that core. All other
occupied cores therefore become ordinary raw pins in a conditional
update. The occupation mass of a target shape D is at most t to the
power |D|, even when D is large. A weighted column comparison pays
this target activity before summing its influence.

This avoids both previous losses: a worst-case maximum core diameter
in an anchor alphabet, and a mixing claim for a hard-label posterior.
The raw marked law retains all correlations of the original family.
The strong retained interior distribution remains exact.

## 2. Conditional model and common envelope

Fix the original open-cell interior record tau, its good set G(tau),
and the ordinary separator pair kernel K^tau. Write
\[
 m=n+1,\qquad n\ge2,\qquad
 \Delta=6,\qquad\chi=105,\qquad\rho=2895/2956.
 \tag{BPG1}
\]
All flags are the original zero-source functions b_x of their raw
face support Gamma_x. The inherited good-chart estimate is
\[
 \mathcal K^\tau(b_I)\le Q^{|I|}
 \quad\hbox{for every finite }I\subset G(\tau).
 \tag{BPG2}
\]

Use the 26-neighbor coarse graph. A polymer D is a nonempty connected
set of coarse cells; two polymers are compatible if their
ell-infinity distance is at least two. Their raw face supports
Gamma_D and Gamma_E are then separated by at least m microscopic
steps. A raw site belongs to at most b_0=8 individual face supports,
and |Gamma_x|<=6n^2. The factor eight is a safe closed-cube count.

For deterministic fugacities 0<=z_x<=Z_* set z_x=0 outside G(tau).
Their original positive partition function in a finite set Lambda is
\[
 Z_\Lambda^\tau
 =\mathcal K^\tau\prod_{x\in\Lambda}(1+z_xb_x)
 =\sum_{\mathcal F\ {\rm compatible}}
       z^{I(\mathcal F)}\mathcal K^\tau(b_{I(\mathcal F)}).
 \tag{BPG3}
\]
Every shape in the family lies in Lambda, with no upper size bound.
The second equality is the unique decomposition of each inserted
cell subset into its connected components.

The ordinary pair-kernel input supplies a common nonnegative symmetric
envelope R(u,v) on the whole separator. It dominates all residual
covariances with arbitrary real fields and arbitrary raw pins. Its
graph-distance tail obeys
\[
 \sum_{v:d_\Sigma(u,v)\ge L}R(u,v)\le\chi\rho^L.
 \tag{BPG4}
\]
One may take the zero-field separator envelope used in ML1, enlarging
it when vertices have been deleted. The following raw cross-ratio
majorant is consequently independent of every other pinned core:
\[
 K_{DE}=4\beta_c^2
   \sum_{\substack{(p,u):p\in\Gamma_D,\ u\notin\Gamma_D\\p\sim u}}
   \sum_{\substack{(q,v):q\in\Gamma_E,\ v\notin\Gamma_E\\q\sim v}}
             R(u,v).
 \tag{BPG5}
\]
For compatible D,E, the relevant endpoint distances are at least
m-2. Omitting edges already removed by other pins can only decrease
this bound. Its derivation is the two-field interpolation ML4,
performed before normalizing any hard core mark.

## 3. An exact raw-marked polymer representation

Let P_Lambda be the finite set of all possible connected shapes in
Lambda. At coordinate D in P_Lambda the state X_D is either vacant,
denoted 0, or a raw assignment omega_D on Gamma_D with b_D(omega_D)=1.
An assignment of all coordinates is allowed precisely when its
occupied shapes are compatible. Identically impossible b_D and
zero-activity occupied states may be omitted.

For an allowed finite marked family, the exact unnormalized weight is
\[
 \mathscr W_\tau(\mathcal F,\omega_{\mathcal F})
 =z^{I(\mathcal F)}
   \left[\prod_{D\in\mathcal F}b_D(\omega_D)\right]
   \mathcal K^\tau
      (\sigma_{\Gamma_D}=\omega_D\ \hbox{for every }D\in\mathcal F).
 \tag{BPG6}
\]
Summing all marks gives exactly the corresponding family weight in
BPG3. No conditional independence of different cores is inserted.
The unrecorded separator spins have merely been integrated.

Condition on the occupied outside shapes and their raw values. If D
is compatible with them, its unnormalized occupied submeasure is
\[
 r_D(d\omega\mid X_{-D})
 =z^D b_D(\omega)\,
   \mathcal K^\tau
       (d\omega_{\Gamma_D}\mid
                 \hbox{all other occupied raw core values});
 \tag{BPG7}
\]
the vacant weight is one. If D conflicts with an occupied shape,
the coordinate is forced vacant. Crucially, BPG7 is an ordinary pair
kernel with raw pins. The other hard flags are constants because
their entire raw values have been recorded.

Put
\[
 \epsilon=432\beta_c^2\chi n^2\rho^{m-2},
 \qquad t=Z_*Qe^{2\epsilon},\qquad 676t<1.
 \tag{BPG8}
\]
ML7 and its simultaneous endpoint count apply to b_D versus the one
indicator of all other raw values. Their separation is at least m,
regardless of the other cores' sizes. The cross-ratio cost is at most
2 epsilon |D|, so
\[
 \boxed{\ \|r_D(\cdot\mid X_{-D})\|\le t^{|D|}.\ }
 \tag{BPG9}
\]
This is a bound in the actual conditional coordinate kernel, uniformly
over every supported outside marked family. It is not unconditional
rarity being transferred to arbitrary overlapping raw pins. Conflict
pins force vacancy; separated pins are handled directly in K^tau.

## 4. Conditional influence retains the target activity

Consider two outside records differing only at shape E. If D and E
are incompatible, either both D kernels are forced vacant or the
change can remove an occupied mass at most t^{|D|}. Hence their TV
distance is at most t^{|D|}.

If they are compatible, all other marks are fixed raw pins. When E
changes between two occupied values, BPG5 bounds the logarithm of
the ratio of the two raw-D probabilities by K_DE. The same bound
holds between an occupied E and a vacant E: the unpinned probability
is a positive mixture of the pinned probabilities. Multiplication by
the common b_D and z^D does not change the comparison. Thus
\[
 e^{-K_{DE}}r_D^{(0)}(\omega)
 \le r_D^{(1)}(\omega)\le
 e^{K_{DE}}r_D^{(0)}(\omega)
 \tag{BPG10}
\]
on their common occupied support.

The activity factor survives normalization. To see this directly,
interpolate the occupied subweights geometrically and keep the vacant
weight equal to one. Holder gives
\[
 \sum_\omega
       r_D^{(0)}(\omega)^{1-\theta}
       r_D^{(1)}(\omega)^\theta
 \le\|r_D^{(0)}\|^{1-\theta}\|r_D^{(1)}\|^\theta
 \le t^{|D|},\qquad 0\le\theta\le1.
 \tag{BPG11}
\]
The logarithmic derivative is zero at vacancy and bounded in absolute
value by K_DE elsewhere. Half its mean absolute centered value is at
most K_DE times the occupied probability. Integrating proves TV at
most K_DE t^{|D|}. The common vacant atom separately bounds TV by
t^{|D|}/(1+t^{|D|}). Consequently the one-coordinate influence obeys
\[
 c_{DE}\le t^{|D|}
 \left[\mathbf1_{\{D\not\sim E\}}+
       \mathbf1_{\{D\sim E\}}\min\{1,K_{DE}\}\right],
 \qquad D\ne E.
 \tag{BPG12}
\]
The local alphabets can have arbitrarily many raw spin values. Only
their complete occupied mass, not their cardinality, enters.

For general compatible outside records, first remove all occupied
coordinates where the records differ, then add their target values.
Every intermediate record is compatible. Common shapes with different
raw values may also pass through vacancy. There are at most two
changes per disagreeing coordinate. Thus the deterministic comparison
matrix
\[
 C_{DE}=2t^{|D|}
 \left[\mathbf1_{\{D\not\sim E\}}+
       \mathbf1_{\{D\sim E\}}\min\{1,K_{DE}\}\right],
 \qquad D\ne E,\quad C_{DD}=0
 \tag{BPG13}
\]
bounds total conditional variation by its sum over outside
disagreements. The factor two pays the non-product compatibility
space explicitly.

## 5. A spatial column norm independent of core size

Fix a>0 with theta_a=rho exp(a/m)<1 and t exp(a)<1/676. Define
\[
 A_1(q)=\sum_{j\ge1}j676^{j-1}q^j
          =\frac{q}{(1-676q)^2},
 \tag{BPG14}
\]
and
\[
 \begin{split}
 H_a&=24\beta_c^2\Delta^2 b_0\chi n^2
          e^{a(1+2/m)}
          \frac{\theta_a^{m-2}}{1-\theta_a},
       \qquad b_0=8,\\
 \kappa_a&=2(27+H_a)A_1(te^a).
 \end{split}
 \tag{BPG15}
\]
The sufficient condition for the rest of the argument is
\[
 \boxed{\kappa_a<1.}
 \tag{BPG16}
\]

For any positive coarse-site weight v satisfying
v(x)<=exp(a||x-y||_infinity)v(y), put
\[
 m_v(D)=\sum_{x\in D}v(x).
 \tag{BPG17}
\]
Then the full all-shape comparison matrix satisfies the weighted
**column** estimate
\[
 \boxed{\ \sum_Dm_v(D)C_{DE}\le\kappa_a m_v(E).\ }
 \tag{BPG18}
\]
There is no upper bound on |D| or |E| in this inequality.

Here is the counting proof. A connected j-cell shape containing z
has diameter at most j-1, so
\[
 \sum_{D\ni z}m_v(D)t^{|D|}
 \le e^{-a}A_1(te^a)v(z).
 \tag{BPG19}
\]
The count 676^{j-1} comes from the same rooted depth-first traversal
as BER. Every incompatible D meets N_1(E). Summing BPG19 there,
and using v(z)<=e^a v(y) for a neighboring y in E, gives
\[
 \sum_{D:D\not\sim E}m_v(D)t^{|D|}
       \le27A_1(te^a)m_v(E).
 \tag{BPG20}
\]

For the compatible part use K_DE instead of min(1,K_DE). Assign
each outgoing edge (q,v) from Gamma_E to one cell y in E with
q in Gamma_y. There are at most 6 Delta n^2 assigned edges per
cell y. For an outgoing edge (p,u) from Gamma_D, and any cell z
whose face contains p, the face boxes give
\[
 \|z-y\|_\infty\le2+2/m+d_\Sigma(u,v)/m.
 \tag{BPG21}
\]
At fixed u there are at most Delta choices of its neighbor p,
and each p belongs to at most b_0 face supports. Apply BPG19 to
the shapes containing each such z, then compare v(z) with v(y)
by BPG21. Endpoint multiplicity and BPG4 yield
\[
 \begin{split}
 \sum_{D:D\sim E}m_v(D)t^{|D|}K_{DE}
 &\le H_a A_1(te^a)m_v(E),\\
 \sum_{u:d_\Sigma(u,v)\ge m-2}
       e^{a d_\Sigma(u,v)/m}R(u,v)
 &\le \chi\frac{\theta_a^{m-2}}{1-\theta_a}.
 \end{split}
 \tag{BPG22}
\]
The second line uses the tail bound for each integer distance shell.
The factor e^{a(1+2/m)} in H_a is e^{-a} from BPG19 times
e^{a(2+2/m)} from the face boxes. Combining BPG20 and BPG22,
including the removal/addition factor two, proves BPG18.

## 6. A finite marked-family coupling

Run a heat bath for every possible shape, at rate one, on the finite
marked state space in Lambda. Any supported state can reach the empty
family by removals and can then reach any other supported state by
additions and raw-value choices. Thus the chain is irreducible and its
invariant law is exactly BPG6 normalized.

Compare it with a second finite marked gas. Suppose its same-outside
conditional discrepancy is bounded by b_D, and the first conditional
kernel is defined on the outside records used in the comparison.
Couple updates maximally. The compatible removal/addition comparison
and stationarity give
\[
 d_D\le\sum_E C_{DE}d_E+b_D.
 \tag{BPG23}
\]
Multiply by m_v(D), sum, and use BPG18. The finite state space has
only finitely many shape coordinates, so no infinite interchange is
needed. It follows that
\[
 \boxed{\ \sum_Dm_v(D)d_D
       \le\frac{1}{1-\kappa_a}
                   \sum_Dm_v(D)b_D.\ }
 \tag{BPG24}
\]
This is a coupling of complete raw-marked shapes, not only their
occupation indicators.

The application below only forbids some shapes while leaving all
other weights unchanged. Its supported outside families are subsets
of the original support, so the required first conditional kernels
are defined. At a forbidden shape its discrepancy is at most
t^{|D|}, and at every other shape the kernels agree at the same
outside record. Hence
\[
 b_D\le t^{|D|}\mathbf1_{\{D\ {\rm forbidden}\}}.
 \tag{BPG25}
\]
No extension of a constrained target law to incompatible families
is needed. The column argument also applies to changed weights when
an appropriate same-record b_D has been independently established.

## 7. Localization of the full insertion law

Let x be a target cell. Use the spatial weight
v_x(z)=exp(-a||z-x||_infinity), and restrict the available shapes
further to those entirely inside N_k(x). This comparison is allowed
in any original finite candidate set or cell fugacity prefix.
Put j=floor(k/2), and define
\[
 \begin{split}
 B_\infty&=\frac{t}{1-676t},\qquad
 T_j=B_\infty(676t)^j,\\
 \mathcal V(a)&=\sum_{z\in\mathbb Z^3}e^{-a\|z\|_\infty},\\
 \mathcal T_a(j)&=\sum_{\|z\|_\infty>j}e^{-a\|z\|_\infty}
          =\sum_{\ell>j}(24\ell^2+2)e^{-a\ell}.
 \end{split}
 \tag{BPG26}
\]
All of these are finite. A forbidden shape D has a cell outside
N_k(x). If it also contains a cell in N_j(x), connectivity forces
|D|>j. Consequently
\[
 m_{v_x}(D)\mathbf1_{\{D\not\subset N_k(x)\}}
 \le \sum_{\substack{z\in D\\\|z-x\|_\infty>j}}v_x(z)
          +m_{v_x}(D)\mathbf1_{\{|D|>j\}}.
 \tag{BPG27}
\]
Sum this against t^{|D|}. The unweighted rooted animal count,
first at every far cell and then at every cell, gives the forcing
bound
\[
 \sum_{D\not\subset N_k(x)}m_{v_x}(D)t^{|D|}
 \le B_\infty\mathcal T_a(j)+\mathcal V(a)T_j.
 \tag{BPG28}
\]

Let eta_x indicate that x belongs to the insertion union. If eta_x
differs in a coupling, some marked coordinate D containing x differs.
Every such D has m_{v_x}(D)>=1. Equations BPG24--BPG28 therefore
give
\[
 \left|\mathbb P(\eta_x=0)
       -\mathbb P^{(k)}(\eta_x=0)\right|
 \le \mathcal Q_k:=
 \frac{B_\infty\mathcal T_a(\lfloor k/2\rfloor)
           +\mathcal V(a)T_{\lfloor k/2\rfloor}}
      {1-\kappa_a}.
 \tag{BPG29}
\]
More generally the same coupling controls the complete marked output
of every shape meeting a target finite set A. Use
v_A(z)=sum_{x in A}exp(-a||z-x||), and remove shapes not contained
in N_k(A). The corresponding TV bound is at most |A| Q_k, because
each affected target shape has mass weight at least one. This includes
its raw spin mark and its full shape, however large.

The estimate has no total candidate-volume factor and Q_k tends
exponentially to zero at a fixed cell size satisfying BPG16. Thus the
previous finite-M ceiling is absent from the locality argument.

## 8. A true cell-pressure increment

Order the finite candidate cells using one fixed lexicographic order
on the whole coarse lattice, and put P_x={y in Lambda:y<=x}.
Turning off the fugacity at x is exactly the event eta_x=0. Thus
\[
 A_x^\tau
 =\log Z_{P_x}^\tau-\log Z_{P_x\setminus\{x\}}^\tau
 =-\log\mathbb P_{P_x}^\tau(\eta_x=0),\qquad
 \log Z_\Lambda^\tau=\sum_{x\in\Lambda}A_x^\tau.
 \tag{BPG30}
\]
These are cell fugacity prefixes, not a replacement of the correlated
family weight by a product.

There is a uniform lower vacancy bound. Condition on all occupied
cores that do not contain x and their raw values. Cores containing x
are mutually incompatible, so the remaining conditional alphabet is
vacant or one shape D containing x. Its total occupied subweight is
at most sum_{D containing x}t^{|D|}<=B_infinity by BPG9. Hence
\[
 \mathbb P(\eta_x=0)\ge(1+B_\infty)^{-1},
 \qquad
 0\le A_x^\tau\le a_*:=\log(1+B_\infty).
 \tag{BPG31}
\]
The same holds for the restricted gas in P_x intersect N_k(x).
The logarithm on this probability interval is (1+B_infinity)-Lipschitz,
so if A_{x,k} denotes its exact pressure increment,
\[
 |A_x^\tau-A_{x,k}^\tau|\le(1+B_\infty)\mathcal Q_k.
 \tag{BPG32}
\]

## 9. A finite retained-spin calculation

The restricted increment still uses the global ordinary pair kernel.
Replace it by the free hidden kernel on the ownership patch
U_{N_{2k+r+1}(x)}, keeping the actual fields from tau and the original
flags and retained-good indicators. Call the resulting finite
partition increment A_{x,k}^{loc}.

Every positive family in this restricted gas has its insertion union
inside N_k(x), of size at most (2k+1)^3. The chosen patch contains
its complete coarse buffer of radius k+r+1. BCL's simultaneous
complete-output comparison therefore gives a relative error at most
exp(plus or minus delta_k) for each family weight, with
\[
 \delta_k=(2k+1)^3\eta_{k+r+1},\qquad
 \eta_\ell=432\beta_c^2\chi n^2\rho^{m\ell-2}.
 \tag{BPG33}
\]
It applies separately to the two positive family sums defining the
pressure ratio. Thus
\[
 |A_{x,k}^\tau-A_{x,k}^{loc}(\tau)|\le2\delta_k,\qquad
 |A_x^\tau-A_{x,k}^{loc}(\tau)|\le
 E_k:=(1+B_\infty)\mathcal Q_k+2\delta_k.
 \tag{BPG34}
\]

The local calculation depends on retained cells inside
N_{R_k}(x), R_k=2k+r+2. This includes the adjacent interior fields
and the original local good-chart indicators. If additional fugacity
coefficients depend on retained cells, their locality radius must be
included as well; an arbitrary nonlocal coefficient is not covered
by the stated support.

## 10. Exact complete local action and its norm

Clip the finite increment to its proved true range:
\[
 c_{x,k}(\tau)=\max\{0,\min\{a_*,A_{x,k}^{loc}(\tau)\}\},
 \quad
 \Phi_{x,0}=c_{x,0},\quad
 \Phi_{x,k}=c_{x,k}-c_{x,k-1}\ (k\ge1).
 \tag{BPG35}
\]
Clipping cannot increase BPG34. Therefore c_{x,k} converges uniformly
to A_x, and
\[
 \boxed{
 \log Z_\Lambda^\tau=\sum_{x\in\Lambda}\sum_{k\ge0}\Phi_{x,k}^\tau,
 \quad
 \operatorname{supp}\Phi_{x,k}\subset N_{R_k}(x),
 \quad
 \|\Phi_{x,k}\|_\infty\le
 \begin{cases}
  a_*,&k=0,\\
  \min\{a_*,E_k+E_{k-1}\},&k\ge1.
 \end{cases}}
 \tag{BPG36}
\]
The norm includes every retained record and the prescribed nonnegative
fugacity box. Every core partition function and every generated
many-body term is retained. This is an exact real action, not a
complex-fugacity cluster expansion.

For an exponential-diameter rate b>0, its full labelled interaction
norm has the explicit bound
\[
 \begin{split}
 \mathfrak N_b
 &\le (2R_0+1)^3e^{2bR_0}a_*\\
 &\quad+\sum_{k\ge1}(2R_k+1)^3e^{2bR_k}
                       \min\{a_*,E_k+E_{k-1}\}.
 \end{split}
 \tag{BPG37}
\]
At most (2R_k+1)^3 anchors have a permitted support containing one
given retained cell. The series converges whenever
\[
 \boxed{
 4b<\min\left\{\frac a2,\,
       \frac12\log\frac1{676t},\, -m\log\rho\right\}.
 }
 \tag{BPG38}
\]
Indeed Q_k is bounded by a polynomial in k times the larger of
exp(-ak/2) and (676t)^{k/2}; the floor only changes a finite
constant at fixed t. Also eta_{k+r+1}=eta_{r+1}rho^{mk}.

There is a uniform smallness consequence as n grows. Fix a,r,b with
0<b<a/8, and keep kappa_a bounded by some kappa_bar<1.
If 676t<=exp(-a) and -m log rho>=a/2, then
\[
 \mathcal Q_k\le C_{a,\bar\kappa}B_\infty
                         (k+1)^2e^{-ak/2},\qquad
 \mathfrak N_b\le
        C_{a,b,r,\bar\kappa}(B_\infty+\eta_{r+1}).
 \tag{BPG39}
\]
For the first bound use
(676t)^{floor(k/2)}<=exp(a)exp(-ak/2).
For the second insert the first bound and BPG33 into BPG37,
and sum the resulting polynomial times exp(-(a/2-4b)k).
All constants displayed as C are independent of n, Lambda, tau,
and the particular fugacity pattern under these conditions.

At the balanced threshold K_n=kappa log n+O(1), with a cumulative
same-flag amplitude U_n<=u_0 log n+O(1),
\[
 t_n\le n^{-\kappa/8192+u_0+o(1)}.
 \tag{BPG40}
\]
Whenever kappa/8192>u_0, t_n tends to zero while H_a is
O_a(n^2 rho^n). Thus BPG16 and BPG38--BPG39 hold eventually at
fixed rates. In particular any fixed positive amplitude U, hence
any fixed finite fugacity bound Z_*=exp(U)-1, is included. The
extra BIS condition for refreshing the original rare chart under
all positive factors remains a separate optional requirement.

## 11. Retained law, source scope, and the remaining critical problem

For any common nonnegative integrable retained weight H(tau), the
exact finite nonlinear retained density is proportional to
\[
 H(\tau)\exp\left\{\sum_{x,k}\Phi_{x,k}^\tau\right\}
              \nu_{\rm int}(d\tau).
 \tag{BPG41}
\]
This does not replace the strong critical marginal by an independent
or high-temperature law. All norm statements concern the additional
insertion action at one fixed common scale.

At radius K the telescope gives the uniform finite-window error
\[
 \left|\log Z_\Lambda^\tau-\sum_{x\in\Lambda}c_{x,K}^\tau\right|
             \le|\Lambda|E_K.
 \tag{BPG42}
\]
Consequently every common retained averaging has the deterministic
relative partition and normalized-law bounds associated with that
explicit error. A common normalized reconstruction channel preserves
the corresponding TV comparison. The observation-volume factor in
this pressure approximation is not removed by the local coupling.

The theorem uses the original good-chart bound BPG2 and ordinary
pair mass under its permitted fields and raw pins. With an added
source, the same argument requires its own replacement for BPG2.
The fact that the pair envelope allows arbitrary real fields does
not automatically preserve the original rare chart under a source.

The deliverable is the complete fixed-scale uncut positive insertion
action and an activity-weighted comparison of its actual marked
family. It removes the bounded-core restriction of BER on this
specified positive model. It does not prove arbitrary-raw-boundary
uniqueness for the full nonlinear spin specification merely from
this representation, complex analyticity, a new critical scale
contraction, a non-Gaussian scaling amplitude, or the original
full-mesh conformal-limit proposition.

The complete original-spin output transfer, canonical infinite
factor-exhaustion kernel and finite local decoder are developed in
[balaban-nonlinear-kernel.md](balaban-nonlinear-kernel.md), retaining
the distinction from arbitrary-raw-boundary nonlinear uniqueness.

## Source and derivation record

* [balaban-marked-locality.md](balaban-marked-locality.md), ML1,
  ML4--ML7, and ML11: the common ordinary-pair envelope, complete
  raw-core cross-ratio, and simultaneous endpoint multiplicity.
* [balaban-conditional-polymers.md](balaban-conditional-polymers.md),
  BCP13--BCP15: the complete insertion ratio before raw marking.
* [balaban-uncut-activity.md](balaban-uncut-activity.md), BUA4--BUA7:
  the augmented raw-pin representation and its separated-candidate
  interpretation. Here every occupied core is raw marked.
* [balaban-core-localization.md](balaban-core-localization.md),
  BCL9--BCL13: localization of complete positive core weights
  before any rare-event normalization.
* [balaban-exact-remainder.md](balaban-exact-remainder.md),
  BER19--BER36: the previous vacancy/local-partition/telescope
  method, used here with the new cutoff-free comparison.

The target-activity conditional influence, all-shape spatial column
estimate, finite coupling, uncut cell-pressure localization and
complete interaction norm are derived above. No correlation theorem
has been assigned directly to a hard-label posterior.
