# A complete local weight for a collared anomalous component

Date: 2026-10-28 (America/Los_Angeles). Exploration continuation from
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. The full unit ENTRY was read.
These are author derivations, without an independent audit or a claim
that the original conformal-limit problem is solved.

## 1. Outcome and retained object

At one fixed common cell scale, an ordinary separator has an exact
finite-range density before its response labels are compressed. This
note integrates all separator spins in any finite cell region and
pushes the result to **every response label affected by that integration**.
The result is a positive local marked kernel. It retains the whole
cell partition function, the exact low-mode means, the finite shape
label, the full bad-branch boundary record, and all generated many-spin
dependence.

The local kernel depends only on a raw separator collar at coarse
graph distance at most two. Its complete logarithmic weight, relative
to an explicitly specified combinatorial fiber measure, has a
surface-order bound `132 beta_c n^2 |C|`. Hard support is kept in that
reference measure; it is not replaced by a product alphabet measure.
Section 8 sharpens the dependence on the exterior: the collar contains
at most `8 n^2 b(C)` spins, and absorbing the entire strong interior
action gives a complete marked density bound `18 beta_c n^2 b(C)`,
where `b(C)` counts exposed coarse edges.
Separated components factor **conditional on the same raw exterior**.
Their exterior law remains the true marginal of the original Ising
state.

This is a zero-source integration statement, not just a conditional
source-function approximation. It also gives a limited, explicit
answer to the locality problem: the raw collar is retained as a hidden
variable. No locality theorem for the response record alone follows.
The actual-law smallness and connected-family sums of the resulting
subprobability kernels are treated in the companion weighted-activity
note. Surface-order worst-record bounds alone are not uniform in the
cell side.

Section 8 further absorbs the complete internal strong action into a
specified reference. The remaining exterior dependence then costs
at most `18 beta_c n^2 b(C)` in normalized log density, with `b(C)`
the number of exposed coarse edges, and the raw collar contains at
most `8n^2 b(C)` spins. This keeps every hard compatibility constraint.

## 2. One separator geometry and its exact density

Fix `n=2^N>=2`, set `m=n+1`, and index cells by `z in Z^3`. Use disjoint
canonical blocks and open interiors

\[
B_z=mz+\{0,\ldots,n\}^3,\qquad
Q_z=mz+\{1,\ldots,n\}^3,\qquad
S_z=B_z\setminus Q_z.
\tag{CW1}
\]

The raw separator is `S=union_z S_z`; it is the set where at least one
coordinate is a multiple of `m`. Write `eta` for its spin configuration
and `nu` for its true marginal under the specified infinite-volume
critical free state `mu`. The nearest separator neighbors `Gamma_z`
of the interior `Q_z` are the six face patches of `n^2` sites each.
They belong only to separator blocks with indices

\[
z,\quad z+e_1,\quad z+e_2,\quad z+e_3.
\tag{CW2}
\]

The separator intersections along lines and at corners are included
in `S_z`, even though they need not belong to any `Gamma_z`. Keeping
these spins avoids an unnoticed extra integration at the coarse
edges.

Let `E_S` be the original nearest-neighbor edges with both endpoints
in `S`. Define the exact interior partition function

\[
Z_z(\eta_{\Gamma_z})
=\sum_{\sigma_{Q_z}}
\exp\left\{
\beta_c\sum_{\{x,y\}\subset Q_z}\sigma_x\sigma_y
+\beta_c\sum_{\substack{x\in Q_z,y\in\Gamma_z\\x\sim y}}
\sigma_x\eta_y\right\},
\qquad
Z_z^{\rm f}=\sum_{\sigma_{Q_z}}
e^{\beta_c\sum_{\{x,y\}\subset Q_z}\sigma_x\sigma_y}.
\tag{CW3}
\]

The first edge sum contains only nearest-neighbor edges. Counting the
`6n^2` boundary edges gives, for every raw boundary,

\[
e^{-6\beta_c n^2}
\le \frac{Z_z(\eta_{\Gamma_z})}{Z_z^{\rm f}}
\le e^{6\beta_c n^2}.
\tag{CW4}
\]

All coefficients in these partition functions are retained. No
quadratic or pair-interaction truncation is made.

For any finite set of separator variables, the conditional density of
`nu` is the product of the incident separator-edge factors and the
interior factors `Z_z` whose boundary intersects that set. This follows
by applying the ordinary Ising DLR equation to that finite separator
set together with the interiors it touches, then summing each interior
independently. The same finite algebra holds in a finite aligned box
with a specified raw exterior boundary. The probability estimate
imported later from BE is used only under its actual-state law, not
uniformly over all such finite boundary prescriptions.

## 3. Exact integration of one region

Let `C` be any nonempty finite set of coarse cell indices, and put

\[
U_C=\bigcup_{z\in C}S_z,\qquad
I(C)=\{z:\Gamma_z\cap U_C\ne\varnothing\}.
\tag{CW5}
\]

Here `U_C` is a set of microscopic separator sites, whereas `I(C)`
is a set of cell labels. From (CW2),

\[
C\subset I(C)\subset
C\cup(C-e_1)\cup(C-e_2)\cup(C-e_3),
\qquad |I(C)|\le4|C|.
\tag{CW6}
\]

Fix the raw exterior separator configuration `eta` on `S\U_C`, and
write `u` for the spins in `U_C`. The exact unnormalized local weight is

\[
W_C(u;\eta)=
\exp\left\{\beta_c
\sum_{\substack{\{x,y\}\in E_S\\\{x,y\}\cap U_C\ne\varnothing}}
(u\eta)_x(u\eta)_y\right\}
\prod_{z\in I(C)}
\frac{Z_z((u\eta)_{\Gamma_z})}{Z_z^{\rm f}}.
\tag{CW7}
\]

The notation `u eta` means the combined raw separator configuration.
Define

\[
\mathcal Z_C(\eta)=\sum_{u\in\{-1,1\}^{U_C}}W_C(u;\eta),
\qquad
k_C(du\mid\eta)=\mathcal Z_C(\eta)^{-1}W_C(u;\eta).
\tag{CW8}
\]

Then `k_C` is exactly `nu(d eta_UC | eta_(S\UC))`, at every exterior
record of positive conditional support. The displayed formula also
defines a positive finite kernel at all other raw records.

The dependence on the exterior is contained in

\[
\partial_S U_C=
\{y\in S\setminus U_C:\exists x\in U_C,\ x\sim y\}
\ \cup\ \bigcup_{z\in I(C)}(\Gamma_z\setminus U_C).
\tag{CW9}
\]

Every separator block meeting this collar has coarse `ell^1` distance
at most two from `C`. Thus (CW7)--(CW8) are genuinely local kernels in
the raw variables. They do not depend on a distant compressed record.

There are exactly `(3n^2+3n+1)|C|` sites in `U_C`, and at most `6|U_C|`
separator edges incident to it. Combining this count with (CW4) gives

\[
|\log W_C(u;\eta)|\le A_C,
\qquad
A_C:=\beta_c\bigl[6(3n^2+3n+1)+24n^2\bigr]|C|
\le66\beta_c n^2|C|.
\tag{CW10}
\]

This bound is uniform over every raw exterior record, including very
atypical ones. It is surface order per cell, with its scale dependence
explicit.

## 4. Complete response-label weight and hard support

Fix the common chart parameters `0<=J<=N`, `p>=0`, `s>1/2`, `K>0` and finite centered-moment
quantization used in BM40--BM47 and BE18--BE22. Let `T_z` be that exact
deterministic label map on `eta_Gamma_z`: on the good branch it records
the branch bit, the exact low-mode means and the shape label; on the
bad branch it records the branch bit and the complete adjacent raw
boundary. The zero-source score and the map are fixed once throughout
this note. In particular, their definition is not recomputed after
introducing a source.

All labels changed by integrating `U_C` have indices in `I(C)`. Put

\[
t_C(u;\eta)=(T_z(u\eta))_{z\in I(C)},\qquad
\mathsf K_C(\eta,dt)=
\sum_u k_C(u\mid\eta)\,\delta_{t_C(u;\eta)}(dt).
\tag{CW11}
\]

The probability kernel `K_C` is the full conditional law of all those
labels. Its delta factors retain every compatibility condition
between adjacent low-mode coordinates, shape labels and raw bad
records. Even though some label coordinates are written as real
numbers, at each finite `n` and fixed exterior only finitely many
values occur; no fictitious Lebesgue density is introduced.

A useful reference measure is the actual pushforward of uniform
counting measure on the integrated raw spins:

\[
\kappa_C^0(\eta,dt)=
2^{-|U_C|}\sum_u\delta_{t_C(u;\eta)}(dt).
\tag{CW12}
\]

For an admissible label `t`, let `F_C(t;eta)` be its nonempty raw fiber,
and set

\[
V_C(t;\eta)=
\log\left(
\frac1{|F_C(t;\eta)|}
\sum_{u\in F_C(t;\eta)}W_C(u;\eta)\right).
\tag{CW13}
\]

Then the exact entire marked weight is

\[
\boxed{
\mathsf K_C(\eta,dt)=
\frac{e^{V_C(t;\eta)}\kappa_C^0(\eta,dt)}
{\int e^{V_C(t';\eta)}\kappa_C^0(\eta,dt')}.
}
\tag{CW14}
\]

Equation (CW10) immediately implies

\[
|V_C(t;\eta)|\le A_C,\qquad
e^{-2A_C}\le
\frac{d\mathsf K_C(\eta,\cdot)}{d\kappa_C^0(\eta,\cdot)}(t)
\le e^{2A_C}.
\tag{CW15}
\]

This controls a complete nonlinear local label potential without
summing absolute Walsh coefficients or omitting generated terms.
The exact combinatorial reference can still have a large alphabet,
strong dependence between labels and hard zeros. Neither (CW14) nor
(CW15) asserts a bounded potential relative to an independent product
reference on all label values.

In particular, an exterior change can alter a fiber or remove it.
One cannot differentiate the hard constraint as though its support
were fixed. The surface bound applies to the admissible fiber weight,
and does not override this support obstruction.

## 5. Anomalous subkernel and the partition-function ratio

Let `b_z(eta)` be the original zero-source bad indicator, and require
all cells in `C` to be bad. Define the complete marked subkernel

\[
\mathsf B_C(\eta,dt)=
\sum_u k_C(u\mid\eta)
\prod_{z\in C}b_z(u\eta)\,
\delta_{t_C(u;\eta)}(dt).
\tag{CW16}
\]

Its total mass is the local partition-function ratio

\[
p_C(\eta)=\|\mathsf B_C(\eta,\cdot)\|_{\rm TV}
=\frac{\mathcal Z_C^{\rm bad}(\eta)}{\mathcal Z_C(\eta)},
\qquad
\mathcal Z_C^{\rm bad}(\eta)=
\sum_u W_C(u;\eta)\prod_{z\in C}b_z(u\eta),
\qquad 0\le p_C\le1.
\tag{CW17}
\]

For a positive measure, total variation here means its total mass.
Both numerator and denominator are specified finite sums over the
same original separator spins and the same interior partition
functions. Hence this is a checkable zero-source local weight, not
an assumed polymer fugacity.

The branch bits belong to the full output `t`. Thus restricting to a
fixed admissible bad label selects a subprobability mass of `K_C`.
Conditioning on such a label afterward makes its bad event certain.
The scalar `p_C` is the mass **after summing the complete bad mark**;
it is not a small conditional bad probability at each fixed response
record.

Integration in (CW16) forms a marked kernel: any raw spin explicitly
retained by a bad-branch label reappears in that mark. It has not been
discarded. Replacing the kernel by its scalar mass would lose this
part of the prescribed response record and is not an exact
representation of its pushforward.

For comparison with bare counting, set

\[
q_C(\eta)=2^{-|U_C|}
\#\{u:\ b_z(u\eta)=1\text{ for every }z\in C\}.
\]

Equations (CW10) and (CW17) give

\[
e^{-2A_C}q_C(\eta)\le p_C(\eta)
\le \min\{1,e^{2A_C}q_C(\eta)\}.
\tag{CW18}
\]

The direct worst-record counting route can therefore lose an
`exp(O(n^2|C|))` factor. Increasing a fixed threshold `K` does not
automatically compensate that loss uniformly in growing `n`. Under
the true exterior marginal there is instead the exact normalization
identity

\[
\int p_C(\eta)\,\nu_{S\setminus U_C}(d\eta)
=\nu\{b_z=1\text{ for every }z\in C\}.
\tag{CW19}
\]

This identity is the entry point for BE's paid rare-region estimate.
It is not a uniform smallness assertion for `p_C(eta)`.

## 6. Simultaneous integration and a maximal bad component

Let `C_1,...,C_r` be finite cell sets satisfying

\[
\operatorname{dist}_1(C_i,C_j)>2\quad(i\ne j),\qquad
U=\bigcup_iU_{C_i}.
\tag{CW20}
\]

No separator edge and no interior factor `Z_z` in (CW7) touches two
different `U_Ci`. Also the sets `I(C_i)` are disjoint. Therefore,
conditioning on the **common** exterior `eta_(S\U)`,

\[
\nu(du\mid\eta_{S\setminus U})
=\bigotimes_{i=1}^r k_{C_i}(du_i\mid\eta),
\tag{CW21}
\]

and all marked kernels factor in the same way. In particular,

\[
\int\prod_i p_{C_i}(\eta)\,
\nu_{S\setminus U}(d\eta)
=\nu\{b_z=1\text{ for every }z\in\cup_iC_i\}.
\tag{CW22}
\]

This is not multiplication of marginal bad probabilities. The
possibly critical correlations reside in the common true exterior
law in (CW22).

To obtain this separation for actual components, use the coarse graph
joining distinct sites at `ell^1` distance at most two. Its degree is
24. Distinct bad components in this graph satisfy (CW20). Changing
from nearest-neighbor to this graph changes only the finite connected
set count in BE15, and not BE's joint bad-event estimate.

For specified components, exact maximality additionally requires the
appropriate neighboring cells to be good. Each bad or good branch
indicator is a function of one `Gamma_z`; its separator-block support
has diameter at most two. Consequently it touches at most one of the
sets `U_Ci`. Assign each such constraint to that unique local kernel;
constraints touching none remain factors of the exterior record.
Repeated halo constraints are inserted once. The integral then has
the exact form

\[
\int F_{\rm ext}(\eta)
\prod_i\mathsf B_{C_i}^{\rm constrained}(\eta,dt_i)
\,\nu_{S\setminus U}(d\eta),
\qquad
0\le F_{\rm ext}\le1,
\quad
\|\mathsf B_{C_i}^{\rm constrained}(\eta,\cdot)\|_{\rm TV}
\le p_{C_i}(\eta).
\tag{CW23}
\]

Arbitrary prescribed output-label constraints can be assigned by the
same rule. Thus (CW23) covers complete multi-component marked weights,
including shared good halos. The constraints are treated algebraically;
no FKG or DSS property is assigned to the hard-constrained kernel.

For a fixed family, integrating its local kernels and then the true
raw exterior reconstructs exactly the original response pushforward.
As the family changes, its exterior marginal and reference fiber
measure change. Equation (CW23) alone is not a convergent expansion of
the logarithm of a single pressure relative to a universal product
reference. Nor does it integrate out the remaining raw collar.

## 7. Source restoration after the zero-source integration

The zero-source kernel is compatible with the previously paid source
chart. Put a prescribed BM source `a_z` in each affected interior
`z in I(C)`, and write its exact conditional log-MGF as `L_z(u eta)`.
Use the same all-record approximation `g_(T_z)(a_z)` and let
`epsilon_z` be a deterministic upper bound on its BM47 error.
The actual error is zero on the bad branch; the deterministic cap
can be set to zero when the comparison is restricted to that branch.
Set

\[
G_C(u;\eta)=\sum_{z\in I(C)}L_z(u\eta),\qquad
g_C(t)=\sum_{z\in I(C)}g_{T_z}(a_z),\qquad
E_C=\sum_{z\in I(C)}\epsilon_z.
\tag{CW24}
\]

The exact sourced raw kernel tilts `k_C` by `exp G_C`; the approximate
one tilts it by `exp g_C(t_C)`. Their potential difference lies in
`[-E_C,E_C]` for every exterior. Interpolating the two log normalizers,
whose second derivative is the variance of that difference, gives

\[
D(k_{C,a}\Vert\widehat k_{C,a})
+D(\widehat k_{C,a}\Vert k_{C,a})\le E_C^2,
\qquad
\|k_{C,a}-\widehat k_{C,a}\|_{\rm TV}\le E_C/2.
\tag{CW25}
\]

Data processing gives the same bounds for the complete marked
kernels. The approximate marked kernel is exactly the tilt of
`K_C` by `exp g_C(t)`; it uses the zero-source marked weight constructed
above. An arbitrary common integrable positive weight measurable in
the complete output marks can be included before this comparison.
The bound also holds after restricting both measures to the same
nonempty marked bad event.

On the event that `C` is all bad, in particular on an exact maximal
component event, all its own cells use their exact bad-branch source
functions. In that restricted comparison only affected exterior cells
contribute source error. By (CW6), uniform local error `epsilon` gives

\[
E_C\le |I(C)\setminus C|\epsilon\le3|C|\epsilon.
\tag{CW26}
\]

This improvement is specific to the collared anomalous integration;
it still requires an allocation across many components and sources.
An exact source-dependent interior reconstruction kernel must be
used when lifting the marked comparison back to original spins.
Replacing it by the zero-source interior kernel is not authorized.
The original score and bad-label map remain fixed under a source tilt;
their probability bound under that tilt uses the original-state
Cauchy--Schwarz step BE13a.

## 8. A boundary-size collar and a strong interior reference

The radius-two description above need not retain whole surrounding
separator blocks. There is a sharper dependence on the exposed
boundary of the component. Let

\[
\mathfrak b(C)=\#\{\{z,w\}:|z-w|_1=1,\ z\in C,\ w\notin C\},
\qquad
J(C)=\{z:\Gamma_z\subset U_C\},\qquad
H(C)=I(C)\setminus J(C).
\tag{CW27}
\]

Here `J(C)` indexes fully internal cell factors and `H(C)` the
straddling ones. The support (CW2) implies `J(C) subset C`. Every
`z in H(C)` has an ordinary coarse edge `(z,z+e_i)` crossing `C` and
its complement: either `z in C` has a missing successor, or `z` is
outside and has a successor in `C`. Selecting one such edge for each
`z` is injective because its positively oriented base determines `z`.
Hence `|H(C)|<=b(C)`.

Across each coarse boundary edge there are exactly `2n+1` microscopic
separator-to-separator edges. For a straddling cell based inside `C`,
each missing successor contributes one exterior face of `n^2` sites.
For one based outside with `r>=1` successors in `C`, its exterior
faces have `(6-r)n^2<=5r n^2` sites. Summing gives

\[
\#E_S(U_C,S\setminus U_C)=(2n+1)\mathfrak b(C),
\qquad
\sum_{z\in H(C)}|\Gamma_z\setminus U_C|
\le5n^2\mathfrak b(C),
\qquad
|\partial_S U_C|\le(5n^2+2n+1)\mathfrak b(C)
\le8n^2\mathfrak b(C).
\tag{CW28}
\]

In fact the raw collar (CW9) is exactly the microscopic nearest-neighbor
vertex boundary of

\[
\mathcal D_C=U_C\cup\bigcup_{z\in I(C)}Q_z.
\tag{CW29}
\]

No spin in a fully interior separator intersection line is retained
as an unintegrated variable. A raw spin explicitly included in a bad
output still reappears as a mark, as required by Section 5. For a set
with holes, the boundary in (CW29) includes its cavity boundaries;
discarding fixed spins there would change the conditional problem.

Split (CW7) exactly into `W_C=W_C^int W_C^bd`. The interior factor
contains separator edges with both endpoints in `U_C` and all cell
factors indexed by `J(C)`. The boundary factor contains crossing
separator edges and the cell factors indexed by `H(C)`. Thus
`W_C^int(u)` is independent of the exterior and

\[
|\log W_C^{\rm bd}(u;\eta)|\le a_{\partial C},
\qquad
a_{\partial C}:=\beta_c(6n^2+2n+1)\mathfrak b(C)
\le9\beta_c n^2\mathfrak b(C).
\tag{CW30}
\]

Let `k_C^int` be the probability proportional to `W_C^int` on the same
raw variables, with partition function `Z_C^int`. It keeps the entire
strong internal interaction. Up to the constants `Z_z^f`, this is the
separator marginal of the ordinary free Ising graph on
`U_C union (union_(z in J(C)) Q_z)`. Then

\[
e^{-a_{\partial C}}\le
\frac{\mathcal Z_C(\eta)}{\mathcal Z_C^{\rm int}}
\le e^{a_{\partial C}},
\qquad
e^{-2a_{\partial C}}\le
\frac{dk_C(\cdot\mid\eta)}{dk_C^{\rm int}}(u)
\le e^{2a_{\partial C}}.
\tag{CW31}
\]

Push this strong interior probability to the same complete mark map:

\[
\kappa_C^{\rm int}(\eta,dt)
=(t_C(\cdot;\eta))_* k_C^{\rm int},
\qquad
V_C^{\rm bd}(t;\eta)
=\log E_{k_C^{\rm int}}
[W_C^{\rm bd}(u;\eta)\mid t_C(u;\eta)=t].
\tag{CW32}
\]

The exact marked kernel therefore also has the representation

\[
\boxed{
\mathsf K_C(\eta,dt)=
\frac{e^{V_C^{\rm bd}(t;\eta)}\kappa_C^{\rm int}(\eta,dt)}
{\int e^{V_C^{\rm bd}(t';\eta)}\kappa_C^{\rm int}(\eta,dt')},
\quad |V_C^{\rm bd}|\le a_{\partial C},
\quad
e^{-2a_{\partial C}}\le
\frac{d\mathsf K_C}{d\kappa_C^{\rm int}}\le e^{2a_{\partial C}}.
}
\tag{CW33}
\]

This improves the complete interaction with the exterior from the
volume-sized `n^2|C|` budget to `n^2 b(C)`, while exactly absorbing the
strong internal action. Restriction to any admissible bad marked set
preserves the corresponding subprobability measure comparison.

The raw reference `k_C^int` is common to all exterior configurations;
the marked reference in (CW32) may still change support because the
straddling label maps depend on that exterior. This dependence is
confined to the at most `b(C)` labels in `H(C)`. The map of the fully
internal labels `J(C)` is independent of the exterior, so its pushed
conditional laws at any two raw exteriors have likelihood ratio
between `exp(-4a_boundary)` and `exp(4a_boundary)`. Such a comparison
for all labels together requires compatible fibers and does not
follow merely from (CW33).

The new reference is neither independent nor perturbatively small.
This boundary reduction therefore improves the exact integration
interface without closing the strong-law or compressed-collar problem.

There is a corresponding boundary-order source refinement. All cells
of `C` retain their exact bad-branch source functions on the all-bad
restriction, so only `I(C)\setminus C` can incur approximation error.
Each such cell is outside `C` and has a positive-coordinate neighbor
inside `C`. For finite `C`, the number of coarse boundary edges entering
`C` in the three positive coordinate directions equals the number
leaving it, and both equal `b(C)/2`. Assigning an entering edge to each
outside affected cell is injective. Consequently (CW26) sharpens to

\[
\boxed{
E_C\le |I(C)\setminus C|\epsilon
\le\min\{3|C|,\tfrac12\mathfrak b(C)\}\epsilon.
}
\tag{CW34}
\]

The symmetric entropy and total variation bounds (CW25) apply with
this smaller deterministic error, including the full marked bad
component and its prescribed good-halo constraints. The reference in
(CW32) still carries every strong internal dependence and hard support
condition; reducing the number of boundary errors does not change it
to a product reference.

## 9. Remaining requirement and provenance

The new outcome is an exact local partition-function ratio and a
complete marked zero-source kernel, with explicit collar, reference
measure, surface-order bound and simultaneous-component algebra.
This directly addresses the first fixed-scale integration requirement
in the direction document. The allowed fallback of retaining the raw
collar is essential to the proof.

The next requirement is to replace or propagate that collar without
creating uncontrolled long-range dependence in the compressed
response law. The complete fiber measure has hard support, and its
strong potential bound grows as `n^2`. The companion weighted norms
control actual-law integrated activities, but do not by themselves
control connected logarithmic interactions of the critical exterior.
Neither the source comparison nor the activity normalization supplies
a positive non-Gaussian response, a fixed normalization amplitude,
full-sequence uniqueness, or special conformal covariance.

The only imported manuscript results are BM40--BM49 for the exact
local response record and source error, and BE13a/BE18--BE22 for its
fixed zero-source definition and actual-law exceptional-event scope.
Their public-input provenance remains that stated in
[balaban-boundary-mode.md](balaban-boundary-mode.md) and
[balaban-exceptional-response.md](balaban-exceptional-response.md).
Equations (CW1)--(CW34) follow from finite DLR factorization, elementary
spin counting, finite fiber disintegration and the displayed
interpolation argument. No new claim about a published Ising theorem
is needed for these local identities and bounds.
