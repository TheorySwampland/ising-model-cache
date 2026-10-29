# A local posterior chart with uniform good-record activity

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`82d9df67e7ada7d8c56190158f78e12aea6f51d0`; the complete unit ENTRY
was read again. The unit's preceding batch is `84df59b`. These are
author derivations, without independent review or a solution of the
original conformal-limit problem.

## 1. Result and retained object

The preceding bad-component estimates were small after averaging
over the actual exterior or retained-interior law. This note defines
a new **local bad flag on the retained original interior spins**.
That flag is jointly rare under their true strong marginal. On
every retained record where the new flag is good, the old separator
bad events have a uniform conditional joint bound.

Let `q` be the previous BE joint bad-event parameter, and let
`s_(n,r)` be the exponentially small localization/factorization
budget specified below. Choosing the posterior threshold
`delta=sqrt(q)` gives one common parameter

\[
Q_{n,r}=\left(\sqrt q\,e^{s_{n,r}}\right)^{1/8}<1.
\tag{BPC1}
\]

The new retained bad flags have joint probabilities at most
`Q_(n,r)^|Lambda|`. On every fixed retained record good on `Lambda`,
the conditional probability that all original separator flags in
`Lambda` are bad is also at most `Q_(n,r)^|Lambda|`. Both assertions
concern complete joint events, without multiplying marginal
probabilities.

Consequently complete positive marked activities and bounded
nonlinear partition-function changes have **record-wise** bounds
on the new good retained region. The union of the two kinds of bad
flags is still jointly rare under the original state, with parameter
`Q_(n,r)(2-Q_(n,r))`. The exact strong retained-interior law remains
part of the construction.

## 2. Fixed zero-source chart and posterior probability

Use the original critical zero-field state `mu`, the ordinary
separator `S` of period `m=n+1`, `n>=2`, and all original open-cell
interior spins `tau`. Write their actual marginal as `nu_int`.
The unique massive separator kernel gives

\[
\mu(d\tau,dS)=\nu_{\rm int}(d\tau)\mathcal K^\tau(dS).
\tag{BPC2}
\]

All fields in `mathcal K^tau` are the actual fields from the fixed
original interior spins. The interior law is not replaced by an
independent or compressed law.

Fix one common BE chart `J,p,s,K` at this cell scale. Its original
bad flag `b_z(S)` is a deterministic function of the adjacent
separator spins `Gamma_z`. The score and flag are defined under
the original zero-source law once and for all. The adopted joint
input is

\[
\mu\{b_z=1\text{ for every }z\in\Lambda\}\le q^{|\Lambda|},
\qquad
q=(\sqrt2e^{-K/8})^{1/64}=e^{-\lambda},
\qquad
\lambda=K/512-(\log2)/128.
\tag{BPC3}
\]

This conservative parameter is the one used in WA and BCF; a sharper
zero-source constant is not needed.

Define the actual posterior probability of the original bad flag by

\[
p_z(\tau)=\mathcal K^\tau(b_z=1).
\tag{BPC4}
\]

For an integer `r>=1`, let `D_z=N_r^infinity({z})` and take the free
hidden-separator kernel on `U_Dz`, keeping the actual fields from
`tau` and omitting separator bonds crossing the patch boundary.
Its local probability of the **same** original flag is

\[
\ell_z(\tau)=p_z^{\rm loc}(\tau)
=\mathcal K_{D_z}^{\tau,0}(b_z=1).
\tag{BPC5}
\]

Only the original interior spins adjacent to `U_Dz` enter this finite
partition-function ratio. Thus `ell_z` is a local function of `tau`,
with coarse support inside a fixed enlargement of `D_z`. The local
patches for nearby cells may overlap; no independence of these
retained functions is asserted.

BCL11--BCL13, including their uniform relative output comparison,
give

\[
e^{-\eta_{n,r}}p_z(\tau)\le\ell_z(\tau)
\le e^{\eta_{n,r}}p_z(\tau),
\qquad
\eta_{n,r}=432\beta_c^2\chi n^2\rho^{mr-2},
\quad \chi=105,\quad\rho=2895/2956.
\tag{BPC6}
\]

This also holds if both probabilities vanish. It does not divide
by a rare flag probability.

## 3. Eight colors and the exact factorization budget

Color the coarse cells by their three coordinates modulo two.
Distinct cells of the same color have coarse `ell^infinity`
separation at least two. Their adjacent separator supports `Gamma_z`
are disjoint and have microscopic separation at least `m`.
Each support has at most `6n^2` sites.

For a finite one-color family `I`, ML8--ML13 applied at each fixed
retained record therefore give

\[
e^{-\epsilon_n|I|}\prod_{z\in I}p_z(\tau)
\le\mathcal K^\tau\left(\prod_{z\in I}b_z=1\right)
\le e^{\epsilon_n|I|}\prod_{z\in I}p_z(\tau),
\qquad
\epsilon_n=432\beta_c^2\chi n^2\rho^{m-2}.
\tag{BPC7}
\]

This is an ordinary massive-separator output estimate. No DSS
inequality is applied to the kernel after inserting the hard flags.
The simultaneous boundary-multiplicity sum in ML12 is essential:
the error is proportional to `|I|`, not to its square.

Integrating the first inequality in (BPC7) against the true
`nu_int`, then using (BPC3), proves

\[
\int\prod_{z\in I}p_z(\tau)\,\nu_{\rm int}(d\tau)
\le(qe^{\epsilon_n})^{|I|},
\qquad
\int\prod_{z\in I}\ell_z(\tau)\,\nu_{\rm int}(d\tau)
\le(qe^{s_{n,r}})^{|I|},
\quad s_{n,r}=\epsilon_n+\eta_{n,r}.
\tag{BPC8}
\]

The second estimate uses (BPC6). The local retained supports need
not be disjoint for this argument: only the original hidden supports
in the conditional factorization (BPC7) require separation.

## 4. A new local retained flag and two complementary tails

For a fixed `0<delta<1`, define

\[
c_z(\tau)={\bf1}\{\ell_z(\tau)>\delta\},
\qquad
G(\tau)=\{z:c_z(\tau)=0\}.
\tag{BPC9}
\]

The new flag is a local Boolean function of the retained original
interior spins. It introduces no continuously precise extra output.

For a finite set `Lambda`, choose its largest parity class `I`,
of size at least `|Lambda|/8`. If all new flags in `Lambda` are bad,
then `prod_(z in I) ell_z>delta^|I|`. Markov's inequality and (BPC8)
give, whenever `q exp(s_(n,r))/delta<1`,

\[
\boxed{
\nu_{\rm int}\{c_z=1\text{ for every }z\in\Lambda\}
\le Q_{\rm ret}^{|\Lambda|},
\qquad
Q_{\rm ret}=\left(qe^{s_{n,r}}/\delta\right)^{1/8}.
}
\tag{BPC10}
\]

Now fix an arbitrary complete retained record `tau`, and take a
finite `Lambda subset G(tau)`. For every `z` in that set,
`p_z(tau)<=exp(eta_(n,r))delta`. Choose the largest parity class
again and apply the second inequality in (BPC7). If
`delta exp(s_(n,r))<1`, this proves

\[
\boxed{
\mathcal K^\tau\{b_z=1\text{ for every }z\in\Lambda\}
\le Q_{\rm hid}^{|\Lambda|},
\qquad
Q_{\rm hid}=\left(\delta e^{s_{n,r}}\right)^{1/8}.
}
\tag{BPC11}
\]

Equation (BPC11) is uniform over **every** such raw retained record.
There is no average over `tau` in this conclusion. The hidden kernel
is still the ordinary separator pair kernel with that record fixed;
the condition `Lambda subset G(tau)` only selects its parameter.

The two requirements on `delta` have a common interval exactly when
`q exp(2s_(n,r))<1`. The balanced choice is

\[
\delta=\sqrt q,\qquad
Q_{\rm ret}=Q_{\rm hid}=Q_{n,r},\qquad
-\log Q_{n,r}
=\frac{\lambda/2-s_{n,r}}8
=\frac K{8192}-\frac{\log2}{2048}-\frac{s_{n,r}}8.
\tag{BPC12}
\]

The actual largest-color bound is slightly stronger for small
sets; the common `|Lambda|/8` form is convenient for all cardinalities.

## 5. Complete marked activity on each good retained region

Fix `tau`. Let `C` be a finite set of cells contained in `G(tau)`.
Let `H_C(S)` be any common selection with `0<=H_C<=1`, including
exact good-halo or maximality constraints. Let `M_C(S,dt)` be any
positive output kernel of total mass at most one, including every
desired raw spin, finite response label and generated compatibility.
The complete marked bad subkernel is

\[
\mathsf B_C^\tau(dt)
=\mathcal K^\tau\left[
\prod_{z\in C}b_z\,H_C(S)M_C(S,dt)\right].
\tag{BPC13}
\]

It satisfies the deterministic good-record bound

\[
\boxed{\|\mathsf B_C^\tau\|_{\rm TV}
\le Q_{\rm hid}^{|C|}.}
\tag{BPC14}
\]

For a positive subkernel, this norm means its mass. The actual full
hidden normalization is retained. For disjoint sets `C_i subset
G(tau)`, the **joint** marked subkernel formed inside the same
`mathcal K^tau` has mass at most
`Q_hid^(sum_i|C_i|)`, including any common selection bounded by one.
This does not assert equality to a product of individual kernels.

An arbitrary complete real or complex local interaction `V_C` with
`|V_C|<=u|C|` can be inserted without truncating its multispin terms;
its marked norm is at most `exp(u|C|)Q_hid^|C|`. On a coarse adjacency
graph of maximum degree `D_0`, the rooted connected activity sum
therefore obeys, uniformly over every retained record,

\[
\sum_{\substack{C\ni z\ {\rm connected}\\C\subset G(\tau)}}
e^{a|C|}\|\mathsf B_{C,V_C}^\tau\|_{\rm TV}
\le\frac{t}{1-D_0^2t},
\qquad
t=e^{a+u}Q_{\rm hid},\qquad D_0^2t<1.
\tag{BPC15}
\]

The count is at most `D_0^(2(k-1))` connected sets of size `k`
through a root. The same deterministic joint-mass bound pays sums
over compatible finite families by the exponential formula for
positive numerical weights. Neither independent bad flags nor
factorization of their complete marked laws is needed.

There is also a uniform conditional partition-function budget. For
finite `Lambda subset G(tau)`, put `N_b=sum_(z in Lambda)b_z`.
Positive expansion of the exponential gives

\[
\mathcal K^\tau(e^{tN_b})
\le[1+Q_{\rm hid}(e^t-1)]^{|\Lambda|},\qquad t\ge0.
\tag{BPC16}
\]

Thus every real complete interaction change satisfying
`|U(S)|<=u N_b(S)` has

\[
\boxed{
-uQ_{\rm hid}|\Lambda|
\le\log\mathcal K^\tau(e^U)
\le|\Lambda|\log[1+Q_{\rm hid}(e^u-1)].
}
\tag{BPC17}
\]

If `mathcal K_U^tau` is the normalized tilted kernel, the same
finite convexity argument used in WA19 yields

\[
D(\mathcal K_U^\tau\Vert\mathcal K^\tau)
+D(\mathcal K^\tau\Vert\mathcal K_U^\tau)
\le |\Lambda|\{
\log[1+Q_{\rm hid}(e^{2u}-1)]+2uQ_{\rm hid}\}.
\tag{BPC18}
\]

These are record-wise controls of the full nonlinear weight on the
good retained region. No correlation theorem is invoked for the
tilted kernel. Dividing a subkernel by the probability of a hard
halo event is a different operation; (BPC14) is not a uniform
conditional-rarity statement after that division.

Any common reweighting depending only on `tau` leaves the hidden
kernel unchanged. Consequently (BPC11)--(BPC18) survive such a
reweighting on records satisfying their good-region condition.
The actual-law rarity of the new retained flags under the reweighted
interior marginal still needs its own density or source budget.

## 6. One composite exceptional flag on the original joint law

The two tails combine without independent-layer assumptions. Set

\[
d_z(\tau,S)=c_z(\tau)\vee b_z(S).
\tag{BPC19}
\]

For fixed `tau` and finite `Lambda`, the event that all `d_z=1`
requires old bad flags only at the cells where `c_z=0`. Write
`N_c(Lambda)=sum_(z in Lambda)c_z`. Equation (BPC11) gives

\[
\mathcal K^\tau\{d_z=1\ \forall z\in\Lambda\}
\le Q_{\rm hid}^{|\Lambda|-N_c(\Lambda)}.
\tag{BPC20}
\]

By (BPC10), the factorial moments of `c` are bounded by those of
Bernoulli parameter `Q_ret` in the positive generating-polynomial
sense. Integrating (BPC20) therefore gives

\[
\boxed{
\mu\{d_z=1\text{ for every }z\in\Lambda\}
\le[Q_{\rm hid}+(1-Q_{\rm hid})Q_{\rm ret}]^{|\Lambda|}.
}
\tag{BPC21}
\]

Indeed the intermediate expression is
`Q_hid^|Lambda| nu_int[(1/Q_hid)^N_c]`, which is at most
`Q_hid^|Lambda|[1+Q_ret(1/Q_hid-1)]^|Lambda|`.
Under the balanced choice (BPC12), the composite parameter is

\[
Q_{\rm comp}=Q_{n,r}(2-Q_{n,r}).
\tag{BPC22}
\]

The composite flag is local on the original joint spin variables:
`c_z` uses the retained neighbors of its finite patch, and `b_z`
uses `Gamma_z`. It can be included in a complete marked record.
Connected component and positive activity counts can now be applied
with `Q_comp`, while keeping the strong interior law exact.

## 7. Source changes with both flags fixed at zero source

The maps `b_z` and `c_z` above are fixed. They are not reconstructed
using a new posterior when a magnetic source is introduced.

For any actual global source `X` with finite `mu(e^(2X))`, let
`mu_X=e^X mu/mu(e^X)` and `A_X=mu(e^(2X))^(1/2)/mu(e^X)`.
Applying Cauchy--Schwarz to these same fixed events gives

\[
\nu_{{\rm int},X}\{c_z=1\ \forall z\in\Lambda\}
\le A_X Q_{\rm ret}^{|\Lambda|/2},
\qquad
\mu_X\{d_z=1\ \forall z\in\Lambda\}
\le A_X Q_{\rm comp}^{|\Lambda|/2}.
\tag{BPC23}
\]

These are source changes of the actual law, with the explicit
square-root loss. A finite global `A_X` alone does not bound an
arbitrary conditional source factor at every retained record.

For a linear hidden source `W=sum_(x in S) w_x sigma_x` of finite
support, write

\[
A_W(\tau)=
\frac{\mathcal K^\tau(e^{2W})^{1/2}}
{\mathcal K^\tau(e^W)}.
\tag{BPC24}
\]

The uniform hidden covariance row bound gives
`psi_tau''(t)<=chi||w||_2^2` for
`psi_tau(t)=log mathcal K^tau(e^(tW))`. Integrating this bound over
the second finite difference at `0,1,2` yields

\[
A_W(\tau)\le\exp\{\chi\|w\|_2^2/2\}
\quad\text{for every }\tau.
\tag{BPC25}
\]

Conditional Cauchy--Schwarz and (BPC11), still using the fixed
zero-source chart, therefore prove on every new-good retained set
`Lambda subset G(tau)` that

\[
\boxed{
\mathcal K_W^\tau\{b_z=1\text{ for every }z\in\Lambda\}
\le e^{\chi\|w\|_2^2/2}Q_{\rm hid}^{|\Lambda|/2}.
}
\tag{BPC26}
\]

A source acting only on retained interiors changes their marginal
but leaves the conditional hidden kernel unchanged, so the stronger
rate in (BPC11) is then retained. For a general nonlinear hidden
source, (BPC26) holds with its actual conditional Laplace factor
in place of the uniform exponential, if that factor is finite;
no uniform bound follows from the global source factor alone.

Complete marked mass bounds and connected activity sums extend
under (BPC26) with rate `sqrt(Q_hid)` and the single prefactor
`exp(chi||w||_2^2/2)`. That prefactor is applied to a joint event,
not multiplied once per cell or component. The full source-dependent
decoder remains exact.

## 8. Parameter choice and the remaining induction problem

At any fixed `r>=1`, both localization errors in (BPC8) are
`O(n^2 rho^(n-1))`. A growing `r` only reduces `eta_(n,r)`; a fixed
local patch already suffices for this posterior chart. With
`K_n=kappa log n+O(1)`,

\[
Q_{n,r}=n^{-\kappa/8192+o(1)},\qquad
Q_{\rm comp}=n^{-\kappa/8192+o(1)}.
\tag{BPC27}
\]

Every fixed activity norm in (BPC15) is consequently small for all
sufficiently large `n`. The same `K_n`, common `J_n=O(log log n)`
and finite mean/shape code of BRQ remain available. The new output
adds only one local Boolean flag per retained cell; it does not
replace the original interior configuration or discard its strong
interaction. The factor-of-eight loss comes from exact geometric
overlap of original separator supports, not from independence of
retained chart variables.

The new conclusion is stronger than actual-law averaged rarity:
outside a local rare set of retained records, it supplies uniform
conditional joint rarity and complete nonlinear weight budgets.
Its scope is one fixed common chart and integration level. Additional
separator pins can change posterior probabilities; a static good
flag is not automatically good after an arbitrary later reveal.
An adaptive protocol requires its own argument.

The companion [adaptive reveal](balaban-adaptive-reveal.md) gives
one such protocol with frozen buffers and a paid certificate tail.
The companion [conditional polymers](balaban-conditional-polymers.md)
uses the present good-record bound to construct a controlled local
connected-log reference and a finite normalized reconstruction.

The next constructive requirement is to propagate the strong
retained-interior law and the new exceptional chart through a new
scale, or to integrate the new bad retained regions while preserving
the displayed conditional class. No smallness is assigned to a
normalized arbitrary hard-label posterior. The absolute
non-Gaussian response, fixed pure-power normalization, full-law
uniqueness and complete conformal covariance remain open.

## Source and derivation record

The imported inputs are BE13a--BE18's fixed-zero-source joint bound in
[balaban-exceptional-response.md](balaban-exceptional-response.md),
ML8--ML13's complete positive-output factorization in
[balaban-marked-locality.md](balaban-marked-locality.md),
BCL11--BCL13's relative localization in
[balaban-core-localization.md](balaban-core-localization.md), and
the uniform real-field covariance row bound in
[balaban-separator-mass.md](balaban-separator-mass.md).
Compatibility with the finite code uses
[balaban-response-code.md](balaban-response-code.md) at its stated
fixed-zero-source scope. Their published-input provenance remains
that stated in those manuscripts.
The posterior threshold, retained joint tail, good-record conditional
tail, composite flag, nonlinear partition budget and fixed-source
transfer are derived above by finite conditional probability,
positivity and explicit coloring. No independent certification or
new public Ising theorem is claimed.
