# Surface-fiber compression with a contracting complete tail

Date: 2026-10-29 (UTC). Session-5 exploration, based on
`TheorySwampland/ising-model-cache@56d8b6748f6528c962bb6f63b45124b61c485f04`.
The root `AGENTS.md` and the complete unit `ENTRY.md` were read.
This is an author derivation, not an independent audit, a novelty claim,
or a solution of the original conformal-limit problem.

## 1. Outcome

There is a genuine, repeatedly applicable compression of the complete
strong-core action. It retains a boundary collar of old block variables
and an additive bulk observable, integrates all other old variables,
and keeps every generated interaction. The weak, exponentially local
tail contracts after its newly generated range-one terms are assigned
to the strong core. The logarithm of the number of retained states has an upper bound
whose growth exponent can be made arbitrarily close to the surface-area exponent.

More precisely, fix an exponential-diameter norm exponent `a>0`. There
are a fixed integer `b` and a fixed `epsilon_*>0`, depending only on
`a`, such that the following holds. The input is any finite-alphabet
interaction

\[
H=H_0+W,\qquad \operatorname{range}_\infty H_0\le1,
\qquad \|W\|_a\le\epsilon_*.
\tag{SF1}
\]

The norm is
`||W||_a=sup_i sum_(X containing i) exp(a diam_infinity X)||W_X||_infinity`.
Labelled interactions with the same permitted support are allowed;
record-independent constants are omitted from the norm. All support
projections below act on these specified permitted supports.

The strength of the complete many-spin core and the alphabet size are
unrestricted. In every disjoint `b`-cube retain its thickness-one
boundary layer and its exact total additive observable. The exact
pushforward has a positive product reference and a decomposition

\[
H^{\rm new}=H_0^{\rm new}+W^{\rm new},\qquad
\operatorname{range}_\infty H_0^{\rm new}\le1,
\qquad \|W^{\rm new}\|_a\le\tfrac12\|W\|_a.
\tag{SF2}
\]

The same fixed map construction can therefore be repeated indefinitely.
It does not require a mixing estimate for the retained critical law.
Its small-perturbation estimates concern only the conditional hidden
fibers, which have an exact product law when `W=0`.

If an old site has at most `q` states and carries an integer observable
in `[-N,N]`, the new alphabet obeys

\[
q^{\rm new}\le q^{s_b}(2Nb^3+1),\qquad
s_b=b^3-(b-2)^3=6b^2-12b+8.
\tag{SF3}
\]

For `L_j=b^j`, iteration gives `log q_j=O(L_j^{d_b})`, where
`d_b=log_b s_b`. Given any `eta>0`, one can choose the same sufficiently
large fixed `b` so that `d_b<=2+eta` and the tail contraction both hold.
The additive observable is exact throughout. For the original Ising
spins it can be the total magnetization in each current physical block.

This is a contraction of a weak tail in a moving decomposition: all
new short-range terms remain in the unrestricted strong core. It is
not a contraction of the complete critical action, a bounded-alphabet
renormalization, a fixed-point theorem, or an identification of relevant
and irrelevant critical coordinates.

## 2. Exact block fibers and the retained collar

Use positive site references `rho_i` on finite alphabets `S_i`, and
write

\[
H_0(s)=\sum_X\Phi_X(s_X),\qquad
\Phi_X=0\ \text{if }\operatorname{diam}_\infty X>1.
\tag{SF4}
\]

The uniform core norm is finite, but need not be small. Work first in
a finite union of the blocks

\[
B_z=bz+\{0,\ldots,b-1\}^3,\qquad
\partial B_z=B_z\setminus
\bigl(bz+\{1,\ldots,b-2\}^3\bigr).
\tag{SF5}
\]

For each block define the complete internal core and its normalized
reference law

\[
H_{0,z}^{\rm int}(s_{B_z})
 =\sum_{X\subset B_z}\Phi_X(s_X),\qquad
p_z(ds_{B_z})
 =\frac{e^{H_{0,z}^{\rm int}(s_{B_z})}
             \prod_{i\in B_z}\rho_i(ds_i)}{Z_{0,z}}.
\tag{SF6}
\]

Let `m_i:S_i -> Z` satisfy `|m_i|<=N`. Set

\[
T_z(s_{B_z})=(\tau_z,M_z),\qquad
\tau_z=s_{\partial B_z},\qquad
M_z=\sum_{i\in B_z}m_i(s_i).
\tag{SF7}
\]

An arbitrary further local mark can be included if its alphabet cost
is paid. Write `Y_z=T_z(S_{B_z})`, use the positive pushforward
reference `rho'_z=(T_z)_*p_z` on that actual image, and denote by
`p_z^{eta_z}` the conditional law of `p_z` on the nonempty fiber
`T_z^{-1}(eta_z)`.

Every core support which meets two distinct blocks consists entirely
of their retained collar sites. Indeed, its coordinate diameter is at
most one; crossing a block face then restricts the corresponding
coordinates to the two sites immediately adjacent to that face.
Consequently all cross-block core terms are measurable in the retained
collars. Their projected supports have coarse diameter at most one.
Call their unchanged sum `K(eta)`.

Up to the product of the block constants `Z_(0,z)`, the input law is
therefore exactly

\[
e^{K(\eta)}\prod_z\rho'_z(d\eta_z)
\left[\prod_zp_z^{\eta_z}(ds_{B_z})\right]
\exp\!\left\{\sum_XW_X(s_X)\right\}.
\tag{SF8}
\]

The bracketed conditional reference is a product over all blocks,
even when every block's internal action is very strong. No conditional
ferromagnetism of a fixed-magnetization fiber is asserted or needed.
Such a fiber can have hard internal constraints and negative
correlations. The proof uses only its product structure across blocks
when the perturbation is absent.

The output support is the product of the individual images `Y_z`.
Every combination of marks can be realized by choosing a representative
in each disjoint block. There are no new compatibility zeros between
distinct block marks. Constraints within one mark, such as consistency
between its collar and magnetization, are already included in `Y_z`.
This differs from maps defined on overlapping raw separator faces.

No lower bound on the probabilities `rho'_z(eta_z)` is required. If a
uniform counting reference is preferred, the complete local factor
`log rho'_z` must be restored as a strong one-site potential. Omitting
that factor would change the zero-source model.

## 3. Conditional-product fiber lemma

Here is the needed extension of ST to local fibers. Consider a product
family `prod_z p_z^{eta_z}` in which the hidden state space and its
probability vector depend only on the retained mark at the same site.
Let `V` be any complete interaction on these block states, with

\[
\|V\|_\alpha\le e,\qquad
\alpha=8a,\qquad
K_t=\sup_{n\ge0}(n+1)^3e^{-tn},\qquad
2K_{4a}e\le\tfrac12.
\tag{SF9}
\]

Define the complete relative log partition function

\[
F(V;\eta)=\log E_{\prod_zp_z^{\eta_z}}
                 e^{\sum_JV_J},\qquad
\mathcal L V=\sum_JE_{\prod_{z\in J}p_z^{\eta_z}}V_J.
\tag{SF10}
\]

Each term of `L V` has the same permitted support `J` as its input,
and averaging decreases its supremum norm. In particular

\[
\|\mathcal L V\|_t\le\|V\|_t\quad(t\ge0).
\tag{SF11}
\]

There is an explicit complete interaction representation of
`N(V)=F(V)-L V` such that

\[
\|\mathcal N(V)\|_a\le C_{\rm fib}(a)e^2,
\tag{SF12}
\]

where one sufficient constant is

\[
C_{\rm fib}(a)
 =K_{7a}+4e^{4a}K_{7a}
       \sum_{r\ge1}(2r+1)^3e^{-2ar}<\infty.
\tag{SF13}
\]

These constants do not depend on a fiber's cardinality, probabilities,
internal interaction, or retained mark.

### 3.1 Why ST's proof applies to these constrained fibers

For completeness, the relevant finite argument is recorded here. At
fixed `eta`, the single-site conditional discrepancy caused by changing
hidden site `w` is bounded by

\[
C_{zw}=2\sum_{J\ni z,w}\|V_J\|_\infty,\qquad C_{zz}=0.
\tag{SF14}
\]

The local reference in both compared conditionals is the same positive
probability vector on the same nonempty fiber. Thus the elementary
log-density interpolation used in ST10 applies without regard to
fiber geometry. With `theta=2K_(4a)e`, the weighted row sums satisfy

\[
\sup_z\sum_we^{4a d(z,w)}C_{zw}\le\theta\le\tfrac12,
\qquad
\sup_z\sum_we^{4a d(z,w)}(I-C)^{-1}_{zw}
        \le(1-\theta)^{-1}.
\tag{SF15}
\]

For an observable `f_J`, let `q_J^(r)(eta;t)` be its expectation under
the hidden system restricted to `N_r(J)`, retaining only terms of
`tV` wholly supported there. It depends on the retained record only in
`N_r(J)`, because each reference factor is local at the same site.
The finite coupling comparison from ST13 gives

\[
|q_J(\eta;t)-q_J^{(r)}(\eta;t)|
 \le \frac{2te}{1-t\theta}|J|\|f_J\|_\infty e^{-4ar}.
\tag{SF16}
\]

To see the spatial factor, terms leaving `N_r(J)` create discrepancy
at a hidden site `w` bounded by
`te exp[-8a d(w,N_r(J)^c)]`. Combine this with the weighted resolvent
in SF15 and `osc_z(f_J)<=2||f_J||`. This is the same finite comparison
as ST15--ST16, with retained-support enlargement `R=0`.

Use the exact identity `F(V)=sum_J int_0^1 E_(eta,tV) V_J dt` and
telescope the radii. For the nonlinear radius-zero term subtract
`E_(prod p) V_J`; comparison with the product system gives its bound
`e |J| ||V_J||`. For the radius-`r>=1` terms, integrating SF16 yields

\[
\|\Psi_{J,r}\|_\infty
 \le\frac{2e}{1-\theta}|J|\|V_J\|_\infty
                         e^{-4a(r-1)}.
\tag{SF17}
\]

Their permitted supports are `N_r(J)`, of diameter at most
`diam J+2r`. If a fixed retained site belongs to `N_r(J)`, the old
support meets its radius-`r` ball. Sum first over a site in that ball,
whose size is at most `(2r+1)^3`, and use

\[
\sum_{J\ni z}|J|e^{a\operatorname{diam}J}\|V_J\|
 \le K_{7a}\|V\|_{8a}.
\tag{SF18}
\]

The radius-zero contribution is at most `K_(7a)e^2`. SF17, the support
diameter bound, and `theta<=1/2` give the series in SF13 for the other
radii. This proves SF12. The telescope is exact in finite volume;
no powers of `V` have been discarded.

The same argument gives the usual controlled representation of
differences for a fixed fiber family. No claim is needed here that
subtracting two separately selected output representations and
projecting each onto its far part is a contraction. The iteration
below concerns a single explicitly constructed trajectory.

## 4. Grouping and the one-step tail estimate

Let `pi_b(X)` denote the set of blocks meeting a fine support `X`.
For `d=diam X` and `D=diam pi_b(X)`,

\[
D\le1+d/b,\qquad
D\ge2\ \Longrightarrow\ d\ge b+1.
\tag{SF19}
\]

Group the full weak interaction by its coarse permitted support:

\[
\bar W_J=\sum_{X:\,\pi_b(X)=J}W_X.
\tag{SF20}
\]

It remains a function of the full hidden block configurations until
the fiber integration is performed. For `b>=16`, the rooted-support
count and SF19 give

\[
\|\bar W\|_{8a}
 \le D_b\|W\|_a,\qquad D_b=e^{8a}b^3.
\tag{SF21}
\]

Indeed, `e^(8aD)<=e^(8a)e^((8a/b)d)<=e^(8a)e^(ad)`; a coarse root
block contains `b^3` possible old roots. This bound is deliberately
loose, but its constant is fixed for the entire iteration.

The exact compressed action relative to `prod rho'_z` is

\[
K+\mathcal L\bar W+\mathcal N(\bar W).
\tag{SF22}
\]

Use the explicit labelled representation in Section 3. Assign every
term of coarse permitted diameter at most one to the new core, and
put all terms of larger permitted diameter into the new remainder.
This assignment is an exact identity of complete actions. It also
specifies the representation used for the estimates.

The far part of the linear term is much smaller than SF21. Its
supports do not expand under the conditional product average, so

\[
\begin{aligned}
\|P_{>1}\mathcal L\bar W\|_a
&\le\kappa_b\|W\|_a,\\
\kappa_b
&=e^a b^3\exp\{-(a-a/b)(b+1)\}.
\end{aligned}
\tag{SF23}
\]

For each term in this sum, SF19 gives `d>=b+1`, and

\[
e^{aD}\le e^a e^{(a/b)d}
 \le e^a e^{-(a-a/b)(b+1)}e^{ad}.
\tag{SF24}
\]

Rooting inside the `b^3` sites of a block proves SF23. Importantly,
the nonlinear term is not assigned this geometric gain. Its complete
norm is simply bounded by SF12 and SF21. Thus

\[
\boxed{\quad
\epsilon^{\rm new}
 \le \kappa_b\epsilon
       +C_{\rm fib}(a)D_b^2\epsilon^2,
\qquad \epsilon=\|W\|_a.
\quad}
\tag{SF25}
\]

Since `kappa_b -> 0`, choose a fixed `b>=16` with `kappa_b<=1/4`.
For example take any such `b` and then set

\[
\epsilon_*=
\min\left\{
\frac{1}{4K_{4a}D_b},\,
\frac{1}{4C_{\rm fib}(a)D_b^2}
\right\}.
\tag{SF26}
\]

The first condition permits the fiber lemma; the second and SF25
give `epsilon^new<=epsilon/2`. This proves SF2. No microscopic
critical estimate or condition on the core norm enters this choice.

The unrestricted core remains finite at every finite step. Relative
to the new positive product reference, a coarse bound for its explicit
nonconstant interaction representation is

\[
\|H_0^{\rm new}\|_0
 \le b^3\|H_0\|_0+b^3\epsilon
              +C_{\rm fib}(a)D_b^2\epsilon^2.
\tag{SF27}
\]

The internal core is already in `rho'_z`; the first term bounds the
remaining cross-block core. The linear term has norm at exponent zero
at most `b^3 epsilon`, and the nonlinear term is bounded by SF12.
This estimate does not control the logarithms of the new reference
probabilities. There is no uniform bound on the complete strong law.

## 5. Iteration and information cost

Repeat exactly the construction with the same `a,b,epsilon_*`. The
new site reference can be arbitrarily strong; this is allowed by the
next fiber step. At each stage the current core has range one. Thus

\[
\epsilon_j\le2^{-j}\epsilon_0,
\qquad N_j=N_0b^{3j}.
\tag{SF28}
\]

The mark SF7 has at most `q_j^(s_b)` collar possibilities and at most
`2N_0 b^(3(j+1))+1` total-observable values, proving

\[
\log q_{j+1}\le s_b\log q_j
                      +\log(2N_0b^{3(j+1)}+1).
\tag{SF29}
\]

If `N_0>=0`, solving this recursion gives the explicit envelope

\[
\log q_j\le s_b^j\left[
\log q_0+\frac{\log(2N_0+1)}{s_b-1}
                +\frac{3s_b\log b}{(s_b-1)^2}\right].
\tag{SF30}
\]

The harmless last term can be omitted when all payloads are identically
zero. Since `s_b<=6b^2`, the exponent

\[
d_b=\frac{\log s_b}{\log b}\le2+\frac{\log6}{\log b}
\tag{SF31}
\]

can be made at most `2+eta` for any prescribed `eta>0`, while enlarging
`b` also makes SF23 smaller. The corresponding smallness threshold is
then fixed, although potentially very small.

This is an alphabet bound, and hence also an upper bound on actual
record entropy under any probability law. It does not state that the
record has bounded entropy per coarse site, bounded dimension, or a
uniformly evaluable local reference. Exact computation of the fiber
weights can still require exponential work.

A fixed finite collection of integer-valued additive observables can
be retained in the same way. Their alphabet costs multiply; provided
their ranges grow at most exponentially in `j` (polynomially in
`L_j`), they change the constant in SF30 rather than its exponent.
Exact finite-degree polynomial moments of original Ising spins fit
this rule, using local monomial coordinates and the integer binomial
change of origin when blocks are combined. Arbitrary infinitely precise
real low-mode values need not
fit it: they can encode the full microscopic configuration.

## 6. Exact source and pressure information

For any block-constant source coefficients `h_z`,

\[
\sum_z h_z\sum_{i\in B_z}m_i(s_i)
       =\sum_z h_z M_z(T_zs).
\tag{SF32}
\]

The source is measurable in the output mark. Consequently the same
zero-source compression commutes exactly with all such real source
tilts. Its global conditional decoder is also unchanged by these
tilts, because the tilt is constant on each complete output fiber.
No source-dependent replacement of the boundary law is required.

For a finite aligned volume, the normalized partition functions obey

\[
\frac{Z_{\rm old}(h\circ\pi_b)}{Z_{\rm old}(0)}
 =\frac{Z_{\rm new}(h;M)}{Z_{\rm new}(0)}.
\tag{SF33}
\]

Here the old source at site `i in B_z` couples to `m_i`, while the new
source at `z` couples to `M_z`. All mixed moments of these block totals
are therefore exact. When the corresponding homogeneous pressures
exist, their pressure increments satisfy

\[
p_{\rm old}(h)-p_{\rm old}(0)
   =b^{-3}\bigl[p_{\rm new}(h;M)-p_{\rm new}(0)
        \bigr].
\tag{SF34}
\]

The zero-source normalization constants removed in SF6 are independent
of these fields and cancel in SF33. They must be retained if absolute
unnormalized partition functions are being compared.

After `j` steps starting directly with the original Ising spins,
`M_z` is exactly the total of all original spins in the physical
`L_j`-cube. Thus SF33 covers the full physical magnetization, not just
a sparse representative spin. It imposes no field normalization and
does not by itself compare arbitrary smooth continuum sources to
piecewise-constant ones. Fixed-power normalization, non-Gaussian
response and a full distributional scaling limit remain separate.

## 7. Actual Ising entry and the sharper unperturbed benchmark

### 7.1 Direct critical nearest-neighbor input

Take `H_0=beta_c sum_(x~y) sigma_x sigma_y` on the original microscopic
lattice, the uniform spin reference, and `W=0`. The construction applies
immediately, at the prescribed critical point and also at any other
finite temperature. It gives exact compression of the actual full
critical law and its block-magnetization source experiments.

More substantially for a stable action class, the same theorem applies
to `H_0+Q` for every arbitrary real complete many-spin perturbation with
`||Q||_a<=epsilon_*`. Such a perturbation need not have a ferromagnetic
pair representation. Its complete tail satisfies SF28. This is the
robust statement beyond the bare finite-range Markov factorization.

For the unperturbed nearest-neighbor model there is a sharper exact
benchmark. At a physical block side `L`, retain just its full
microscopic boundary trace and its magnetization. All original
cross-block edges depend on these boundary traces; all internal edges
are in the one-block reference. Consequently

\[
q_L\le2^{L^3-(L-2)^3}(2L^3+1),\qquad L\ge2.
\tag{SF35}
\]

This exact `exp(O(L^2))` representation can be nested: the outer
microscopic boundary of a larger block is extractable from the
constituent boundary records, and its magnetization is the sum of the
constituent magnetizations. Its source preservation is exact.

The stable general construction above retains the whole old state on
its coarse collar, not just an old state's physical outward trace.
This is necessary for its stated unrestricted class: a newly absorbed
short-range interaction can depend on arbitrary components of an old
state, including its bulk magnetization. Such dependence need not be
measurable in the outer microscopic trace of a later larger block.
Therefore SF35 is a sharper special-orbit benchmark, while SF30 is
the general stable bound proved here. Neither bound is claimed optimal
for all possible compression schemes.

### 7.2 The actual separator-generated action

The BIL/ST29 input, which first integrates the original separator and
retains complete cell interiors, has

\[
\|W_m\|_a\le C_0m^3e^{-cm},\qquad
\operatorname{range}H_{{\rm core},m}\le1.
\tag{SF36}
\]

For any fixed `a,b` chosen above, all sufficiently large `m` satisfy
the threshold SF26. Thus the new compressed iteration is available for
arbitrarily many steps from that actual nonzero-remainder action, and

\[
\epsilon_j\le2^{-j}C_0m^3e^{-cm}.
\tag{SF37}
\]

There is also an immediate exact first compression before the generic
iteration. Write `n=m-1`. Once the separator has been summed, every
generated cross-cell factor depends on a retained interior only through
its microscopic inner boundary, of size `n^3-(n-2)^3`. The remaining
original internal Ising bonds are one-cell terms. Retain that inner
boundary and the cell's exact interior magnetization, and absorb the
internal Ising law into the one-cell reference. This gives

\[
q_0\le2^{n^3-(n-2)^3}(2n^3+1)
\tag{SF38}
\]

instead of `2^(n^3)`, without changing the generated complete
cross-cell interaction or its weak-tail bound. A representation of the
cross-cell factors measurable in these traces follows directly from
the separator sum. Equivalently, project any representation of their
trace-measurable sum by a sitewise conditional expectation fixing the
traces; supports and supremum bounds do not increase.

In this BIL application the retained additive observable is the sum
over the cell interiors. Separator spins were already integrated out.
Their magnetization is not automatically included in SF32--SF34; an
additional exact source kernel would be needed for it. The direct
microscopic construction in Section 7.1 does preserve the full physical
magnetization.

## 8. Infinite-volume scope and the remaining problem

For each full retained record, the conditional hidden fiber system
satisfies SF15. Finite hidden-volume kernels therefore converge locally
and uniformly in the record, independent of hidden boundary conditions.
The radius telescope defines finite-cylinder output potentials with
the absolutely summable majorants used above. Their finite relative
energies are the limits of the exact finite relative partition ratios.
Applying the original DLR equation and then the local block map shows
that the pushforward of any input Gibbs state has this output
specification. This is the same relative-energy argument as ST5.1;
it does not posit an infinite-volume density or uniqueness of the
retained state.

At every finite iteration depth the output alphabet is finite and the
core norm finite. The estimates therefore justify each next finite
step. They do not establish convergence of the sequence of growing
alphabets, core references, or critical measures as `j -> infinity`.

The new interface has three simultaneous properties: an exact complete
zero-source action, a repeatedly contracting distant remainder, and
an explicit reduction from volume to near-surface logarithmic alphabet
cost while preserving a genuine bulk source coordinate. This avoids
the raw-anchor obstruction by keeping enough boundary information to
support the strong interaction. The cost is an unbounded family of
strong local variables and local reference weights. Removing that
surface record while controlling the entire action, or identifying
its surviving critical modes with scale-stable amplitudes, remains
unproved. No non-Gaussian conformal scaling limit follows from the
tail contraction.

The companion [boundary-information-barrier.md](boundary-information-barrier.md)
shows that exact reconstruction of every microscopic boundary-conditioned
Ising block law requires an alphabet exponential in its surface area.
It also gives a positive area lower bound for the actual information
across the interface. Those statements explain why the surface record
cannot be replaced by a subarea code while demanding the same complete
kernel reconstruction. They do not exclude an irreversible coarse
observable with a separately controlled local action.

## Source and derivation record

* [strong-core-decimation.md](strong-core-decimation.md), ST9--ST21 and
  ST31--ST36: finite hidden-system comparison, radius telescope,
  complete nonlinear remainder and infinite-volume relative energies.
  Section 3 above supplies the required local-fiber extension rather
  than assigning a mixing property to constrained Ising fibers.
* [local-core-absorption.md](local-core-absorption.md): complementary
  exact short-range reassignment for the sparse/dense deletion map.
  The present proof uses the explicit SF23/SF25 estimates for a
  different compression map; it does not infer alphabet control from
  deletion alone.
* The prior session-2 BIL construction, as recorded in ST29 and its
  source references, supplies SF36. Its actual complete interaction
  and microscopic variables are retained in Section 7.2.
* The latest session-2 component-weight, local-fiber and response-code
  notes distinguish source coding from complete raw-collar integration.
  Their exceptional-set estimates are not used or reproved here.

The collar support identity, conditional-product compression,
linear-far/quadratic-tail estimate, indefinitely iterable alphabet
bound, and exact block-source identities are the finite derivations
of this note. No external critical exponent or quantitative critical
mixing theorem is assumed.

