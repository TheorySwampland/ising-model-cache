# Independent pins mostly miss the original source-current component

Date: 2026-10-29 (UTC). Continuation baseline:
`25ae21286e9a5065ea943f6226ae63ccbe300daf`. The complete own ENTRY was
reread. This is an exploratory author derivation, without a claim of
literature priority or independent verification. All critical observables
below belong to the prescribed nearest-neighbor Ising free state.

## 1. Result and the remaining geometric mechanism

The companion [independent-pins.md][IP] pays the error in replacing the
actual magnetic tilt by an independent set of plus pins. This note asks
what those pins do to the original zero-field source-current component.
There is an exact positive decomposition of their variance loss into:

1. direct interception of that component by a pin;
2. a change in the all-plus pin probability in its complement.

For a nonnegative source `X` of variance `v`, let
`c_i = Cov_0(X,sigma_i)` and `M = max_(i in supp X) c_i`. At independent
pin probabilities `q_i = tanh(t w_i)`, the first term is at most

\[
 \boxed{\quad t\sum_i w_i c_i^2\le tMv.\quad}
 \tag{PF1}
\]

For the actual variance-normalized critical profile, `v=1` and
`M <= C sqrt(chi_R/R^3) -> 0`. Thus direct interception pays a vanishing
fraction at every fixed normalized source time. The second term equals
the actual finite-field variance decrease up to the paid error
`O_T(rho_R sqrt(log(e/rho_R)))`, where
`rho_R = sqrt(chi_R/R^3)`. This identifies a specific collective effect
that any order-one response must use. It does not prove that such a
response occurs at a fixed normalized time.

The underlying finite-field component identity is **inherited**:
Phase 1 [ghost-critical-geometry.md, GG7--GG8][GG] already gives its exact
partition factor. The complete old note was read at its fixed commit;
only that finite identity is adopted here. The additions are the
independent-pin positive split, its exact source-weighted interception
budget, and the original-model spatial estimate in Section 6.

Before publication, concurrent session 3's
[pin-poissonization at 15b515e7](https://github.com/TheorySwampland/ising-model-cache/blob/15b515e7baef229dc48c925aa722bb5cb84227ca/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-poissonization.md)
provided a stronger full-record and full-spin approximation. The
companion IP note explicitly credits and adopts it. The present
interception/feedback decomposition is separate: it keeps the complete
sourced-plus-vacuum component and its complement likelihood, rather
than inferring a geometric lower bound from record independence.

## 2. Finite graph, marked current, and the pin limit

Let `H` be a finite free pair-ferromagnetic Ising graph at zero field.
Write `mu_H` for its spin law and

\[
 G_H(x,y)=\mu_H(\sigma_x\sigma_y),\qquad
 F=\sum_x a_x\sigma_x,\quad a_x\ge0,\qquad
 v_F=\mu_H(F^2)>0,\qquad
 c_i^F=\mu_H(F\sigma_i).
 \tag{PF2}
\]

For each ordered pair `(x,y)` with positive source weight, draw the two
original independent currents with boundaries `x triangle y` and the
empty set. Their joint law is denoted `Q_H^(xy,empty)`. Retain the full
physical union component `C_x` containing the marked vertex `x`.
When `x=y` both current boundaries are empty, but the marked component
is still retained. No repeated pair is discarded.

The source-weighted component law is

\[
 \mathbb Q_{H,F}
 =\sum_{x,y}\frac{a_xa_yG_H(x,y)}{v_F}
     Q_H^{xy,\varnothing}.
 \tag{PF3}
\]

Pairs with `G_H(x,y)=0` have zero weight and are omitted. This is a
probability measure because the denominator is exactly the sum of its
pair weights.

For a finite pin set `A`, put

\[
 a_H(A)=\mu_H(\sigma_A=+),\qquad
 \mu_{H,A}=\mu_H(\,\cdot\mid\sigma_A=+).
\]

If `C` avoids `A`, let `H minus C` be the induced free graph on its
complement and define

\[
 r_{H,A}(C)=
 \left[\frac{a_{H\setminus C}(A)}{a_H(A)}\right]^2.
 \tag{PF4}
\]

All these probabilities are positive. Moreover

\[
 0<r_{H,A}(C)\le1\qquad(C\cap A=\varnothing).
 \tag{PF5}
\]

Indeed, the all-plus event probability is the sum of the zero-field
spin products on subsets of `A`, divided by `2^|A|`. Every term is
nonnegative. Restoring the removed vertices and their ferromagnetic
edges increases each such product by GKS. This proves
`a_(H minus C)(A) <= a_H(A)` with the original free boundary convention.

The exact pin version of [GG7--GG8][GG] is

\[
 \boxed{
 \operatorname{Cov}_{\mu_{H,A}}(\sigma_x,\sigma_y)
 =G_H(x,y)\,
 E_{Q_H^{xy,\varnothing}}
 \left[\mathbf1_{\{C_x\cap A=\varnothing\}}\,
             r_{H,A}(C_x)\right].}
 \tag{PF6}
\]

For completeness, apply that finite-field identity to the field
`s 1_A`. Its component factor is

\[
 \left[
 \frac{\mu_{H\setminus C_x}
         \exp(s\sum_{i\in A\setminus C_x}\sigma_i)}
      {\mu_H\exp(s\sum_{i\in A}\sigma_i)}
 \right]^2.
 \tag{PF7}
\]

As `s` tends to infinity, the denominator is
`exp(s |A|) a_H(A) (1+o(1))`; the numerator has the corresponding
factor `exp(s |A minus C_x|) a_(H minus C_x)(A minus C_x)`.
The ratio tends to zero if the component meets a pin and otherwise
tends to PF4. The tilted spin law tends to the original all-plus
conditional law. The graph is finite, so the current-component sum
has finitely many possible vertex sets and this passage is direct.
The repeated-mark case in GG7 gives the same formula for `x=y`,
including the variance `1-m_x^2`.

Summing PF6 against the original source weights yields

\[
 \boxed{
 \operatorname{Var}_{\mu_{H,A}}F
 =v_F E_{\mathbb Q_{H,F}}
       [\mathbf1_{\{C\cap A=\varnothing\}}r_{H,A}(C)].}
 \tag{PF8}
\]

The factor `r` cannot be discarded when estimating the amount of
variance loss. Discarding it gives an upper bound on the surviving
variance, but misses a separate positive contribution to the loss.

## 3. An exact positive split and its direct-hit budget

Let `A` be independent of the zero-field current experiment, with
arbitrary independent pin probabilities `q_i` on a finite set `S`.
Write `nu_q` for this product law. Define

\[
 \begin{split}
 \mathcal I_{H,F}(q)
 &=v_F E_{\mathbb Q_{H,F}\otimes\nu_q}
                    \mathbf1_{\{C\cap A\ne\varnothing\}},\\
 \mathcal B_{H,F}(q)
 &=v_F E_{\mathbb Q_{H,F}\otimes\nu_q}
       [\mathbf1_{\{C\cap A=\varnothing\}}(1-r_{H,A}(C))].
 \end{split}
 \tag{PF9}
\]

Both are nonnegative, and PF8 gives the exact decomposition

\[
 \boxed{
 v_F-E_{\nu_q}\operatorname{Var}_{\mu_{H,A}}F
   =\mathcal I_{H,F}(q)+\mathcal B_{H,F}(q).}
 \tag{PF10}
\]

The second quantity is the complement pin-likelihood contribution.
It is defined in the actual source-current law; no independent
components or independent annuli have been introduced.

The switching lemma gives, with every marked coincidence retained,

\[
 Q_H^{xy,\varnothing}(i\in C_x)
   =\frac{G_H(x,i)G_H(y,i)}{G_H(x,y)}.
 \tag{PF11}
\]

In partition notation the numerator is `Z_(x triangle i)` times
`Z_(y triangle i)`, and switching along a path from the marked component
to `i` gives `Z_(x triangle y) Z_empty` times the event on the left.
For `x=y` this is the usual double-vacuum connection identity
`Q(i in C_x)=G_H(x,i)^2`. If `i=x` or `i=y`, both sides are one.

Consequently, under the source-weighted law,

\[
 \mathbb Q_{H,F}(i\in C)=\frac{(c_i^F)^2}{v_F},\qquad
 E_{\mathbb Q_{H,F}}\sum_{i\in C}w_i
       =\frac1{v_F}\sum_iw_i(c_i^F)^2.
 \tag{PF12}
\]

Conditional on `C`, the no-hit probability is
`product_(i in C intersect S)(1-q_i)`. Its union bound, followed by
PF12, proves the finite estimate

\[
 \boxed{
 0\le\mathcal I_{H,F}(q)
  =v_F E_{\mathbb Q_{H,F}}
          \left[1-\prod_{i\in C\cap S}(1-q_i)\right]
  \le\sum_iq_i(c_i^F)^2.}
 \tag{PF13}
\]

For `q_i=tanh(t w_i)` and the pin-generating source
`X=sum_i w_i sigma_i`, this is at most

\[
 t\sum_iw_i(c_i^F)^2
 \le t\left(\max_{i\in S}c_i^F\right)
       \operatorname{Cov}_{\mu_H}(F,X).
 \tag{PF14}
\]

Taking `F=X` proves PF1 because `sum_i w_i c_i=v`.
The product Efron--Stein bound [IP15][IP] gives, in the same notation,

\[
 \operatorname{Var}_{\nu_q}(\mu_{H,A}F)
 \le\sum_iq_i(1-q_i)(c_i^F)^2
 \le\sum_iq_i(c_i^F)^2.
 \tag{PF15}
\]

Thus the same source-row square budget pays both direct current
interception and the fluctuation of the conditional source mean.
This is consistent with the existing single-pin regression identity.

More explicitly, if `A={i}`, then whenever `C` avoids `i`, both
probabilities in PF4 are exactly `1/2`. Hence `r=1`,
`B_(H,F)({i})=0`, and the entire deterministic one-pin loss is
`(c_i^F)^2`. For two distinct pins `A={i,j}`, the surviving ratio is

\[
 r_{H,\{i,j\}}(C)
   =\left[\frac{1+G_{H\setminus C}(i,j)}{1+G_H(i,j)}\right]^2.
 \tag{PF16}
\]

The complement contribution therefore begins with a change in joint
pin agreement. A lower bound for the size of `C` alone does not
control it.

## 4. Fixed-source free exhaustion

For the prescribed infinite critical free state `mu`, fix a finite
source `F`, the finite pin set `S`, and their coefficients. Exhaust the
lattice by finite free graphs `H_n` containing these supports. The
finite spin marginals, all pin-event probabilities, and conditional
source moments converge. Every prescribed pin event has positive
probability by finite energy. In particular

\[
 v_{F,n}-E_{\nu_q}\operatorname{Var}_{\mu_{H_n,A}}F
 \longrightarrow
 v_F-E_{\nu_q}\operatorname{Var}_{\mu_A}F.
 \tag{PF17}
\]

The source rows also converge. Set
`b_F(q)=sum_i q_i (c_i^F)^2` in the original infinite state and
`D_F(q)=v_F-E_(nu_q) Var_(mu_A) F`. Equations PF10 and PF13 imply

\[
 \begin{split}
 0&\le\limsup_n\mathcal I_{H_n,F}(q)\le b_F(q),\\
 D_F(q)-b_F(q)
 &\le\liminf_n\mathcal B_{H_n,F}(q)
 \le\limsup_n\mathcal B_{H_n,F}(q)\le D_F(q).
 \end{split}
 \tag{PF18}
\]

Negative lower bounds in the second line can of course be replaced
by zero. These ordered limits suffice for every conclusion below.
No assertion that the complete marked current component is almost
surely finite in infinite volume is needed; nor is any convergence
of the individual component functionals assumed.

## 5. The actual fixed-time critical variance loss is complement feedback

Use the original profile and normalization of [IP17--IP18][IP]:

\[
 Y_R=\sum_x f(x/R)\sigma_x,\qquad
 V_R=\operatorname{Var}_\mu Y_R,\qquad
 X_R=Y_R/\sqrt{V_R},\qquad
 \rho_R=\sqrt{\chi_R/R^3},\qquad
 \operatorname{Var}_\mu X_R=1.
 \tag{PF19}
\]

Here `f` is a fixed nonzero nonnegative compact smooth function.
For each fixed `R`, the actual pin set is finite and
`q_(R,i)=tanh(t f(i/R)/sqrt(V_R))`. The original row estimate gives
`M_R <= C_f rho_R`, and infrared control gives
`rho_R <= C R^(-1/2) -> 0`. Thus

\[
 \limsup_n\mathcal I_{H_n,X_R}(q_{R,t})
 \le C_f t\rho_R.
 \tag{PF20}
\]

Let `mu_(R,t)` be the actual tilt by `exp(t X_R)`, and let
`hat mu_(R,t)=E_(nu_(R,t)) mu_A`. The already proved scalar comparison
[IP27][IP], valid uniformly for `0<=t<=T<infinity`, is

\[
 \left|\operatorname{Var}_{\widehat\mu_{R,t}}X_R
       -\operatorname{Var}_{\mu_{R,t}}X_R\right|
 \le C_{f,T}\rho_R\sqrt{\log(e/\rho_R)}.
 \tag{PF21}
\]

It follows from the ordered spin coupling and its `O_T(rho_R)`
first-moment cost by truncating uniform subGaussian scalar tails.
No fourth-deficit premise enters that estimate.

Total variance for the independent-pin mixture gives

\[
 D_{X_R}(q_{R,t})
  =1-\operatorname{Var}_{\widehat\mu_{R,t}}X_R
      +\operatorname{Var}_{\nu_{R,t}}(\mu_AX_R).
 \tag{PF22}
\]

The last term is at most `C_f t rho_R` by PF15. Combining PF18--PF22
proves the paid original-model comparison

\[
 \boxed{
 \limsup_{n\to\infty}
 \left|\mathcal B_{H_n,X_R}(q_{R,t})
       -\left(1-\operatorname{Var}_{\mu_{R,t}}X_R\right)\right|
 \le C_{f,T}\rho_R\sqrt{\log(e/\rho_R)}.}
 \tag{PF23}
\]

The free exhaustion is taken at fixed `R,t`, before the critical
scale limit. Hence, if an order-one variance decrease occurs at a
fixed normalized time along some critical scales, an order-one
complement pin-likelihood contribution occurs on precisely those
scales. Direct interception and conditional-mean fluctuations both
vanish there. PF23 does not supply such a variance-decrease floor.

The companion [IP30--IP33][IP] also shows that the expected nonlinear
Schur slack equals this same variance decrease up to a vanishing
error. The pointwise complement contribution PF9 and that Schur
slack are different quantities; no equality between them is asserted.
Their averaged asymptotic agreement follows from their respective
paid direct-interception and Gaussian-regression budgets.

## 6. A sharper direct-hit bound in the magnetic pressure window

Keep the original pressure notation of [spatial-pressure-response][SP]:

\[
 R=P(h)^{-1/3},\qquad
 Y_R=\sum_x f(x/R)\sigma_x,\qquad
 V_R=\operatorname{Var}_\mu Y_R,\qquad
 z_R=h^2V_R.
 \tag{PF24}
\]

The observed source is now `F=hY_R`, so its variance is exactly `z_R`.
The pins are generated by `X=hS_D`, with `D` any finite subset of
`B_L`, and have independent probability `q_i=tanh h` on `D`.
They may all lie outside the observation support. Assume `R>=1` and
`L>=R`. SP7 gives the all-location row bound

\[
 c_i^F\le
 C_f\frac{hV_R}{R^3}\frac1{1+|i|_\infty/R}.
 \tag{PF25}
\]

In dimension three its squared spatial weight obeys

\[
 \sum_{i\in B_L}(1+|i|_\infty/R)^{-2}
 \le C R^3(L/R).
 \tag{PF26}
\]

For example, group sites into shells of width comparable to `R`:
the shell at distance `kR` has at most `C R^3(k+1)^2` sites and
squared weight at most `C(k+1)^(-2)`. There are `O(L/R)` shells.
Using `q_i<=h`, PF13, and the fixed-source exhaustion therefore gives

\[
 \boxed{
 \frac{\limsup_n\mathcal I_{H_n,hY_R}(q_D)}{z_R}
 \le
 \min\!\left\{1,\ C_f\frac{hV_R}{R^3}\frac LR\right\}
 =\min\!\left\{1,\ C_f z_R\frac{P(h)}h\frac LR\right\}.}
 \tag{PF27}
\]

The untruncated upper bound `C_f z_R (P(h)/h) (L/R)` also holds for
`Var_(nu_q)(mu_A(hY_R))/z_R`, by PF15. This improvement uses the
square of the actual inverse-distance row; replacing one row by
its maximum would give a quadratic radius cost.

At the source-response escape scale, put

\[
 L=\left\lceil\frac{\ell R}{\sqrt{z_R}}\right\rceil,
 \qquad \ell\ge\max\{1,\sqrt{z_R}\}.
\]

Then `L>=R`, ceiling effects change only a constant, and PF27 becomes

\[
 \boxed{
 \frac{\limsup_n\mathcal I_{H_n,hY_R}(q_D)}{z_R}
 \le\min\!\left\{1,\ C_f\ell\sqrt{z_R}\frac{P(h)}h\right\}.}
 \tag{PF28}
\]

Thus literal interception is negligible whenever
`ell sqrt(z_R) P(h)/h -> 0`. In particular this holds on the collapsing
branch `z_R<=1` throughout the already paid product-approximation window
`ell^2 P(h)/h -> 0` of [IP34--IP36][IP]. That window controls the
Wasserstein distance for the **pressure-normalized** observation
`hY_R`. It does not automatically give a relative variance comparison
after division by `z_R`; PF28 is a direct current statement and makes
no such inference. No homogeneous-pressure capture is concluded.

## 7. What is paid, and what is still missing

The finite identities and bounds above pay the following concrete
claims in the original model: the exact plus-pin component likelihood,
the positive interception/feedback split, the source-weighted direct-hit
budget, its disappearance at fixed variance-normalized source time,
and its linear radius bound in the pressure observation experiment.

The missing lower estimate concerns the actual joint all-plus
probability after deletion of the source component. Mere component
mass or independent pin density does not estimate this likelihood
change. The one-pin and two-pin formulas PF16 make the distinction
explicit. In particular, replacing PF4 by one throughout the component
experiment would remove the only term able to pay an order-one
fixed-time variance decrease in the critical limit.

The argument does not prove a positive Binder floor, a fixed-time
variance response, bounded physical capture of homogeneous pressure,
the required boundary load upper bound, or the full conformal-limit
proposition with fixed pure-power normalization.

### Provenance and exact reading scope

- Phase 1 [ghost-critical-geometry, GG7--GG8][GG], read in full at
  `ad44e35149b82033b1705c47aabe30227b469c73`: the exact finite positive-field
  component partition identity. Its other historical candidate claims
  are not assumptions of this note.
- The ordinary switching lemma used for PF11 has the same finite
  current convention as that source and Aizenman--Duminil-Copin,
  [arXiv:1912.07973v4, Sections 3.1--3.2][ADC]. Repeated formal marks
  have been checked explicitly in PF11.
- [independent-pins.md][IP], read in full: IP3--IP15 for the paid
  product replacement and product-record concentration; IP17--IP27
  for the actual critical normalization and scalar moment comparison;
  IP34--IP36 for the exact pressure observation window. The older
  single-pin regression and all-plus Schur comparisons retain the
  provenance recorded there.
- [spatial-pressure-response.md][SP], SP2 and SP7: the already proved
  original-state susceptibility normalization and inverse-distance
  covariance row. PF26--PF28 sum its square and introduce no new
  spatial decay or finite-field mass hypothesis.

[GG]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md
[ADC]: https://arxiv.org/html/1912.07973v4
[IP]: independent-pins.md
[SP]: spatial-pressure-response.md
