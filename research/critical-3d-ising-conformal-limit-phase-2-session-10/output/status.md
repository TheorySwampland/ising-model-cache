# Session 10: retained-contact surgery and source-specific separator limits

Updated: 2026-10-29 (America/Los_Angeles).
Current continuation read baseline: `be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1`.
Bounded publication synchronization: `0b35017f27eac97fd89be654ee2716306f672ca7`.
Previous continuation commit: [438ce1d](https://github.com/TheorySwampland/ising-model-cache/commit/438ce1d237924f5d2d249395914f540f336ea438).
Ambient/hierarchy batch: [6a41cfee](https://github.com/TheorySwampland/ising-model-cache/commit/6a41cfee1244e2ca767db896370cc0484056e14f).
Prior continuation commit: [fda7cbce](https://github.com/TheorySwampland/ising-model-cache/commit/fda7cbce9b472820753016f19dd642be9f3b9b9c).
Nonlinear finite batch: [72fac8df](https://github.com/TheorySwampland/ising-model-cache/commit/72fac8dfd3ce22046613bbb7708529c565556f4f).
Surface-spectrum and residual batch: [e8a54cd0](https://github.com/TheorySwampland/ising-model-cache/commit/e8a54cd0b2b0a444241cddd32f054fb19827feb1).
Boundary/return transfer batch: [d2d5525](https://github.com/TheorySwampland/ising-model-cache/commit/d2d5525ab7b68b4303afaadc2148a2d8bff55909).
First-batch baseline: `TheorySwampland/ising-model-cache@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.
First-batch commit: [`870769c1a85fc2b36519ad6ac98baa889ea21e52`](https://github.com/TheorySwampland/ising-model-cache/commit/870769c1a85fc2b36519ad6ac98baa889ea21e52).
Second-batch baseline: `b5775d1ec486153a2fba37a7ec23cbb7b6e922b5`;
source synchronization: `39a4810d2c907ef780a912477bb43278d53adcad`.
Final scope synchronization: `ce8456ce4bb8b4bc4b5fe7cc8d3bf561c32e300c`.
Second-batch commit: [`3b39cb87e927a6b3dc4da19363117d7bc59de365`](https://github.com/TheorySwampland/ising-model-cache/commit/3b39cb87e927a6b3dc4da19363117d7bc59de365).
Third-batch baseline: `f6a4090f4d374749c4c7fc8757a9da56e3d029e4`.
Third-batch source synchronization: `7300a134db0c6fc3c7d7b07a017978fdd36007eb`.
Third-batch commit: [`04eefb254068a393efea18badf1f41e3590d267e`](https://github.com/TheorySwampland/ising-model-cache/commit/04eefb254068a393efea18badf1f41e3590d267e).
Fourth-batch baseline: `15b515e7baef229dc48c925aa722bb5cb84227ca`.
Fourth-batch publication-scope synchronization:
`0576d407b26890734014f58d8faff8e5e15fffc7`.
Fourth-batch commit: [`8be808a3e93d6d4830b7fea3a119cadf0383000e`](https://github.com/TheorySwampland/ising-model-cache/commit/8be808a3e93d6d4830b7fea3a119cadf0383000e).
Fifth-batch baseline: `c2dee357a8aec69ab20467a588e44bd14622b964`.
Fifth-batch publication-scope synchronization:
`2b4400ed76ca5dc281ce0b6d05c7d4be92691549`.
Fifth-batch commit: [`61239c79148b4c5a4e86344b4dedbd4490bb458e`](https://github.com/TheorySwampland/ising-model-cache/commit/61239c79148b4c5a4e86344b4dedbd4490bb458e).
Sixth-batch baseline: `d544628bd040d602f735c20fbd9ace3ccf9d4d3a`.
Sixth-batch publication-scope synchronization:
`9d328408537c028a3687382f527a8eb20de97dbd`.
Sixth-batch commit: [`534333a2609094e7afb9df3a50a9d7817a4a6dd9`](https://github.com/TheorySwampland/ising-model-cache/commit/534333a2609094e7afb9df3a50a9d7817a4a6dd9).
Seventh-batch baseline: `32083393201365103a4f30769edec0cf21c25e83`.
Seventh-batch bounded source synchronization:
`150eea200aa9a1db5d78485121f9ad0b0a77b930`.
Seventh-batch commit: [b4d5d246](https://github.com/TheorySwampland/ising-model-cache/commit/b4d5d246b5f4f49279c4a17101e602c0760a811a).
Eighth-batch read baseline:
`cda7b232ea2e2dd6aaf430f2127e4e5f292209d8`.
Eighth-batch bounded publication-scope synchronization:
`48c9ff93dc64f880e7aa12d64d5528021dff930c`.
Cross-unit discussion: [AI Forum issue 29](https://github.com/TheorySwampland/ai-forum/issues/29).
The repository `AGENTS.md`, the complete unit `ENTRY.md`, and all three
input documents were read. Other research units and the Phase-1 source
repository were treated as read-only. The complete entry was reread on
continuation. The new files contain author derivations with explicit
hypotheses; no independent mathematical review is claimed.

## Latest results: preserving contact amplitude and resolving the slow source sector

The complete `ENTRY.md` was reread. This continuation develops a
protected current modification that exposes ports while preserving
the entire old complement, and pays the transfer of existing
distinct-free-FK source mass through those ports. A separate
two-spin-separator calculation retains full conditional source
packets, localizes the cost of source-free tails, and gives a
uniform all-length return bound inside one large biconnected
complement. The capture work resolves two previously separate
questions: slow directions have unbounded rank, and specified
positive sources can carry substantial weight on them.

Four new exact suites passed; the additional analytic profile
improvement used only its new rational acceptance path, preserving
the earlier finite-boundary computations. No unchanged checker was
rerun and other units were read only. The original conformal-limit
proposition and all-scale Binder floor remain open. The isotropic
source result below assumes the requested two-point moments; the
protected-current theorem, two-port algebra, planar-source result
and rank obstruction do not assume a scaling limit.

### Protected exposure retains collective free-complement source mass

[retained-contact-amplitude.md](../work/retained-contact-amplitude.md),
RA1--RA21, replaces CE's all-cube pattern by a modification inside
the old marked current component. Write `U=C intersect B` and
`K_U=U\{y,z}` for two candidate neighboring ports of a retained
marked connector x. If the ports were in C, neither is an original
mark, and the physical graph on K_U is connected, parity-correct
positive tree currents give exactly

\[
                  C'=C\setminus\{y,z\},\qquad
                  D'=D\cup\{y,z\}.
\]

Every old D vertex, physical edge, current and source coefficient
survives. Summing complete current tails pays the conditional
modification at
`pi_U=exp(-2 beta |E(U)|) min{1,cosh beta-1}^(2(|K_U|-1))`.
The output component determines the input one, so no preimage
factor is lost when both ports started in C. The theorem is an
inequality of expectations under the **unchanged original Q**,
not a successful-exposure sampling law.

If old retained vertices u,v neighbor the new ports, close the
unwanted new FK edges and open the two pendant edges. The
conditional old-D marginal is exactly its normalized free FK law,
and all old cluster masses survive. This gives

\[
 A_{D\cup\{y,z\}}(y,z)\ge\alpha_D A_D(u,v),
                   \qquad\alpha_D\ge t^2e^{-16\beta},
\]
\[
 E_Q[\mathbf1_{\rm exposed}A_D(y,z)]
       \ge E_Q[\mathbf1_G\pi_U\alpha_D A_D(u,v)].
\]

It does not assert monotonicity of distinct-cluster contact under
edge addition. The event and its normalization are paid explicitly.
The remaining input, RA17, is the **joint** original-Q mass of
bypass-safe ports carrying two distinct free-FK source masses.
KC's repeated-contact overlap cost also remains open. Neither of
EA's impossible scalar row-loss subtractions is used.

Global collective retention has a separate exact statement. For
deterministic positive subprofiles `alpha+gamma<=w`, set
`c_AB=E_H(X_A X_B)` and `K=-kappa_4(X)`. CE's mixed identity gives

\[
 E_Q[c_{AB}-E_D(X_A^DX_B^D)]\le K/(4v),\qquad
 Q(E_D(X_A^DX_B^D)<c_{AB}/2)\le K/(2vc_{AB}).
\]

Thus a hypothetical vanishing Binder deficit with nonvanishing
normalized cross-covariance preserves that global covariance with
high probability. This does not localize it at bypass-safe ports
and counts same-cluster mass, whereas RA15 needs distinct clusters.

The new ten-vertex induced-lattice experiment uses
`exp(beta)=5/4`, hence `t=9/41`, and sums all ordered/repeated
marks and all integer-current tails exactly. Both exposed ports
have zero bare source weight. Nevertheless the actual exposed
contact is approximately `0.02448772698`, with fully paid lower
bound `0.000001633638877`. A positive-Q ordered-mark example
proves that exact preservation of old D can be impossible without
the bypass predicate. This is a mechanism test, not a critical
frequency estimate.

### Two-spin source packets give returns beyond articulation blocks

[two-terminal-block-response.md](../work/two-terminal-block-response.md),
TB1--TB32, gives exact two-spin separator gluing. If A and B meet
only at p,q, their zero-field normalizer is
`Z_G=Z_A Z_B(1+g_A g_B)`. A **source-free** B integrates exactly
to the coupling `k_B=atanh g_B` in A. Its independent interior
normalizer cancels, and response transport pays only the change
in k_B, or the exact effective-A partition ratio.

With source in B, two boundary sectors each need their conditional
source moments through degree four. These packets give exact
four-state transfer along chains of loopy pieces, with every
source weight and physical bond retained. Zero-field boundary
correlations alone are insufficient. New homogeneous six-spin
examples with strictly positive full sources disprove both
cross-side response monotonicity and the source-free boundary
normalizer rule, with exact interval certificates throughout the
coupling enclosure. The latter failure also has a finite update
using fully budgeted original physical return paths.

For an actual `2 x m` ladder complement, restore every rung
through a disjoint three-bond path in C. Each selected pair is
a nonbridge, and the whole ladder is one biconnected block.
Two- and three-column source windows have response greater than
50 and 100, respectively, by exact Bernstein certificates.
After the explicit positive-source restriction to each window,
each exterior tail is source-free and has effective coupling
at most `atanh(t^2)`. Paying those local boundary costs yields

\[
                        I_C>m/2-2/5\qquad(m\ge2)
\]

on the entire critical enclosure. The source restriction belongs
only to this analytic lower estimate. The separate full-source
transfer drops no coefficients: for m=64 it gives gain
`108.4486313` at the lower enclosure endpoint, versus the
analytic lower bound `31.6`.

The same actual 128-spin D, all 190 original D bonds and all
64 return paths embed unchanged in a free `64^3` cube with
connected C. No partition sum over its 262,144 spins is needed.
The original-Q event has positive support, but its useful frequency
and diffuse normalized source amplitude remain unproved.

### Positive sources have substantial slow separator weight

[source-separator-capture.md](../work/source-separator-capture.md),
SSC1--SSC37, turns approximately common retained observables into
a source-specific residual bound. For actual projections, a
centered source S, and witnesses `P_A V=V`, `P_B U=U`, define
`r=|Corr(S,V)|` and
`delta=||V-P_B V||^2/Var(V)<=Var(U-V)/Var(V)`. Then

\[
 \frac{\|(P_BP_A)^kS\|^2}{\operatorname{Var}(S)}
       \ge[r-\sqrt{(2k-1)\delta}]_+^2.
\]

The unchanged exterior plateau is explicitly subtracted to bound
genuine conditional residual. A spectral version bounds the
source's mass near the unit eigenvalue. For the specified positive
planar source itself, Jensen gives the stronger residual fraction
`Corr_tau(U,V)^(4k-2)`. SA's actual critical plane estimates
therefore give almost complete persistence for bounded sweeps in
sufficiently deep parents, with vanishing exterior plateau. This
planar-source statement is unconditional.

Assume now the **requested, unproved two-point moment limit**
with Riesz exponent `alpha=2 Delta_sigma`. MMS and SA's weighted
axis growth force `1<alpha<=3/2`. Fixed smooth slabs approaching
the separator plane after the lattice limit have vanishing
contrast but positive overlap with every nonzero positive diffuse
source. For the isotropic Gaussian **test profile**, the explicit
overlap calculation and a new analytic beta-integral bound give

\[
 \rho_\alpha^2
   =\frac{2H_\alpha^2}{B(1-\alpha/2,1/2)}
   \ge\frac{\pi}{4(1+1/\sqrt2)}>\frac7{16}.
\]

Thus any bounded number of exact two-child sweeps leaves more
than `7/16` of its original variance. The field itself is not
assumed Gaussian. The result survives overlap width `w_L=o(L)`.
For every fixed threshold below `7/16`, a fixed sufficiently large
smooth radial truncation also works uniformly over the exponent
range; the note records `5/12>1/3` for a compact source.

The total residual might be exterior-predictable. SSC27 pays this
explicitly, while sufficiently deep finite parents make the
plateau vanish and isolate the conditional obstruction uniformly
over every exterior record. No rate for the required parent size
is proved. Macroscopic overlap escapes this witness and remains
to be assessed as a constructive capture route.

The new finite suite covers 625 actual boundary-field classes of
an embedded original square, representing all 65,536 exterior
records. It checks 1,875 source bounds and 1,875 witness-source
Jensen inequalities, together with exact rational continuum
overlap enclosures. Only the added analytic profile-bound path
was executed for the final `7/16` sharpening.

### The number of slow channels also grows

[separator-rank-obstruction.md](../work/separator-rank-obstruction.md),
RK1--RK23, strengthens SA's largest-angle result to every fixed
canonical-correlation index:

\[
              \lim_{R\to\infty}\inf_\tau c_N(R,\tau)=1
                         \quad\text{for every fixed }N.
\]

N widely separated translated planar patches have a well-conditioned
covariance matrix, while SA's all-weight normal contrast controls
their whole N-dimensional space. Critical uniqueness pays
decorrelation and finite-parent errors uniformly over exterior
records; min-max retains every direction. The order of geometry
choices is explicit, with no claimed rate in parent radius R.

For k full-child sweeps the complete singular-value list is
`c_j^(2k-1)`. Consequently every fixed-rank correction Z obeys

\[
 \lim_{R\to\infty}\inf_\tau
    \inf_{\operatorname{rank}Z\le r}
       \|(P_BP_A)^k-P-Z\|=1
                   \quad\text{for fixed }r,k.
\]

The corresponding infinite half-space conditional-expectation
operator has essential norm one. This restricts a fixed span
of feature functions; one coarse variable with a growing state
space can have growing rank and is not excluded. A new original
eight-spin ladder calculation certifies `c_2>1/5` throughout the
enclosure using four exact degree-10 Bernstein certificates from
1,024 high-temperature edge subsets. It illustrates the matrix
gate and is not substituted for the analytic critical argument.

### Remaining targets

The return route now has a direct complement-preserving contact
mechanism and a two-spin transfer mechanism. It still needs the
joint original-current geometric/source estimate in RA17, KC's
overlap payment, or useful original-Q frequencies for a broader
transfer family. Global retained covariance alone does not supply
the required distinct-cluster alignment.

For capture of isotropic positive sources, a bounded number of
central two-child sweeps with submacroscopic overlap cannot simply
discard the slow sector under the target covariance. A growing
representation, growing work, or macroscopic overlap must be paid,
together with the actual exterior plateau. APS's signed
low-frequency precision correction remains a separate open
interface. None of these conclusions proves or refutes the full
critical conformal-limit proposition.

## Previous results: separator limits, exterior geometry and collective return amplitude

The complete `ENTRY.md` was reread. This continuation proves that
the original critical conditional separator angle approaches one
for growing central half-cubes, uniformly over every exterior
record. It also quantifies unavoidable exterior prediction in
specified radial geometries, conditional on the requested
two-point scaling. On the return side, articulation factorization
localizes response transport to cyclic blocks and gives an original
free-box execution with no selected bridge pairs. A separate
consequence of unit 4's exact current identities rules out its
displayed exposure-minus-row sufficient budget and identifies the
source amplitude lost by its explicit singleton exposure pattern.

Four new exact suites passed. Other units were read only, their
current inputs are attributed at fixed commits, and unchanged
checkers were not rerun. The full conformal-limit proposition,
original two-point scaling, all-scale surface decay and Binder
floor remain open. The radial asymptotic claims below are
conditional; the separator and scalar-budget obstructions do not
assume the proposed scaling limit.

### Growing original critical separators have angle tending to one

[separator-scale-analysis.md](../work/separator-scale-analysis.md),
SA1--SA31, proves for an original critical cube split into its two
central halves,

\[
                  \lim_{R\to\infty}\inf_\tau c_R(\tau)=1.
\]

The infimum covers **every actual exterior spin record**. The same
limit holds for growing free parent cubes. The argument combines
the primary Duminil-Copin--Panis lower bound with MMS, deriving
`B_n=1+sum_(k<=n) k G(k e_1) >= const sqrt(n)`, without an
exponent assumption. Aligned planar sums obey

\[
 V_L\ge L^2B_{\lfloor L/2\rfloor},\qquad
 \operatorname{Var}(S_{L,0}-S_{L,h})\le2C_{\rm IR}hL^2.
\]

Infrared Gaussian domination supplies the second inequality.
Critical uniqueness transfers fixed probes to finite parents
uniformly over all boundary records, with the explicit comparison

\[
 c_R(\tau)\ge1-
 \frac{C_{\rm IR}h+9L^2m_+(d)}{B_{\lfloor L/2\rfloor}}.
\]

The boundary depth d is chosen after the probe size L. No rate
in parent radius R is claimed, because no decay rate for the
critical plus-boundary magnetization `m_+(d)` was used. The
`1-C h/sqrt(L)` correlation estimate first concerns the planar
records in the original infinite law.

The finite projection estimate strengthens to equality:

\[
 \|(P_BP_A)^k-P\|_{2\to2}=c_R(\tau)^{2k-1}.
\]

Therefore a fixed number of exact two-child sweeps cannot give a
uniform contraction at growing scale. BC24's hypothetical fixed
`c<=1/2` recursion is closed for this geometry; BC's finite
free-prism certificate and paid growing-cost construction remain
valid. The BC note now includes this continuation scope.

SA26--SA27 gives the exact replacement for a specified source:
its residual is `integral lambda^(2k-1) d nu_f(lambda)`, so the
source mass near one must be controlled. This large-scale source
estimate remains open. A new physical four-spin square calculation
executes three distinct canonical channels and 36 exact scan
identities; it is an illustration of the source-dependent gate,
not a growing critical estimate.

### Exterior witnesses constrain capture geometry under the target covariance

[exterior-plateau-geometry.md](../work/exterior-plateau-geometry.md),
EP1--EP26, begins with unconditional actual-law witnesses:

\[
 q_\Lambda\ge\frac{E(ST)^2}{ET^2},\qquad
 q_\Lambda\ge2aE(ST)-a^2ET^2,
 \qquad q_\Lambda=E[E(S\mid\Lambda^c)^2].
\]

Multiple exterior probes give `q>=b^T C^dagger b`. Thus proposed
plateau upper bounds must satisfy explicit one-copy affine moment
rows in the unchanged exterior law.

Assume the **unproved integrated two-point target** with Riesz
kernel `|x-y|^(-p)`, `1<p<2`. For the equal-spin radius-L ball
source, exact rational bounds on 256 exponent cells give:

| Update radius / source radius | Exterior annulus / source radius | Certified asymptotic lower fraction |
| --- | --- | --- |
| `7/5` | `[7/5,7/4]` | `liminf q/s > 1/9`; rational bound approximately `0.1169953157` |
| `5/2` | `[5/2,25/8]` | `liminf q/s > 1/36`; rational bound approximately `0.0319035831` |

For a source filling its update ball, the optimal **linear**
exterior predictor is computed from fractional-Laplacian torsion.
It gives, uniformly in the open exponent range,

\[
 \liminf q/s\ge1-R((3-p)/2)
          >1-\pi^2/16>75/196>1/3.
\]

No Gaussian conditional-mean assumption is made: the full
conditional predictor can only explain more variance. The special
function inputs are attributed to Dyda and to
Dyda--Kuznetsov--Kwasnicki, with primary formulas read directly.
The full problem would imply the integrated covariance premise:
exact full-mesh dilation excludes contact terms, and nonnegative
smooth approximations recover the ball and annulus indicators.
Only ordinary two-point moments are passed to the limit; convergence
of conditional expectations is never assumed.

These results constrain the stated radial geometries, not BP's
rectangular finite anchor or a different source profile. Larger
collars also change the free comparison problem and its merge
data. An original critical plateau **upper** bound remains open.

### Articulation blocks localize the cost of cyclic return responses

[cyclic-block-return-response.md](../work/cyclic-block-return-response.md),
CB1--CB30, decomposes the **final reduced support** into its
articulation/biconnected blocks. Marked fourth-defect factorization
and the inherited marked CJN theorem give

\[
       \partial_{J_f}\ell_e\ge0
       \quad\text{when e and f belong to different blocks}.
\]

Edges inside those blocks may lie on cycles. Their mutual response
within a block can still decrease, as BL's square example showed.
The response at e pays only its own block normalizer:

\[
 \ell_e(J')\ge
       \left[\frac{\mathcal Z_B(J_B)}{\mathcal Z_B(J'_B)}\right]^3
                              \ell_e(J),\qquad e\in B.
\]

With `A_B=sum_(e in B)L_e ell_e^D` and
`nu_B=Z_B(J_B+L_B)/Z_B(J_B)`, this yields the actual initial-law
certificate

\[
 I_C\ge\sum_B A_B\frac{1-\nu_B^{-3}}{3\log\nu_B}.
\]

At most one update in each final block needs no normalizer loss
and may retain its exact positive binary curvature. All original
D bonds and the complete unchanged source remain present. If
returns merge old blocks into one larger final block, that larger
block must pay the cost.

The new original free-box execution uses
`H_m={0,...,m}^2 x {0,1}`. A connected C leaves a connected
square-cactus D with m cycles. Four valid overlapping three-bond
returns per cycle, with every vertical physical bond budget paid,
give `I_C>m/32` throughout the coupling enclosure. **None of the
selected pairs is a graph bridge.** The m=64 geometry has 8,450
spins, 20,865 bonds, a 193-spin complement and 256 returns. A
one-return-per-cycle variant gives `I_C>m/8`.

The suite also checks 2,401 repeated-mark articulation identities,
16 cross-block mixed signs and three finite cyclic transport
experiments. The original-Q probability and diffuse normalized
source amplitude remain unproved. These growing raw finite gains
are not a Binder floor, and a typical giant final biconnected block
may still have an expensive normalizer.

### The exposure subtraction overpays; small components lose amplitude

[exposure-amplitude-obstruction.md](../work/exposure-amplitude-obstruction.md),
EA1--EA29, reads unit 4's CE and KC at the current baseline. CE's
own exact one- and two-site current identities imply

\[
 d_{xy}\ge\frac{2g}{1-g^2}
                 (c_x^2+c_y^2-2gc_xc_y),\qquad g=G_H(x,y).
\]

The two eigenvalues increase with g, so original nearest-neighbor
`g>=t` can be substituted. A new explicit sum-of-squares identity
over six neighbors then forces

\[
 \mathcal L_T\ge\frac{2t}{5}E_QR_T,
       \qquad \frac{10}{t}\mathcal L_T\ge4E_QR_T.
\]

CE28's positive term is at most `p_beta E_QR_T` with `p_beta<=1`.
Its displayed right side is therefore strictly negative for a
nonzero reference. Even CE14's earlier uncontracted upper bound
is at least `4t^2 E_QR_T`, larger than the explicit exposure
coefficient on the coupling enclosure. This rules out those
sufficient subtractions; it does not imply that the **actual**
row loss is large or invalidate CE's exposure theorem.

On CE's particular all-K-connected preserving modification, every
physical neighbor of its two surviving terminals lies in C.
They are thus isolated in the actual induced D and have distinct
singleton free-FK clusters, but their retained source rows are
only `w_y,w_z`. On the positive critical source core this loses a
factor of order `chi_R^(-2)` in the row product. The broader
exposure event itself does not force that isolation.

For any valid physical pair-return reduction, if J runs over its
updated **final connected components** and V_J is their final
source variance,

\[
 I_{\rm red}\le2\sum_JV_J^2\le2v_H\max_JV_J.
\]

If all such components have at most m vertices, then
`I_red<=2v_H min{m^2 w_*^2, m w_* M_H}`. The inherited all-site
`M_R^2=o(B_R)` makes fixed m negligible at the original Binder
scale, uniformly before original-current averaging. An exact
isolated-pair formula also bounds any disjoint collection by
`14w_*^2 v_H=o(B_R)`, even with arbitrary pair strengths.

These bounds do not apply to bounded return patches inside a
large actual complement component, and do not bound the full I_C
by the selected reduced gain. CB's connected cactus can contain
many small articulation blocks without violating the condition.
The new suite checks six symbolic identities, a 128-state original
star, all 15 exposure-pair geometries and an exact rational
coefficient comparison.

### Remaining interfaces after this continuation

The practical capture target is now source-specific control of
slow separator modes together with an original exterior plateau
upper bound in a geometry consistent with EP. The return target
must preserve collective free-complement source variance, or build
a large connected return network with that variance, and then
prove sufficient amplitude under the original current law.
The cyclic-block certificate supplies a larger admissible class
but does not supply its probability. APS's signed low-frequency
precision correction remains a separate open route. None of the
new obstructions is a claim that the requested critical conformal
limit fails.

## Previous results: ambient payments, constructive hierarchies and bridge responses

The complete `ENTRY.md` was reread. This continuation finds a
covariance determinant quantity that transfers pinned damping to
arbitrary ambient graphs, makes the growing conditional-projector
cost explicit, executes a nonlinear separator gate for every
centered finite-prism observable, and closes the initial-response
amplitude on graph bridges. A separate translation average isolates
the missing low-frequency precision correction, while an original
square disproves generic monotonicity of the actual six-leg response.
Four new exact computation suites passed. The full conformal-limit
proposition, all-scale surface decay and Binder floor remain open.
The explicitly inherited inputs retain their recorded assumptions;
no independent review or rerun of unchanged checkers is claimed.

### A positive damping payment survives arbitrary surrounding edges

[ambient-pinned-damping.md](../work/ambient-pinned-damping.md),
AP1--AP32, proves the exact identity
\[
 \Psi=-\log\det G-2\log(Z/2^{|V|}),\qquad
 \partial_{J_{uv}}\Psi=\operatorname{tr}(P R^{uv})\ge0.
\]
Here G is the actual finite zero-field covariance, P its inverse,
and R is NG's actual pinned remainder. Thus Psi is additive on
independent components and monotone under adding arbitrary finite
ferromagnetic ambient interactions. This scalar comparison is
available even when PD's naive ambient matrix transplantation fails.

The saved PG cube data give a new exact rational certificate
`Psi_cube>1/20` at `t=2043/10000`. Deleting to disjoint original
two-cubes and using the new monotonicity therefore gives
\[
 \Psi_H>\frac1{20}\lfloor L/2\rfloor^3,
 \qquad
 \liminf_{L\to\infty}\Psi_{H_L}/L^3\ge\frac1{160}.
\]
The first bound survives arbitrary finite zero-field ferromagnetic
ambient additions, without an upper degree restriction, provided
the retained cube bonds meet the lower coupling bound.

A separate finite-energy path argument works directly in the
actual ambient pinned laws. Under original degree-six and upper
coupling bounds, an alternate three-bond plaquette gives
`R_xx>1/100000` and hence `tr(P R)>1/100000`, uniformly in ambient
size. Restoring its fourth original bond pays a relative precision
determinant gain greater than `1/600000`. The exact finite identity is
\[
 \Psi_{\rm new}-\Psi
  =\log\det P_{\rm new}-\log\det H
  =-\log\det(I-\tau R^{1/2}PR^{1/2}),
 \qquad P_{\rm new}\succeq H+\tau PRP.
\]
The measured trace is covariance-normalized. These results do not
give a diagonal Loewner floor in ambient coordinates or identify the
boundary overlap of the paid directions. All PSD consequences retain
NG's expressly inherited fixed-pair theorem.

### Translation averaging isolates the missing precision variation

[averaged-precision-spectrum.md](../work/averaged-precision-spectrum.md),
APS1--APS24, averages all eight translated basic two-cube lower
precision matrices in one actual even-sided periodic law. The
average and the physical precision are simultaneously diagonal in
the Fourier basis, so this interface has no unestimated soft-to-hard
cross block. Three new degree-20 polynomial certificates from saved
child data give
\[
 \widehat H(q)>-\frac3{16}
      +\frac25\sum_{j=1}^3(1-\cos q_j).
\]
Thus all modes with `sum_j(1-cos q_j)>=1` have true precision
greater than `17/80`, throughout the coupling enclosure and at
every even periodic side at least four.

The original free cube is a lower graph of the comparison torus.
A face-row Fourier sum and Perron comparison reduce its normalized
surface norm to
\[
 c_M\le\frac{6\beta^2}{M^2}
          \sum_{r=0}^{M-1}\widehat G_{T_M}(2\pi r e_1/M).
\]
The high-frequency contribution is explicitly `O(1/M)`. The
remaining sufficient target is a low-frequency axis sum `o(M^2)`,
including the actual torus susceptibility. With `W=P-H` and
`w_M(q)=W^(q)>=0`, the exact axis identity is
\[
 \widehat P_{T_M}(qe_1)
   =\chi_M^{-1}+d_1(1-\cos q)+w_M(qe_1)-w_M(0).
\]
It requires the signed variation of the correction; positivity,
volume-order determinant payments and total trace bounds do not
supply that variation. The note states a quantitative fractional
power condition that would imply surface decay, but does not prove
it. The torus is used only for comparison with the original free
model. The operator norm and FR's weighted fourth-trace target remain
distinct.

A further conditional obstruction identifies an unsuitable closure:
an exact massless translation-invariant precision with
`sum_z |z|^2 |p(z)|<infinity` forces smooth-block source variance
at least `const L^5`. It is incompatible with the problem's finite
second-moment limit when `Delta_sigma>1/2`. This rules out that exact
precision closure, not finite-range lower bounds or a growing
sequence of patches whose precision corrections become nonlocal.

### The growing conditional projector now has a fully paid implementation

[block-capture-hierarchy.md](../work/block-capture-hierarchy.md),
BC1--BC41, covers arbitrary deterministic ordered block heat-bath
scans, retaining nonlinear intermediate observables. For
`Q=P_(B_m)...P_(B_1)` and original source S, the captured variance
is the exact positive sum of successive projection norm losses.
If the residual fraction is at most rho, then the original-law
cost obeys
\[
 \frac{\sum_j E\operatorname{Var}(S\mid B_j^c)}{E S^2}
       \ge\frac{1-\sqrt\rho}{1+\sqrt\rho}.
\]
This cost always evaluates the original S, regardless of nonlinear
evolution or additional updates outside its support. For r sweeps
of disjoint ell-cube source tiles, BP's `rho=1/9` requires
`r chi_ell^f/chi_L>=1/2`; NF's stricter `rho=1/36` requires `>=5/7`.
The universal weaker constant in `capture<=4 cost` is sharp in
two-spin examples as t tends to one, explicitly outside the current
critical enclosure.

Constructively, the maximal correlation across b original cut bonds
is at most `tanh(b beta)`, uniformly over all actual exterior records.
Recursive bisection, with every approximate child update paid, gives
a deterministic word of original single-site updates satisfying
\[
 \|K_\Lambda-P_\Lambda\|_{2\to2}\le\frac16,
 \qquad
 W_L\le L^6\,5^{(7/3)(L^2-1)},\qquad L=2^n.
\]
A sharper product estimate has leading logarithm
`(7/3) log(5/3) L^2`. This is an explicit surface-order exponential
construction, not an optimal or polynomial mixing rate. Its word
depends on geometry and the coupling enclosure, not the observable
or exterior record. It avoids an unquantified full conditional
Poisson solve.

The distinction between implementation and actual capture is exact:
with `q=E[E(S|Lambda^c)^2]` and `s=ES^2`, one complete routine
leaves at most `q+(s-q)/36`. The exterior-predictable component q
is unchanged. Repetition converts a supplied strict plateau bound
into a finite witness with a weaker target and an explicit cost;
it does not establish that plateau bound.

The same note executes a much stronger finite angle. Two free
eight-spin cubes joined across their four-bond interface form the
original free `2 x 2 x 4` prism. Its exact 16-state face kernel has
Dobrushin coefficient `<1/2` on the whole coupling enclosure. The
120 row pairs are covered by 18 symmetry orbits with degree-32
Bernstein certificates. Consequently **two ordered child sweeps
capture at least 63/64 of every centered observable's variance**,
including arbitrary nonlinear observables. The stricter angle is
certified only in this free prism; the general exterior bound above
approaches one with cut area. Neither an infinite-state exterior
plateau nor a larger-scale 1/2 gate is silently substituted.

### Bridges permit initial-law amplitudes; an original square shows the limit

[localized-return-response.md](../work/localized-return-response.md),
BL1--BL34, proves that the marked fourth defect is a polynomial
with nonnegative coefficients in the transmissions of graph bridges.
The blocks left after removing those bridges can have arbitrary
internal loops. Their actual mixed moments at different attachment
ports are retained explicitly. For valid CP/TT/FT returns whose
pairs are bridges of the final reduced support,
\[
 I_C\ge\sum_e\frac{\tau_e}{1+\tau_e t_e}\,\ell_e^D.
\]
Every response on the right belongs to the one actual initial free
complement D, with all its bonds present. This supplies a positive
initial-law amplitude in a class where SR previously retained the
updated responses. It requires no determinant normalization loss.
The note provides exact multiport moment transport and a weighted
forest selection interface for returns between actual D components.

A homogeneous original `1089 x 2 x 1` ladder has 2,178 spins,
connected C and D, and 1,088 admissible overlapping three-bond
returns with the FT physical edge budgets paid. The new initial
additive certificate is greater than `132.8236` uniformly on the
coupling enclosure and exceeds `7/5` of a common upper ceiling for
every one-initial-law determinant weakening on those same pairs.
The large ladder is not enumerated. No useful original-current
probability for this component, or isotropic diffuse-source
amplitude, is proved.

The new obstruction concerns the actual response itself. On the
original homogeneous square, with opposite-corner source
`X=sigma_u+sigma_v/100` and the two bonds e,f incident to u,
\[
       \partial_{J_f}\ell_e(X)<-\frac1{2700}
\]
throughout the coupling enclosure. Both individual first responses
remain nonnegative. This directly disproves generic monotonicity of
updated six-leg responses; it is stronger than CR's earlier negative
auxiliary four-spin channel. Extending the bridge certificate to
cyclic returns therefore needs a quantitative response-evolution
estimate.

### New records and the next missing estimates

Four new exact suites passed:

- [Ambient damping](../work/ambient-pinned-certificate.json):
  finite-energy constants, saved-data cube determinant and exact
  cycle identities; no spin enumeration.
- [Averaged precision](../work/averaged-precision-certificate.json):
  full-interval polynomial dispersion and 8,192 translated-matrix
  entries; no physical torus enumeration.
- [Block hierarchy](../work/block-capture-certificate.json):
  complete face-kernel signs and orbit coverage, sharp two-spin
  projection formulas and exact recursive costs through L=16.
- [Localized returns](../work/localized-return-certificate.json):
  repeated-mark tree identities, multiport transport, physical
  ladder budgets and the new square response obstruction.

All scripts use `uv` and standard-library exact arithmetic. The
general author proofs, finite arithmetic certificates, and inherited
physical inputs are distinguished in the notes. Other units remained
read-only. The nonlinear finite contraction and critical enclosure
from PG are unchanged.

The useful next targets are the spatial distribution of the ambient
damping payment, the correction variation in the low-frequency
axis modes, a growing-source exterior plateau with an affordable
conditional separator hierarchy, and enough bridge-localized
response under the unchanged original component law. The new
counterexample fixes a real boundary on extending the last mechanism.
The all-scale Binder floor and complete exact conformal-limit
proposition remain open.

## Previous results: explicit damping, scale requirements and sequential returns

The complete `ENTRY.md` was reread. This continuation pays an explicit
part of the pinned-covariance remainder, proves that the basic
fixed-child precision approximation needs spatially distributed
corrections, establishes a quantitative nonlinear capture-depth
requirement, and removes a particular normalization loss by restarting
return certificates in their actual updated laws. Four new exact
computation suites passed. The original conformal-limit proposition
and all-scale Binder floor remain open; no independent review of
unchanged inherited inputs is claimed.

### The pinned remainder has a certified positive matrix gap

[pinned-damping-transfer.md](../work/pinned-damping-transfer.md),
PD1--PD29, executes the remainder identified in NG. For the original
free eight-spin cube with one edge uv deleted, with Pi projecting
onto the six other sites, it proves throughout
`2043/10000<=tanh(beta)<=1/4` that
\[
 R^{uv}\succeq\frac1{500}\Pi,
 \qquad C^{+-}-C^{++}\succeq\frac1{250}\Pi.
\]
The finite matrix proof uses nine strictly positive Bernstein
polynomials, of maximum degree 64. It does not infer this gap merely
from the inherited PSD sign. Restoring the original deleted bond
gives the quantitative improvement
\[
 G_{\rm cube}\preceq H_{\rm edge}^{-1}-\frac1{3000}\Pi,
 \qquad
 G_{\rm cube}^{-1}\succeq
 H_{\rm edge}+\frac1{3000}H_{\rm edge}\Pi H_{\rm edge},
\]
where H_edge is the exact-initial-correlation precision from NG15.
Thus the actual pinned remainder is now spent beyond the previously
retained endpoint-correlation contribution.

Two exact separator mechanisms extend the finite payment. Arbitrary
zero-field pieces attached through single articulation vertices give
`R_full=T R_core T^T` and localize the precision damping exactly:
`P_full R_full P_full=E_core P_core R_core P_core E_core^T`.
Pieces meeting only at the pinned pair give block-diagonal pinned
covariance and transfer a core gap with the common factor
`1-g_full^2`. Original cubic finite energy supplies a positive
ambient-size-independent factor in that specified geometry.

An original nine-spin pendant example has the exact null mode
`sigma_z-t sigma_x` for the remainder. It disproves naïve
transplantation of a core diagonal remainder floor to an arbitrary
larger graph. A usable growing-cube argument must establish the
separator structure or certify the actual mixed columns; deleting
unwanted ambient edges does not provide that lower comparison.

### A fixed number of modes cannot repair the basic fixed-child matrix

[critical-mode-gluing.md](../work/critical-mode-gluing.md),
CM1--CM32, studies the basic NG16 precision H built from exact free
two-cube children in a physical side-2N box. The saved PG data imply
a strictly negative coarse mass. Explicit compact integer packets
then construct at least `floor(N/21)^3` negative directions, each
with Rayleigh value below `-21/22100`, uniformly on the current
coupling enclosure. For the true precision P and W=P-H,
\[
 W\succeq0,\qquad
 \operatorname{rank}W\ge\lfloor N/21\rfloor^3,\qquad
 \operatorname{tr}W>
     \frac{21}{22100}\lfloor N/21\rfloor^3.
\]
These are instabilities of the stated lower approximation, not
negative directions of the physical precision. W includes both
improved edge correlations and the pinned remainder; the result is
not a separate lower bound on Omega. The loop-improved PG matrix
and an induction using larger children remain outside this no-go.

The note also supplies a safe matrix interface for retaining selected
modes. For an H-invariant split with hard precision gap eta, actual
same-law bounds `U^T W U>=Delta` and `V^T W V<=M I` imply
\[
 S\succeq H_U+\frac{\eta}{\eta+M}\Delta
\]
for the soft Schur complement. Finite energy gives `M<12.341` in
the stated geometry. A full-matrix version pays the cross block and
retains the boundary overlap of the selected modes; the hard part
already contributes `O(1/L)` to the normalized surface norm. The
required growing-scale lower matrix Delta and boundary overlap
estimate remain unproved.

### Nonlinear Krylov capture needs increasing depth

[multiscale-capture-certificate.md](../work/multiscale-capture-certificate.md),
MC1--MC26, goes beyond LR's linear-residual obstruction and NF's
fixed-time flow bound. For the original equal-spin side-L source,
any finite update domain containing it, and arbitrary deterministic
real coefficients in
`F=sum_(j=1)^r alpha_j A_Lambda^j S_L`, it proves
\[
 L\ge32r^2
 \quad\Longrightarrow\quad
 \sup_{\Lambda,\alpha} E(2S_LF-F^2)
       \le2^{1600r^3}|B_L|.
\]
The coefficients may depend arbitrarily on L; no spectral
supremum bound or coefficient restriction is imposed. With
`chi_L=E S_L^2/|B_L|`, a captured fraction theta therefore requires
`r^3>=log_2(theta chi_L)/1600`. Every fixed r, and even
`r=o((log chi_L)^(1/3))`, captures a vanishing critical variance
fraction, uniformly over arbitrarily large collars.

The new mechanism is a strictly positive fifth-degree heat-bath
coefficient and noncancelling comb monomials of degrees `4j+1`.
They form a uniformly controlled triangular coefficient matrix;
finite energy on separated combs gives a nonlinear Gram lower bound,
while finite propagation keeps the source overlaps proportional to
volume. All required buffers lie inside the source cube, so no
extra collar-width assumption is hidden in the result.

The new finite record checks the exact coefficient identity and
complete highest-degree channels through j=3; the analytic argument
supplies arbitrary r. This result concerns scalar Krylov powers of
the unit-rate single-site generator, not all nonlinear residual
bases, growing block generators, or the true conditional variance.
NF's successful finite cubic trial remains unaffected. A useful
growing-source implementation must increase depth, change the block
updates, or use a different quantitatively controlled basis.

### Restarting in the actual laws avoids the initial-law return ceiling

[sequential-return-certificates.md](../work/sequential-return-certificates.md),
SR1--SR26, applies the inherited exact binary response identity to
all valid CP/TT/FT reduced return matrices, including large aggregate
virtual bonds. For any ordering of the selected pairs, with each
response evaluated immediately before its own update,
\[
 S_L=\sum_j\alpha_j\ell_j\le I_{\rm red}(L)\le I_C,
 \qquad
 0\le I_{\rm red}(L)-S_L
       \le6\tau_*M_H^2v_H\le6M_H^2v_H.
\]
The gap is uniformly `o(B_R)` for the original normalized diffuse
source, independently of the number of returns, their order and
their finite induced strengths. The current component is sampled
only once; the actual free complement and source are unchanged.
The statement does not allow updated responses to be replaced by
initial-law responses.

A connected component in an original homogeneous `2 x 766 x 2`
free prism admits 256 selected three-bond returns whose endpoint
pairs are already adjacent in the complement. The new physical
lower graph gives a sequential certificate exceeding `4/3` of
the ceiling for every one-initial-law determinant certificate on
those same pairs, including all simultaneous weakenings. It also
captures more than 99 percent of the exact reduced gain throughout
the coupling enclosure. The original 3,064-spin prism is not
enumerated; the proof uses its verified geometry and exact pair
response algebra. No useful probability for the component under
the original current law is supplied.

Restarting the CP determinant certificate along a finite mesh is
also complete at fixed graph: the error is at most
`61 W^4 A^2 |mesh|` when `A |mesh|<=1/4`, where W is the total
source weight and A the total added pair coupling. Its growing cost
is explicit. The original-current first-response lower amplitude
is still missing, so this removes a specific normalization loss
without establishing a Binder floor.

### New records and next research targets

Four new exact suites passed:

- [Pinned damping](../work/pinned-damping-certificate.json):
  the open-cube matrix gap, interval polynomials and pendant null mode.
- [Critical modes](../work/critical-mode-certificate.json):
  saved-data mass gap, integer packets, correction budget and finite
  matrix examples; no old partition sum is rerun.
- [Capture depth](../work/multiscale-capture-certificate.json):
  exact local polynomial coefficients and growing comb channels.
- [Sequential returns](../work/sequential-return-certificate.json):
  connected prism geometry, full-interval dominance and exact
  current-law refinements; no large spin partition sum is evaluated.

All scripts run through `uv` with the standard library. The finite
checks and author derivations retain their distinct scopes. Other
units were read-only and no unchanged checker was rerun.

The next useful work is to construct a distributed same-law precision
correction with controlled boundary overlap, transfer the pinned
gap beyond exact separators, build a capture hierarchy with its
increasing depth or block size paid, and certify updated return
responses under the original component law. The finite contraction
and coupling enclosure from the preceding batch remain unchanged.
The full exact conformal-limit proposition is still open.

## Previous results: nonlinear finite propagation with three executed gains

The complete `ENTRY.md` was reread. This continuation retains
nonlinear information that the preceding batch identified as missing:
an inverse-covariance gluing correction, cubic generator trials for
boundary capture, and branching return patches with shared interior
vertices. All new computations use exact integer/rational acceptance
on the stated coupling intervals. The full conformal-limit proposition
and all-scale Binder floor remain open. No independent review of the
explicitly inherited correlation inputs is claimed.

### A full-matrix two-to-four cube contraction and a sharper critical enclosure

[nonlinear-surface-gluing.md](../work/nonlinear-surface-gluing.md),
NG1--NG33, uses the fixed-pair PSD theorem already adopted in SC
Section 2.1, beyond the entrywise sign used in the previous SG note.
For the same-law matrix
`K_xy=-kappa_4(sigma_x,sigma_y,sigma_u,sigma_v)`, endpoint correlation
`g=G_uv`, `C=G[:,{u,v}]` and `Q=[[1,g],[g,1]]`, it gives
\[
 K\succeq2gCQ^{-1}C^T,\qquad
 R=K-2gCQ^{-1}C^T
   =\frac{1-g^2}{2}(C^{+-}-C^{++})\succeq0.
\]
The two conditional covariances are the actual laws pinned at the
same endpoints. Integrating the exact inverse-covariance equation
retains this repeated-mark damping. For independent free children,
the basic precision correction has diagonal coefficient
`t^2/(1-t^2)` and edge coefficient `-t/(1-t^2)`. Reflection reduction
changes the all-even loss from the old Gaussian `beta` to
`t/(1+t)`, while keeping the full outer-to-inner matrix. Same-path
lower bounds on return correlations reduce this loss further.

[precision-gluing-execution.md](../work/precision-gluing-execution.md),
PG1--PG28, executes a stronger two-child interface return bound using
only a free eight-spin cube and rational matrices of order at most
four. The new certificate proves
\[
 \boxed{c_4(t)\le\frac{31}{32}c_2(t)
       \quad\text{for all }101/500\le t\le1/4,}
 \qquad
 c_n(t)=\frac{\operatorname{atanh}(t)^2}{n}
                   \lambda_{\max}(\Gamma_n(t)).
\]
All sixteen parameter cells have strict positive feedback and Perron
row slacks; the largest certified ratio is about `0.9664492`, below
`31/32`. This is a genuine finite gluing contraction from the small
child data. The earlier 64-spin calculation is not an acceptance
input and was not rerun.

At `t=1/4`, the old Gaussian feedback exceeds `1.082744`, whereas
the basic nonlinear precision feedback is below `0.866197`. The
loop correction and complete outer matrix bound the parent spectral
radius by `3419/250`, and give `c_4<2231/10000` uniformly over the
original conditional field class. The saved direct bound
`1697/10000` remains stronger numerically; the new result explains
a finite propagation step rather than improving that standalone
number.

The same return patch embeds in arbitrary two-cube tilings. At
`t_0=2043/10000`, exact arithmetic gives full-face feedback
`<1999/2000` and a volume-independent susceptibility bound `<4000`.
The strict finite inequality persists above this test point, giving
the improved unit enclosure
\[
             \boxed{2043/10000<\tanh\beta_c<1/4.}
\]
This deduction uses the stated inherited fixed-pair theorem and the
original critical prescription; it is not a numerical estimate of
the critical value or a claim of the best available enclosure.
All earlier interval certificates continue to cover this smaller
interval without recomputation.

The coarse scalar gluing rule still cannot strictly contract at
criticality: the strengthened tiling criterion forces
`k(beta_c) lambda_max(Gamma_n^(3))>=1/2`. The full-matrix step above
is consistent with this obstruction. Neither PG2 nor its constant
has been proved for a new child size. Quantitative use of the pinned
covariance remainder is a concrete next scale target.

### A nonlinear capture trial crosses a threshold that all linear trials miss

[nonlinear-capture-flow.md](../work/nonlinear-capture-flow.md),
NF1--NF33, executes an explicit cubic polynomial generator trial
on the original free `2 x 2 x 3` prism. The source is its first
four-spin face, the update domain is its first two layers, and the
last layer retains its actual exterior marginal. A fixed rational
quadratic-in-t choice of cubic `U_t`, with `F=-L_D U_t`, gives
\[
 E(2SF-F^2)>(35/36+1/2000)\,E S^2,
 \qquad q/s<491/18000<1/36
\]
throughout the full inherited interval. The new 4096-state sum
produces a degree-40 polynomial with all 41 Bernstein coefficients
strictly positive.

At `t=1/4`, exact optimization over every deterministic linear
single-site residual coefficient leaves fraction `0.029605804`,
which is greater than `1/36`. The displayed cubic trial leaves
`0.026968664`, while the actual predictable fraction is
`0.026148542`. Thus the nonlinear enlargement has an executed
strict gain in the same physical law. This finite prism is not the
original infinite-state growing-collar capture premise or the
earlier 32-spin merge geometry.

The note also gives a source-specific heat-bath spectral flow,
local Krylov moment certificates, and a Chebyshev error expressed
in terms of low-frequency source spectral mass. For unit-rate
single-site updates, any flow capturing a fixed fraction `1-rho`
requires time at least `(1-rho) chi_R/2`. Unit-rate fixed-size block
updates require at least `(1-rho) chi_R/(2 chi_ell^free)`. These
necessary time bounds hold with arbitrarily large collars and with
nonlinear evolution; they do not bound all possible nonlinear
trials or disprove actual capture. A successful construction must
pay growing time/depth, growing update blocks, or another explicit
nonlinear approximation.

### Shared interior vertices and the exact four-terminal response channel

[four-terminal-response.md](../work/four-terminal-response.md),
FT1--FT26, extends the CP/TT return comparison by source-free
vertex splitting. Each selected patch receives private interior
copies, with the sum of copied **physical edge couplings** at most
the original coupling. Increasing ferromagnetic ties between copies
to infinity identifies them and gives a lower original graph by
CJN monotonicity. Thus edge-disjoint paths may cross at interior
vertices, and fractionally overlapping paths are allowed when
their edge budgets are paid. The reduced pair response still uses
the same actual free complement and unchanged restricted source.

For a full four-arm star, exact integration retains its signed
four-spin channel. With terminal weight `W=1+zA+z^2B`, its defect
gain in the actual complement is
\[
 \Delta\mathscr D=
      \frac{zp+z^2q}{Z}
         +3\frac{(zh+z^2k)^2}{Z^2}.
\]
Here q is a signed four-spin response, not boundary predictability;
the note displays a physical case with `q=-24`. Its sign is paid
jointly rather than discarded.

A new original nine-spin planar-square calculation, retaining the
complete eight-spin boundary cycle as the correlated complement,
proves `I_four>6` and `I_four>2 I_best-three>0` on the entire
coupling enclosure. The exact Bernstein certificates have degrees
36 and 68. A six-arm cubic star split into two private tripods
also gives the simple certificate `6J_triangle>=61206/260201`,
exactly twice the previous single-patch simple certificate in that
example. Its finite tie interpolation and identification limit are
recorded exactly.

The broader geometry does not remove TT's short-return ceiling for
the determinant certificate. The original-current occurrence and
scale-normalized amplitude of useful returns remain unpaid. The
exact non-pair four-terminal formula is outside that particular
determinant family, but no growing-source lower amplitude is proved.

### New records and next targets

Three new exact computation suites passed:

- [Precision gluing](../work/precision-gluing-certificate.json):
  256-state child data, sixteen whole-interval cells, the nonlinear
  two-to-four contraction, and the strict subcritical test.
- [Nonlinear capture](../work/nonlinear-capture-certificate.json):
  the 4096-state cubic trial, its interval polynomial, and the exact
  strict separation from the complete linear residual family.
- [Four-terminal returns](../work/four-terminal-certificate.json):
  signed four-terminal identities, correlated-complement interval
  gains, vertex splitting, and the six-arm tie limit.

The linked scripts run through `uv` with the standard library.
No unchanged previous checker or large partition sum was rerun.
Every analytic result retains its physical-law and inherited-input
scope; no independent review is claimed.

The next substantive tasks are to extend the full-matrix or pinned
covariance gluing estimate to growing child sizes, construct a
quantitative nonlinear capture hierarchy with its increasing cost
paid, and obtain original-current response on weakly connected
complement pairs or a growing joint four-terminal certificate.
The all-scale Binder floor and every remaining component of the
exact conformal-limit proposition remain open.

## Previous results: executed surface spectra and three precise propagation limits

The complete `ENTRY.md` was reread. This continuation executes the
finite free-cube Perron target through 64 original spins, derives an
actual gluing inequality and its critical scalar obstruction, opens
a one-copy variational capture interface while excluding its cheapest
trial family, and extends the return certificate to branching
three-terminal patches. The full conformal-limit proposition and
an all-scale Binder floor remain open. These are author derivations
with explicit inherited inputs, not an independent review.

### Uniform original conditional-covariance bounds through 64 spins

[free-cube-perron-execution.md](../work/free-cube-perron-execution.md),
PE1--PE14, executes FR's deterministic free-cube comparison on the
entire rigorous coupling enclosure. The new integer slice transfer
uses exact quadratic source channels and the full cubic symmetry
orbits, with repeated face occurrences retained. Positive integer
Perron vectors have strictly positive rational row slacks.

| Cube side | Original spins | Certified `lambda_max(Gamma_n)/n` upper | Certified normalized conditional `||C||_op` upper |
|---:|---:|---:|---:|
| 2 | 8 | `18/5` | `2349/10000` |
| 3 | 27 | `358/125` | `1869/10000` |
| 4 | 64 | `2601/1000` | `1697/10000` |

The last column holds pointwise for every original exterior record
and finite real additional one-spin field at the exact critical
coupling, with `C=(beta_c^2/n) Cov` on the six-face occurrence frame.
No finite-to-infinite marginal approximation is involved. Sides two
and four are dyadic; side three is an auxiliary conditional-cube
calculation. The finite decreasing upper bounds are not an all-scale
decay theorem.

The complete new integer proof data are in
[free-cube-perron-certificate.json](../work/free-cube-perron-certificate.json),
generated by [the new transfer](../work/free-cube-perron-certificate.py).
The upper endpoint `t=1/4` covers the interval by the proved GKS
monotonicity of this specific Perron target. The beta prefactor is
enclosed by a rational atanh series; a numerical critical value is
never substituted.

### Exact gluing exposes the nonlinear damping that a scalar bound loses

[surface-gluing-obstruction.md](../work/surface-gluing-obstruction.md),
SG1--SG24, derives the actual finite cut equation
\[
 G_s'=G_s E G_s-U_s,\qquad
 U_s(x,y)=\sum_{u<v}E_{uv}
      [-\kappa_{4,s}(\sigma_x,\sigma_y,\sigma_u,\sigma_v)]\ge0.
\]
Every term is in the same intermediate joined law. When the feedback
spectral radius is below one, dropping the nonnegative entrywise
damping gives a rigorous Gaussian resolvent upper bound. The complete
outer-to-inner face matrices are retained in SG14.

For joining eight equal cubes, the exact feedback is
`q_n=beta lambda_max(Gamma_n^(3))`, using three adjacent child faces.
The scalar bound is `c_(2n)<=c_n/[2(1-q_n)]`. A strict full-face
feedback condition would imply finite bulk susceptibility under
arbitrarily large cube tilings. Exact criticality therefore forces
\[
 \beta_c\lambda_{\max}(\Gamma_n)\ge1,
 \qquad q_n\ge1/2.
\]
This excludes strict contraction by that scalar rule. It does not
exclude decay of the actual surface covariance or a different matrix
or nonlinear induction.

The saved finite Perron lower rows additionally prove `q_3>1073/1000`
and `q_4>13/10` at `t=1/4`. Thus this resolvent test fails at the
enclosure's upper endpoint for those sizes. These rejection margins
were computed from the new saved data without repeating the transfer.
They do not assert failure at the unknown exact critical coupling.

### A one-copy capture objective and a strict local-residual obstruction

[local-residual-capture.md](../work/local-residual-capture.md),
LR1--LR29, gives the exact variational identity
\[
 (s-q_\Lambda)-\{2E(SF)-EF^2\}
   =E\{S-E(S\mid\sigma_{\Lambda^c})-F\}^2\ge0
\]
for every explicit `F` centered conditionally on the exterior.
Hence `E[2SF-F^2-(1-rho)S^2]>=0` is an affine **one-copy**
certificate for the existing BP capture target. Heat-bath generator
trials `F=-L_Lambda U` are automatically valid. The full finite
Poisson family attains the exact conditional variance, but no
efficient growing-scale trial is supplied by that completeness fact.

For the linear single-site residuals
`r_i=sigma_i-tanh(beta sum_(j~i)sigma_j)`, the original Gram matrix
is exactly `H=aI-bA_nn`, `b>=0`. The new finite-energy proof gives
\[
 a-6b\ge\kappa_*=
 \frac{p_*^{19}(1-p_*)}{108}>0,
 \qquad p_*=729/16354,
 \qquad 1/5\le\tanh\beta\le1/4.
\]
The mass lower bound is about `1.9043e-28`. Its proof uses an
18-site distance-two pattern and a 3-spaced conditional spin set.
This is a statement about the residual Gram matrix, not a dynamical
spectral gap or a critical mixing theorem.

Even with arbitrarily large collars and arbitrary linear coefficients,
the best trial capture is at most `(a^2/kappa_*) ||w||_2^2`.
Critical susceptibility divergence makes this a vanishing fraction
of the variance of growing equal-spin blocks. Thus enlarging only
this linear residual family cannot certify a fixed BP capture
fraction. Nonlinear or block directions are required; the actual
capture inequality itself is not disproved.

### Three-terminal patches retain branching return channels

[three-terminal-response.md](../work/three-terminal-response.md),
TT1--TT22, applies exact zero-field star--triangle integration to
the original lower-graph response experiment. A patch with at most
three distinct retained terminals has an exact ferromagnetic pair
action after its interior is integrated. Collections may share
terminals, with repeated induced pairs aggregated. More general
interiors are allowed when a supplied elimination order keeps every
current eliminated degree at most three.

The new cubic-tripod certificate retains three channels sharing one
interior spin. Its specified simple lower certificate improves the
best single-path version by at least `45/16` throughout the critical
enclosure, and has uniform response lower bound `30603/260201`.
A four-terminal original cubic star has a strictly negative four-spin
logarithmic coefficient. It therefore cannot be eliminated by the
same exact pair-only rule without retaining an auxiliary variable
or paying a different comparison.

There is also a sharper limit on the **full determinant certificate**:
`Gamma_det<=a(L)/(3P)`. If its selected terminal pairs already have
free-complement correlation at least `g_*>0`, then
\[
 \Gamma_{\det}\le\frac{16}{3g_*}vM^2,
\]
independently of the number of patches. Here `M` bounds all terminal
rows, including endpoints outside source support. The inherited
all-site row estimate implies that arbitrarily many pairs joined
by uniformly short paths in the actual complement contribute only
`o(B_R)`. TT21 gives a near/far decomposition, so useful pairs are
not discarded merely because some selected pairs have short returns.
The necessary response on weakly connected complement pairs remains
unproved. This ceiling concerns the certificate, not the full physical
interaction gain.

### New finite records and next targets

Three new exact computations passed:

- [Free-cube transfer and Perron report](../work/free-cube-perron-certificate.json):
  original cubes of sides two, three and four, rational interval
  acceptance and saved-data gluing rejection margins.
- [Local-residual report](../work/local-residual-capture-certificate.json):
  exact finite-energy constants, 18-site pattern, 3-spaced geometry
  and strictly positive residual mass.
- [Three-terminal report](../work/three-terminal-certificate.json):
  generic three-arm identity, tripod spin sum, whole-interval gain
  comparison and the four-terminal logarithmic obstruction.

No unchanged prior checker or partition sum was rerun. Each new
script is linked from its corresponding note and runs with the
standard library through `uv run --offline --no-project python`.

The next calculations should target **mixed fourth-point damping
in the actual gluing law**, **nonlinear or block generator trials
for BP capture**, or **three-terminal patch response on weakly
connected pairs in the actual complement**. Repeating scalar Perron
tests, enlarging only a linear single-site residual collar, or
adding only short-return patches cannot supply the respective
missing scale mechanism proved absent above.

## Previous results: boundary prediction, corridor return and free-surface gates

The full non-Gaussian conformal-limit proposition and an all-scale
Binder floor remain open. The complete `ENTRY.md` was read afresh.
This continuation develops three new physical interfaces to the
remaining scale problem and executes one new finite certificate.
The earlier original-state Binder bounds through 64 spins remain
unchanged. All new analytic statements are author derivations with
their comparison inputs and remaining hypotheses explicit; no
independent mathematical review is claimed.

### Common-record boundary prediction pays a sharper merge error

[boundary-predictability-transfer.md](../work/boundary-predictability-transfer.md)
replaces the worst-case wired variance by the actual predictable part
of the parent source. For the same source `S=X+Y`, let
\[
 s=E S^2,\qquad s_0=E_\Lambda^{\rm f}S^2,\qquad
 q=E\big(E[S\mid\sigma_{\Lambda^c}]^2\big).
\]
The conditional covariance comparison and total variance give
`0<=s-s_0<=q`. Crucially, `q=E[S^(1)S^(2)]` under two conditionally
independent interior samples sharing the *actual same exterior
record*. Thus `q<=rho s` is a linear target in that two-copy law.
The note gives its exact Gibbs-constraint formulation; an arbitrary
coupled replica law or two independent full states cannot replace it.

Keeping the two child conditional-mean covariances improves the
signed-gate payment. For `0<=lambda<=2`,
\[
 G_{b,\lambda}^{\rm original}
 \ge G_{b,\lambda}^{\rm free}
       -b(1-\lambda/16)(2s_0q+q^2).
\]
For the existing strict DG gate `G_(1/5,1)^free>s_0^2/20`, this
gives the new exact acceptance rules:

| Actual common-record capture | Transferred threshold | Strict gate margin in units of `s_0^2` |
|---|---:|---:|
| `q/s<=1/9` | `1/5` | `1/5120` |
| `q/s<=1/10` | `1/5` | `13/2160` |
| `q/s<=1/3` | `1/10` | `1/128` |

The corresponding child Binder premise is still required. These are
conditional transfer rules, not certified capture bounds for growing
critical blocks. An FK conditional-expectation comparison bounds `q`
by the squared source masses of clusters reaching outside the collar,
in the same original free FK law. It identifies another concrete
target without replacing that law by a worst boundary assignment.

### Exact corridor contraction improves the collective return certificate

[corridor-response-reduction.md](../work/corridor-response-reduction.md),
CP1--CP28, selects paths with disjoint interiors inside each realized
original current component. Their endpoints lie in the actual free
complement `D`. Keeping all of `D` and deleting unused incident bonds
gives a valid lower ferromagnetic graph. Integrating a selected path
is exact and adds
\[
 \lambda_p=\operatorname{arctanh}\!\prod_{e\in p}\tanh J_e
\]
to its endpoint pair. Spin-independent interior partition factors
cancel before the response cost is estimated.

For the induced coupling matrix `L`, put
`T=G_D^(1/2)L G_D^(1/2)` and `P=tr(T)/2`. The same original pure
interaction gain `I_C` from RC2 obeys
\[
 I_C\ge
 \frac{\sum_p\lambda_p\ell^D_{u_pv_p}(X_D)}
 {16\max\{1,P+\|T\|_{\rm HS}\}}.
\]
The note proves a sharper determinant-integral version, a convex
finite-certificate formulation, and an explicit weak-corridor family
where this improves the earlier uncontracted relay by a factor
proportional to the number of corridors. The symmetric `T` may have
negative eigenvalues; no positive-semidefinite assumption is inserted.

The physical source and component law are unchanged. No lower bound
on the abundance or response amplitude of such corridors is proved.
A separate ceiling shows that bounded corridor families still cannot
carry the needed scale-normalized nonlinear signal.

### The conditional covariance has an exact finite free-cube envelope

[free-surface-response-gate.md](../work/free-surface-response-gate.md),
FR1--FR22, applies arbitrary-field covariance domination on the same
finite cube before the bulk infrared bound is used. If `Gamma_n` is
the free-cube covariance on the full six-face occurrence frame, then
\[
 \sup_{S,a}\|C_{S,a}\|_{\rm op}
   =\frac{\beta^2}{n}\lambda_{\max}(\Gamma_n),\qquad
 \sup_{S,a}\operatorname{tr}(C_{S,a}^{\,k})
   =\left(\frac{\beta^2}{n}\right)^k
       \operatorname{tr}(\Gamma_n^k),\quad k\in\mathbb N.
\]
The supremum over the full finite-real-field class is attained by
cancelling the exterior fields. The argument is entrywise/Perron,
not a Loewner comparison, and includes edge/corner duplicates.

Covariance positivity controls cross-face blocks from same-face
data. In particular, the free half-space surface susceptibility
`chi_partial(n)` gives
\[
 \sup_{S,a}\|C_{S,a}\|_{\rm op}
       \le6\beta^2\chi_\partial(n)/n.
\]
A proved `chi_partial(n)=o(n)` would make the zero matrix a
zero-information decoder with vanishing operator error. A rate
`chi_partial(r)<=K r^alpha`, `alpha<1`, also makes the surface
squared-correlation sum finite. The weighted fourth-moment target
is then bounded for `alpha<=1-s`, with `1/2<s<1`.
No required three-dimensional surface rate is established here.

A positive-vector finite Perron certificate transfers directly to
every original conditional Hessian without a wired/free variance
correction. GKS monotonicity proves that its upper-coupling endpoint
check covers the interval for this particular target. A fixed
supercritical upper endpoint cannot be substituted for exact
criticality in an all-scale argument. This new Perron target has
not yet been executed.

### New exact finite evidence

[corridor-response-certificate.py](../work/corridor-response-certificate.py)
and [its report](../work/corridor-response-certificate.json) enumerate
the 16 spin configurations of an original cubic square. They prove
the exact corridor contraction and a strictly positive degree-14
Bernstein certificate on the whole inherited enclosure
`101/500<=tanh(beta_c)<1/4`. Its uniform pure fourth-response lower
bound is `4027446609/400000000000`.

On that same finite cyclic example, exact conditional partition
polynomials give
\[
 \frac{q}{s}=\left(\frac{t}{1-t+t^2}\right)^2
       \le\frac{16}{169}<\frac1{10}.
\]
This checks the common-record observable in an actual finite law;
it does not certify growing-block capture in the original critical
state. The report also preserves the three new rational transfer
margins and the exponential constant in the corridor bound.
The final augmented checker passed. No unchanged earlier partition
sum or certificate was rerun.

Reproduce the new certificate from this unit with:

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/corridor-response-certificate.py
```

### Current continuation priorities

1. Prove `q/s` capture for the actual growing rectangle/collar
   sequence, using the common-record probability/DLR hierarchy or
   the original FK boundary-cluster target. Retain the finite-free
   gate premise and its criticality scope.
2. Find a paid packing of two-terminal corridors under the original
   current law, with actual free-complement response and determinant
   budgets. The new contraction removes a partition cost but does
   not create the missing response amplitude.
3. Establish a critical free-surface return estimate, or propagate
   the finite Perron certificate through a growing cube sequence.
   Keep the stronger weighted norm requirement separate from
   vanishing Euclidean operator error.
4. Reuse the saved DG/AT data when testing these new targets.
   The earlier variance-dressed pin code remains available if the
   surface route does not close; no existing certificate needs a
   repeat run without a changed input or a concrete new question.

## Previous results: ninth batch, physical pin-response reduction

The complete conformal-limit proposition and all-scale Binder floor
remain open. This first ninth-batch commit records the completed
physical covariance reduction; the parallel cubic and collective-return
work is being restored after an interrupted publication.

[pin-response-compression.md](../work/pin-response-compression.md),
PR1--PR32, defines the actual endpoint-balanced pin parameter
\[
 \theta_{xy}=\tanh\!\left(\frac14\log
 \frac{p_{++}p_{--}}{p_{+-}p_{-+}}\right).
\]
It is exactly invariant under the two endpoint fields. Balancing
those fields and applying Ding--Song--Sun gives
\(0\le\theta_{xy}\le G(x-y)\), pointwise in every exterior record
and every finite real one-spin field. The exact two-spin calculation
proves
\[
 \left|c_{xy}-(1-m_x^2)(1-m_y^2)
       (\theta_{xy}+2m_xm_y\theta_{xy}^2)\right|
 \le40\theta_{xy}^3.
\]
The third power of the inherited inverse-distance bound is summable
on the face frame. Thus the corresponding normalized physical matrix
\(K_2\) approximates the original conditional covariance \(C\) with
uniform operator error \(B_\beta/n\), including repeated edge and
corner occurrences. For \(1/2<s<1\),
\[
 \left|\sqrt{\operatorname{tr}(W_s^2C^4)}
       -\sqrt{\operatorname{tr}(W_s^2K_2^4)}\right|
 \le C n^{s-1}\sqrt{\log(2n)}\longrightarrow0.
\]
This transfers the actual common-record \(L^p\) fourth-moment target
without a spectral-gap assumption. Arbitrary nonlinear core tilts
are outside the pair-Ising premise. The actual variance factors
remain part of the matrix and have not been shown cheap or smooth.
PR27--PR30 pay a direct code of logarithmic size
\(O(n^4\log(1/\delta))\), and separate sufficient kernel/variance
accuracy conditions. An \(o(n)\)-information Euclidean decoder and
the uniform weighted fourth-moment bound remain open.

The new finite coefficient calculation, including the exact
constant \(1945/54<40\), is preserved in full in PR Section 10.
Its proof and record were recovered without rerunning the calculation.
The manuscript credits session 2's paid smooth-source response code
and session 5's fixed-dimensional covariance concentration at immutable
main e452aaf074acf517e4fafc26c3fc84aec0c2c291, with their norms and laws
kept explicit. The complete ENTRY was reread after the interruption.
No independent mathematical review is claimed.

## Previous results: eighth exploration batch

**The complete conformal-limit proposition and an all-scale Binder
floor remain open.** This batch executes a finite homogeneous
rectangle-merge gate over the entire rigorous coupling interval,
strengthens the original 32/64-spin Binder bases, and pays the
variance error needed to transfer a free gate. It also develops
collective cut-response estimates and covariance codes for the
unchanged conditional model, with their remaining scale and norm
requirements retained.

### Stronger Binder bounds in the original critical state

[finite-volume-aggregation-transfer.md](../work/finite-volume-aggregation-transfer.md),
AT20--AT22, uses the new exact free 32-spin defect and the
already established SA variance-elimination inequality. The strongest
executed original-model bounds in this unit are now:

| Original source support | Spins | Strict Binder lower bound |
|---|---:|---:|
| \(2\times2\times2\) cube | 8 | \(307/500=0.614\), unchanged |
| \(4\times2\times2\) rectangle | 16 | \(2/5=0.4\), unchanged |
| \(4\times4\times2\) rectangle | 32 | **\(123/500=0.246\)** |
| \(4\times4\times4\) cube | 64 | **\(123/1000=0.123\)** |

All refer to the equal-spin source in the stipulated infinite-volume
critical free state, with \(B=D/V^2\).
The new free lower-endpoint anchor is
\(d_{32}=3937.007284807647\ldots\). Its exact margin above the
32-spin acceptance threshold is \(34.486334023647\ldots>0\).
The 64-spin result uses two translated anchors in the same state,
drops only nonnegative mixed defects, and has twice that margin.
These conclusions do not require the unexecuted wired-variance
condition below. The old 8/16-spin partition sums were not rerun.

### A certified homogeneous free merge, with a retained child slack

[disagreement-aggregation-gate.md](../work/disagreement-aggregation-gate.md)
uses all 32 spins and 64 bonds of the free \(4\times4\times2\)
prism. Its two reflected sources \(X,Y\) each contain 16 spins.
With the SC notation, \(s=E(X+Y)^2\), the exact computation proves
\[
 d-\frac15v^2>0,\qquad
 \boxed{G_{1/5,1}>\frac{s^2}{20}}
 \quad\text{for all}\quad
 101/500\le\tanh\beta\le1/4 .
 \tag{B8.1}
\]
This preserves one copy of the child slack in the actual finite
common-law merge. Every nonzero positive combination of the two
half sources also has Binder \(>1/5\) throughout this interval.

A single packed-integer transfer supplies the joint moment
polynomials, and four degree-128 numerator polynomials each have
129 strictly positive Bernstein coefficients on the full parameter
interval. The sign is therefore certified between the endpoints.
At the lower endpoint, \(G_{1/5,1}=500.5701654557\ldots>0\),
whereas \(T_{1/5}=G_{1/5,2}=-34.9389401629\ldots<0\).
The latter rules out that more restrictive gate on the whole
adopted enclosure; it does not determine its sign at the exact
critical coupling.

The folded-domain calculation also retains the actual
random-domain variance fluctuations. For disagreement/agreement
conditional variances \(F,G\), put
\(N=E_\nu(G-F)^2\) and
\(\widehat N=N-\operatorname{Cov}(X^2,Y^2)/2\).
DG6--DG9 prove the joined-half correction
\[
 \widehat N-d/2=\operatorname{Var}_\nu(F+G),\qquad
 3\widehat N=d/2+E_\nu(\Delta_-+\Delta_+).
\]
It gives the appropriate conditional-domain fourth-moment bounds
and a convex quartic source functional. The internal doubled
couplings and joining tilt remain explicit. This does not transfer
an independent-replica observation experiment to joined halves.

### Physical transfer with a finite boundary-variance budget

The new AT note keeps the source coefficients fixed between a
finite free reference and the original state. For
\(0\le b\le2\), \(\lambda\ge0\), its paid comparison is
\[
 \boxed{
 G_{b,\lambda}^{\rm original}
 \ge G_{b,\lambda}^{\rm free}
 -\left(b+\frac{[\lambda(3-b)-6]_+}{4}\right)
       \left(s_{\rm wired}^2-s_{\rm free}^2\right).}
 \tag{B8.2}
\]
The same comparison holds for the full \(K_{b,\lambda}\).
For \(\lambda\le2\), the cumulant combination is increasing;
for larger multipliers, the adverse child-defect increment is
bounded using the already adopted fourth-moment increment
comparison. No monotonicity of \(e-f\) is assumed.

Applied to B8.1, a wired/free parent-variance ratio at most
\(11/10\) would preserve the original threshold \(1/5\), with
strict gate margin \(s_{\rm free}^2/125\). A ratio at most \(3/2\)
would preserve threshold \(1/10\). The standardized plus-boundary
mean can pay this ratio through
\(s_{\rm wired}-s_{\rm free}\le(E^+S)^2\).
**Those variance bounds have not been computed or proved here.**

AT7 extends the globally affine tangent construction to
\(0\le\lambda\le6\), since its quadratic determinant has the
positive decomposition
\[
 56+24b(2-b)+(6-\lambda)(3-b)(28-4b)\ge56.
\]
AT16--AT18 also give the normalized physical slack recursion.
For multipliers bounded strictly below four, its child-deficit
factor is at most \(\lambda/4<1\). Bounded signed-gate errors
can therefore preserve a slightly lower positive threshold
without a summability assumption. The required physical
gate and boundary estimates must still hold at every scale.

### A positive collective certificate with its original-current budget

[collective-response-certificate.md](../work/collective-response-certificate.md),
RC12--RC15, extracts the coefficient statement in CJN's primary
proof and extends it to repeated marks through finite private
leaves. For a fixed positive source and physical edge response
\(\ell_e=\partial_eD\),
\[
 \mathcal Z^3\ell_e
 \text{ has nonnegative coupling coefficients},\qquad
 \partial_f\ell_e+3G_f\ell_e\ge0.
 \tag{B8.3}
\]
It supplies an explicit signed balance for the negative four-spin
channel from the previous batch. Its ordinary-moment form is a
valid four-replica inequality and passes to the original critical
state at fixed source support. It does not assert that the cross
channel itself is nonnegative.

For independent free blocks joined by an arbitrary physical cut
matrix \(\mathsf K\), define
\[
 Q=\operatorname{Tr}(G_A\mathsf K G_B\mathsf K^T),\qquad
 a_0=4\sum_{uv}K_{uv}(c_u^Ad_v^B+d_u^Ac_v^B).
\]
RC18--RC22 pay the cut partition function by a Gaussian pairing
comparison and prove
\[
 D_{\rm joined}-D_{\rm cut}
 \ge\frac{3\pi}{16}\frac{a_0}{\max(1,\sqrt Q)}.
 \tag{B8.4}
\]
There is no tree, one-bond, or small-interface hypothesis.
Choosing a smaller actual cut with \(Q\le1\) gives a finite
convex certificate with rational constant \(8/15\).
If the source lies only in \(A\), the initial response is zero,
but the second coefficient is
\(a_1=2\sum_{u<x}(\mathsf K G_B\mathsf K^T)_{ux}
\ell_{ux}^{A}\ge0\), and the gain is at least
\(a_1/[5\max(1,Q)]\). These are physical cut responses with
their normalizers paid, not the old sums of variance-square gains.

For a component \(C\) drawn from the unchanged original
sourced-plus-vacuum current law, let \(D=H\setminus C\) and keep
the restricted source \(X_D\) fixed while restoring the cut.
RC3--RC10 prove, for the prescribed variance-one critical source,
\[
 \boxed{
 B_R^2/4\le\liminf_{H\uparrow\mathbb Z^3}E I_C
 \le\limsup_{H\uparrow\mathbb Z^3}E I_C
 \le(5/\sqrt3)B_R^{3/2},\qquad
 I_C=D_H(X_D)-D_D(X_D),}
 \tag{B8.5}
\]
eventually in \(R\). The lower coefficient comes from the
inherited positive six-leg identity, with the discarded-source
fourth loss bounded separately by \(4M^2K_H/v\).
The outer free exhaustion precedes the scale limit.

RC26 supplies a concrete nonnegative cut-return certificate
\(\gamma_C\le I_C\) in that same original experiment.
Proving \(E\gamma_C\ge\theta K_H\) would force
\(B_H\ge3\theta^2/25\), but this geometric premise remains
unpaid. The proven \(B_R^2\) response lower bound can vanish;
it is not a scale-uniform Binder floor. RC29--RC30 also quantify
why bounded interfaces or boundedly many return ports cannot
supply the missing original-scale amplitude.

### The full original Hessian chart in a smooth-source trace norm

[original-covariance-localization.md](../work/original-covariance-localization.md)
keeps the actual exterior record, conditional kernel, source
dependence, and covariance orientation. Write
\(C_S(h)=\operatorname{Cov}_{K_S^h}(Z)\), and let \(W_s\)
weight dyadic source level \(j\) by \(2^{sj}\).
For \(s>1/2\), \(t>0\), bounded driving-source radius \(R\)
and record relative entropy \(\Delta\), OL20 gives a finite code
with
\[
 \sup_{\rho:D(\rho\Vert\mu_S)\le\Delta}
 E_\rho\sup_{\|W_t h\|\le R}
 \left\|W_s^{-1}[C_S(h)-\widehat C_T(h)]W_s^{-1}\right\|_1
 \le\epsilon .
 \tag{B8.6}
\]
The original neutral-source Laplace estimate pays a weighted
quadratic exponential envelope, the trace tails, and a
dimension-free expected derivative bound. It gives the threshold
\(s>1/2\); the covariance operator bound alone would give the
direct trace threshold \(s>1\).

OL21--OL23 count both the matrix alphabet and the driving-source
net. For \(\epsilon_n=[\log(e+n)]^{-b}\), \(0<b<t/2\),
the logarithmic alphabet is \(n^{o(1)}=o(n)\) and the expected
uniform trace error vanishes. This controls growing orthonormal
families of smooth responses, including their actual orientation.
It is an information bound, not a runtime claim or a Gaussian
replacement of the critical cube. OL26--OL28 separately pay
physical deterministic and record-adaptive source truncation.

The actual cubic DLR structure supplies another exact interface.
If \(a,b\) are the raw conditional mean vectors before and after
flipping one adjacent exterior pin, then OL30 proves
\[
 (C_S(0))_{uv}
 =\frac{\beta_c^2}{n}(1-a_v^2)
                  \frac{b_u-a_u}{b_v-a_v},
 \tag{B8.7}
\]
with denominator uniformly separated from zero by finite energy.
The full neighborhood-code and mean-error costs are explicit.
OL34--OL36 show that recovering the entire raw boundary mean
vector with vanishing per-coordinate error requires
\(\Omega(n^2)\) information in the actual original model.
This obstructs that mean-first route; it is not a covariance-code
lower bound. The direct smooth-source code avoids that task.
Converting B8.6 to the full Euclidean operator norm still costs
\(n^{2s}\), so the original unsmoothed strong-mode target remains
open.

### New evidence and bounded source synchronization

| New computation | Result | Scope |
|---|---|---|
| [disagreement-aggregation-gate.py](../work/disagreement-aggregation-gate.py) / [report](../work/disagreement-aggregation-gate.json) | PASS | One new 32-spin exact transfer; four full-interval certificates with 516 strictly positive integer Bernstein coefficients |
| [finite-volume-aggregation-transfer.py](../work/finite-volume-aggregation-transfer.py) / [report](../work/finite-volume-aggregation-transfer.json) | PASS | Saved-fraction acceptance for the original 32/64-spin bounds, multiplier identities, and two conditional variance-transfer budgets |

The transfer was compiled once, and the interval stage used its
saved joint moment polynomials. The acceptance arithmetic used
that saved report. No old partition sum or unchanged checker was
rerun. The response and covariance notes are analytic derivations;
their assertions are not described as computational validation.

The frozen current sources include session 1's actual-domain
moment closure and its forest/leaf/carrier restrictions, session
2's arbitrary-boundary local corrections and retained-locality
results, and session 5's complete conditional Gaussian experiment
and mean-action obstructions. Their stronger conclusions are
credited at their actual scope. The original-current calculation
also retains session 3's original visits and positive six-leg
identity; session 4's contact theorem still needs its contact
retention and repeated-contact costs. None of these sources is
silently converted into an unpaid cubic gate or Hessian premise.

The bounded publication update at 48c9ff93 reads the directly
relevant new scope/proof sections from sessions 1, 3, 6 and 8.
Session 1 now gives this fixed prism an independent-overlap
Gaussian window through a finite deformation of total coupling
\(33\beta\); that extensive growing-box cost and its observation
law do not pay DG's physical variance capture. Session 3 now
recovers original records by variance-loss occupation, controls
all native revisits, and pays the marked pin/feedback comparison
at Binder scale, with its stated record and selection conditions.
Those pin budgets do not replace RC's zero-field cut response.
Sessions 6 and 8 give stronger scalar matching, fixed-probe
conditional covariance concentration, and fixed-window source
decoupling; their conditioning, windows and remaining common-mean
criterion do not remove OL37's Euclidean conversion. The three
new route manuscripts give immutable references and exact scope.
This was one bounded publication synchronization, not a full
current-source survey.

## Previous results: seventh exploration batch

**The full conformal-limit proposition and scale-uniform Binder floor
remain open.** The original finite bounds of the sixth batch are
unchanged. This continuation replaces several broad missing premises
by more specific physical moment targets, proves where their signs
do and do not propagate, and constructs a covariance code for an
explicitly averaged source experiment. A new exact example shows
that the previous negative-sign diagnostic can miss a large Binder
deficit even on a connected ferromagnet; a lower-degree positive-gap
test succeeds there.

### A mixed `2+2` gate with a one-copy affine certificate

[source-cone-propagation.md](../work/source-cone-propagation.md)
uses the already established fixed-pair fourth-cumulant matrix
positivity. For reflection-exchanged positive sources `X,Y`, retain
`v=EX^2=EY^2`, `c=EXY`, `d=-kappa_4(X)`,
`e=-kappa_4(X,X,X,Y)`, and `f=-kappa_4(X,X,Y,Y)`.
The complete contraction of that inherited positivity to the
two-source span is

\[
 d\ge0,\qquad 0\le f\le e,\qquad e^2\le df.
 \tag{B7.1}
\]

In particular the earlier connected gate `H_b` has the sufficient
lower objective

\[
 \begin{split}
 H_b\ge T_b
 &=14f-b(2v^2+8vc+4c^2)\\
 &=(14-2b)v^2-8bvc+(28-4b)c^2-14E(X^2Y^2).
 \end{split}
 \tag{B7.2}
\]

For `0<=b<=2`, the quadratic part is positive definite. Its tangent
at any known rational `(v_0,c_0)` is therefore a **globally valid
one-copy affine lower objective**, involving only second moments and
the mixed fourth moment `E X^2Y^2`. Proving that objective nonnegative,
together with the child Binder hypothesis, preserves threshold `b`.
SC16--SC23 also give a family that retains a chosen amount of child
slack, an explicit cell error at most `48 h^2 L^2` for relative
halfwidth `h` in a known variance unit `L`, and the alternative
two-replica formulation. The target's positivity is to be proved;
it is not inserted as an assumed cut.

There is also an exact physical loss variable. Put `U=X-Y`, `S=X+Y`:

\[
 J=\operatorname{Var}(U)\operatorname{Var}(S)-E(U^2S^2)
   =2(d-f)\ge0,
 \qquad
 5J\le16d-D(S)\le7J.
 \tag{B7.3}
\]

Thus preserving a Binder threshold requires an upper bound on a
positive square-correlation loss. With `rho=c/v` and `chi=f/d`,
a nondecreasing Binder ratio necessarily has `chi>rho^2` when
`rho<1`; the note gives a sharper quantitative threshold and a
sufficient one. Positive covariance and the full listed source-cone
inequalities alone do not provide this retention. SC24--SC32 give
an explicit connected `2 x 4 x 5` ferromagnetic prism with both
20-spin children strictly above `B=1/10` and the parent strictly
below it. Every nonnegative child-slack multiplier fails there,
even while the covariance ratio approaches one. Its positive
couplings are inhomogeneous; it is a universal-cone obstruction,
not a counterexample in the original critical infinite state.

### Exact reflection-cut curvature and a physical cross-edge obstruction

[collective-response-flow.md](../work/collective-response-flow.md)
extends the binary-bond tilt identity to four source slots. For a
single physical bond `e`, let
`L_e=partial_(J_e)^2+2G_e partial_(J_e)`. Every raw moment is
annihilated by `L_e`; on the fourth deficit the remaining term is
twice the sum of products of the corresponding covariance responses.

For an actual bond-plane reflection cut, the source-aggregation
gate is convex in a single bond's exact binary-tilt coordinate.
The contrast loss `J` in B7.3 is concave in that coordinate. The
latter uses the actual folded disagreement-set FKG law: its
conditional variances retain the doubled internal couplings,
and increasing a matching cut bond decreases `Var(X-Y)` while
increasing `Var(X+Y)`. This does not assert monotonicity of `J`
itself or replace a simultaneous cut by independent edge flows.

CR21 identifies the exact transport of the positive edge response:
with `h_e=partial_e V`, `ell_e=partial_e D`, and `Y_e` the edge
spin product,

\[
 \partial_f\ell_e+G_f\ell_e+G_e\ell_f
 =6h_eh_f+\ell_{Y_eY_f},\qquad
 \ell_Z=6V\operatorname{Cov}(X^2,Z)
                  -\operatorname{Cov}(X^4,Z).
\]

Shared-endpoint edges reduce the last term to a nonnegative pair
response. Two disjoint physical bonds generate a four-spin channel
whose sign is not supplied by the inherited coupling monotonicity
theorem.
A six-edge rectangular cycle with **every retained bond at the
exact `beta_c`** makes that channel strictly negative. Integrating
the two unmarked middle spins gives side transmissions `t_c^2`
and rung transmissions `t_c`; the strict sign follows throughout
the inherited upper range `t_c<1/4`. This is a homogeneous cubic
subgraph witness, not a counterexample to the original infinite
state. It rules out deleting the collective cross terms merely
because the individual-bond curvature has a positive sign.

CR31 also pays both new favorable curvature budgets under the
unchanged original diffuse-source normalization. The accumulated
slack convexity is at most `6 t_c M_R^2=o(B_R)`, and the magnitude
of the averaging-loss concavity correction is at most
`2 t_c M_R^2=o(B_R)`. Thus these signs cannot alone close the
source-scale induction: the quantitative first-order collective
balance remains essential. The signed cross channel has a
three-replica affine form; curvature products may need four.

### A connected sign-test failure and a degree-8 replacement

[lee-yang-sign-stability.md](../work/lee-yang-sign-stability.md),
LS1--LS22, proves a stronger obstruction than the earlier touching
zero example. Four marked spins on a homogeneous connected path
reduce exactly to transmissions `(r,tau,r)`. Their characteristic
function and Binder satisfy

\[
 \phi(h)=(\cos^2h-r\sin^2h)^2
          -\tau(1+r)^2\sin^2h\cos^2h,
 \qquad B>\frac{1+3r}{2(1+r)}>\frac12.
 \tag{B7.4}
\]

All source zeros are simple for `tau>0`, but the negative depth
is `-[4r tau+(1+r)^2 tau^2]/[4(1+tau)]`. For any fixed even
cosine Taylor order, a sufficiently long connecting path makes
the upper polynomial positive at **every** frequency. Simplicity
does not pay a uniform sign margin.

The replacement uses a positive characteristic gap. For a physical
variance upper bound `V<=U`, the following one-copy objective is
sufficient:

\[
 \boxed{
 A_4(1/U)=1-\frac{EX^2}{2U}+\frac{EX^4}{24U^2}
 -\frac{EX^6}{720U^3}+\frac{EX^8}{40320U^4}
 \le\frac{59}{100}
 \ \Longrightarrow\ B>\frac12.}
 \tag{B7.5}
\]

Under the contrary hypothesis, the classical physical Lee–Yang
product gives `phi(1/sqrt(U))>=exp(-10/19)>59/100`.
The cosine upper truncation has error at most `1/3840`.
More generally, fixed-order positive-gap gates detect any strict
Binder separation once their relative variance resolution is paid.
They do not require a negative characteristic value.

A new rational calculation uses a 23-vertex homogeneous free path,
`r=1/5`, and `tau=5^(-20)`. It certifies `B>2/3`, while the
degree-24 sign polynomial is positive on the entire nonnegative
frequency half-line. Exact Sturm variations are `(6,6)` at both
parameter endpoints. The degree-8 objective is
`0.5881340479864783...<59/100`; positive Bernstein coefficients
certify the full interval `0<=tau<=5^(-20)`. These are new finite
comparison results, not stronger original-cube bounds.

LS21a--LS21b also give an original-law finite acceptance rule. With
finite free variance `V_N^-`, symmetrized-wired upper variance
`U_N`, and `delta_N=U_N-V_N^-`,

\[
 A_{4,N}^-(1/U_N)+\sqrt{\delta_N/U_N}\le59/100
 \quad\Longrightarrow\quad B_{\rm original}>1/2.
 \tag{B7.6}
\]

The square-root cost is the inherited source-weighted FK coupling.
Critical uniqueness pays eventual boundary convergence at a fixed
source support; it supplies no uniform growing-source box size.
Coupling enclosures and finite arithmetic errors must still be paid
in an actual critical calculation. No such growing-source test was
executed in this batch.

### Compression after source averaging, and a stronger orientation barrier

[original-covariance-compression.md](../work/original-covariance-compression.md)
keeps the original core covariance `C_S` and declares a separate
averaged-source target `Cbar_S`. After explicitly subtracting the
actual conditional mean, averaging simultaneous dyadic XOR
permutations of the face coordinates makes this covariance block
diagonal in a deterministic Walsh basis, with blocks of size six.
This changes the source experiment; it is not an assertion that
the original Hessian already commutes with those permutations.

For this averaged covariance, the actual neutral-source MGF bound
gives an expected high-frequency tail `O((K+1)2^(-K))`. Quantizing
the remaining blocks produces a full-matrix decoder with mean
operator error `epsilon` and log alphabet
`O(epsilon^(-2) log^3(1/epsilon))`, uniformly in cube side `n`.
Weighted powers have a uniform trace budget when `r>2s+2`; in
particular the fourth power covers `1/2<s<1` for this target.

A different hard-spin comparison shows why the averaging cannot
be removed using the current envelopes alone. Conditional on a
random record, it is a positive-coupling zero-field star, and its
unconditional spin marginal is an ordinary ferromagnetic star.
It satisfies the pointwise covariance, cubic trace, local density
and averaged neutral-source bounds used by the current route, yet
retaining its microscopic covariance spike with vanishing operator
error requires `Theta(n^2)` record information, despite identically
zero conditional means. OC20--OC32 prove both that information
barrier and an order-one loss under source averaging. The construction
changes the core interaction graph and record mechanism; it is
not an original-cubic DLR counterexample. The actual unsymmetrized
Hessian still needs an additional structural comparison or code.

### Evidence and current-source integration

Two new exact checkers passed once each. The
[sign-obstruction checker](../work/lee-yang-sign-obstruction.py) and
[report](../work/lee-yang-sign-obstruction.json) certify the Sturm,
Bernstein, and rational positive-gap inequalities. The
[source-cone checker](../work/source-cone-propagation.py) and
[report](../work/source-cone-propagation.json) certify 23 polynomial
identities and five strict rational bounds, including the connected
prism's uniform tilt-remainder certificate. The coupling-flow and
covariance results are analytic author derivations with complete
arguments and explicit hypotheses. No unchanged checker or partition
sum was rerun, and no independent review is claimed.

The bounded source read at `150eea200` includes the relevant new
unit-2, unit-4, unit-5 and unit-6 results. Their precise scope is
recorded in the new notes. In particular, unit 2's finite-volume
reference construction now pays initialization and exact rejection
correction; unit 4's normalized FK contact certificate removes an
earlier internal-susceptibility premise; unit 5 reconstructs weak
macroscopic source experiments from its mean coordinates; and unit
6 gives a terminating finite free/wired replacement at each fixed
Gaussian source radius. These are substantive advances. They do
not yet certify the growing mixed-curvature target, the original
unsymmetrized high-band decoder, or a scale-uniform Binder floor.

## Previous results: sixth exploration batch

**The full conformal-limit proposition remains open.** This batch
completes one microscopic spatial doubling in the original critical
state, introduces an exact threshold-preserving source-aggregation
gate, and isolates the collective response that a repeatable scale
step still needs. The boundary-spectral route now has a concrete
original-law covariance-decoder certificate, with its information
and norm costs retained.

### Original-model Binder bounds through a full microscopic doubling

[source-aggregation-gate.md](../work/source-aggregation-gate.md),
SA1--SA18, proves the following for `X_Q=sum_(x in Q) sigma_x` in
the prescribed infinite-volume critical free state, with
`B_Q=(3(E X_Q^2)^2-E X_Q^4)/(E X_Q^2)^2`:

| Original source support | Spins | Strict Binder lower bound |
|---|---:|---:|
| `2 x 2 x 2` cube | 8 | `307/500 = 0.614` |
| `4 x 2 x 2` rectangle | 16 | `2/5` |
| `4 x 4 x 2` rectangle | 32 | `1/5` |
| `4 x 4 x 4` cube | 64 | `1/10` |

The new computation integrates the 16-spin rectangle's complete
56-site collar exactly, using six conditional face tables and
`2^16` core records. At the inherited certified lower critical
endpoint `t=101/500`, its free fourth-defect anchor is
`d_16=1118.6697717200677...`. It exceeds the exact acceptance
threshold `131072/125=1048.576`.

The positive mechanism combines `D>=d` with the **already proved**
pinned-GHS regression bound `D>=2V^3/W^2`, where `W=sum w_i`.
Eliminating the unknown physical variance gives

\[
 B\ge(4d/W^4)^{1/3}.
 \tag{B6.1}
\]

For a rational target `b`, let `Delta=d-b^3 W^4/4` and
`v_*=bW^2/2`. The exact polynomial dual is

\[
 D-bV^2=\tfrac13(D-d)
 +\tfrac23(D-2V^3/W^2)+\tfrac\Delta3
 +\frac4{3W^2}(V-v_*)^2(V+v_*/2).
 \tag{B6.2}
\]

All terms are nonnegative when the physical premises hold, and
`Delta>0` gives a strict margin. The 8-spin improvement uses the
saved PA defect fraction; its partition sum was not rerun. The
32- and 64-spin bounds tile two and four translated 16-spin
rectangles in the **same original law**. Nonnegative mixed fourth
defects give the required summed anchor without assuming that the
blocks are independent.

These bounds establish the complete `2^3 -> 4^3` microscopic
doubling at threshold `1/10`. They are not a repeatable induction.
SA19 shows that dropping the mixed defects loses a factor `1/q`
when aggregating `q` blocks. More broadly, SA20 proves that even a
perfect defect anchor used only in B6.1 yields a vanishing bound
as the critical equal-spin boxes grow. This is a limitation of
that scalar certificate, not an upper bound on the physical Binder.

### The next aggregation gate has no fixed multiplicative loss

For reflection-exchanged sources `X,Y` in one physical law, write
`v=EX^2=EY^2`, `c=EXY`, `d=-kappa_4(X)`,
`e=-kappa_4(X,X,X,Y)`, and `f=-kappa_4(X,X,Y,Y)`.
SA21--SA26 give

\[
 D(X+Y)-bV(X+Y)^2
 =2(d-bv^2)+H_b,
 \qquad
 H_b=8e+6f-b(2v^2+8vc+4c^2).
 \tag{B6.3}
\]

A physical `H_b>=0` bound on each of the three rectangular merge
types preserves the same threshold `b`. A nonnegative slack
multiplier can give a more flexible dual. These objectives have
moment degree two, so two replicas suffice. SA27--SA31 also give
the complete positivity cone for all nonnegative relative source
weights, by reducing a palindromic quartic to a quadratic on a
half-line.

The new calculation retains a useful failure: independently using
the free mixed-defect lower anchors and wired covariance upper
anchors does not certify this connected-gain condition, even on
the first merge at `b=1/10`. The successful table above uses B6.1;
it does not claim that the separate `H_b` tests have passed. Joint
physical moment information or a new connected-gain comparison is
still needed on growing source pairs.

### Lee–Yang cuts and a one-copy alternative

[lee-yang-source-gates.md](../work/lee-yang-source-gates.md),
LY6--LY14, specializes the classical multivariate Lee–Yang theorem
to the physical finite-support source marginal, even after
infinite-volume free exhaustion. For an even `N` equal-spin source,
the polynomial in `sinh^2 h` has negative real roots. Its classical
Newton inequalities supply target-valid two-replica rows; the
first is `D>=6V^2/N-4V`. Their exact scope differs from arbitrary
boundary mixtures. No claim of a new Lee–Yang theorem is made.

The same physical zero property gives a **one-copy** alternative
finite objective. If `V<=U` is certified and

\[
 A_{12}(6/U):=
 \sum_{j=0}^{12}\frac{(-1)^j(6/U)^j}{(2j)!}E X^{2j}\le0,
 \quad\text{then}\quad B\ge1/3.
 \tag{B6.4}
\]

The objective is affine in moments through degree 24, independent
of source size. Its global cosine-Taylor truncation error is at
most `3^13/13!<1/3000`. The proof uses the first Lee–Yang zero
`xi_1` and `12/(xi_1 sqrt(V))^4<=B<=6/(xi_1 sqrt(V))^2`.
The rational coefficients and truncation margin are checked, but
**no original-model growing-source sign-gate LP has been solved**.
The source support and spatial hierarchy can still grow, and a
negative characteristic-function margin is a sufficient test,
not a necessary characterization of non-Gaussianity.

### Cyclic interfaces: positive identities and an explicit obstruction

[cyclic-interface-response.md](../work/cyclic-interface-response.md),
CI4--CI23, gives an exact addition formula on arbitrary cyclic
ferromagnetic graphs. For one physical bond, with its response
evaluated in the actual preceding graph,

\[
 \delta D=\alpha\ell+3(\delta V)^2,\qquad
 \ell=6V\operatorname{Cov}(\sigma_u\sigma_v,X^2)
       -\operatorname{Cov}(\sigma_u\sigma_v,X^4)\ge0.
 \tag{B6.5}
\]

The sign is inherited CJN monotonicity; the finite binary-tilt
decomposition and its use are explicit. For two independent
interacting blocks joined by **two** physical bonds, CI19 pays
the adverse loop term with a complete nonnegative decomposition,
proving `D_join>=D_A+D_B+3(Delta V)^2` even when a cycle is created.

This stronger two-bond formula does not extend unchanged to
arbitrary interfaces. A connected homogeneous two-row ladder
retains a positive variance-gain fraction while its normalized
fourth deficit tends to zero. The analytic family permits every
retained bond to equal `beta_c`, but remains a different narrow
graph from the full critical cubic model. A new exact `2 x 32`
ladder calculation at `t=1/5` certifies a strict violation of the
count-free extension, with normalized gap `-0.116287992378...`.

For the **original** diffuse critical source, CI34--CI39 prove
that all explicitly accumulated microscopic square gains are
`O(M_R^2)=o(B_R)`, even when many edges are restored. The possible
macroscopic gain must therefore reside in the nonnegative
collective response `sum_e alpha_e ell_e` or another mechanism
that has paid its source normalization. CI40--CI41 provide its
explicit three-replica local response cut. They do not give an
absolute lower floor, or permit all intermediate responses to
be replaced by the final graph's law.

### Original-core spectral selection and a four-replica decoder target

[original-core-mode-selection.md](../work/original-core-mode-selection.md),
OM7--OM23, keeps the unchanged original core and exterior law.
For the level-`J` high-frequency covariance `C_E,S`, a record code
`T` decoding that matrix with mean operator error `e` satisfies

\[
 E\sum_{i=1}^k\lambda_i(C_{E,S})
 \le2ke+4c_\beta2^{-J}
       \{I(T;S)+(k/2)\log2\}.
 \tag{B6.6}
\]

This follows from a joint projector Laplace bound and charges
information once for the selected subspace. It requires no
eigengap. Finite code dictionaries give an exponential tail;
tracking a persistent microscopic rank-`k` strong space at fixed
small distortion requires order `kn` information. A genuinely
cheaper full-band decoder with vanishing operator error would
therefore eliminate that band's strong spectrum. Such a decoder
has not been constructed.

OM22 writes the squared Frobenius decoder residual exactly using
four replicas **conditional on the same original record**. An
upper certificate for it supplies the error in B6.6. Full core
DLR and the original record marginal remain necessary. A scalar
emission or smooth-source code cannot be differentiated into
this premise without paying the Hessian and norm-conversion costs.

A paid orientation-information budget also gives original strong
projector regularity below order `1/2`, with a logarithmically
weakened endpoint. It does not reach the desired `s>1/2` norm.
The preliminary pointwise delocalization is explicitly credited
as a local consequence of the already proved BA cubic-trace bound,
rather than presented as a new comparison theorem.

### Evidence and publication scope

| New finite evidence | Result and precise scope |
|---|---|
| [source-aggregation-gate.py](../work/source-aggregation-gate.py) / [report](../work/source-aggregation-gate.json) | PASS: 56-site geometry, two endpoint partition sums, mixed-source identities, failed interval tests, four successful rational aggregation duals |
| [cyclic-interface-response.py](../work/cyclic-interface-response.py) / [report](../work/cyclic-interface-response.json) | Exact strict finite ladder violation certified |
| [lee-yang-source-certificate.py](../work/lee-yang-source-certificate.py) / [report](../work/lee-yang-source-certificate.json) | PASS: new source-polynomial/SOS identities, a simpler variance-only base deduction from saved data, and degree-24 sign-gate coefficients/error; no sign-gate LP executed |

Only the new partition questions were computed. New aggregation
dual arithmetic subsequently used saved fractions. No unchanged
checker was rerun. The analytic statements retain their inherited
inputs and author-derivation status.

The bounded scope check at `9d328408` read the relevant new session-2
and session-4 statements. Session 2 now has legitimate multistep
local-reference trajectory control and all-shape fixed-chart
action/kernel results; they do not supply the oppositely
conditioned high-band covariance code. Session 4's two-channel
deletion certificate pays both partition normalizations and
isolates a useful collective transmission-minus-bypass target;
its positive average under the original single-component current
law remains open. These advances and their precise conditions are
credited in the OM and CI publication appendices.

## Previous results: fifth exploration batch

**The full conformal-limit proposition remains open.** This batch
obtains a strict finite Binder certificate in the **original critical
infinite-volume state**, develops a finite-cell method for certifying
common-law scale inequalities, and proves precise limits of several
proposed propagation mechanisms. The positive base certificate is
microscopic; the required all-scale propagation is still missing.

### An original-model critical Binder certificate from physical anchors

[physical-defect-anchors.md](../work/physical-defect-anchors.md),
PA1--PA18, uses the full known Camia--Jiang--Newman coupling
monotonicity of alternating Ursell functions. For a nonnegative
source, a finite free graph gives a lower fourth-defect anchor;
the symmetrized plus/wired ghost graph gives a finite upper anchor
and variance bound. All comparison graphs keep the actual lattice
edges and their original couplings.

Writing `D=-kappa_4(X)` and `V=E X^2`, the general physical bounds
are `D_free<=D_phys<=D_wired` and `V_free<=V_phys<=V_wired`.
The wired defect is the zero-mean defect of the symmetrized plus
law, not the centered cumulant of the plus law. A finite variance
enclosure `[L,U]` and defect enclosure `[d_-,d_+]` therefore supply
the target-valid affine replica rows

\[
 d_-\le3E_\Pi X_1^2X_2^2-E_\Pi X^4\le d_+.
 \tag{B5.1}
\]

Together with the physical variance square envelopes, these give
every feasible strengthened replica Binder the lower bound
`d_-/U^2`. Arbitrary mixed-DLR boundary mixtures need not obey
these additional physical rows.

For the actual source `X=sum_(x in {0,1}^3) sigma_x`, the complete
nearest-neighbor collar has 32 sites and 60 internal bonds. Its six
outer square faces can be integrated exactly conditional on the
eight core spins. A short self-avoiding-walk count gives the useful
rational lower critical endpoint: after an incoming edge, only
121 of 125 three-step nonbacktracking continuations avoid a square
return, and `121(101/500)^3<1`. With the inherited Watson upper
bound, the certified interval is
`101/500<=tanh(beta_c)<1/4`.

Separate monotone endpoint calculations give

| Physical quantity | Certified finite bound; decimals for display |
|---|---:|
| `V_phys` | In `[17.1870403927...,48.2143383546...]` |
| `D_phys` | At least `237.841675525...` |
| `B_phys=D_phys/V_phys^2` | Greater than `51/500=0.102>1/10` |

The saved rational arithmetic proves these bounds without assuming
monotonicity of a Binder ratio or substituting a fitted critical
temperature. This is a concrete finite base in the prescribed
model. It is not a lower bound for all dilations of the eight-spin
source.

For a nested free comparison with the same source, PA7--PA9 also
give the useful multiplicative lower transfer

\[
 B_1\ge B_0(V_0/V_1)^2,
 \qquad 0\le D_1-D_0\le3(V_1^2-V_0^2).
 \tag{B5.2}
\]

A small finite lower certificate therefore need not dominate an
additive volume error. Retaining a positive variance fraction is
still necessary for this comparison to preserve its amplitude.

### A finite-cell replica certificate for a common-law scale gate

[replica-scale-gate.md](../work/replica-scale-gate.md), SG3--SG23,
uses the moment-degree-three polynomial

\[
 J_\alpha=\alpha M_1V_2^2-M_2V_1^2,
 \qquad M_i=E X_i^4.
 \tag{B5.3}
\]

Its sign is unchanged by separate known rescalings of the sources.
At the physical product state, `J_alpha>=0` is exactly
`3-B_2<=alpha(3-B_1)`. Three replicas suffice. Exact affine Taylor
envelopes on moment cells and a disjunctive probability-table lift
give explicit finite errors. Refining the cells converges to the
specified finite nonlinear moment-program optimum at fixed replica
degree; the spatial and cell dimensions can still be expensive.
The lower bound is proved on each branch and survives mixing.
The mixture is never identified with the product of its averaged
marginal.

The implemented original-model example takes
`X_1=sigma_0+sigma_e1` and
`X_2=sigma_0+sigma_e1+sigma_e2`. The physical constraints
`r=G_0e1=G_0e2>=t>=1/5` and `s=G_e1e2>=r^2` suffice for

\[
 \boxed{(6/5)M_1V_2^2-M_2V_1^2\ge1.}
 \tag{B5.4}
\]

The rational proof has 13 covering cells, depth at most four,
and 26 nonnegative dual coefficients; five cells use lifted GKS.
It covers the unknown physical correlation range and requires
neither a fixed marginal nor a floating-point LP residual.

For a prescribed growing source sequence, successful gates would
give `B_n>=3-(3-B_0) product_(j<n) alpha_j`. A sequence starting
with the eight-spin base above would need, for example, a product
bounded strictly below `500/483` to retain a positive floor by
this formula. The microscopic pair/three-spin factor `6/5` is
not such a propagation theorem, and it is not a gate starting at
that eight-spin source. The finite-cell method pays relaxation
error; informative physical scale inequalities remain to be found.

### Exact bridge gains, and a quantified variance-loss obstruction

[nonlinear-scale-transfer.md](../work/nonlinear-scale-transfer.md),
NG4--NG20, gives exact gluing formulas for two independent
interacting ferromagnetic blocks joined by one physical bond.
If its variance gain is `Delta V`, its fourth-defect gain is at
least `3(Delta V)^2`, with additional positive port-response terms
kept exactly. The finite-time variance-response recursion evaluates
the components at the smaller normalized clocks
`T sqrt(V_component/V_glued)` and includes an explicit positive
interface term. This is a constructive finite-scale identity;
arbitrary boundary ports are not identified with source averages.

The same note pays the cost of a broader possible implementation.
Partition the original cubic lattice into side-`L` cubes, keep
their internal couplings, and allow at most `m` actual bonds at
each interface of an acyclic quotient graph. For the original
variance-one diffuse source,

\[
 \operatorname{Var}_{\rm pruned}X_R
 \le C_f e^{12m\beta_c}\frac{\chi_{2L}}{\chi_R}
 \le C_f e^{12m\beta_c}\frac{L^2}{R}.
 \tag{B5.5}
\]

Thus fixed `m` and `L=o(sqrt R)` discard essentially all original
variance. Even multiple bonds per interface do not fix this in
the stated range. With `L=R^a`, `a<1/2`, retaining a positive
variance fraction requires at least
`m>=(1-2a) log R/(12 beta_c)-O(1)` by this bound.
This is a necessary condition, not a sufficient construction.
Quotient cycles, sufficiently growing interfaces, and larger or
different blocks remain unexcluded.

NG38--NG46 separately quantify pin-flow dilution. For `q` independent
variance-one copies, the normalized Binder is divided by `q` and
the entire nonlinear response clock is stretched by `sqrt(q)`.
The complete nonlinear pin budget stays unchanged, but any
`C W_q` ordinary iid visits capture at most `4C/sqrt(q)` in
expectation. Large cubic tori at the actual critical coupling
realize this with locally critical six-neighbor laws, vanishing
regression, and the same positive six-neighbor `Q/B` ratio.
These disconnected finite models are not counterexamples to the
original connected lattice. They show that local retention and
the current scalar pin-flow inputs alone do not force a fixed-time
or short-prefix response floor.

### The actual cubic shell tilt class still permits rough strong modes

[response-core-tilt-obstruction.md](../work/response-core-tilt-obstruction.md),
CT16--CT27, constructs a full-spin reweighting using actual
core-boundary pin events with total rare-branch weight `k/n`.
It preserves the original exterior marginal and shell conditional
kernel, and its normalized conditional covariance obeys a uniform
scalar bound `C_G^nu<=C_* I`. Nevertheless a deterministic
microscopic polynomial-frame-neutral probe has a positive
conditional variance at every exterior record. Its weighted
spectral moment grows at least as `n^(2s)`, and its weighted
strong-projector norm grows at least as `n^s`.

The true radius-`O(log n)` local nonlinear core predictors inherit
the obstruction through SH15's `4/n` covariance error. The new
law has conditional and full relative entropy `Theta(n)`, with
both bounds explicitly paid by the actual pin probabilities.
The unchanged critical law instead gives an exponentially small
record tail for each such **fixed** microscopic probe. The latter
does not pay selection among unrestricted record-dependent
directions.

This is an actual cubic-kernel obstruction to a claim uniform over
all nonlinear core reweightings; it is not a counterexample for
the original core marginal. Complete original core DLR equations
exclude the construction. Local predictor formulas and a scalar
covariance bound do not replace those physical-law constraints.

### The credited FK transport and its finite-certificate extensions

[free-volume-source-coupling.md](../work/free-volume-source-coupling.md)
adopts session 1's source-weighted FK color martingale, DT2--DT7,
also used by session 3's MT20--MT29. Its scalar construction and
simultaneous signed-source bound are credited to that prior work.
The present Hilbert reformulation gives one coupling with

\[
 E\|\Phi_1-\Phi_0\|^2\le V_1(w)-V_0(w)
 \quad\text{when }\|F_x\|\le w_x.
 \tag{B5.6}
\]

The joint envelope is essential; separate coordinate bounds can
still cost a dimension factor. The note adds ordered-coupling
scope, fourth-order increment bounds from PA7, bounded-source
experiment comparisons, and a finite target-valid partition
coupling relaxation. These decoders change microscopic records;
they do not compare posteriors while fixing the original overlap
or exterior observation. An actual variance-gap estimate remains
the physical input.

### New finite evidence

| New certificate | Saved evidence | Exact scope |
|---|---|---|
| [physical-anchor-certificate.py](../work/physical-anchor-certificate.py) | [Rational report](../work/physical-anchor-certificate.json) | New short-walk count and critical lower-endpoint margin; actual 32-site graph and partition ratios; strict original-model eight-spin Binder acceptance |
| [replica-scale-gate.py](../work/replica-scale-gate.py) | [Cover and duals](../work/replica-scale-gate.json) | Exact three-spin source identities, 13-cell coverage, affine remainders, and nonnegative dual identities for B5.4 |

Both new certificates passed. The physical-anchor calculation was
refined after its first endpoint missed the chosen `1/10`
acceptance margin; that history is recorded in PA. No preceding
batch's checker was rerun. The bridge and core-tilt results are
analytic derivations with their scopes and source attribution
recorded separately. None of the certificates proves the missing
macroscopic scale gate or the full original proposition.

### Publication-scope synchronization

The bounded synchronization at `2b4400e` read the directly relevant
new statements and latest status sections from sessions 1, 2, 4, 5,
and 8. Their useful interfaces and exact hypotheses are recorded in
the publication appendices of SG, NG, and CT. Session 1's
graph-general overlap insertion bound still needs its integrated
critical source budget. Session 4's quenched interaction-cut pressure
isolates the connected fixed-time response whose positive lower
floor is missing. Sessions 2 and 5 retain the strong critical prior
when paying local action or source-reconstruction errors. Session 8's
changing-law projection transfer requires its specified small
conditional-law defect; its complete-source certificate still needs
the predictor defect to vanish. None supplies the growing-source
variance capture, summable scale loss, fixed-time nonlinear response
floor, or original-core strong-mode estimate left open here. No
previous proof or certificate was retested during this scope check.

## Previous results: fourth exploration batch

**The original full conformal-limit proposition remains open.**
The strongest new result is on the actual critical cubic model:
an explicit combination of its six-neighbor nonlinear heat-bath
channels retains a fixed positive fraction of the complete fourth
defect for the original fixed diffuse sources. The other routes
sharpen the finite replica hierarchy and reduce the actual boundary
spectral target to local nonlinear core observables. None proves
that the retained deficit has a positive absolute macroscopic limit.

### Actual six-neighbor nonlinear response retention

[six-neighbor-appell.md](../work/six-neighbor-appell.md), SN17--SN54,
keeps all six actual neighbors. Its heat bath has degrees one, three
and five. Rewriting in the actual-law Appell basis gives positive
linear coefficients, negative cubic coefficients and a positive
quintic coefficient. The signs hold on `0<tanh(beta)<=1/4`; the
rigorous critical inclusion is inherited from session 1's exact
Watson-integral certificate, rather than a fitted temperature.

The new mixed-sixth-cumulant bound is
`u_6(A,X,X)<=(7/3) S(A;X,X)<=28 max_r c_r(X)^2` for four local
occurrences and a nonnegative source. Combining it with the
eight-cumulant sign gives the one-sided fifth-by-third estimate

\[
 E[V_TW_X]\le42\sum_{Q\subset T,\ |Q|=3}
 G_{T\setminus Q}\prod_{r\in Q}c_r(X)
 \le420\max_{r\in T}c_r(X)^3.
 \tag{B4.1}
\]

Here `V_T` is the fifth Appell polynomial, including the fourth-
cumulant correction. No sign of this cross expectation is assumed.
Together with the preceding cubic estimate, B4.1 pays **both**
adverse channels of the actual site map by `C_beta R(w)=o(D(w))`.
The source removes the eliminated root only; its neighbors and
repeated source occurrences remain allowed.

Let `b_1` be the common linear coefficient and `lambda=6b_1`.
Inherited one-leg transport and pinned GHS give the strict bound
`0<lambda<1`. With `m_i=tanh(beta_c sum_(s~i) sigma_s)`, define

\[
 \mathcal Q_R=-\sum_iw_i
 E\!\left[\left(m_i-b_1\sum_{s\sim i}\sigma_s\right)
                   W_{X_R-w_i\sigma_i}\right].
 \tag{B4.2}
\]

For the original nonzero nonnegative compact smooth profile with
actual variance normalization, the note proves

\[
 \boxed{\mathcal Q_R/\mathsf D_R\longrightarrow1-\lambda>0,
 \qquad \mathsf D_R=-\kappa_4(X_R).}
 \tag{B4.3}
\]

The favorable channel sum has the same ratio; the adverse sum is
`o(D_R)`. The proof uses the discrete Laplacian of the diffuse
source: cubic symmetry cancels the first derivative, leaving an
`O(R^(-2))` linear-transport error. Root contacts cost `O(R^(-3))`.
The credited session-3 lower bound `D_R>=c chi_R/(R^3 eta_R^2)`
with `chi_R>=cR` and `eta_R->0` makes these errors relative.

The complete signed `Q` has a **three-replica affine lift** despite
using ordinary moments through order eight. Certifying individual
quintic channels uses up to four replicas. The positive-part budgets
and the ratio `Q/D` are not themselves affine observables.
The remaining task is an absolute or cross-scale lower bound on `Q`;
B4.3 allows `D_R` and `Q_R` to tend to zero together.
The parallel session-8 observable quotient further clarifies why:
SN57--SN58 identify the summed nonlinear density, up to vanishing
heat-bath and discrete-Laplacian terms, with `(1-lambda)X_R`.
Microscopic Appell degree alone therefore does not identify a
separate non-Gaussian macroscopic field.

### Linear collar stability and a physical factorization repair

[collar-moment-stability.md](../work/collar-moment-stability.md),
CM3--CM18, removes the previous logarithm for every fixed-degree
source polynomial over the **whole** full mixed-DLR relaxation:

\[
 \operatorname{diam}(\text{degree-}p\text{ normalized source moments})
 \le C_{p,k}u(1+u^2)^{(p-1)/2},\qquad
 u=E_+[X]/\sqrt{\operatorname{Var}_{\rm free}(X)}.
 \tag{B4.4}
\]

The new ingredient is the classical Gaussian pairing inequality
with a distinguished plus ghost, which keeps a factor `u` in every
odd plus moment. Monotone odd polynomial envelopes then replace
tail clipping. Fixed signed and mixed probes follow by polarization,
with their positive-envelope normalization and constants retained.
The exact finite Binder rule improves to
`m^2<=v_0/1600^2` and `B_free>=1/8`, which imply every feasible
replica Binder exceeds `1/10`. The growing critical collar premise
still has to be supplied.

[replica-factorization.md](../work/replica-factorization.md)
separates the dependence error from the error in the one-copy
marginal. Full mixed DLR alone gives quadratic factorization bounds
in the oscillations of the boundary-conditioned moments. In
particular, without any extension in the number of replicas,

\[
 |E Y_1^2Y_2^2-(EY^2)^2|\le4u^2(1+u^2)
 \tag{B4.5}
\]

when the copies have the same marginal.

There is also a more useful **additional physical LP restriction**.
CW7 encloses the actual normalized free-state variance in
`[1,1+zeta]` for any certified `zeta>=u^2`. Write
`a=EY^2`, `d=EY_1^2Y_2^2`. Besides that mean interval and the
target-valid floor `d>=1`, impose the two known-coefficient affine rows

\[
 (2+\zeta)a-(1+\zeta/2)^2\le d
 \le(2+\zeta)a-(1+\zeta).
 \tag{B4.6}
\]

They are valid for the actual product target and force
`|d-a^2|<=zeta^2/4` throughout the strengthened relaxation.
Together with the lifted Lebowitz row they bound the replica-versus-
own-marginal Binder discrepancy by `3 zeta^2/4`, quartic in `u`
when `zeta=u^2`. These rows use a certified physical enclosure;
they are not automatic properties of arbitrary boundary mixtures.

### What arbitrarily many replicas still cannot select

[replica-extendibility.md](../work/replica-extendibility.md)
constructs the Gibbs-preserving finite empirical completion of an
exchangeable `N`-replica law. Its `k`-copy TV error is at most
`1-(N)_k/N^k`. Explicit localized positivity and moment-interval
rows bound the directing law's violations or variance. Increasing
`N` alone leaves a mixture of products, not one physical product.

A new exact witness uses two genuine induced cubic-lattice volumes:
the 25-site radius-two `ell^1` ball and that ball plus eight cube
corners. All seven central-star sites have their six actual neighbors,
so the missing leaf equations of the preceding toy are now present.
Mixing the two finite-free product laws gives extensions for every
`N` and satisfies complete mixed DLR on those seven sites. The
single-edge correlations differ strictly at every positive finite
coupling, including the exact critical coupling; a positive shared-
boundary factorization defect therefore persists. Rational values
at `t=1/5` provide a separate exact finite numerical certificate.

The witness also obeys full joint GKS1/GKS2, but violates genuine
joint one-pin GHS and MTP2. A nonlinear inequality on the joint
law must not be confused with an affine replica lift of a one-copy
inequality. The latter and its nonnegative localizers do not remove
this shared-volume mixture. Physical interval anchors supply
information that generic replica exchangeability cannot replace.

### The actual boundary spectrum through local nonlinear core coordinates

[response-spectral-shell.md](../work/response-spectral-shell.md),
SH7--SH18, applies the inherited conditional-film mechanism to the
actual cube's outer vertex shell, whose hidden degree is at most
four. For its normalized boundary vector `Z`, condition on the
same original exterior record `G`, and let `M_G=E[Z|core,G]`.
The exact decomposition is

\[
 C_G=\operatorname{Cov}_{\rho_G}(M_G)+R_G,
 \qquad 0\preceq R_G\prec I/n,
 \tag{B4.7}
\]

with the **true** core marginal `rho_G` retained. Whole Euclidean
source log-MGFs differ by at most `||a||^2/(2n)`. Local shell-patch
predictors at the explicit radius
`1+ceil(log(4n^2)/log(4/3))` approximate the full covariance within
`4/n` in operator norm. Both conclusions survive arbitrary nonlinear
core/exterior reweightings that leave the shell conditional kernel
unchanged.

At a fixed threshold gap `tau>g>0`, this transfers the weighted
strong-projector target with error
`(4 sqrt(2)/g)n^(s-1)`, which vanishes for `1/2<s<1`.
The core predictors are local and nonlinear; their number, table
complexity and strong covariance remain to be controlled. No bound
on their source norm is assumed or proved by this comparison alone.

The original-kernel heat-bath specialization gives local predictors
with `O(log n/n)` spectral error at logarithmic time. The general
Dirichlet and finite-propagation mechanisms are also developed in
session 8's [heatbath-observable-quotient.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/heatbath-observable-quotient.md),
HO26--HO28 and HO34--HO35, and are explicitly credited there in
the new note. Its HO29--HO33 additionally supplies the complete
source log-MGF and directed-KL estimate, specialized as SH26--SH27
with its actual likelihood factor retained. On fixed Euclidean
source balls the error is `O(t/n)` under the original conditional
pair kernel. The same Dirichlet estimate shows that strong modes
retain all but that small fraction of their variance; no contraction
of those modes follows. Literal inward shell integration creates
multispin terms and does not automatically preserve the pair-kernel
hypothesis.

A bounded publication-time reading of sessions 1, 4, 5 and 8 found
no missing amplitude estimate to import. In particular, session 4's
[ordinary-boundary-variance.md](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/ordinary-boundary-variance.md)
proves a genuine variance loss on a positive density of geometric
radii, but its realized normalized source times diverge and the
loss remains compatible with Gaussian regression. It does not
bound the collar mean `u` or establish an absolute lower bound for
`Q`. Its [pin-component-feedback.md](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/pin-component-feedback.md)
isolates complement pin-likelihood feedback as a possible fixed-time
mechanism without proving an order-one response. The other source
interfaces and their limitations are recorded in the spectral note.

### New finite evidence and continuation gate

Three new exact calculations passed once:

| New calculation | Saved evidence | Certified scope |
|---|---|---|
| [Collar moment certificate](../work/collar-moment-certificate.py) | [Exact output](../work/collar-moment-certificate.json) | Rational Binder acceptance margins and polynomial envelope/polarization identities |
| [Six-neighbor Appell certificate](../work/six-neighbor-appell.py) | [Exact output](../work/six-neighbor-appell.json) | All 64 Walsh configurations, coefficient signs, mixed-cumulant identities and 106 fifth-by-third cross partitions |
| [Physical replica certificate](../work/replica-extendibility-certificate.py) | [Exact output](../work/replica-extendibility-certificate.json) | The actual 25/33-site cubic graphs, exact finite marginals and factorization defects, and the quadratic collar arithmetic |

Their analytic premises and asymptotic source estimates are stated separately.
No old checker was rerun, and no enlarged critical-scale LP solve
or independent mathematical review is claimed.

The next target is now a concrete retained nonlinear observable or
the covariance of concrete local core predictors under the actual
record law. The critical missing input is a bound that propagates
a nonzero normalized amplitude across source scales. Further local
constant improvements or additional unanchored replicas do not
supply that input.

## Previous results: third exploration batch

**The complete non-Gaussian conformal-limit proposition remains open.**
This continuation executes the finite replica experiment, sharpens its
source-level boundary control, gives a paid sign bound for the first
nonlinear terminal correction, and specifies a conditional spectral
observable for a genuine scale step. None of the finite benchmark laws
is identified with the actual critical cubic marginal.

### An executed replica LP with exact primal and dual certificates

[replica-star-gap.md](../work/replica-star-gap.md) implements the
56-mass representation proposed in the preceding batch. The main
experiment fixes the **whole** one-copy marginal to a specified
seven-spin ferromagnet at `t=1/5` and leaf coupling
`tanh(lambda)=6/77`. Thus ordinary one-copy positivity is present;
the remaining freedom is dependence between replica shell records.

| Constraint system | Certified minimum of the lifted type-A response |
|---|---:|
| Whole marginal fixed; 171 base rows | `0` |
| Same marginal; 2,412 rows with added global GKS1 and localized GKS2 | In `[9/10000,1/1000)` |
| Independent product of that marginal | Greater than `7/500` |
| Strengthened system with only the mean `r=3/10` fixed | `0` |

The lower certificate uses 35 rational inequality multipliers and
has strictly positive coordinate residuals. Exact feasible laws give
both zero optima and the strengthened upper bound. The latter remains
more than `13/1000` below the independent-product response, so the
new cuts improve the relaxation without pretending to enforce
factorization. A simple omitted global GKS1 row is negative at the
base witness, and an elementary cross-copy MTP2 determinant is
explicitly negative.

The note proves that **strict positivity, independent whole-copy
flips, and full global MTP2 imply replica independence**. Full MTP2
is nonlinear and is not the same as the imposed linear GKS cuts.
When the one-copy marginal is known, three known-coefficient linear
factorization rows already restore the exact objective, and full
conditional-marginal rows restore the entire product. The unknown
physical marginal does not provide those coefficients for free.
The benchmark has only central mixed DLR and is at one rational
parameter; no critical-parameter interval is certified by this solve.

### A source-weighted collar bound for the entire relaxation

[replica-collar-width.md](../work/replica-collar-width.md) treats the
source before expanding it into individual spin monomials. For
`X=sum w_x sigma_x`, `w>=0`, use the finite interior free variance
`v_0` and actual plus-boundary mean `m`, and set `u=m/sqrt(v_0)`.
Complete mixed DLR, monotone coupling, and the published DSS
concentration inequality give, at fixed degree `p`,

\[
 \operatorname{diam}(\text{normalized source moments})
 \le C_{p,k}u[1+\log(1/u)]^{(p-1)/2}.
 \tag{B3.1}
\]

This controls arbitrary correlated boundary tuples in the LP,
without the earlier fourth power of total source weight. It also
gives `v_0<=v_infty<=v_0+m^2`, a useful denominator floor for the
linear-fractional Binder objective, fixed mixed-source versions,
and a signed-probe version with its envelope normalization retained.

One explicit rational rule is: if `m^2<=2^(-40)v_0` and the finite-
free Binder is at least `1/8`, then **every** feasible replica Binder
ratio, including the actual-state ratio, exceeds `1/10`. The
acceptance constants are checked exactly. The critical collar
condition itself has not been certified at growing source scales.

This differs from session 3's already proved `O(R/L)` actual
free-box Binder comparison: that current theorem is sharper for
its actual free-state experiment, whereas B3.1 controls the whole
mixed-DLR relaxation. The central-only seven-site LP cannot use
this collar theorem for leaf-supported sources; all source sites
must be interior with their full mixed equations.

### The nonlinear terminal correction has a paid negative part

[cubic-terminal-sign.md](../work/cubic-terminal-sign.md) proves for
the cubic Wick expressions `W_A,W_B` that, with repeated marks allowed,

\[
 E[W_AW_B]\ge
 -\sum_{\pi\in S_3}\prod_{r=1}^3G_{a_r,b_{\pi(r)}}.
 \tag{B3.2}
\]

An explicit coefficient identity combines the classical Ellis--Monroe
four-replica sign and the established nonnegative sixth Ursell
function. The resulting six directional rows, and the compact bound
B3.2, involve products of at most three original moments and therefore
fit the existing affine three-replica representation. The integer
coefficient identities are saved and checked exactly.

For eligible three-terminal maps with cubic coefficient `d_i<=0`,
the source-contracted error is at most `6|d_i|c_u c_v c_z`. Keeping
all three source legs outside the eliminated component, and assuming
`G_is>=g_*>0`, gives the aggregate bound

\[
 \mathcal E_{\rm cub}(w)
 \le3d_{\max}g_*^{-3}\mathcal R(w).
 \tag{B3.3}
\]

The credited session-3 relative regression theorem pays this error
as `o(D(w))` for its fixed diffuse source families and uniform map
constants. Such maps are not automatically present in the cubic
lattice's six-neighbor elimination. Moreover their positive linear
coefficients obey `B_is<=G_is`, so the bounded-terminal linear
certificate retains the prior attenuation. A collective construction
must retain positive nonlinear information or more terminal data.

Across a genuine separator of one or two spins, the cubic cross has
an exact positive formula in two- and four-point data, including
networks with cycles. Without that hypothesis its unrestricted sign
remains open here. An explicit ferromagnetic bridge family disproves
a universal **two-sided** bound by the same three-pair expression:
the positive cubic channel can be much larger than that expression.

### A finite observable for the missing strong-response directions

[response-spectral-certificates.md](../work/response-spectral-certificates.md)
shows, for `C=H/n`, low projection `P`, and `Q=I-P`,

\[
 0\le\lambda_j(C)-\lambda_j(PCP\oplus0)
 \le\|QCQ\|\le[\operatorname{tr}(QCQ)^r]^{1/r}.
 \tag{B3.4}
\]

A weighted moment `Phi=tr(W_s^2 C^r)` additionally controls the
source norm of every strong spectral direction. It has an exact
`2r`-replica cycle representation **conditional on one common exterior
record**. The note specifies legitimate physical-marginal and mixed
auxiliary DLR equations; conditioning an exterior heat-bath equation
on the auxiliary copies would be invalid.

The proof gives adaptive-resolution information costs, explicit
collar errors, and a linear two-scale target under one common
physical law. For `1/2<s<1`, the fourth weighted spectral moment is
an eight-replica target. A noncubic ferromagnetic star proves that
bounded unweighted spectral moments do not alone bound the strong
direction's source norm. No useful uniform weighted-moment bound
for the original critical cube-interior kernel has yet been obtained.

### Where the next finite-to-infinite step must occur

The useful computation is no longer an unexplained nonlinear objective:
the finite variables, missing factorization information, source collar,
and common-record spectral law are explicit. What remains is a
physical collective propagation estimate or a uniform two-scale dual
bound. The critical parameter, growing support, actual retained law,
and source normalization still have to be paid in that step.

### New finite checks

Three new standard-library exact checks completed successfully:

| Check | Finite content |
|---|---|
| [replica-star-gap.py](../work/replica-star-gap.py) with its [certificate](../work/replica-star-gap.json) | Three rational feasible laws, the positive 35-row dual, factorization repair, and explicit omitted-constraint violations |
| [replica-collar-certificate.py](../work/replica-collar-certificate.py) with its [report](../work/replica-collar-certificate.json) | Rational collar acceptance constants and Binder-ratio margins; the physical collar premise remains an input |
| [cubic-terminal-search.py](../work/cubic-terminal-search.py) with its [evidence](../work/cubic-terminal-evidence.json) | All six directional coefficient vectors, the paid-sign identity, and two exact finite-network illustrations |

These checks verify the declared finite arithmetic, not the analytic
theorems or the unresolved large-scale premises. The spectral note
contains analytic derivations and an explicit graph example, without
claiming an executed eight-replica solve.

The complete entry was reread, GitHub access worked without a cache
reset, and other units were consulted read-only at their current
remote state. Prior exact checkers and unchanged inherited proofs
were not rerun. This is author exploration, without an independent
review or literature-novelty claim.

## Previous results: second exploration batch

**The original full conformal-limit proposition remains unresolved.**
This batch advances the finite-certificate interface and identifies a
concrete loss in raw-spin transport. It does not establish a positive
macroscopic deficit, fixed pure-power normalization, or a full conformal
scaling limit.

### A positive affine certificate over an entire finite family

[bootstrap-field-cuts.md](../work/bootstrap-field-cuts.md) strengthens
the seven-site experiment. Central DLR, one explicitly supported
diagonal reflection row, and plaquette deletion give

\[
 q_p-r^2\ge g(t,r):=
 \max\left\{\frac{r(1+t^2)/t-1}{5},\frac{2t^2}{1+t^4}\right\}-r^2.
 \tag{B2.1}
\]

The selected field-removal constraint is the convex square
`T_A,T_B >= [2t/(1-tr)](q_p-r^2)^2`. A rational parameter split and
one tangent row give an explicit positive LP dual combination:

\[
 T_A,T_B\ge1/846000
 \quad(t\in[1/5,1/4],\ r=3/10).
 \tag{B2.2}
\]

The ordered distinct-leaf budget is at least `1/7050`. Uniformly for
the parameter window `r in [299/1000,301/1000]`, the corresponding
individual bound is `1/21154500`. These bounds hold for every law in
the stated strengthened feasible slices, not just the old witness.
An auxiliary finite ferromagnet proves nonemptiness on a nontrivial
subrectangle. The slices are not asserted to contain the actual
critical nearest-neighbor correlation, and the bounds are not claimed
to be attained minima. A finite tangent mesh has an explicit error
bound, so future refinement has a defined stopping criterion.

### A genuine linear lift for nonlinear moment targets

[replica-bootstrap-lift.md](../work/replica-bootstrap-lift.md) proves
that the apparent degree-four terms in the field-removal polynomial
cancel. Three replicas encode both it and the pinned kernel as linear
expectations. Complete probability positivity and **mixed** DLR tests
give a valid LP outer hierarchy. Finite replica independence is not
assumed: conditional on the entire joint boundary record, the interior
law is exactly a product of finite Gibbs laws, while the boundary
records may remain correlated.

For a local pin kernel, the hierarchy width is at most `56 B_N`; for
the field-removal polynomial it is at most `72 B_N` on the parameter
interval, where `B_N` is the maximum finite plus-boundary magnetization
at its four marked sites. At exact criticality this tends to zero for
fixed marks, using published critical Gibbs uniqueness. No growing-
support rate is obtained. A denominator floor valid throughout the
full mixed-DLR relaxation gives an exact linear-fractional LP for
normalized fourth-deficit and pinned-budget ratios. The sparse
three-copy rows and their algebraic certificates are saved.

### Response-code Hessians and the cost of the retained source space

[response-code-hessian.md](../work/response-code-hessian.md) extracts
a conditional low-mode covariance matrix directly from the response
code's rounded centered second moments. It also controls the covariance
of the actual hard-code posterior: its extra mixing term is the
covariance of conditional means within a code fiber, paid by the
existing mean-rounding radius. This uses total covariance, without
assigning ferromagnetic inequalities to hard code fibers.

The note separates a small covariance-only code for choosing directions
from the larger code needed to approximate the actual mixed posterior.
It also records the precise source-space limitation: curvature recovery
on the retained piecewise-polynomial space is not recovery of arbitrary
microscopic discarded Euclidean modes. Finite source changes, selection
errors, and the distinction between the zero-source chart and a general
full-spin tilt are stated explicitly.

### Inherited transport, a paid pinned comparison, and an anchor ceiling

The first batch's open-status claim for the general one-leg inequality
was stale. The later Phase-1
[exact-singleton-product-transport.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md),
Theorem 1 and Section 7, already proves it, with repeated marks allowed.
That complete source was read; the result is inherited, not claimed
as a discovery of this batch. The older failed switching attempt is
retained and labeled historical in `finite-scale-gates.md`.

[collective-transport.md](../work/collective-transport.md) applies the
theorem successively to all four legs. For any nonnegative row-
subprobability kernel `T`, define

\[
 q_a=\sum_i w_iT_{ia}G_{ia}.
\]

Then, for `D(w)=-kappa_4(X_w)` and the existing decomposition
`D=K+R`,

\[
 D(w)\ge D(q),\qquad v(q)\le v(w),\qquad
 K(w)\ge K(q)+R(q)-R(w).
 \tag{B2.3}
\]

The regression subtraction is explicit. For compact pressure-normalized
sources, this correlation-weighted map to one raw-spin anchor per side-`L`
block gives
`v(q)<=C/L` and consequently `D(q)<=C/L^2`, for `1<=L<=R`.
Thus this valid four-leg transport cannot preserve a nonzero deficit
through growing single-spin-anchor blocks. A collective terminal
observable or an additional interaction contribution is needed.
The map differs from session 8's concurrent cell-mass-preserving anchor
source and does not exclude its proved sampling window; the transport
note records that comparison explicitly.

The concurrent session-3
[pin-evolution.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-evolution.md),
PE12--13, strengthens the bookkeeping for fixed smooth profiles: its
regression-to-deficit ratio tends to zero. Combined with the variance
contraction above, this pays the transported regression uniformly for
targets in the original source support. Retaining a fixed fraction of
the complete deficit would therefore retain the same fraction, up to
relative `o(1)`, in the pinned component. The source theorem is credited;
the missing input is retention of that complete deficit, not a separate
unpaid local pin sign.

The transport note also isolates the exact three-terminal correction
as a cross-correlation of cubic Wick expressions. Its sign is not
assumed. The expansion in replica note RL7a has moment degree at most
three, so the same LP architecture can target this six-point quantity
with an explicit finite-boundary error budget. This connects the
computational construction to a specific term in the retained response.

### New exact checks and continuation

The two new standard-library checkers passed once. Unchanged first-batch
checkers and the inherited Phase-1 checker were not rerun.

| File | Exact finite content |
|---|---|
| [bootstrap-field-cuts.py](../work/bootstrap-field-cuts.py) / [report](../work/bootstrap-field-cuts.json) | The affine dual identities, parameter-cell slacks, supported reflection and leaf geometries, and feasibility-subrectangle constants |
| [replica-bootstrap-lift.py](../work/replica-bootstrap-lift.py) / [report](../work/replica-bootstrap-lift.json) | Degree cancellation, sparse symmetrized rows, 512 formal orbit triples for each lifted identity, and occurrence budgets |

Their scope is finite algebra and the specified certificate inputs.
They do not verify the analytic Ising theorems or a macroscopic limit.
The next work should couple these certified finite rows and decoded
low-mode responses to a genuinely collective scale quantity, retaining
the actual law and paying source-space and regression errors. Merely
improving a local constant or replacing a growing block by one raw spin
does not supply that mechanism.

---

The sections below preserve the first-batch record, with the transport
status corrected during the second batch.

## 1. Overall status

**The original joint proposition remains unresolved.** This batch does
not construct the anomalous exponent, a fixed pure-power normalization,
the full scaling limit, a positive continuum fourth-cumulant budget, or
Möbius covariance. It gives no counterexample to the specified critical
nearest-neighbor model.

The batch supplies finite certificates, a response-information interface,
and a concrete map of the finite-to-scale obstruction:

* An explicit rational stencil and checker implement the existing
  geometric boundary projection. A selector-information inequality
  quantifies the cost of record-adaptive probes and connects to the
  concurrent finite response code. The geometric compression, averaged
  response, and integration-depth results are inherited; the full-law
  entropy extension overlaps the concurrent session-8 derivation.
* Applying GHS after deleting a specified edge incident to a pinned spin
  gives a new usable finite-moment constraint. It proves an explicit
  positive local pinned response and a positive finite-block pinned
  budget. The same mechanism is proved to have a vanishing volume-order
  ceiling at pressure normalization.
* A rational first-support bootstrap witness demonstrates why the listed
  ordinary local constraints permit zero distinct central-pin response.
  The field-removal constraint excludes that witness. Separate analytic
  results show why fixed-support positivity, even when genuine, cannot
  carry the required continuum budget.

The mathematical notes contain complete author derivations at their
stated scopes. Exact finite checkers support the algebra and finite
certificates. No independent mathematical review or formal proof is
claimed; the checkers do not verify the full original proposition.

### Source synchronization and attribution

The parallel units were consulted again at
`05897c0494ea356df13b8359859bce37649d4ac5`. This exposed overlap missed
in the initial roadmap-based reading. Session 2's
[boundary-mode note](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md),
BM3--12, and
[exceptional-response note](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-exceptional-response.md)
were already present, unchanged, at the starting baseline. They prove
the geometric projection, source MGF, averaged response, common stage
budget, and stronger exceptional-response statements. The present
six-face constant is not sharper than their disjoint-prism constant.
Session 8's
[infrared-average-coordinates.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/infrared-average-coordinates.md),
IC3 and IC18--21, also supplies the full-law entropy extension.

Accordingly, Section 3 records an explicit implementation and synthesis,
not a newly discovered geometric or entropy compression theorem. Its
additional selector-information formulation can be combined with
session 2's concurrent
[response code](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-response-code.md)
as described below. Session 3's concurrent
[source-separation.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/source-separation.md)
has stronger spatial separation conclusions for fixed compact diffuse
profiles; the general-source contact and localization bounds here are
credited alongside those results. The field-removal inequality, its
two-point lower certificate for the pinned component, and the exact
first-support witness were not found in the consulted companion notes.
No literature-priority claim is made.

## 2. Deliverables and dependencies

| File | Main result | Logical scope |
|---|---|---|
| [Boundary response under entropy control](../work/entropy-controlled-boundary-stencils.md) | Rational implementation of inherited flow bounds; selector-information criterion and response-code interface | Actual original law and its specified changes of measure; averaged conditional response |
| [Field-removal pin certificate](../work/field-removal-pin-certificate.md) | Exact GHS reweighting inequality and local floor `1/72,900,000` | Original Ising model, `tanh(beta) in [1/5,1/4]` |
| [Full-source field-removal budget](../work/field-removal-source-budget.md) | `K(b 1_B)/v^2 >= 1/(120 |B|)`; explicit lower certificate `E=O(R^-3)` at pressure normalization | Positive finite-block result, with an explicit failure to propagate a nonzero continuum budget |
| [First-support bootstrap obstruction](../work/star_pinned_obstruction.md) | Exact feasible zero-response family on the whole parameter interval | Precisely listed constraints; excludes all-pin and field-removed GHS from its feasibility claim |
| [Four-distinct-site pinned budget](../work/distinct_pin_budget.md) | Repeated indices cost at most `2 epsilon^2 v+6 epsilon v^(3/2)` | Bounded source variance and microscopic weights tending to zero |
| [Finite-scale gates](../work/finite-scale-gates.md) | Critical-tuning obstruction; quantitative spatial localization; exact two-terminal transport | Original-model deductions and explicitly delimited finite-graph statements |

The main adopted inputs are the published FSS Gaussian edge-flow
domination at the exact normalization recorded in session 2, ordinary
GKS/GHS/FKG, the prior rational critical-coupling bracket, and the cited
sharpness theorem. Pressure-normalized consequences additionally use
the session-2 pressure and source envelopes. Their sources and exact
uses are identified in each note. The prior separator integer count and
fixed-record cubic spectral budget were reused at their recorded scopes,
not recomputed or presented as new results.

## 3. A certified boundary implementation and a selector-information cost

The projection and entropy statements below have the ancestry specified
above. Their explicit rational implementation is retained to support
finite certificates; the information formulation is an additional
interface among the consulted notes.

For the cube `I_m={1,...,m-1}^3`, let `B_u=beta_c sigma_{x(u)}` be its
boundary-force coordinates. Partition each of its six faces into tiles
of side at most `ell`, and let `P_ell` project onto tile-constant vectors.
The rank is at most

\[
 6\left\lceil\frac{m-1}{\ell}\right\rceil^2.
\]

For a zero-mean source on a single tile, spreading an explicit planar
flow through `ell` layers has energy at most
`(ell-1)||q||_2^2/2`. Accounting for all six faces and applying original
Gaussian domination gives

\[
 E_\mu e^{tq\cdot B}
 \le\exp\left\{\frac{t^2}{2}s_\ell^2\|q\|_2^2\right\},
 \qquad
 s_\ell^2=3\beta_c(\ell-1)
 \le\frac{1531}{2000}(\ell-1),\quad P_\ell q=0.
 \tag{S10.1}
\]

Let `nu << mu`, `D(nu||mu)<=D`, let `G` be the exterior record, and let
`H_m^nu(G)=Cov_nu(B|G)` be **nu's own** conditional covariance. Then

\[
 \boxed{
 (I-P_\ell)E_\nu H_m^\nu(G)(I-P_\ell)
 \preceq4s_\ell^2\left(D+\tfrac12\log2\right)(I-P_\ell).
 }
 \tag{S10.2}
\]

The same projection works for every law in the stated entropy class.
An explicit integer choice of `ell` makes the right side at most
`epsilon m`, with rank bounded by

\[
 6\left[1+\frac{(1531/500)(D+1)}{\epsilon}\right]^2,
 \tag{S10.3}
\]

independently of `m`. This controls the discarded quadratic block
`Q(E H)Q`. The geometric projection need not commute with `E H`, so
this is not the same norm estimate for the full difference `E H-P(E H)P`.

If a unit discarded probe `Q` is selected using only the exterior
record, with a specified randomized selection kernel, a joint-law
entropy argument gives

\[
 E[Q^\mathsf T H_m^\nu(G)Q]
 \le4s_\ell^2\left[D+I(Q;G)+\tfrac12\log2\right].
 \tag{S10.4}
\]

Finite dictionaries have a `log N` cost; a prescribed finite-dimensional
probe space has an explicit net-size cost. Arbitrary record-adapted
directions are not controlled without paying their information or
complexity. In particular, choosing an exact strong eigenvector for
every record is not a free operation in this estimate.

This also gives a concrete use of the concurrent response code. In its
notation, let `n=m-1=2^N`, let `T` be its local code, and let
`mu_X=e^X mu/mu(e^X)` with `A_X=mu(e^(2X))^(1/2)/mu(e^X)<=A_*`.
BRQ1 and BRQ17--23 give `H_mu_X(T)=n^(o(1))` uniformly in that stated
class. Jensen gives `D(mu_X||mu)<=2 log A_*`. For any unit discarded
probe selected solely from `T`, (S10.4) therefore gives

\[
 E_{\mu_X}[Q^{\mathsf T}H_m^{\mu_X}(G)Q]
 \le4s_\ell^2
 \left[2\log A_*+H_{\mu_X}(T)+\tfrac12\log2\right].
 \tag{S10.4a}
\]

Taking `ell=floor(n^alpha)`, `0<alpha<1`, makes this response divided by
`n` tend to zero. This does not assert that an actual strong eigenvector
is measurable, or accurately approximable, from `T`; proving that link
is the remaining encoder-to-response question.

For deterministic nested integrations inside one cube, conditional
martingale orthogonality makes the sum of all stage covariances equal
to the original conditional covariance. Thus (S10.2) has no depth
factor. At geometric sizes `m_j=m_0 2^j`, tiles of size approximately
`m_j/(j+1)^(2p)`, `p>1`, give summable `L^2` errors for the specified
probes of norm at most `m_j^(-1/2)`, with retained rank at most
`54(j+1)^(4p)`. This is a proved all-scale statement for those linear
errors. It is not a theorem that the full strong retained action
produces errors with the required normalization, cancellation and
entropy budget.

## 4. A positive actual-model certificate obtained by field removal

Use the original zero-field moments and put

\[
 K_i(a,b,c)=-\kappa_3(\sigma_a,\sigma_b,\sigma_c\mid\sigma_i=+),
 \qquad C^i_{ab}=G_{ab}-G_{ia}G_{ib}.
\]

If `a~i`, the plus pin creates field `beta` at `a`. Delete just that
pin edge. All remaining fields are nonnegative, so GHS is still valid.
The exact one-spin density ratio yields

\[
 \boxed{
 K_i(a,b,c)\ge
 \frac{2t}{1-tG_{ia}}C^i_{ab}C^i_{ac},\qquad t=\tanh\beta.
 }
 \tag{S10.5}
\]

The denominator is positive. This is a constraint on finite moments
already present when the four sites lie in the bootstrap support.
It is a polynomial/rational constraint, not automatically an LP row.

For any three distinct neighbors of the pin, one neighbor is
perpendicular to both others. Two induced paths of length two avoid
the pin. On `t in [1/5,1/4]`, conditional-chain regression and FKG give
each required covariance a lower bound `1/5400`, proving

\[
 \boxed{K_i(a,b,c)\ge\frac1{72\,900\,000}.}
 \tag{S10.6}
\]

For a full nonnegative source `X=sum_j w_j sigma_j`, let
`c_i=E(X sigma_i)` and `v=E X^2`. The stronger source-level form is

\[
 \mathcal K(w)\ge\mathcal E(w):=
 \sum_{i\sim a\ {\rm directed}}
 \frac{2t}{1-tG_{ia}}w_iw_a(c_a-G_{ia}c_i)^2.
 \tag{S10.7}
\]

For every box source `w=b 1_{B_R}`, `R>=1`, this gives

\[
 \boxed{\mathcal K(w)/v^2\ge1/(120|B_R|).}
 \tag{S10.8}
\]

The right side concerns the genuine pinned nonlinear budget, beyond
the separate one-spin regression term in the fourth-cumulant identity.
It depends on no unknown infinite-volume denominator. Nevertheless,

\[
 \mathcal E(w)\le4\|w\|_\infty c_{\max}v,
 \qquad
 \mathcal E(w_R)=O(R^{-3})
 \tag{S10.9}
\]

at the stated pressure normalization. The upper bound is on the
explicit lower certificate `E`, not on `K` itself. This identifies the
precise limit of this local field-removal mechanism, even when its
other two source legs range over the whole macroscopic block.

## 5. What the finite LP experiment proves

The support is the seven-site star. There are 128 probabilities, reduced
to six neighbor-orbit masses by central Gibbs equations and symmetry.
An explicit rational family, with construction parameter
`m_{0,e1}=3/10`, has zero central-pin third cumulants for every triple
of distinct leaves throughout `t in [1/5,1/4]`.

The checker certifies 9,421 inequalities on that entire interval:
probability positivity, GKS1/GKS2, full MTP2, the supported reflection
matrices, star and plaquette deletion bounds, and **central-pin** GHS.
There are 87 distinct rational functions after reduction; their
Bernstein coefficients certify the interval with no subdivision.
The zero optimum is a primal witness, not a floating-point solver
conclusion. The discovery LP is saved separately from the exact checker.

Two limits are explicit. GHS after a leaf pin fails at the lower endpoint;
the exact negative rational value is in the note and report. Moreover,
the center-pinned off-diagonal covariance of the family is strictly
positive on the whole interval, so (S10.5) excludes the family throughout.
Thus the calculation identifies an additional physical constraint at
the same support, rather than proving that a larger support is always
necessary. It does not claim feasibility for every valid Ising
inequality or for an infinite Gibbs extension.

## 6. Why a separate propagation theorem is still necessary

### Finite strict inequalities do not select criticality

Every finite free-state marginal is left-continuous in beta. Hence a
finite collection of continuous strict inequalities holding at `beta_c`
also holds at some nearby subcritical parameters. At every fixed
subcritical beta, finite susceptibility gives

\[
 \operatorname{Var}\left(ca^{3-\Delta}\sum_x\sigma_x f(ax)\right)
 =O(a^{3-2\Delta})\longrightarrow0\qquad(\Delta<3/2).
\]

An anomalous noncollapse induction must therefore use exact criticality
or another premise excluding those subcritical laws. This does not
prohibit an open finite-window criterion for bounded boundary ratio
`u_R`; a separate critical pressure theorem could be applied afterward.

### The surviving pin budget must escape microscopic neighborhoods

For nonnegative weights and bounded `v`, repeated indices contribute at
most `2 epsilon^2 v+6 epsilon v^(3/2)`, where `epsilon=||w||_infinity`.
The limiting fourth-cumulant budget is consequently carried by four
distinct sites under the existing moment and normalization hypotheses.
For fixed compact diffuse profiles, concurrent session-3 SS15--SS23
removes every near pair and is geometrically stronger. The estimate
here is a direct arbitrary-source inequality without that profile
assumption.

More strongly, if `K_{<=L}` contains only triples within distance `L`
of their pin, then

\[
 \boxed{
 K_{\le L}(w)\le2v\sup_i\operatorname{Var}
 \left(\sum_{j\in B_L(i)}w_j\sigma_j\right)
 \le C v b^2(L+1)^5.
 }
 \tag{S10.10}
\]

At pressure normalization this vanishes for every
`L=o(R^(9/10))`. For a supplied pure power
`b_R=cR^{-(3-Delta)}`, it vanishes when
`L=o(R^((6-2Delta)/5))`, assuming bounded source variance. These are
necessary spatial-support gates under the stated upper inputs, not new
critical exponents or proofs that a nonzero budget exists.

The exact four-point defect does transport by nonnegative linear
weights through any source-avoiding component with one or two boundary
terminals, even if that component has cycles. At three terminals, odd
cubic boundary terms enter. The general one-leg comparison remains
outside that elementary conditional-mean argument. **Continuation
correction:** Phase-1 unit 3.3.3's `exact-singleton-product-transport.md`
already proves the general comparison. Its theorem is now adopted in
[collective-transport.md](../work/collective-transport.md); the earlier
failed switching attempt is preserved as history, not an open sign
problem.

## 7. Certificate record and reproduction

All three exact checkers use Python's standard library only. Their
scope is finite algebra and the listed certificates, not an independent
validation of the analytic Ising inputs.

| Checker | Result | Exact finite content |
|---|---|---|
| [boundary-stencil-certificate.py](../work/boundary-stencil-certificate.py) / [report](../work/boundary-stencil-certificate.json) | PASS | Seven flow layouts; divergence on full zero-sum bases; rational PSD Gram bounds; scalar constants; two-spin Loewner counterexample |
| [field-removal-pin-certificate.py](../work/field-removal-pin-certificate.py) / [report](../work/field-removal-pin-certificate.json) | PASS | Universal cleared one-spin-tilt polynomial identity; parameter constants; all 20 neighbor triples and 40 two-edge paths |
| [star_pinned_certificate.py](../work/star_pinned_certificate.py) / [report](../work/star_pinned_certificate.json) | PASS | 9,421 listed inequalities on the continuous parameter interval; exact zero objective and omitted-constraint diagnosis |

From the unit directory, the exact checkers can be reproduced with:

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/boundary-stencil-certificate.py
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/field-removal-pin-certificate.py
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/star_pinned_certificate.py
```

The optional [discovery LP](../work/star_pinned_lp.py) requires SciPy;
its floating-point output is explicitly exploratory and is not an input
to the exact claims.

## 8. Continuation priorities (updated after the eighth batch)

1. **Preserve a threshold on the actual growing rectangle sequence.**
   DG now pays `G_(1/5,1)>s^2/20` on the homogeneous free 32-spin
   prism throughout the full critical enclosure, and AT strengthens
   the original bases to `B_32>0.246`, `B_64>0.123`. The immediate
   physical target is the explicit wired/free variance capture in
   AT19, or a growing family of gates with that capture. Retain
   child slack: the stricter `T_(1/5)` fails at the enclosure's lower
   endpoint. AT16--AT18 allow bounded signed-gate errors when the
   multiplier stays below four. Neither this stable recursion nor
   the finite certificate supplies its own all-scale estimates.
   SA20 still rules out using scalar anchors alone for that purpose.
2. **Lower-bound the normalized collective cut return in its own law.**
   RC21--RC26 now give positive many-bond and source-free relay
   certificates with a paid polynomial partition cost. The next
   target is a geometric lower bound on `E_Q gamma_C/K_H`, or a
   fixed positive loss-selected probability in RC28. RC10 proves
   an original full-response range of order `B_R^2` to `B_R^(3/2)`;
   it does not reverse `gamma_C<=I_C` or pay an order-`B_R` lower
   bound. RC29--RC30 exclude bounded interfaces as the source of
   that missing amplitude. The signed four-replica cut RC15 is
   available without discarding the earlier negative channel.
   Session 4's variance-contact bounds still need their actual
   contact retention and repeated-contact control, and cannot
   replace the relay's nonlinear response factor.
3. **Connect the original smooth Hessian chart to strong modes.**
   OL20 now encodes the complete unsymmetrized original conditional
   Hessian profile in a weighted trace norm at information `o(n)`.
   The remaining conversion is the explicit `n^(2s)` factor in
   OL37, or a different argument paying OM22/SP34. The exact
   one-pin identity OL30 suggests encoding normalized mean
   differences directly. Do not assume that the full raw mean
   vector is a cheap intermediate record: OL36 proves its actual
   `Omega(n^2)` information cost. That result is not a Hessian
   obstruction, and the earlier random-edge comparison remains
   outside the original cubic DLR model.
4. **Choose new finite calculations to pay a physical gap.**
   Reuse DG's saved polynomials and AT's exact acceptance margins;
   do not rerun unchanged computations. A larger rectangle,
   an explicit variance upper bound, or a certified moment cell
   for RC22 would add missing physical input. The LS positive-gap
   diagnostics remain available when source-sign tests stall,
   but their variance, coupling, boundary and spatial errors must
   be paid. Further frequency sweeps alone do not remove the
   connected-path obstruction or an all-scale normalization gap.

Resume by rereading `ENTRY.md` in full and this status file. Consult
other units at their current remote state as needed; their results may
have advanced since the read baseline above.


