# Stability of the conditional chart under positive insertions

Date: 2026-10-29 (UTC). Continuation from main
`15b515e7baef229dc48c925aa722bb5cb84227ca`; this unit is unchanged
since the `7300a13` batch. The complete unit `ENTRY.md` was reread.
This is a forward author derivation from the adopted original-pair
cross-ratio estimate, not an independent audit or a new mass
certificate.

## 1. What remains stable

The local posterior chart survives a finite cumulative amplitude
of **actual positive nonlinear weights** in the hidden separator
law. The assertion concerns the normalized weighted law itself,
not only its partition function or a reference insertion gas.

For singleton factors `1+z_y b_y`, let
`U=sup_y log(1+z_y)`. If the original good-record parameter is
`Q=(delta exp(epsilon_n+eta_(n,r)))^(1/8)`, the updated parameter is

\[
\boxed{
Q_U=
 \left[\delta\exp\{3\epsilon_n+\eta_{n,r}+27U\}\right]^{1/8}
=Q\exp\{(2\epsilon_n+27U)/8\}.
}
\tag{BIS1}
\]

Whenever `Q_U<1`, the true weighted conditional law has joint
original bad-flag probabilities at most `Q_U^|I|` on the same
retained-good region. The result also permits an arbitrary
nonnegative remote selection whose raw support stays separated
from the target faces. In particular, it controls the insertion
ratio of another compatible polymer family in the real positive
background.

The mechanism is finite and direct. Separate the insertion factors
that can be close to the target faces from all the other factors.
Only the local factors pay their bounded amplitude. The entire
remote product, including arbitrarily rare remote hard marks, is
one nonnegative function in the **original** ordinary pair law.
The original cross-ratio theorem controls that function without
a volume factor or an inverse event probability.

This is a conditional-chart and complete-activity stability
theorem. It is not a covariance-mass or spatial-mixing theorem for
the nonlinear weighted kernel. The exact strong interior marginal
remains part of the construction.

## 2. Original conditional inputs and the real weighted law

Fix all original open-cell interior spins `tau`, and write
`K=mathcal K^tau` for the unique ordinary separator pair kernel.
Use the common zero-source flags `b_y=b_y(sigma_(Gamma_y))`, with
`|Gamma_y|<=6n^2`, separator period `m=n+1`, and `n>=2`.
The local free-patch probabilities `ell_y(tau)` and the retained
good region are those in BPC:

\[
\begin{gathered}
G(\tau)=\{y:\ell_y(\tau)\le\delta\},\qquad 0<\delta<1,\\
\epsilon_n=432\beta_c^2\chi n^2\rho^{m-2},\qquad
\eta_{n,r}=432\beta_c^2\chi n^2\rho^{mr-2},\\
\chi=105,\quad \rho=2895/2956,\quad \Delta=6.
\end{gathered}
\tag{BIS2}
\]

The inherited inputs are the relative localization
`K(b_y)<=exp(eta_(n,r)) ell_y`, the one-parity-class bound
`K(b_I)<=exp(epsilon_n|I|) prod_(y in I) K(b_y)`, and ML7's
positive-output cross-ratio estimate. No claim about a hard-label
posterior is imported.

For a finite insertion set `Lambda subset G(tau)`, take
`0<=z_y<=Z_*`, and put

\[
u_y=\log(1+z_y),\qquad
W_u=\prod_{y\in\Lambda}(1+z_yb_y)
    =\exp\!\left\{\sum_{y\in\Lambda}u_yb_y\right\},\qquad
K_u(f)=\frac{K(fW_u)}{K(W_u)}.
\tag{BIS3}
\]

Set `u_y=0` outside `Lambda` and assume `u_y<=U`. These coefficients
may depend on the retained record; the bounds hold at each fixed
record. The map `b_y` is not redefined under the tilt. All
normalizers in this note are the actual original-kernel
normalizers.

For a finite target set `A`, write

\[
F_A=\bigcup_{x\in A}\Gamma_x,\quad
\mathcal N(A)=N_1^\infty(A),\quad
L(A)=\sum_{y\in\mathcal N(A)}u_y,\quad
L_x=\sum_{y\in\mathcal N(\{x\})}u_y.
\tag{BIS4}
\]

Thus `L(A)<=sum_(x in A)L_x<=27U|A|`. A center outside
`mathcal N(A)` has face support at microscopic distance at least
`m` from `F_A`. This is the same face-box geometry used in BCP7.

## 3. Complete raw-core domination, including remote selections

Let `g>=0` be a function of a finite raw separator support `B`
with `dist_1(F_A,B)>=m`, and suppose `K(W_u g)>0`. The constant
function one is allowed. Define the actual selected weighted law

\[
K_{u,g}(f)=\frac{K(fW_ug)}{K(W_ug)}.
\tag{BIS5}
\]

Then its complete marginal on the raw core satisfies

\[
\boxed{
e^{-2\epsilon_n|A|-L(A)}K\big|_{F_A}
\ \le\ K_{u,g}\big|_{F_A}
\ \le\ e^{2\epsilon_n|A|+L(A)}K\big|_{F_A}.
}
\tag{BIS6}
\]

Here and below inequalities between measures include every output
event. In particular, BIS6 compares the complete raw compatibility
and multispin weights in the target core without truncating them.

**Proof.** Split `W_u=W_near W_far`, according as the center lies
in `mathcal N(A)` or its complement. Then
`1<=W_near<=exp(L(A))`. The raw support of `W_far g` is separated
from `F_A` by at least `m`. The union of its many supports receives
at most `Delta` incident original edges at each endpoint. ML5--ML7
therefore give, for every nonnegative `f` supported on `F_A`,

\[
e^{-2\epsilon_n|A|}K(f)
\le\frac{K(fW_{\rm far}g)}{K(W_{\rm far}g)}
\le e^{2\epsilon_n|A|}K(f).
\tag{BIS7}
\]

Indeed the raw cross-ratio cost is at most
`4 beta_c^2 Delta^2 chi |F_A| rho^(m-2)`, hence at most
`2 epsilon_n|A|`. Bounding `W_near` in the numerator and denominator
proves BIS6. A zero target expectation remains zero on both sides.
No lower bound on `K(g)` is used. The proof always applies ML to
the original pair kernel `K`, never to `K_(u,g)`. End of proof.

Applying a common positive output kernel depending on `F_A` to
BIS6 gives the same complete-measure comparison. A restriction
or label whose support extends beyond `F_A` must either be included
in the target support or meet the separate remote-support
hypothesis; it is not silently treated as a core mark.

There is a useful distance-dependent form. For any finite raw
target `F`, divide the insertion factors into those with raw
support within distance `d>=2` of `F` and the remaining factors.
If `L_near` is the sum of the former log-amplitude bounds and the
remote selection also stays at distance at least `d`, replace
the exponent in BIS6 by

\[
L_{\rm near}+\kappa_F(d),\qquad
\kappa_F(d)=4\beta_c^2\Delta^2\chi |F|\rho^{d-2}.
\tag{BIS8}
\]

In particular, insertions confined entirely to a distant region
have an exponentially small multiplicative effect on
the complete target marginal. BIS8 does not remove the local
amplitude cost when positive factors are present throughout the
intervening region.

## 4. Refresh the original conditional bad chart

For a singleton good cell, BIS6 and the local-posterior comparison
give the useful marginal estimate

\[
K_{u,g}(b_x)
\le\min\{1,\ell_x(\tau)
          e^{\eta_{n,r}+2\epsilon_n+L_x}\}
\le\min\{1,\delta e^{\eta_{n,r}+2\epsilon_n+27U}\},
\tag{BIS9}
\]

provided the remote selection is separated from its face support.

For a finite one-parity-class set `I`, combine BIS6 with the
original one-color factorization, before making any cardinality
loss. The result is

\[
K_{u,g}(b_I)
\le \prod_{x\in I}
       \left[\ell_x(\tau)
             e^{3\epsilon_n+\eta_{n,r}+L_x}\right].
\tag{BIS10}
\]

The factors `2 epsilon_n` and `epsilon_n` come respectively from
the one-core-versus-all-remote estimate and the original
one-color factorization. There is only one remote estimate.

Now take any finite `I subset G(tau)`, and suppose the support of
`g` is separated from all of `F_I` by at least `m`. Choose a largest
parity subclass `I_0`, with `|I_0|>=|I|/8`. Since `b_I<=b_(I_0)`,
BIS10 proves

\[
\boxed{
K_{u,g}(b_I)\le Q_U^{|I|},\qquad
Q_U=\left[\delta e^{3\epsilon_n+\eta_{n,r}+27U}\right]^{1/8}<1.
}
\tag{BIS11}
\]

In particular, set `g=1` to obtain the updated chart for the
actual nonlinear weighted law. If the displayed parameter is
not below one, the theorem supplies no smallness; the trivial
probability bound one remains available.

The inhomogeneous amplitude bound can also be kept local. If
`theta>0` and

\[
G_{u,\theta}(\tau)
=\{x:\ell_x(\tau)e^{L_x}\le\theta\},
\tag{BIS12}
\]

then the same proof gives the parameter
`[theta exp(3 epsilon_n+eta_(n,r))]^(1/8)` on this region, when
it is below one. This is a local refreshed retained chart when
the amplitude coefficients themselves are deterministic or local
functions of the retained spins. The proof of BIS6 does not
require the insertion support to lie in the original good region;
that requirement is used only when substituting its uniform
threshold `delta` into BIS11.

No rarity claim under a newly reweighted retained-interior
marginal follows solely from BIS12. Its conditional statement
holds record by record.

## 5. Complete marked activities in the actual weighted kernel

Let `A subset G(tau)` be finite, `0<=H<=1` any common selection,
and `M(S,dt)` any positive complete output kernel of total mass
at most one. Both may depend on additional hidden spins. Define

\[
\mathsf B_{A,u}^{\tau}(dt)
=K_u\left[b_A H(S)M(S,dt)\right].
\tag{BIS13}
\]

Its positive variation norm is its mass, so BIS11 gives

\[
\boxed{\|\mathsf B_{A,u}^{\tau}\|_{\rm var}
       \le Q_U^{|A|}.}
\tag{BIS14}
\]

This mass statement needs no locality hypothesis on `H` or `M`.
By contrast, the two-sided complete-measure domination BIS6
requires a local target mark or its explicit enlargement. These
are different conclusions.

For disjoint cell sets `A_1,...,A_k`, their **joint** complete
subkernel formed in the same `K_u`, with one common selection and
all outputs retained, has mass at most
`Q_U^(sum_i|A_i|)`. No product of unconditional hidden marginals
is substituted. Since the bound is record-wise, any probability
average over retained records preserves it, provided the activity
includes its actual good-region indicators and the uniform
amplitude condition.

For specified disjoint cell sets and any such retained-record
probability law, this also gives an `L^p` bound
`Q_U^(sum_i|A_i|)` for the mass of their joint complete subkernel,
for every `1<=p<=infinity`. It uses the one actual conditional
kernel and does not require independent retained records.

On a coarse graph of degree at most `D_0`, a further complete
local insertion `V_A` satisfying `|V_A|<=v|A|` therefore obeys

\[
\sum_{\substack{A\ni x\ {\rm connected}\\A\subset G(\tau)}}
 e^{a|A|}\|\mathsf B_{A,u,V_A}^{\tau}\|_{\rm var}
\le\frac{t}{1-D_0^2t},\qquad
t=e^{a+v}Q_U,\quad D_0^2t<1.
\tag{BIS15}
\]

For complex `V_A`, take the variation norm after multiplying by
`e^(V_A)`; the same bound uses `|e^(V_A)|<=e^(v|A|)`. This does
not make the background weight complex: the background `K_u`
is the real positive normalized law throughout.

Positive expansion also gives, for every finite good set `J`,

\[
K_u\!\left(e^{s\sum_{x\in J}b_x}\right)
\le[1+Q_U(e^s-1)]^{|J|},\qquad s\ge0.
\tag{BIS16}
\]

Thus the original complete marked and nonlinear partition budgets
can be used again with `Q_U` in place of `Q`. Normalizing by an
additional arbitrary hard event is a different operation and is
not covered by this mass estimate.

## 6. A further compatible insertion gas in the positive background

Keep the same original flags and retained-good region. Introduce
another finite nonnegative fugacity family `0<=v_x<=V_*`, and
decompose its insertion sets into connected components in the
26-neighbor coarse graph, as in BCP. For a compatible family
`mathcal F`, put

\[
\mathcal W_u(\mathcal F)
=v^{I(\mathcal F)}K_u(b_{I(\mathcal F)}).
\tag{BIS17}
\]

If `C` is compatible with the family, its face support is at
distance at least `m` from the face union of that family. On the
common nonzero support, take the remote selection
`g=b_(I(mathcal F))` in BIS11. It follows that

\[
\boxed{
\frac{\mathcal W_u(\mathcal F\cup\{C\})}
     {\mathcal W_u(\mathcal F)}
 =v^C K_{u,b_{I(\mathcal F)}}(b_C)
 \le (V_*Q_U)^{|C|}.
}
\tag{BIS18}
\]

This estimate is uniform in the volume, number, and sizes of the
other compatible polymers. It does not use a correlation theorem
for their hard posterior. Individually nonzero compatible core
events have positive joint mass by the original ML7; multiplying
by the strictly positive background `W_u` preserves that support.

Removing a specified compatible family from each family that
contains it and iterating BIS18 gives its occupancy bound in the
actual normalized additional gas:

\[
\mathbb P_u\{C_1,\ldots,C_k\ {\rm present}\}
\le t_*^{\sum_i|C_i|},\qquad t_*=V_*Q_U.
\tag{BIS19}
\]

For example, with `676 e^a t_*<1`, the rooted sum of weighted
polymer occupancies is at most
`e^a t_*/(1-676 e^a t_*)`. These are insertion and activity
estimates for the true real positive environment. They do not
alone imply a connected-log expansion or quasilocal dependence
of the insertion ratio on far activities.

## 7. Cumulative amplitude and complete multispin factors

For repeated rounds on the **same fixed flags**, the exact
identity

\[
\prod_{j=1}^L(1+z_{j,x}b_x)
=1+z_{{\rm eff},x}b_x,\qquad
1+z_{{\rm eff},x}=\prod_{j=1}^L(1+z_{j,x}),\qquad
u_{{\rm eff},x}=\sum_{j=1}^L\log(1+z_{j,x})
\tag{BIS20}
\]

aggregates the entire environment before applying the theorem.
The far cross-ratio budget is paid once, not once per round.
If every round has `z_(j,x)<=Z_*`, then

\[
Q^{(L)}=
\left[\delta\exp\{3\epsilon_n+\eta_{n,r}
                 +27L\log(1+Z_*)\}\right]^{1/8}
\tag{BIS21}
\]

is an admissible updated parameter whenever it is below one.
With the balanced original threshold `delta=sqrt(q)` and
`K_n=kappa log n+O(1)`, if
`L_n<=gamma log n` and `u_*=log(1+Z_*)>0`, then

\[
Q^{(L_n)}
\le n^{-\kappa/8192+27\gamma u_*/8+o(1)}.
\quad
\gamma<\frac{\kappa}{27648u_*}
\tag{BIS22}
\]

Consequently the chart can remain small for a logarithmically
growing number of bounded positive insertion rounds at one
fixed cell scale. This is not an induction through changing
scales, flags, retained variables, or coupling geometries.

The argument also retains complete spin dependence within an
insertion. Let a finite family of factors `w_C` be supported on
`F_C`, with `1<=w_C<=exp(a_C)`, and use their actual product as
the background. They may, in particular, equal one off `b_C=1`
and carry an arbitrary bounded nonnegative multispin energy on
that bad event. Define

\[
\mathfrak a=
\sup_x\sum_{C:\operatorname{dist}_\infty(x,C)\le1}a_C.
\tag{BIS23}
\]

If `mathfrak a<infinity`, the total near log amplitude for a
target `I` is at most `mathfrak a|I|`. The whole proof therefore
holds with `27U` replaced by `mathfrak a`, including the marked
norms and remote-selection insertion ratio. No truncation of
the multispin energy within `C` has been made.

More generally, strictly positive factors with finite oscillation
of their logarithm can first be divided by their positive
infimum. That constant cancels from the normalized law. The same
result then uses those logarithmic oscillations as `a_C`.
Hard near factors with zero infimum are outside this statement.

## 8. Actual pressure response and the locality boundary

For the singleton environment let
`P(u)=log K exp(sum_x u_x b_x)`. On a fixed good insertion region
and the full cube `0<=u_x<=U`, differentiation under the finite
sum gives

\[
\frac{\partial P}{\partial u_x}=K_u(b_x)
\le p_U:=\min\{1,\delta e^{\eta_{n,r}+2\epsilon_n+27U}\},
\qquad
|P(u)-P(v)|\le p_U\sum_x|u_x-v_x|.
\tag{BIS24}
\]

The last inequality follows by integrating along the straight
segment between two coefficient vectors in that cube. Thus the
actual positive nonlinear pressure has a uniform rare-event
first-derivative budget throughout the allowed environment.
Interpolation of such backgrounds is covered by the same
cumulative-amplitude hypothesis.

The present information does not establish spatial mixing of
`K_u`. For distinct target cells, joint rarity alone gives at
most `|Cov_(K_u)(b_x,b_y)|<=2Q_U^2`, without spatial decay.
BIS6 also pays the near amplitude even when it is being used
inside a much larger weighted environment. One cannot replace
`K` by `K_u` in ML7 by invoking the original pair-model mass
estimate. Controlling the spatial sensitivity of the true
weighted insertion ratios remains a separate requirement.

The separation condition on hard selections is substantive.
Whenever `K(b_x)>0`, conditioning on `b_x=1` makes its conditional
probability exactly one, even if `x` is retained-good and `Q_U`
is small. Raw pins that force that face configuration have the
same effect. This shows why BIS11 cannot be extended to arbitrary
near hard posteriors. It is not a counterexample to quasilocality
of the positive weighted model.

All constants above are independent of the finite insertion
volume. Any weak subsequential limit of the finite positive
weighted laws consequently inherits their finite-cylinder bad
moment bounds. This observation asserts neither uniqueness of
that limit nor a new covariance envelope.

Finally, a globally weighted original law has retained marginal
proportional to `nu_int(d tau) K^tau(W_u)`. The record-wise results
remain valid on its good records, but the original rarity of bad
retained records does not automatically transfer to that new
marginal. The latter partition weight and the strong retained
interaction still require their own control.

## Source and derivation record

* [balaban-marked-locality.md](balaban-marked-locality.md),
  ML5--ML7: the original raw-core cross-ratio and arbitrary
  nonnegative separated output weights, including the
  simultaneous endpoint-multiplicity bound.
* [balaban-posterior-chart.md](balaban-posterior-chart.md),
  BPC6--BPC12: the local retained chart, one-color factorization,
  and fixed-zero-source joint conditional rarity.
* [balaban-conditional-polymers.md](balaban-conditional-polymers.md),
  BCP7 and BCP13--BCP15: face-support separation and the actual
  compatible-polymer insertion-ratio framework.

The near/far split for the real nonlinear environment, its complete
raw-core domination, parity-first refreshed chart, remote-hard-mark
extension, additional insertion ratio, and cumulative-amplitude
closure are derived here. The manuscripts supplying the original
mass and cross-ratio estimates retain their own provenance. No
new use of DSS on a nonlinear posterior, independent numerical
certification, or solution of the conformal-limit problem is
claimed.
