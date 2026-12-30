# Relative single-component response and variance-loss selected laws

Date: 2026-10-29. Seventh exploration batch, baseline
`main@9d328408537c028a3687382f527a8eb20de97dbd`.
The unit ENTRY was reread in full. This is an author derivation, not an
independent review. The original critical non-Gaussian conformal-limit
problem remains open.

## 1. Outcome and distinction from the previous interfaces

This note keeps **one original source-weighted sourced-plus-vacuum
complete component**, including repeated marks and all original current
counts. It proves a relative comparison between that component's
nonlinear magnetic feedback and its zero-field free-variance loss.
The comparison holds as a measure on the entire original experiment,
so arbitrary spatial, source-pair, or internal-current labels survive.

The new point is relative control of a possibly vanishing response
mass. Previous [PC](pin-complement-scale.md) controlled paired hard-pin
likelihoods with an absolute error paid by `T^3 M+T^2 mathfrak b`.
The theorem below instead controls the original soft response, relative
to its actual average one-component variance loss. It does not assert
a corresponding relative hard-pin error.

Write `v=mu_H X^2`, `K=-kappa_4,H(X)>0`, and let `b` be the largest
inverse squared Lee--Yang zero of the original source. Let `C` be the
complete marked component and `D=H minus C`. Put

\[
 \delta_C=v-\mu_DX_D^2,\qquad
 \bar\delta=E_Q\delta_C=\frac{K}{2v},\qquad
 \Delta_C(t)=F_H(t)-F_D(t).
 \tag{RR1}
\]

For `r=bT^2<1`, define

\[
 S(r)=\frac{5r-3r^2}{(1-r)^2},\qquad
 q(r)=\frac{S(r)+5r}{3}.
 \tag{RR2}
\]

Then the finite original-law statement is

\[
 \boxed{
 E_Q\sup_{0<t\le T}
 \left|\frac{1-e^{-2\Delta_C(t)}}{t^2}-\delta_C\right|
 \le\bar\delta\,q(r).}
 \tag{RR3}
\]

For `0<=r<=1/8`, `q(r)<=4r`. In particular the feedback-selected
component law is within `q(r)` in total variation of
`delta_C Q/bar delta`, provided its response mass is positive.
The bounds below give that positivity whenever `q(r)<1`.

The same result holds for **pure interaction deletion**, with a
relative direct-source error. In the actual critical model this error
is `O_f(eta_R^2)`, using the already proved magnetic crossover bound.
Consequently the useful window is

\[
 b_R T_R^2\longrightarrow0.
 \tag{RR4}
\]

The conservative sufficient window `T_R=o(B_R^{-1/4})` follows from
`b_R<=sqrt(B_R/12)`. The exact root parameter can give a longer
window. This concerns the *distribution of the components responsible
for the response*, not merely a Taylor expansion of its total mass.
It supplies no positive lower bound for that mass at fixed time.

## 2. The finite original law and inherited identities

Let `H` be a finite free zero-field ferromagnetic pair Ising graph,
and let `w_i>=0` be a nonzero source. Throughout,

\[
 X=\sum_iw_i\sigma_i,\quad
 F_A(t)=\log\mu_Ae^{tX_A},\quad
 X_A=\sum_{i\in A}w_i\sigma_i,\quad
 0<v=F_H''(0)\le1.
 \tag{RR5}
\]

The restriction on `v` is convenient for the critical application;
the relative formulas below retain their displayed `v` factors.
Every induced graph has its original internal couplings and the
restricted, **unrenormalized** source.

The original law `Q=Q_(H,w)` first samples the ordered marks `(a,b)`
with weight `w_a w_b G_H(a,b)/v`, then independent original currents
with boundaries `a triangle b` and `emptyset`. It retains the full
union component `C` of the marked vertex `a`. When `a=b`, the marked
vertex is still retained. No third current is introduced.

For this exact law, the inherited finite-field component identity is

\[
 F_H''(t)=vE_Qe^{-2\Delta_C(t)}.
 \tag{RR6}
\]

This is Phase 1 [GG7--GG8][GG], reproduced in the preceding batch's
[CD5](current-deletion-flow.md). It retains the exterior partition
function squared. Its quadratic expansion gives RR1. The new
comparison below uses this identity, not a different Palm law.

For every induced free graph define

\[
 U_m(A)=(-1)^{m-1}\kappa_{2m,A}(X_A)\ge0.
 \tag{RR7}
\]

The zero-field coupling monotonicity of Camia--Jiang--Newman,
[Theorem 1][CJN], together with its repeated-index scope and the
nonnegative multilinear coefficients, gives

\[
 0\le U_m(D)\le U_m(H),\qquad m\ge1.
 \tag{RR8}
\]

To implement a free deletion, first lower the removed couplings to
zero on the same vertex set and then set the removed source
coefficients to zero. This is exactly the scope used in CD9--CD10.
No nonzero-field cumulant monotonicity is assumed.

The inherited bounded-source Lee--Yang product and its coefficients
are

\[
 e^{F_H(z)}=\prod_\ell(1+\lambda_\ell z^2),\qquad
 b=\max_\ell\lambda_\ell>0,
 \qquad U_m(H)=\frac{(2m)!}{m}\sum_\ell\lambda_\ell^m.
 \tag{RR9}
\]

In particular,

\[
 v=2\sum_\ell\lambda_\ell,\quad
 K=12\sum_\ell\lambda_\ell^2,\quad
 b\le\sqrt{K/12}.
 \tag{RR10}
\]

RR8 and high-order roots of RR9 imply that every complement's nearest
zero is no closer to the origin. Thus all logarithms below have the
same analytic branch on `|z|<b^(-1/2)`. This controls the nearest zero;
it does not order all individual zeros under coupling changes.

## 3. A relative average bound for every cumulant decrement

Put `L_m(C)=U_m(H)-U_m(D)>=0`. At `t=i sqrt(z)`, RR6 becomes

\[
 1+\sum_{m\ge1}\frac{U_{m+1}(H)}{v(2m)!}z^m
 =E_Q\exp\left\{
       2\sum_{m\ge1}\frac{L_m(C)}{(2m)!}z^m\right\},
 \qquad 0\le z<b^{-1}.
 \tag{RR11}
\]

This is the nonnegative-series identity already used in CD13.
Retaining only the linear occurrence of `L_m` in the coefficient of
`z^m` proves the following consequence:

\[
 \boxed{
 E_QL_m(C)\le\frac{U_{m+1}(H)}{2v},\qquad m\ge1.}
 \tag{RR12}
\]

At `m=1` there are no other terms and equality holds. The higher terms
discarded here are nonnegative products of actual cumulant decrements;
there is no cancellation or change of the component law in RR12.

RR9 pays the right side by the original fourth amplitude:

\[
 U_{m+1}(H)
 \le\frac{(2m+2)!}{12(m+1)}b^{m-1}K
 =\frac{(2m+1)(2m)!}{6}b^{m-1}K.
 \tag{RR13}
\]

Expand `Delta_C(t)` in the common zero-free disk. Since `L_1=delta_C`,
absolute convergence and RR12--RR13 give

\[
 \begin{aligned}
 E_Q\sup_{0<t\le T}
 \left|\frac{\Delta_C(t)}{t^2}-\frac{\delta_C}{2}\right|
 &\le\sum_{m\ge2}\frac{T^{2m-2}E_QL_m}{(2m)!}\\
 &\le\frac{K}{12v}
           \sum_{m\ge2}(2m+1)(bT^2)^{m-1}.
 \end{aligned}
\]

The geometric sum is `S(r)`. Hence

\[
 \boxed{
 E_Q\sup_{0<t\le T}
 \left|\frac{\Delta_C(t)}{t^2}-\frac{\delta_C}{2}\right|
 \le\frac{\bar\delta}{6}S(r).}
 \tag{RR14}
\]

All quotients at zero have their continuous limiting values. The
supremum can therefore also include zero by that convention.
The new use of RR11 is its *linear cumulant-decrement term*, followed
by a relative measure comparison; CD14 instead retained powers of the
first decrement to control jump moments.

The latter inherited moment bound, needed once here, is

\[
 E_Q\delta_C^2\le\frac{10}{3}b\bar\delta.
 \tag{RR15}
\]

It follows either from CD15, or from the `z^2` coefficient in RR11
and `U_3<=20bK`. GG22 gives a somewhat better constant; optimizing it
is unnecessary for the present comparison.

## 4. Nonlinear feedback as a labelled finite measure

GKS gives `Delta_C(t)>=0`. For nonnegative `x,y`,

\[
 |e^{-x}-e^{-y}|\le|x-y|,
 \qquad 0\le y-(1-e^{-y})\le y^2/2.
 \tag{RR16}
\]

Apply RR16 with `x=2 Delta_C(t)` and `y=t^2 delta_C`. Pointwise,

\[
 \left|\frac{1-e^{-2\Delta_C(t)}}{t^2}-\delta_C\right|
 \le2\left|\frac{\Delta_C(t)}{t^2}-\frac{\delta_C}{2}\right|
       +\frac{t^2\delta_C^2}{2}.
\]

RR14--RR15 now give RR3. This proves a bound on the expectation of
the **supremum** of the density error, not only the supremum of
separate expectation bounds.

Let `Omega` carry the full original current experiment, and define
positive finite measures on it by

\[
 d\nu_t^\Delta=(1-e^{-2\Delta_C(t)})\,dQ,
 \qquad d\rho_t=t^2\delta_C\,dQ,
 \qquad dQ_\delta=\frac{\delta_C}{\bar\delta}\,dQ.
 \tag{RR17}
\]

For signed measures write `||xi||_var=int |d xi|`. For probabilities,
`d_TV(P,Q)=||P-Q||_var/2`. RR3 implies simultaneously

\[
 \boxed{
 \|\nu_t^\Delta-\rho_t\|_{\rm var}
       \le t^2\bar\delta q(r),\qquad
 \left|\frac{\beta_\Delta(t)}{t^2\bar\delta}-1\right|
       \le q(r),
 \quad \beta_\Delta(t)=\nu_t^\Delta(\Omega).}
 \tag{RR18}
\]

In particular `beta_Delta(t)>0` for `0<t<=T` if `q(r)<1`.
Whenever that mass is positive, normalization gives

\[
 d_{\rm TV}\left(
       \frac{\nu_t^\Delta}{\beta_\Delta(t)},Q_\delta\right)
       \le q(r).
 \tag{RR19}
\]

Here is the normalization calculation. For positive measures `nu,rho`
of masses `a>0,m>0`, add and subtract `nu/m` to get

\[
 \frac12\left\|\frac{\nu}{a}-\frac{\rho}{m}\right\|_{\rm var}
 \le\frac{|a-m|+\|\nu-\rho\|_{\rm var}}{2m}
 \le\frac{\|\nu-\rho\|_{\rm var}}m.
 \tag{RR20}
\]

This is a total-variation statement on the actual component experiment,
not a metric on the spin field. It remains valid after every measurable
projection to labels. In particular, no independence of endpoint marks,
internal counts, component geometry, or unused exterior currents is
required. The label can be chosen after inspecting the full experiment.

There is also a relative quenched statement under the explicitly
loss-selected law. Since every realized marked component contains
positive source weight, `delta_C>0` on `Q`'s support. RR14 gives

\[
 E_{Q_\delta}\sup_{0<t\le T}
 \left|\frac{2\Delta_C(t)}{t^2\delta_C}-1\right|
 \le\frac{S(r)}3.
 \tag{RR21}
\]

Markov's inequality turns this into a quantitative probability bound.
The bias by `delta_C` is stated explicitly; RR21 is not concentration
under unweighted `Q` around a positive constant.

## 5. Removing the direct-source channel without losing relativity

For each realized `C`, use the *same* restricted source `X_D` in the
original full graph and in its actual induced free complement. Define

\[
 \begin{gathered}
 F_H^D(t)=\log\mu_He^{tX_D},\qquad
 J_C(t)=F_H^D(t)-F_D(t)\ge0,\qquad
 A_C(t)=F_H(t)-F_H^D(t)\ge0,\\
 \Delta_C=A_C+J_C,\qquad
 a_C=v-\mu_HX_D^2,\qquad
 d_C=\mu_HX_D^2-\mu_DX_D^2,\qquad
 \delta_C=a_C+d_C.
 \end{gathered}
 \tag{RR22}
\]

Both variance differences are nonnegative. The first changes only the
source. The second removes the actual physical interactions while
keeping the remaining source identical. These are the QD17--QD23
quantities, and the distinction is retained here.

Put

\[
 c_i=\mu_H(X\sigma_i),\qquad M=\max_{w_i>0}c_i,
 \qquad q_C^{\rm src}=\sum_{i\in C}w_ic_i.
\]

The inherited exact marked-component visit identity and GHS imply

\[
 \begin{gathered}
 Q(i\in C)=c_i^2/v,\qquad
 E_Qq_C^{\rm src}\le M^2,\\
 0\le A_C(t)\le t^2q_C^{\rm src},\qquad
 0\le a_C/2\le q_C^{\rm src}.
 \end{gathered}
 \tag{RR23}
\]

For completeness, the expectation is
`v^(-1) sum_i w_i c_i^3<=M^2`, because `sum_i w_i c_i=v`.
For the pressure bound interpolate the source from `X_D` to `X`;
GHS bounds the magnetization of `X_C` in each nonnegative interpolating
field by `t Cov_H(X_C,X)`. The variance bound follows from
`a_C=2q_C^src-mu_H X_C^2`.

Both `A_C(t)/t^2` and `a_C/2` lie in `[0,q_C^src]`, so their
**difference** has absolute value at most `q_C^src`. RR14 therefore
gives the paired pure-interaction estimate

\[
 \boxed{
 E_Q\sup_{0<t\le T}
 \left|\frac{J_C(t)}{t^2}-\frac{d_C}{2}\right|
 \le\frac{\bar\delta}{6}S(r)+M^2.}
 \tag{RR24}
\]

This is an averaged relative comparison, not the unproved deterministic
inequality `J_C(t)<=t^2 d_C/2` for every component and every time.

Since `d_C<=delta_C`, RR15--RR16 yield

\[
 \boxed{
 E_Q\sup_{0<t\le T}
 \left|\frac{1-e^{-2J_C(t)}}{t^2}-d_C\right|
 \le\bar\delta q(r)+2M^2.}
 \tag{RR25}
\]

There is a bound with the *full* variance decrement at the same cost:
subtract the two feedback densities, use
`0<=e^(-2J)-e^(-2Delta)<=2A`, and apply RR3. Thus

\[
 E_Q\sup_{0<t\le T}
 \left|\frac{1-e^{-2J_C(t)}}{t^2}-\delta_C\right|
 \le\bar\delta q(r)+2M^2.
 \tag{RR26}
\]

Let

\[
 \begin{gathered}
 d\nu_t^J=(1-e^{-2J_C(t)})dQ,
 \quad\beta_J(t)=\nu_t^J(\Omega),\quad
 \bar d=E_Qd_C,\\
 \zeta=\frac{2M^2}{\bar\delta}=\frac{4vM^2}{K},
 \qquad \epsilon_T=q(r)+\zeta.
 \end{gathered}
 \tag{RR27}
\]

RR23 implies `bar d>=bar delta(1-zeta)`. RR26 gives

\[
 \left|\frac{\beta_J(t)}{t^2\bar\delta}-1\right|
       \le\epsilon_T.
 \tag{RR28}
\]

If `epsilon_T<1`, then `beta_J(t)>0` for every `0<t<=T`, and

\[
 \boxed{
 d_{\rm TV}\left(\frac{\nu_t^J}{\beta_J(t)},Q_\delta\right)
       \le\epsilon_T.}
 \tag{RR29}
\]

If `bar d>0`, put `dQ_d=d_C dQ/bar d`. Whenever `beta_J(t)>0`,
RR25 and RR20 also give

\[
 d_{\rm TV}\left(\frac{\nu_t^J}{\beta_J(t)},Q_d\right)
 \le\frac{\bar\delta q(r)+2M^2}{\bar d}
 \le\frac{q(r)+\zeta}{1-\zeta}\quad(\zeta<1).
 \tag{RR30}
\]

If a particular finite graph has no pure interaction response, its
`beta_J(t)` is zero and that probability is not defined. None of the
normalization claims is made without its positive-mass condition.

### A lower transfer for arbitrary actual component labels

For every measurable `0<=h<=1` on the original experiment, RR26 says

\[
 E_Q[h(1-e^{-2J_C(t)})]
 \ge t^2\left(E_Q[h\delta_C]-\bar\delta\epsilon_T\right).
 \tag{RR31}
\]

Thus a label carrying a fraction `gamma` of the actual one-component
variance-loss budget carries at least
`t^2 bar delta (gamma-epsilon_T)` of pure interaction feedback.
One may instead use the pure loss `d_C` and RR25. This transfer pays
the original-law interaction change; it does not replace the free
complement by a pinned model or by an independent component.

The supremum versions also allow a measurable time `tau(omega)` in
`(0,T]`. For example, the finite measures with densities
`1-e^(-2J_C(tau))` and `tau^2 d_C` differ in variation by at most
`T^2[bar delta q(r)+2M^2]`. A normalized comparison then requires
the reference mass `E(tau^2 d_C)` to exceed the chosen error bound.
A component-dependent clock is not silently replaced by a deterministic
time in this statement.

## 6. Critical normalization, growing times, and the unpaid amplitude

Return to the prescribed critical infinite free state, a fixed compact
nonnegative smooth source, and its variance-normalized `X_R`. Keep
the original coefficients in every finite free exhaustion volume.
Write `B_R=-kappa_4(X_R)`, `W_R=sum_i w_i`, and use the already proved
quantities from PE and CD:

\[
 M_RW_R\le A_f,\qquad
 \eta_R=m_c(W_R\|w\|_\infty)\longrightarrow0,
 \qquad B_RW_R^2\eta_R^2\ge\frac38.
 \tag{RR32}
\]

Therefore the direct-source contribution is negligible **relative to
the original fourth amplitude**:

\[
 \boxed{
 \frac{4M_R^2}{B_R}
 \le\frac{32A_f^2}{3}\eta_R^2\longrightarrow0.}
 \tag{RR33}
\]

At fixed `R`, first let the outer free graph exhaust. Then `v_H->1`,
`K_H->B_R`, and all finite source moments and MGFs converge. The row
bound is uniform, and finite-volume `b_H` is bounded by
`sqrt(B_R/12)`. Hence RR29--RR31 hold as ordered finite-experiment
`limsup_H` statements with error

\[
 q(T_R^2\sqrt{B_R/12})+O_f(\eta_R^2)
 \tag{RR34}
\]

whenever its first argument is below one. No limiting complete
component law is needed. If one retains the actual infinite-source
nearest-zero parameter, obtained from the inherited bounded-source
Lee--Yang product, `b_R T_R^2` can replace this conservative argument.

In particular, along a hypothetical `B_R->0` branch,

\[
 T_R^4B_R\longrightarrow0
 \quad\Longrightarrow\quad
 \text{the pure-feedback-selected original component law and }
 Q_\delta\text{ have TV difference tending to zero.}
 \tag{RR35}
\]

The same holds for `Q_d`; its normalization is asymptotically the same
by RR33. Each scale is first treated at its finite prescribed horizon.
The result also gives, uniformly for `0<t<=T_R`,

\[
 E_Q(1-e^{-2J_C(t)})
 =\frac{B_Rt^2}{2}
       [1+O(b_RT_R^2)+O_f(\eta_R^2)]
 \tag{RR36}
\]

with the finite-exhaustion interpretation above. The unlabelled
version of such a response expansion is already available from the
scalar Lee--Yang product. RR24--RR31 add the original-component
relative density control, including pure interaction and arbitrary
labels; this is the substantive addition here.

There is a clear remaining scale obstruction. RR9 gives

\[
 K\le6bv,\qquad \bar\delta\le3b.
 \tag{RR37}
\]

Thus on a window where `bT^2->0`, the total response mass also goes
to zero: `T^2 bar delta<=3bT^2`. The theorem describes that vanishing
mass accurately and transfers its labelled allocation. It cannot by
itself produce an order-one response or compress a growing current
deletion cascade into one component. Entering `bT^2` of order one or
larger requires an estimate beyond the absolute power-series bound
used here. Nor does a labelled variance-loss allocation prove that
its *unweighted* original probability has a positive limit.

## 7. What direct paired pins do provide, and what remains missing

One exact cancellation from the paired-pin exploration is useful to
record without overstating it. Fix a deterministic complement `D`
and use the same source `u=w 1_D` on the original graph and on `D`.
Let `Q_pin` be its ordinary independent Poisson record at time `t`,
and put

\[
 K_D^{\rm pin}(A)=\log\frac{\mu_H(\sigma_A=+)}
                                      {\mu_D(\sigma_A=+)}\ge0,
 \quad J_D(t)=F_H^D(t)-F_D(t).
\]

Let `P_H,P_D` be the two actual field-record laws from PP18a/PC5.
Their densities relative to the same `Q_pin` obey exactly

\[
 \frac{dP_H}{dP_D}=e^{K_D^{\rm pin}-J_D(t)},
 \qquad E_{P_D}e^{K_D^{\rm pin}}=e^{J_D(t)}.
 \tag{RR38}
\]

Adding a previously absent pin multiplies the agreement ratio by
`(1+m_i^H(A))/(1+m_i^D(A))>=1`, by positive-field GKS. Thus
`K_D^pin` increases in the record counts. The density `dP_D/dQ_pin`
also increases in those counts. Product association and Jensen give

\[
 \boxed{
 0\le E_{Q_{\rm pin}}K_D^{\rm pin}
 \le E_{P_D}K_D^{\rm pin}\le J_D(t).}
 \tag{RR39}
\]

This fixes the sign of the paired bias. Equivalently, the reverse
entropy of the field-record law is monotone for this coupling increase
at a common source. It does not bound the bias by a vanishing multiple
of `J_D(t)` or of the zero-field variance decrement. The required
relative fluctuation estimate under ordinary pins is still absent.
The present RR3--RR35 theorem concerns soft feedback on the original
current law and does not claim that extra hard-pin step.

The shared-pin variance term makes the remaining limitation explicit.
Fix `D` and the same restricted source `u=w 1_D`. On `D` put
`Delta G_ij=G_H(i,j)-G_D(i,j)>=0`; its diagonal is zero. For independent
`N_i~Poisson(tu_i)`, define only the quadratic proxy
`Y_C=(1/2) sum_(i,j in D) Delta G_ij N_i N_j`. Then

\[
 \boxed{
 \operatorname{Var}_{Q_{\rm pin}}Y_C
 =t^3\sum_i u_i\left(\sum_j u_j\Delta G_{ij}\right)^2
   +\frac{t^2}{2}\sum_{i,j}u_i u_j(\Delta G_{ij})^2.}
 \tag{RR40}
\]

Indeed, write `Y_C=sum_(i<j) Delta G_ij N_i N_j`. Disjoint index pairs
have zero covariance. Equal pairs contribute
`lambda_i lambda_j+lambda_i^2 lambda_j+lambda_i lambda_j^2`, and pairs
sharing only `i` contribute `lambda_i lambda_j lambda_k`, with
`lambda_i=tu_i`. Grouping these terms gives RR40, including its factor
`1/2`. Thus the first term records two pair contributions sharing one
pin, while the second records the repeated pair.

Since `sum_j u_j Delta G_ij<=c_i<=M` and
`d_C=sum_(i,j)u_i u_j Delta G_ij`, the available generic bound is

\[
 \boxed{
 t^3\sum_i u_i\left(\sum_j u_j\Delta G_{ij}\right)^2
 \le t^3 M d_C,\qquad
 E_Q\left[t^3\sum_i u_i
              \left(\sum_j u_j\Delta G_{ij}\right)^2\right]
 \le\frac{t^3 M K}{2v}.}
 \tag{RR41}
\]

The last inequality uses `d_C<=delta_C` under the unchanged original
current law. Even if the repeated-pair term is separately paid, this
generic shared-pin bound leads by Cauchy--Schwarz to a contribution of
order `sqrt(MB)` at fixed time and unit variance. Making that bound
`o(B)` would require `M/B->0`; RR33 only gives `M^2/B->0` and does not
imply it. This is a limitation of the displayed upper bound, not an
actual fluctuation lower bound or a counterexample. In particular,
`Y_C` is not identified with the full hard-pin log likelihood.

The tempting deterministic inequality
`J_D(t)<=t^2[Var_H(X_D)-Var_D(X_D)]/2` was explored but is neither
proved nor used. Separate GHS inequalities and zero-field cumulant
monotonicity do not, without an additional argument, imply it.
In particular, the difference of two Lee--Yang zero measures is not
known here to be a positive measure. No numerical finite-graph
exploration is treated as a proof of that missing comparison.

## Sources and exact adoption

- [Current deletion flow](current-deletion-flow.md), published at
  `d544628bd040d602f735c20fbd9ace3ccf9d4d3a`, read in full: CD5,
  CD9--CD15 supply the original identity, zero-field monotonicity,
  common zero-free disk, and the existing second loss moment. RR12
  extracts another positive coefficient term; RR14--RR35 are the
  relative labelled consequence proved here.
- [Phase 1 GG][GG], pinned at
  `ad44e35149b82033b1705c47aabe30227b469c73`, blob
  `9e5ec48820dd6140f3dfc435b22e4e8b6488d24b`, read in full for
  provenance. GG7--GG8, GG15--GG25 are inherited finite-field and
  sixth-order results. Its historical review labels are not used as
  a new certification.
- Camia--Jiang--Newman, [arXiv:2207.12247v2][CJN], Theorem 1 and
  the weighted-source first-zero argument in Theorem 2: the primary
  statement was reopened at its zero-field, pair-interaction,
  repeated-mark scope. No all-zero monotonicity or nonzero-field
  extension is adopted.
- [Quenched deletion pressure][QD], QD17--QD23, already read in full
  at the preceding batch, supplies the direct-source/pure-interaction
  split and its exact original-model meaning. RR23 reconstructs the
  short source bound needed here; RR24--RR33 retain its relative cost.
- [Two-channel deletion][DG], read at the current baseline, blob
  `2c4a81c6ee3b3a10f53f30d75dfbf14cd0034ec9`: DG14--DG16 already
  give a deterministic lower certificate and a quadratic-moment
  pressure lower bound. No certificate floor is borrowed. The current
  relative law theorem is not a replacement for its missing actual
  transmission estimate.
- [Pin complement scale](pin-complement-scale.md) and
  [pin Poissonization](pin-poissonization.md), PC5/PP18a, for RR38's
  exact common-reference path density. RR39 is the paired mean
  cancellation; no unproved relative pin-error estimate is used.
- [Pin evolution](pin-evolution.md), PE7--PE12, for the original
  critical lower constraint in RR32. Its use is algebraic and preserves
  the fixed infinite-state variance normalization.

[GG]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md
[CJN]: https://arxiv.org/html/2207.12247v2
[QD]: https://github.com/TheorySwampland/ising-model-cache/blob/63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/quenched-deletion-pressure.md
[DG]: https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/two-channel-deletion.md
