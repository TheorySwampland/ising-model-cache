# Conditional insertion polymers with a controlled exact-model remainder

Date: 2026-10-29 (UTC). Continuation from main
`82d9df67e7ada7d8c56190158f78e12aea6f51d0`; the complete unit ENTRY
was read again. The preceding published unit batch is `84df59b`.
These are author derivations, without independent review or a
solution of the original conformal-limit problem.

## 1. Result and its finite-window scope

The local posterior chart gives uniform conditional joint rarity
of the original response bad flags on each retained-good region.
Rarity alone does not supply a connected logarithmic expansion.
The additional ingredient here is the massive separator's relative
factorization estimate, including its bound for one core against
the union of arbitrarily many other separated cores.

For nonnegative bounded insertions supported on bad flags, this
note constructs three objects:

1. an exact interacting insertion-polymer representation of the
   actual conditional partition function;
2. a local hard-core reference whose complete connected logarithm
   has an absolutely convergent expansion and an explicit local
   interaction norm;
3. a quantitative comparison of the normalized reference and exact
   model, first using the same exact coupled separator decoder,
   then replacing it in a finite requested window by local raw-core
   sampling and the finite-patch sequential decoder.

The reference error is exponentially small in the microscopic
cell size, times the expected inserted volume. Its probability,
entropy, and pressure estimates are uniform over every original
interior record. They also hold after averaging the true strong
interior law with any common integrable retained-spin weight.
For a specified finite output window, Section 12 replaces the
exact separator decoder by finite normalized local kernels and
adds an explicit squared-error budget.

The polymers below are the connected components of an auxiliary
**insertion set**. They are not maximal components of the actual
bad set. No unseen good halo is imposed, and no growing-component
buffering or merging algorithm is used. The connected expansion
is exact for the local reference. The original model retains an
explicit real-positive finite-window remainder; no complex
analyticity theorem for that remainder is asserted.

## 2. Conditional object, fixed flags, and constants

Use the original critical zero-field state, the ordinary separator
of period `m=n+1`, `n>=2`, and all original open-cell interior spins
`tau`. Write

\[
\mu(d\tau,dS)=\nu_{\rm int}(d\tau)\mathcal K^\tau(dS).
\tag{BCP1}
\]

The marginal `nu_int` is retained exactly. At each fixed `tau`,
`mathcal K^tau` is the unique massive ordinary separator pair
kernel. The adopted common covariance envelope has constants

\[
\Delta=6,\qquad \chi=105,\qquad \rho=2895/2956<1.
\tag{BCP2}
\]

Fix the common zero-source response chart and its original Boolean
flags `b_z(S)`, each supported on the adjacent separator face set
`Gamma_z`, with `|Gamma_z|<=6n^2`. The maps are fixed throughout.
For a local buffer radius `r>=1`, the posterior-chart manuscript
defines the free-patch bad probability `ell_z(tau)` and

\[
G(\tau)=\{z:\ell_z(\tau)\le\delta\},\qquad 0<\delta<1.
\tag{BCP3}
\]

Abbreviate its two relative error budgets by

\[
\begin{split}
\epsilon_n&=432\beta_c^2\chi n^2\rho^{m-2},\\
\eta_{n,r}&=432\beta_c^2\chi n^2\rho^{mr-2},\\
\alpha_{n,r}&=\epsilon_n+\eta_{n,r},\qquad
Q=(\delta e^{\alpha_{n,r}})^{1/8}<1.
\end{split}
\tag{BCP4}
\]

In particular `eta_(n,r)<=epsilon_n`. BPC11 gives, for every
retained record and every finite `I subset G(tau)`,

\[
\mathcal K^\tau(b_I)\le Q^{|I|},\qquad
b_I=\prod_{z\in I}b_z,\qquad b_\varnothing=1.
\tag{BCP5}
\]

This is a conditional statement before inserting any hard hidden
label. The posterior-good condition selects the parameter `tau`;
it does not condition the separator kernel on a hidden event.

Let `Lambda` be a fixed finite set of coarse cells, with
`V=|Lambda|`. For now take real fugacities `0<=z_z<=Z_*`. The exact
conditional insertion partition function is

\[
Z_\Lambda^\tau(z)=
\mathcal K^\tau\left[
 \prod_{z\in\Lambda}
 \bigl(1+z_z{\bf1}_{\{z\in G(\tau)\}}b_z\bigr)\right].
\tag{BCP6}
\]

For example, a nonnegative bounded exceptional energy
`sum_z t_z b_z`, restricted to `G(tau)`, is included by
`z_z=e^{t_z}-1`. The flags and the posterior chart remain the
zero-source ones in this operation.

## 3. Exact insertion geometry and the interacting family weight

Join coarse cells whose `ell^infinity` distance is one. This graph
has maximum degree `D=26`. A polymer is a nonempty finite connected
set `C subset Lambda`. Two different polymers are compatible when
their coarse `ell^infinity` distance is at least two.

Every subset `I subset Lambda` is the unique union of a compatible
family `mathcal F(I)` of its connected components. For compatible
polymers `C,C'`, their hidden supports

\[
F_C=\bigcup_{z\in C}\Gamma_z
\quad\hbox{satisfy}\quad
|F_C|\le6n^2|C|,\qquad
\operatorname{dist}_1(F_C,F_{C'})\ge m.
\tag{BCP7}
\]

The distance follows from the face bounding boxes
`mz+[0,m]^3`. Separation in one coarse coordinate by at least two
leaves at least `m` microscopic units between those boxes.

For a compatible family, put

\[
I(\mathcal F)=\bigcup_{C\in\mathcal F}C,\qquad
N(\mathcal F)=\sum_{C\in\mathcal F}|C|=|I(\mathcal F)|,
\qquad z^I=\prod_{z\in I}z_z.
\tag{BCP8}
\]

Its exact unnormalized weight is

\[
W_\tau(\mathcal F)=
 {\bf1}_{\{I(\mathcal F)\subset G(\tau)\}}
 z^{I(\mathcal F)}\mathcal K^\tau(b_{I(\mathcal F)}).
\tag{BCP9}
\]

An empty family has weight one. Expanding the product in (BCP6)
and then using the unique component decomposition proves the exact
identity

\[
Z_\Lambda^\tau(z)=
 \sum_{\mathcal F\ {\rm compatible}}W_\tau(\mathcal F).
\tag{BCP10}
\]

There is no condition on `b_z` at cells outside `I(mathcal F)`,
including its nearest neighbors. Conditional on the complete
original spin configuration in the augmented model, the insertion
indicators are independent, with probability `z_z/(1+z_z)` at
each retained-good cell having `b_z=1`, and probability zero
elsewhere. This auxiliary sampling interpretation does not assert
independence of the original bad flags.

For an isolated good polymer define

\[
p_\tau(C)=\mathcal K^\tau(b_C),\qquad
w_\tau(C)={\bf1}_{\{C\subset G(\tau)\}}z^C p_\tau(C).
\tag{BCP11}
\]

The complete relative factorization ML8--ML13, with microscopic
separation `m`, gives on every nonzero family support

\[
W_\tau(\mathcal F)
=e^{v_\tau(\mathcal F)}\prod_{C\in\mathcal F}w_\tau(C),
\qquad |v_\tau(\mathcal F)|\le\epsilon_n N(\mathcal F).
\tag{BCP12}
\]

This retains every intercomponent interaction in `v_tau`. The
bound alone is a stable total-weight estimate, not a convergent
connected-log expansion of the exact interacting gas.

## 4. An insertion ratio for the actual interacting gas

The following stronger conditional estimate is essential. Let
`C subset G(tau)` be compatible with a family `mathcal F` of
nonzero weight. ML7 applied to the two nonnegative functions
`b_C` and `b_(I(mathcal F))` yields

\[
e^{-2\epsilon_n|C|}w_\tau(C)
\le\frac{W_\tau(\mathcal F\cup\{C\})}{W_\tau(\mathcal F)}
\le e^{2\epsilon_n|C|}w_\tau(C).
\tag{BCP13}
\]

Here is the constant and the reason it is independent of the rest
of the family. The exact boundary-envelope expression ML4 and
the simultaneous endpoint-multiplicity bound ML11 give

\[
\begin{split}
K(F_C,F_{I(\mathcal F)})
&\le4\beta_c^2\Delta^2\chi|F_C|\rho^{m-2}\\
&\le864\beta_c^2\chi n^2\rho^{m-2}|C|
=2\epsilon_n|C|.
\end{split}
\tag{BCP14}
\]

Every exterior endpoint receives at most `Delta` edges from the
union of the other disjoint supports. Thus neither their number
nor their total volume appears. Inserting `b_(I(mathcal F))` is
handled as a nonnegative function in the original pair kernel;
no pair-model correlation inequality is assigned to its hard
posterior.

Using (BCP5) in the upper bound proves

\[
\boxed{
\frac{W_\tau(\mathcal F\cup\{C\})}{W_\tau(\mathcal F)}
\le t^{|C|},\qquad t=Z_*Qe^{2\epsilon_n}.
}
\tag{BCP15}
\]

If a one-core event has zero mass, omit that polymer. Conversely,
ML7 shows that individually nonzero compatible core events have
nonzero joint mass. The same statements hold when some fugacities
vanish, after omitting the corresponding zero-weight polymers.
All ratios in this note are taken on the common nonzero support.

## 5. Local activities and a complete reference gas

Let `D_C=N_r^infinity(C)`. The free separator kernel on `U_(D_C)`
keeps its actual fields from `tau` and omits every separator bond
crossing the patch boundary. Define

\[
\ell_C(\tau)=\mathcal K_{D_C}^{\tau,0}(b_C),\qquad
\widehat w_\tau(C)=
 {\bf1}_{\{C\subset G(\tau)\}}z^C\ell_C(\tau).
\tag{BCP16}
\]

The free superscript does not set the retained fields to zero.
BCL11--BCL13 give the measure comparison

\[
e^{-\eta_{n,r}|C|}\ell_C(\tau)
\le p_\tau(C)\le
e^{\eta_{n,r}|C|}\ell_C(\tau),
\qquad
|\widehat w_\tau(C)|\le a_0^{|C|},\quad
a_0=Z_*Qe^{\eta_{n,r}}.
\tag{BCP17}
\]

The last bound applies also to complex fugacities with
`|z_z|<=Z_*`. At each `tau`, a core event has the same support in
the two raw core measures, including when it is impossible.

By BCL6 the activity depends only on retained interiors adjacent
to `U_(D_C)`, and on the local good-chart indicators for cells of
`C`. These lie in coarse `N_(r+1)^infinity(C)`. Different free
patches may overlap. They are used to define local numerical
activities, not to assert independence of separately sampled
microscopic patches.

The reference partition function and family weight are

\[
\widehat W_\tau(\mathcal F)=
 \prod_{C\in\mathcal F}\widehat w_\tau(C),\qquad
\Xi_\Lambda^\tau(z)=
 \sum_{\mathcal F\ {\rm compatible}}\widehat W_\tau(\mathcal F).
\tag{BCP18}
\]

For real nonnegative fugacities, (BCP12) and (BCP17) prove

\[
\boxed{
W_\tau(\mathcal F)=e^{V_\tau(\mathcal F)}
 \widehat W_\tau(\mathcal F),\qquad
|V_\tau(\mathcal F)|\le\alpha_{n,r}N(\mathcal F).
}
\tag{BCP19}
\]

The within-core probabilities in (BCP16) are full finite partition
ratios, with all of their generated multispin terms. The reference
does not truncate those probabilities in the coupling or source.

## 6. A genuine connected-log expansion of the local reference

Here the hard-core product form (BCP18), rather than rarity of the
original flags alone, permits an abstract polymer expansion. For
a rate `h>0`, impose

\[
\boxed{u=e^{h+1}a_0\le\frac1{730}.}
\tag{BCP20}
\]

We verify a standard abstract-polymer convergence criterion
explicitly. The number of connected `k`-cell sets containing a
fixed cell is at most `D^{2(k-1)}`: choose a deterministic rooted
spanning tree and encode it by its depth-first walk. Therefore

\[
\sum_{C\ni x}u^{|C|}\le\frac{u}{1-676u}.
\tag{BCP21}
\]

A polymer incompatible with `C` contains a cell within coarse
distance one of `C`. There are at most `27|C|` possible anchor
cells. Taking `r(C)=u^{|C|}` consequently gives

\[
\sum_{C'\ {\rm incompatible\ with}\ C}r(C')
\le27|C|\frac{u}{1-676u}\le\frac{|C|}{2}.
\tag{BCP22}
\]

Including `C` itself only enlarges this bound. Since `r(C')<1/2`,
`log(1-r(C'))>=-2r(C')`. It follows that

\[
r(C)\prod_{\substack{C'\ne C\\C'\ {\rm incompatible\ with}\ C}}
 (1-r(C'))
\ge u^{|C|}e^{-|C|}=(e^h a_0)^{|C|}.
\tag{BCP23}
\]

The abstract-polymer theorem in Kotecky's author account,
Section 2, equation (24) and the theorem on page 5, now applies
to the inflated activity majorant `(e^h a_0)^|C|`. It gives a
nonvanishing reference partition function, an absolutely
convergent connected-log series, and the bound
`-log(1-r(C))` for its absolute sum over clusters containing a
fixed polymer. Its graph convention treats distinct copies of
one polymer as mutually incompatible.

More explicitly, let `mathcal X` be a finite multiset of polymers
with multiplicities `m_C`, union `U(mathcal X)`, and mass
`M(mathcal X)=sum_C m_C|C|`. Form a graph on the individual copies,
joining incompatible pairs. Define

\[
A(\mathcal X)=\frac1{\prod_Cm_C!}
 \sum_{H\ {\rm connected\ spanning\ subgraph}}(-1)^{|E(H)|},
\qquad
\Phi_{\mathcal X}^\tau(z)=
 A(\mathcal X)\prod_C\widehat w_\tau(C)^{m_C}.
\tag{BCP24}
\]

A singleton has graph sum one. A disconnected incompatibility
graph has graph sum zero. The complete reference identity is

\[
\boxed{
\log\Xi_\Lambda^\tau(z)=\sum_{\mathcal X}\Phi_{\mathcal X}^\tau(z).
}
\tag{BCP25}
\]

The logarithm is the branch equal to zero at `z=0`. The expansion
includes repeated polymers and all orders. It holds throughout
the complex polydisc `|z_z|<=Z_*` under (BCP20). A common numerical
majorant, independent of `tau`, controls the sum of the suprema of
the terms; this is stronger than a bound on each record separately.
The fixed-polymer bound and (BCP21) give

\[
\boxed{
\sup_x\sum_{\mathcal X:x\in U(\mathcal X)}
 e^{hM(\mathcal X)}
 \|\Phi_{\mathcal X}\|_\infty
\le\frac{2u}{1-676u}.
}
\tag{BCP26}
\]

Here the supremum in the norm includes every retained record and
the indicated fugacity polydisc. To prove it, sum the theorem's
bound `-log(1-u^|C|)<=2u^|C|` over `C` containing `x`.
Every cluster on the left is counted at least once.

The retained support of a term is contained in
`N_(r+1)^infinity(U(mathcal X))`. A connected incompatibility
cluster has a connected union in the 26-neighbor cell graph, so
its union has diameter at most `M(mathcal X)-1`. Thus for
`0<b<=h` the complete local counterterm obeys

\[
\begin{split}
&\sup_x\sum_{\mathcal X:
 x\in N_{r+1}^{\infty}(U(\mathcal X))}
 e^{b\operatorname{diam}_\infty(
 N_{r+1}^{\infty}(U(\mathcal X)))}
 \|\Phi_{\mathcal X}\|_\infty\\
&\hspace{1cm}\le
 (2r+3)^3e^{2b(r+1)}\frac{2u}{1-676u}.
\end{split}
\tag{BCP27}
\]

This is a full local interaction bound on the added retained-spin
action; the strong original action in `nu_int` is not made small.
One also obtains the finite cluster-mass truncation bound

\[
\left|\log\Xi_\Lambda^\tau-
 \sum_{\mathcal X:M(\mathcal X)\le L}\Phi_{\mathcal X}^\tau\right|
\le V\frac{2u}{1-676u}e^{-hL}.
\tag{BCP28}
\]

This truncation of a convergent logarithm is distinct from the
positive probability truncation of family sizes below.

## 7. Uniform occupancy for the entire exact-reference interpolation

Return to real nonnegative fugacities. Interpolate positive family
weights on their common support by

\[
W_{\tau,\theta}(\mathcal F)=
 \widehat W_\tau(\mathcal F)e^{\theta V_\tau(\mathcal F)},
\qquad 0\le\theta\le1,
\tag{BCP29}
\]

and normalize to a probability `P_(tau,theta)`. The reference
insertion ratio is exactly `widehat w_tau(C)<=a_0^|C|`; the exact
one satisfies (BCP15). Their geometric interpolation therefore
has insertion ratio at most `t^|C|`, since `a_0<=t`.

Removing one specified polymer from a family is injective into
the set of compatible families. Summing its insertion-ratio
bound before normalization proves

\[
P_{\tau,\theta}\{C\in\mathcal F\}\le t^{|C|}.
\tag{BCP30}
\]

Repeated removal gives the analogous product bound for a
specified compatible collection. No assertion about independence
or the raw hidden conditional law is used.

Assume in addition to any cluster criterion that

\[
676t<1,\qquad B(t)=\frac{t}{1-676t}.
\tag{BCP31}
\]

Summing (BCP30) first through each occupied cell, then using the
rooted connected-set count, gives uniformly in `tau,theta`

\[
\boxed{E_{\tau,\theta}N(\mathcal F)\le VB(t).}
\tag{BCP32}
\]

There is no volume-dependent exponential prefactor. Similarly,
for an integer `L>=0`,

\[
\boxed{
P_{\tau,\theta}\{\exists C\in\mathcal F:|C|>L\}
\le R_L:=V B(t)(676t)^L.
}
\tag{BCP33}
\]

The bound may be replaced by its minimum with one. Overcounting
each polymer through all of its cells is harmless. Conditions
(BCP20) and (BCP31) are recorded separately: for cell sizes where
the conservative error `epsilon_n` is large, the first alone
need not imply the second.

## 8. Pressure, relative entropy, and exact decoding

Let `P_tau=P_(tau,1)` and `widehat P_tau=P_(tau,0)`. Differentiating
the finite positive interpolation gives
`partial_theta log sum_F W_(tau,theta)=E_(tau,theta)V_tau`.
By (BCP19) and (BCP32),

\[
\boxed{
|\log Z_\Lambda^\tau-\log\Xi_\Lambda^\tau|
\le\alpha_{n,r}VB(t).
}
\tag{BCP34}
\]

The normalized density ratio is
`log(dP_tau/dwidehat P_tau)=V_tau-log(Z_Lambda^tau/Xi_Lambda^tau)`.
The normalizers cancel in symmetric relative entropy, proving

\[
\begin{split}
D(P_\tau\Vert\widehat P_\tau)
 +D(\widehat P_\tau\Vert P_\tau)
&=E_{P_\tau}V_\tau-E_{\widehat P_\tau}V_\tau\\
&\le2\alpha_{n,r}VB(t).
\end{split}
\tag{BCP35}
\]

Entropies use natural logarithms. Applying Pinsker in both
directions gives

\[
\|P_\tau-\widehat P_\tau\|_{\rm TV}
\le\min\left\{1,\sqrt{\alpha_{n,r}VB(t)/2}\right\}.
\tag{BCP36}
\]

These are estimates for the actual interacting insertion gas,
not only for the product reference.

The exact augmented model before integrating the separator is

\[
P_\tau(dS,I)=
 \frac{{\bf1}_{\{I\subset\Lambda\cap G(\tau)\}}
 z^I b_I(S)\mathcal K^\tau(dS)}{Z_\Lambda^\tau}.
\tag{BCP37}
\]

Its separator marginal is precisely the normalized model in
(BCP6). Given a feasible insertion family, its full decoder is

\[
\mathsf D_\tau(dS\mid\mathcal F)
=\frac{b_{I(\mathcal F)}(S)\mathcal K^\tau(dS)}
        {\mathcal K^\tau(b_{I(\mathcal F)})}.
\tag{BCP38}
\]

Attach this same exact decoder to `widehat P_tau`. The relative
entropies of the augmented laws equal those of the family laws;
their full-spin marginals obey the same upper bounds by data
processing. The decoder keeps all original hidden interactions,
all uninserted bad flags, and every desired response output.
It can be a hard posterior. No mass or factorization theorem is
applied to that posterior.

Any common output channel applied to the complete reconstructed
spin configuration preserves these upper bounds. In particular
one can record all raw spins, finite response labels, and shared
compatibility constraints. Conditioning afterward on an arbitrary
rare output event is not a uniform consequence of (BCP36).

For the normalized reference restricted to families with
`|C|<=L`, let its discarded probability be `p_L<=R_L`. Its TV
distance from the full reference is exactly `p_L`, and

\[
D(\widehat P_\tau^{\le L}\Vert\widehat P_\tau)
=-\log(1-p_L).
\tag{BCP39}
\]

The reverse divergence is infinite when `p_L>0`. After the same
decoder, the resulting approximation to the complete exact
separator law consequently has TV error at most

\[
\min\left\{1,\sqrt{\alpha_{n,r}VB(t)/2}+R_L\right\}.
\tag{BCP40}
\]

The empty family always remains, so the restricted normalization
is positive. This cutoff bounds large insertion components. It
does not remove large components of the actual bad set from the
decoded model or establish a bound for their size.

## 9. Averaging the actual strong retained law

Let `H(tau)>=0`, with `0<integral H dnu_int<infinity`. Keep the
same common factor `H nu_int` in the exact and reference
unnormalized joint laws on `(tau,mathcal F)`. Their normalizers are

\[
\mathcal Z_H=\int H(\tau)Z_\Lambda^\tau\,\nu_{\rm int}(d\tau),
\qquad
\widehat{\mathcal Z}_H=
\int H(\tau)\Xi_\Lambda^\tau\,\nu_{\rm int}(d\tau).
\tag{BCP41}
\]

Both are finite and nonzero. Interpolating their joint weights
as in (BCP29), the conditional expected insertion volume at
every `tau` still satisfies (BCP32). Therefore (BCP34)--(BCP36)
hold for these joint laws and their normalizers with the same
constants. The large-family cutoff (BCP33), exact decoder, and
full-spin comparison (BCP40) also carry over unchanged.

In particular the exact decoded target is

\[
\frac{H(\tau)}{\mathcal Z_H}
 \prod_{z\in\Lambda}
 \bigl(1+z_z{\bf1}_{\{z\in G(\tau)\}}b_z(S)\bigr)
 \mu(d\tau,dS).
\tag{BCP42}
\]

The approximate retained-spin marginal has density proportional
to `H(tau) exp(sum_mathcalX Phi_mathcalX^tau)` against the exact
`nu_int`. Thus (BCP27) is a complete local perturbation of that
strong retained law. No product of separately averaged activities
has replaced the common retained integral.

A source acting only on retained interiors is included in `H`.
A general hidden source changes the conditional kernel and needs
its own conditional rarity/source budget. A finite global source
moment alone does not justify reusing the record-wise parameter
`Q` for every `tau`.

## 10. Local positive modifications and quantitative scaling

The construction also covers fixed local functions
`0<=f_z(S;tau)<=b_z(S)`, depending on the hidden spins only through
`Gamma_z`. Replace `b_I` everywhere by `prod_(z in I) f_z`, and
use the corresponding free-patch probabilities in (BCP16).
The bound (BCP5) still applies by domination; ML7 and BCL13 apply
to these nonnegative functions. Every displayed bound is
unchanged. The exact decoder is then the normalized tilt by
`prod f_z`. If the functions depend on additional retained cells,
their finite retained range must be included in the support
enlargement in (BCP27).

Consequently complete nonnegative bounded exceptional
modifications of the form `prod_z(1+g_z)`, with
`0<=g_z<=Z_* b_z`, have the same reconstruction theorem. The
complex-polydisc statement belongs to the reference with fixed
`f_z` and complex fugacities. The exact interpolation and entropy
argument require nonnegative weights; they do not extend by
discarding cancellations for signed insertions.

For the balanced posterior chart `delta=sqrt(q)`, BPC12 gives

\[
Q=\exp\left\{-\frac K{8192}
 +\frac{\log2}{2048}+\frac{\alpha_{n,r}}8\right\}.
\tag{BCP43}
\]

At fixed `r>=1`, `epsilon_n,eta_(n,r)=O(n^2 rho^(n-1))`.
With `K_n=kappa log n+O(1)`,
`Q=n^(-kappa/8192+o(1))`. For any fixed fugacity cap and fixed
positive cluster rate `h`, both (BCP20) and (BCP31) therefore hold
for all sufficiently large `n`. The reference counterterm norm
vanishes, while the exact pressure error per candidate cell is

\[
\alpha_{n,r}B(t)=O(n^2\rho^{n-1}Q).
\tag{BCP44}
\]

For varying windows, the full-law comparison tends to zero when
`V alpha_(n,r) B(t)->0`. An insertion-size cutoff with
`V B(t)(676t)^L->0` then preserves that conclusion. These are
explicit finite-window conditions; a uniform small pressure
error per cell does not by itself bound the total variation of
an infinite-volume state.

## 11. What has and has not been integrated

Combining (BCP25) and (BCP34), the exact positive conditional
partition function has the representation

\[
\boxed{
\log Z_\Lambda^\tau(z)
=\sum_{\mathcal X}\Phi_{\mathcal X}^\tau(z)
 +\mathcal R_\Lambda^\tau(z),\qquad
|\mathcal R_\Lambda^\tau(z)|
\le\alpha_{n,r}VB(t).
}
\tag{BCP45}
\]

The first term is a genuine complete local connected expansion
with the explicit norm (BCP27). The remainder is controlled for
positive real insertions by the actual interacting insertion
ratio, not by pretending the exact family weights factor.
The intermediate normalized reconstruction uses its exact coupled
decoder and the true critical interior law, with the quantitative
error (BCP40). Section 12 then reconstructs the requested finite
separator window entirely with normalized finite kernels, at the
additional squared-error cost in (BCP50)--(BCP51).

A connected interaction norm, or a uniform complex zero-free
domain, for the exact remainder is not proved here. Nor does
this construction integrate the retained-bad region
`Lambda\G(tau)`, propagate the strong interior law to the next
scale, or establish a constructive critical fixed point.
The mixture obstruction in the weighted-activity manuscript
still explains why joint rarity alone would not fill that gap.
The new positive statement uses both massive relative mixing
and local conditional rarity to supply an actual conditional
polymer approximation with complete weights and a controlled
normalization error.

## 12. Finite local reconstruction after sampling the raw cores

The exact decoder in (BCP38) can also be removed from the inputs
of a finite-window reconstruction. Fix a finite requested
separator set `H_0` containing `union_(z in Lambda) Gamma_z`.
For a sampled family put `F=union_(C in mathcal F) F_C subset H_0`.
First reconstruct this complete raw core vector, then the
remaining requested spins in `H_0\F`.

At fixed `tau,mathcal F`, let `P_F^tau` be the exact unconditioned
joint law of the raw cores under `mathcal K^tau`, and let
`L_F^tau=product_C L_C^tau` be the product of their local BCL12
raw-core laws. ML10--ML13 and BCL13 give inequalities of measures

\[
e^{-\alpha_{n,r}N(\mathcal F)}L_F^\tau
\le P_F^\tau\le
e^{\alpha_{n,r}N(\mathcal F)}L_F^\tau.
\tag{BCP46}
\]

Restrict both laws to the same event `b_(I(mathcal F))=1` and
normalize. Under the product law this yields independent local
raw cores, each sampled from `L_C^tau( . | b_C=1)`. The common
hard restriction changes the log density ratio by a constant;
its oscillation remains at most `2 alpha_(n,r) N(mathcal F)`.

For two finite probabilities with log density-ratio oscillation
at most `d`, each directed relative entropy is at most `d^2/8`.
Indeed interpolate by the exponential of that log ratio. Its
log normalizer has second derivative equal to a variance, at
most `d^2/4`, and each entropy is the integral of this second
derivative against `s` or `1-s` on `[0,1]`. Therefore the two
conditioned raw-core laws in (BCP46) satisfy

\[
D(P_F^\tau(\cdot\mid b_I)\Vert L_F^\tau(\cdot\mid b_I)),\quad
D(L_F^\tau(\cdot\mid b_I)\Vert P_F^\tau(\cdot\mid b_I))
\le\frac{\alpha_{n,r}^2}{2}N(\mathcal F)^2.
\tag{BCP47}
\]

Once this raw core vector has been sampled, its insertion flags
are determined. In the exact model the remaining-spin conditional
law is precisely the ordinary separator pair law with these raw
spins pinned. No constraint that an uninserted cell is good has
been imposed. BLD5 and BLD12 thus apply on the residual deleted
graph. For a microscopic patch radius `R>=1`, write

\[
e_R=2\Delta^2\beta_c^2\chi\rho^{R-1}.
\tag{BCP48}
\]

The finite sequential decoder reads the nearby retained spins
and earlier raw pins, and omits bonds only to still-hidden spins
outside each radius-`R` patch. Its comparison to the exact
conditional marginal on `H_0\F` has each directed entropy at
most `|H_0|e_R^2/8`, uniformly over every sampled raw core record.
All of its one-site probabilities are finite partition ratios
and are exactly normalized.

To average (BCP47), use the simultaneous version of (BCP30).
Writing `N=sum_C |C|1_{C in mathcal F}`, its diagonal second
moment contribution is at most
`V sum_(k>=1) k 676^(k-1)t^k`; the distinct-polymer contribution
is bounded by the square of `sum_C |C|t^|C|`. Hence, under both
endpoint gases and their interpolation,

\[
E N^2\le M_2:={Vt\over(1-676t)^2}+V^2B(t)^2.
\tag{BCP49}
\]

This remains uniform after the retained averaging in Section 9.

The local construction is now explicit: sample the finite
reference insertion gas; sample its independent locally
conditioned raw cores; apply the finite sequential decoder to
the remaining requested sites. Denote its lifted law, including
the family label, by `widehat P^(R)`, and denote the corresponding
exact target law by `P`. The entropy chain rule, in its two
orientations with their respective averaging laws, gives

\[
\boxed{
D(P\Vert\widehat P^{(R)})+D(\widehat P^{(R)}\Vert P)
\le2\alpha_{n,r}VB(t)+\alpha_{n,r}^2M_2
                       +\frac{|H_0|e_R^2}{4}.
}
\tag{BCP50}
\]

The family part uses (BCP35). Each core part uses (BCP47) and
(BCP49). Each remaining-spin part uses BLD12 under its own
prefix law. No averaging law is exchanged in these steps.
Data processing and two-direction Pinsker yield for the complete
requested spin marginal, and any common output channel of it,

\[
\boxed{
\|P_{\rm out}-\widehat P_{\rm out}^{(R)}\|_{\rm TV}
\le\min\left\{1,
 \sqrt{\frac{\alpha_{n,r}VB(t)}2
       +\frac{\alpha_{n,r}^2M_2}4
       +\frac{|H_0|e_R^2}{16}}\right\}.
}
\tag{BCP51}
\]

If the reference gas is first restricted to `|C|<=L`, add `R_L`
to the right-hand TV budget, using the same conditional local
kernels for each remaining family. An additional arbitrary hard
output restriction does not automatically preserve this squared
entropy estimate.

Conditional on the original interior record, every kernel in
this construction uses finite partition sums and finitely many
nearby entries of that record. Overlapping free buffers cause
no sampling conflict: only their disjoint raw core supports are
kept, while their auxiliary hidden variables are integrated out.
No exact infinite separator decoder is an algorithmic input.
The strong original interior law, or its reference reweighting
in Section 9, is still retained rather than independently
sampled by this result. The construction concerns the specified
finite output window, not a single error estimate for all
infinitely many decoded spins.

## Sources and derivation record

The inherited inputs are:

* [balaban-posterior-chart.md](balaban-posterior-chart.md),
  BPC6--BPC12: the fixed-zero-source local retained chart and
  uniform conditional joint bad-event bound.
* [balaban-marked-locality.md](balaban-marked-locality.md),
  ML4, ML7--ML13: arbitrary nonnegative output comparison and
  the simultaneous boundary-envelope sum.
* [balaban-core-localization.md](balaban-core-localization.md),
  BCL6 and BCL11--BCL13: finite retained support and uniform
  relative localization of every positive core insertion.
* [balaban-local-decoder.md](balaban-local-decoder.md), BLD5 and
  BLD12: finite normalized sequential reconstruction on every
  raw-pinned residual separator graph, with both directed
  squared entropy budgets.
* Roman Kotecky, [Cluster expansion](https://www.cts.cuni.cz/~kotecky/publ/K-CE-EMP06.pdf),
  Section 2, equations (18)--(24), and the theorem on page 5:
  the abstract hard-core polymer criterion and its fixed-polymer
  absolute-cluster bound. The author-hosted account was opened
  and the stated theorem read for this derivation.

The explicit `730` criterion, local support norm, exact conditional
insertion ratio, interpolation occupancy and second-moment bounds,
normalized-law comparison, and decoder/cutoff construction are
derived above. Section 12's raw-core sampling step uses the
concurrent finite local decoder as just specified.
The earlier manuscripts retain their own published-input
provenance. No independent certification, mass estimate for a
hard posterior, or solution of the original research target is
claimed.
