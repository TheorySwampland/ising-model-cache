# A normalized local decoder for the massive separator

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`82d9df67e7ada7d8c56190158f78e12aea6f51d0`; the unit is unchanged
since `84df59b`. The complete unit `ENTRY.md` was reread. This is a
forward author derivation using the established original-graph
mass estimate, without an independent audit or a new certificate.

## 1. Result

The exact remaining-separator decoder in BCL can be replaced, for
every specified finite output window, by a normalized sequential
kernel built entirely from finite free patches. At each step the
kernel reads only nearby retained interior spins, nearby earlier
raw output spins, and the original local source or soft-observation
fields. No global decoder normalizer is needed.

If H is the output set and each hidden patch has microscopic radius
R>=1, write

\[
\epsilon_R=2\Delta^2\beta_c^2\chi\rho^{R-1},\qquad
\Delta\le6,\quad \chi=105,\quad \rho=2895/2956.
\tag{BLD1}
\]

The exact and local causal decoder laws P_H and Q_(H,R) obey

\[
\boxed{
\begin{aligned}
D(P_H\Vert Q_{H,R})&\le |H|\epsilon_R^2/8,\\
D(Q_{H,R}\Vert P_H)&\le |H|\epsilon_R^2/8,\\
\|P_H-Q_{H,R}\|_{\rm TV}&\le\min\{1,\sqrt{|H|}\epsilon_R/4\},\\
\left|\log\frac{dP_H}{dQ_{H,R}}\right|
  &\le |H|\epsilon_R.
\end{aligned}}
\tag{BLD2}
\]

All bounds are uniform over every raw retained record, every raw
core pin, every raw sequential prefix, every finite real source
field, and every soft Gaussian observation. The proof controls
conditional log odds directly and never divides an absolute
covariance bound by a small conditional atom.

The squared error in the first two lines applies to the normalized
causal decoder before an additional arbitrary hard halo selection.
Such a common selection still enjoys the last line's multiplicative
comparison, including arbitrarily rare events; it is not assigned
the same squared-error chain estimate without further structure.

## 2. Exact object and exterior convention

Let S=Sigma_m be the original intersecting separator with m>=3,
and let I be its complementary open-cell interiors. The original
interior spins tau are retained in full. Arbitrary finite real
backgrounds h_x on S may include a prescribed magnetic source and
the fields sqrt(t_x)y_x from the soft channel. They do not include
hard functions of hidden response labels.

The same construction applies to any subgraph obtained by deleting
original separator vertices or bonds, with remaining couplings
between zero and beta_c. Throughout, a bond means a bond of that
chosen graph: a deleted bond is never restored in a patch. Its
degree is at most Delta, and the common ambient-distance mass
envelope is unchanged. This extension allows arbitrary additional
raw pins and the remaining ordinary graphs in a revealed history.

An initially pinned set F of separator spins, disjoint from the
finite requested output H, may be given with its original raw
configuration s_F. Conditional on tau and s_F, the remaining hidden
model is the ordinary vertex-deleted ferromagnetic pair graph.
It has the same arbitrary-field mass envelope as BCL2 and ML1.

There are two applications, kept distinct.

* **Finite conditional volume.** Work on a finite hidden set V,
  with an ordinary prescribed raw exterior xi. The exterior enters
  only through its original nearest-neighbor site fields. One may
  output all of V or a subset H while integrating the rest.
* **Infinite underlying separator, finite output.** Use the unique
  infinite hidden kernel K_infinity^(tau,s_F,h), and ask only for
  its marginal on H. No outside separator configuration is supplied
  to the algorithm. Local patches may contain hidden vertices
  outside H, which are integrated as auxiliary variables in a
  finite partition sum.

The second convention is the one needed to replace BCL's exact
remaining-separator decoder for a finite halo output. The inherited
mass theorem gives the infinite kernel and uniform finite-volume
convergence after raw pins. The construction below agrees with the
finite-volume limit at the stated error; it does not infer mass
for a hard response-conditioned posterior.

## 3. The finite-patch sequential kernel

Choose a deterministic ordering H={x_1,...,x_N}. At step i let
P_i={x_1,...,x_(i-1)} be the previously sampled raw spins. The exact
one-site conditional is

\[
p_i(s\mid s_{P_i})
=K_\infty^{\tau,s_F,h}
       (\sigma_{x_i}=s\mid\sigma_{P_i}=s_{P_i}),
\qquad s\in\{-1,1\},
\tag{BLD3}
\]

or its finite-volume counterpart. Every finite prefix has positive
probability because all unpinned site fields are finite. There is
no uniform lower bound on that probability in this assertion.

For a chosen radius R_i>=1 let

\[
W_i=(S\setminus(F\cup P_i))\cap B_1(x_i,R_i),
\tag{BLD4}
\]

intersected with the hidden volume in the finite-volume convention.
Keep all remaining bonds within W_i. At each v in W_i keep its
actual field h_v and all original fields from adjacent retained
interior spins, initial raw pins, earlier raw output spins, and
the prescribed finite-volume exterior when present. Omit only
bonds from W_i to the remaining unpinned hidden vertices outside
W_i. Thus the hidden-graph boundary of W_i is free; its retained
and pinned fields are not set to zero.

Denote this finite ordinary pair law by pi_i^(R_i). Define

\[
q_i^{(R_i)}(s\mid s_{P_i})
=\pi_i^{(R_i)}(\sigma_{x_i}=s),\qquad
Q_{H,\mathbf R}(s_H)
=\prod_{i=1}^N q_i^{(R_i)}(s_{x_i}\mid s_{P_i}).
\tag{BLD5}
\]

Each factor is a normalized two-point probability, so Q is an
exactly normalized probability kernel by successive summation.
It can be sampled using independent uniforms and these finite
partition sums. The patch contains at most C(R_i+1) cubed lattice
vertices, so direct enumeration is a finite construction. No
polynomial computational-complexity bound is claimed.

All raw retained or earlier pinned neighbors of W_i lie within
ambient distance R_i+1 of x_i. Consequently q_i uses only that
neighborhood of the input record and of the earlier output. The
original/soft fields are needed only on W_i. In particular, no
distant raw separator decoder is an input to BLD5.

## 4. Uniform log-odds localization under every prefix

Fix an arbitrary prefix and abbreviate x=x_i, R=R_i and W=W_i.
Condition the exact remaining model further on its unpinned spins
outside W. Their effect on W is a boundary field d. For each v,

\[
|d_v|\le\Delta\beta_c,
\qquad d_v\ne0\ \Longrightarrow\ |v-x|_1=R.
\tag{BLD6}
\]

If the finite hidden volume ends earlier, there may be fewer such
sites. All initially fixed and earlier raw pins have already been
included in the same local fields in both models. In particular,
d_x=0 for R>=1.

Let G=W\setminus{x}. Pinning sigma_x to s changes the field on
G by a_v(s)=J_vx s at its remaining neighbors. For the two local
models with boundary field d and with free hidden boundary, the
change in their unnormalized one-site log weight is

\[
\Delta_d(s)
=\log Z_G(b+a(s)+d)-\log Z_G(b+a(s)).
\tag{BLD7}
\]

The direct site energy at x is identical and cancels. Two field
interpolations, exactly as in BCL9, give

\[
\begin{aligned}
|\Delta_d(+)-\Delta_d(-)|
&\le\sum_{u,v\in G}|a_u(+)-a_u(-)|\,|d_v|\,
                   \mathcal G_G(u,v)\\
&\le 2\Delta^2\beta_c^2\chi\rho^{R-1}
=\epsilon_R.
\end{aligned}
\tag{BLD8}
\]

Here u is a remaining neighbor of x and v lies on the hidden
outer boundary of the radius-R ball, so their ambient distance
is at least R-1. The deleted-graph covariance envelope and its
row bound cover R=1 as well. Every field along the interpolation
is an ordinary real field, including any unbounded soft-observation
background common to the two measures.

Let theta_d be the log odds of sigma_x in the patch with boundary
d, and theta_0 its free-patch log odds. Equation BLD8 says
|theta_d-theta_0|<=epsilon_R. The exact conditional probability
in BLD3 is a mixture of these patch probabilities over their
actual outside law. The logistic map is increasing, so a mixture
of probabilities with log odds in
[theta_0-epsilon_R,theta_0+epsilon_R] stays in the same interval.
Therefore

\[
\boxed{
\left|
\log\frac{p_i(+\mid s_{P_i})}{p_i(-\mid s_{P_i})}
-\log\frac{q_i^{(R_i)}(+\mid s_{P_i})}
           {q_i^{(R_i)}(-\mid s_{P_i})}
\right|\le\epsilon_{R_i}
}
\tag{BLD9}
\]

for every prefix. This remains valid when one sign is extremely
unlikely. Its proof uses ratios of partition functions before
normalization, rather than a division by that small probability.
The same finite bound passes to the infinite hidden kernel.

## 5. Quadratic relative entropy and exact causal normalization

For a Bernoulli law parameterized by log odds theta, write
A(theta)=log(1+exp theta). Since

\[
A''(\theta)\le1/4,
\tag{BLD10}
\]

the two Bregman formulas for relative entropy imply

\[
D(p_\theta\Vert p_{\theta'})\le(\theta-\theta')^2/8,
\qquad
D(p_{\theta'}\Vert p_\theta)\le(\theta-\theta')^2/8.
\tag{BLD11}
\]

The oscillation of log(p_theta/p_theta') over its two outcomes is
exactly |theta-theta'|. Normalization makes this log ratio straddle
zero, so its absolute value is at most that same number.

Apply these facts to BLD9. The chain rule for the exact and causal
product laws gives both orientations, with their different prefix
averaging laws:

\[
\begin{aligned}
D(P_H\Vert Q_{H,\mathbf R})
 &=\sum_i E_{P_H}
       D(p_i(\cdot\mid s_{P_i})\Vert q_i^{(R_i)}(\cdot\mid s_{P_i}))
 \le\frac18\sum_i\epsilon_{R_i}^2,\\
D(Q_{H,\mathbf R}\Vert P_H)
 &=\sum_i E_{Q_{H,\mathbf R}}
       D(q_i^{(R_i)}(\cdot\mid s_{P_i})\Vert p_i(\cdot\mid s_{P_i}))
 \le\frac18\sum_i\epsilon_{R_i}^2.
\end{aligned}
\tag{BLD12}
\]

The reverse inequality uses that the bound holds for every prefix,
including prefixes produced by the approximate kernel. It does
not replace one prefix law by the other. Thus

\[
\boxed{
\|P_H-Q_{H,\mathbf R}\|_{\rm TV}
\le\min\left\{1,\frac14
                  \left(\sum_i\epsilon_{R_i}^2\right)^{1/2}\right\},
\qquad
\left|\log\frac{dP_H}{dQ_{H,\mathbf R}}\right|
\le\sum_i\epsilon_{R_i}.
}
\tag{BLD13}
\]

This proves BLD2 and permits an explicit spatial allocation of
different local radii. There is no number-of-prefixes penalty
beyond the displayed sum of squared local errors.

For uniform radius and c=-log rho, a TV tolerance delta>0 is paid,
for example, by

\[
R\ge1+c^{-1}
 \left[\log\frac{2\Delta^2\beta_c^2\chi\sqrt{|H|}}
                         {4\delta}\right]_+.
\tag{BLD14}
\]

In contrast, a deterministic multiplicative tolerance delta in
the last line of BLD2 is paid by replacing sqrt(|H|)/(4 delta)
inside that logarithm with |H|/delta. The two uses have different
volume budgets and should not be interchanged.

## 6. A finite-range conditional density with an explicit reference

For fixed input fields let

\[
\alpha_i(s)=\frac{e^{h_{x_i}s}}{2\cosh h_{x_i}}
\tag{BLD15}
\]

be the independent site law containing the original real source
and soft-observation field at x_i. Bounded contributions from raw
neighboring spins are left outside this reference. The free-patch
one-site conditional can be written

\[
q_i^{(R_i)}(s\mid s_{P_i})
=\frac{\exp\{s(h_{x_i}+c_i)\}}
       {2\cosh(h_{x_i}+c_i)},\qquad
|c_i|\le\Delta\beta_c.
\tag{BLD16}
\]

The bound includes all pinned-neighbor fields and the finite-patch
cavity field. For the latter, changing sigma_x from minus to plus
changes the other-spin Hamiltonian by at most twice the sum of
the remaining couplings incident to x; half its log partition ratio
is bounded by that sum. Together with the already pinned neighbors,
the total is at most the sum of all original incident couplings.

Consequently

\[
\log\frac{Q_{H,\mathbf R}(s_H)}{\prod_i\alpha_i(s_{x_i})}
=\sum_i V_i(s_{x_i},s_{P_i\cap B_1(x_i,R_i+1)};
                                  \text{local input}),
\qquad \|V_i\|_\infty\le2\Delta\beta_c.
\tag{BLD17}
\]

For uniform R each allowed support has diameter at most 2R+2,
including its retained raw and observed-field inputs. Thus the
causal approximation has an explicit positive finite-range
conditional density, with a known normalization equal to one.
No uniform-in-R interaction norm is asserted by this representation.

This locality refers to each normalized transition and to the
density factors. Earlier sampled spins can transmit dependence
along a long ordered path. The outputs are not asserted to be
independent at large separation, and a sample at one site need
not be a bounded-radius function of all underlying random seeds.

## 7. Replace the exact remaining-separator halo decoder

Fix a deterministic raw core F with law P_F^tau and its local
free-buffer approximation L_F^tau from BCL. Suppose

\[
e^{-\kappa}L_F^\tau\le P_F^\tau\le e^\kappa L_F^\tau.
\tag{BLD18}
\]

Let H be any finite collection of the remaining separator spins
needed for the requested halo output, disjoint from F. For every
raw core s_F, apply BLD5 to the exact conditional hidden model
with those original spins pinned. Define the fully constructive
core/halo kernel

\[
\widehat K_{F,H}^{\tau}
 (ds_F,ds_H)
=L_F^\tau(ds_F)
       Q_{H,\mathbf R}^{\tau,s_F}(ds_H).
\tag{BLD19}
\]

The core factor and every causal transition are finite-patch
quantities. There is no exact remaining-separator conditional
kernel left in BLD19. If
E_1=sum_i epsilon_(R_i) and E_2=sum_i epsilon_(R_i) squared, then
the exact (F,H) hidden marginal satisfies

\[
\boxed{
e^{-(\kappa+E_1)}\widehat K_{F,H}^\tau
\le (K_\infty^\tau)_{F\cup H}
\le e^{\kappa+E_1}\widehat K_{F,H}^\tau.
}
\tag{BLD20}
\]

There is a stronger unweighted entropy budget. From BLD18 the log
core density ratio has range at most 2 kappa. Interpolating this
log density gives each directed core entropy at most kappa squared/2.
Combining it with the conditional chain bound BLD12 gives

\[
\boxed{
D((K_\infty^\tau)_{F\cup H}\Vert\widehat K_{F,H}^\tau),\quad
D(\widehat K_{F,H}^\tau\Vert(K_\infty^\tau)_{F\cup H})
\le\kappa^2/2+E_2/8.
}
\tag{BLD21}
\]

All constants remain uniform in tau and the raw core state.
Multiplying both kernels by the same exact strong interior marginal
nu_I(d tau) preserves BLD20 and gives the same full forward/reverse
entropy bounds after averaging. Source reconstruction uses its
actual sourced marginal nu_(I,X) and the corresponding real hidden
fields. Soft Gaussian reconstruction keeps its actual retained
spin/observation marginal and uses the zero-source soft posterior
fields when that is the decoder specified by BSO19. Uniformity
over records makes the same construction applicable in either case.

Only the finite input marginal of nu_I needed by the core buffer
and the R_i+1 neighborhoods is used to produce a finite output.
That critical interior marginal is preserved exactly; its analysis
or sampling has not been solved by localizing the decoder.

## 8. Complete positive marks and rare halo restrictions

Let M(s_F,s_H,dt) be a common positive finite output kernel. It
can contain all local response labels, a halo maximality event,
or independent auxiliary randomization, provided every original
spin on which it depends is included in F union H. Applying M
to the measure inequalities BLD20 gives the same multiplicative
bound for the complete marked subkernels.

If a common nonnegative halo weight is also applied and each
nonzero subkernel is normalized, the log-density ratio bound is
at most twice kappa+E_1:

\[
\left|\log\frac{dP^{\rm selected}}{dQ^{\rm selected}}\right|
\le2(\kappa+E_1).
\tag{BLD22}
\]

There is no lower bound on the probability of the selected event
in this statement. Zero-mass output events have the same support
on both sides, by positivity and the common raw support. The
unweighted squared budget BLD21 is not automatically preserved by
such an arbitrary hard restriction; BLD22 is the guaranteed bound.

For a random component geometry the existing sector decomposition
must still be used. Fix its geometry and all needed raw supports
before applying the present comparison, and then sum its positive
subkernels with their existing activity budget. A state-dependent
choice of sites or radii is not substituted into BLD12 without
checking that its ordered conditional construction has the same
specified raw-prefix scope.

### A finite retained history with an ordinary residual posterior

There is a direct extension when the retained geometry is random
but does not impose a hidden hard constraint. Let T be a finite
retained transcript, possibly including independent public
randomness, raw revealed spins, and their chosen sites. Assume
that for almost every transcript t the **true** conditional law of
the remaining spins is an ordinary original separator subgraph
with its stated raw pins, bond deletions, and real fields. This is
the ordinary-posterior property required here; it is not inferred
from the name of a stopping rule or a bad-block certificate.

For example, a finite nonanticipating raw reveal procedure has
this property if every next site and every stopping decision is
measurable from already revealed values and public randomness.
Conditional on those inputs, a consistent transcript then records
only the values of its listed spins. Its decisions place no
additional constraint on any unrevealed spin. A separate algorithm
which changes bonds must identify its actual residual law before
using the subgraph version of the theorem.

For each supplied t, choose a finite output H(t), an ordering and
radii R_i(t), and apply BLD5 to that residual graph. Write P_t for
its true requested marginal and Q_t for this local decoder. With
the **same exact transcript marginal** pi(dt) on both sides,

\[
\begin{aligned}
D\bigl(\pi(dt)P_t\Vert\pi(dt)Q_t\bigr)
&\le\frac18\mathbb E_\pi\sum_{i\le |H(T)|}
                  \epsilon_{R_i(T)}^2,\\
D\bigl(\pi(dt)Q_t\Vert\pi(dt)P_t\bigr)
&\le\frac18\mathbb E_\pi\sum_{i\le |H(T)|}
                  \epsilon_{R_i(T)}^2.
\end{aligned}
\tag{BLD23}
\]

The transcriptwise deterministic log-density bound is
sum_i epsilon_(R_i(t)). Both claims follow by applying BLD12--BLD13
at each t and the entropy chain rule for the shared first marginal.
No lower bound on a transcript's probability is needed. The result
also applies componentwise when the true residual graph splits
into components; conditioning on the transcript then gives the
usual exact pair-model component factorization.

Each transition is local on its supplied residual graph with its
supplied geometry and radius. The law of the adaptive transcript
itself is not asserted to be local, and a globally selected ordering
or radius is not a bounded-radius function of the raw input. An
event inspecting unrevealed spins can violate the ordinary-posterior
property; such a selection has only the separate positive-kernel
comparison BLD22 unless an additional argument is supplied.

## 9. Finite-window consistency and remaining boundary

The construction treats finite output from either a finite ordinary
hidden volume or the unique infinite hidden Gibbs kernel. For a
larger requested window, previous sites outside the smaller window
may become pinned during its ordering instead of being integrated
as local auxiliary spins. The resulting independently constructed
finite-window approximations need not be projectively consistent.
No translation-invariant infinite causal field is inferred from
BLD2.

For any fixed finite output, the local construction and the bounds
are independent of an unobserved distant separator configuration.
The required patch radius is logarithmic in the number of requested
hidden spins and the desired inverse error. In a growing physical
box with polynomially many lattice sites, its physical range
aR tends to zero for a logarithmic choice of R. This does not
alter the exact strong interior marginal or establish its critical
RG closure.

The new result removes the exact remaining-separator decoder from
the **finite-window** lifted reconstruction and supplies a complete
normalized local replacement with forward and reverse entropy
control. Nonzero macroscopic non-Gaussian response, fixed pure-power
normalization, all-law uniqueness and complete conformal covariance
remain outside this decoder theorem.

## Source and derivation record

* [balaban-separator-mass.md](balaban-separator-mass.md), BM2--BM3
  and BM16: the original separator graph's uniform arbitrary-field
  mass and unique infinite conditional kernel, including vertex
  deletion and ordinary raw pins.
* [balaban-core-localization.md](balaban-core-localization.md),
  BCL7--BCL13 and BCL19--BCL21: the two-field relative-weight
  mechanism, localized raw core, and exact remaining-separator
  decoder that is replaced here for finite outputs.
* [balaban-marked-locality.md](balaban-marked-locality.md), ML1--ML6:
  the common deleted-graph envelope and rare-atom-free cross-ratio
  scope. No hard marked posterior is assigned DSS.
* [balaban-soft-channel.md](balaban-soft-channel.md), BSO3--BSO4
  and BSO19: the arbitrary real soft-observation fields and the
  ordinary pair decoder for source generation.

The sequential finite-patch kernel, uniform one-site log-odds
comparison, two directed quadratic entropy bounds, normalized
finite-range density and constructive halo replacement are the
derivations in this note. They are not claimed as literature
novelty, an independent proof audit, or a solution of the original
conformal-limit problem.
