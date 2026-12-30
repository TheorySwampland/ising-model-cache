# Exposed neighbors still need collective source amplitude

Date: 2026-10-30 (UTC). Read baseline:
`main@6a41cfee1244e2ca767db896370cc0484056e14f`.
The complete unit ENTRY and the current unit-4 CE and KC notes
were read. This note derives new consequences of their exact
original-current identities. It does not change another unit's
files, reprove its switching input, or rerun its checker.

## 1. Result and the boundary of the obstruction

Unit 4's [paid neighbor-exposure theorem][CE] supplies exposed
original-row mass under the unchanged sourced-plus-vacuum current
law. Its remaining contact estimate subtracts an upper bound for
the loss of source rows in the actual free complement. The new
finding is that **this particular upper bound is necessarily too
large**: the exact same current identities force

\[
 \boxed{\quad
 \frac{10}{t}\mathcal L_T\ge4E_QR_T,
 \qquad t=\tanh\beta.
 \quad}
 \tag{EA1}
\]

Consequently CE28's displayed right-hand side is negative whenever
its original-row reference is nonzero. Its proposed sufficient
scalar-budget premise cannot be paid. Keeping CE14's earlier,
uncontracted row-loss upper bound also fails on the current critical
coupling enclosure. This is a limitation of those two subtractions,
not a lower bound on the actual row loss, and it does not disprove
the exposure theorem, a contact floor, or a Binder floor.

There is a second, complementary limitation. In the explicit
local pattern used to prove CE16, the two surviving neighbors
are in fact isolated vertices of the actual free complement.
Their free-FK clusters are distinct singletons, but their source
rows are only their original microscopic source weights. Thus this
pattern pays separation while losing the collective amplitude.

Finally, for any physically valid reduced return network whose
updated final connected components have source variances V_j,

\[
 \boxed{\quad
 0\le I_{\rm red}\le2\sum_jV_j^2
             \le2v_H\max_jV_j.
 \quad}
 \tag{EA2}
\]

For fixed component cardinality, EA2 makes the response negligible
on the inherited original critical Binder scale. This statement
allows arbitrary couplings and loops within each component. It
does not apply to [CB](cyclic-block-return-response.md)'s many
small articulation blocks inside one large connected cactus.
Connected components and articulation blocks have different roles.

## 2. Unchanged source, current law and row definitions

Let H be a finite free zero-field ferromagnetic pair graph. Fix
nonnegative weights, set

\[
 X=\sum_iw_i\sigma_i,\quad v=E_HX^2>0,\quad
 c_i=E_H(X\sigma_i),\quad
 d_{xy}=-\kappa_{4,H}(X,X,\sigma_x,\sigma_y).
 \tag{EA3}
\]

The original law Q chooses ordered marks a,b with probability
`w_a w_b G_H(a,b)/v`, then independent currents with sources
`a triangle b` and the empty set. C is the complete component
containing the marked vertex; D is the actual induced complement.
No unused component is removed or resampled in a changed law.
Repeated marks retain their marked vertex.

Write

\[
 r_{xy}=G_H(x,y)
       -\mathbf1_{\{x,y\in D\}}G_D(x,y),\qquad
 c_i^D=\mathbf1_{\{i\in D\}}\sum_{j\in D}w_jG_D(i,j).
 \tag{EA4}
\]

For distinct sites, put `g=G_H(x,y)<1`. The inherited identities
CE4 and CE8 are

\[
 E_Qr_{xy}=\frac{d_{xy}}{2v},\qquad
 Q(x\in C)=\frac{c_x^2}{v},\qquad
 E_Qr_{xy}^2+Q(x,y\in C)=\frac{2gc_xc_y}{v}.
 \tag{EA5}
\]

GKS gives `r_xy>=0`. On the union of the two visit events it
equals g exactly. These facts suffice for the next scalar bound;
no signed-source matrix inequality or polarization is needed.

## 3. The current identities force a local mixed-budget floor

Let `p_xy=Q(x,y in C)`. Since
`E r_xy^2>=g^2 Q(x in C or y in C)`, EA5 gives

\[
 p_{xy}\le
 \frac{2gc_xc_y-g^2(c_x^2+c_y^2)}{v(1-g^2)}.
 \tag{EA6}
\]

Subtracting this from the sum of the one-site visit probabilities,
then using `E r_xy>=g Q(x in C or y in C)`, yields

\[
 \boxed{\quad
 d_{xy}\ge\frac{2g}{1-g^2}
                   (c_x^2+c_y^2-2gc_xc_y).
 \quad}
 \tag{EA7}
\]

This is the nonnegative-source scalar form of NG5, now also
available directly from CE's own complete-component identities.
The matrix in its quadratic form has eigenvalues
`2g/(1+g)` and `2g/(1-g)`, both increasing on `[0,1)`.
For an original nearest-neighbor edge of coupling beta, GKS gives
`g>=t=tanh beta`. Thus g can be replaced by t in EA7.

For a vertex x with z neighbors, write
`c=c_x`, `S=sum_(y~x)c_y`, `Q_2=sum_(y~x)c_y^2` and
`A=S^2-Q_2=sum_(u!=v~x)c_uc_v`, with ordered pairs. Summing EA7,

\[
 \sum_{y\sim x}d_{xy}
   \ge\frac{2t}{1-t^2}(zc^2+Q_2-2tcS).
 \tag{EA8}
\]

For every z>=2 the exact identity

\[
 \begin{split}
 &zc^2+Q_2-2tcS-\frac{1-t^2}{z-1}(S^2-Q_2)\\
 &\hspace{4mm}=z\left(c-\frac{tS}{z}\right)^2
       +\frac{z-t^2}{z-1}\left(Q_2-\frac{S^2}{z}\right)
       \ge0
 \end{split}
 \tag{EA9}
\]

is a sum of nonnegative terms. The second uses
`z Q_2-S^2=sum_(u<v)(c_u-c_v)^2`. Consequently

\[
 \boxed{\quad
 \sum_{y\sim x}d_{xy}
          \ge\frac{2t}{z-1}
                    \sum_{u\ne v\sim x}c_uc_v.
 \quad}
 \tag{EA10}
\]

All six neighbors are present at the connectors used by CE.
Its deterministic T and its reference are

\[
 R_T(C)=\sum_{x\in C\cap T}A_x,\qquad
 E_QR_T=\frac1v\sum_{x\in T}c_x^2A_x,\qquad
 \mathcal L_T=\frac1v\sum_{x\in T}c_x^2
                                      \sum_{y\sim x}d_{xy}.
 \tag{EA11}
\]

Apply EA10 with z=6 and sum. This proves
`L_T >= (2t/5) E_Q R_T`, hence EA1.

### Consequence for CE28 and its less contracted version

Let `M_s=max_(w_i>0)c_i`, as in CE, and let `D_sep,T>=0` be
its distinct-free-FK-cluster deficit. CE28 reads

\[
 E_QS_T\ge
 p_\beta(E_QR_T-120t^{-2}M_s^2)
     -\frac{10}{t}\mathcal L_T-E_QD_{\mathrm{sep},T}.
 \tag{EA12}
\]

Its right side is at most

\[
 (p_\beta-4)E_QR_T
       -120p_\beta t^{-2}M_s^2-E_QD_{\mathrm{sep},T}.
 \tag{EA13}
\]

Because `0<p_beta<=1`, this is strictly negative whenever
`E_QR_T>0`. The inequality EA12 itself remains valid; it supplies
no positive information. In particular, the absence of a small
upper bound for L_T is not merely an unestimated quantity in this
route: the required upper bound is incompatible with EA11.

The first line of CE14 instead subtracts

\[
 U_T=\frac2v\sum_{x\in T}c_x
       \sum_{y\sim x}d_{xy}(S_x-c_y).
 \tag{EA14}
\]

Nearest-neighbor GKS gives `c_u>=t c_x` for every neighbor u,
so `S_x-c_y>=5t c_x`. Hence

\[
 U_T\ge10t\mathcal L_T\ge4t^2E_QR_T.
 \tag{EA15}
\]

CE15's actual pattern constant satisfies
`p_beta=e^(-600 beta) min{1,beta^2/2,beta^3/6}^244`.
Throughout the inherited enclosure `a=2043/10000<=t<=1/4`,

\[
 p_\beta\le\frac1{1+600a}<4a^2\le4t^2.
 \tag{EA16}
\]

Here `beta>=t>=a` and `e^x>=1+x` suffice. Thus replacing
`(10/t)L_T` in EA12 by the sharper U_T still leaves a strictly
negative right side for a positive reference. Avoiding the final
neighbor-row comparison alone cannot repair this subtraction.

None of EA13--EA16 implies that the actual row deficit is at
least the reference. They identify overpayment by available upper
bounds. A successful route could retain correlations between
exposure and row loss, or lower-bound free-complement contacts
directly without subtracting these global original-row budgets.

## 4. The particular exposure pattern pays singleton separation

For an original connector x and two distinct neighbors y,z, CE
sets `B=x+{-2,...,2}^3` and `K=B\{y,z}`. In each current it
puts a positive even current, plus the required tree parity join,
on a fixed spanning tree of K, and zero on all other internal
edges. Its preservation argument forces x into the marked C and
connects **every vertex of K** to x. Thus `K subset C` on this
particular witness event.

Every physical neighbor of y or z lies inside B. Distinct
neighbors of x have the same lattice parity, so y and z are not
adjacent. It follows that all their physical neighbors belong to
K, and therefore to C. Hence

\[
 \boxed{\quad
 \deg_D(y)=\deg_D(z)=0,\qquad
 c_y^D=w_y,\quad c_z^D=w_z.
 \quad}
 \tag{EA17}
\]

The free-FK clusters at y and z are deterministic distinct
singletons. In the notation of KC and CE27,

\[
 A_D(y,z)=E_{\phi_D}
 [m_{K(y)}m_{K(z)}\mathbf1_{\{K(y)\ne K(z)\}}]
                  =w_yw_z
 \tag{EA18}
\]

on the witness event. This observation corrects the scope of CE's
final warning: the broad event `{x in C,y,z not in C}` does not
force isolation, whereas the specific all-K-connected pattern
used to lower-bound it does. Isolation is a statement about the
actual induced physical graph, so no independent free-FK sampling
can restore the deleted neighbors.

The CE proof even gives a valid bare-weight contact lower bound,
with the same mark charge:

\[
 \begin{split}
 &E_Q[\mathbf1_{\{x\in C,\ y,z\in D\}}A_D(y,z)]\\
 &\quad\ge p_\beta w_yw_z
     \left[\frac{c_x^2-2(w_yc_y+w_zc_z)}v\right]_+.
 \end{split}
 \tag{EA19}
\]

The positive part is allowed because the left side is nonnegative
and the constructed event itself has nonnegative probability.
What is missing is collective source mass at its terminals.

For CE20's smooth nonnegative critical source, use its positive
source core and its unchanged infinite-variance normalization.
The inherited comparisons there are

\[
 w_R(y)\asymp_f(R^3\chi_R)^{-1/2},\qquad
 c_y\asymp_f(\chi_R/R^3)^{1/2}.
 \tag{EA20}
\]

Thus, for terminals in that core, the witness has
`c_y^D/c_y asymp 1/chi_R`, and its pair contact mass divided by
the original row product is of order `chi_R^(-2)`. The exposure
probability stays positive in CE's comparison, but the desired
source amplification is absent from these isolated terminals.
Outside the positive core a weight can even vanish. We do not
assert that other configurations in the broad exposure event
have the same loss.

Continuation: [RA](retained-contact-amplitude.md) constructs a
different current modification on an explicit bypass event. It
gives exactly `C'=C\{y,z}` and preserves the whole old D, then
transports existing distinct-free-FK contact through two paid
pendant edges. Its multiplicative estimate avoids both failed
subtractions above. The original-law mass of the required joint
bypass/contact event remains open; RA also proves a positive-weight
countergeometry to unconditional exact-complement preservation.

## 5. A variance budget for the final connected return components

Fix one realized C and its actual D. Keep all original D bonds
and the original restricted source `Y=sum_(i in D)w_i sigma_i`.
Let L be any valid pair return reduction whose physical budgets
are paid as in CP/FT. Its final zero-field law is below the
original H law on the retained spins by that physical comparison.
The graph with support `E(D) union supp L` has final connected
components. Let J range only over components touched by an
update, and put

\[
 Y_J=\sum_{i\in J}w_i\sigma_i,\quad
 V_J=E_{D+L}Y_J^2,\quad W_J=\sum_{i\in J}w_i.
 \tag{EA21}
\]

Different final components are independent both before and after
the updates; initial components within one final J may merge.
Fourth cumulants add over independent components. The inherited
fourth-Ursell sign gives `D_D(Y_J)>=0`, while elementary
`E Y_J^4 >= (E Y_J^2)^2` gives

\[
 0\le\mathscr D_{D+L}(Y_J)
       =3V_J^2-E_{D+L}Y_J^4\le2V_J^2.
 \tag{EA22}
\]

Consequently

\[
 \begin{split}
 I_{\rm red}
 &=\sum_J[\mathscr D_{D+L}(Y_J)-\mathscr D_D(Y_J)]
       \le2\sum_JV_J^2,\\
 \sum_JV_J&\le E_{D+L}Y^2\le E_HX^2=v_H.
 \end{split}
 \tag{EA23}
\]

The last comparison uses the nonnegative source and the valid
physical return construction, not a generic covariance Loewner
comparison. EA2 follows. In particular, achieving
`I_red>=theta K_H` requires a final component with
`V_J>=theta K_H/(2v_H)`. This necessary source-variance condition
is separate from the cost of transporting derivatives inside an
articulation block.

Let `w_*=max_i w_i`, `M_H=max_(i in H) E_H(X sigma_i)`.
Every final source row is at most M_H by the same physical
comparison, as used in SR7--SR11. If every updated final component
has at most m vertices, then

\[
 V_J\le W_J^2\le m^2w_*^2,
 \qquad V_J\le M_HW_J\le m w_*M_H,
\]
\[
 \boxed{\quad
 I_{\rm red}\le2v_H\min\{m^2w_*^2,\ m w_*M_H\}.
 \quad}
 \tag{EA24}
\]

For the original normalized diffuse source, SR11 adopts
CI33--CI34's all-site comparison `M_R^2=o(B_R)`. The source
coefficients are unchanged in finite free outer boxes, their
variances are at most one, and `w_*<=M_R`. Uniformly over every
realized C and valid selection with fixed m,

\[
                        I_{\rm red}=o(B_R).
 \tag{EA25}
\]

The same conclusion holds whenever `m_R^2w_*^2=o(B_R)`;
the second alternative in EA24 can improve that condition.
These are pointwise bounds before averaging over the original
current law and survive its ordered outer exhaustion. They do
not require a probability estimate for the selected geometry.

This obstruction concerns the gain supplied by the selected
reduced graph. The full I_C can be larger. It leaves room for
large surviving D components, or many small blocks attached into
a large connected return network with sufficient source variance.
The CB cactus is an explicit example of that distinction.

## 6. Exact amplitude for disjoint isolated-terminal pairs

Suppose u,v are initially isolated vertices in D, with fixed
source coefficients a,b>=0. All other source variables are
independent of them and cancel from the fourth-defect difference.
An added pair coupling with transmission `0<=tau<=1` gives

\[
 V=a^2+b^2+2\tau ab,\qquad
 E(a\sigma_u+b\sigma_v)^4
  =a^4+b^4+6a^2b^2+4\tau ab(a^2+b^2).
\]
\[
 \boxed{\quad
 \Delta\mathscr D
      =8\tau ab(a^2+b^2)+12\tau^2a^2b^2.
 \quad}
 \tag{EA26}
\]

For `a,b<=w_*`, this satisfies

\[
 \Delta\mathscr D\le14w_*^2(a^2+b^2).
 \tag{EA27}
\]

One exact decomposition of the difference is

\[
 \begin{split}
 &14w_*^2(a^2+b^2)-\Delta\mathscr D\\
 &=8(w_*^2-\tau ab)(a^2+b^2)
   +6a^2(w_*^2-b^2)+6b^2(w_*^2-a^2)
   +12(1-\tau^2)a^2b^2\ge0.
 \end{split}
 \tag{EA28}
\]

The coefficient 14 is sharp for this comparison with
`w_*^2(a^2+b^2)`: take a=b=w_* and let tau tend to one.
For disjoint isolated-terminal pairs, with no terminal reused
and no other updates linking them, cumulant additivity gives

\[
 \sum_{\rm pairs}\Delta\mathscr D
       \le14w_*^2\sum_iw_i^2
       \le14w_*^2v_H=o(B_R).
 \tag{EA29}
\]

The second inequality uses `G_H(i,i)=1`, nonnegative off-diagonal
correlations and nonnegative weights. This allows any number
of pairs and arbitrary finite final coupling strengths. Reusing
terminals to build a large connected graph falls outside this
particular estimate and returns to EA2's variance requirement.

## 7. Executed new checks and the next useful target

The new [checker](exposure-amplitude-certificate.py) and
[record](exposure-amplitude-certificate.json) verify:

- The polynomial sum-of-squares identity EA9 for symbolic z,
  the six-neighbor variance identity, and the eigenvalue difference
  formulas used to replace g by t.
- A new 128-state original seven-site star experiment with a
  heterogeneous nonnegative source, checking all six EA7 bounds
  and the reference-charge inequality exactly at rational t.
- All 15 unordered neighbor pairs in the original five-cube:
  K has 123 vertices, is connected, and contains every neighbor
  of both surviving terminals. This checks the induced-graph
  geometry, without enumerating currents or rerunning CE.
- The exact rational threshold in EA16 and the symbolic two-spin
  moments, gain and nonnegative decomposition EA26--EA28.

The analytic component-variance bound EA22--EA25 is elementary
and is not replaced by finite sampling. From this unit:

```sh
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/exposure-amplitude-certificate.py
```

The useful next target is a lower certificate retaining collective
free-complement rows, or a connected return network carrying
enough variance, under the unchanged original current law.
Exposure probabilities alone and the two CE14 subtractions cannot
provide that amplitude. No all-scale Binder floor, original
two-point power law, or conformal-limit proposition is proved.

### Sources and scope

- [Unit-4 CE][CE], CE4, CE8, CE14--CE21 and CE27--CE28,
  read at blob `06c0560463da5ef012a78d7ad74412eafcef79fc`:
  original complete-component identities, paid local exposure,
  row-loss budgets and critical source-core comparisons. EA7,
  EA9--EA16 and the induced-graph interpretation EA17 are the new
  consequences here. No correction is made in that unit's files.
- [Unit-4 KC][KC], KC14--KC20: free-FK contact mass and the
  distinction between original rows, retained rows and cluster
  separation. Its file was read at blob
  `b4a8cf812d9b6ebbe4c92ba07c2d16ce6204e2cc`.
- [SR](sequential-return-certificates.md), SR7--SR11: physical
  reduced-graph row domination and the inherited all-site critical
  `M_R^2=o(B_R)` comparison, with the same source normalization.
- [FT](four-terminal-response.md), FT2--FT6: paid shared-edge returns
  and the retained original D graph. EA23 applies only when such
  a physical domination has been supplied.
- [CB](cyclic-block-return-response.md): a complementary gain
  from many bounded articulation blocks in one growing connected
  complement; no conflict with EA24's component restriction.

[CE]: https://github.com/TheorySwampland/ising-model-cache/blob/6a41cfee1244e2ca767db896370cc0484056e14f/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/current-exposure-budget.md
[KC]: https://github.com/TheorySwampland/ising-model-cache/blob/6a41cfee1244e2ca767db896370cc0484056e14f/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/fk-cut-contact.md
