# Two-spin separators: exact source packets, a transport obstruction, and ladder returns

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1`; last own publication
`438ce1d`. The repository guide and complete ENTRY were reread. This
is forward exploration from [CB](cyclic-block-return-response.md),
with the marked CJN and physical-reduction inputs inherited at their
recorded scopes. No unchanged checker was rerun.

## 1. Result and the distinction from articulation blocks

A separator consisting of two spins has a finite exact boundary
description. Its independent interior partition factor really can
be canceled. However, when the eliminated side carries source, its
zero-field two-spin marginal does **not** contain the source moments
needed to transport the fourth response. The simple extension of
CB's cross-block monotonicity, and even a corrected effective-boundary
normalizer version of that extension, fail on a homogeneous original
six-spin ladder throughout the current enclosure.

The positive results are consequently stated with their actual scopes:

1. A source-free side of a two-spin separator is exactly one additional
   ferromagnetic pair coupling. Its response transport costs only the
   change in that effective coupling, independently of its volume or
   internal partition function.
2. For a source-bearing side, two conditional source jets through degree
   four retain precisely the information needed for a two-piece gluing.
   A chain joined through two-spin separators has a four-state transfer
   calculation with the complete fixed source. Two endpoint evaluations
   give the full reduced fourth-deficit gain, without a whole-chain
   partition-ratio penalty or a sign assumption about mixed responses.
3. These facts give an analytic, all-length physical return certificate.
   Let the actual complement be a connected `2 x m` ladder, and restore
   every rung by its original three-bond return through the deleted
   component. For the fixed source equal to one on every complement
   spin, throughout `2043/10000 <= tanh(beta) <= 1/4`,

\[
                         I_C>\frac m2-\frac25\qquad(m\ge2).
 \tag{TB1}
\]

The final ladder is one biconnected block: CB would put every update
in the same normalizer. Here the analytic estimate pays two- or
three-column windows and their two-spin boundary laws. Its restriction
to each window's source is explicit. The separate transfer execution
retains **all** source contributions and is stronger: for 64 columns
its exact gain is approximately `108.4486313` at the lower enclosure
endpoint, versus TB1's lower bound `31.6`.

The actual ladder and all returns fit in both a free `m x 2 x 2` box
and a free `m x m x m` cube, with connected complement in either case.
At m=64 the cube contains 262,144 original spins; no partition sum over
that cube is used. The geometry and the 128-spin reduced source are
explicit. The original-current event has positive support, but there
is no useful lower bound on its probability. This is not an all-scale
Binder floor or a conformal-limit theorem.

## 2. Exact two-spin gluing, including the source

Let finite zero-field pair-ferromagnetic graphs A and B have

\[
 A\cap B=\{p,q\},\qquad
 H_G=H_A+H_B,
 \tag{TB2}
\]

with no other interactions between their interiors. A shared pair
edge is assigned once, or its coupling is split into two nonnegative
parts whose sum is the physical coupling. No physical bond is deleted
by this bookkeeping. Let `Y=Y_A+Y_B`, assigning each original source
weight exactly once, including weights at p and q.

For s in `{+1,-1}`, fix `(sigma_p,sigma_q)=(1,s)` and define

\[
 z_{A,s}=2^{-|A\setminus\{p,q\}|}
            \sum_{\sigma_{A\setminus\{p,q\}}}e^{H_A},
 \qquad
 M_{A,s}(h)=E_A[e^{hY_A}\mid\sigma_p=1,\sigma_q=s].
 \tag{TB3}
\]

Write `Z_A=2^(-|A|) sum exp(H_A)` and let `g_A=G_A(p,q)`
in the free A law. Global spin flip gives

\[
 z_{A,s}=Z_A(1+s g_A),\qquad
 Z_G=Z_A Z_B(1+g_Ag_B).
 \tag{TB4}
\]

This is the two-spin replacement for the articulation factorization
`Z_G=Z_A Z_B`. The normalized full-source moment generating function is

\[
 \boxed{
 \frac{Z_G(h)}{Z_G(0)}
   =\sum_{s=\pm1}p_s\,\operatorname{Even}_h
                         [M_{A,s}(h)M_{B,s}(h)],
 \quad
 p_s=\frac{(1+s g_A)(1+s g_B)}{2(1+g_Ag_B)}.}
 \tag{TB5}
\]

Here `Even_h F=(F(h)+F(-h))/2`. Conditional independence proves
TB5 directly; the global flip accounts for the other assignment of
sigma_p. In particular, if
`m_(A,k)^s=E_A[Y_A^k | sigma_p=1,sigma_q=s]`, then for r=2,4,

\[
 E_GY^r=\sum_{s=\pm1}p_s
       \sum_{k=0}^r {r\choose k}m_{A,k}^s m_{B,r-k}^s.
 \tag{TB6}
\]

Thus two jets `(m_0,...,m_4)` on each side, together with its
two-terminal correlation, give the full fourth deficit
`D(Y)=3(EY^2)^2-EY^4`. Independent interior normalizers have canceled
exactly. No source weight was discarded, and no independent spin law
was substituted for the actual glued law.

The odd conditional moments in the opposite-spin sector can have
either sign. Nor does a source-bearing block's conditional cumulant
inherit zero-field CJN signs at the opposed boundary assignment.
Consequently TB5 is an exact contraction, not a positive-factor
decomposition of the kind used in CB11.

One elementary example shows the missing information. In the path
`p--r--q`, let its edge transmissions be a,b. Its boundary correlation
is `g_B=ab`, but

\[
 E(\sigma_r\mid\sigma_p,\sigma_q)
 =\frac{a(1-b^2)}{1-a^2b^2}\sigma_p
  +\frac{b(1-a^2)}{1-a^2b^2}\sigma_q.
 \tag{TB7}
\]

Interchanging a and b preserves the complete zero-field boundary law
and changes this source message. Hence that law alone cannot recover
a fixed interior source's coupling to an asymmetric exterior. A
coarse lower bound might discard this information at a paid cost;
it cannot be called exact full-source gluing.

## 3. Source-free sides cost a boundary coupling, not their volume

Suppose all source is in A. Integrating B gives the exact marginal

\[
 \mu_G|_A\propto e^{H_A+k_B\sigma_p\sigma_q},
 \qquad k_B=\operatorname{atanh}g_B\ge0.
 \tag{TB8}
\]

The factor `Z_B/cosh(k_B)` is independent of A spins and of the
source field. It therefore disappears from every source cumulant
and from its response to an A edge e. In the notation of CR/RC,

\[
 \ell_e^G(Y)=\ell_e^{A+k_Bpq}(Y),\qquad
 \ell_e=\partial_{J_e}\mathscr D(Y).
 \tag{TB9}
\]

If B's couplings increase, GKS gives `g_B' >= g_B`. The inherited
RC14 coefficient theorem applied to the effective A model gives

\[
 \boxed{
 \ell_e^{G'}(Y)\ge\rho^{-3}\ell_e^G(Y)
                   \ge e^{-3(k_B'-k_B)}\ell_e^G(Y),}
 \tag{TB10}
\]

where A and its source are unchanged and

\[
 \rho=\frac{Z_{A+k_B'pq}}{Z_{A+k_Bpq}}
 =\sqrt{\frac{1-g_B^2}{1-(g_B')^2}}
       \frac{1+g_Ag_B'}{1+g_Ag_B}.
 \tag{TB11}
\]

The square-root factor is necessary: canceling the independent
interior normalizer does not justify discarding `cosh(k_B)` from
the effective A normalizer. The simple budget bound in TB10 follows
from `partial_k log Z <= 1`.

More generally, take several source-free pieces with disjoint
interiors, each attached to A at at most two spins. Integrating them
adds their effective pair couplings to A; one-spin attachments add
only a scalar. Increasing A couplings and those effective couplings
therefore transports the response with cost

\[
 \ell_e^{\rm final}(Y)\ge
 \exp\!\left[-3\left(\sum_{f\in E(A)}\Delta J_f
                         +\sum_j\Delta k_j\right)\right]
                                      \ell_e^{\rm initial}(Y).
 \tag{TB12}
\]

An exact effective-model partition ratio can replace this budget.
The pieces can have arbitrarily many vertices and cycles. The
source-free qualification is essential and is tested next.

## 4. Two original six-spin obstructions

Number a `3 x 2` ladder by its columns `(0,1),(2,3),(4,5)`.
It has the three rung edges `(0,1),(2,3),(4,5)` and four rails
`(0,2),(1,3),(2,4),(3,5)`. All seven original couplings equal beta.
Put `p=2,q=3`. Assign the middle rung to the left square A; the
right side B is the three-edge path `2--4--5--3`. This assigns
every original edge exactly once and separates the interiors at
the two physical spins p,q.

### 4.1 Cross-cell mixed responses need not be nonnegative

Take

\[
 Y=\sigma_2+\frac1{100}\sigma_3
      +\frac1{10000}(\sigma_0+\sigma_1+\sigma_4+\sigma_5),
 \quad e=(0,2),\quad f=(2,4).
 \tag{TB13}
\]

Every source coefficient is strictly positive. The new exact
coefficient certificate proves, on the **whole** enclosure,

\[
 \boxed{\quad
 \partial_{J_f}\partial_{J_e}\mathscr D(Y)
             <-\frac1{25000},\qquad
 2043/10000\le t=\tanh\beta\le1/4.
 \quad}
 \tag{TB14}
\]

Thus the two-spin-separator analogue of CB2 is false even before
any large-scale or source-support issue arises. This is a different
six-spin configuration from BL's four-spin same-block example.

### 4.2 Even the correct effective-boundary transport can fail with source in B

Now keep the full positive source

\[
 Y=\sigma_2+\frac1{100}\sigma_4
      +\frac1{10000}(\sigma_0+\sigma_1+\sigma_3+\sigma_5),
 \quad e=(2,3),\quad f=(2,4).
 \tag{TB15}
\]

At the homogeneous starting law,

\[
 g_A=\frac{t+t^3}{1+t^4},\qquad g_B=t^3,\qquad
 G_G(p,q)=\frac{g_A+g_B}{1+g_Ag_B},\qquad
 \partial_{J_f}k_B=\frac{t^2(1-t^2)}{1-t^6}.
 \tag{TB16}
\]

Were TB10 valid with this source-bearing B, its differential version
would make the following expression nonnegative. Instead the exact
certificate proves

\[
 \boxed{\quad
 \partial_{J_f}\ell_e(Y)
  +3G_G(p,q)\frac{t^2(1-t^2)}{1-t^6}\ell_e(Y)
                 <-\frac1{1000}
 \quad}
 \tag{TB17}
\]

throughout the same enclosure. This includes the `cosh(k_B)` factor
in TB11; the failure is not a missing scalar normalization correction.
The changing source packet in B is a genuine extra term.

The finite failure is also executed. At `t=9/40`, strengthen f by
the return transmission `tau=t^3/4=729/256000`, leaving all other
D couplings and all six source weights fixed. Then

\[
 \ell_e^{\rm before}\simeq0.004771526416,
 \qquad\ell_e^{\rm after}\simeq0.004766901642,
 \qquad
 (\ell_e^{\rm after})^2\rho^6
                     <(\ell_e^{\rm before})^2.
 \tag{TB18}
\]

The last comparison is exact rational arithmetic. Since both
responses and rho are positive, it is precisely the failure of
the proposed bound `ell_after >= rho^(-3) ell_before`.

This is physically realizable in the original `3 x 2 x 2` free
box. Take D to be the bottom six-spin ladder and C the connected
top layer. The original three-bond returns for e and f share a
vertical edge. Assign beta/2 to each copied vertical leg and beta
to each top horizontal edge. Their total physical edge budgets
are at most beta. FT's private-interior construction and
`tanh(beta/2)>=t/2` allow each return to be weakened to `t^3/4`.
Thus TB18 is not based on a surrogate graph with deleted D bonds
or on an unpaid overlap. The initial homogeneous D itself is
already an actual free complement.

These examples disprove the specified monotonicity and normalizer
claims. They do not prove that every more informative two-port
transport inequality must fail. TB5 retains exactly the source
information missing from those claims.

## 5. Exact full-source transfer through a chain of loopy pieces

Consider a graph assembled in a chain through separators S_i of
two spins. A cell may have a left and a right separator, so its
local kernel has four boundary spins in total. All other cell
interiors are disjoint; all original bonds and source coefficients
are assigned once. Internal cycles are allowed. Let

\[
 T_i(s,t;h)=
   \sum_{\sigma_{I_i}}c_i\exp[H_i(s,\sigma_{I_i},t)
                                +hY_i(s,\sigma_{I_i},t)],
 \quad s,t\in\{\pm1\}^2,
 \tag{TB19}
\]

where c_i is any convenient source-independent normalization.
Boundary consistency can be imposed by zero entries if a chosen
decomposition repeats a physical spin. The complete source MGF is

\[
 \frac{Z(h)}{Z(0)}
 =\frac{v_0(h)T_1(h)\cdots T_m(h)\mathbf1}
        {v_0(0)T_1(0)\cdots T_m(0)\mathbf1}.
 \tag{TB20}
\]

The h-series only needs degrees zero through four. Each forward
message has four spin states and five source coefficients. Multiplying
one message by one cell jet is a fixed-size operation after the cell
jet is known. Scalars depending on couplings but not h may be removed
from each cell or from each forward message: they cancel in TB20.
This is exact cancellation, not an inequality with a product of
local normalizer losses.

For bounded cell interiors the arithmetic operation count is linear
in the number of cells. Exact integer bit lengths can grow with the
chain length; a constant-bit-cost claim is not intended. A large
loopy cell still requires its conditional degree-four jet to be
computed or bounded. The four-state boundary does not solve that
local problem by itself.

Applying TB20 at the initial and final physical reduced couplings
gives

\[
 \boxed{\quad
 T_{\rm chain}(C)
 :=\mathscr D_{D+L}(Y)-\mathscr D_D(Y)
 =I_{\rm red}(L),\qquad 0\le T_{\rm chain}(C)\le I_C.
 \quad}
 \tag{TB21}
\]

The last two inequalities are the inherited CJN and physical-return
comparison; the difference itself is exact full-source transfer.
This is an executable finite certificate, not a claim that a signed
boundary packet is monotone. Interval-valued input jets would need
their own error bounds when taking the fourth-cumulant difference.

### Explicit ladder recurrence

Let the rail transmission be t=p/q and the rung transmission
r=u/v. For column state s=(s_1,s_2), use the integer rung weight
`v+u s_1 s_2`. Moving from state s to t=(t_1,t_2) multiplies by

\[
 W(s,t)=(v+u t_1t_2)(q+p s_1t_1)(q+p s_2t_2).
 \tag{TB22}
\]

If the new column source is `x(t)=w_1 t_1+w_2 t_2` and `M_k(s)`
is the current unnormalized kth raw moment, then

\[
 M_k^{\rm new}(t)=\sum_s W(s,t)
          \sum_{j=0}^k{k\choose j}M_j(s)x(t)^{k-j},
 \qquad 0\le k\le4.
 \tag{TB23}
\]

After the last column set `m_k=sum_s M_k(s)/sum_s M_0(s)` and
`D=3m_2^2-m_4`. Heterogeneous integer source weights are allowed;
rational weights can be cleared by one common scaling. No source
coefficient is replaced by a boundary average. The checker compares
this recurrence with a fresh six-spin enumeration using weights
`(1,3,2,4,5,1)` and distinct rung/rail transmissions before using
it on 128 spins.

## 6. An all-length physical certificate with local boundary costs

For m>=2 let

\[
 H_m=\{0,\ldots,m-1\}^3,\qquad
 D_m=\{(i,j,0):0\le i<m,\ j=0,1\},\qquad C_m=H_m\setminus D_m.
 \tag{TB24}
\]

The induced original graph on D_m is the full ladder with 2m
vertices and `3m-2` bonds. Its entire support is biconnected.
Deleting any internal two-spin column disconnects its left and
right portions. C_m is connected: the slab z>=1 is connected,
and every remaining bottom-layer vertex has an upward neighbor
in that slab. The same D and paths fit in the smaller `m x 2 x 2`
box, where C is just its connected top ladder.

For every rung e_i choose the original path

\[
 (i,0,0)\to(i,0,1)\to(i,1,1)\to(i,1,0).
 \tag{TB25}
\]

Their interiors are disjoint. They use no original edge twice,
so full original coupling beta can be used on all three bonds.
Exact source-free path integration gives the rung increment

\[
 \tau=t^3,\qquad L=\operatorname{atanh}(t^3),\qquad
 r_{\rm final}=\frac{t+t^3}{1+t^4}.
 \tag{TB26}
\]

All original D rails and rungs are retained; every selected pair
is a nonbridge. Work along the simultaneous increase `J_i(s)=beta+sL`
of the m rungs. The fixed full source is
`Y=sum_(x in D_m) sigma_x`.

### Pay an exterior tail by its two boundary spins

For an interior rung, take the free three-column window centered
on it. Each nonempty exterior tail attaches at the two spins of
one end column. In the tail graph each such terminal is a leaf,
attached through an unchanged rail of transmission t. Thus its
two-terminal correlation is exactly

\[
 g_{\rm tail}=t^2G_{\rm interior}(u,v)\le t^2,
 \qquad 0\le k_{\rm tail}\le\operatorname{atanh}(t^2).
 \tag{TB27}
\]

There can be two tails. For an end rung use the first or last
two-column window, with at most one tail. This argument retains
every exterior bond in its true conditional partition function.
It does not replace the actual complement by a cut ladder.

For the lower bound alone, restrict the source to the chosen window.
The marked first-response sign in RC12--RC13 gives
`ell_e(Y) >= ell_e(Y_window)` in the same full law, because the
omitted source coefficients occur in a sum with nonnegative marked
responses. Only after this stated restriction are the exterior
tails source-free, allowing TB8--TB12. The exact full-source
transfer of Section 5 uses no such restriction.

Let `ell_3(t)` be the middle-rung response of the free homogeneous
three-column window with unit source on all six spins, and `ell_2(t)`
the rung response of the free square with unit source on all four
spins. The new exact Bernstein calculation proves

\[
 \ell_3(t)>100,\qquad\ell_2(t)>50
       \quad(2043/10000\le t\le1/4).
 \tag{TB28}
\]

For the three-column window there are at most three rung increases
and two effective boundary couplings. TB12 gives, at every s,

\[
 \ell_{e_i}^{D_m+sL}(Y)
  >100\,e^{-3(3L+2\operatorname{atanh}(t^2))}.
 \tag{TB29}
\]

For an end rung the analogous bound is
`50 exp[-3(2L+atanh(t^2))]`. These estimates concern derivatives
of the fixed original full source; the source restriction was
only a positive lower-bound step, never a change of that source
along the interpolation.

Put `a=2043/10000`, `b=1/4`. Since `L>=t^3>=a^3`, use the
following rational weakenings of the exponential factors:

\[
 \begin{split}
 L\ell_{e_i}^{D_m+sL}(Y)
 &>100a^3\left(\frac{63}{65}\right)^5
             \left(\frac{15}{17}\right)^3
  =\frac{228492322114903190127}{456040627250000000000}
  >\frac12,\\
 L\ell_{e_{\rm end}}^{D_m+sL}(Y)
 &>50a^3\left(\frac{63}{65}\right)^3
             \left(\frac{15}{17}\right)^2
  =\frac{19189747385143461}{63493300000000000}
  >\frac3{10}.
 \end{split}
 \tag{TB30}
\]

For example, `exp(-9L)>=exp(-10L)>=(63/65)^5` and
`exp[-6 atanh(t^2)]>=(15/17)^3`. At an end, weaken the odd
boundary exponent three to four. The two coefficients in TB30
are approximately `0.5010350141` and `0.3022326353`.

Integrate the m physical responses, using the m-2 interior rungs
and two ends. The physical comparison gives

\[
 I_C\ge I_{\rm red}
   =\int_0^1 L\sum_i\ell_{e_i}^{D_m+sL}(Y)\,ds
   >\frac{m-2}{2}+\frac6{10}
   =\frac m2-\frac25.
 \tag{TB31}
\]

For m=2 both windows are the complete free square; allowing a
nonexistent tail merely weakens the estimate, so the same conclusion
holds. The cost in TB29 is independent of the total number of
updates in this one giant final biconnected block.

## 7. Executed certificate and remaining original-law question

The new [checker](two-terminal-block-certificate.py) and
[exact record](two-terminal-block-certificate.json) contain:

- A degree-26 Bernstein sign certificate for TB14 and a degree-33
  certificate for TB17, on the whole rational enclosure. These
  are integer moment numerators, not sampled floating-point signs.
- The finite physical failure TB18, including its shared-edge
  coupling budgets, and the exact two-sector full-source gluing
  TB5--TB6 on that six-spin graph.
- Degree-12 and degree-21 Bernstein certificates for the two
  window bounds TB28, and the exact rational comparisons TB30.
- The 64-column actual induced ladder, its biconnectivity, all
  62 two-vertex column separators, all 64 nonbridge returns, and
  every physical edge budget. The larger free-cube complement is
  certified by the explicit connected-slab construction in TB24.
- The full-source transfer calculation at the three rational
  transmissions below. These displayed decimals summarize exact
  rational values stored in the record.

| t | Initial variance, all 128 D spins | Initial fourth deficit | Full reduced gain |
| --- | ---: | ---: | ---: |
| 2043/10000 | 255.9338573 | 3094.858211 | 108.4486313 |
| 9/40 | 278.0752385 | 4073.731332 | 191.9306965 |
| 1/4 | 308.6138450 | 5725.112202 | 372.7063149 |

The thin original box has 256 spins and 508 bonds. The free-cube
embedding has 262,144 spins and 774,144 bonds. Both have the same
actual 128-spin D graph, its 190 retained bonds, and its selected
return matrix. The calculation sums 64 four-state messages, not
the spin states of either original box or of the 128-spin ladder.

```sh
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/two-terminal-block-certificate.py
```

To realize C_m under the original marked current law, give the
original source positive weight also at a site z in C_m, without
changing its restriction to D_m. Repeated marks `(z,z)`, positive
even currents on a spanning tree of C_m, and zero currents on the
cut and on D_m give positive original weight and complete marked
component exactly C_m. This establishes support only. Sampling
that favorable component again, conditioning the original law
on its occurrence, or replacing it by a transfer-derived law
would change the original-Q selection and is not done here.

The useful next interface is now sharper. A source-free two-spin
boundary can be paid uniformly even when its interior is large.
A source-bearing boundary needs source jets or a further proved
comparison that controls their changing contribution; TB17 rules
out simply importing the source-free normalizer. Exact packets
make finite chains executable and preserve their full amplitude,
but do not provide original-Q frequencies or diffuse critical
amplitude at growing scale. The uniform analytic window bound
deliberately retains only bounded windows' source contributions.
It must not be promoted to an estimate for all distant source
marks merely because the full transfer computation retains them.

For a valid selection, TB21 is nevertheless an actual pointwise
certificate. The inherited original-response interface remains

\[
 E_{\mathbb Q}T_{\rm chain}\ge\theta K_H
 \quad\Longrightarrow\quad
 \frac{K_H}{v_H^2}\ge\frac{3\theta^2}{25},
 \tag{TB32}
\]

with RC/SR's original finite-volume and source-normalization
qualifications. No lower bound in the premise of TB32 is proved
by the constructed support event or by its exact finite transfer.

## Sources and scope

- [collective-response-certificate.md](collective-response-certificate.md),
  RC12--RC14: the marked CJN coefficient theorem, repeated-mark
  leaf extension, and exponent-three response transport. The
  marked positive-source expansion, rather than an unproved
  polarization of a scalar inequality, is used in Section 6.
- [cyclic-block-return-response.md](cyclic-block-return-response.md),
  CB2--CB4 and CB9--CB15: the articulation comparison from which
  the present two-spin exploration starts. TB14 explains why
  that argument does not extend unchanged.
- [collective-response-flow.md](collective-response-flow.md),
  CR1--CR8 and its current-law interface; and
  [sequential-return-certificates.md](sequential-return-certificates.md):
  the fixed actual source, physical reduced gain, and original-Q
  scope. Nothing here changes that selection.
- [corridor-response-reduction.md](corridor-response-reduction.md) and
  [four-terminal-response.md](four-terminal-response.md): exact
  source-free path reduction and the FT coupling-budget construction.
  The disjoint ladder paths need only the former; the two prospective
  returns in TB18 use the latter to pay their common original edge.

The finite gluing identities, boundary-source obstruction, exact
transfer recurrence, local-window certificate, and their executions
are derived here. No literature-priority claim is made for elementary
two-spin elimination or transfer-matrix arithmetic.
