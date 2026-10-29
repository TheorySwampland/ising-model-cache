# Critical-temperature convergence under quartic hardening

Date: 2026-10-28 (America/Los_Angeles).

Status: author exploration result with complete derivation below, using the published Wells comparison theorem and the published finite-set sharpness criterion. Not independently reviewed. This proves convergence of critical parameters, not a critical scaling limit or universality theorem.

**Continuation update.** [critical-shift-quantitative.md](critical-shift-quantitative.md) now supplies the missing quantitative lower side, \(\beta_c(g)\ge\beta_c^{\rm Ising}-C/g\). Combined with the upper estimate proved here, this gives \(|\beta_c(g)-\beta_c^{\rm Ising}|\le C\log g/g\). The same continuation proves that a Bernoulli Wells radius squared \(1-C/g\), with fixed \(C\), fails its all-odd-moment criterion at sufficiently high orders. Statements below about the missing quantitative lower side describe the original batch; its proof and one-sided bound are preserved.

## 1. Result

Let

\[
\rho_g(d\phi)=z_g^{-1}e^{-g(\phi^2-1)^2}\,d\phi,
\qquad g>0,
\]

and let the finite-volume model with free boundary conditions have weight

\[
\exp\!\left(\beta\sum_{\langle xy\rangle\subset\Lambda}
                  \phi_x\phi_y\right)
\prod_{x\in\Lambda}\rho_g(d\phi_x).
\]

Every unoriented nearest-neighbor edge is counted once. Write `beta_c(g)` for its infinite-volume critical inverse temperature on Z3, and `beta_c^I` for that of the unit-spin Ising model with the same edge convention. Equivalently, use divergence of the zero-field free-state susceptibility as the definition, as in [C2, (1.3)].

For `g >= 64`, define

\[
\ell_g=\log(2g),\qquad
q_g=1-\frac{\ell_g}{2g},\qquad
A_g=\sqrt{q_g}.
\tag{1.1}
\]

**Theorem.** For every finite graph with nonnegative pair couplings, the law `rho_g` Wells-dominates the symmetric two-point law on `{-A_g,A_g}`. In particular, on every finite free box and at every `beta >= 0`,

\[
\boxed{
\langle\phi_x\phi_y\rangle_{\Lambda,\beta,g}
\ge q_g\,
\langle\sigma_x\sigma_y\rangle_{\Lambda,\beta q_g,I}.
}
\tag{1.2}
\]

The comparison passes to free infinite-volume states. Consequently,

\[
\boxed{
\beta_c(g)\le
\frac{\beta_c^I}{1-\log(2g)/(2g)}
\quad(g\ge64),
\qquad
\lim_{g\to\infty}\beta_c(g)=\beta_c^I.
}
\tag{1.3}
\]

The quantitative assertion is **one-sided**:

\[
\bigl(\beta_c(g)-\beta_c^I\bigr)_+
\le \beta_c^I\,
\frac{\log(2g)/(2g)}{1-\log(2g)/(2g)}.
\tag{1.4}
\]

No matching bound on `(beta_c^I-beta_c(g))_+` is established here. In particular, (1.3) does not give an absolute `O(log(g)/g)` error estimate.

## 2. The exact comparison input

Let `b_A=(delta_{-A}+delta_A)/2`. The compact-support Wells theorem [C1, Theorem 3.1, (3.3)–(3.5)], together with its correlation comparison [C1, (2.11)], says that for an even compactly supported probability measure `rho`,

\[
 b_A\preceq_W\rho
\quad\Longleftrightarrow\quad
\int (x^2-A^2)^n\rho(dx)\ge0
\quad\hbox{for every odd integer }n\ge1.
\tag{2.1}
\]

This order compares all spin monomial expectations under the same ferromagnetic couplings. For pair interactions, replacing a spin of amplitude `A` by `A sigma` changes the Ising coupling from `beta` to `beta A^2`.

The all-order quantifier in (2.1) is essential. Checking finitely many moments, or only `E x^2 >= A^2`, does not establish this comparison. The proof below pays for the unfavorable part of every odd moment with the same positive interval, independently of its order.

To stay entirely within the compact-support statement of [C1], we first prove (2.1) for every sufficiently large compact truncation of `rho_g`, and only then remove that truncation in the finite-volume Gibbs measures.

## 3. Uniform positivity of every odd shifted-square moment

Under the change of variable `t=phi^2`, the unnormalized density of `t` is

\[
 W_g(t)=t^{-1/2}e^{-g(t-1)^2},\qquad t>0.
\tag{3.1}
\]

The factors from the two signs of `phi` combine to give exactly this density. Fix `g >= 64`, abbreviate `ell=ell_g`, `q=q_g`, and put `r=1/g`. We will prove the stronger statement

\[
\int_0^K(t-q)^nW_g(t)\,dt>0
\quad\text{for every odd }n\ge1
\text{ and every }K\ge2q+r.
\tag{3.2}
\]

We use the elementary bounds

\[
q\ge\frac34,
\qquad q-r\ge\frac12,
\qquad (\ell-1)^2\le g.
\tag{3.3}
\]

For completeness, `log(2g) <= g/2` holds at `g=64` and remains true because the difference has positive derivative for `g >= 64`. This proves the first two inequalities. For the third, `sqrt(g)-log(2g)+1` is positive at `64` and its derivative is nonnegative for `g >= 4`.

### 3.1 Pairing the bulk of the two sides

For `0 < u < q`, direct calculation gives

\[
\log\frac{W_g(q+u)}{W_g(q-u)}
=4g(1-q)u
 -\frac12\log\frac{q+u}{q-u}.
\tag{3.4}
\]

The function

\[
F_q(u)=\frac1u\log\frac{q+u}{q-u}
=\frac2q\sum_{k\ge0}\frac{(u/q)^{2k}}{2k+1}
\tag{3.5}
\]

is increasing on `(0,q)`. Thus, if `u <= q-r`,

\[
F_q(u)\le
\frac{\log((2q-r)/r)}{q-r}
\le 2\log(2g)=2\ell.
\tag{3.6}
\]

Here `(2q-r)/r <= 2g` and (3.3) were used. Since `4g(1-q)=2 ell`, equations (3.4)–(3.6) imply

\[
W_g(q+u)\ge W_g(q-u)
\quad(0<u\le q-r).
\tag{3.7}
\]

This comparison covers the entire negative side except `0<t<r`.

### 3.2 One fixed positive interval pays for the leftover negative mass

Let

\[
N_g=\int_0^r W_g(t)\,dt,
\qquad
P_g=\int_{2q}^{2q+r}W_g(t)\,dt.
\]

On the negative interval,

\[
N_g\le 2\sqrt r\,e^{-g(1-r)^2}
\le2g^{-1/2}e^{-g+2}.
\tag{3.8}
\]

On the positive interval `t >= 2q > 1`, the density decreases with `t`, and

\[
2q+r=2-\frac{\ell-1}{g}<2.
\]

Consequently,

\[
\begin{aligned}
P_g
&\ge\frac1{g\sqrt2}
 \exp\!\left[-g\left(1-\frac{\ell-1}{g}\right)^2\right]\\
&=\frac1{g\sqrt2}
 \exp\!\left[-g+2\ell-2-\frac{(\ell-1)^2}{g}\right]\\
&\ge 2\sqrt2\,g\,e^{-g-3}.
\end{aligned}
\tag{3.9}
\]

The last step used (3.3) and `exp(2 ell)=4g^2`. In particular,

\[
\frac{P_g}{N_g}
\ge\sqrt2\,g^{3/2}e^{-5}>1
\quad(g\ge64).
\tag{3.10}
\]

For an entirely elementary numerical check, `g^(3/2) >= 512` and `e^5 < 3^5=243` suffice.

### 3.3 Completion for all moment orders and all truncations

For odd `n` and `K >= 2q+r`, split the integral in (3.2) at `t=q`, and pair `t=q-u` with `t=q+u`. The paired contribution with `u <= q-r` is nonnegative by (3.7). On the leftover negative interval `t in [0,r]`, one has `|t-q| <= q`. On the positive interval `t in [2q,2q+r]`, one has `t-q >= q`. All remaining unpaired contributions have nonnegative sign. Therefore

\[
\int_0^K(t-q)^nW_g(t)\,dt
\ge q^n(P_g-N_g)>0.
\tag{3.11}
\]

This proves (3.2) with a single choice of `q` that works for every odd integer `n`. No expansion in a fixed moment order and no exchange of the limits `n -> infinity`, `g -> infinity` has been used.

## 4. From the one-site estimate to infinite-volume correlation domination

For `K >= 2q_g+1/g`, define the even compactly supported probability measure

\[
\rho_{g,K}(d\phi)=z_{g,K}^{-1}
\mathbf1_{\{\phi^2\le K\}}
e^{-g(\phi^2-1)^2}\,d\phi.
\]

Equation (3.2) and the Wells criterion (2.1) give

\[
b_{A_g}\preceq_W\rho_{g,K}.
\tag{4.1}
\]

Applying the published correlation comparison on any fixed finite graph gives

\[
\langle\phi_x\phi_y\rangle_{\Lambda,\beta,g,K}
\ge q_g\,
\langle\sigma_x\sigma_y\rangle_{\Lambda,\beta q_g,I}.
\tag{4.2}
\]

We next let `K -> infinity` at fixed `g,beta,Lambda`. If the graph has maximum degree `D`, then

\[
\beta\sum_{\langle xy\rangle}|\phi_x\phi_y|
\le\frac{\beta D}{2}\sum_x\phi_x^2.
\tag{4.3}
\]

After multiplying by the quartic density, (4.3) supplies an integrable bound for every fixed polynomial observable:

\[
\text{polynomial in }|\phi|\;\times
\exp\!\left[-g\sum_x\phi_x^4
+\left(2g+\frac{\beta D}{2}\right)\sum_x\phi_x^2\right].
\tag{4.4}
\]

The one-site normalizers cancel between the Gibbs numerator and denominator. Dominated convergence for these finite-dimensional integrals therefore passes (4.2) to `rho_g`, proving (1.2). This argument uses only the compact-support version of the comparison theorem.

Finally let free boxes increase to Z3 at fixed `g,beta`. The standard free-state limits for these ferromagnetic quartic models, with convergence of their fixed correlation functions, pass (1.2) to infinite volume. Summing the nonnegative two-point functions gives

\[
\chi_g(\beta)\ge q_g\chi_I(\beta q_g).
\tag{4.5}
\]

If `beta q_g > beta_c^I`, the right-hand susceptibility is infinite. The definition of `beta_c(g)` yields the upper bound in (1.3). Since `q_g -> 1`,

\[
\limsup_{g\to\infty}\beta_c(g)\le\beta_c^I.
\tag{4.6}
\]

No comparison of the conditional sign specification at each external configuration is asserted. Wells order concerns correlation functions and is sufficient for (4.5).

## 5. Lower semicontinuity and completion of the critical-parameter limit

The complementary argument is a finite-set stability argument, also developed in [subcritical-stability.md](subcritical-stability.md). Its short proof is included to make (1.3) self-contained.

For any fixed `beta < beta_c^I`, the finite-set sharpness criterion [C2, Definition 1.1 and (1.9)–(1.11)] supplies a finite set `S` containing the origin for which

\[
\psi_{I,\beta}(S)
:=\beta\sum_{\substack{x\in S,\;y\notin S\\x\sim y}}
\langle\sigma_0\sigma_x\rangle_{S,\beta,I}
<\frac12.
\tag{5.1}
\]

The finite-graph hardening limit gives, for this fixed set and fixed beta,

\[
\psi_{g,\beta}(S)
:=\beta\sum_{\substack{x\in S,\;y\notin S\\x\sim y}}
\langle\phi_0\phi_x\rangle_{S,\beta,g}
\longrightarrow\psi_{I,\beta}(S).
\tag{5.2}
\]

This is only a fixed finite sum of finite-graph second moments; it does not require any infinite-volume limit exchange. It follows either from the quantitative hardening estimate of this unit or directly from the two-well Laplace limit with polynomial uniform integrability.

For sufficiently large `g`, (5.2) remains strictly below `1/2`. Quartic one-site measures belong to the Griffiths–Simon class, and the same finite-set criterion then implies `beta < beta_c(g)`. Since the choice of `beta < beta_c^I` was arbitrary,

\[
\liminf_{g\to\infty}\beta_c(g)\ge\beta_c^I.
\tag{5.3}
\]

Combining (4.6) and (5.3) proves the full limit in (1.3).

## 6. What this closes, and what remains

This closes the qualitative critical-parameter matching problem for the specified family `rho_g`: its critical inverse temperatures converge to the Ising critical inverse temperature. The Wells proof additionally supplies a graph-independent, volume-independent correlation lower bound and an explicit one-sided upper error for the critical parameter.

It does not identify the sign or the leading coefficient of `beta_c(g)-beta_c^I`. The lower-semicontinuity argument uses a finite set that depends on the distance below the Ising critical point and gives no critical-scale uniform rate. Consequently the following remain separate tasks:

- control of moving parameters `beta_c(g(R))` at observation scale `R`;
- matching of the critical field amplitude under hardening;
- a uniform nonzero normalized fourth cumulant or other infrared interaction witness;
- convergence of full field laws and all moments with a fixed pure-power normalization;
- the OS, regularity, and conformal conclusions in the original problem.

The shift `log(2g)/(2g)` in (1.1) is a sufficient comparison margin, not an assertion of an optimal one-site threshold or optimal critical-temperature asymptotics. Its role is to make an all-moment-order inequality explicit and uniform.

## Sources and dependency scope

- **[C1]** J. Madrid, B. Simon, and D. R. Wells, *Comparison of Ising Models Under Change of Apriori Measure* (2022), Theorem 3.1, equations (3.3)–(3.5), and correlation comparison (2.11). Primary full text: <https://arxiv.org/pdf/2201.10128v1>; abstract/version record: <https://arxiv.org/abs/2201.10128v1>. Only its compact-support theorem is used; the cutoff-removal argument is given above.
- **[C2]** H. Duminil-Copin and R. Panis, *New lower bounds for the (near) critical Ising and phi4 models' two-point functions*, version 2 (January 2025), critical susceptibility definition (1.3), finite-set criterion in Definition 1.1 and (1.9)–(1.11), and quartic Griffiths–Simon membership in Proposition 3.2. Primary full text: <https://arxiv.org/pdf/2404.05700v2>; version record: <https://arxiv.org/abs/2404.05700v2>.
- **Local companion:** [subcritical-stability.md](subcritical-stability.md) develops the finite-set lower-semicontinuity argument and fixed-subcritical estimates. The new part of this note is the explicit all-order Wells comparison giving the opposite critical-parameter bound.
