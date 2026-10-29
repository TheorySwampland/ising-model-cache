# Observable quotients and the exact cost of eliminating a fiber

Date: 2026-10-28 (America/Los_Angeles). Research base:
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5` on cache `main`.
The root `AGENTS.md`, this unit's complete `ENTRY.md`, and its direction
document were read. This is an exploratory derivation, without an
independent review or a claim that the original critical Ising problem
has been solved or disproved.

## 1. Main result and its precise limitation

Exact elimination, together with the exact conditional source, preserves
the log generating functional. This has a stronger consequence than
accurate source reconstruction: **for two arbitrary terminal laws sharing
the same backward conditional kernel, their source distance is preserved
exactly**. At the tangent level, every retained-measurable density score
is an isometric direction. A finite-rank removal of critical directions
cannot make this operation a strict contraction when the space of
visible retained scores has larger dimension than the two removed ranks.

This statement concerns source-compatible elimination: the same physical
sources are used before and after elimination, or the source labels are
changed bijectively together with their entire test ball. It does not
rule out contraction after a genuine spatial and field rescaling changes
that ball, or on a restricted class of perturbations proved to arise
along the actual trajectory. Those changes are substantive hypotheses
that a successful version of (O1) must specify and estimate.

The further results below are:

* an exact fiber-score correction for perturbations that change the
  conditional kernel;
* a necessary and sufficient finite-dimensional criterion for the
  proposed observable quotient to carry a marginalization map;
* an additive near-isometry estimate for source Taylor jets, including
  comparisons between two different terminal laws;
* a quantitative bound on the discarded fiber-score response using the
  already available massive-network conditional source estimate;
* an exact dual convex-set test for a genuinely rescaled version of (O1).

The first four facts prevent artificial contraction caused by dropping
source derivatives or changing representatives. The last two identify
what remains to be proved for the original model.

## 2. A finite probability space and exact source preservation

Let `Omega` be a finite spin configuration space, let `T:Omega -> Y`
be a retained-record map, and write `G=sigma(T)`. Let `K_y` be a
probability kernel supported on the fiber `T^{-1}{y}`. For every
probability law `nu` on `Y`, define its lift

\[
 \mu^\nu(dx)=\nu(dy)K_y(dx),\qquad y=T(x).
 \tag{OQ1}
\]

The same kernel is used for all `nu` in this section. For a source family
`X_f`, indexed by a set `B` containing zero, put

\[
 \Gamma_f(y)=\log K_y(e^{X_f}).
 \tag{OQ2}
\]

Finite real sources have positive finite conditional MGFs. Direct
integration gives, for every terminal law, without a closeness hypothesis,

\[
 \log\mu^\nu(e^{X_f})=\log\nu(e^{\Gamma_f}).
 \tag{OQ3}
\]

Consequently, if

\[
 d_X(\mu,\mu')=\sup_{f\in B}
    |\log\mu(e^{X_f})-\log\mu'(e^{X_f})|,
\]

and `d_Gamma` is defined with the terminal sources, then

\[
 \boxed{d_X(\mu^\nu,\mu^{\nu'})=d_\Gamma(\nu,\nu').}
 \tag{OQ4}
\]

This is a comparison between different marginal laws. It does not assume
that their density ratio or relative entropy is small. It includes the
family obtained by applying any two nonnegative integrable terminal
weights to one common original measure.

For the infinitesimal statement, fix a strictly positive `nu` and set
`mu=mu^nu`. Center scores when convenient; addition of a constant has no
effect. Define

\[
 \ell^X_{\mu,F}(f)=
 \frac{\mu(Fe^{X_f})}{\mu(e^{X_f})}-\mu(F),
 \qquad
 p_X(F)=\sup_{f\in B}|\ell^X_{\mu,F}(f)|.
 \tag{OQ5}
\]

For every retained score `F=g(T)`, exponential tilting changes only `nu`:

\[
 \mu_t(dx)=\frac{e^{tg(Tx)}}{\nu(e^{tg})}\mu(dx)
          =\nu_t(dy)K_y(dx).
\]

Differentiating (OQ3), or integrating directly, proves

\[
 \ell^X_{\mu,g\circ T}(f)=\ell^\Gamma_{\nu,g}(f),
 \qquad
 \boxed{p_X(g\circ T)=p_\Gamma(g).}
 \tag{OQ6}
\]

Two or more nested exact eliminations have the same property. Their
backward kernels compose, and their exponentiated sources compose by the
tower identity. Inserting a second layer does not itself remove the
isometric retained-score subspace.

The existing source-jet composition theorem, [BC13--BC22][BC], supplies
an exact Taylor-algebra version of this same tower operation. The present
statement identifies its cross-marginal observable geometry; it does not
repeat the coefficient-composition proof.

## 3. General scores require a fiber correction

Let `mu_t=e^{tF}mu/mu(e^{tF})` for an arbitrary score `F`, and let
`nu_t=T_*mu_t`. At zero perturbation its terminal score is

\[
 g_F(y)=K_yF-\mu F.
 \tag{OQ7}
\]

The conditional kernel also changes:

\[
 K_{t,y}(dx)=\frac{e^{tF(x)}}{K_y(e^{tF})}K_y(dx).
\]

Thus the exact source `Gamma_{t,f}=log K_{t,y}(e^{X_f})` has derivative

\[
 \dot\Gamma_{F,f}(y)
 =\frac{K_y(Fe^{X_f})}{K_y(e^{X_f})}-K_yF
 =\frac{\operatorname{Cov}_{K_y}(F,e^{X_f})}{K_y(e^{X_f})}.
 \tag{OQ8}
\]

Write `nu^Gamma_f=e^{Gamma_f}nu/nu(e^{Gamma_f})`. Differentiating the
exact identity with the changing kernel yields

\[
 \boxed{
 \ell^X_{\mu,F}(f)
 =\ell^\Gamma_{\nu,KF}(f)
   +\nu_f^\Gamma(\dot\Gamma_{F,f}).
 }
 \tag{OQ9}
\]

One can verify (OQ9) simply by adding and subtracting
`nu(KF e^Gamma)/nu(e^Gamma)`. It distinguishes two legitimate maps:

1. marginalization with a fixed chosen output source, whose score is
   `KF`;
2. exact preservation of the physical source, whose state includes its
   conditional source functional and hence the term (OQ8).

Dropping (OQ8) while asserting exact physical-source preservation combines
these two maps incorrectly. If `KF=0`, the marginal score vanishes but
the original response can survive entirely in the changing kernel.

### 3.1 A transparent quotient failure with a restricted source family

Let `U,V` be independent uniform signs, retain `V`, and use the single
source family `X_z=z(U+V)`, with real `z` in an interval around zero.
The score `F=U-V` has zero response to every such source by interchange
symmetry. However,

\[
 KF=-V,\qquad \Gamma_z(V)=zV+\log\cosh z,
 \qquad \ell^\Gamma_{\nu,KF}(z)=-\tanh z.
 \tag{OQ10}
\]

The missing fiber term is `+tanh z`, so the full response is indeed zero.
Thus a source-invisible score need not remain invisible after
marginalization with a frozen conditional source. This two-spin example
is not a counterexample to the target critical model. It demonstrates
why quotient descent is an additional mathematical assertion even for
ordinary coordinate deletion. It also explains why the number and
richness of allowed source functions matter.

## 4. Exact criterion for descent to the observable quotient

Work in the finite-dimensional centered Hilbert space
`L^2_0(mu)`. Let `P=E_mu[ . |G]` denote the orthogonal conditional
expectation projection, identifying terminal functions with their lifts.
Introduce normalized centered source features

\[
 \phi_f=\frac{e^{X_f}}{\mu(e^{X_f})}-1,
 \qquad V=\operatorname{span}\{\phi_f:f\in B\}.
 \tag{OQ11}
\]

Then `p_X(F)=sup_f |<F,phi_f>|`, and its kernel is
`N=V^perp`. For the exact frozen conditional source, the lifted output
feature is precisely `P phi_f`. The marginal-score output seminorm is

\[
 p_\Gamma(PF)=\sup_f|\langle PF,P\phi_f\rangle|
            =\sup_f|\langle F,P\phi_f\rangle|.
 \tag{OQ12}
\]

It follows that the map `F -> PF` descends from the input observable
quotient to the output observable quotient if and only if

\[
 \boxed{PV\subseteq V.}
 \tag{OQ13}
\]

Indeed, descent means that every `F in V^perp` annihilates every
`P phi_f`. This holds exactly when each `P phi_f` belongs to `V`.
Self-adjointness of `P` then shows that `V` and `V^perp` are both
invariant. This is a finite-volume algebraic criterion, not a spectral
gap or a contraction estimate.

### 4.1 Full finite-volume Schwartz sources remove the null space

There is a useful simplification for a finite Ising region `D`. Suppose

\[
 X_f=b\sum_{x\in D}f(ax)\sigma_x,\quad b\ne0,
 \qquad B=\{f\in\mathcal S(\mathbb R^3):\|f\|_{\mathcal H}\le1\},
 \tag{OQ14}
\]

where the stated source norm is finite on smooth compactly supported
functions. A finite collection of disjoint smooth bumps centered at the
points `ax` realizes arbitrary evaluation vectors after a sufficiently
small common scaling. Hence the source coefficient vectors contain a
neighborhood of zero in `R^D`.

If a centered score is invisible to all these sources, every derivative
at zero of `mu(F exp(sum_x t_x sigma_x))` vanishes. Taking each coordinate
at most once gives

\[
 \mu\!\left(F\prod_{x\in A}\sigma_x\right)=0
 \quad\hbox{for every }A\subseteq D.
\]

Spin monomials form a basis of all functions on the finite spin cube.
Strict positivity of the finite Ising law then implies `F=0`. Thus
`V=L^2_0(mu)` in this setting: modulo constants, the finite-volume
observable seminorm is a norm. Its conditioning can become extremely
poor as the volume grows; no uniform lower comparison with `L^2`,
oscillation, or another stronger norm has been proved here.

For a retained set `U`, sources supported at the retained lattice points
already separate its records. Accordingly the visible retained-score
dimension is `2^{|U|}-1` for the unrestricted spin-record space, even
though very oscillatory distinguishing sources may have tiny amplitudes
inside the fixed smooth-source ball.

## 5. Finite-rank critical projections do not cure the preserved subspace

The following statement handles both input and output projections and
does not assume that the full derivative is an identity.

Let `Q_in,Q_out` be the observable quotient normed spaces after descent
has been established, and let `D:Q_in -> Q_out` be the derivative of
source-compatible elimination. Let `E` be the image in `Q_in` of the
centered retained-measurable scores. Equation (OQ6) says

\[
 \|DF\|_{\rm out}=\|F\|_{\rm in}\quad(F\in E).
 \tag{OQ15}
\]

Let `Pi_in,Pi_out` be any linear projections of ranks at most `r,s`,
defined on the respective quotient spaces. If

\[
 d:=\dim E>r+s,
 \tag{OQ16}
\]

then

\[
 \boxed{
 \|(I-\Pi_{\rm out})D(I-\Pi_{\rm in})\|_{\rm obs}\ge1.
 }
 \tag{OQ17}
\]

**Proof.** On `E`, the linear map
`F -> (Pi_in F,Pi_out DF)` has rank at most `r+s`. There is therefore
a nonzero vector `F in E` in its kernel. For this vector,
`(I-Pi_out)D(I-Pi_in)F=DF`; (OQ15) makes the norm ratio exactly one.
All statements take place on the quotients, so a nonzero vector here is
observably nonzero. This also proves the result if the projections are
not orthogonal and do not preserve `E`. End of proof.

For the full source family in Section 4.1, `d=2^{|U|}-1`. In the
spin-flip-even sector of a zero-field full-support law, the centered
retained-score dimension is already `2^{|U|-1}-1` when `U` is nonempty.
Restricting to even scores and removing a fixed number of magnetic,
thermal, or normalization directions therefore does not resolve this
particular obstruction on the unrestricted density-tangent space.

This is not an assertion that every such perturbation occurs along a
physical Ising renormalization trajectory. A smaller tangent class may
exclude them. That exclusion, its preservation, and entry of the actual
trajectory into it must be part of a usable theorem. The few strong
eigenvectors of a boundary Hessian are also not automatically a complete
list of directions in this much larger space of density scores.

## 6. Taylor source errors give an additive near-isometry

Suppose one terminal source approximant `P_f` satisfies

\[
 \sup_{y,f\in B}|\Gamma_f(y)-P_f(y)|\le\delta.
 \tag{OQ18}
\]

It may be nonlinear in the source label and need not be the MGF of a
new linear field. For every terminal law,
`|log nu(e^Gamma_f)-log nu(e^P_f)|<=delta`. Therefore (OQ4) gives

\[
 \boxed{
 |d_P(\nu,\nu')-d_X(\mu^\nu,\mu^{\nu'})|\le2\delta.
 }
 \tag{OQ19}
\]

No relation between `nu` and `nu'` is required. This uses the uniform
source remainder in [BC18--BC20][BC] for two different terminal weights,
not an estimate of distance between those weights.

There is also a response estimate. Fix a retained score `g`, write
`R_f=Gamma_f-P_f`, and interpolate terminal source exponents
`P_f+tR_f`. Differentiation of the expectation of `g` gives
`Cov_t(g,R_f)`. For any real random variables in bounded intervals,

\[
 |\operatorname{Cov}(g,R_f)|
 \le\sqrt{\operatorname{Var}g\operatorname{Var}R_f}
 \le\tfrac14\operatorname{osc}(g)\operatorname{osc}(R_f)
 \le\tfrac\delta2\operatorname{osc}(g).
\]

Integrating and subtracting the common zero-source expectation proves

\[
 \boxed{
 |p_P(g)-p_X(g\circ T)|
 \le\tfrac\delta2\operatorname{osc}(g).
 }
 \tag{OQ20}
\]

Consequently a surviving retained score with
`osc(g)<=M p_X(g o T)` has output/input ratio at least `1-M delta/2`.
An arbitrarily accurate jet does not manufacture a fixed strict margin
on such a class. The qualification on `M` is necessary: the finite
smooth-source norm may be very small compared with oscillation, so
(OQ20) is not a uniform relative estimate on all microscopic scores.

The statement does not assume that the optimal critical projections for
the exact source and the jet are the same. For any chosen projections,
one first chooses a retained score annihilated by both as in Section 5
and then applies (OQ20), when the required oscillation ratio is known.

## 7. Quantifying the response hidden in the eliminated fiber

There is a positive estimate complementary to the isometry result.
Assume that, for every retained record and every source in the chosen
ball, the centered conditional source
`Y_f=X_f-K_y X_f` satisfies

\[
 K_y(e^{tY_f})\le e^{t^2D_f/2}\quad(t\in\mathbb R),
 \qquad D_f\le D_*.
 \tag{OQ21}
\]

Let `s_F(y)^2=Var_{K_y}F`. In (OQ8), constants in `X_f` cancel and
Cauchy--Schwarz gives

\[
 \begin{aligned}
 |\dot\Gamma_{F,f}(y)|
 &\le s_F(y)
 \left[\frac{K_y(e^{2Y_f})}{K_y(e^{Y_f})^2}-1\right]^{1/2}\\
 &\le s_F(y)\sqrt{e^{2D_f}-1}.
 \end{aligned}
 \tag{OQ22}
\]

The second line uses Jensen, `K_y(e^{Y_f})>=1`, and (OQ21) with `t=2`.
Combining it with (OQ9) yields the exact useful bound

\[
 \boxed{
 |\ell^X_{\mu,F}(f)-\ell^\Gamma_{\nu,KF}(f)|
 \le\sqrt{e^{2D_f}-1}\;\nu_f^\Gamma(s_F).
 }
 \tag{OQ23}
\]

For a bounded score, `s_F<=osc(F)/2`, so the right side is at most
`osc(F) sqrt(exp(2D_*)-1)/2`. This estimate is uniform over arbitrary
terminal reweightings that preserve the common conditional kernels. It
requires no uniform exponential moment for the terminal score itself.

For the fixed massive separator geometry in [BC27--BC32][BC],

\[
 D_f=105\sum_{x\in A}|w_x(f)|^2,
 \qquad A\subseteq\Sigma_m.
 \tag{OQ24}
\]

For smooth sources `w_x=b_a f(ax)`, the plane count in that source gives
`D_f<=C_f b_a^2 a^{-3}/m`, for `3<=m<=a^{-1}`. To make the source-ball
uniformity explicit, it suffices to assume

\[
 \sup_{f\in B}\sup_{y\in\mathbb R^3}(1+|y|)^4|f(y)|\le C_B.
 \tag{OQ24a}
\]

Indeed, each of the three plane families has sampling spacings
`(am,a,a)`. On the corresponding rectangular sampling cells, of volume
`ma^3`, the weight `(1+|y|)^{-8}` is comparable to its value at the
sample point because all three side lengths are at most one. Its
integral is finite. Summing the three families therefore gives
`sum_{x in Sigma_m}|f(ax)|^2<=C C_B^2/(ma^3)`; intersections merely
produce harmless overcounting. This proves the uniform bound without
assuming a source-space sampling theorem.

One concrete admissible Hilbert norm is
`||f||_H=||(1+|y|^2)^2 f||_{H^2(R^3)}`. Fourier Cauchy--Schwarz, using
the integrability of `(1+|xi|^2)^{-2}` in three dimensions, bounds the
supremum of the weighted function by this norm, giving (OQ24a) on its
unit ball. Another prescribed source space needs the same embedding or
its own sampling estimate.

Thus, for a fixed source or uniformly on a ball satisfying (OQ24a), the
discarded fiber response of a bounded-oscillation score is bounded by

\[
 \begin{cases}
 C\operatorname{osc}(F)\,a^{3/4}m^{-1/2},
       &b_a=P^{-1}(a^3)\le Ca^{9/4},\\[2mm]
 C\operatorname{osc}(F)\,a^{(3-2\Delta)/2}m^{-1/2},
       &b_a=c a^{3-\Delta},\quad\Delta\in(1/2,1),
 \end{cases}
 \tag{OQ25}
\]

for sufficiently small `a`, with the same restrictions as the source
bound. No existence of an exponent or tightness at the candidate
normalization is inferred. The constants are uniform in the allowed
record and terminal weight; they may depend on the fixed source ball
and, in the second line, `c,Delta`.

The mathematical picture is precise: eliminated-fiber scores can become
small in absolute observable response, while arbitrary retained-law
scores remain isometric under exact physical-source matching. The
first statement does not pay contraction of the second.

The uniform constant in (OQ24) is available only while the eliminated
union stays inside one fixed massive original separator network. The
complete retained-action closure in [BIL25--BIL32][BIL] has the same
scope. Iterating across unrelated coarse networks is a separate
estimate; no such extension is made in this note.

This is the scope of the specific BC27--BC32 application above,
not the latest locality frontier of the repository. The preexisting
session-2
[hidden-flow](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md)
and
[scalar-decimation](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-scalar-decimation.md)
notes already construct a complete local scalar marginal after every
fixed finite accumulated decimation period, with period-dependent
hidden mass constants and their own source estimates. That paid
orbit should be considered in selecting the next genuine O1 test.
The exact source-compatible isometry and rank obstruction above
apply to it as well whenever the physical source family is preserved.

## 8. What a genuinely rescaled (O1) must check

Suppose the actual coarse map is marginalization followed by an explicit
coordinate relabeling, and let `Z_f` be its fixed chosen output source.
It need not equal `Gamma_f`. Define the output centered normalized
features

\[
 \psi_f=\frac{e^{Z_f}}{\nu(e^{Z_f})}-1.
 \tag{OQ26}
\]

For density scores the marginal derivative is `D F=K F-mu F`, with
adjoint `D^*g=g o T` on centered spaces. For chosen critical projections,
put

\[
 A=(I-\Pi_{\rm out})D(I-\Pi_{\rm in}).
\]

Let

\[
 C_X=\overline{\operatorname{absconv}}
       \{\phi_f:f\in B_{\rm in}\}\subset L^2_0(\mu).
 \tag{OQ27}
\]

This is a closed convex symmetric set in finite dimension. Its support
function is exactly `p_X`. The desired linearized estimate is equivalent
to the following inclusion for every output source:

\[
 \boxed{
 A^*\psi_f\in\rho C_X\quad(f\in B_{\rm out}).
 }
 \tag{OQ28}
\]

Sufficiency follows by taking the pairing with every score. If the
inclusion fails, finite-dimensional convex separation gives a score
whose pairing exceeds `rho` times the support function of `C_X`,
contradicting the proposed norm inequality. In particular, (OQ28) also
requires that the adjoint features annihilate the input null space;
quotient compatibility is built into this test.

This criterion makes the outstanding source transformation concrete.
For exact source-compatible elimination, the retained-score theorem
prevents (OQ28) with `rho<1` when (OQ16) holds. A physical rescaling can
change `Z_f`, `B_out`, and the relation to `B_in`, and can therefore
escape that argument. But a bijective change of labels carrying the
entire source ball onto the same physical family leaves (OQ4)--(OQ17)
unchanged. Calling such a relabeling “rescaling” supplies no margin.

A viable continuation should therefore specify all of the following
before claiming (O1):

1. the genuine source deformation caused by spatial and field
   rescaling, including how the two source balls compare;
2. the admissible tangent class of retained laws, its evolution, and
   whether it still contains a large source-preserved subspace;
3. whether the source functional is frozen or included as a changing
   component of the state; if it changes, the derivative (OQ8);
4. a strict inclusion such as (OQ28), or an equivalent estimate on that
   specified class, with constants uniform in the required scales.

Nonlinear control, an invariant neighborhood reached by the actual
trajectory, a common exponential-moment envelope, and the scale-phase
argument remain additional obligations. No construction here supplies
them. In particular, the original full-sequence uniqueness mechanism
is still unestablished.

## 9. Provenance and status

The finite probability identities, quotient criterion, rank obstruction,
jet comparison, fiber-response estimate, and convex-set characterization
are derived in this note. They require no imported theorem concerning
the critical fixed point or its operator spectrum.

The input-specific quantitative application (OQ24)--(OQ25) adopts the
massive-network conditional source bound and plane count from
[balaban-source-composition.md, BC27--BC32][BC]. Its exact jet comparison
uses that note's BC18--BC22 only at their stated terminal-source scope.
The complete-action and fixed-network scope are recorded in
[balaban-interface-locality.md, BIL25--BIL32][BIL]. These are prior
exploratory repository derivations, not independently audited results.

The conclusion is a restriction and clarification of the proposed
observable contraction mechanism, not a negative answer to Physics
Atlas #13. The next task is to supply a genuine rescaled source estimate
and a closed physical tangent class to which the preserved-subspace
obstruction does not apply.

[BC]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-source-composition.md
[BIL]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md
