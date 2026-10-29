# Coherent boundary information: endpoint entropy and the rare code atom

Date: 2026-10-28 (America/Los_Angeles). Direction 6 continuation from
`main@82d9df67e7ada7d8c56190158f78e12aea6f51d0`. The complete unit entry
and root repository guide were read. Other units were consulted read-only.
These are author derivations, without independent review, formal
certification, or a claim of literature novelty.

## 1. Result and purpose

The sparse-source estimates in [sparse source normalization][sparse]
already pay a prescribed or information-limited small source omission.
The remaining ordinary-plus response is coherent. This note identifies
an information quantity that actually measures it, and proves why a
small average code length does not provide that quantity.

Retain the original critical infinite-volume free state `mu` and write

\[
 \Lambda_R=B_{2R},\quad A_R=B_R,\quad
 T_R=\{y\notin\Lambda_R: y\sim x\text{ for some }x\in\Lambda_R\},
 \quad X_R=\frac{S_{A_R}}{\sqrt{V_R}},
 \quad V_R=\operatorname{Var}_\mu(S_{A_R}).
 \tag{CI1}
\]

Let `E_R={sigma|_(T_R)=+}`. The conditional law of the spins in
`Lambda_R` given this event is exactly the ordinary plus law. Hence

\[
 u_R=\mathbb E_\mu[X_R\mid E_R]
 \tag{CI2}
\]

is the same boundary load as in [pressure/boundary scaling][boundary].
No inner shell is added and the denominator remains the infinite free
variance.

There are two main conclusions.

1. If an independent Gaussian of variance `gamma>0` is added to `X_R`,
   the relative entropy between its plus and free scalar marginals,
   in **either orientation**, is between
   `u_R^2/[2(1+gamma)]` and `(u_R^2+2)/(2 gamma)`.
   This is an endpoint statement and needs no path-length estimate.
   Its exact posterior formula subtracts the boundary-event surprise
   that remains after observing the noisy source from the full
   all-plus surprise.
2. The actual conditional-mean function
   `q_R(eta)=E_mu[X_R|sigma_(T_R)=eta]` has a uniformly bounded-entropy
   code at every fixed accuracy, on every scale. This remains true
   under every fixed full-law entropy budget. Nevertheless the
   all-plus endpoint selects a possibly rare code atom. The relevant
   cost is that atom's **relative surprisal**, not the Shannon entropy
   of the code under either endpoint.

The latter distinction is quantitative and holds for an explicitly
constructed source-relevant code in the actual model. It does not rely
on an unknown compression theorem. A bounded-degree ferromagnetic
example below shows the failure of the abstract Shannon-to-boundary
inference. That example is not the target critical lattice model.

No uniform or averaged bound on `u_R` is proved. The information
quantity isolated here is the remaining one, not an estimate that
removes it.

## 2. Conditional source laws have a common concentration constant

For every exterior configuration `eta`, the conditional law in
`Lambda_R` is a finite ferromagnetic pair model with real boundary
fields. Tilting further by `t X_R`, for any real `t`, still gives
such a model. The entrywise Ding--Song--Sun covariance inequality,
Corollary 1.3 [DSS], followed by free-volume monotonicity, gives

\[
 \operatorname{Var}_{\mu(\cdot\mid\eta),tX_R}(X_R)
 \le \frac{\operatorname{Var}_{\mu^f_{\Lambda_R}}(S_{A_R})}{V_R}
 \le1.
 \tag{CI3}
\]

The source coefficients are nonnegative; therefore summing the
entrywise bound is legitimate. No signed Loewner comparison is used.
Integrating the second derivative of the logarithmic moment generating
function proves

\[
 \log\mathbb E_\mu[
     e^{t(X_R-q_R(\eta))}\mid\eta]\le t^2/2,
 \qquad t\in\mathbb R.
 \tag{CI4}
\]

The original source also satisfies

\[
 \mathbb E_\mu X_R=0,\qquad \operatorname{Var}_\mu X_R=1,
 \qquad \log\mathbb E_\mu e^{tX_R}\le t^2/2.
 \tag{CI5}
\]

For example, apply the same arbitrary-field comparison in increasing
free boxes containing `A_R`, then pass to the specified free state.
Each finite-box variance is at most `V_R` and the finite source is
bounded. Equivalently, GHS and spin-flip symmetry suffice at this
zero-field starting point. Equation CI4 is stronger in its boundary
scope because `eta` may have mixed signs.

Conditional Jensen gives the particularly useful consequence

\[
 \mathbb E_\mu e^{tq_R}\le\mathbb E_\mu e^{tX_R}
 \le e^{t^2/2},\qquad
 \mathbb E_\mu q_R^2\le1.
 \tag{CI6}
\]

Ferromagnetic boundary monotonicity and spin-flip symmetry give

\[
 q_R(-\eta)=-q_R(\eta),\qquad
 -u_R\le q_R(\eta)\le u_R,\qquad q_R(+)=u_R.
 \tag{CI7}
\]

All boundary configurations have positive probability by finite energy,
so no version ambiguity affects CI7 or the codes below.

## 3. Two-sided entropy of the noisy scalar endpoint

Let `Z` be an independent standard Gaussian and fix `gamma>0`. Denote
by `P_R^gamma` the law of `Y_R=X_R+sqrt(gamma) Z` under `mu`, and by
`Q_R^gamma` its law under `mu(.|E_R)`. Both have smooth positive
densities. CI4--CI5 say that their centered moment generating functions
have the common bound `exp((1+gamma)t^2/2)`, and their means are zero
and `u_R`, respectively.

The entropy variational inequality with the test `tY_R` yields

\[
 D(Q_R^\gamma\Vert P_R^\gamma)
 \ge \sup_t\{t u_R-(1+\gamma)t^2/2\}
 =\frac{u_R^2}{2(1+\gamma)}.
 \tag{CI8}
\]

Applying it to the reverse pair, using the centered concentration of
the plus endpoint, gives the same lower bound.

For the upper bound couple an unsmoothed plus variable `U` and an
unsmoothed free variable `W` independently. Convexity of relative
entropy for mixtures of Gaussian translates gives

\[
 \begin{split}
 D(Q_R^\gamma\Vert P_R^\gamma)
 &\le \mathbb E\,
      D(N(U,\gamma)\Vert N(W,\gamma))\\
 &=\frac{\mathbb E(U-W)^2}{2\gamma}
 \le\frac{u_R^2+2}{2\gamma}.
 \end{split}
 \tag{CI9}
\]

Here `Var U<=1` by CI3 and `Var W=1`. The same independent coupling
works for the reverse orientation. Thus

\[
 \boxed{
 \frac{u_R^2}{2(1+\gamma)}
 \le\min\{D(Q_R^\gamma\Vert P_R^\gamma),
            D(P_R^\gamma\Vert Q_R^\gamma)\}
 \le\max\{D(Q_R^\gamma\Vert P_R^\gamma),
            D(P_R^\gamma\Vert Q_R^\gamma)\}
 \le\frac{u_R^2+2}{2\gamma}.}
 \tag{CI10}
\]

The notation in CI10 means that each of the two displayed entropies
has the given lower and upper bounds. For the noise variance `gamma=4`
used in session 4's [boundary-response][fisher], the constants become
`u_R^2/10` and `(u_R^2+2)/8`.

This complements that note's Fisher-length equivalence. It is not
deduced by integrating Fisher information, and introduces no requirement
on the behavior of a path between the endpoints.

### 3.1 Exact posterior cancellation of the area cost

Put `p_R=mu(E_R)` and let
`a_R(y)=P_mu(E_R|Y_R=y)`, where the independent Gaussian is included
in the probability space. Bayes' rule gives the exact likelihood

\[
 \frac{dQ_R^\gamma}{dP_R^\gamma}(y)=\frac{a_R(y)}{p_R}.
 \tag{CI11}
\]

Consequently

\[
 \boxed{
 D(Q_R^\gamma\Vert P_R^\gamma)
 =-\log p_R-
      \mathbb E_{Q_R^\gamma}[-\log a_R(Y_R)].}
 \tag{CI12}
\]

With `delta_beta=(1+exp(12 beta_c))^{-1}`, sequential finite energy
gives

\[
 \delta_\beta^{|T_R|}\le p_R
 \le(1-\delta_\beta)^{|T_R|},\qquad -\log p_R=\Theta(R^2).
 \tag{CI13}
\]

Thus the source-relevant entropy is the part of this area cost removed
by observing one noisy normalized source. CI10 and CI12 identify it,
up to universal constants and an additive constant, with `u_R^2`.
The full hard-conditioning entropy is not the entropy of this scalar
marginal. Neither area term in CI12 may simply be dropped when seeking
a bounded boundary load.

## 4. An actual low-entropy mean code on every scale

For `0<epsilon<=1`, choose a nearest-integer quantizer `r_epsilon`
with `|epsilon r_epsilon(x)-x|<=epsilon/2`; fix any deterministic
tie convention. Define the boundary code

\[
 C_{R,\varepsilon}=r_\varepsilon(q_R(\sigma_{T_R})).
 \tag{CI14}
\]

It is a function of the true exterior spin record, and uniformly
approximates the conditional source mean on **every** record.
There is no exceptional-record branch in this construction.

Let `Z_epsilon=sum_(k in Z) exp(-epsilon^2 k^2/4)`.
Integral comparison gives `Z_epsilon<=1+2 sqrt(pi)/epsilon`.
Relative entropy to this discrete Gaussian, together with
`epsilon^2 C^2<=2q_R^2+epsilon^2/2`, yields

\[
 \boxed{
 H_\mu(C_{R,\varepsilon})
 \le \log\left(1+\frac{2\sqrt\pi}{\varepsilon}\right)
       +\frac12+\frac{\varepsilon^2}{8}.}
 \tag{CI15}
\]

In particular its Shannon entropy is uniformly bounded in `R` at
each fixed accuracy. This conclusion was obtained without estimating
`u_R`.

### 4.1 The same code under a finite entropy budget

Let `nu` be any law on the original spin space with
`D(nu||mu)<=D_0`. CI6 and a Gaussian integral imply

\[
 \mathbb E_\mu e^{q_R^2/4}\le\sqrt2.
 \tag{CI16}
\]

Indeed, integrate the bound
`E_mu exp(t q_R)<=exp(t^2/2)` against an independent Gaussian
`t` of variance `1/2`. The entropy variational inequality then gives

\[
 \mathbb E_\nu q_R^2
 \le4\left(D_0+\tfrac12\log2\right).
 \tag{CI17}
\]

Using the same discrete Gaussian reference as above proves

\[
 \boxed{
 H_\nu(C_{R,\varepsilon})
 \le \log\left(1+\frac{2\sqrt\pi}{\varepsilon}\right)
       +2D_0+\log2+\frac{\varepsilon^2}{8}.}
 \tag{CI18}
\]

The code is still the one defined from the original conditional mean;
CI18 does not redefine it under `nu`. Fixed pressure-source experiments
with a bounded full-law entropy budget fit this statement. Arbitrary
hard boundary conditioning does not fit a bounded `D_0`, by CI13.

### 4.2 The endpoint selects a rare atom

Let

\[
 c^+_{R,\varepsilon}=r_\varepsilon(u_R),\qquad
 p^+_{R,\varepsilon}
 =\mu(C_{R,\varepsilon}=c^+_{R,\varepsilon}),\qquad
 s^+_{R,\varepsilon}=-\log p^+_{R,\varepsilon}.
 \tag{CI19}
\]

The all-plus event is contained in this code atom. For every record
in the atom, CI14 gives `q_R>=u_R-epsilon`. The sub-Gaussian tail in
CI6 therefore gives

\[
 p_R\le p^+_{R,\varepsilon}
 \le\exp\{-\tfrac12[(u_R-\varepsilon)_+]^2\},
 \tag{CI20}
\]

or equivalently

\[
 \boxed{
 u_R\le\varepsilon+\sqrt{2s^+_{R,\varepsilon}},\qquad
 0\le s^+_{R,\varepsilon}\le |T_R|\log(1/\delta_\beta).}
 \tag{CI21}
\]

The relative entropy of the endpoint code law with respect to the
original code law is **exactly** `s^+_(R,epsilon)`, since the endpoint
code is deterministic. Its Shannon entropy under the endpoint is
zero. CI15 and that zero entropy can both hold while the relevant
relative entropy is large.

### 4.3 A code cell also controls noisy conditional laws

This mean code has a useful interpretation beyond approximating a
single expectation. Let `Q_eta^gamma` be the noisy scalar law
conditional on an exterior record `eta`. If `eta` belongs to the
plus code cell, its mean is within `epsilon` of `u_R`, and its
variance is at most `1+gamma`. The same independent-coupling argument
as CI9 gives

\[
 D(Q_R^\gamma\Vert Q_\eta^\gamma)
 \le\frac{\varepsilon^2+2}{2\gamma}.
 \tag{CI22}
\]

Convexity in the second argument bounds the divergence to the mixture
of these laws conditional on the code cell. Applying data processing
to the joint pair `(code,Y_R)` consequently gives

\[
 \boxed{
 D(Q_R^\gamma\Vert P_R^\gamma)
 \le s^+_{R,\varepsilon}
       +\frac{\varepsilon^2+2}{2\gamma}.}
 \tag{CI23}
\]

The residual in CI23 is uniform, including all source-distribution
shape differences inside the cell. It need not vanish as
`epsilon->0`: matching a conditional mean does not match a conditional
variance or a full law. For the boundedness question this uniform
residual is sufficient. The unbounded part, if present, is the
endpoint code surprisal.

## 5. A precise obstruction to a Shannon-entropy inference

This example tests an information step, not the critical three-dimensional
model. Take `N` disjoint ferromagnetic edges, each of coupling `J>0`,
with observed spins `sigma_i` and boundary spins `tau_i`. At zero
field the pairs are independent. Let

\[
 X_N=N^{-1/2}\sum_{i=1}^N\sigma_i,\qquad a=\tanh J.
 \tag{CI24}
\]

Then `Var X_N=1`, the boundary spins are independent fair signs, and

\[
 q_N(\tau)=\mathbb E[X_N\mid\tau]
       =\frac a{\sqrt N}\sum_i\tau_i,\qquad
 u_N=q_N(+)=a\sqrt N.
 \tag{CI25}
\]

All laws are genuine ferromagnetic pair models of maximum degree one,
and the common concentration assumptions CI4--CI6 hold. CI15 gives
a uniform Shannon entropy for every fixed-accuracy conditional-mean
code, while the hard-plus endpoint code has entropy zero and the
normalized mean diverges as `sqrt(N)`.

For the plus code cell, changing `k` boundary spins to minus decreases
`q_N` by `2ak/sqrt(N)`. Hence its probability is at least `2^{-N}`
and at most

\[
 2^{-N}\sum_{k\le\varepsilon\sqrt N/(2a)}{N\choose k}.
 \tag{CI26}
\]

For fixed `epsilon,a>0`, this gives

\[
 s^+_{N,\varepsilon}
       =N\log2-O_{a,\varepsilon}(\sqrt N\log(N+2)).
 \tag{CI27}
\]

Thus the missing relative cost is extensive even though both relevant
Shannon entropies are bounded. This excludes an inference using only
those entropy bounds, conditional source concentration, and
ferromagnetism. The graph is neither the prescribed nearest-neighbor
critical `Z^3` model nor a refutation of its target limit. Any proof
for that model must use additional spatial information to bound the
endpoint's rare code probability or the source endpoint entropy.

## 6. Quantitative interface with normalization rigidity

For a fixed `gamma>0`, put
`d_R=D(Q_R^gamma||P_R^gamma)`. By CI10,

\[
 \log(1+u_R)
 \le\frac12\log2+
       \frac12\log\{1+2(1+\gamma)d_R\}.
 \tag{CI28}
\]

Conversely CI10's upper bound makes `log(1+d_R)` at most a fixed
constant plus `2 log(1+u_R)`. Thus the bounded prefix-liminf
logarithmic boundary criterion in session 4 is equivalent to the
same criterion formulated with `log(1+d_R)`. This keeps the exact
ordinary plus endpoint and the same original variance.

More explicitly, retain the dyadic radii `r_j`, normalized variance
defect `z_j`, and constant `K` in BS6--BS7 of [pressure/boundary
scaling][boundary]. Substituting CI28 into that finite-prefix theorem
gives the actual-model inequality

\[
 \begin{split}
 \left(\max_{j\le N}z_j\right)^2
 \le\;&z_0^2+Kz_0
   +2K(12+\log C_\psi+\log2)N\\
 &+2K\sum_{j=1}^N
       \log\{1+2(1+\gamma)d_{r_j}\}.
 \end{split}
 \tag{CI29}
\]

A fixed-accuracy endpoint-code bound also suffices, via CI21 or
CI23. Uniformly bounded endpoint code surprisal would give bounded
`u_R`; a suitable averaged logarithmic surprisal budget gives the
corresponding averaged criterion. The uniform Shannon estimate CI15
does **not** supply either budget.

The precise next geometric target is therefore to show that the
all-plus endpoint shares its source-relevant code with a sufficiently
probable collection of original boundary records, or directly to
bound the posterior information gain CI12. Neither standard finite
energy nor a code's bounded mean description length supplies this.
The physical coherent-boundary response, pressure noncollapse, fixed
amplitude, and complete conformal-limit proposition remain open.

## Sources and scope ledger

* [Unit problem](../input/problem.md) and [entry](../ENTRY.md): the
  specified original free state and exploration scope.
* [Sparse source normalization][sparse], GM32--GM33: full-law hard
  conditioning costs area and is distinct from source omissions.
* Session 4 [boundary response][fisher], BR1--BR22: prior projected
  Fisher-length equivalence and uniform conditional source
  concentration. Its unchanged path proof is not re-audited here.
* [Pressure/boundary scaling][boundary], BS5--BS7: exact normalization
  interface imported in CI29.
* Ding--Song--Sun, [arXiv:2107.09243v3][DSS], Corollary 1.3, equation
  (1.4), read directly: entrywise covariance domination under arbitrary
  real fields on the same pair graph. It is used only at that scope.
* Current session-3 and session-4 statuses were read to avoid treating
  their actual pin-regression and pin-selection budgets as new work.
  Those budgets do not assert an ordinary-plus boundary mean bound.
* Current session-8 `physical-score-transport.md` was read for its
  distinction between conditional kernel and retained coherent
  response. Its local-score result is not a dependency of this note.

The Gaussian mixture entropy inequality, entropy variational inequality,
quantizer entropy estimate, and posterior formulas are derived explicitly
above. No external theorem about entropy contraction of the physical
boundary kernel is imported.

[sparse]: sparse-source-normalization.md
[boundary]: pressure-boundary-scaling.md
[fisher]: ../../critical-3d-ising-conformal-limit-phase-2-session-4/work/boundary-response.md
[DSS]: https://arxiv.org/html/2107.09243v3
