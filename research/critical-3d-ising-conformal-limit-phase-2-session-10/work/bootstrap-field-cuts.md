# Affine certificates from field-removal GHS on the seven-site star

Date: 2026-10-29 (UTC). Session-10 continuation from
`TheorySwampland/ising-model-cache@b5775d1ec486153a2fba37a7ec23cbb7b6e922b5`.
The root `AGENTS.md` and this unit's `ENTRY.md` were read in full for this
round. This is a new finite-bootstrap calculation, not a repeated audit of
the earlier witness or a claim about a conformal scaling limit.

## 1. Result and admissible family

The earlier [star construction](star_pinned_obstruction.md) exhibits one
probability-positive, centrally Gibbsian family with vanishing distinct-leaf
pinned response. The field-removal inequality
[FP2](field-removal-pin-certificate.md) excludes that family. Here a small
set of affine cuts proves a positive bound over an entire strengthened
seven-site feasible slice, without using the witness's special orbit masses.

Let

\[
 S_\star=\{0,\pm e_1,\pm e_2,\pm e_3\},\qquad
 t=\tanh\beta\in[1/5,1/4].
\]

Consider any probability law on this support with spin-flip and cubic
symmetry and the exact central single-site Gibbs identity. Write

\[
\begin{aligned}
 r&=E(\sigma_0\sigma_{e_1}),\\
 q_o&=E(\sigma_{e_1}\sigma_{-e_1}),\qquad
 q_p=E(\sigma_{e_1}\sigma_{e_2}),\\
 u_A&=E(\sigma_0\sigma_{e_1}\sigma_{-e_1}\sigma_{e_2}),\\
 u_B&=E(\sigma_0\sigma_{e_1}\sigma_{e_2}\sigma_{e_3}).
\end{aligned}
\tag{BC1}
\]

There are two orbits of three distinct leaves. Type A contains an opposite
pair; type B uses three different coordinate axes. Their negative third
cumulants after pinning the center plus are

\[
 T_A=r(q_o+2q_p)-u_A-2r^3,\qquad
 T_B=3rq_p-u_B-2r^3.
\tag{BC2}
\]

Impose the supported reflection row and plaquette-deletion row derived
below, together with FP2 for a distinguished leaf perpendicular to the other
two. All these constraints hold for the actual lattice model. Any additional
constraints from the previous probability, GKS, MTP2, reflection, or
ordinary one-plus-pin GHS classes may also be imposed; the proof applies to
the resulting smaller family. The previous requirements `T_A=T_B=0` are
objectives to be excluded, not requirements of this strengthened family.

At fixed construction parameter `r=3/10`, the result is

\[
 \boxed{T_A,T_B\ge\frac1{846000}}
 \qquad(1/5\le t\le1/4).
\tag{BC3}
\]

A certified parameter window is

\[
 \boxed{T_A,T_B\ge\frac1{21154500}}
 \quad\left(\frac15\le t\le\frac14,
 \quad\frac{299}{1000}\le r\le\frac{301}{1000}\right).
\tag{BC4}
\]

These are lower bounds on every feasible slice, not exact attained minima.
Section 6 proves nonemptiness of the strengthened family on a nontrivial
subrectangle. Neither `r=3/10` nor the displayed narrow `r` window is asserted
to contain the actual critical nearest-neighbor correlation. The broader
parameterized conclusion is (BC12), which can be combined with independently
certified bounds on that correlation.

## 2. A covariance floor from DLR, reflection, and one loop

### 2.1 One exact central-DLR consequence

Put `S=\sum_{a\sim0}\sigma_a` and

\[
 A(t)=\tanh(2\beta)=\frac{2t}{1+t^2}.
\]

For `S\in\{0,\pm2,\pm4,\pm6\}`, concavity of `tanh` on the positive
half-line gives

\[
 S\tanh(\beta S)\le\frac{A(t)}2 S^2.
\tag{BC5}
\]

This finite inequality also has a rational certificate. If
`B=\tanh(4\beta)` and `C=\tanh(6\beta)`, then

\[
\begin{aligned}
2A-B&=\frac{16t^3}{(1+t^2)(1+6t^2+t^4)},\\
3A-C&=\frac{64t^3}{1+15t^2+15t^4+t^6}.
\end{aligned}
\tag{BC6}
\]

For `|S|=4,6`, the slack in (BC5) is respectively `4(2A-B)` and
`6(3A-C)`; for `S=0,\pm2` it vanishes. All denominators are positive.

The central DLR equation and the counts of three opposite and twelve
perpendicular unordered leaf pairs give

\[
 E[S\tanh(\beta S)]=6r,\qquad
 E S^2=6+6q_o+24q_p.
\]

Consequently the following affine row is valid:

\[
 D:=1+q_o+4q_p-\frac{2r}{A(t)}\ge0.
\tag{BC7}
\]

This is a consequence of the complete central DLR identity, not a new
conditional independence assertion about the leaves.

### 2.2 One precisely supported reflection row

Reflect across `x_1=x_2`, so
`\theta(x_1,x_2,x_3)=(x_2,x_1,x_3)`. Both spins in

\[
 O=\sigma_{e_1}-\sigma_{-e_2}
\]

lie in the strictly positive half-space `x_1-x_2>0`, and their reflected
spins lie in the star as well. Site reflection positivity gives

\[
 0\le E[O\theta O]=2(q_p-q_o).
\]

Thus `R:=q_p-q_o\ge0` is an available LP row. Combining it with (BC7),

\[
 q_p\ge f_1(t,r):=\frac{2r/A(t)-1}{5}
 =\frac{r(1+t^2)/t-1}{5}.
\tag{BC8}
\]

In the original cubic model this is an actual site-reflection positivity
statement. The plane is a lattice separator; a nearest-neighbor edge
changes `x_1-x_2` by at most one and cannot jump from the strictly positive
to the strictly negative half-space. The usual free-box reflection argument
therefore supplies this row and passes to the free-state limit. No reflection
of a point outside the represented support is needed to evaluate the row.

### 2.3 The complementary plaquette row

Retain only the four edges of the plaquette with corners
`0,e_1,e_1+e_2,e_2`. The opposite-corner correlation of this four-cycle is

\[
 f_2(t)=\frac{2t^2}{1+t^4}.
\]

Ferromagnetic correlation monotonicity under restoring deleted edges gives

\[
 P:=q_p-f_2(t)\ge0.
\tag{BC9}
\]

This is the same plaquette input used in the earlier star relaxation. The
external plaquette corner does not become a represented random variable;
only the rigorous lower bound is imported. In particular, no missing leaf
DLR equation has been manufactured.

For the perpendicular covariance under the center-plus pin, put

\[
 x=q_p-r^2,\qquad
 g(t,r)=\max\!\left\{
 \frac{r(1+t^2)/t-1}{5},\frac{2t^2}{1+t^4}
 \right\}-r^2.
\tag{BC10}
\]

Equations (BC8)--(BC9) prove `x\ge g(t,r)` for every candidate in the
stated family. Neither individual row gives the positive uniform covariance
floor used below throughout the whole interval. Their complementary ranges
are the reason to retain both.

## 3. The selected field-removal row is convex at fixed r

Among any three distinct neighbors of the origin, a member is perpendicular
to the other two. For type A choose the member outside the opposite pair;
for type B choose any member. Call it `a`, and call the others `b,c`.

For either type, cubic symmetry makes

\[
 G_{0a}=r,\qquad
 C^0_{ab}=C^0_{ac}=q_p-r^2=x.
\]

Applying FP2 with this distinguished `a` gives

\[
 T_A,T_B\ge\alpha(t,r)x^2,\qquad
 \alpha(t,r)=\frac{2t}{1-tr}>0.
\tag{BC11}
\]

At fixed `r`, each `T` in (BC2) is affine in the moment variables and the
right side of (BC11) is a convex square of an affine quantity. This geometry
turns the field-removal polynomial into a convex epigraph constraint.
Generic field-removal rows with two different covariances need not have this
property, and this note makes no such claim for them.

Together with (BC10), the parameterized certificate is

\[
 \boxed{T_A,T_B\ge
 \frac{2t}{1-tr}\,[g(t,r)_+]^2},
 \qquad g_+=\max(g,0).
\tag{BC12}
\]

If `g>0`, square monotonicity on the positive half-line proves the bound.
If `g\le0`, (BC11) still proves the asserted nonnegative lower bound.
Ordinary GHS at every possible pin can be added, but it is not needed for
this deduction. The new model input doing the additional work is GHS after
the specified pin-edge deletion, whose validity for true lattice marginals
is proved in [field-removal-pin-certificate.md](field-removal-pin-certificate.md).

## 4. Continuous parameter intervals and exact LP dual rows

For `0<t<1` and `r\ge0`, `f_1` decreases in `t` and increases in `r`,
whereas `f_2` increases in `t`. Indeed,

\[
 \partial_t f_1=\frac{r(t^2-1)}{5t^2},\qquad
 f_2'(t)=\frac{4t(1-t^4)}{(1+t^4)^2}.
\tag{BC13}
\]

Also `\alpha` increases in both nonnegative parameters when `tr<1`.
For a rational parameter cell `[l,u]\times[a,b]`, valid outward bounds are

\[
\begin{aligned}
 x&\ge\delta_{\rm cell}:=
 \max\{0,f_1(u,a)-b^2,f_2(l)-b^2\},\\
 \alpha(t,r)&\ge\alpha(l,a).
\end{aligned}
\tag{BC14}
\]

The first displayed inequality in (BC14) uses pinned covariance positivity
for the `0` entry of the maximum. It holds in the full stated positivity
family and in the true model. If only the reduced rows (BC7)--(BC9) are kept,
omit that `0` entry; a nonpositive floor then yields only `T\ge0` through
(BC11). Every cell used here has a strictly positive floor from one of the
two explicit rows, so this distinction does not affect either certificate.

Split the `t` interval at `s=43/200`. On `[1/5,s]` use `f_1`; on
`[s,1/4]` use `f_2`. The exact arithmetic gives:

| r range | certified covariance floor δ | uniform α lower bound a₀ | certified T lower bound a₀δ² |
| --- | --- | --- | --- |
| `{3/10}` | `1/600` | `20/47` | `1/846000` |
| `[299/1000,301/1000]` | `1/3000` | `2000/4701` | `1/21154500` |

For example, the low-cell scalar remainder at fixed `r=3/10` is exactly

\[
 f_1(43/200,3/10)-(3/10)^2-1/600
 =\frac{391}{1290000}>0.
\]

For the entire `r` window, its outward counterpart is

\[
 f_1(43/200,299/1000)-(301/1000)^2-1/3000
 =\frac{1003}{16125000}>0.
\]

The exact positive high-cell remainders are included in the JSON
certificate. These are interval proofs from (BC13), not assertions inferred
from endpoint samples of an unspecified function.

### 4.1 One tangent is enough for the displayed positive gap

For any constant `a_0\le\alpha(t,r)` and rational `h`, (BC11) implies
the affine row

\[
 T\ge a_0\{2h(q_p-r^2)-h^2\},\qquad T\in\{T_A,T_B\},
\tag{BC15}
\]

because `x^2-(2hx-h^2)=(x-h)^2\ge0`. At fixed `r` this is a genuine
one-copy LP row. A field-removal condition is not silently being treated as
linear before this certified relaxation.

Take `h=\delta` from the table and define its nonnegative slack

\[
 S_T=T-a_0\{2\delta(q_p-r^2)-\delta^2\}\ge0.
\]

The exact dual identities are

\[
\begin{aligned}
 T-a_0\delta^2
 &=S_T+\frac{2a_0\delta}{5}(D+R)
       +2a_0\delta\{f_1(t,r)-r^2-\delta\},\\
 T-a_0\delta^2
 &=S_T+2a_0\delta P
       +2a_0\delta\{f_2(t)-r^2-\delta\}.
\end{aligned}
\tag{BC16}
\]

Use the first identity on the low cell and the second on the high cell.
All row multipliers and the relevant scalar remainder are nonnegative.
Thus the constant lower bound follows from an explicit nonnegative
combination of affine inequalities. No numerical dual solution is required.

At `r=3/10`, the nontrivial multipliers are `1/3525` on each of `D,R`
in the low cell and `1/705` on `P` in the high cell; the tangent row has
multiplier one. For the `r` window they are respectively `4/70515` and
`4/14103`. These constants and both formal identities are checked exactly.

The window statement is a uniform family of fixed-`r` certificates. If `r`
is itself an optimization variable, `r^2`, `rq_p`, and `r^3` are nonlinear
moment products. One must represent those products through an explicitly
justified lift or certified additional envelopes. A parameter-window bound
does not by itself turn an unrestricted one-copy nonlinear program into an
LP. The companion replica construction addresses that separate issue.

### 4.2 A finite approximation rule for more than one tangent

Suppose a known covariance interval is `0\le x\le U`, and choose rational
tangent centers including its endpoints with maximum spacing `h`. Then

\[
 0\le x^2-\max_c(2cx-c^2)\le h^2/4.
\tag{BC17}
\]

If a parameter cell has `a_-\le\alpha\le a_+`, the corresponding
finite affine envelope has a certified error bound

\[
 0\le\alpha x^2-a_-\max_c(2cx-c^2)
 \le(a_+-a_-)U^2+a_-h^2/4.
\tag{BC18}
\]

This follows by selecting the nearest tangent center. It gives an explicit
stopping tolerance for refining parameter cells and tangent meshes. For the
present moment slice one may take `U=1-r^2`, once pinned association supplies
`x\ge0`. The one-tangent proof above already closes the requested positive
gap; no extra numerical optimization or mesh refinement was performed.

## 5. What this proves about the distinct pinned objective

There are twelve unordered triples of type A and eight of type B. Thus
the ordered distinct-leaf sum at the center obeys

\[
 \sum_{\substack{a,b,c\sim0\\a,b,c\ \mathrm{distinct}}}
 K_0(a,b,c)=72T_A+48T_B\ge\frac1{7050}
 \quad\text{when }r=3/10.
\tag{BC19}
\]

The result concerns the distinct-site response selected in
[distinct_pin_budget.md](distinct_pin_budget.md). It does not rely on the
automatic repeated-index contribution to a pinned third cumulant. Its
usefulness here is methodological: explicit local model operations can
produce probability-compatible LP cuts that force a nonzero distinct
response throughout a parameter region.

It remains a local statement. The fixed-neighborhood localization bound in
[finite-scale-gates.md](finite-scale-gates.md) still prevents translation and
summation of a fixed local floor from establishing a nonzero macroscopic
fourth-cumulant limit. No scale propagation conclusion is inferred from
(BC3), (BC4), or (BC19).

## 6. A nonempty subrectangle, and the missing leaf DLR equations

For a direct feasibility check, consider the auxiliary finite ferromagnet
on the same seven spins with weight

\[
 \mu_{\beta,\lambda}(\sigma)\ \propto\
 \exp\!\left\{\beta\sigma_0\sum_{j=1}^6\sigma_j
       +\lambda\sum_{1\le j<k\le6}\sigma_j\sigma_k\right\},
 \qquad\lambda\ge0.
\tag{BC20}
\]

The auxiliary leaf interactions are a device for exhibiting feasibility of
the specified relaxation. This graph is not being identified with the
nearest-neighbor cubic lattice.

At `\lambda=0`, the center-leaf correlation is `t`. As
`\lambda\to\infty`, all leaves align, and it tends to `\tanh(6\beta)`.
Continuity therefore realizes every intermediate `r`. This measure has
exact central DLR, full shell permutation symmetry, ordinary GKS and MTP2,
ordinary GHS after any single plus pin, and all field-removal GHS rows on
the genuine center-leaf edges, in either orientation. For a center pin,
the field on a leaf includes precisely the removable amount `\beta`;
for a leaf pin, the field at the center includes that same amount. Removing
it leaves a ferromagnet with nonnegative fields. Extra fields produced by
the auxiliary leaf interactions are also nonnegative.

The axis and diagonal site-reflection positivity classes used in the star
certificate hold as well. Condition on the spins fixed by a reflection.
If `S_+` and `S_-` sum the leaves on its two sides, their cross interaction
is `\lambda S_+S_-`. Its kernel has the positive expansion

\[
 e^{\lambda S_+S_-}
 =\sum_{n\ge0}\frac{\lambda^n}{n!}S_+^n S_-^n.
\]

The remaining factors split into a half-space factor and its reflection.
This proves the required conditional Gram positivity. The supported bond
reflection reduces to the center-leaf pair and is positive because `r\ge0`.
Every nonzero translation of the star overlaps it in at most two sites, so
its supported translation identities are only one- and two-point identities;
the stated symmetries supply them. The checker enumerates these overlaps.

Full shell permutation symmetry gives `q_o=q_p`. Hence (BC7) implies
`q_p\ge f_1(t,r)` without needing to check the auxiliary coupling explicitly.
For the whole subrectangle

\[
 t\in[1/5,21/100],\qquad r\in[299/1000,301/1000],
\tag{BC21}
\]

the following inequalities hold with strict rational margins:

\[
\begin{gathered}
 r>t,\qquad r<\tanh(6\beta),\\
 r\ge\frac{t+t^3}{1+t^4},\qquad
 f_1(t,r)\ge\frac{2t^2}{1+t^4}.
\end{gathered}
\tag{BC22}
\]

The last two are precisely the edge and perpendicular plaquette floors.
For example, they follow by comparing `r=299/1000` and `t=21/100`
at the appropriate outward endpoints, using (BC13); the edge floor is
increasing because its derivative numerator is
`(1-t^2)(1+4t^2+t^4)>0`. The checker records all four positive margins.
The earlier free-star lower bounds on even moments also hold by adding the
auxiliary ferromagnetic edges. Consequently the strengthened listed
seven-site family is nonempty throughout (BC21), including `r=3/10`.
Nonemptiness outside this subrectangle is not asserted.

The construction also makes the missing equations explicit. A leaf such as
`e_1` has five nearest neighbors outside the seven-site support:

\[
 2e_1,\quad e_1\pm e_2,\quad e_1\pm e_3.
\]

No current seven-site candidate is required to satisfy its full lattice DLR
conditional law involving those spins. Including all such neighbors for all
six leaves enlarges the support to the twenty-five-site `\ell^1` ball of
radius two. The current affine cuts remain valid on the projection from
that larger system, but they do not supply its missing joint variables or
mixed Gibbs identities. The auxiliary graph's feasibility is evidence
about this finite relaxation alone.

## 7. Certificate and scope of verification

[bootstrap-field-cuts.py](bootstrap-field-cuts.py) uses only the Python
standard library and exact `Fraction` arithmetic. It checks:

* The cleared polynomial identities in (BC6), the derivative numerators
  used for interval envelopes, both generic dual identities (BC16), and
  the tangent-square identity.
* The exact supported reflection polynomial, all twenty distinct-leaf
  geometries, pair multiplicities in `E S^2`, and supported translation
  overlap sizes.
* The two continuous-interval certificates, their outward scalar slacks,
  their dual multipliers, and the nonempty subrectangle's rational margins.

Run, from the directory containing the files:

```bash
UV_CACHE_DIR=/tmp/session10-bootstrap-uv uv run --no-project python bootstrap-field-cuts.py --output bootstrap-field-cuts.json
```

The checker does not re-run the earlier witness, require SciPy, choose a
numerical optimum, prove the GHS or reflection positivity theorems, certify
an actual critical value of `r`, or claim lattice realizability of the
auxiliary graph. The written proof identifies the model inputs. All
interval arithmetic margins and the actual affine certificate are in
[bootstrap-field-cuts.json](bootstrap-field-cuts.json).

The new result is the finite dual/convex-cut construction (BC7)--(BC18) and
its uniform positive bound for the full stated family. Its GHS edge-removal
input is the preceding session-10 [field-removal proof](field-removal-pin-certificate.md).
The plaquette lower bounds, first-support symmetries, and positivity classes
are those already specified in [star_pinned_obstruction.md](star_pinned_obstruction.md).
No literature-priority claim is made for the elementary reflection,
concavity, tangent-envelope, or auxiliary-ferromagnet arguments.
