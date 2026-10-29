# Averaged FK energy sign and a physical thermal screening flow

Date: 2026-10-29 (UTC). Continuation baseline: main `97a289a2`.
The complete ENTRY.md was reread. These are exploratory author
derivations, not an independent verification or a claim of priority.

Continuation after `03379889` (2026-10-28 America/Los_Angeles):
[thermal-source-comparison.md](thermal-source-comparison.md), TU2--TU5,
now proves an actual upper thermal response with the physical exterior
fixed, including nonuniform complete internal cuts. Its proof uses the
published conditional-cluster association theorem, a proved preservation
under negative vertex tilts, and an actual negative spin-field comparison.
It does not assign association to the full tilted bond law. The lower
identities and interval below remain unchanged; the useful adjacent
cancellation and a bound on the standardized boundary mean remain open.

## 1. Result and correction of the preceding frontier

The conditional energy term left unpaid in
[wired-cluster-score.md](wired-cluster-score.md), WC19, has the required
averaged sign. Although its function of the wired vertex set is not
pointwise monotone, it is the conditional expectation of an increasing
FK connection indicator. FKG in the **full original FK law** therefore
pays the sign. A one-edge conditional calculation strengthens it to an
exact Russo decomposition with a nonnegative remainder.

This gives a lower thermal response throughout an explicit interval, and
a bounded local surgery permits keeping the physical exterior couplings
fixed. For `D=B_(2R)`, let all internal couplings be `beta`, retain every
ordinary physical exterior coupling at `beta_c`, and introduce no extra
pins or fields. Let `W` be the wired mass in `B_R` and write

\[
 Q^{\rm int}_{\beta,R}(t)=\mathbb E^{\rm int}_{\beta,R}e^{-tW},\qquad
 N_R=|B_R|,\qquad V_R=\operatorname{Var}_{\mu_{\beta_c}}S_{B_R}.
 \tag{TF1}
\]

The parameter `t` and the original critical variance are frozen when
the physical couplings are differentiated. Put

\[
 K_R=\sum_{\|x\|_\infty\le4R}G_{\beta_c}(0,x),\qquad
 \delta_R=\min\left\{\frac{\beta_c}{2},\frac1{12K_R}\right\}.
 \tag{TF2}
\]

There is a constant `c>0`, independent of `R>=3`, `t>=0` and
`beta in [beta_c-delta_R,beta_c]`, such that

\[
 \boxed{
 -\partial_\beta\log Q^{\rm int}_{\beta,R}(t)
 \ge c\,\frac{tN_R}{1+\sqrt3\,t\sqrt{V_R}}.
 }
 \tag{TF3}
\]

Consequently, for `0<=delta<=delta_R`,

\[
 \boxed{
 \log\frac{Q^{\rm int}_{\beta_c-\delta,R}(t)}
               {Q^{\rm int}_{\beta_c,R}(t)}
 \ge c\delta\,\frac{tN_R}{1+\sqrt3\,t\sqrt{V_R}}.
 }
 \tag{TF4}
\]

This is a **lower bound on thermal response**, not an upper bound on
`u_R`. The endpoint at `beta_c` is exactly the original ordinary plus
law. At `t=1/sqrt(V_R)` and the certified maximal interval, the displayed
normalized response budget has size
`N_R/(K_R sqrt(V_R))`. The already adopted reflected lower bounds imply
that this quantity is at most `CR^(-1/2)`; the proof does not hide a
positive response floor. Section 7 gives the precise scope of that
additional comparison.

## 2. Projected connectivity pays the averaged energy sign

Use the physical graph convention of WC2: exterior vertices are
identified with `g`, with all physical edges and their multiplicities
retained. Let `phi` be its `q=2` FK law with positive couplings `J_e`.
Write

\[
 p_e=1-e^{-2J_e},\qquad \tau_e=\frac{p_e}{2-p_e}=\tanh J_e.
\]

For a fixed nonnegative source `F=sum f_z sigma_z`, let `C=C_g` be the
wired cluster, `W=sum_(z in C) f_z`, and `S=D\setminus C`. As in WC7,

\[
 q_e(C)=\begin{cases}
 1,&x,y\in C,\\
 G_S(x,y),&x,y\in S,\\
 0,&\text{exactly one of }x,y\text{ belongs to }C.
 \end{cases}
\]

The crucial observation is

\[
 \boxed{q_e(C)=\mathbb E_\phi[K_e\mid C],\qquad
         K_e={\bf1}_{\{x\leftrightarrow y\}}.}
 \tag{TF5}
\]

It follows from the actual conditional free FK law in `S`, including
the cases involving `g`. Since `a(W)` is `C`-measurable,

\[
 \operatorname{Cov}_\phi(a(W),q_e(C))
 =\operatorname{Cov}_\phi(a(W),K_e).
 \tag{TF6}
\]

Both `W` and `K_e` increase when edges open. FKG therefore makes TF6
nonnegative for increasing `a` and nonpositive for decreasing `a`.
In particular, for
`d phi_t=exp(-tW)d phi/Q(t)` and deterministic `r_e>=0`,

\[
 \boxed{\mathbb E_tq_r-\mathbb E q_r\le0,\qquad
         q_r=\sum_e r_eq_e.}
 \tag{TF7}
\]

This uses FKG only in `phi`. It does not assert FKG for the screening
tilt `phi_t`, or pointwise monotonicity of `q_e(C)`. The actual-box
pointwise counterexample in WC21 remains correct; it does not obstruct
TF6. Thus the earlier statement that the averaged sign is unpaid is
superseded.

## 3. Exact one-edge remainder and the factor `1+tau_e`

Fix an edge `e=xy`, and let `eta` denote all other edge states. Let
`bar phi_e` be their **actual marginal under phi**, not an FK law obtained
by deleting the interaction. Define

\[
 Z_e(\eta)={\bf1}_{\{x\leftrightarrow y\text{ without }e\}},\qquad
 \bar a_e(\eta)=\mathbb E_\phi[a(W)\mid\eta].
 \tag{TF8}
\]

The conditional open probability of `e` is `p_e` if `Z_e=1` and `tau_e`
otherwise. Hence
`E(K_e|eta)=tau_e+(1-tau_e)Z_e`. The marginal `bar phi_e` is positively
associated, being a coordinate projection of `phi`.

Moreover `bar a_e` is increasing when `a` is increasing. To see this,
couple the conditional edge state using one uniform random variable.
Its open threshold increases with `eta`, since `Z_e` increases; the
resulting full configurations are ordered, and so are their wired masses.
The same argument gives decreasing `bar a_e` for decreasing `a`.

If `e` joins a wired and a free component before insertion, write `A_e`
for the free component's `f`-mass. On the closed configuration this is
exactly the cut-edge mass used in WC3. In all other cases opening `e`
does not change `W`. The law of total covariance therefore gives

\[
 \begin{aligned}
 \operatorname{Cov}_\phi(a(W),K_e)
 &=\tau_e\,\mathbb E_\phi\left[
       {\bf1}_{\{e\text{ cuts }C\}}
       (a(W+A_e)-a(W))\right]\\
 &\quad +(1-\tau_e)
          \operatorname{Cov}_{\bar\phi_e}(\bar a_e,Z_e).
 \end{aligned}
 \tag{TF9}
\]

For example, on a wired/free pair of components, the conditional
covariance is `tau_e(1-tau_e)[a(W+A_e)-a(W)]`; the factor `1-tau_e`
is precisely the probability of the cut-edge configuration in the first
expectation of TF9. The last covariance has the sign of the monotonicity
of `a`.

Combine TF9 with the exact bridge/cut pairing WC3 and cluster score
WC9. Define

\[
 \begin{aligned}
 \Xi_e(t)&=\mathbb E_t\left[
      {\bf1}_{\{e\text{ cuts }C\}}(1-e^{-tA_e})\right],\\
 \mathcal R_e(t)&=
 -\frac{1-\tau_e}{Q(t)}
   \operatorname{Cov}_{\bar\phi_e}
       \left(\mathbb E[e^{-tW}\mid\eta],Z_e\right)\ge0.
 \end{aligned}
 \tag{TF10}
\]

Then the exact original-law Russo decomposition is

\[
 \boxed{
 -\partial_{J_e}\log Q(t)
 =(1+\tau_e)\Xi_e(t)+\mathcal R_e(t).
 }
 \tag{TF11}
\]

For a deterministic profile `r_e>=0`, the directional derivative is the
sum of TF11 with weights `r_e`. In particular the conditional energy
term reinforces the bridge/cut term by at least `tau_e Xi_e`; it cannot
cancel that term. This is stronger than using only TF7.

The corresponding linear identity is

\[
 \partial_{J_e}\mathbb E W
 =(1+\tau_e)\mathbb E\!\left[
       {\bf1}_{\{e\text{ cuts }C\}}A_e\right]
 +(1-\tau_e)\operatorname{Cov}_{\bar\phi_e}
                         (\mathbb E[W\mid\eta],Z_e).
 \tag{TF12}
\]

Its remainder is again nonnegative. These are lower response identities;
they do not upper-bound the thermal derivative or provide a lower bound
on the saving in the GHS third-cumulant subtraction.

## 4. A near-critical finite-size criterion uniform over every hole set

Let `G_beta` and `chi(beta)` denote the zero-field infinite-volume
two-point function and susceptibility on `Z^3`, for `beta<beta_c`.
Lebowitz and differentiation of the interaction give

\[
 \begin{aligned}
 \chi'(\beta)
 &\le\sum_{z}\sum_{\{u,v\}:u\sim v}
       [G_\beta(0,u)G_\beta(z,v)
        +G_\beta(0,v)G_\beta(z,u)]\\
 &=6\chi(\beta)^2.
 \end{aligned}
 \tag{TF13}
\]

At subcritical parameters the sums are justified by exponential decay;
equivalently one may take finite-volume limits on compact subcritical
intervals. Critical susceptibility is infinite. Monotone free-volume
limits give `chi(beta) -> infinity` as `beta` increases to `beta_c`.
Integrating TF13 for `1/chi` yields

\[
 \chi(\beta)\ge\frac1{6(\beta_c-\beta)}.
 \tag{TF14}
\]

For a finite `S` containing `z`, define the usual tanh boundary sum

\[
 \varphi_\beta(S,z)=\tanh\beta
       \sum_{\substack{y\in S,\ x\notin S\\x\sim y}}
                  G_{S,\beta}(z,y).
\]

The modified Simon inequality, Duminil-Copin--Tassion Lemma 2.7, gives
for `v outside S`
`G_beta(z,v)<=sum_(y in S,x outside S) tanh(beta)
G_(S,beta)(z,y)G_beta(x,v)`. Sum only these exterior targets, then bound
their translated susceptibility by `chi(beta)`. It follows that

\[
 \varphi_\beta(S,z)
 \ge1-\frac{\sum_{v\in S}G_\beta(z,v)}{\chi(\beta)}.
 \tag{TF15}
\]

The numerator here is the **full-space** correlation sum over `S`;
it has not been replaced by a smaller free-domain sum.
If `S subset B_(2R)` and `z in S`, it is at most `K_R` by translation
invariance and GKS. Combining TF14 and TF15 proves

\[
 \boxed{
 \varphi_\beta(S,z)\ge
       1-6(\beta_c-\beta)K_R\ge\frac12,
 \quad \beta_c-\delta_R\le\beta\le\beta_c.
 }
 \tag{TF16}
\]

At the critical endpoint use the finite-size criterion directly, or
finite-volume continuity. This holds for every finite `S subset B_(2R)`,
regardless of disconnectedness or perforation. It is consequently
available for the actual random complement of the wired cluster.

Under the internal-cooling law in TF1, that conditional complement has
all its remaining physical couplings equal to `beta`; the exterior
couplings fixed at `beta_c` have disappeared upon conditioning on `C`.
Sum TF16 against `f_z` in `S`. If `I_all(C)` is WC5 summed over all
original physical edges, including exterior ones, then

\[
 I_{\rm all}(C)\ge
 \frac{1-6(\beta_c-\beta)K_R}{\tanh\beta}(N_f-W).
 \tag{TF17}
\]

The random-complement moment bound WC13--WC15 is valid unchanged:
`V_(S,beta)(F)<=V_mu,beta_c(F)=:V`. Thus, with
`Xi_all=sum_e Xi_e`,

\[
 \Xi_{\rm all}(t)\ge
 \frac{t\,[1-6(\beta_c-\beta)K_R]}
      {\tanh\beta\,[1+\sqrt3\,t\sqrt V]}
       (N_f-\mathbb E_tW).
 \tag{TF18}
\]

TF18 alone would permit differentiating all physical couplings. The next
step pays removal of the exterior edges from the differentiated profile.

## 5. A bounded surgery transfers exterior flux to internal edges

Let `D=B_(2R)`, `R>=3`, and let the nonnegative source be supported in
`B_R`. All physical couplings in this section may be inhomogeneous but
must lie in `[beta_c/2,beta_c]`. Let `E_ext` consist of the physical
exterior edges, and `E_int` the bonds with both endpoints in `D`.
Then uniformly in the coefficients of `F` and in `t>=0`,

\[
 \boxed{
 \Xi_{\rm ext}(t)\le C_{\rm loc}\,\Xi_{\rm int}(t).
 }
 \tag{TF19}
\]

Here both sides are evaluated in the same original FK law with the same
screening tilt. No finite-energy bound for the tilted law is assumed.

### The deterministic modification

Fix an exterior edge `e=gy`, and an input configuration in which it cuts
`C`. Let `K` be the free open cluster containing `y`. Choose a tangential
nearest neighbor `x` of `y` on the same boundary face; when `y` lies on
several faces, choose one using the direction of `e` and a fixed rule.
The vertex `x` also has a physical exterior edge `gx`. Put
`U=B_2(y) cap D`. Then:

- `U` is disjoint from the source support;
- every physical neighbor of `x` belonging to `D` lies in `U`;
- the grid induced on `U\setminus{x}` is connected and contains `y`.

Modify only physical edges incident to `U`. Open the selected exterior
edge `gx`. Close all other exterior edges incident to `U`, and every
internal edge incident to `x`. Open all edges with both endpoints in
`U\setminus{x}`. Among edges from `U\setminus{x}` to `D\setminus U`,
open exactly those whose exterior endpoint belongs to the old cluster
`K`, and close all others. Edges not incident to `U` remain unchanged.
Call the resulting configuration `T_e omega`.

The new wired portion inside `U` is exactly `{x}`. Its free connected
portion `U\setminus{x}` contains `y`. Every connected component of
`K\setminus U` had a port into `U`; no such port is incident to `x`,
since `x` has no physical neighbor in `D\setminus U`. The modification
therefore joins all of `K\setminus U` to `y`. No such component could
already connect to `g` outside `U`, because `K` was free. Consequently
the new cluster at `y` is free and retains every old source mark of `K`.

No new outside vertex becomes wired: the only new connection to `g`
inside `U` is the isolated vertex `x`, while other wired connections
through `U` can only be removed. Since `U` carries no source mass,

\[
 W(T_e\omega)\le W(\omega),\qquad
 A_{xy}(T_e\omega)\ge A_e(\omega).
 \tag{TF20}
\]

The internal edge `xy` is a cut edge in the output. Thus the unnormalized
screening integrand cannot decrease:

\[
 e^{-tW(T_e\omega)}(1-e^{-tA_{xy}(T_e\omega)})
 \ge e^{-tW(\omega)}(1-e^{-tA_e(\omega)}).
 \tag{TF21}
\]

### Probability and multiplicity costs

At most `m_0=750` physical edges are incident to `U`, since `|U|<=125`
and each vertex has six physical incidences. Uniform FK finite energy
gives a constant

\[
 \epsilon=\min\{\tanh(\beta_c/2),e^{-2\beta_c}\}>0
\]

such that every prescribed state of one edge has conditional probability
at least `epsilon`. Therefore every prescribed pattern on these at most
`m_0` edges, given the unmodified edges, has probability at least
`epsilon^(m_0)`. In particular
`phi(T_e omega)>=epsilon^(m_0)phi(omega)` for configurations paired by
this map. An output has at most `2^(m_0)` input patterns with those
unmodified edges.

Use these bounds and TF21 before normalizing by `Q(t)`. For the fixed
edge `e`, its exterior flux is at most
`(2/epsilon)^(m_0)` times the flux through the selected internal edge
`xy`. Any internal output edge can arise from at most six physical
exterior edges, counting both possible endpoints and the at most three
exterior incidences per boundary vertex. Summation proves TF19 with,
for example,
`C_loc=6(2/epsilon)^(m_0)`. Its size is immaterial; its independence of
`R`, `t` and the source weights is what is used.

This argument does not pretend that `phi_t` has a uniform finite-energy
constant. That would fail for an opening that absorbs a large marked
cluster. Instead, the chosen map has `W` nonincreasing, so the screening
density helps the exact unnormalized comparison.

The output edges lie in the physical boundary layer. The conclusion
controls the exterior contribution by part of the internal contribution;
it does not assert that the entire internal flux lies in that layer.
It also does not move the full flux to a prescribed smaller box or to a
macroscopic inner annulus.

## 6. Cooling internal bonds with the ordinary exterior held fixed

For the law in TF1, all internal edges have
`tau_e=tanh(beta)`. Sum TF11 over these edges and use TF19:

\[
 \begin{aligned}
 -\partial_\beta\log Q^{\rm int}_{\beta,R}(t)
 &\ge(1+\tanh\beta)\,\Xi_{\rm int}(t)\\
 &\ge\frac{1+\tanh\beta}{1+C_{\rm loc}}\,
                       \Xi_{\rm all}(t).
 \end{aligned}
 \tag{TF22}
\]

For `F=S_(B_R)`, every spin has at most six positive physical couplings,
each at most `beta_c`. Hence
`E W<=tanh(6 beta_c)N_R`. Exponential tilting by `exp(-tW)` further
decreases its mean. Combining TF18 and TF22 throughout the interval TF2
proves TF3 with a positive constant depending only on the fixed model.
All dependence on `beta`, including its tanh factor, is bounded on
`[beta_c/2,beta_c]`. Integrating proves TF4.

As `t` decreases to zero, finite-volume analyticity gives the linear
consequence

\[
 \mathbb E^{\rm int}_{\beta_c,R}W
 -\mathbb E^{\rm int}_{\beta_c-\delta,R}W
 \ge c\delta N_R.
 \tag{TF23}
\]

These are genuine internal-bond thermal responses with the original
physical plus exterior bonds fixed. No fictitious wired shell is inserted.
The proof controls a response from below; it cannot be reversed to
upper-bound the initial boundary magnetization.

## 7. Size of the certified window and remaining task

For all sufficiently large `R`, the interval in TF2 has width
`delta_R=1/(12K_R)`. At `t=1/sqrt(V_R)`, TF4 certifies a lower budget of
constant times

\[
 \mathfrak b_R:=\frac{N_R}{K_R\sqrt{V_R}}.
 \tag{TF24}
\]

The infrared upper bounds `K_R<=CR^2` and `V_R<=CR^5` give
`mathfrak b_R>=cR^(-3/2)`. The separately adopted reflected-current
consequences `K_R>=cR^(4/3)` and `V_R>=cR^(13/3)` give

\[
 cR^{-3/2}\le\mathfrak b_R\le CR^{-1/2}\longrightarrow0.
 \tag{TF25}
\]

The upper bound in TF25 is an upper bound on this **certified expression**,
not on the actual response in TF4, which may be larger. Only this
comparison uses the reflected lower input; TF3--TF23 do not require it.
No fixed positive normalized loss or screening probability follows by
integrating the present estimate over the paid window.

The former averaged-energy-sign obstruction is resolved. The remaining
issues are different: an upper thermal-response estimate retaining the
third-cumulant saving, a stronger response over a useful interval, or
localization of a paid flux into the prescribed smaller cooling region.
The exact remainder in TF11 is nonnegative and has not been bounded
from above. The physical exterior transfer in TF19 pays internal-bond
cooling of the full box, but not the smaller-region thermal contraction
in TC4. The ordinary upper boundary-load criterion remains open.

## 8. Sources and adoption

- [wired-cluster-score.md](wired-cluster-score.md), WC3, WC9, WC13--WC15:
  exact bridge/cut pairing and conditional score, plus the random-free-
  complement mass moments and nonlinear estimate. These unchanged
  inputs were not re-audited. The present TF5--TF7 supersede the earlier
  assertion that the averaged term in WC19 was unpaid.
- Fortuin--Kasteleyn--Ginibre, *Correlation inequalities on some partially
  ordered sets*, CMP 22 (1971), 89--103,
  [primary paper](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf),
  Proposition 1 and Section 3.2/(3.29): positive association for the
  finite random-cluster law. The relevant passages were opened.
  Identifying the physical plus boundary gives a finite multigraph;
  omitting the wired component's factor two only changes a global
  constant, so the standard FK lattice condition applies.
- Duminil-Copin--Tassion,
  [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3),
  Theorem 2.1, equation (2.1), Proposition 2.2, and especially Lemma 2.7:
  subcritical finiteness/exponential decay, critical divergence, and the
  modified Simon inequality with its actual free interior correlation
  and tanh coefficient. These exact passages were opened. The short
  susceptibility differentiation and TF15--TF16 are derived above.
- The ordinary Lebowitz four-spin input and its finite-graph source
  are recorded with WC13. It is used in TF13 at its dimension-independent
  zero-field scope.
- The already adopted infrared estimate supplies the upper comparisons
  in TF25. Session 2's boundary-load BL5--BL11, explicitly adopted in
  [cut-compensation.md](cut-compensation.md), supplies only the lower
  susceptibility/variance comparisons used in the other side of TF25.
  Their published reflected-current source is Duminil-Copin--Panis,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  Theorem 1.3/(1.13), with the MMS and infrared inputs specified there.

No other research unit was modified, and no remote or forum write was
made for this derivation. The complete original scaling-limit problem
is not solved by this thermal response bound.
