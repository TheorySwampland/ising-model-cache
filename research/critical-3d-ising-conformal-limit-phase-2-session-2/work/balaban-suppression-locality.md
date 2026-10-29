# Surface locality of the dense signed and hard-suppression pressure

Date: 2026-10-29 (UTC). Forward continuation from main
acebc241cb3cc1fc21336081b420549786dfc6c3, after this unit's
3d11196 batch. The complete ENTRY and root guide were reread.
The finite avoidance theorem BSI is adopted unchanged. This note
derives a new geometric pressure cut and records precisely why it
does not yet give the connected signed action.

## 1. Completed result and remaining distinction

Dense signed flag factors, with arbitrary negative exponents and
hard good-flag constraints, have a pressure approximation by exact
finite local patches. The error is a surface term, uniformly in
the magnitude of every negative exponent and the total number of
far factors.

There are two useful forms. A whole local insertion pressure,
against any finite far signed background, differs from its free
separator-patch pressure by at most a surface cost. Tiling a large
region then approximates its pressure per coarse cell to error
O((beta_c n+c_*)/L), where L is the tile side and c_* is a
saturated one-factor deletion cost. This proves existence and
finite-patch approximation of the pressure density in a stationary
retained environment, including hard suppression.

The result is weaker than an exponentially local connected
interaction. Its surface error is extensive on a surface, rather
than small for an individual observable deep inside a large box.
It gives neither complete-spin mixing nor a summable signed
Gibbs action. Those conclusions remain open for the original
dense hard factors.

## 2. Fixed-record law and a saturated deletion budget

Fix the complete retained interior record tau and its original
ordinary separator pair kernel K^tau. Keep the original good
region G(tau), flags b_x, and separator period m=n+1, n>=2.
The hidden supports obey

\[
\Sigma_m=\{i:\text{some coordinate of }i\text{ lies in }m\mathbb Z\},
\qquad
\Gamma_x\subset mx+[0,m]^3,\qquad |\Gamma_x|\le6n^2.
\tag{BSL1}
\]

All fields of K^tau are the actual retained-spin fields. No
retained distribution is changed in the conditional statements.

For a finite factor set Lambda, take an extended real profile
a_x in [-infinity,U], with a_x=0 off G(tau), and define

\[
\begin{gathered}
W_\Lambda=\prod_{x\in\Lambda}w_x,\qquad
w_x=
\begin{cases}
e^{a_xb_x},&a_x>-\infty,\\
1-b_x,&a_x=-\infty,
\end{cases}\\
P_\Lambda^\tau=\log K^\tau(W_\Lambda).
\end{gathered}
\tag{BSL2}
\]

Thus every negative factor is exactly a BSI soft gate with
s_x=1-exp(a_x), or its hard endpoint. Positive and negative
factors placed at the same center can first be combined into
their net exponent, with a hard factor taking precedence.

Use the original BSI constants

\[
\begin{gathered}
p_0=\delta e^{\eta+2\epsilon+27U},\qquad
p_0\le p(1-p)^{26},\qquad 0<p<1,\\
\epsilon=432\beta_c^2\chi n^2\rho^{m-2},\qquad
\eta=432\beta_c^2\chi n^2\rho^{mr-2},\\
\chi=105,\qquad \rho=2895/2956,\qquad
c_-=-\log(1-p),\qquad c_*=\max\{pU,c_-\}.
\end{gathered}
\tag{BSL3}
\]

The convenient BSI sufficient condition p_0<=1/104 with
p=2p_0 is allowed. The all-zero-risk case is immediate.

BSI proves that every finite normalizer in BSL2 is positive.
It also bounds the good-site bad probability by p in every
intermediate signed model whose positive exponents are at most U.
Consequently, for every subset D of Lambda,

\[
\boxed{
|P_\Lambda^\tau-P_{\Lambda\setminus D}^\tau|
\le c_*|D|,
\qquad
|P_\Lambda^\tau|\le c_*|\Lambda|.
}
\tag{BSL4}
\]

Here deleting a factor means replacing its exponent by zero.
For a positive exponent, integrate the derivative
partial_(a_x)P=K_a^tau(b_x)<=p from zero to a_x<=U.
For a negative exponent, BSI15 bounds its entire hardening cost
by c_-, independently of its magnitude. Delete the factors
one at a time and use the triangle inequality. Each intermediate
model has the same good chart and amplitude cap.

For a finite negative exponent, the sharper deletion cost is
-log(1-p+p exp(a_x)); it becomes c_- at the hard endpoint.
The common c_* is chosen only to simplify the geometry.
BSL4 is a bound in the actual mixed signed measure, not a
termwise estimate of a signed insertion expansion.

## 3. Ownership geometry and the exact separator interface count

For a coarse set B define the raw separator ownership region

\[
S_x=\Sigma_m\cap\bigl(mx+\{0,\ldots,m-1\}^3\bigr),
\qquad U_B=\bigcup_{x\in B}S_x.
\tag{BSL5}
\]

Take a coarse cube B=z+{0,...,L-1}^3, L>=2. Its raw ownership
cube has side mL. A face of this cube has exactly

\[
\boxed{\quad e_{\rm face}(L)=(2m-1)L^2\quad}
\tag{BSL6}
\]

ordinary separator bonds crossing it.

For example, at its upper first-coordinate face the inside
endpoint has first coordinate m(z_1+L)-1, while the outside
endpoint lies on the plane with first coordinate m(z_1+L).
The inside endpoint belongs to the separator exactly when at
least one of its two transverse coordinates is a multiple of m.
Among the (mL)^2 transverse pairs, ((m-1)L)^2 have neither
coordinate a multiple of m. Their difference is BSL6.
The same count holds at every face. A nearest-neighbor bond
crosses only one face, so edges and corners cause no repeated
count. In particular,

\[
|\partial_eU_B|=6(2m-1)L^2.
\tag{BSL7}
\]

This is order n L^2. Counting all boundary separator vertices
as though each carried an outgoing bond would give a weaker
order n^2 L^2 bound. At these ownership cuts, most plane-face
vertices have no separator neighbor across the cut.

The one-sided support box in BSL1 also gives

\[
\begin{gathered}
B^-:=z+\{0,\ldots,L-2\}^3,\qquad
\widehat B:=z+\{-1,\ldots,L-1\}^3,\\
x\in B^-\ \Longrightarrow\ \Gamma_x\subset U_B,\qquad
x\notin\widehat B\ \Longrightarrow\ \Gamma_x\cap U_B=\varnothing,\\
|B\setminus B^-|=L^3-(L-1)^3\le3L^2,\qquad
|\widehat B\setminus B^-|=6L^2+2.
\end{gathered}
\tag{BSL8}
\]

These are conservative support tests. A particular Gamma_x can
be smaller than its bounding box, which can only reduce the
number of necessary deletions.

## 4. Finite-energy cutting with hard weights

Let C be any finite set of original separator bonds and put
E_C(S)=sum_(ij in C)J_ij S_iS_j. Remove exactly these bonds,
keeping every retained field. The resulting law is the finite
change of measure

\[
K^{\rm cut}(dS)=
\frac{e^{-E_C(S)}K^\tau(dS)}
     {K^\tau(e^{-E_C})},
\qquad |E_C|\le\sum_{e\in C}J_e.
\tag{BSL9}
\]

The density and its reciprocal are strictly positive and
bounded, even in the original infinite separator volume.
Thus a nonnegative finite-support weight W has positive
expectation under K^cut exactly when it does under K^tau.
For every such W,

\[
\boxed{
\left|\log K^\tau(W)-\log K^{\rm cut}(W)\right|
\le2\sum_{e\in C}J_e\le2\beta_c|C|.
}
\tag{BSL10}
\]

Indeed, the ratio of the two expectations is
K^cut(W e^(E_C))/(K^cut(W)K^cut(e^(E_C))).
Both normalized expectations of e^(E_C) lie between
exp(-sum_C J_e) and exp(sum_C J_e). No positive lower
pointwise bound on W is used. In particular, a hard weight
can vanish on most spin configurations.

If C contains every bond leaving each of finitely many disjoint
ownership boxes, the original pair Markov property makes their
spins independent in K^cut. Inside each box the law is its
ordinary free separator kernel K_B^(tau,0): all original
retained fields and internal separator bonds are kept, while
separator bonds crossing the box boundary are omitted.

This also proves positivity of the finite hard patch
normalizers used below. The uncut hard product has positive
expectation by BSI. After the finite cut it remains positive by
BSL9. Its factorization is a finite product of nonnegative patch
expectations, so every participating patch expectation is
strictly positive. There is no appeal to a chart assumed valid
after arbitrary raw boundary pins.

## 5. Local pressure against an arbitrary far signed background

For the cube B and a finite global factor set Lambda, split its
centers as

\[
I_B=\Lambda\cap B^-,
\qquad C_B=\Lambda\cap(\widehat B\setminus B^-),
\qquad O_B=\Lambda\setminus\widehat B.
\tag{BSL11}
\]

Define the complete local insertion pressure and its exact free
patch computation by

\[
\Delta_B^\tau(\Lambda)
=P_\Lambda^\tau-P_{O_B}^\tau,
\qquad
\Pi_B^\tau=\log K_B^{\tau,0}\prod_{x\in I_B}w_x.
\tag{BSL12}
\]

The far factors O_B can be arbitrarily numerous, have arbitrary
allowed negative amplitudes, and include hard constraints. Then

\[
\boxed{
|\Delta_B^\tau(\Lambda)-\Pi_B^\tau|
\le c_*(6L^2+2)+12\beta_c(2m-1)L^2.
}
\tag{BSL13}
\]

**Proof.** First delete C_B in the actual global signed model.
By BSL4 this changes Delta_B by at most c_*|C_B|.
All remaining factors in I_B are supported inside U_B, while
every factor in O_B is supported outside.

Cut the bonds C=partial_e U_B. Under K^cut, the interior law
is K_B^(tau,0) and is independent of the outside. Consequently
the pressure increment with no crossing factors is exactly
Pi_B in the cut law. More explicitly, its uncut increment
minus Pi_B is

\[
\log
\frac{K^{\rm cut}_{W_{I_B}W_{O_B}}(e^{E_C})}
     {K^{\rm cut}_{W_{O_B}}(e^{E_C})},
\tag{BSL14}
\]

where the subscripts mean actual normalized positive tilts.
Its absolute value is at most 2 sum_C J_e. All denominators
are positive by BSI and finite-energy equivalence. This direct
ratio pays the cut once; separately bounding the two normalized
pressures would unnecessarily double the constant.
Insert BSL7 and BSL8. End of proof.

BSL13 removes the total far volume from the local insertion
pressure error. The price is the surface of the observation
box. Dividing by L^3 gives a vanishing error at fixed n as
L tends to infinity. It does not say that changing a factor
far from a fixed single target has an exponentially small
effect on that target.

## 6. Tiling approximation with explicit constants

Let Lambda_N={0,...,N-1}^3 and suppose N is a multiple of L.
Tile it by M^3 coarse cubes of side L, M=N/L. Factors absent
from the desired profile are represented by a_x=0. Retain
within each tile only the centers in B^-.

The number of deleted seam centers is exactly

\[
D_{N,L}=N^3-M^3(L-1)^3
       =N^3\left[1-\left(1-\frac1L\right)^3\right]
       \le\frac{3N^3}{L}.
\tag{BSL15}
\]

Cut every separator bond between tiles and every separator
bond from their union to its exterior. There are
3(M-1)M^2 internal tile faces and 6M^2 outer faces.
The exact number of distinct cut bonds is therefore

\[
\boxed{
E_{N,L}=3(M+1)M^2(2m-1)L^2
       =3(2m-1)\left(\frac{N^3}{L}+N^2\right).
}
\tag{BSL16}
\]

After deletion and cutting, all factors are internal to their
tiles and their partition function factorizes exactly.
Equations BSL4 and BSL10 prove

\[
\boxed{
\left|
\frac{P_{\Lambda_N}^\tau}{N^3}
-\frac1{N^3}\sum_{B\ {\rm tile}}\Pi_B^\tau
\right|
\le\frac{3c_*}{L}
+6\beta_c(2m-1)\left(\frac1L+\frac1N\right).
}
\tag{BSL17}
\]

Every Pi_B is a finite local separator calculation, with all
retained fields in that patch left exact. Hard weights are
allowed, and their amplitudes do not occur in the error.

The count BSL16 was also directly enumerated on small separator
boxes at (m,L,N)=(3,1,1),(3,2,2),(3,2,4),(4,2,4),(3,3,6).
The respective cut counts were 30,120,720,1008,1620, matching
the formula. This is a check of the new interface geometry;
no inherited mass or chart certificate was rerun.

## 7. Which supports the seam count covers

The sharper three-face seam count BSL15 uses exactly the
one-sided hidden support Gamma_x subset mx+[0,m]^3.
A coefficient a_x(tau) can depend on a larger finite retained
neighborhood without changing that hidden support at fixed tau.
It increases the retained dependence range of Pi_B, but does
not increase either BSL15 or BSL16.

For a genuinely different hidden factor supported on
U_(N_R(x)), the same three-face count is not valid. The purely
geometric version is as follows. If L>=2R+1, retain only centers
whose sup-norm distance from the complement of the tile exceeds
R. Per tile, the number of discarded centers is at most

\[
L^3-(L-2R)^3\le6RL^2.
\tag{BSL18}
\]

For a local insertion cut, the corresponding near shell has
at most

\[
(L+2R)^3-(L-2R)^3=12RL^2+16R^3
\tag{BSL19}
\]

centers. The separator bond count is unchanged. Thus a separate
uniform deletion cost c_R for those factors would give the
analogue of BSL17 with 3c_* replaced by 6Rc_R.

This is a conditional geometric extension, not an automatic
hard-gate theorem for arbitrary local functions. BSI proves
the needed saturated deletion cost for the original scalar
flag factors in BSL2. Arbitrary enlarged-support hard constraints
would need their own positivity and deletion proof.

## 8. Stationary retained environments and pressure density

The pressure-density statement has the following precise
environment assumptions. An environment omega consists of:

* the complete retained interior record tau;
* the coefficient profile a_x, with values in [-infinity,U],
  zero outside the original G(tau);
* the fixed original flags, geometry, and common constants
  satisfying BSL3.

Coarse translations act simultaneously on tau and the profile.
Let nu be any probability law on these environments that is
stationary under every coarse translation. No independence,
mixing, uniqueness, or critical exponent is assumed for nu.
For the original model, nu can be its true retained marginal
with a translation-covariant finite-range coefficient rule.
If a_x is not determined locally from tau, the conclusion
still concerns a local function of the enlarged environment;
it is then not a local function of tau alone.

Write Pi_L(omega) for the free patch pressure of the cube
{0,...,L-1}^3 with its internal centers {0,...,L-2}^3.
If the coefficient rule has finite retained range, Pi_L is
measurable in a finite retained neighborhood of that cube.
It includes the retained spins contributing fields to its
boundary separator sites, which can lie just outside the cube.

The boundedness needed for spatial averages follows without
asserting a free-boundary good chart:

\[
|\Pi_L(\omega)|
\le c_*(L-1)^3+12\beta_c(2m-1)L^2.
\tag{BSL20}
\]

Apply BSL4 to these internal factors in the original global
kernel, then BSL10 to the six faces of the single cube.

Set

\[
C_{\rm surf}=3c_*+6\beta_c(2m-1).
\tag{BSL21}
\]

Stationarity and BSL17 imply that the mean pressure density
exists and is approximated by a finite local expectation:

\[
\boxed{
\begin{gathered}
\mathfrak p(\nu)
=\lim_{N\to\infty}
\frac1{N^3}\int P_{\Lambda_N}^\tau\,d\nu,\\
\left|\mathfrak p(\nu)
-\frac1{L^3}\int\Pi_L\,d\nu\right|
\le\frac{C_{\rm surf}}{L}.
\end{gathered}}
\tag{BSL22}
\]

To see existence, first let N tend to infinity through
multiples of L in BSL17. The mean of the tile sum per cell is
exactly nu(Pi_L)/L^3 by stationarity. For general N, removing
the remaining boundary strip of width less than L costs at
most 3c_*LN^2. BSL4 also bounds the normalization change
between N^3 and the smaller cube volume. Thus the same
limsup and liminf bounds hold for all N. Their difference
is at most 2 C_surf/L for every L, and hence is zero.

There is also an almost-sure version. For each tiling offset
z in {0,...,L-1}^3, use only the complete L-cubes inside
Lambda_N. The omitted outer strips contain at most 6LN^2
centers. The rectangular version of the face count is at
most 3(2m-1)(N^3/L+N^2). Average the resulting inequalities
over the L^3 offsets. Every admissible cube anchor y occurs
exactly once in this average. For N>=2L, this gives

\[
\begin{aligned}
\left|
\frac{P_{\Lambda_N}^\tau(\omega)}{N^3}
-\frac1{N^3}
 \sum_{y\in\{0,\ldots,N-L\}^3}
       \frac{\Pi_L(T_y\omega)}{L^3}
\right|
\le
\frac{C_{\rm surf}}{L}
+\frac{6c_*L+6\beta_c(2m-1)}{N}.
\end{aligned}
\tag{BSL23}
\]

The ordinary multiparameter ergodic theorem applies to the
bounded local observable Pi_L/L^3. Let script I be the
translation-invariant sigma field of nu. On a common event
of probability one, for every integer L the spatial average
in BSL23 tends to nu(Pi_L/L^3 | script I). Hence the limsup
and liminf of the conditional pressure density differ by at
most 2 C_surf/L for every L. They agree. The resulting limit
obeys

\[
\boxed{
\begin{gathered}
\mathfrak p(\omega)
=\lim_{N\to\infty}N^{-3}P_{\Lambda_N}^\tau(\omega)
\quad\text{almost surely},\\
\left|
\mathfrak p(\omega)
-\nu\!\left(\Pi_L/L^3\mid\mathcal I\right)(\omega)
\right|
\le C_{\rm surf}/L.
\end{gathered}}
\tag{BSL24}
\]

If nu is ergodic, this limit is the constant mathfrak p(nu).
Otherwise it can depend on the stationary component.
The uniform bound |P_(Lambda_N)|/N^3<=c_* also gives L1
convergence. These are properties of the conditional signed
pressure evaluated on the stationary retained environment.
They do not replace the retained law by a product law or
construct an infinite reweighted critical retained state.

## 9. Why this is not yet a signed connected action

BSL13 and BSL17 pay for the factors crossing a cut by deleting
them before removing ordinary bonds. BSI makes that deletion
cost finite even at hard amplitude. It is not necessary to
claim rare flags after pinning a raw boundary, or to estimate
an inverse probability of a complete good shell.

The method cannot be silently converted into the exponential
action used for the positive model. At a dyadic scale L the
available correction per box is order L^2. A telescope over
larger boxes may approximate pressure per volume, but those
corrections do not have an absolutely summable interaction
norm at a fixed site. Nor does differentiation of a uniform
surface pressure bound give spatial decay of individual
source derivatives.

The attempted rooted inclusion-exclusion route has a specific
unpaid step. Expanding neighboring suppressions of a bad
cluster is exact, and BSI bounds the resulting real avoidance
denominators. The remaining remote weight can still be used
as a positive selection in the original pair law. However,
these facts alone do not control the sum of connected signed
coefficients or prove that all terms reaching a distant set
receive one small factor per connecting step. An all-orders
connected estimate or a new positive coupling representation
is still needed. The surface theorem does not stand in for it.

There is a further obstruction to a generic raw-boundary
argument. Even a product base measure can have arbitrarily
rare local forbidden events whose hard conditioning has
frozen boundary phases. Let X_i be independent Bernoulli(r)
variables on the line, 0<r<1/2, and set

\[
b_i=\mathbf1_{\{X_i=1,\ X_{i+1}=0\}}.
\tag{BSL25}
\]

Adjacent bad events are incompatible, and nonadjacent events
have disjoint supports. Thus every finite set I satisfies

\[
\mathbb P(b_i=1\text{ for all }i\in I)
\le[r(1-r)]^{|I|}.
\tag{BSL26}
\]

The original measure has exact independence away from overlap,
and r(1-r) can satisfy an arbitrarily strict local-lemma
criterion. Hard suppression forbids every descent 1 to 0.
In a finite interval, boundary values one at both ends force
all its values to be one; boundary values zero at both ends
force all values to be zero. The infinite all-one and all-zero
configurations therefore give two frozen hard-constraint DLR
states.

This is not the original flag model and does not disprove
canonical factor-exhaustion locality for that model. It shows
why a proof using only massive-pair geometry and rare local
hard flags cannot assert arbitrary-raw-boundary uniqueness in
general. Special properties of the original flags, or a
canonical-state argument that does not require such uniqueness,
would have to do additional work.

## 10. Source and derivation record

- [BSI](balaban-signed-insertion.md), BSI9--BSI16:
  positivity, conditional bad probability, and saturated
  deletion cost under arbitrary finite soft and hard gates.
- [BCL](balaban-core-localization.md), BCL2--BCL5, and
  [BNK](balaban-nonlinear-kernel.md), BNK1:
  ownership cubes and the original one-sided face-support box.
- [BIS](balaban-insertion-stability.md), BIS2--BIS11:
  provenance of the positive-background p_0 entering BSI.
- [BPG](balaban-core-propagation.md):
  the separate positive connected-pressure locality theorem,
  which has not been extended to hard suppression here.

The new parts are the saturated signed deletion estimate,
exact separator interface count, hard-positive finite-energy
cut, surface-local insertion pressure, local-patch pressure
approximation, and stationary conditional-pressure theorem.
The connected signed pressure action and the original
non-Gaussian conformal-limit proposition remain unresolved.
