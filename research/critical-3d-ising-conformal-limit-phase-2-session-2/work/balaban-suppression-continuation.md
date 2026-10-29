# Hard signed face integration after retaining the edge skeleton

Date: 2026-10-29 (UTC). Forward continuation after the 5ac7ff8
batch. The complete ENTRY and repository guide were reread.
This note changes the conditional elimination geometry. It keeps
the original zero-source bad flags and proves a new retained
chart, rather than transferring the old chart to an unjustified
hard posterior.

## 1. Result and the changed conditional object

Retaining the codimension-two separator skeleton makes the
remaining open faces conditionally independent. The original
cell flag depends on its six incident faces. Its dependence
graph is therefore the nearest-neighbor coarse lattice, of
degree six.

On an exactly local posterior chart for this enlarged retained
record, the actual signed insertion sum becomes a genuine
hard-core polymer gas with signed bad-mark activities. An
absolute cluster expansion gives a complete exponentially
summable pressure action, a uniform complex zero-free domain,
and canonical locality of every complete finite face output.
The bounds are uniform over all suppressive exponents in
[0,infinity], including hard avoidance, with any fixed finite
positive amplitude cap.

This is not the missing hard continuation of the old
tau-only separator kernel. The edge skeleton is now retained,
and the signed factors must be supported on the new local
face-risk chart. The true enlarged retained marginal remains
exact. The last section displays the residual factors and
edge integral that would still have to be controlled to
return to the old model.

## 2. Open interiors, open faces, and the edge skeleton

Keep m=n+1, n>=2, and the original open-cell interiors
Q_x=mx+{1,...,n}^3. Split the original separator into

\[
\begin{gathered}
I_m=\bigcup_x Q_x,\qquad
E_m=\{i\in\mathbb Z^3:
       \text{at least two coordinates of }i\text{ lie in }m\mathbb Z\},\\
F_m=\{i\in\mathbb Z^3:
       \text{exactly one coordinate of }i\text{ lies in }m\mathbb Z\},\\
\mathscr R_m=I_m\cup E_m,\qquad
\Sigma_m=E_m\sqcup F_m,\qquad
\mathbb Z^3=\mathscr R_m\sqcup F_m.
\end{gathered}
\tag{BFC1}
\]

Write the retained record as hat tau=(tau,zeta), with tau
on I_m and zeta on E_m. The free set F_m is the disjoint
union of open n by n faces.

For each positive coordinate direction e_i, the common face
between cells x and x+e_i is

\[
F_{x,i}=
\{j:j_i=m(x_i+1),\
       j_k=mx_k+s_k,\ s_k\in\{1,\ldots,n\},\ k\ne i\}.
\tag{BFC2}
\]

These sets partition F_m. No original nearest-neighbor edge
joins two different open faces. A neighbor leaving a face
lies either in one of its two adjacent open interiors or
on its edge skeleton.

The inherited Gamma_x is the nearest separator neighborhood
of Q_x, so here its exact support, not just its containing
box, is

\[
\boxed{
\Gamma_x=\bigcup_{i=1}^3(F_{x,i}\cup F_{x-e_i,i}).
}
\tag{BFC3}
\]

It has six disjoint n^2-site faces. In particular it contains
no point of E_m. This follows directly by taking the
nearest-neighbor boundary of mx+{1,...,n}^3. It agrees with
the nearest-separator definition in WA and the face-supported
flag statement in BPC/BCP.

Condition on hat tau. The original nearest-neighbor Ising
DLR identity gives the exact product kernel

\[
\mu(d\hat\tau,dS_F)
=\nu_{\mathscr R}(d\hat\tau)\,
  K_F^{\hat\tau}(dS_F),\qquad
K_F^{\hat\tau}=\bigotimes_{x,i}K_{x,i}^{\hat\tau}.
\tag{BFC4}
\]

Each K_(x,i) is the finite ordinary Ising law on its open
face. It retains all internal face bonds and all fields
from the prescribed adjacent interiors and edge spins.
Because its boundary is completely retained, its law has
no dependence on any other free face. Conditioning a finite
union of faces gives this product directly; these finite
identities determine the countable product disintegration.

The enlarged retained law nu_R is the actual marginal of
the original critical state. It is not a product law.
In each ownership cube mx+{0,...,n}^3, the additional edge
record has 3n+1 spins, whereas the free open-face record
has 3n^2 spins. The small density of extra retained sites
does not justify omitting their correlations.

### The exact finite-range strong retained action

The reference marginal itself has a concrete local action.
For an open face f, let partial_R f be its nearest retained
neighbors, and use counting measure on its n^2 spins:

\[
\begin{gathered}
H_f(\omega_f;\hat\tau)
=\beta_c\sum_{\substack{\langle i,j\rangle\\i,j\in f}}
                  \omega_i\omega_j
+\beta_c\sum_{\substack{\langle i,j\rangle\\
                       i\in f,\ j\in\mathscr R_m}}
                  \omega_i\hat\tau_j,\\
Z_f(\hat\tau)
=\sum_{\omega_f\in\{-1,1\}^{f}}e^{H_f(\omega_f;\hat\tau)},
\qquad
K_f^{\hat\tau}(\omega_f)=e^{H_f(\omega_f;\hat\tau)}/Z_f(\hat\tau).
\end{gathered}
\tag{BFC4a}
\]

Let E_R be the set of original nearest-neighbor bonds
with both endpoints retained. For any finite retained
site set T, its exact conditional retained Hamiltonian is

\[
\mathcal H_T^{\rm ret}(\hat\tau)
=\beta_c\sum_{\substack{\langle i,j\rangle\in E_R\\
                       \{i,j\}\cap T\ne\varnothing}}
                    \hat\tau_i\hat\tau_j
+\sum_{f:\,\partial_{\mathscr R}f\cap T\ne\varnothing}
                    \log Z_f(\hat\tau).
\tag{BFC4b}
\]

Every affected original retained bond and every affected
face partition function occurs once. In counting-measure
normalization the marginal specification is

\[
\boxed{
\nu_{\mathscr R}(d\hat\tau_T\mid\hat\tau_{\mathscr R_m\setminus T})
=
\frac{e^{\mathcal H_T^{\rm ret}(\hat\tau)}}
     {\sum_{\omega_T\in\{-1,1\}^{T}}
       e^{\mathcal H_T^{\rm ret}(\omega_T
                   \hat\tau_{\mathscr R_m\setminus T})}}
\,d\#(\hat\tau_T).
}
\tag{BFC4c}
\]

To prove the identity, apply the original raw-spin DLR
equation to T together with every complete open face
whose retained boundary meets T. This is a finite raw
set. All its external neighbors are retained: a free face
has no edge to another free face, and every face incident
to T has been included in full. Its conditional law
therefore depends only on the prescribed retained
exterior. Summing its independent face spins multiplies
the retained weight by precisely the factors Z_f in
BFC4b. Integrating the remaining exterior gives BFC4c.

The support of log Z_(F_(x,i)) is its actual retained
boundary, contained in ownership cells of N_1(x).
Original retained bonds also have bounded coarse range.
Thus this is an exact finite-range strong reference,
with no residual long-distance term arising from the
face elimination. It is not a small interaction:
each face has 2n(n-1) internal bonds, 2n^2 normal
boundary bonds and 4n perimeter bonds, so, for example,

\[
\left|\log Z_f(\hat\tau)-n^2\log2\right|
\le\beta_c(4n^2+2n).
\tag{BFC4d}
\]

The n^2 log 2 term is retained in the counting-measure
convention. The actual critical retained correlations
remain those selected by the original marginal
nu_R; no uniqueness or high-temperature assertion
for BFC4b is inferred from its finite range.

## 3. An exact local posterior chart with a paid retained tail

Keep the original Boolean flag b_x, its original response
parameters, and its original zero-source centering. Define

\[
\pi_x(\hat\tau)=K_F^{\hat\tau}(b_x),\qquad
\widehat G(\hat\tau)=\{x:\pi_x(\hat\tau)\le\delta_F\},
\qquad
\widehat c_x=\mathbf1_{\{\pi_x>\delta_F\}},
\quad 0<\delta_F<1.
\tag{BFC5}
\]

The number pi_x is a finite six-face partition-function
ratio. It depends only on the retained fields and edge
spins incident to those faces. A coarse N_1(x) retained
neighborhood suffices; any additional local coefficient
range will be included separately below. No localization
error or infinite separator integral occurs in BFC5.

Two cell flags share a free face precisely when their cell
centers are nearest neighbors. On either parity class of
the cubic lattice, their face supports are disjoint.
Hence, for every finite one-parity set I,

\[
K_F^{\hat\tau}(b_I)=\prod_{x\in I}\pi_x(\hat\tau).
\tag{BFC6}
\]

This conditional independence uses the face product, not
independence of the retained record.

Let q_0 be the original unconditional joint parameter from
BPC3:

\[
\mu(b_I)\le q_0^{|I|}\quad(I\text{ finite}),\qquad
q_0=\exp\!\left[-K/512+(\log2)/128\right].
\tag{BFC7}
\]

Assume q_0<delta_F<1. For any finite I, take a largest
parity subclass I_0, of size at least |I|/2. On the event
that every hat c_x in I equals one, the product of pi_x
over I_0 exceeds delta_F^|I0|. Integrate BFC6 against the
true nu_R and apply BFC7 and Markov's inequality. This
proves

\[
\boxed{
\nu_{\mathscr R}(\widehat c_x=1\text{ for all }x\in I)
\le Q_{\rm ret}^{|I|},\qquad
Q_{\rm ret}=(q_0/\delta_F)^{1/2}.
}
\tag{BFC8}
\]

At each fixed retained record, the same parity choice and
BFC6 give

\[
\boxed{
K_F^{\hat\tau}(b_I)\le Q_{\rm face}^{|I|}
\quad(I\subset\widehat G),\qquad
Q_{\rm face}=\delta_F^{1/2}.
}
\tag{BFC9}
\]

Thus the balanced threshold is

\[
\delta_F=\sqrt{q_0},\qquad
Q_{\rm ret}=Q_{\rm face}=q_0^{1/4}.
\tag{BFC10}
\]

The chart concerns exactly the same original b_x, with a
different retained conditioning. Neither BFC8 nor BFC9
claims that the old tau-only G(tau) and hat G coincide.
The retained tail BFC8 is under the original retained
marginal. It has not automatically been transferred to a
new, signed-reweighted retained marginal.

## 4. Signed and hard factors in the exact face product

For a finite center set Lambda, take real exponents
a_x in [-infinity,U], with U finite and a_x=0 outside
hat G. Set

\[
z_x=e^{a_x}-1\in[-1,e^U-1],\qquad
z_x=-1\text{ if }a_x=-\infty,\qquad
Z_*=\max\{1,e^U-1\},
\tag{BFC11}
\]

and define the actual conditional partition function

\[
\mathcal Z_\Lambda^{\hat\tau}(z)
=K_F^{\hat\tau}\prod_{x\in\Lambda}(1+z_xb_x).
\tag{BFC12}
\]

A hard negative exponent is exactly the factor 1-b_x.
The same expression is a multiaffine polynomial for
complex z, with z_x=0 outside the fixed hat G.

Use the nearest-neighbor coarse graph, of degree six.
For a nonempty connected cell set D define the complete
activity

\[
w_D(\hat\tau;z)
=\left(\prod_{x\in D}z_x\right)K_F^{\hat\tau}(b_D).
\tag{BFC13}
\]

Every original face configuration and all compatible
multispin probabilities remain inside this expectation.
No product of separate cell marginals is substituted.

If a selected cell set I has connected components
D_1,...,D_k, their flags depend on disjoint free-face
families. Conditional on hat tau, BFC4 therefore gives
K_F(b_I)=product_j K_F(b_(D_j)). Consequently

\[
\boxed{
\mathcal Z_\Lambda^{\hat\tau}(z)
=\sum_{\mathcal F\ {\rm compatible}}
       \prod_{D\in\mathcal F}w_D(\hat\tau;z).
}
\tag{BFC14}
\]

Compatibility means disjoint shapes with no nearest-neighbor
edge between them. Each selected cell set has one such
component decomposition. This is an actual signed hard-core
polymer gas. The residual interactions that obstructed this
factorization in the old tau-only kernel have become part
of the retained edge record.

For arbitrary complex |z_x|<=Z_* on the new good chart,
BFC9 gives

\[
|w_D|\le t^{|D|},\qquad t=Z_*Q_{\rm face}.
\tag{BFC15}
\]

The magnitude of a negative exponent does not enter t.
In particular a hard factor costs the same upper fugacity
as any z_x in [-1,0].

## 5. Explicit convergence criterion and zero-free domain

A connected j-cell set through a specified cell has at
most 36^(j-1) possible shapes: choose a deterministic
depth-first traversal of a spanning tree, of length
2(j-1), and bound its six choices per step. A polymer
incompatible with D meets N_1(D), which contains at most
7|D| cells.

Fix a spatial rate alpha>0 and put

\[
u=t e^{\alpha+1},\qquad
B_\alpha=\frac{u}{1-36u}.
\tag{BFC16}
\]

The sufficient criterion is

\[
\boxed{\quad t e^{\alpha+1}<1/43.\quad}
\tag{BFC17}
\]

Indeed, for the weighted activities
rho_D=|w_D| exp(alpha|D|) and a(D)=|D|,

\[
\begin{aligned}
\sum_{E:E\not\sim D}\rho_Ee^{|E|}
&\le7|D|\sum_{j\ge1}36^{j-1}u^j\\
&=7|D|B_\alpha<|D|.
\end{aligned}
\tag{BFC18}
\]

We use the standard Kotecky--Preiss hard-core polymer
criterion in precisely this form: the displayed bound
implies absolute convergence of the connected log series
and of every pinned series, with the pinned majorant at
D bounded by exp(|D|). It applies to complex activities.
The precise normalization is equations (2.7), (2.14) and
(2.15) of Fernandez--Procacci, linked below.

Thus every finite polynomial BFC12 is nonzero throughout
the common polydisc |z_x|<=Z_*, and its logarithm is the
branch continuing from z=0. The strict inequality BFC17
allows a slightly larger polydisc, so the physical hard
value z=-1 is inside a uniform open zero-free domain,
not merely an endpoint limit. For real z_x>=-1, the
original product is nonnegative; nonvanishing and
continuity then give a strictly positive real normalizer.

This conclusion uses the exact component factorization
BFC14. It is not inferred from real Markov contraction
or from the positivity of finite avoidance denominators.

## 6. Complete connected action and its exponential norm

For a finite polymer list D_1,...,D_k let
phi^T(D_1,...,D_k) be the hard-core Ursell coefficient:
one for k=1, and for k>=2 the sum of (-1)^number_of_edges
over connected spanning subgraphs of its incompatibility
graph. It vanishes if that graph is disconnected.
The convergent action is

\[
\log\mathcal Z_\Lambda^{\hat\tau}
=\sum_{k\ge1}\frac1{k!}
 \sum_{D_1,\ldots,D_k\subset\Lambda}
 \phi^T(D_1,\ldots,D_k)\prod_{j=1}^kw_{D_j}.
\tag{BFC19}
\]

Repeated polymers in a cluster list are allowed. Their
self-incompatibility is part of the usual logarithmic
series. This does not add repeated cells to the original
multiaffine partition polynomial.

Group these absolutely convergent terms by
C=union_j D_j, and call their sum Phi_C. Every nonzero
cluster has nearest-neighbor connected union C. Let
ell>=1 contain the retained dependence of the coefficients
and of the six-face chart. Then

\[
\boxed{
\log\mathcal Z_\Lambda^{\hat\tau}
=\sum_{C\subset\Lambda}\Phi_C(\hat\tau;z),\qquad
\operatorname{supp}_{\mathscr R}\Phi_C
\subset N_\ell^\infty(C).
}
\tag{BFC20}
\]

The support is in the enlarged retained spins, including
the edge record. It includes the true fields of every
face appearing in the activity. The sum contains all
connected signed weights, including every hard-factor
contribution, without a component-size cutoff.

Use the deterministic activity majorant t^|D| before taking
retained-record suprema. The pinned bound and rooted
shape count then give

\[
\sum_{\substack{\text{cluster lists}\\
                 y\in\cup_jD_j}}
\frac{|\phi^T|}{k!}
\prod_j\|w_{D_j}\|_\infty\,e^{\alpha\sum_j|D_j|}
\le
\sum_{D\ni y}\|w_D\|_\infty e^{(\alpha+1)|D|}
\le B_\alpha.
\tag{BFC21}
\]

Rooting at an occurrence containing y overcounts each
cluster that contains y; this explains the first
inequality and its factorial convention.
The union is connected, so its diameter is at most
sum_j|D_j|-1. At most (2ell+1)^3 possible cells y in a
union can witness that a specified retained ownership
cell belongs to N_ell(C). Hence the full interaction norm
obeys

\[
\boxed{
\sup_x\sum_{C:x\in N_\ell(C)}
 e^{\alpha\,\operatorname{diam}_\infty N_\ell(C)}
 \|\Phi_C\|_\infty
\le (2\ell+1)^3e^{2\alpha\ell}B_\alpha.
}
\tag{BFC22}
\]

The supremum includes all retained records with their
local good-chart masks and all fugacities in the stated
complex polydisc. For physical real coefficients the
action is real and exact.

The pressure increment for adding a cell x is the sum
of terms whose union contains x. Restricting its factor
environment to N_R(x) changes it by at most
B_alpha exp[-alpha(R+1)]. Two environments agreeing
there differ by at most twice that amount. This follows
because every omitted connected union through x has
at least R+2 cells, while BFC21 bounds its weighted
absolute sum. If the retained record also changes, its
agreement region must include the additional ell collar.

## 7. Full finite face outputs and canonical factor limits

The pressure action alone need not be identified with a
complete-output comparison. Here such a comparison can
be obtained directly from the same exact product
structure. In this section the physical fugacities are
real, in [-1,e^U-1]; the complex absolute majorants are
used to control their convergent series.

Let H be a finite set of free raw face sites, and let
mathcal A be the set of open faces meeting H. Let A be
the coarse cells incident to those faces. Then
|A|<=2|mathcal A|. Fix any observable f of those face
spins with 0<=f<=1. Add one formal source factor 1+w f.
It is represented by a source vertex star adjacent to
every cell in A.

A component containing star consists of star and a
possibly empty cell set I, each of whose nearest-neighbor
components meets A. Its exact coefficient of w is

\[
g_I=z^I K_F^{\hat\tau}(f b_I),\qquad
|g_I|\le t^{|I|}.
\tag{BFC23}
\]

The bound uses f<=1 before any rare event is normalized.
The remaining ordinary components are independent of
this entire source component in the original face product.
They therefore factor exactly as before.

An ordinary polymer incompatible with this source
component meets A union N_1(I). The weighted pinned
tree majorant is consequently bounded by

\[
\exp\!\left[
\sum_{D:D\not\sim(\star,I)}
 |w_D|e^{(\alpha+1)|D|}
\right]
\le\exp\!\left[B_\alpha(|A|+7|I|)\right].
\tag{BFC24}
\]

For clarity, this external-root version needs no separate
activity bound for the source vertex. The ordinary
branches of each rooted tree have the already proved
KP majorants exp(|D|); summing the possible root
branches gives the exponential in BFC24.

Since 7B_alpha<1, summing the source components gives

\[
\begin{aligned}
\sum_{I:\ {\rm every\ component\ meets}\ A}
t^{|I|}e^{\alpha|I|}
 e^{B_\alpha(|A|+7|I|)}
&\le e^{B_\alpha|A|}
 \sum_{I:\ {\rm every\ component\ meets}\ A}u^{|I|}\\
&\le
\boxed{\exp(2B_\alpha|A|).}
\end{aligned}
\tag{BFC25}
\]

For the second step, decompose I into its compatible
connected components, all meeting A. Dropping their
compatibility only enlarges the positive sum, which
is bounded by
exp(sum_(D meeting A)u^|D|)<=exp(|A|B_alpha).
This shows explicitly why there is no raw-output
alphabet-cardinality factor.

Differentiate the finite source identity
Z(w)=Z(0)[1+w K_(Lambda,z)(f)] at w=0. Its connected
series consists of exactly one source component and
ordinary polymer components connected to it. Equations
BFC23--BFC25 justify this series absolutely, including
its exp(alpha times total cell multiplicity) weight.

A connected source cluster reaching outside N_R(A)
contains at least R+1 ordinary cells, counted with
multiplicity. Terms wholly inside that neighborhood
are identical before and after restricting the factor
set. It follows uniformly over 0<=f<=1 that

\[
\boxed{
\left\|
K_{\Lambda,z}^{\hat\tau}|_H
-K_{\Lambda\cap N_R(A),z}^{\hat\tau}|_H
\right\|_{\rm TV}
\le\min\{1,e^{2B_\alpha|A|}e^{-\alpha(R+1)}\}.
}
\tag{BFC26}
\]

Two coefficient patterns agreeing on N_R(A) differ
by at most twice the same uncapped bound. The formula
controls a complete joint H-marginal, not only a bad
count or a one-spin expectation. Its prefactor is
exponential in the number of target incident cells;
no linear target-size bound is claimed.

For every fixed infinite allowed coefficient profile,
finite-factor kernels are therefore Cauchy on each
finite face output. Their consistent limits define
an exhaustion-independent canonical face kernel

\[
K_z^{\hat\tau}|_H
=\lim_{\Lambda\uparrow\mathbb Z^3}
                    K_{\Lambda,z}^{\hat\tau}|_H.
\tag{BFC27}
\]

The convergence and BFC26 are uniform in the retained
record and include hard factors. Every designated
hard b_x is zero almost surely in this canonical
limit, because it is already zero in each finite
factor law after that factor has been inserted.

It also satisfies the finite-range face DLR equations.
For a finite face region, its factors and exterior
boundary values form a finite discrete system.
Once all touching factors have been inserted, the
finite-factor laws have the correct conditional
kernel. An exterior assignment with zero local hard
normalizer admits no valid completion and has zero
probability in those laws and their limit. On the
other assignments the finite conditional identity
passes to the limit.

This does not assert uniqueness among all hard
face DLR states at arbitrary raw face boundaries.
Rare local hard constraints can still admit
exceptional frozen boundary phases, as recorded
in BSL. The theorem identifies the canonical
factor-exhaustion state and its complete outputs.

## 8. Exact retained normalization and reconstruction

Here the coefficients remain physical and real, with
z_x>=-1; this section makes no probability assertion
for complex profiles. For finite Lambda the actual modified full spin law,
when its factors are defined on hat G, is exactly

\[
\boxed{
\mu_{\Lambda,z}(d\hat\tau,dS_F)
=
\frac{\mathcal Z_\Lambda^{\hat\tau}(z)}
     {\int\mathcal Z_\Lambda^{\hat\tau}(z)\,
                       \nu_{\mathscr R}(d\hat\tau)}
\nu_{\mathscr R}(d\hat\tau)\,
K_{\Lambda,z}^{\hat\tau}(dS_F).
}
\tag{BFC28}
\]

The first factor is the complete signed action
BFC20, relative to the true strong retained law.
All retained interiors and edge spins remain in
that law, and the second factor is the complete
face output. Any common normalized output channel
may be applied afterwards without increasing
the conditional TV error BFC26.

Truncating the connected action to unions of
diameter at most R has the deterministic error

\[
\left|
\log\mathcal Z_\Lambda
-\sum_{\substack{C\subset\Lambda\\
                 \operatorname{diam}C\le R}}\Phi_C
\right|
\le|\Lambda|B_\alpha e^{-\alpha R}.
\tag{BFC29}
\]

This follows by rooting every omitted union at
one of its cells and using BFC21. It supplies
the corresponding uniform relative partition
and normalized retained-law bounds when the
pressure action itself is approximated.
Locality of the conditional face output alone
does not remove this retained pressure error.

At the balanced chart and the original schedule
K_n=kappa log n+O(1),

\[
Q_{\rm face}=Q_{\rm ret}
=n^{-\kappa/2048+o(1)},\qquad
t\le n^{-\kappa/2048+u_0+o(1)}
\quad\text{if }U_n\le u_0\log n+O(1).
\tag{BFC30}
\]

Thus every fixed positive U, and even the displayed
growing positive cap with u_0<kappa/2048, eventually
satisfies BFC17 at any fixed alpha. All negative
amplitudes remain unrestricted, including infinity.
The full additional retained interaction norm is
O(t) at fixed alpha and ell. No positive or negative
factor has been represented by a product retained
law.

## 9. The exact bridge back to the old separator problem

The new local chart is paid, but it changes which
coefficients are allowed in the theorem. To make
the distinction concrete, fix an old profile a_x(tau)
supported on the original G(tau). At fixed
hat tau=(tau,zeta), split it into factors whose
centers are in hat G and those outside:

\[
W_{\rm old}=W_{\rm face\ good}W_{\rm face\ bad},\qquad
\mathcal Z_{\rm old}^{\hat\tau}
=\mathcal Z_{\rm face\ good}^{\hat\tau}\,
 K_{\rm face\ good}^{\hat\tau}(W_{\rm face\ bad}).
\tag{BFC31}
\]

The first factor has the signed/hard connected
action proved here. The second factor is an
exact residual, not a discarded bad-chart
indicator and not a claimed small local action.
Its crossing faces can couple bad-chart regions
to good ones. The original tail BFC8 alone
does not prove locality of that residual
under its actual reweighted retained law.

Let K_E^tau be the true edge-skeleton marginal
of the old ordinary separator kernel. Even
when every factor is explicitly restricted
to the new chart, returning to tau-only
conditioning requires

\[
\boxed{
K^\tau(W)
=K_E^\tau\!\left(\mathcal Z^{(\tau,\zeta)}\right)
=K_E^\tau\exp\!\left(
                    \sum_C\Phi_C(\tau,\zeta)\right).
}
\tag{BFC32}
\]

For the unrestricted old profile, the residual
from BFC31 is also inside this edge expectation.
The edge marginal is not a product measure
and is not silently assigned the original
pair-model DSS theorem after its faces have
been integrated.

The new action is small and local on the
enlarged record, making BFC32 a concrete
next integration problem. The present note
does not complete that edge integration
or the bad-face-chart residual. Alternatively,
one may keep the enlarged retained variables:
BFC28 is then a complete exact conditional
module with unrestricted hard suppression.

## 10. Source and derivation record

- [WA](balaban-weighted-activity.md), Section 2:
  nearest-separator Gamma_x and the original
  open-cell ownership geometry.
- [BPC](balaban-posterior-chart.md), BPC2--BPC5:
  the original zero-source flags and unconditional
  joint parameter q_0 used in BFC7.
- [BCP](balaban-conditional-polymers.md), Section 2:
  the same fixed face-supported original flags.
- Fernandez and Procacci,
  [Cluster expansion for abstract polymer models:
  new bounds from an old approach](https://arxiv.org/pdf/math-ph/0605041),
  arXiv version 2, equations (2.7), (2.14)--(2.15):
  the adopted complex hard-core KP criterion
  and pinned absolute series bound.
- [BSL](balaban-suppression-locality.md):
  the separate hard boundary-uniqueness obstruction.

The additional edge retention, exact face product,
explicit finite-range strong retained reference,
two-color local chart with its true retained tail,
signed component factorization, explicit 43 criterion,
complete connected action, source-root output bound,
and canonical hard face kernel are derived above.
The old tau-only hard continuation and the original
critical non-Gaussian conformal-limit proposition
remain unresolved.
