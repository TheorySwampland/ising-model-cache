# A stationary predictable cover with finite-component disintegration

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`15b515e7baef229dc48c925aa722bb5cb84227ca`; the complete unit ENTRY
was read again. The unit's preceding batch is `7300a13`. These are
author derivations, without independent review or a solution of the
original conformal-limit problem.

## 1. Outcome and exact global object

The finite predictable reveal protocol of BAR has a global version
with a deterministic finite number of local rounds. It reveals entire
raw ownership blocks in a periodic coloring, certifies cells from
their current cut-buffer risk, and permanently freezes the remaining
spins in a certified buffer. All original open-cell interior spins
are retained throughout.

The resulting transcript is a finite-range function of the original
block configuration. Its certificates have the same depth-free joint
bound as BAR. Under an explicit smallness condition, all selected
covered components are finite almost surely. Every original bad flag
is covered, and every still-hidden separator spin belongs to one of
these components.

Conditional on the **one global transcript**, the hidden law is exactly
a countable product of finite ordinary Ising kernels, with all actual
raw fields. The proof uses finite-component DLR identities and the
raw-pin invariance of the transcript. It does not identify an infinite
adaptive-history posterior by assertion. This constructs an exact
global disintegration whose finite marginals are projectively
consistent.

A uniform independent color phase gives coarse-translation stationarity.
The transcript still retains the actual strong interior and revealed
separator law; no compression or product approximation of that law
is made.

## 2. Fixed geometry and constants

Use the original critical state `mu`, separator ownership blocks
`S_z`, open interiors `Q_z`, and six-face inputs `Gamma_z` from CW/BAR:

\[
m=n+1,\quad n\ge2,\qquad
\Sigma_m=\bigcup_zS_z,\qquad
\Gamma_z\subset S_z\cup S_{z+e_1}\cup S_{z+e_2}\cup S_{z+e_3},
\qquad
|S_z|=w_n=m^3-(m-1)^3\le3m^2.
\tag{BSC1}
\]

All chart parameters are common and fixed. The original zero-source
bad flag `b_z=b_z(sigma_Gamma_z)` is unchanged. The imported joint
bound is

\[
\mu\{b_z=1\ \forall z\in I\}\le q^{|I|},
\qquad q=(\sqrt2e^{-K/8})^{1/64}<1.
\tag{BSC2}
\]

Conditioning on all original interior spins gives the massive
separator pair graph, including after additional raw pins. Retain
the explicit constants

\[
\chi=105,\quad \rho=2895/2956,\qquad
\epsilon_n=432\beta_c^2\chi n^2\rho^{m-2},\qquad
\eta_{n,r}=432\beta_c^2\chi n^2\rho^{mr-2}.
\tag{BSC3}
\]

Fix an integer buffer radius `r>=1` and a threshold `0<delta<1`.
The local buffer of a center `z` is

\[
U_z=\bigcup_{u\in N_r^\infty(z)}S_u.
\tag{BSC4}
\]

At any partial raw record, the risk `ell_z` is the probability of
the same original flag `b_z=1` in the ordinary hidden kernel on the
unrevealed spins of `U_z`. It keeps fields from the original interior
spins and from raw separator pins **inside** `U_z`, and omits every
separator edge crossing out of `U_z`, including edges to already
revealed outside spins. This is exactly BAR6's cutting convention.
The risk is computed from known data; no unseen bad/good flag is
observed to make a certification decision.

## 3. A finite-round local schedule on the whole lattice

Set

\[
L=2r+3,\qquad T=L^3.
\tag{BSC5}
\]

Fix a bijection from the residue classes in `{0,...,L-1}^3` to
rounds `1,...,T`. A phase `phi` chooses the color of ownership block
`z` from `z+phi modulo L`. The phase is initially fixed; it may later
be sampled uniformly and retained as part of the record.

Initially every separator block is hidden and all original interior
spins `tau` are retained. At scan zero, certify every center whose
local risk is at least `delta`, and freeze every still-hidden block
in its radius-`r` buffer.

For each round `t=1,...,T`, perform these two operations:

1. Reveal the complete raw spin vector of every ownership block of
   color `t` that has not already been frozen.
2. Scan every uncertified center using the new raw record. Certify
   every center whose cut-buffer risk is at least `delta`, and
   freeze the union of their still-hidden buffered blocks.

The scan after round `T` is mandatory, including centers whose
buffers now contain no hidden spins. Empty freezes are allowed.
The scans reveal no spin and change no local risk, so simultaneous
certification within a scan is unambiguous. A frozen block is never
revealed later. Because reveals are whole ownership blocks, every
block is either entirely revealed or entirely hidden at termination.

Each round contains infinitely many blocks, but the definition is
pointwise local. A buffer contains at most one block of a given
color. Newly certified centers whose risk changes because of a
revealed block lie within coarse radius `r` of that block; their
freezes reach radius at most `2r`. Distinct blocks of one color have
distance at least `L>2r`. Thus, in a finite window, that batch can
also be serialized into atomic raw-block queries without a new
freeze affecting another query in the same batch. The finite BAR
argument applies to these ordinary raw-vector queries just as to
single-spin queries: they only add raw pins.

Let

\[
c_z\in\{0,1,\ldots,T,\infty\}
\quad\text{be its certification scan},\qquad
v_z\in\{1,\ldots,T,\infty\}
\quad\text{be its raw-block reveal round}.
\tag{BSC6}
\]

The full transcript `mathcal R` contains `phi`, every original
interior spin, the two time fields, and the raw `S_z` spin vector
exactly when `v_z<infinity`. The certificate set and hidden set are

\[
C=\{z:c_z<\infty\},\qquad
H=\bigcup_{z:v_z=\infty}S_z.
\tag{BSC7}
\]

## 4. Local transcript verification and deterministic stabilization

The time fields make the complete transcript locally verifiable.
If `t(z)` is the color round of `z`, its reveal rule is

\[
v_z=t(z)
\quad\Longleftrightarrow\quad
\nexists a\in N_r^\infty(z)\text{ with }c_a<t(z).
\tag{BSC8}
\]

Otherwise `v_z=infinity`. For each scan `t`, its visible raw blocks
are exactly those with `v_u<=t`. The certificate time is the first
scan whose cut-buffer risk, computed with those raw pins, is at
least `delta`; if no such scan occurs it is infinity. Pins outside
the local buffer are omitted in computing that risk.

These constraints use time fields and visible values inside radius
`r`, and retained interior spins inside radius `r+1`. Thus the
admissibility constraints have coarse radius at most `r+1` in the
transcript variables. They involve no hidden-spin value. They
determine the whole finite-round replay, not merely its last mask.

The coding radius as a function of the original input is larger.
Use the full original block variable consisting of `Q_z` and `S_z`
spins. The initial risk has radius `r+1`; the initial frozen mask
has radius at most `2r+1`. If all current masks and values have
input radius `R`, the next reveal has radius at most `R`, its
certificate scan at most `R+r`, and the new freeze mask at most
`R+2r`. Induction proves the deterministic bound

\[
\boxed{
R_{\rm dep}=2r(T+1)+1=2r\bigl((2r+3)^3+1\bigr)+1.
}
\tag{BSC9}
\]

Every transcript entry at `z` is determined by the original block
input in `N_(R_dep)^infinity(z)` and the phase. In particular this
is `O(r^4)` coarse radius, with no factor proportional to the number
of microscopic spins in an ownership block.

For a finite collection of target transcript entries `W`, choose a
finite ownership box `V` containing `N_(R_dep+r+2)^infinity(W)`.
Run the finite protocol on separator spins of `V`, initially retaining
the raw exterior, and scan targets whose radius-`r` buffers lie in
`V`. The preceding finite-round dependency induction shows that
its transcript on `W` agrees exactly with the global one. This
agreement is pointwise for every original spin configuration, not
only in probability. Boundary artifacts cannot reach the specified
dependency cone.

The global transcript is therefore defined directly as a local map.
Finite-volume stabilization is used to transfer finite estimates;
the finite box protocols themselves are not asserted to be
projectively identical before their boundary collars are included.

## 5. Global certificate tails and coverage

At every certification, the center's local risk becomes permanently
constant: no still-hidden spin inside its buffer is subsequently
revealed, and the risk ignores every crossing separator edge.
In the finite stabilized protocol, conditional histories are
ordinary raw pins. BCL then makes the actual posterior bad
probability of a certified cell at least `delta exp(-eta_(n,r))`.
ML's same-parity lower factorization and the original joint bound
(BSC2) give BAR10--BAR12 unchanged for atomic block queries.

By the exact stabilization of any finite set of certificate entries,
the global certificate field satisfies

\[
\boxed{
\mu(I\subset C)\le Q^{|I|},\qquad
Q=\left(qe^{\epsilon_n+\eta_{n,r}}/\delta\right)^{1/8}<1,
\qquad
\mu(z\in C)\le\pi:=\min\{1,qe^{\eta_{n,r}}/\delta\}.
}
\tag{BSC10}
\]

The estimates are uniform over the fixed phase. A random phase can
therefore be averaged without a further factor. No infinite
adaptive posterior is used to prove (BSC10).

Every unexposed ownership block was frozen before its own scheduled
round, so

\[
H\subset\bigcup_{a\in C}U_a.
\tag{BSC11}
\]

If an original target cell `z` has distance greater than `r+1` from
all certificates, its whole face input `Gamma_z` misses that frozen
union. Every spin in its flag was revealed. If `b_z` were one, its
terminal cut-buffer risk would be one and the last mandatory scan
would certify it, even if the freeze were empty. Hence the pathwise
coverage is global:

\[
\boxed{\{z:b_z=1\}\subset N_{r+1}^\infty(C).}
\tag{BSC12}
\]

This remains true for every completion of the hidden spins consistent
with the transcript. Outside the cover, goodness is already a
function of raw retained values; it is not a constraint placed on
unseen spins.

For any finite coarse window `W`, the elementary singleton bound
also gives

\[
\mathbb E_\mu|H\cap U_W|
\le w_n|W|(2r+1)^3\pi.
\tag{BSC13}
\]

## 6. Finite covered components almost surely

Put `s=r+1`. Join certificate centers at coarse `ell^infinity`
distance at most `2s+2`. For each maximal connected center set `A`,
define its covered domain `D_A=N_s^infinity(A)`. Set

\[
v=(2s+1)^3,\qquad
\zeta=(vQ)^{1/v}(1+v^{-1}-Q),\qquad
\vartheta=-\log\zeta
\ge\frac{-\log Q-\log v-1}{v}.
\tag{BSC14}
\]

Assume `vQ<1` and

\[
\boxed{\vartheta>2\log124.}
\tag{BSC15}
\]

Every finite witness-generated domain `D=N_s(A)` has at least
`|D|/v` certified centers inside it. Expanding the positive generating
polynomial of their number using (BSC10), then taking its argument
`(vQ)^(-1)`, gives

\[
\mu\{D\text{ has such a certificate witness}\}\le\zeta^{|D|}.
\tag{BSC16}
\]

This counts every possible center witness, rather than selecting
one in advance. Such domains are connected in the coarse graph of
`ell^infinity` radius two, whose degree is 124. At most
`124^(2(d-1))` domains of size `d` through a specified root occur in
that graph. Therefore

\[
\mu\{\exists\text{ witness domain }D\ni z,\ |D|\ge k\}
\le
\frac{\zeta(124^2\zeta)^{\max\{k,v\}-1}}
{1-124^2\zeta}.
\tag{BSC17}
\]

An infinite center component through `z` would contain finite
connected center subsets through `z` of arbitrarily large size.
Their buffered domains witness the event in (BSC17) for arbitrarily
large `k`. Its probability is zero under (BSC15). A countable union
over roots proves that all center components, and all covered
domains, are finite almost surely.

Distinct covered domains have coarse distance at least three. The
hidden spins belonging to `D` are

\[
H_D=H\cap U_D.
\tag{BSC18}
\]

Each `H_D` is finite, and no original nearest-neighbor edge joins
two different hidden regions `H_D`. Empty regions are allowed.
Every hidden spin belongs to one of them by (BSC11). As in BCF/BAR,
the simultaneous actual-record domain bound is

\[
\mu\{D_1,\ldots,D_k\text{ are selected domains}\}
\le\zeta^{\sum_i|D_i|}
\tag{BSC19}
\]

for specified pairwise disjoint finite domains. It uses one joint
certificate moment bound, not independent selected components.

## 7. The global transcript has a raw-pin fiber

Fix a phase and an original configuration with transcript `R` and
hidden set `H`. Change arbitrarily the separator spins in `H`, while
holding all interior and revealed separator spins fixed. The entire
transcript remains unchanged.

To prove this, induct over its finite number of rounds. Initial
risks use only interior spins, so the first certificates and freezes
are unchanged. At a later round, equal previous transcripts choose
the same blocks to query. Every such block is outside the original
terminal hidden set, so its raw values were held fixed. The new
visible record, risks and certification decisions are consequently
identical. This induction applies simultaneously at every site;
it does not enumerate infinitely many queries in one round.

Thus, conditional on a feasible transcript, every assignment of
the unqueried spins is algorithmically feasible with that same
transcript. There is no unseen hard good-halo or maximality
condition. Conversely, two configurations with the same transcript
agree on all interior and revealed spins, and differ only on `H`.
The transcript fiber is exactly the corresponding raw-pin fiber.

This invariance alone is not used to assert an infinite Gibbs
posterior. The next section proves the conditional law through
finite selected components.

## 8. Finite-component DLR proof of the exact conditional law

All record spaces here are countable products of finite spin/time
alphabets, together with the finite phase, so regular conditional
laws exist. Let `D` be a specified finite coarse domain and let
`V subset U_D` be a specified possible hidden set. Consider the
record event

\[
E_{D,V}=\{D\text{ is a selected domain and }H_D=V\}.
\tag{BSC20}
\]

On this event `V subset H`. By the raw-pin fiber property, changing
the spins of `V` arbitrarily preserves the entire record and the
event. Since `V` is finite, `1_(E_D,V)` is measurable with respect
to all original spins outside `V` and the phase. For every bounded
record-measurable function `F(R)`, the product `F(R)1_(E_D,V)` is
outside-`V` measurable for the same reason. This is the required
finite stopping-set property.

Apply the original finite-volume DLR equation on the deterministic
spin set `V`. Its pair kernel conditions on all spins outside `V`.
On `E_D,V`, every neighbor outside `V` is retained in the transcript:
interior spins are always retained, and any hidden separator neighbor
would have to belong to the same `H_D=V`, since distinct covered
domains have no joining edge. Thus that finite kernel is a function
of `R` alone. Call it `K_(R,D)`; it is explicitly

\[
K_{R,D}(s_V)=\frac1{Z_{R,D}}
\exp\left\{
\beta_c\sum_{\substack{\{x,y\}\subset V\\x\sim y}}s_xs_y
+\beta_c\sum_{\substack{x\in V,y\notin V\\x\sim y}}
s_x\sigma_y(R)\right\}.
\tag{BSC21}
\]

No boundary sum in this formula includes an unknown spin from a
different component. The empty set has its unit probability kernel.
All complete many-spin output dependence generated by this finite
integration is retained.

For every bounded function `f` of the spins of `V`, DLR now gives

\[
\mathbb E_\mu[F(R){\bf1}_{E_{D,V}}f(\sigma_V)]
=\mathbb E_\mu[F(R){\bf1}_{E_{D,V}}K_{R,D}(f)].
\tag{BSC22}
\]

This proves the claimed conditional law on that event, without
conditioning directly on an infinite adaptive history.

For any specified finite list of selected domains and possible
hidden sets, repeat the argument on their finite union. Its DLR
kernel factors because there are no edges between the hidden
regions; every boundary neighbor remains record-measurable. Hence
the conditional joint law is the product of their finite kernels.
There are only countably many finite domains, hidden subsets and
spin cylinder tests. The identities can therefore be imposed on
one full-measure set of transcripts.

## 9. One projectively consistent global disintegration

For a transcript in that full-measure set, let `mathcal D(R)` be its
countable family of finite covered domains. Define

\[
\boxed{
\mathcal K_R=
\delta_{\text{recorded original spins}}
\otimes\bigotimes_{D\in\mathcal D(R)}K_{R,D}.
}
\tag{BSC23}
\]

The hidden supports are disjoint and exhaust `H`, so this countable
product is a well-defined probability measure on the full original
spin field with the retained values fixed. It does not depend on
an enumeration of the components. Its cylinder probabilities are
measurable functions of the transcript: partition into the countably
many possible finite component configurations meeting the cylinder,
and use (BSC21) on each such event.
By the raw-pin fiber property, every completion generated by this
decoder has the same transcript `R`; the geometry is not resampled
or invalidated by choosing the hidden spin values.

Let `nu_R` be the exact pushforward of the original law, including
the independent phase when one is used. Section 8 identifies every
finite cylinder conditional expectation with (BSC23). Therefore

\[
\boxed{\mu=\int\mathcal K_R\,\nu_R(dR)}
\tag{BSC24}
\]

as a law of original spins; the phase can be retained jointly or
forgotten afterward. This is one global disintegration. All finite
spin marginals are restrictions of the same decoder measure and
are exactly projectively consistent.

Any complete response output is obtained by pushing this full law
forward. A single-cell original mark can touch at most one hidden
region because its support lies in neighboring ownership blocks;
its retained input is supplied by the transcript. An output spanning
several components must instead be applied to their full product.
No independence of arbitrary derived outputs is asserted.

The record marginal `nu_R` is the actual, generally strong law of
the original interiors, revealed separator spins and transcript.
Neither (BSC23) nor (BSC24) replaces it by a chosen reference law.

## 10. Stationarity, scope and provenance

For a fixed phase the rule is equivariant under coarse translations
by `L Z^3`. Sample `phi` uniformly from `{0,...,L-1}^3`, independently
of the original state, and include it in the transcript. Under a
coarse shift by `a`, shift the phase accordingly modulo `L`. Because
the input Ising state is translation invariant and the phase is
uniform, the resulting joint original-spin/transcript law and
selected cover are invariant under all coarse translations. The
conditional product specification transforms covariantly with
these shifts. No microscopic translation invariance across the
fixed separator offset is claimed here.

The smallness condition (BSC15) can be achieved with the previous
balanced threshold `delta=sqrt(q)`. At fixed `r`, `Q` tends to zero
as `K` grows. An explicit growing choice is also available. Fix
`Theta>2log124`, use `K_n=kappa log n+K_0` with fixed `kappa>0`, and
for all sufficiently large `n` set

\[
r_n=\left\lfloor\frac12
\left(\frac{\kappa\log n}{16384\Theta}\right)^{1/3}
-\frac32\right\rfloor\ge1,
\qquad
v_n=T_n=(2r_n+3)^3.
\tag{BSC25}
\]

Then `-log Q_n=kappa log n/8192+O(1)`, while
`v_n/log n` tends to `kappa/(16384Theta)`. The lower bound in
(BSC14) tends to `2Theta`, so (BSC15) holds eventually. Moreover
`r_n^3` is asymptotic to `kappa log n/(131072Theta)`, the number of
rounds is `O(log n)`, and the deterministic transcript radius is
`O((log n)^(4/3))`. These choices concern a finite local record map
and an almost surely finite conditional component representation,
not a critical RG closure.

The substantive new step is the global construction and its exact
finite-component conditional-law proof. Quantitative local decoding
and finite-window approximation errors may now be attached to the
single product kernel (BSC23). They require their own estimates;
none are silently inserted into this exact disintegration.

The imported inputs are the finite predictable protocol and its
joint certificate bound in
[balaban-adaptive-reveal.md](balaban-adaptive-reveal.md), the
witness-counted component estimate in
[balaban-buffered-component.md](balaban-buffered-component.md),
and their stated massive-separator/local-risk provenance. The
finite-round coloring, local transcript equations, stabilization,
raw-pin fiber argument, finite-component DLR proof and stationary
global product above are derived here. No independent certificate,
infinite adaptive-posterior theorem, or new public Ising theorem
is asserted. The original non-Gaussian conformal-limit conjunction
remains unresolved.
