# Reverse entropy and growing-time pin likelihoods on original current complements

Date: 2026-10-29 UTC. Sixth-batch baseline:
`ising-model-cache/main@63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d`.
The unit `ENTRY.md` was reread in full. Other units were read-only.
Status: author derivation; no independent review or publication-novelty
claim.

## 1. Outcome and the new part

Let ordinary independent Poisson visits have rates `w_i`, and let `A_t`
be their visited set. The hard-pin formation probability has the
following direct whole-path estimate, in the original source units:

\[
 \boxed{\quad
 E\sup_{t\le T}\left|
    \log[2^{|A_t|}\mu(\sigma_{A_t}=+)]-F(t)\right|
       \le3\sqrt{\mathcal E_T}+\mathcal E_T,
 \qquad \mathcal E_T=T^3M+T^2\mathfrak b.
 \quad}
 \tag{PC1}
\]

Here `F(t)=log mu exp(tX)`, `Var X<=1`,
`M=max_i Cov(X,sigma_i)` on the source support, and
\(\mathfrak b=\sum_{ij}w_iw_jG(i,j)^2\). There is also a mean-square
version, with upper bound `16(mathcal E_T+mathcal E_T^2)`.

The estimate is uniform over every induced free complement when its
source coefficients retain the original normalization. Applied to the
same birth path in the full graph and the complement of the original
sourced-plus-vacuum marked component, it compares the complete hard-pin
likelihood path with the actual deletion-pressure path. The pure
interaction part of that pressure is retained after paying the already
proved direct-source cost. In particular the comparison is valid on
growing horizons satisfying

\[
                  T_R^3M_R+T_R^2\mathfrak b_R\longrightarrow0.
 \tag{PC2}
\]

The coarse original-model bounds allow `T_R=o(R^(1/6))`. At a fixed
horizon the whole-path `L^1` error is `O_(f,T)(R^(-1/4))`.
Section 6 gives the corresponding uniform comparison along ordinary
iid prefixes, with the original sampling probabilities `w_i/W`.

The new inputs relative to [pin-poissonization.md](pin-poissonization.md)
are a **reverse** path-entropy bound and a direct compensated-process
estimate for the logarithm of the formation probability. PP18--PP29
already give the forward entropy, the exact path density and compact-time
self-averaging. Session 4's [quenched-deletion-pressure.md][QD], read
in full, already identifies the original current-complement likelihood,
extends PP uniformly to induced complements, and separates source
removal from interaction removal. Its written quantitative logarithmic
bound passes through an `exp(T^2/2)` factor and a time grid. PC1 avoids
those losses and proves a polynomial growing-horizon result directly.
The complement identities and the source-removal budget below retain
their QD/PF attribution.

No order-one interaction-removal cost at fixed time is proved. The
known almost-full feedback prefix IP45 lies outside the sufficient
budget PC2; Section 7 quantifies this boundary.

## 2. Finite setup and a reverse path-entropy estimate

Let `mu` be a finite free zero-field ferromagnetic pair-Ising law. Use
a finite nonnegative source, omitting its zero coefficients:

\[
 X=\sum_{i\in S}w_i\sigma_i,\quad
 v=\mu X^2\le1,\quad W=\sum_iw_i,\quad
 c_i=\mu(X\sigma_i),\quad M=\max_{i\in S}c_i,
 \quad G_{ij}=\mu(\sigma_i\sigma_j),
 \quad\mathfrak b=\sum_{ij}w_iw_jG_{ij}^2.
 \tag{PC3}
\]

The zero source is allowed with all quantities zero. For nonzero
source, `v>0`. Write `a(A)=mu(sigma_A=+)`,
`mu_(A,h) proportional to 1_(sigma_A=+) exp(hX) mu`, and
`m_i(A,h)=mu_(A,h) sigma_i`. The abbreviation `m_i(A)` means `h=0`.
GHS and binary conditioning give

\[
 \begin{split}
 0\le m_i(A+j,h)-m_i(A,h)
   &=\frac{\operatorname{Cov}_{\mu_{A,h}}(\sigma_i,\sigma_j)}
             {1+m_j(A,h)}\le G_{ij},\\
 0\le m_i(A,h)-m_i(A)&\le h c_i.
 \end{split}
 \tag{PC4}
\]

If a site is already pinned, the corresponding increment is zero.
All fields in PC4 are nonnegative. No arbitrary-field matrix order
is being asserted.

Let `Q` be the one common process of independent Poisson counts
`N_i(s)` with rates `w_i`. Put `N(s)=sum_i N_i(s)` and
`A_s={i:N_i(s)>0}`. Its set marginal is the ordinary independent
birth law with parameters `1-exp(-s w_i)`.

For each fixed terminal `t`, the actual record experiment `P^[t]`
first samples `sigma` from `mu_t proportional to exp(tX)mu`, and then
uses conditional rates `2w_i 1_(sigma_i=+)` through time `t`.
Its complete path density, already PP18a, is

\[
 \Lambda_t=\frac{dP^{[t]}}{dQ^{[t]}}
       =2^{N(t)}a(A_t)e^{-F(t)}.
 \tag{PC5}
\]

All densities are positive. Conditional on its counts, the arrival
times have the same uniform-order-statistic law in both experiments;
PC5 therefore loses neither timestamps nor multiplicities.

For clarity, its likelihood process at an intermediate `s<=t` is
explicit:

\[
 Z_s^{[t]}
  =e^{-F(t)}2^{N(s)}
       \mu\left[\mathbf1_{\{\sigma_{A_s}=+\}}e^{(t-s)X}\right].
 \tag{PC6}
\]

It starts at one and ends at PC5. A visit at `i` multiplies it by
`1+m_i(A_s,t-s)`; for an already pinned site this factor is two.
Between visits its logarithmic derivative is
`-sum_i w_i m_i(A_s,t-s)`. Consequently ordinary Poisson
compensation under `Q` gives the exact reverse entropy

\[
 \begin{split}
 D(Q^{[t]}\Vert P^{[t]})
 &=\int_0^t\sum_iw_i E_Q
       [m_i(A_s,t-s)-\log(1+m_i(A_s,t-s))]\,ds\\
 &\le\frac12\int_0^t\sum_iw_i E_Qm_i(A_s,t-s)^2\,ds.
 \end{split}
 \tag{PC7}
\]

This derivation uses only the explicit density and bounded predictable
jump ratios; it does not require stitching the fixed-terminal actual
record experiments into a common actual-record Markov process.

### Paying the posterior second moments under the independent law

Product Efron--Stein and PC4 give

\[
 \operatorname{Var}_Q(m_i(A_s))
       \le s\sum_jw_jG_{ij}^2,
 \qquad E_Qm_i(A_s)\le s c_i.
 \tag{PC8}
\]

The mean bound also follows by adding pins in any order and using
PC4, then `P(j in A_s)<=s w_j`. Hence, with `h=t-s`,

\[
 \begin{split}
 E_Qm_i(A_s,h)^2
 &\le E_Q[m_i(A_s)+h c_i]^2\\
 &\le s\sum_jw_jG_{ij}^2+t^2 c_i^2.
 \end{split}
 \tag{PC9}
\]

Since `sum_i w_i c_i=v<=1`,
`sum_i w_i c_i^2<=Mv<=M`. Substitution into PC7 proves

\[
 \boxed{\quad
 D(Q^{[t]}\Vert P^{[t]})
       \le\frac12 t^3M+\frac14t^2\mathfrak b.
 \quad}
 \tag{PC10}
\]

The forward bound of this same order was already proved in PP18--PP19.
The reversal is substantive here because it controls the expectation
of the logarithm under the ordinary independent pin experiment.

## 3. Whole-path logarithmic control without an exponential loss

Distinguish the two logarithms

\[
 L_c(s)=N(s)\log2+\log a(A_s),\qquad
 L_s(s)=|A_s|\log2+\log a(A_s).
 \tag{PC11}
\]

The subscripts denote counts and sets. Repeated visits are retained
in `L_c`, but do not change `L_s`.

Define the function of the visited set

\[
 g(A)=\sum_iw_i\log(1+m_i(A)).
 \tag{PC12}
\]

Every count at `i` increments `L_c` by `log(1+m_i(A))`, including
the value `log 2` for a repeated visit. Thus

\[
 \mathcal M_s=L_c(s)-\int_0^s g(A_r)\,dr
 \tag{PC13}
\]

is a square-integrable `Q` martingale. PC8--PC9 at `h=0` imply

\[
 E\langle\mathcal M\rangle_T
  =\int_0^T\sum_iw_i E\log^2(1+m_i(A_s))\,ds
  \le\frac12T^2\mathfrak b+\frac13T^3M.
 \tag{PC14}
\]

Also PC4 and the unit Lipschitz bound of `log(1+x)` on `[0,1]`
give `0<=g(A+j)-g(A)<=c_j`. Another product Efron--Stein bound is

\[
 \operatorname{Var}_Q g(A_s)\le sM.
 \tag{PC15}
\]

The deterministic drift has an exact information interpretation:

\[
 D_s:=F(s)-E_Q L_c(s)=D(Q^{[s]}\Vert P^{[s]})\ge0.
 \tag{PC16}
\]

Moreover `D_s` is nondecreasing. To verify this point, the count
density PC5 is increasing in every count coordinate: one added visit
multiplies it by `1+m_i(A)>=1`. Product association therefore gives
`E_Q m_A<=E_(P^[s]) m_A=F'(s)`, where `m_A=sum_i w_i m_i(A)`.
The last equality is the exact conditional-spin decomposition of
the actual record. Since `g(A)<=m_A`,
`D_s'=F'(s)-E_Q g(A_s)>=0`. This uses no assertion that the
different `P^[s]` form one path law.

Consequently

\[
 L_c(s)-F(s)=\mathcal M_s+
       \int_0^s[g(A_r)-E g(A_r)]\,dr-D_s.
 \tag{PC17}
\]

Doob, Minkowski, PC10 and PC14--PC15 give respectively

\[
 \begin{split}
 E\sup_{s\le T}|\mathcal M_s|
       &\le2\sqrt{T^3M/3+T^2\mathfrak b/2},\\
 E\sup_{s\le T}\left|\int_0^s(g-Eg)\,dr\right|
       &\le\tfrac23T^{3/2}\sqrt M,\\
 \sup_{s\le T}D_s&=D_T\le T^3M/2+T^2\mathfrak b/4.
 \end{split}
 \tag{PC18}
\]

The repeated-visit correction `R_T=N(T)-|A_T|` is nonnegative and
nondecreasing. Since `G_ii=1`,

\[
 E R_T=\sum_i[Tw_i-1+e^{-Tw_i}]
       \le\tfrac12T^2\sum_iw_i^2
       \le\tfrac12T^2\mathfrak b.
 \tag{PC19}
\]

Apply PC18 to PC17 and subtract `R_s log 2`. The resulting bound is
at most `3 sqrt(mathcal E_T)+mathcal E_T`, proving PC1.

### Mean-square version

The same decomposition also proves

\[
 \boxed{\quad
 E_Q\sup_{s\le T}|L_s(s)-F(s)|^2
             \le16(\mathcal E_T+\mathcal E_T^2).
 \quad}
 \tag{PC20}
\]

For the martingale, Doob gives squared supremum at most
`4(T^3M/3+T^2 mathfrak b/2)`. Minkowski and PC15 bound the squared
supremum of the centered compensator by `4T^3M/9`; the deterministic
drift has square at most `mathcal E_T^2/4`. For completeness, if
`Z_i=(N_i(T)-1)_+` and `lambda_i=Tw_i`, then

\[
 E Z_i^2=\lambda_i^2-\lambda_i+1-e^{-\lambda_i}
        \le\lambda_i^2.
\]

Independence and PC19 give
`E R_T^2<=T^2 mathfrak b+T^4 mathfrak b^2/4`. Bounding the square
of the four terms in PC17 and the repeat correction by four times
their squared sum proves PC20, with the displayed nonoptimal constant.
This is control on the whole single independent birth path. No time
grid or conversion of a relative probability error through
`exp(T^2/2)` is used.

## 4. Uniformity on free complements and original current feedback

For every `D subset H`, retain the original weights and let
`X_D=sum_(i in D) w_i sigma_i` in the induced free model. Zero-field
GKS gives, exactly as in QD4,

\[
 v_D\le v\le1,\quad c_i^D\le c_i,\quad M_D\le M,
 \quad\mathfrak b_D\le\mathfrak b.
 \tag{PC21}
\]

Thus PC1, PC10 and PC20 hold uniformly over `D`, with the original
full-graph error budget. Use the **same** visits, intersected with `D`,
to form `L_D(s)=log[2^{|A_s cap D|}mu_D(sigma_(A_s cap D)=+)]`.
This uniform expectation estimate may be averaged over an independent
random `D`; no simultaneous union bound over all complements is taken.

Now sample the original sourced-plus-vacuum full marked component `C`
with law `mathbb Q_(H,w)`, independently of the visits. Source pairs
have weights `w_x w_y G_H(x,y)/v`, and repeated marks keep their
marked component. This is the component used in IP40--IP45 and QD,
not a single-current odd-edge component. Put `D=H minus C`. Adopt
the exact visit identity and the consequent bounds from PF/QD:

\[
 \mathbb Q_{H,w}(i\in C)=c_i^2/v,
 \quad
 P(A_T\cap C\ne\varnothing)\le TM,
 \quad
 E_{\mathbb Q}\sum_{i\in C}w_i c_i\le M^2.
 \tag{PC22}
\]

Define
\[
 \Delta_C(t)=F_H(t)-F_D(t),\quad
 A_C(t)=F_H(t)-F_H^D(t),\quad
 J_C(t)=F_H^D(t)-F_D(t),
 \tag{PC23}
\]
where `F_H^D` uses only the source on `D` but leaves the full graph
unchanged. All three costs are nonnegative and
`Delta_C=A_C+J_C`. QD18--QD21 prove

\[
 E_{\mathbb Q}\sup_{t\le T}A_C(t)\le T^2M^2,
 \quad
 J_C(t)=\int_0^1\sum_{xy\in\partial_EC}J_{xy}
 [\mu_{\lambda,tX_D}(\sigma_x\sigma_y)
       -\mu_{\lambda,0}(\sigma_x\sigma_y)]\,d\lambda\ge0.
 \tag{PC24}
\]

The interpolation multiplies only physical cut-edge couplings by
`lambda`; the source on the complement is fixed. These interaction
and direct-source statements are adopted, not relabeled as new results.

On the event `A_t cap C=empty`, set

\[
 R_C(t)=\frac{\mu_D(\sigma_{A_t}=+)}{\mu_H(\sigma_{A_t}=+)}\in(0,1],
 \qquad K_C(t)=-\log R_C(t)=L_H(t)-L_D(t).
 \tag{PC25}
\]

Since avoidance at `T` implies avoidance throughout `[0,T]`, the new
uniform logarithmic estimate gives

\[
 \begin{split}
 E[\mathbf1_{\{A_T\cap C=\varnothing\}}
       \sup_{t\le T}|K_C(t)-\Delta_C(t)|]
       &\le2e_T,\\
 E[\mathbf1_{\{A_T\cap C=\varnothing\}}
       \sup_{t\le T}|K_C(t)-\Delta_C(t)|^2]
       &\le64(\mathcal E_T+\mathcal E_T^2),\\
 E[\mathbf1_{\{A_T\cap C=\varnothing\}}
       \sup_{t\le T}|K_C(t)-J_C(t)|]
       &\le2e_T+T^2M^2,
 \qquad e_T=3\sqrt{\mathcal E_T}+\mathcal E_T.
 \end{split}
 \tag{PC26}
\]

These are quenched-component comparisons averaged over the original
component and one independent path. They retain the actual likelihood
in the induced complement and its original source coefficients.

Define the bounded factors on all records by
\[
 S_C^{\rm pin}(t)=\mathbf1_{\{A_t\cap C=\varnothing\}}R_C(t)^2,
 \quad
 B_C^{\rm pin}(t)=\mathbf1_{\{A_t\cap C=\varnothing\}}[1-R_C(t)^2].
\]
The exponential `exp(-2x)` is 2-Lipschitz on the nonnegative half-line.
Pay a hit by PC22, use PC26 on avoidance, and then PC24. Both factors
obey

\[
 \boxed{\quad
 \begin{split}
 E\sup_{t\le T}|S_C^{\rm pin}(t)-e^{-2J_C(t)}|&\le\delta_T,\\
 E\sup_{t\le T}|B_C^{\rm pin}(t)-(1-e^{-2J_C(t)})|&\le\delta_T,\\
 \delta_T&=TM+12\sqrt{\mathcal E_T}+4\mathcal E_T+2T^2M^2.
 \end{split}
 \quad}
 \tag{PC27}
\]

The same inequalities hold at any random `tau<=T`, even if its
selection uses the component and the visited path, by the displayed
supremum. If `tau` depends on the path, the comparison value
`J_C(tau)` need not be independent of that path; no such independence
is inferred.

For a deterministic `t<=T`, the finite measures with densities
`B_C^pin(t)` and `1-exp(-2J_C(t))` on the common component-and-full-path
space have variation norm at most `delta_T`. If the latter mass
`beta_t` exceeds `delta_T`, their normalized probability laws are
within `delta_T/beta_t` in usual TV. The reference path is then the
ordinary independent path, independently of the component weighted
by its interaction cost. This extends QD25--QD26 to the paid growing
window; it does not supply the positive mass needed to normalize.

## 5. The original critical growing window

For the prescribed compact smooth source with actual variance one,
the inherited estimates are

\[
 M_R\le C_fR^{-1/2},\qquad
 \mathfrak b_R\le C_fR^{-1/2},\qquad M_RW_R\le A_f.
 \tag{PC28}
\]

The sharper original budgets `M_R<=C_f sqrt(chi_R/R^3)` and
`mathfrak b_R<=C_f chi_R^(-1/2)` can be retained instead. PC1 and
PC20 converge to zero whenever PC2 holds. For `T_R>=1`, PC2 also
pays `T_R M_R` and `T_R^2 M_R^2`, so every error in PC26--PC27
vanishes. In particular

\[
 T_R=o(R^{1/6})
 \quad\Longrightarrow\quad
 E\sup_{t\le T_R}|S_C^{\rm pin}(t)-e^{-2J_C(t)}|\longrightarrow0
 \tag{PC29}
\]

and likewise for feedback and the logarithmic comparison on avoidance.
The outer free-volume limit is taken first at each fixed source scale
and its prescribed finite `T_R`. All finite quantities in PC21 and
PC28 are bounded by their infinite-state counterparts. A complete
infinite-volume marked-component law is not assumed.

At fixed `T`, the whole-path logarithmic `L^1` and bounded feedback
errors are `O_(f,T)(R^(-1/4))`, while the squared logarithmic error is
`O_(f,T)(R^(-1/2))`. QD's earlier time-grid logarithmic route gave
`O_(f,T)(R^(-1/8))` for its uniform-path `L^1` estimate. The
direct-source pressure cost remains the separately paid
`O_(f,T)(R^(-1))`. These are absolute error estimates, without a
division by a potentially vanishing Binder or feedback mass.

## 6. Ordinary iid prefixes and the same interaction clock

Let `I_1,I_2,...` be ordinary iid sites with probabilities `w_i/W`,
independent of the component. Let `A_n={I_1,...,I_n}` and use
independent rate-`W` arrival times `S_n`. This constructs precisely
the Poisson process above. Fix an integer `N>=1` and put `tau=N/W`.
Define

\[
 e_N^{\rm iid}=
 e_{2\tau}+\frac{4\tau\sqrt N}{W}
 +(N\log2+\tau^2/2)e^{-c_0N},
 \qquad c_0=1-\log2>0.
 \tag{PC30}
\]

Uniformly over every deterministic free complement `D`,

\[
 \boxed{\quad
 E\max_{0\le n\le N}
 \left|\log[2^{|A_n\cap D|}\mu_D(\sigma_{A_n\cap D}=+)]
              -F_D(n/W)\right|\le e_N^{\rm iid}.
 \quad}
 \tag{PC31}
\]

**Proof.** The exponential waiting-time martingale gives
`E max_(n<=N)|S_n-n/W|^2<=4N/W^2`. Also
`P(S_N>2N/W)<=exp(-c_0 N)` by exponential Markov at rate `W/2`.
On `S_N<=2tau`, PC1 controls the logarithms at every `S_n` by
`e_(2tau)`. Since `0<=F_D'(s)<=s`, replacing `S_n` by `n/W` costs
at most `2tau max|S_n-n/W|`, whose expectation is at most
`4tau sqrt N/W`. On the exceptional clock event, the logarithm is
between zero and `N log2` and `F_D(n/W)<=tau^2/2`. This proves PC31.
The times and marks are independent, and the displayed observable
ultimately depends only on the iid list; no response selection is
inserted.

On avoidance by the entire prefix, the hard log-ratio is the
difference of the two logarithms in PC31. The direct hit probability
is at most `NM/W=tau M`. Hence the discrete analogue of PC27 is

\[
 \boxed{\quad
 E\max_{n\le N}
 \left|
 \mathbf1_{\{C\cap A_n=\varnothing\}}
 \left[\frac{\mu_{H\setminus C}(\sigma_{A_n}=+)}
                  {\mu_H(\sigma_{A_n}=+)}\right]^2
       -e^{-2J_C(n/W)}\right|
 \le\tau M+4e_N^{\rm iid}+2\tau^2M^2.
 \quad}
 \tag{PC32}
\]

The same bound holds for the corresponding feedback factors.
Moreover, with probability at least
\(1-\tau M-(2e_N^{\rm iid}+\tau^2M^2)/\epsilon\), every `n<=N`
avoids `C` and its agreement ratio lies between
\(e^{-\epsilon}e^{-J_C(n/W)}\) and
\(e^{\epsilon}e^{-J_C(n/W)}\). This follows from the uniform
logarithmic comparison and Markov's inequality.

At unit variance `MW>=1`, since `sum_i w_i c_i=1`. Therefore the
clock term in PC30 is paid by `sqrt(tau^3 M)`. In the critical
free-box passage the finite source variance eventually exceeds
`1/2`, which gives the same conclusion up to a fixed constant.
For `N_R= floor(W_R T_R)` with `T_R>=1`, `N_R->infinity`, and PC2,
PC31--PC32 thus converge to zero. This includes the `O(W_R)` prefix
at every fixed normalized time, and the stated growing prefix
window. It identifies the correct original-component pressure factor
along the ordinary iid input; it does not lower-bound that factor's
loss.

## 7. Why this does not close the fixed-time feedback problem

The already proved IP45 feedback uses
`N_R=ceil(4W_R^2 sqrt(eta_R))`, or the continuous capture horizon
`T_R^cap=2W_R sqrt(eta_R)`, where
`eta_R=m_c(W_R ||w_R||_infinity)->0`. The sufficient error budget
above cannot be asserted small there. In fact the existing PE12 bound
and `B_R<=2` imply

\[
 B_RW_R^2\eta_R^2\ge3/8,
 \qquad W_R^2\eta_R^2\ge3/16.
\]

Using `M_R W_R>=1`, one gets the strict budget obstruction

\[
 \mathcal E_{T_R^{\rm cap}}
 \ge (T_R^{\rm cap})^3M_R
 \ge8W_R^2\eta_R^{3/2}
 \ge\frac32\eta_R^{-1/2}\longrightarrow\infty.
 \tag{PC33}
\]

This proves that this **particular sufficient bound** does not reach
the known almost-full capture horizon. It is not a lower bound on
the actual reverse entropy, nor a counterexample to a sharper
comparison. The new growing-time theorem and IP45 have distinct
quantitative windows.

At `N=O(W)`, PC32 already pays the pin-record randomness and the
direct source removal. What remains is a lower bound for the actual
positive cut-edge interaction cost `J_C(t)` at a fixed `t`, under
the unchanged original sourced-plus-vacuum component law. The
nonnegative interpolation PC24 does not provide such a lower bound.
Neither small ordinary pin density nor vanishing direct interception
forces one. No replacement by Gaussian agreement probabilities,
independent current components, or a Pfaffian formula in three
dimensions has been made.

The full-time independent nonlinear budget IP15 and the longer-prefix
feedback IP45 remain intact. This note supplies a stronger, explicitly
paid likelihood comparison on the intervening polynomial window,
not a new positive Binder floor or a fixed-time capture theorem.

## Sources and exact adoption

- Own [pin-poissonization.md](pin-poissonization.md), PP18a--PP19 and
  PP26--PP29: exact count/path density, forward entropy and prior
  compact-time formation-probability self-averaging. PC7--PC10 reverse
  the entropy under the independent law; PC13--PC20 prove the direct
  whole-path logarithmic bounds.
- Own [independent-pin-flow.md](independent-pin-flow.md), IP8--IP15,
  IP33--IP45: the exact independent path, iid list and full nonlinear
  budget; source normalization and original component convention.
  Its likelihood decomposition explicitly credits session 4's PF.
- Session 4 [quenched-deletion-pressure.md][QD], fully read at
  `63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d`, blob
  `d9b5c9b93b97f0c9b324f35cdbfe975891aa3c4f`: QD4's uniform induced-
  complement scope, QD11--QD16's coupled likelihood and visit law,
  QD18--QD23's source/interaction split, and QD25--QD26's finite-measure
  normalization rule. These structural steps are adopted here.
- Session 4 [independent-birth-response.md][IB], blob
  `283984b2e3ffba1e3472d8c8ff1db9c21789ad78`, fully read at the same
  baseline: the concurrent independent generator, full marked-response
  transfer and its separate Hellinger window were kept distinct from
  the bounded likelihood factors studied here. Its ordinary-boundary
  endpoint is not a fixed normalized-time response.
- Session 4 [sparse-boundary-pins.md][SBP], blob
  `89bde79ba3ebe31bfee7924f8f9c08b5aa16cf74`, fully read at the same
  baseline: its physical-face covariance certificate and regression
  cost do not supply the missing nonlinear surplus at `O(W)` ordinary
  source visits. No such implication is adopted.
- J. L. Lebowitz, *GHS and other Inequalities*, Commun. Math. Phys.
  **35** (1974), 87--92, [primary PDF][GHS], equation (1.8): mixed
  third-cumulant sign, nonnegative-field covariance monotonicity and
  their plus-pin limits. All such applications above keep nonnegative
  remaining fields.

The elementary product Efron--Stein, Poisson compensation and Doob
steps are displayed in the proofs. They use the actual same-source
Ising conditional means and original covariance budgets; no new
external model or unproved uniform critical exponent enters the result.

[QD]: https://github.com/TheorySwampland/ising-model-cache/blob/63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/quenched-deletion-pressure.md
[IB]: https://github.com/TheorySwampland/ising-model-cache/blob/63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/independent-birth-response.md
[SBP]: https://github.com/TheorySwampland/ising-model-cache/blob/63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/sparse-boundary-pins.md
[GHS]: https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf
