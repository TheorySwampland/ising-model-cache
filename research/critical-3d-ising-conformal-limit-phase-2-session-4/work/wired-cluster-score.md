# Physical wired-cluster conditioning and its exact thermal score

Date: 2026-10-29 (UTC). Exploration baseline: main
`25ae21286e9a5065ea943f6226ae63ccbe300daf`; preceding own-unit publication
`82d9df67`. These are author derivations, not an independent verification
or a claim of literature priority.

Continuation, 2026-10-29: [thermal-screening-flow.md](thermal-screening-flow.md)
closes the averaged conditional-energy sign left open in the original
version of Section 7. It also gives an exact nonnegative Russo remainder,
a near-critical interval uniform over all complements, and a local
transfer that keeps physical exterior couplings fixed. The pointwise
counterexample WC21 and the bridge/cut identities remain valid.

## 1. Outcome and scope

Conditioning the **actual physical wired FK cluster** leaves an exactly
free Ising law on its complement. This removes any ambiguity about an
external magnetic response, but does not remove the response of the
cluster law itself. That response has an explicit signed bridge/cut
score. Edge-flip pairing identifies its covariance with a positive,
adjacent-edge coalescence flux.

The flux admits a nonlinear lower bound uniformly over the random holes.
For the ordinary critical plus law on `B_(2R)`, let `W` be the mass of its
physical wired cluster in `B_R`, `N=|B_R|`, and let `V=V_R` retain the
infinite-volume critical free-state normalization. Define the score `H`
in WC2 below, summing over **all original edges of the box, including its
physical exterior edges**. For the unchanged-law screening tilt
`d phi_t/d phi = exp(-tW)/E exp(-tW)`,

\[
 \boxed{
 -\mathbb E_t H\ge
 \frac{t\,[N-\mathbb E_tW]}
 {\tanh\beta_c\,[1+\sqrt3\,t\sqrt V]}.
 }
 \tag{WC1}
\]

In particular, at `t=1/sqrt(V)`, the right side is at least
`cN/sqrt(V)>=c sqrt(R)`. Also `E H=0` and `Var(H)>=cN^2/V>=cR`.
The same variance lower bound holds for the conditional projection of
`H` onto the wired vertex set.

These are original-model estimates, not a change to a retained kernel or
an independent-cluster surrogate. They do **not** bound `E exp(-W/sqrt(V))`
from below. The conditional energy term in its thermal derivative now
has its averaged sign paid by TF5--TF7 in the continuation. The exact
partial-weight identity below applies to a
deterministic annular cooling profile, but the all-edge critical lower
bound in WC1 does not automatically localize to that profile.

## 2. The physical graph and an edge-flip identity

Let `D` be a finite nearest-neighbor domain. Represent its ordinary plus
boundary by identifying the actual exterior neighbors with one fixed
vertex `g`. Retain distinct physical exterior edges as parallel edges;
this is the original plus law, with no additional inner shell. For now
allow arbitrary positive ferromagnetic couplings `J_e`, and put
`p_e=1-exp(-2J_e)`. The FK weight is

\[
 \phi(\omega)\ \propto\
 \prod_e p_e^{\omega_e}(1-p_e)^{1-\omega_e}
 \,2^{k_0(\omega)},
\]

where `k_0` counts open clusters not containing `g`. Let `C=C_g(omega)`
include `g`, put `S=D\setminus C`, and fix
`F=sum_(z in D) f_z sigma_z`, with `f_z>=0`. Write
`W=sum_(z in C cap D) f_z` and `N_f=sum_z f_z`.

An edge is a **cut edge of C** here if exactly one endpoint lies in `C`.
It is necessarily closed. An open edge is a **bridge of C** if closing
it detaches a nonempty vertex set from `g`. This definition concerns the
actual open wired cluster and handles parallel edges correctly. For
deterministic weights `r_e>=0`, define

\[
 H_r(\omega)=
 \sum_e r_e\left[
 \frac{2(1-p_e)}{p_e}
       {\bf1}_{\{e\text{ is a bridge of }C\}}
 -{\bf1}_{\{e\text{ is a cut edge of }C\}}
 \right].
 \tag{WC2}
\]

For a cut edge `e=xy` with `x in C, y in S`, let `A_e` be the `f`-mass
of the free open cluster containing `y`. Opening `e` merges this entire
cluster into `C`, so the new wired mass is `W+A_e`. It also decreases
`k_0` by exactly one. The ratio of open to closed FK weights is therefore
`p_e/[2(1-p_e)]`. Closing that bridge is the inverse operation. Pairing
the two configurations, separately for each physical edge, gives for
every real function `a` on the finite set of possible masses

\[
 \boxed{
 \mathbb E[a(W)H_r]
 =\mathbb E\sum_{e\text{ cut of }C}
       r_e\,[a(W+A_e)-a(W)].
 }
 \tag{WC3}
\]

In particular `E H_r=0`. The factor `2` in WC2 is essential: one free
FK cluster disappears in the opening operation. No independence of the
cut edges is used. Configuration-dependent choices of `r_e` are not
covered by this pairing without retaining their change under the flip.

## 3. The free complement and the adjacent coalescence flux

Given the vertex set `C`, all edges between `C` and `S` are closed. The
edges in `S` have the free `q=2` FK law on the induced graph. The edges
inside `C` have product Bernoulli parameters `p_e`, conditioned that all
vertices of `C` connect to `g`. These two conditional laws are independent.
This follows directly by factoring the FK weight: the wired component
has cluster weight one, and only the clusters inside `S` contribute to
`k_0`.

Under Edwards--Sokal, all spins in `C` are plus; the spins in `S` have
the zero-field free Ising law `mu_S`. Define

\[
 b_S(y)=\sum_{z\in S}f_z G_S(z,y),\qquad
 V_S(F)=\sum_{z,w\in S}f_zf_wG_S(z,w).
 \tag{WC4}
\]

Thus `E(F|C)=W`, `Var(F|C)=V_S(F)`, and
`E(A_e|C)=b_S(y)` for a cut edge entering `y`. Set

\[
 I_r(C)=\sum_{\substack{e=xy\text{ cut of }C\\x\in C,\ y\in S}}
                  r_e b_S(y).
 \tag{WC5}
\]

The linear case of WC3 yields the exact positive identity

\[
 \boxed{\operatorname{Cov}_\phi(W,H_r)=\mathbb E I_r(C).}
 \tag{WC6}
\]

Every pair in WC5 is an actual adjacent pair across the current physical
wired cluster. In particular this quantity is not an unlocalized
four-source sum.

There is also a direct spin decomposition. Define

\[
 q_e(C)=
 \begin{cases}
 1,&x,y\in C,\\
 G_S(x,y),&x,y\in S,\\
 0,&\text{exactly one endpoint lies in }C,
 \end{cases}
 \qquad q_r(C)=\sum_e r_e q_e(C).
 \tag{WC7}
\]

Here `sigma_g=1`. The conditional covariance of `F` with `sigma_x sigma_y`
vanishes if both endpoints are in `C`, and also if both are in `S`:
in the latter case the free complement has spin-flip symmetry. If only
`x` lies in `C`, it equals `b_S(y)`. The law of total covariance gives

\[
 \boxed{
 \sum_e r_e\operatorname{Cov}_{+}(F,\sigma_x\sigma_y)
 =\mathbb E I_r(C)+\operatorname{Cov}_\phi(W,q_r(C)).
 }
 \tag{WC8}
\]

Consequently, conditional centering of the free-complement energy does
not remove the crossing term `I_r`. For the internal-edge profiles used
in thermal-compensation.md, WC8 can be substituted into TC22 while
retaining its exact third-cumulant subtraction. It supplies a new
representation, not an upper bound on that subtraction.

## 4. Which score actually differentiates the cluster law?

Let `psi_J` be the law of `C` and vary the deterministic couplings by
`J_e(s)=J_e+s r_e`. Write
`pi_e(C)=E(omega_e|C)` and `c_r(C)=E(H_r|C)`. The FK likelihood derivative
and the Edwards--Sokal identity
`E omega_e=p_e(1+E sigma_x sigma_y)/2` give

\[
 \left.\frac d{ds}\log\psi_{J+sr}(C)\right|_{s=0}
 =q_r(C)-\mathbb E q_r(C)+c_r(C),\qquad
 \mathbb E c_r=0.
 \tag{WC9}
\]

For completeness the conditional correction on one edge is

\[
 c_e(C)=\frac{2\pi_e(C)}{p_e}-1-q_e(C)
 =\begin{cases}
 2(\pi_e(C)/p_e-1),&x,y\in C,\\
 0,&x,y\in S,\\
 -1,&e\text{ cuts }C.
 \end{cases}
 \tag{WC10}
\]

Inside `C`, its conditional Bernoulli law is conditioned on connectivity.
For that increasing event `A`, elementary conditioning gives

\[
 \mathbb P(\omega_e=1\mid A)-p_e
 =(1-p_e)\mathbb P(e\text{ is an open bridge}\mid A).
\]

This proves that WC10 is exactly the conditional projection of WC2;
it is nonnegative on internal wired edges. Outside `C`, ordinary free
Edwards--Sokal gives `2pi_e/p_e-1=G_S(x,y)`. The cut-edge value follows
from `omega_e=0`. These observations also derive WC9 directly, with no
unidentified retained-law derivative.

Since `W` is `C`-measurable, WC6 holds with `c_r` in place of `H_r`.
Differentiating `E W` by WC9 recovers WC8. The extra score is thus a
necessary part of the actual thermal derivative, rather than a choice
of centering convention.

## 5. A nonlinear flux bound uniform over the deleted domain

For `t>=0` let

\[
 Q(t)=\mathbb E e^{-tW},\qquad
 d\phi_t=Q(t)^{-1}e^{-tW}d\phi.
 \tag{WC11}
\]

Because the density only depends on `C`, the conditional free law in `S`
is unchanged. The exponential case of WC3 gives the exact identity

\[
 -\mathbb E_t H_r
 =\mathbb E_t\sum_{e\text{ cut of }C}r_e(1-e^{-tA_e}).
 \tag{WC12}
\]

Here is a useful bound on the free cluster mass, valid in **every** finite
free ferromagnetic graph, including the actual random complement. Let
`A_y` be the `f`-mass of the cluster containing `y`. Conditional on all
FK edges, independent fair cluster signs give

\[
 \mu_S(\sigma_y F^3)
 =\mathbb E_{\phi_S}\left[
 A_y^3+3A_y\sum_{K\ne C_y}A_K^2\right]
 \ge\mathbb E_{\phi_S}A_y^3.
\]

The zero-field Lebowitz four-spin inequality, summed with the nonnegative
weights, gives

\[
 \mathbb E A_y^3\le3b_S(y)V_S(F),\qquad
 \mathbb E A_y^2\le\sqrt3\,b_S(y)\sqrt{V_S(F)}.
 \tag{WC13}
\]

The second inequality is Cauchy--Schwarz applied to
`A_y^(1/2) A_y^(3/2)`. Repeated source labels are included: the four-spin
inequality holds with coinciding sites, and the cluster-sign expansion
counts all ordered triples, including their diagonals. No distinct-mark
restriction is introduced. Explicitly, if two of the four spin labels
coincide, the pairing that joins those two labels already equals the
four-spin expectation because `sigma_x^2=1`; the other two pairing
products are nonnegative. Thus repeated labels need no limiting argument.

For a nonnegative random variable `A` with mean `b>0`,
`1-exp(-tA)>=tA/(1+tA)`. Apply Jensen to `1/(1+tA)` under the size-biased
probability `A dP/b`. Together with WC13 this proves

\[
 \mathbb E(1-e^{-tA_y})
 \ge\frac{t b_S(y)}{1+t\mathbb E A_y^2/b_S(y)}
 \ge\frac{t b_S(y)}{1+\sqrt3\,t\sqrt{V_S(F)}}.
 \tag{WC14}
\]

For `b_S(y)=0` both sides vanish. If the physical couplings in `S` are
at most the critical nearest-neighbor couplings, GKS/domain monotonicity
gives `V_S(F)<=V_mu(F)`, the original infinite-volume free variance.
Therefore, writing this variance as `V`,

\[
 \boxed{
 -\mathbb E_tH_r\ge
 \frac{t}{1+\sqrt3\,t\sqrt V}\,\mathbb E_t I_r(C).
 }
 \tag{WC15}
\]

This estimate is uniform in all holes and requires no reflected box
capture theorem for the perforated domain.

## 6. Critical all-edge consequence

Now take the original critical nearest-neighbor model with all physical
couplings equal to `beta_c`. Put `tau_c=tanh(beta_c)`. The critical
finite-size criterion of Duminil-Copin--Tassion, in its tanh form, states
that every finite `S subset Z^3` and `z in S` satisfy

\[
 \tau_c\sum_{\substack{y\in S,\ x\notin S\\x\sim y}}
            G_S(z,y)\ge1.
 \tag{WC16}
\]

Their equation (2.1) defines this quantity, and the equality of its sharp
threshold with `beta_c` implies WC16. The strict inequality `<1` is an
open finite-volume condition, so it cannot hold at the threshold. This
scope includes disconnected `S`; only the component containing `z`
contributes.

For `r_e=1` on **every original edge incident to D**, the sum in WC5
contains every boundary edge of `S`, with the correct multiplicity at
the physical exterior. Sum WC16 against `f_z`, then condition on `C`:

\[
 I_1(C)\ge\frac{N_f-W}{\tau_c}.
 \tag{WC17}
\]

Combining WC15 and WC17 proves WC1. This is the step which is unavailable
for an arbitrary annular subset of edges, or for a cooled complement:
one cannot discard the omitted positive boundary terms in WC16 and
retain its lower bound.

For `D=B_(2R)`, `F=S_(B_R)` and `V=V_R`, the established wired-mass
variance bound gives `Var(W)<=V`. A direct single-site finite-energy
bound gives `E W<=tanh(6 beta_c)N`. Also `E_tW<=E W`, since its derivative
with respect to `t` is `-Var_t(W)`. Thus

\[
 \begin{aligned}
 -\mathbb E_{1/\sqrt V}H_1&\ge c\frac N{\sqrt V},\\
 \operatorname{Var}(H_1),\ \operatorname{Var}(c_1)
 &\ge\frac{(N-\mathbb EW)^2}{\tau_c^2 V}
 \ge c\frac{N^2}{V}.
 \end{aligned}
 \tag{WC18}
\]

The variance inequalities follow from WC6/WC17 and Cauchy--Schwarz;
`Cov(W,c_1)=Cov(W,H_1)`. The ordinary three-dimensional infrared bound
gives `V_R<=CR^5`, while `N_R` is comparable to `R^3`. This yields the
stated `sqrt(R)` shift and `R` variance lower bound. Neither a critical
exponent assumption nor the stronger reflected lower bound on `V_R` is
needed here. These are unscaled thermal scores; multiplying a thermal
deformation by a vanishing parameter also scales its score.

## 7. Conditional energy and the pointwise obstruction

Keep `t` fixed when differentiating the physical couplings. By WC9 and
the fact that the screening density is `C`-measurable,

\[
 \left.\frac d{ds}\log Q_{J+sr}(t)\right|_{s=0}
 =\mathbb E_t q_r-\mathbb E q_r+\mathbb E_t H_r.
 \tag{WC19}
\]

The last term is quantitatively controlled by WC15, and by WC1 in the
all-edge critical experiment. The first difference was left open in
this note's original publication. The continuation TF5--TF7 resolves it:
`q_e(C)=E[1_{x connected y}|C]`, so its covariance with the
`C`-measurable decreasing `exp(-tW)` is the covariance with the
increasing full FK connection indicator. Original-law FKG gives
`E_t q_r-E q_r<=0` for every nonnegative deterministic profile.
The following calculation explains why that proof uses a conditional
projection rather than pointwise monotonicity of `q(C)`. For uniform
weights,

\[
 q_1(C)=|E(C)|+
          \sum_{e=xy\in E(S)}G_S(x,y).
 \tag{WC20}
\]

The internal wired edge count increases as `C` grows, whereas the free
complement contribution decreases. Applying FKG directly to this
function of the wired vertex set is unjustified; the valid increasing
test is the full connection indicator before conditioning.

In fact, pointwise monotonicity already fails in the **actual critical
box**, including when the added vertex belongs to the observed block.
Take `C_0` to consist of `g` and a straight path from the physical exterior
to the neighbor `e_1` of `x=0`, and put `C_1=C_0 union {0}`. Both wired
vertex sets have positive probability. The origin has exactly one
neighbor in `C_0` and five in its complement. Adding it gains one wired
edge but removes five free edges, each with correlation at least
`tau_c`; all remaining free correlations can only decrease. Therefore

\[
 q_1(C_1)-q_1(C_0)\le1-5\tau_c<0,
 \qquad W(C_1)-W(C_0)=1.
 \tag{WC21}
\]

Here the strict elementary bound `tau_c>1/5` need not be taken from a
numerical value of `beta_c`. The high-temperature path bound gives
`G(0,x)<=sum_(self-avoiding paths 0 to x) (tanh beta)^length`.
After the first edge, among the `5^3` non-backtracking three-step
extensions at least four close a square with the preceding edge and
are forbidden. Hence the self-avoiding connective constant is at most
`121^(1/3)<5`; susceptibility is finite for
`tanh beta<121^(-1/3)`, and `tau_c>=121^(-1/3)>1/5`.
The path bound itself follows by removing a self-avoiding source path
from a positive high-temperature expansion; its remaining constrained
even partition sum is at most the unconstrained one.

Conversely, take `C_0` to contain every vertex except an interior `x`.
Adding that final vertex increases `q_1` by six. Thus no decreasing
pointwise comparison is available either. These positive-probability
configurations rule out a pointwise monotonicity shortcut; they do not
determine the sign of the averaged difference in WC19 and are not
claimed to carry macroscopic probability.

The exact weighted identities remain candidates for a genuine partial
cooling argument. The continuation now supplies the averaged sign,
its reinforcing edge-conditioned remainder, and an internal-cooling
interval of order `1/chi_(4R)`. Its certified integrated normalized
budget tends to zero. What is still needed is an upper thermal response,
a stronger useful interval, or localization to the prescribed smaller
cooling region. WC18 does not itself exclude such improvements, and
WC1 does not establish a lower screening probability or an upper bound
on the ordinary normalized boundary load `u_R`.

## 8. Sources and relation to the current frontier

- The edge-flip pairing, physical-cluster conditioning, exact score,
  and their combinations above are derived explicitly in this note.
  They use ordinary `q=2` FK weights and Edwards--Sokal; no claim of
  priority for these elementary identities is made.
- Duminil-Copin--Tassion,
  [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3),
  Section 2.1, equation (2.1), and the identification of the two critical
  parameters: the critical finite-size criterion WC16. The source was
  opened at this precise scope. Its tanh coefficient is retained.
- Aizenman--Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Section 3.1, Lemma 3.3/(3.6), the finite-graph identity (3.7), and the
  four-point consequence displayed in (3.11): the dimension-independent
  zero-field four-spin Lebowitz sign. Those passages were opened. Only
  the finite-graph sign is used, not a four-dimensional triviality
  theorem. This is also the input already used in
  [mixed-source-response.md](mixed-source-response.md); WC13 gives the
  full cluster-sign and repeated-mark derivation of the needed moment
  consequence.
- [wired-mass.md](wired-mass.md), WM2--WM9: `Var(W_R)<=V_R` in the
  ordinary plus box. The established proof uses Edwards--Sokal and the
  original-model covariance comparison, not a wired/free variance
  identification.
- Duminil-Copin--Panis,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), infrared
  estimate (1.6), already adopted in the unit: only the ordinary upper
  bound `V_R<=CR^5` is used in WC18.
- Session 3's
  [native-response.md at the baseline](https://github.com/TheorySwampland/ising-model-cache/blob/25ae21286e9a5065ea943f6226ae63ccbe300daf/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-response.md)
  was read in full. Its direct-overlap and conditional contact entropy
  concern two independent native source records; neither is imported
  as a bound on this wired-cluster law. The present conditioning instead
  yields its own exact free-complement law.

The new free-box reflected variance capture is not assumed for arbitrary
deleted domains. WC13--WC15 avoid that transfer by using only moment
inequalities valid in each actual finite free complement. The full
three-dimensional Ising scaling-limit problem and the ordinary boundary
screening target remain open.
