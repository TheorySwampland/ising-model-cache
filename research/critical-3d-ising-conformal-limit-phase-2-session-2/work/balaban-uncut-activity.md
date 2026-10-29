# Local removal of large insertion cores

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`ab8d2bbfa87bde96c8da181ec60da16875abf0a5`, with this unit unchanged
after `0576d407b26890734014f58d8faff8e5e15fffc7`. The complete unit
ENTRY was reread. This is a forward author derivation, without an
independent proof audit or a solution of the original conformal-limit
problem.

## 1. The improvement and its scope

BER gives an exact local action for insertion cores of size at most
\(M\), and a full-window cutoff error of order \(|\Lambda|T_M\).
This note obtains a **local output cutoff bound independent of the
total candidate volume**, as well as a per-anchor pressure-increment
bound. The comparison retains every correlated family weight.

The central step is to augment the insertion family with the original
separator spins. Condition jointly on its large cores and the raw
spins on their face supports. The remaining small-core gas is then
defined over an ordinary pair kernel with raw pins. Its comparison
with the original cutoff gas uses contraction only of the latter.
No mass theorem is applied to a model conditioned just on hard bad
labels.

The cutoff parameter must still satisfy BER's finite-size contraction
conditions. Thus this does not establish a cutoff-uniform local action
at fixed cell size. It does strengthen finite-output approximation,
including on arbitrarily large candidate windows, and gives a local
finite-partition approximation to the uncut pressure increment.

## 2. Exact conditional object

Retain the original open-cell interiors \(\tau\), their true strong
law \(\nu_{\rm int}\), the conditional ordinary separator kernel
\(\mathcal K^\tau\), and the fixed zero-source retained-good set
\(G(\tau)\). Use the notation of BER2--BER8:
\[
 m=n+1,\qquad \Delta=6,\qquad \chi=105,\qquad \rho=2895/2956,
 \qquad
 \mathcal K^\tau(b_I)\le Q^{|I|}\quad(I\subset G(\tau)).
 \tag{BUA1}
\]
A polymer \(C\) is a nonempty 26-connected coarse-cell set; distinct
polymers in a family have coarse \(\ell^\infty\) distance at least
two. Their face supports \(\Gamma_C\) are therefore disjoint and
separated by at least \(m\) microscopic graph steps. Its anchor
\(a(C)\) is its lexicographically least cell.

For a finite candidate region \(\Lambda\), and any chosen allowed
anchor subset, the exact family weight is
\[
 W_\tau(\mathcal F)
   =z^{I(\mathcal F)}\mathcal K^\tau(b_{I(\mathcal F)}),
 \qquad I(\mathcal F)=\bigcup_{C\in\mathcal F}C\subset G(\tau),
 \qquad 0\le z_x\le Z_*.
 \tag{BUA2}
\]
The full and size-\(M\) family laws are denoted by
\(P_\Lambda^\tau\) and \(P_{\Lambda,M}^\tau\). Every family core
lies in \(\Lambda\); an allowed-anchor restriction changes only which
of those cores may occur. Identically impossible core events are
omitted. Put
\[
 \begin{split}
 \epsilon&=432\beta_c^2\chi n^2\rho^{m-2},
 &t&=Z_*Qe^{2\epsilon},\\
 B&=B_M(t)=\sum_{j=1}^M676^{j-1}t^j,
 &B_\infty&=\frac{t}{1-676t},\\
 T_M&=\sum_{j>M}676^{j-1}t^j
      =B_\infty(676t)^M,
 &676t&<1.
 \end{split}
 \tag{BUA3}
\]
The number of connected \(j\)-cell sets through a fixed cell is at
most \(676^{j-1}\), by the rooted traversal count used in BER.
For every possible compatible outside family, the complete insertion
ratio is at most \(t^{|C|}\), with no size restriction on \(C\).

## 3. A large-core raw-pin decomposition

The following augmented law has exactly the family marginal (BUA2):
\[
 \mathbb P_\Lambda^\tau(dS,d\mathcal F)
 =\frac{1}{Z_\Lambda^\tau}
      \mathcal K^\tau(dS)\,
      z^{I(\mathcal F)}b_{I(\mathcal F)}(S).
 \tag{BUA4}
\]
For a realized family, write
\[
 \mathcal L=\{D\in\mathcal F:|D|>M\},\qquad
 L=\bigcup_{D\in\mathcal L}D,\qquad
 Y=\Gamma_L.
 \tag{BUA5}
\]
Condition on \(\mathcal L\) and on the actual raw configuration
\(S_Y=y\). These are finite variables for every finite \(\Lambda\).
The conditional small family consists of cores of size at most
\(M\), compatible with \(\mathcal L\), with exact weight
\[
 z^{I(\mathcal S)}
   \mathcal K^\tau(b_{I(\mathcal S)}\mid S_Y=y).
 \tag{BUA6}
\]
The factors belonging to \(\mathcal L\) are constant under this
conditioning. Requiring that \(\mathcal L\) be the entire large
subfamily simply leaves the displayed small-core alphabet. It does
not impose absence of additional bad flags on the raw-spin model.

An active candidate \(C\) must be compatible with \(\mathcal L\)
and with the other small cores \(\mathcal S\). Hence
\(\Gamma_C\) has distance at least \(m\) from the entire union
\(Y\cup\Gamma_{I(\mathcal S)}\). Apply the original pair-kernel
ML7 to \(b_C\) and the nonnegative function
\({\bf1}_{\{S_Y=y\}}b_{I(\mathcal S)}\). The union form of
ML11 bounds its cross-ratio by \(2\epsilon|C|\). Therefore
\[
 z^C\mathcal K^\tau(b_C\mid S_Y=y,b_{I(\mathcal S)}=1)
    \le t^{|C|}.
 \tag{BUA7}
\]
This derives the pinned insertion bound directly in the original
kernel. It is not an inference that unconditional rarity survives
arbitrary raw pins. Candidate cores not separated from \(L\) are
forbidden rather than assigned (BUA7). All denominators for active
candidates are positive because the finite raw supports are disjoint
and the pair model has full support.

## 4. Relative sensitivity of a small insertion to distant raw pins

Fix a family consisting of a target small core and any other small
cores, all compatible with \(\mathcal L\). Choose \(a>0\) with
\(\rho e^{a/m}<1\), and set
\[
 \begin{split}
 S_a&=24\beta_c^2\Delta^2\chi n^2M
       e^{2aM+2a/m}
       \frac{(\rho e^{a/m})^{m-2}}{1-\rho e^{a/m}}<4,\\
 V_a&=24\beta_c^2\Delta^2\chi n^2M
       e^{a(M+1)+2a/m}
       \frac{(\rho e^{a/m})^{m-2}}{1-\rho e^{a/m}},\\
 J_a&=V_a\left(1+
             \frac{e^{S_a}S_a}{4(1-S_a/4)}\right).
 \end{split}
 \tag{BUA8}
\]
Here \(S_a\) is BER11, while \(V_a\) controls the full union
of large-core raw pins.

To verify the latter bound, let \(A_i=\Gamma_{C_i}\) for a
small core anchored at \(x_i\). For endpoints \(u,v\) of edges
leaving \(A_i,Y\), respectively, the face-box geometry gives
\[
 d_\infty(x_i,L)
       \le M+1+2/m+d_D(u,v)/m.
 \tag{BUA9}
\]
Indeed a cell of \(C_i\) is at distance at most \(M-1\)
from \(x_i\), each face support contributes at most one coarse
cell length, and the two outgoing edges contribute \(2/m\).
Use this inequality in the exact ML4 boundary sum. Endpoint
multiplicity over the whole union \(Y\) is at most \(\Delta\),
independently of its size. The same distance-shell sum as ML29 yields
\[
 k_i(Y):=K(A_i,Y)
       \le V_a e^{-a d_\infty(x_i,L)}.
 \tag{BUA10}
\]
For \(L=\varnothing\), all these quantities are zero.

Here is the relative marked comparison needed to pass through the
other small hard cores. Integrate every separator spin except their
raw supports and \(Y\), and multiply each other small-core factor
by its event indicator. For two raw configurations \(y,y'\),
the resulting raw-small-core conditional kernels have common product
support. Their same-record discrepancies obey
\[
 b_i^{\rm raw}\le \tanh(k_i(Y)/4)\le k_i(Y)/4.
 \tag{BUA11}
\]
This follows from the pair-kernel four-weight cross-ratio before
normalizing any hard mark. Interdependence among small raw cores has
coefficients \(C_{ij}^{\rm raw}\le K_{ij}/4\), even with these
raw pins. Its weighted row is at most \(S_a/4<1\). The finite
coupling of ML15--ML16 therefore bounds raw-core disagreements by
\(D^{\rm raw}k(Y)/4\), where
\(D^{\rm raw}=(I-C^{\rm raw})^{-1}\).

For completeness, the rare target denominator cancels as follows.
Let \(g_i^y\) be the conditional expectation of its target event
given the other raw small cores and \(Y=y\). Pointwise,
\(e^{-k_i(Y)}g_i^{y'}\le g_i^y\le e^{k_i(Y)}g_i^{y'}\).
By ML20, if \(q_i=\inf g_i^{y'}>0\), then
\[
 \operatorname{osc}_j g_i^{y'}
   \le q_i e^{S_a}(1-e^{-K_{ij}}).
 \tag{BUA12}
\]
Couple the two raw-core laws, telescope the expectation of
\(g_i^{y'}\), and divide its change by the lower bound \(q_i\).
The direct conditional change contributes \(k_i(Y)\). With
\(E_{ij}=1-e^{-K_{ij}}\), this gives
\[
 \left|\log\mathcal K^\tau(b_{C_i}\mid y,b_{I(\mathcal S)})
       -\log\mathcal K^\tau(b_{C_i}\mid y',b_{I(\mathcal S)})\right|
 \le k_i(Y)+\frac{e^{S_a}}4(E D^{\rm raw}k(Y))_i
 \le J_a e^{-a d_\infty(x_i,L)}.
 \tag{BUA13}
\]
The last inequality uses the triangle inequality for distance to
\(L\), the weighted row bound
\(\|ED^{\rm raw}\|_a\le S_a/(1-S_a/4)\), and (BUA10).

The same bound compares a pinned expectation with the unpinned
expectation under the other small hard marks: the latter is a positive
mixture over \(y'\), and (BUA13) bounds the ratio of every pair of
terms. Thus (BUA13) applies to the exact small-polymer insertion ratio
in (BUA6) relative to the unpinned ratio at the same outside small
family. The tiny value of the target bad-event probability has not
entered any denominator bound.

## 5. Comparison using only the original cutoff contraction

Let \(C^{\rm anc}\) and \(\kappa_s\) be the deterministic
anchor comparison matrix and its weighted row from BER15--BER16.
Choose \(0<s<a\) and assume
\[
 \kappa_s<1,\qquad
 D^{\rm anc}=(I-C^{\rm anc})^{-1}.
 \tag{BUA14}
\]
The comparison is always against the **unpinned** cutoff law
\(P_{\Lambda,M}^\tau\). Its contraction is the only anchor
contraction invoked below.

At a fixed outside small family supported by (BUA6), first remove
from the unpinned anchor kernel all candidates incompatible with
\(\mathcal L\). The removed probability is at most
\(B\,{\bf1}_{\{d_\infty(x,L)\le M\}}\), by the insertion
bound and the fact that an \(M\)-cell core has radius at most
\(M-1\) about its anchor. On the common remaining alphabet,
(BUA7) bounds both occupied weights by \(t^{|C|}\), while
(BUA13) bounds their logarithmic ratio. The vacancy interpolation
BER9 therefore proves the same-record discrepancy bound
\[
 b_x(L)\le B\left[
       {\bf1}_{\{d_\infty(x,L)\le M\}}
       +J_a e^{-a d_\infty(x,L)}\right].
 \tag{BUA15}
\]

Run coupled finite anchor heat baths for the original cutoff law
and (BUA6). Both have a vacant state at every anchor and every
supported small family can be reached from the empty family. A
stationary coupling exists. In comparing its two conditional kernels,
first change the outside configuration inside the unpinned kernel,
then compare with the pinned kernel at the pinned configuration.
The first step is bounded by \(C^{\rm anc}\); the second by
(BUA15). Thus
\[
 d_x(L,y)\le (D^{\rm anc}b(L))_x.
 \tag{BUA16}
\]
No extension of the pinned kernel to incompatible outside families
is needed. No contraction of that kernel is asserted. The compatible
removal-then-addition path needed for the first step is precisely the
one used in BER15, with its explicit factor two.

One useful spatial profile follows immediately:
\[
 d_x(L,y)\le
 \frac{B(e^{sM}+J_a)}{1-\kappa_s}
       \sum_{z\in L}e^{-s\|x-z\|_\infty}.
 \tag{BUA17}
\]
This is a bound for each fixed large-core geometry and every supported
raw configuration on it. It keeps the spatial location of the large
cores, rather than paying the whole candidate volume.

## 6. Actual-law averaging of the large-core defect

Removing a specified large core from a family in the full exact gas
is injective, and its insertion ratio is at most \(t^{|D|}\).
Consequently, under the actual marginal of (BUA4),
\[
 P_\Lambda^\tau(D\in\mathcal L)\le t^{|D|},\qquad
 P_\Lambda^\tau(z\in L)\le T_M,\qquad
 P_\Lambda^\tau(\exists D\in\mathcal L:a(D)=x)\le T_M.
 \tag{BUA18}
\]
The rooted animal count in (BUA3) proves both sums. These bounds
are used before conditioning on the raw pins; there is no claim
that the marginal law of \(\mathcal L\) given those pins obeys
the same estimate.

Define the finite lattice sum
\[
 \mathcal V(a)=\sum_{z\in\mathbb Z^3}e^{-a\|z\|_\infty}
  =1+\frac{24e^{-a}(1+e^{-a})}{(1-e^{-a})^3}
      +\frac{2e^{-a}}{1-e^{-a}},\qquad
 H_M=(2M+1)^3+J_a\mathcal V(a).
 \tag{BUA19}
\]
From (BUA15), (BUA18), and a union bound over coarse cells,
\(\mathbb E b_x(L)\le BT_M H_M\). Average (BUA16), using
the unweighted row \(\sum_yD^{\rm anc}_{xy}\le(1-\kappa_0)^{-1}\).
This compares the local small-core part of the actual full family
with the cutoff family. At anchor \(x\), adding back the possible
large anchored core costs at most a further \(T_M\). Therefore
for every finite set \(A\) of anchors,
\[
 \boxed{
 \left\|P_\Lambda^\tau|_A-P_{\Lambda,M}^\tau|_A\right\|_{\rm TV}
 \le |A|\,\Theta_M,
 \qquad
 \Theta_M=T_M\left(1+\frac{BH_M}{1-\kappa_0}\right).
 }
 \tag{BUA20}
\]
The cutoff state space is embedded in the full anchor alphabet by
assigning zero probability to larger cores. The bound is uniform in
\(\Lambda\), all allowed-anchor patterns, all retained records,
and the prescribed fugacity box. It may of course be capped by one.
It contains the size of the requested output \(A\), not the total
candidate volume.

The proof applies to local bounded functions by the usual coupling
inequality. It also applies after any common channel of the retained
anchor output. A channel that reads arbitrary distant anchors is not
a local output for this statement.

## 7. Local pressure increment of the uncut exact gas

Use the same fixed lexicographic anchor prefix as BER19. Let
\(A_x\) and \(A_{x,M}\) denote the full and cutoff exact pressure
increments. Each is the negative logarithm of the respective anchor
vacancy probability. The full insertion bound in (BUA3) gives
\(p_0\ge(1+B_\infty)^{-1}\), while the cutoff has the stronger
\((1+B)^{-1}\) bound. Taking \(A=\{x\}\) in (BUA20) yields
\[
 \boxed{
 |A_x-A_{x,M}|\le (1+B_\infty)\Theta_M.
 }
 \tag{BUA21}
\]
There is no sign assertion for the difference of individual
increments. Positivity of the total partition-function cutoff error
does not make every lexicographic increment monotone.

The uncut local hard-core reference has the same conclusion with
\(J_a=0\): after conditioning on its large family there are only
the geometric exclusions, and its small-core reference contraction
is bounded by the same larger BER matrix. Write its pressure
increments as \(\widehat A_x,\widehat A_{x,M}\), and set
\[
 \widehat\Theta_M
 =T_M\left(1+\frac{B(2M+1)^3}{1-\kappa_0}\right),
 \qquad
 \Delta_M=(1+B_\infty)(\Theta_M+\widehat\Theta_M).
 \tag{BUA22}
\]
Its activities and insertion ratios are no greater than
\(t^{|C|}\), by BER. For the exact uncut pressure remainder
increment \(d_x=A_x-\widehat A_x\),
\[
 |d_x-d_{x,M}|\le\Delta_M,
 \qquad
 |d_x-d_{x,M,k}^{\rm loc}|\le\Delta_M+E_{M,k}.
 \tag{BUA23}
\]
Here \(d_{x,M,k}^{\rm loc}\) and \(E_{M,k}\) are the finite
partition approximation and explicit error in BER28--BER29. Their
retained-spin support is the same finite neighborhood of radius
\(2k+M+r+2\). Equation (BUA23) is an approximation to the
**uncut** correlated pressure increment with an error independent
of the total volume. It does not identify that finite approximation
with an exact uncut interaction.

For any scale sequence for which the BER conditions hold and
\(\Delta_M+E_{M,k}\to0\), this supplies local convergence to the
uncut increment. The explicit sufficient small-output criterion is
\[
 |A|T_M\left(1+\frac{B[(2M+1)^3+J_a\mathcal V(a)]}
                         {1-\kappa_0}\right)\longrightarrow0.
 \tag{BUA24}
\]
It can be used even when \(|\Lambda|T_M\) does not tend to zero.

## 8. True local fugacity response

For \(z_x>0\), differentiating the exact finite family sum gives
the insertion-density response
\[
 z_x\partial_{z_x}\log Z_\Lambda^\tau
       =P_\Lambda^\tau\{x\in I(\mathcal F)\}.
 \tag{BUA25}
\]
The derivative keeps the original flags, good chart, and all other
fugacities fixed. The same formula holds for the cutoff gas. A
core of size at most \(M\) containing \(x\) has its anchor in
\(N_{M-1}^\infty(\{x\})\); the event that a larger core contains
\(x\) has probability at most \(T_M\), by (BUA18). Therefore
\[
 \left|z_x\partial_{z_x}\log Z_\Lambda^\tau
       -z_x\partial_{z_x}\log Z_{\Lambda,M}^\tau\right|
 \le T_M+(2M-1)^3\Theta_M.
 \tag{BUA26}
\]
At \(z_x=0\), the logarithmic-fugacity response is defined by
its continuous zero limit. This controls the response of the actual
uncut correlated pressure, with no total-volume factor. It is a
response to the fixed auxiliary insertion fugacity; it is not a
claim about the original magnetic susceptibility or a change of the
strong retained law.

## 9. Retained law and remaining restriction

Every bound above is conditional on the same retained interior
record and uniform in that record. Thus it survives integration
against **one common retained probability law**, including the
actual retained marginal of a full augmented model. One can retain
that marginal exactly and replace only its conditional insertion
law on a specified output.

If instead the retained law is separately renormalized by
\(Z_\Lambda^\tau\) and by \(Z_{\Lambda,M}^\tau\), the two
retained distributions differ. Their comparison still requires a
budget for that change. BER42 provides the uniform extensive
log-partition bound \(|\Lambda|T_M\); the conditional local bound
(BUA20) alone does not remove this retained-law cost.

At fixed \(n,Q\), sending \(M\to\infty\) still violates the
worst-case small-core estimates \(S_a<4\) or \(\kappa_s<1\)
at fixed positive rates. The new argument treats a realized large
core as an exact raw boundary and pays its probability afterwards;
it does not give an unbounded-core contraction that is uniform in
all hard outside families. A fixed-scale exact local interaction
for the full insertion gas remains open on this route.

The original strong critical retained law is never replaced by a
product distribution. Critical cross-scale closure, the fixed
power normalization, and the non-Gaussian conformal-limit theorem
are not consequences of these fixed-scale estimates.

## Source and derivation record

* [balaban-exact-remainder.md](balaban-exact-remainder.md),
  BER2--BER18: the exact family definition, insertion bound,
  compatible anchor coupling, and its finite-size contraction;
  BER19--BER29: vacancy pressure increments and their finite local
  approximation; BER40--BER42: the previous whole-window cutoff
  estimate and positive pressure bound.
* [balaban-marked-locality.md](balaban-marked-locality.md),
  ML4--ML7 and ML11: complete raw-support cross-ratios and the
  simultaneous union boundary estimate; ML14--ML23: finite raw-core
  coupling and the rare-denominator cancellation; ML28--ML29:
  weighted geometric boundary sums.
* [balaban-conditional-polymers.md](balaban-conditional-polymers.md),
  BCP13--BCP17: complete conditional insertion ratios and the
  local positive reference activities.

The augmented raw-pin decomposition, its separated insertion bound,
the raw-boundary relative sensitivity, one-sided reference coupling,
and local large-core removal estimates are derived here. No new
published mixing theorem is imported for a hard posterior.
