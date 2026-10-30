# Cyclic blocks localize response transport to their own normalizers

Date: 2026-10-30 (UTC). Read baseline:
`main@6a41cfee1244e2ca767db896370cc0484056e14f`.
The complete ENTRY and the BL, SR, RC and CR interfaces were read.
This is new exploration, not an independent review of their inherited
GKS, CJN or physical-return inputs. No old checker was rerun.

## 1. Result: cycles are allowed inside fixed articulation blocks

[BL](localized-return-response.md) supplies a simultaneous initial-law
return certificate for graph bridges. Its original-square example
also proves that the actual six-leg response can decrease after a
second coupling is increased. The present extension identifies the
graph-theoretic locality of that possible decrease.

Fix the **final support graph** of the actual complement D together
with all selected reduced returns L. Decompose it into its maximal
blocks joined at articulation vertices, including a single bridge
edge as a two-vertex block. For a block B let

\[
 \mathcal Z_B(\mathbf J_B)=2^{-|V(B)|}
     \sum_{\sigma_B}\exp\left(\sum_{e\in E(B)}J_e\sigma_e\right).
 \tag{CB1}
\]

All these block laws have zero field. The restricted nonnegative
source Y is fixed throughout. If e and f belong to different blocks,

\[
 \boxed{\quad
 \partial_{J_f}\ell_e(Y)
       =\partial_{J_f}\partial_{J_e}\mathscr D(Y)\ge0.
 \quad}
 \tag{CB2}
\]

This includes nonbridge edges lying inside different cycles. Marked
fourth-cumulant factorization proves the assertion; no generic
positivity of a mixed response inside one block is assumed.

The strengthened CJN numerator inequality already adopted in RC
then pays only the response's **own block normalizer**. For any
coordinatewise increase `J' >= J >= 0` and `e in B`,

\[
 \boxed{\quad
 \ell_e(\mathbf J';Y)\ge
   \left(\frac{\mathcal Z_B(\mathbf J_B)}
               {\mathcal Z_B(\mathbf J'_B)}\right)^3
                            \ell_e(\mathbf J;Y).
 \quad}
 \tag{CB3}
\]

Other blocks may be arbitrarily large and may undergo arbitrarily
many increases; their partition ratios do not appear in CB3.
This is the new replacement for RC14's whole-graph normalizer in
this separator geometry.

Put `A_B=sum_(e in B) L_e ell_e^D` and
`nu_B=Z_B(J_B+L_B)/Z_B(J_B)`. An initial-law certificate is

\[
 \boxed{\quad
 I_C\ge I_{\rm red}(L)
       \ge\sum_B A_B\,\varphi(\nu_B)
       \ge\sum_B\nu_B^{-3}A_B,
 \qquad
 \varphi(z)=\frac{1-z^{-3}}{3\log z},\quad\varphi(1)=1.
 \quad}
 \tag{CB4}
\]

All responses in A_B belong to the one actual initial free complement.
Multiple selected return pairs may lie on the same cycle; the local
factor pays their possibly negative mutual response evolution.
Every original D bond is retained. If a selected return merges old
blocks into one larger final block, that larger block must be used.

There is an original finite-box execution. In a homogeneous free
`(m+1) x (m+1) x 2` box, an explicitly chosen connected component
C has a connected square-cactus complement with m cyclic blocks.
All four edges of every cycle receive valid three-bond returns,
so **none of the 4m selected pairs is a graph bridge**. The physical
overlap budgets are paid, and throughout the current enclosure,

\[
                         I_C>\frac m{32}.
 \tag{CB5}
\]

The new checker verifies the original geometry for m=64: 8,450
spins, 20,865 original bonds, a 193-spin actual complement, and 256
selected nonbridge returns. It does not enumerate that box. As in
the earlier return examples, no useful probability for the chosen
component under the original current law is proved. CB5 is a finite
physical interaction-gain certificate, not a critical Binder floor.

## 2. The marked positivity input, with its scope checked

For a four-occurrence list, including repetitions, write

\[
 D_4(x_1,x_2,x_3,x_4)
   =G_{12}G_{34}+G_{13}G_{24}+G_{14}G_{23}
        -E(\sigma_{x_1}\sigma_{x_2}\sigma_{x_3}\sigma_{x_4}).
 \tag{CB6}
\]

The inherited zero-field signs used here are
`G_xy>=0`, `partial_e G_xy>=0`, `D_4>=0`, and
`partial_e D_4>=0` for nonnegative pair couplings. The first two
are GKS, the third is the fourth-Ursell sign, and the last is the
marked CJN coupling-monotonicity theorem. It is important to use
the marked theorem, not to infer coefficient signs merely by
polarizing the scalar assertion `partial_e D(Y)>=0` on a positive
source cone.

The required scope is already explicit in RC12--RC13. Attach four
distinct private leaves to the four occurrences, even if some
original occurrences coincide. At a fixed positive leaf coupling a,

\[
 \widehat D_4(z_1,z_2,z_3,z_4)
      =(\tanh a)^4D_4(x_1,x_2,x_3,x_4),\qquad
 \widehat{\mathcal Z}=(\cosh a)^4\mathcal Z.
 \tag{CB7}
\]

The original derivative edge has no leaf endpoint. The primary
distinct-mark coefficient theorem therefore transfers with a fixed
positive factor, proving, for every marked list,

\[
 \mathcal Z^3\partial_e D_4
 \text{ has nonnegative Taylor coefficients in the pair couplings.}
 \tag{CB8}
\]

Contraction with fixed nonnegative weights gives the source version
RC12. The present work adopts that recorded result and leaf proof;
it does not independently reprove CJN's current-color coefficient
theorem. Its exponent is three, not two. All applications remain
finite, zero-field and pair-ferromagnetic.

## 3. Direct factorization at one articulation spin

Let graphs A and B meet only at the single spin p, with no other
cross edges. Conditional on sigma_p their spins are independent.
Global spin flip makes both conditional partition functions at
sigma_p=+ and sigma_p=- equal. Thus the marginal laws on A and B
are exactly their free zero-field laws, and

\[
 \mathcal Z_{A\cup B}=\mathcal Z_A\mathcal Z_B,
 \qquad G_{A\cup B}(a,b)=G_A(a,p)G_B(p,b)
       \quad(a\in A,\ b\in B).
 \tag{CB9}
\]

Each mark at p may be assigned to either side for bookkeeping,
with its physical value unchanged. Count all four occurrences
with multiplicity. Substitution into CB6 yields

\[
\begin{array}{ll}
 4+0:&D_4\text{ equals the unchanged A-block defect};\\[1mm]
 1+3:&D_4(a,b,c,d)=G_A(a,p)D_{4,B}(p,b,c,d);\\[1mm]
 2+2:&D_4(a,b,c,d)
      =2G_A(a,p)G_A(b,p)G_B(c,p)G_B(d,p).
\end{array}
 \tag{CB10}
\]

The exchanged cases are identical. For `2+2`, the within-side
pairing cancels the four-spin moment; the two cross pairings agree.
The identities remain valid when a mark equals p or marks coincide.
They are the articulation analogues of BL4 with bridge transmission
one, here derived directly without taking an infinite-coupling limit.

Decompose a finite graph into its blocks and articulation vertices.
Its incidence graph is a tree on each connected component. Remove
leaf blocks successively, applying CB9--CB10. Every marked fourth
defect becomes a nonnegative product of within-block two-point
functions and, when present, a within-block marked fourth defect.
Products of several two-point functions in one block are allowed.
The particular attachment ports are retained; they are not replaced
by one common pin. If the marked occurrences span disconnected
components, the fourth cumulant is zero.

One can consequently write the positive-source fourth defect as

\[
 \mathscr D_G(Y)
       =\sum_\gamma c_\gamma
                     \prod_B F_{B,\gamma}(\mathbf J_B),
 \quad
 c_\gamma\ge0,\quad F_{B,\gamma}\ge0,
 \quad\partial_e F_{B,\gamma}\ge0\ (e\in B).
 \tag{CB11}
\]

Each F is a product of the local G and D_4 factors just described;
its first-derivative sign follows from GKS and the **marked** CJN
input. This expression does not assert nonnegative second coupling
derivatives within F. For e and f in distinct blocks, differentiation
acts on different nonnegative factors. This proves CB2.

The construction applies to the fixed final support even when some
of its starting couplings vanish. The same one-vertex separation
still holds at every intermediate parameter value. Finite full
support of the spin measure is unaffected by zero couplings.

### Exact source moment bookkeeping

At an articulation, the branch source conditional mean is linear
in the articulation spin, but its higher moments need not be
Gaussian. BL17--BL18 gives the complete degree-four source message
by setting the joining transmission to one. A block with different
ports must retain its actual mixed source/port moments through
total degree four. For bounded port count this requires a bounded
number of contractions per block after its local moment tensors
are known. Obtaining those tensors for a large block is a separate
cost. CB11 does not authorize replacing them by a four-number
packet at an unrelated single port.

## 4. Pay only the block that can decrease the response

The normalized partition function factors over all blocks:

\[
                         \mathcal Z_G=\prod_B\mathcal Z_B.
 \tag{CB12}
\]

This follows by iterating CB9; isolated spins contribute one.
In particular, changing only J_B changes the global partition
function by precisely the local ratio in CB3.

To compare J to J', first increase only the couplings in the block
B containing e. The RC14 coefficient inequality gives

\[
 \ell_e(\mathbf J_B',\mathbf J_{B^c})\ge
   \left(\frac{\mathcal Z_B(\mathbf J_B)}
               {\mathcal Z_B(\mathbf J_B')}\right)^3
                    \ell_e(\mathbf J).
 \tag{CB13}
\]

Now increase all other blocks. CB2 says that none of those increases
can decrease ell_e. This proves CB3. No division by a possibly
zero response is required.

There is also block superadditivity. If Delta_B denotes an increase
supported on B, CB2 and integration imply

\[
 \mathscr D(\mathbf J+\sum_B\Delta_B)-\mathscr D(\mathbf J)
 \ge\sum_B
       [\mathscr D(\mathbf J+\Delta_B)-\mathscr D(\mathbf J)].
 \tag{CB14}
\]

Each term on the right is a gain from changing only one block in
the original full law, with the complete unchanged source. The
source is not restricted to that block. Contributions transmitted
through other blocks, including different ports, are retained.

If there is at most one selected pair e_B in each final block,
the exact binary identity CR6 gives a particularly strong version:

\[
 \boxed{\quad
 I_C\ge\sum_B\left\{
        \alpha_B\ell_{e_B}^{D}+3\alpha_B^2(h_{e_B}^{D})^2\right\},
 \quad
 \alpha_B=\frac{\tanh L_{e_B}}
                  {1+\tanh L_{e_B}G_D(e_B)},
 \quad h_e^D=\operatorname{Cov}_D(Y^2,\sigma_e).
 \quad}
 \tag{CB15}
\]

The selected pairs may be nonbridges inside arbitrarily loopy
blocks. Only the one-update-per-final-block restriction is used
for CB15. Dropping the positive curvature gives the same simple
initial-law expression as BL1, now on this larger class.

### Several returns inside each cyclic block

For general nonnegative L, take the simultaneous path
`J(s)=J+sL`. Define

\[
 A_B=\sum_{e\in B}L_e\ell_e^D(Y),\qquad
 \nu_B(s)=\frac{\mathcal Z_B(\mathbf J_B+s\mathbf L_B)}
                 {\mathcal Z_B(\mathbf J_B)},\qquad
 F_B(s)=\log\nu_B(s).
 \tag{CB16}
\]

CB3, applied at each s, gives

\[
 \boxed{\quad
 I_{\rm red}(L)\ge
       \sum_B A_B\int_0^1\nu_B(s)^{-3}\,ds.
 \quad}
 \tag{CB17}
\]

Convexity of log Z gives `F_B(s)<=sF_B(1)`. GKS gives F_B>=0.
Integration of this elementary upper bound proves the first
inequality in CB4. Its second uses `nu_B(s)<=nu_B(1)`.
The actual finite block partition function can be retained when
it gives a better bound than the following budget-only version.

Since `partial_(J_e) log Z_B=G_B(e)<=1`, put
`a_B=sum_(e in B)L_e` to obtain

\[
 F_B(s)\le s a_B,\qquad
 I_C\ge\sum_B A_B\frac{1-e^{-3a_B}}{3a_B},
 \quad\frac{1-e^{-3a_B}}{3a_B}:=1\text{ at }a_B=0.
 \tag{CB18}
\]

Thus uniformly bounded update budget in each cyclic block gives
a common positive factor, independently of the number of such
blocks. A single giant final block does not benefit from that
localization. More informative moment or geometric control would
still be needed there.

None of these statements contradicts BL2. That example varies
two edges inside the same four-cycle block. Here their possibly
negative response interaction is paid by that cycle's own
normalizer, rather than declared nonnegative.

## 5. Original free boxes with many nonbridge returns

For m>=1 take the original homogeneous free box

\[
 H_m=\{0,\ldots,m\}^2\times\{0,1\}.
 \tag{CB19}
\]

Its bottom-layer subset D_m is the union of the m unit squares

\[
 B_i=\{(i,i,0),(i+1,i,0),(i,i+1,0),(i+1,i+1,0)\},
 \quad 0\le i<m.
 \tag{CB20}
\]

Consecutive squares meet only at `(i+1,i+1,0)` and nonconsecutive
squares are disjoint. The **induced** original nearest-neighbor
graph on D_m has exactly their 4m cycle edges and 3m+1 vertices;
there are no extra chords or cross-block nearest-neighbor bonds.
Thus it is a connected square cactus with these m maximal blocks.

Let `C_m=H_m\setminus D_m`. The entire top layer belongs to C_m
and is connected. Every bottom-layer C_m vertex has its vertical
neighbor in that layer. Hence C_m is also connected. In particular
D_m really can be the actual induced complement of a complete
current component in an original free rectangular box. No D edge
is deleted to manufacture the articulation structure.

The graph sizes are

\[
 |H_m|=2(m+1)^2,\qquad |E(H_m)|=(m+1)(5m+1),\qquad |D_m|=3m+1.
 \tag{CB21}
\]

For every bottom cycle edge uv choose its original three-bond
return `u -> u+e_3 -> v+e_3 -> v`, whose two interior sites lie
in C_m. Assign the top horizontal edge its full original coupling
beta and each vertical edge coupling beta/4 in that private path.
Every D vertex has degree at most four, so at most four selected
paths use its vertical edge. The total copied coupling is at most
beta. Each top horizontal edge is used once. Thus FT's coupling
budget is paid, including the shared upper articulation sites.

Exact path integration gives transmission
`t tanh(beta/4)^2`, where `t=tanh beta`. Concavity of tanh on the
nonnegative axis gives `tanh(beta/4)>=t/4`. We may weaken every
induced return to

\[
                \tau=t^3/16,\qquad L=\operatorname{atanh}\tau.
 \tag{CB22}
\]

The final reduced support is unchanged: every selected pair was
already an edge of D_m, hence remains a nonbridge in its original
square. Each square has four updates and its local budget is 4L.

### A uniform source-amplitude lower bound

Take the unchanged restricted source
`Y=sum_(x in D_m) sigma_x`. Its derivative with respect to a cycle
edge e=uv is at least that for the source `sigma_u+sigma_v`, by
the marked CJN first-response sign and positive source expansion.
The actual edge correlation equals its free square correlation,
because all other blocks attach through articulation spins:

\[
             g(t)=\frac{t+t^3}{1+t^4}.
 \tag{CB23}
\]

For the two-endpoint source,
`D=4+16g+12g^2` and `partial_(J_e)g=1-g^2`. Hence

\[
 \ell_e^D(Y)\ge(16+24g(t))(1-g(t)^2)
                         \ge16(1-g(b)^2),
 \quad a=2043/10000\le t\le b=1/4.
 \tag{CB24}
\]

Here `g(b)=68/257`; monotonicity of g follows either from GKS or
from the displayed rational function.

The cheap form of CB4 pays each square's normalizer by
`nu_B^{-3}>=exp(-12L)`. Since `tau<=b^3/16=1/1024`,

\[
 \nu_B^{-3}\ge
      \left(\frac{1023}{1025}\right)^6=:\gamma,
 \qquad L=\operatorname{atanh}\tau\ge\tau\ge a^3/16.
 \tag{CB25}
\]

There are four selected edges per square. Combining CB24--CB25,

\[
 \begin{split}
 I_C&\ge m\,4\frac{a^3}{16}\,16(1-g(b)^2)\gamma\\
 &=m\frac{24013975247676089051824699662411}
              {765965905795432128906250000000000}
   >\frac m{32}.
 \end{split}
 \tag{CB26}
\]

The rational coefficient is approximately `0.03135123256`.
The acceptance comparison with `1/32` is exact and holds on the
whole enclosure, not just at sampled endpoints. The factor gamma
is close to one and depends on one square's update budget, not m.

A simpler selection gives a larger per-cycle bound but uses only
one return in each cyclic block. Choose the bottom horizontal edge
of each square; these paths have disjoint interior vertices and
use full original couplings. Then `tau=t^3`, and CB15 without its
curvature term yields

\[
 I_C\ge m\frac{a^3}{1+b^3g(b)}\,16(1-g(b)^2)
       =m\frac{20951265306699}{165805156250000}
       >\frac m8.
 \tag{CB27}
\]

All selected pairs are still nonbridges. CB26 is retained as the
more informative test of several updates within each cyclic block
with their physical overlap and normalization costs both paid.

### Original-current support and its limitation

Give the original nonnegative source additional positive weight at
one site z in C_m, leaving its restriction to D_m equal to Y.
Choose repeated source marks `(z,z)`, even positive currents on
a spanning tree of C_m, and zero cut currents and zero currents
inside D_m. This is a positive-weight original sourced-plus-vacuum
configuration whose complete marked component is exactly C_m.
It proves support under the original component law, without changing
that law. It supplies no useful probability lower bound. The thin
box and the cactus source are not an isotropic diffuse critical
profile, and the uniform raw gain in CB26 is not an original
normalized Binder amplitude.

## 6. Executed exact checks and the remaining critical interface

The new [checker](cyclic-block-return-certificate.py) and
[record](cyclic-block-return-certificate.json) passed. They do not
import or rerun an earlier checker. Their distinct tests are:

- The direct articulation formulas on all 2,401 ordered marked
  quadruples of two heterogeneous original squares sharing one
  vertex, including every repeated-mark pattern.
- The 16 cross-block physical mixed responses for a positive
  seven-spin source, all strictly positive in that new experiment.
- At three rational transmissions in the enclosure, exact
  seven-spin gains after updating the left cycle, the right cycle,
  and both, together with the localized numerator inequalities and
  the nonbridge single-update-per-block certificate.
- The m=64 original free-box geometry, all 256 selected returns,
  induced complement blocks, connected C and D, and every physical
  coupling budget; no spin sum over the large box.
- The exact rational whole-interval bounds CB26 and CB27.

For example, with `tau=t^3/16` and
`t'=(t+tau)/(1+t tau)`, one square's exact partition ratio used
in the finite record is

\[
 \nu(t)=\frac{(1+t\tau)^4}{(1-\tau^2)^2}
                          \frac{1+(t')^4}{1+t^4}.
 \tag{CB28}
\]

All quantities in this formula are rational at rational t. The
checker uses `L>=tau` to retain a completely rational initial
certificate, rather than accepting a floating-point logarithm.

```sh
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/cyclic-block-return-certificate.py
```

For a general realized original component C, every admissible
selection with the final-block structure gives the pointwise
certificate

\[
 0\le T_{\rm blocks}(C):=\sum_B A_B\varphi(\nu_B)\le I_C.
 \tag{CB29}
\]

The inherited RC original-response budget therefore yields

\[
 E_{\mathbb Q}T_{\rm blocks}\ge\theta K_H
      \quad\Longrightarrow\quad
      \frac{K_H}{v_H^2}\ge\frac{3\theta^2}{25}.
 \tag{CB30}
\]

The premise is open. Typical original complements or selected
returns may create one large biconnected block, so the relevant
normalizer need not stay local or cheap. The new theorem expands
BL's bridge class to controlled cyclic blocks while preserving the
actual initial complement and source; it does not prove the needed
distribution of those blocks under the original current measure.

Continuation: [TB](two-terminal-block-response.md) treats a distinct
separator mechanism inside one giant biconnected block. Source-free
two-spin sides reduce exactly to boundary couplings; source-bearing
sides require degree-four conditional source packets. Its original
ladder return construction gives `I_C>m/2-2/5` through paid local
windows and tail boundary laws, while its full-source transfer
retains all amplitudes. Generic cross-side monotonicity and the
source-free normalizer rule both fail with source on the eliminated
side. The original-Q frequency gap remains in force.

Sources and dependency boundaries:

* [RC](collective-response-certificate.md), RC12--RC14: the marked
  CJN coefficient theorem, its private-leaf extension and the
  original whole-graph response transport. CB3 localizes that
  transport using the new articulation argument.
* [CR](collective-response-flow.md), CR1--CR8: the physical binary
  derivative and exact finite-update algebra used in CB15.
* [BL](localized-return-response.md), BL3--BL18 and BL30--BL34:
  bridge factorization, multiport source messages, the within-cycle
  response obstruction and the original-current scope.
* [FT](four-terminal-response.md), FT3--FT8, and
  [SR](sequential-return-certificates.md), SR2--SR7: unchanged
  actual complement, exact path reduction and physical coupling
  budgets with copied source-free interiors.
* [PG](precision-gluing-execution.md): the adopted enclosure
  `2043/10000<tanh beta_c<1/4`.

The all-scale Binder floor and complete original conformal-limit
proposition remain open.
