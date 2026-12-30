# Thermal information in an erased checkerboard parity

Date: 2026-10-29 (UTC). Seventh continuation, from `main@9d328408537c028a3687382f527a8eb20de97dbd`, after this unit's publication `114837a7792bb32c1af6d35c535e0670de4f81aa`. The complete own ENTRY was reread. This note gives forward derivations on the original nearest-neighbor critical Ising state.

## 1. Result and relation to the existing contact bounds

The actual energy variance contains a uniformly nondegenerate volume-order part which a boundary record cannot retain. This fact gives a sharp source-experiment obstruction, not merely another sufficient response criterion.

Erase one checkerboard parity, retain the other, and reconstruct the erased spins with their exact original conditional law. For a finite signed thermal profile `a`, the conditional energy mean is a bounded local function of the retained spins. The erased residual has conditional variance and an all-real-source exponential bound of order `||a||_2^2`. The retained prior has the exact finite-range `log cosh` action. For simultaneous arbitrary signed magnetic and thermal sources, replacing the exact retained source by its original conditional mean has a paid relative-normalizer error and a full-spin symmetric-KL error of this same squared-coefficient order.

The complementary lower theorem holds for **every** record measurable outside an erased independent set, even after optimizing its source-dependent prior. If the decoder is the original zero-source conditional law, the forward KL loss is at least a fixed constant times the squared thermal coefficients incident to that set. A Hellinger argument also gives a positive total-variation lower bound at a fixed normalized source whenever that ratio does not vanish.

For a sequence of signed energy profiles `a_R`, let `sigma_R^2=Var(E_(a_R))`. For checkerboard retention the following condition is consequently necessary and sufficient for vanishing reconstruction error on each fixed actual-variance source box, in the senses made precise below:

\[
\frac{\|a_R\|_2^2}{\sigma_R^2}\longrightarrow0.
\]

For profiles of order one on order `R^3` edges, this is supervolume energy variance. It is not known here for the critical cube. At the already paid `R^{-2}` thermal scale, the upper and forward-KL lower costs are instead both of order `R^{-1}`.

The general upper fact that heatbath contacts disappear in slow nonlinear source experiments is already proved by session 8, HO1--HO13, and is explicitly credited below. Session 9, CN, also proves the contact Gaussian sector and its joint source factorization. No new contact CLT is claimed. The additions here are the exact physical thermal source/action pair on the retained parity, the finite-source lower bounds optimized over retained priors, and the resulting necessary-and-sufficient energy-variance ratio. All thermal profiles keep their original edge coefficients; no uncharged spatial freezing is performed.

## 2. Original source and its checkerboard decomposition

Let `mu` be the prescribed zero-field critical free state on `Z^3`. Write `E` and `O` for the even and odd checkerboard parities. Every original nearest-neighbor edge has exactly one endpoint in each parity. For finite real coefficients `h_x,a_e`, set

\[
\begin{split}
S_{h,a}(\sigma)
&=\sum_x h_x\sigma_x+
  \sum_{e=\{x,y\}}a_e(\sigma_x\sigma_y-\gamma_e),
\qquad \gamma_e=E_\mu\sigma_x\sigma_y,\\
dP_{h,a}&=Z_{h,a}^{-1}e^{S_{h,a}}d\mu,
\qquad Z_{h,a}=E_\mu e^{S_{h,a}}.
\end{split}
\tag{TR1}
\]

Both signs are allowed in both coefficient families. The thermal coefficients already include their physical source strength. Every centering remains at `mu`.

Condition on `tau=sigma_E`. The odd spins are independent, with fields and original means

\[
H_x(\tau)=\beta_c\sum_{y\sim x}\tau_y,
\qquad m_x(\tau)=\tanh H_x(\tau),
\qquad
v_x(\tau)=h_x+\sum_{y\sim x}a_{\{x,y\}}\tau_y,
\quad x\in O.
\tag{TR2}
\]

Let `nu` denote the actual retained marginal and `K_0(tau,.)` this product conditional law. The conditional source mean and residual are exactly

\[
\begin{split}
M_{h,a}(\tau)
&=E_\mu[S_{h,a}\mid\sigma_E=\tau]\\
&=\sum_{y\in E}h_y\tau_y-\sum_ea_e\gamma_e
  +\sum_{x\in O}v_x(\tau)m_x(\tau),\\
R_{h,a}&=S_{h,a}-M_{h,a}
 =\sum_{x\in O}v_x(\tau)[\sigma_x-m_x(\tau)].
\end{split}
\tag{TR3}
\]

The last expression is a sum of conditionally independent centered variables. Define its deterministic coefficient budget

\[
d^2(h,a)=
\sum_{x\in O}\left(|h_x|+\sum_{y\sim x}|a_{\{x,y\}}|\right)^2
\le2\sum_{x\in O}h_x^2+12\sum_ea_e^2.
\tag{TR4}
\]

For a pure thermal source, the sharper upper bound is `d^2(0,a)<=6||a||_2^2`. Each edge is counted once in that estimate.

The exact conditional log normalizer is a finite sum of local terms. With `L(u)=log cosh u`, put

\[
\begin{split}
W_{h,a}(\tau)
&=\log K_0(\tau,e^{R_{h,a}})\\
&=\sum_{x\in O}
 [L(H_x+v_x)-L(H_x)-v_x\tanh H_x],\\
0\le W_{h,a}(\tau)&\le\frac12\sum_{x\in O}v_x(\tau)^2
\le\frac12d^2(h,a).
\end{split}
\tag{TR5}
\]

The inequalities use `0<L''(u)=sech^2 u<=1` and hold for every retained record and every real source. They do not require that the thermally changed couplings remain ferromagnetic.

## 3. The complete retained action and the natural source prior

### 3.1. Exact finite-range action

Integrating all odd spins in a finite original volume gives a factor `2 cosh H_x` for every eliminated odd site, with the actual boundary contributions retained. Passing to the original infinite-volume marginal gives the finite-range even-spin interaction

\[
\Phi_x(\tau_{N(x)})
=-\log\left[2\cosh\left(\beta_c\sum_{y\sim x}\tau_y\right)\right],
\qquad x\in O.
\tag{TR6}
\]

Each support is the six-neighbor star, of diameter two in original lattice units. This expression retains every generated two-, four-, and six-spin term, together with its constant. The actual marginal `nu` is the chosen state of this exact interaction. Nothing in the argument replaces its critical correlations by an independent prior.

With the physical sources, the local term at an odd site changes from `L(H_x)` to `L(H_x+v_x)`. Thus the exact source-dependent retained density relative to the same original `nu` is

\[
d\nu_{h,a}(\tau)
=\frac{e^{M_{h,a}(\tau)+W_{h,a}(\tau)}}{Z_{h,a}}\,d\nu(\tau),
\qquad
P_{h,a}=\nu_{h,a}K_{h,a},
\tag{TR7}
\]

where `K_(h,a)` has independent odd-spin fields `H_x+v_x`. This is the natural physical source experiment: the source modifies both the retained prior and the eliminated conditional law.

The conditional-mean approximation instead uses

\[
\begin{split}
\widehat Z_{h,a}&=E_\nu e^{M_{h,a}},\\
d\widehat\nu_{h,a}&=\widehat Z_{h,a}^{-1}e^{M_{h,a}}d\nu,\\
Q_{h,a}&=\widehat\nu_{h,a}K_0
       =\widehat Z_{h,a}^{-1}e^{M_{h,a}}d\mu.
\end{split}
\tag{TR8}
\]

The last line identifies its full-spin law. The decoder `K_0` is independent of every source parameter, and the retained source `M_(h,a)` is linear in those parameters. The exact local remainder `W_(h,a)` in TR5 is an explicitly bounded source correction to a complete retained action, rather than an omitted zero-source interaction.

### 3.2. Relative normalizer and full-spin entropy

The pointwise bound TR5 immediately proves

\[
\boxed{
0\le\log\frac{Z_{h,a}}{\widehat Z_{h,a}}
\le\frac12d^2(h,a).}
\tag{TR9}
\]

For the normalized laws in TR7--TR8, let `Delta=log(Z/hat Z)`. Their log density ratio is `R-Delta`. Under `Q`, the conditional residual mean is zero. Under `P`, it is

\[
E_{P_{h,a}}R_{h,a}
=E_{\nu_{h,a}}\sum_{x\in O}
 v_x[\tanh(H_x+v_x)-\tanh H_x]
\in[0,d^2(h,a)].
\tag{TR10}
\]

Consequently

\[
\boxed{
\begin{split}
D(Q_{h,a}\Vert P_{h,a})&=\Delta\le d^2(h,a)/2,\\
D(P_{h,a}\Vert Q_{h,a})+D(Q_{h,a}\Vert P_{h,a})
 &=E_{P_{h,a}}R_{h,a}\le d^2(h,a).
\end{split}}
\tag{TR11}
\]

This proof retains the true source reweighting of the prior throughout. It does not use an entropy triangle inequality or assume boundedness of the individual source partition functions. Both TR9 and TR11 also hold with an arbitrary integrable nonnegative weight on the retained parity in the starting law, because the conditional odd-spin kernel is unchanged. The lower theorem below, in contrast, will use the original physical pair-interaction law.

The zero-source residual also has the all-real conditional bound

\[
K_0(\tau,e^{tR_{h,a}})\le e^{t^2d^2(h,a)/2},
\qquad
\|R_{h,a}\|_{L^p(\mu)}\le C_p d(h,a),
\quad 1\le p<\infty.
\tag{TR12}
\]

This upper contact fact is consistent with, and a special case of, the previously published HO/CN contact estimates. Its explicit product form here supplies the exact source-dependent prior and the matching lower analysis.

## 4. An erased-independent-set lower theorem

### 4.1. Records and optimized priors

Let `I` be any independent set of original nearest-neighbor vertices, and let `mathcal F_I` be the sigma-algebra generated by the spins outside `I`. Let `C` be a record measurable in `mathcal F_I`. The record may be arbitrarily large; in particular it can contain all outside spins. Write `K_C^0` for the original conditional law of the full spin field given that record. Consider every reconstructed law of the form

\[
Q_\eta=\eta K_C^0,
\tag{TR13}
\]

where the retained prior `eta` may depend arbitrarily on the physical source. The conditional decoder is used on its original support; equivalently one may restrict to priors absolutely continuous with the original record marginal. A singular prior component supported on a disjoint record event cannot improve the entropy or affinity optimum for the actual finite-source law. The ideal prior `eta=P_(h,a)^C` is therefore allowed.

The entropy chain rule and data processing give

\[
\begin{split}
\inf_\eta D(P_{h,a}\Vert\eta K_C^0)
&=D(P_{h,a}\Vert\mu)
  -D(P_{h,a}^C\Vert\mu^C)\\
&\ge D(P_{h,a}\Vert\mu)
  -D(P_{h,a}^{\mathcal F_I}\Vert\mu^{\mathcal F_I})\\
&=E_{P_{h,a}^{\mathcal F_I}}
 D(K_{h,a}^I\Vert K_0^I).
\end{split}
\tag{TR14}
\]

Every quantity is a finite-source relative entropy; the infinite number of unperturbed spins causes no extensive subtraction. The identity can equivalently be written directly as the conditional entropy in the last line.

The same statement holds for a source-independent randomized record generated from the outside spins, if the actual joint law of record and spins is retained. Conditional on the outside spins, that randomization changes neither odd/independent-site kernel. For a deterministic record, the joint and full-spin metrics agree because the decoder respects the record. A decoder which is required to reproduce the original **joint** zero-source law exactly must use `K_C^0`; this is the class addressed by the obstruction.

### 4.2. Conditional Bernoulli divergence

For `x in I`, define `H_x,v_x` as in TR2, now using the outside spins. All its neighbors lie outside `I`. The conditional kernels factor over `I`. For one two-state spin with field `H`, its exact source divergence is

\[
D(k_{H+v}\Vert k_H)
=v\tanh(H+v)-L(H+v)+L(H)
\ge\frac12\zeta_B v^2,
\tag{TR15}
\]

provided the fields on the segment from `H` to `H+v` have magnitude at most `B`, where

\[
B=6\beta_c+\|h\|_\infty+6\|a\|_\infty,
\qquad \zeta_B=\operatorname{sech}^2B.
\tag{TR16}
\]

This bound follows by the Bregman integral for `L` and `L''>=zeta_B`. It also has the upper bound `v^2/2`. Every physical one-site field under `P_(h,a)` has magnitude at most `B`, even when some couplings `beta_c+a_e` are negative.

For each fixed `x`, its six neighbors contain no mutual nearest-neighbor edges. Conditional on all other spins under `P_(h,a)`, these neighbors are independent and each has variance at least `zeta_B`. Therefore, for signed thermal coefficients and arbitrary `h_x`,

\[
\begin{split}
E_{P_{h,a}}v_x^2
&\ge E_{P_{h,a}}
  \operatorname{Var}_{P_{h,a}}
  \left(h_x+\sum_{y\sim x}a_{\{x,y\}}\sigma_y
  \,\middle|\,\sigma_{N(x)^c}\right)\\
&\ge\zeta_B\sum_{y\sim x}a_{\{x,y\}}^2.
\end{split}
\tag{TR17}
\]

This elementary neighbor conditioning is why the lower theorem permits signed profiles without using a positive-covariance cancellation argument.

Let `E(I)` be the original edges incident to `I`. As `I` is independent, no edge is counted twice. Combining TR14--TR17 gives

\[
\boxed{
\inf_\eta D(P_{h,a}\Vert\eta K_C^0)
\ge\frac12\operatorname{sech}^4(B)
       \sum_{e\in E(I)}a_e^2.}
\tag{TR18}
\]

No choice of the exact or approximate source-dependent record prior can remove this conditional cost. It is information in the erased physical thermal coordinates. A record which reads and stores the energy itself, as in MT, is outside the premise `C measurable outside I` and correctly escapes the bound.

## 5. A lower bound also in Hellinger distance and total variation

A nonvanishing KL lower bound alone would not rule out vanishing total variation. Here the product conditional law gives a stronger conclusion.

Use the convention `H^2(P,Q)=integral(sqrt(dP)-sqrt(dQ))^2` and `TV=(1/2) integral|dP-dQ|`. Given the outside record, the conditional affinity of the physical and original kernels is

\[
\begin{split}
r(\tau)&=\int\sqrt{dK_{h,a}^I(\tau)dK_0^I(\tau)}\\
&=\prod_{x\in I}
\frac{\cosh(H_x+v_x/2)}
 {\sqrt{\cosh H_x\cosh(H_x+v_x)}},\\
r(\tau)^2&\le
\exp\left\{-\frac{\zeta_B}{4}
                  \sum_{x\in I}v_x(\tau)^2\right\}.
\end{split}
\tag{TR19}
\]

The last inequality is the midpoint convexity gap for `L`, whose second derivative is at least `zeta_B` on each relevant segment.

Every law in TR13 has conditional law `K_0^I` given the outside spins: its density relative to `mu` depends only on the record `C`. Enlarge the class by allowing an arbitrary outside-spin prior `lambda`. The maximal affinity with `P` in this larger class is, by Cauchy--Schwarz in `lambda`,

\[
\sup_\lambda\int\sqrt{dP_{h,a}\,d(\lambda K_0^I)}
=\left(E_{P_{h,a}^{\mathcal F_I}}r^2\right)^{1/2}.
\tag{TR20}
\]

This equality also follows by taking `d lambda` proportional to `r^2 dP^(F_I)`. Define

\[
d_I^2(h,a)=
\sum_{x\in I}\left(|h_x|+\sum_{y\sim x}|a_{\{x,y\}}|\right)^2.
\]

Then `V(tau)=sum_(x in I)v_x(tau)^2<=d_I^2`. The elementary bound
`1-e^{-zeta_B V/4} >= (zeta_B/4)e^{-zeta_B d_I^2/4} V`, followed by TR17, yields

\[
\boxed{
\begin{split}
\inf_\eta H^2(P_{h,a},\eta K_C^0)
&\ge\frac{\zeta_B^2}{4}
 e^{-\zeta_Bd_I^2(h,a)/4}
 \sum_{e\in E(I)}a_e^2,\\
\inf_\eta\|P_{h,a}-\eta K_C^0\|_{\rm TV}
&\ge\frac{\zeta_B^2}{8}
 e^{-\zeta_Bd_I^2(h,a)/4}
 \sum_{e\in E(I)}a_e^2.
\end{split}}
\tag{TR21}
\]

We used `2(1-sqrt z)>=1-z` for `0<=z<=1` and `H^2<=2TV`. As with TR18, randomized-record versions concern the joint law of record and spins. The exponential factor is explicit; it will stay bounded below on the actual-variance source boxes below.

## 6. The exact thermal variance criterion

### 6.1. A nondegenerate local variance component

Let `a` now denote a fixed signed edge profile before multiplication by a scalar source parameter. Put `E_a=sum_e a_e sigma_(e_-)sigma_(e_+)` and `sigma_a^2=Var_mu(E_a)`. For checkerboard retention define

\[
\begin{split}
\overline E_a&=E_\mu[E_a\mid\sigma_E],\\
U_a&=E_\mu\operatorname{Var}_\mu(E_a\mid\sigma_E)
=\sum_{x\in O}E_\mu
  \left[\left(\sum_{y\sim x}a_{\{x,y\}}\sigma_y\right)^2
       \operatorname{sech}^2 H_x\right],\\
\sigma_a^2&=\operatorname{Var}_\mu(\overline E_a)+U_a.
\end{split}
\tag{TR22}
\]

Let `zeta_0=sech^2(6beta_c)`. The same neighbor-conditioning proof as TR17, now at zero source, gives

\[
\boxed{
\zeta_0^2\|a\|_2^2\le U_a\le6\|a\|_2^2,
\qquad \sigma_a^2\ge\zeta_0^2\|a\|_2^2.}
\tag{TR23}
\]

The lower bound holds for signed coefficients. For nonnegative coefficients the intermediate estimate can be strengthened using GKS, but that improvement is unnecessary here. The residual is orthogonal in `L^2(mu)` to every retained-spin observable; its conditional variance is precisely the lost Fisher information of the thermal experiment at zero source.

### 6.2. Matching finite-source bounds

For a sequence `a_R!=0`, define

\[
X_R=\frac{E_{a_R}-E_\mu E_{a_R}}{\sigma_R},
\qquad r_R=\frac{\|a_R\|_2^2}{\sigma_R^2}
\le\zeta_0^{-2},
\qquad P_{R,u}=\mu^{uX_R}.
\tag{TR24}
\]

The conditional-mean source is `u E_mu[X_R|sigma_E]`. Let `Q_(R,u)` be its retained-prior tilt followed by the exact zero-source checkerboard decoder, as in TR8. For every `|u|<=U`,

\[
\begin{split}
d^2(0,u a_R/\sigma_R)&\le6u^2r_R,\\
6\beta_c+6|u|\|a_R\|_\infty/\sigma_R
&\le B_U:=6\beta_c+6U/\zeta_0.
\end{split}
\tag{TR25}
\]

Every original edge is incident to the erased odd parity. Thus TR9, TR11 and TR18 show, with `c_U=(1/2)sech^4(B_U)>0`,

\[
\boxed{
\begin{split}
0\le\log\frac{E e^{uX_R}}
 {E e^{uE[X_R\mid\sigma_E]}}&\le3u^2r_R,\\
c_Uu^2r_R
&\le\inf_\eta D(P_{R,u}\Vert\eta K_0)\\
&\le D(P_{R,u}\Vert Q_{R,u})
\le D_{\rm sym}(P_{R,u},Q_{R,u})
\le6u^2r_R.
\end{split}}
\tag{TR26}
\]

The optimized prior `eta` is on the full retained parity, so the lower bound permits more prior information than any of its coarsenings. The normalization is the actual energy standard deviation throughout.

The total-variation bounds are similarly

\[
\boxed{
c'_Uu^2r_R
\le\inf_\eta\|P_{R,u}-\eta K_0\|_{\rm TV}
\le\|P_{R,u}-Q_{R,u}\|_{\rm TV}
\le\sqrt3\,|u|\sqrt{r_R},}
\tag{TR27}
\]

where one may take
`c'_U=(1/8)sech^4(B_U) exp[-3U^2/(2zeta_0^2)]`.
Only positivity and scale independence of this constant matter.

For any fixed nonzero source value, therefore, vanishing reconstruction error in either forward KL or total variation implies `r_R->0`. Conversely, `r_R->0` makes the explicit conditional-mean construction converge uniformly on every fixed `u` box, with relative normalizer control and symmetric KL. This is the promised necessary-and-sufficient condition for this zero-source reconstruction class:

\[
\boxed{
\text{vanishing checkerboard thermal source-experiment loss}
\quad\Longleftrightarrow\quad
\|a_R\|_2^2=o(\sigma_R^2).}
\tag{TR28}
\]

This equivalence needs no uniform Laplace envelope for `X_R`. It compares normalized finite-source laws and relative normalizers even if the individual normalizers are large. Uniform moments or tightness of the original normalized energy field are separate obligations; TV's ratio `rho v/sigma^3` is one sufficient input for such a Laplace envelope, not a replacement for TR28.

For a cube profile with order-one weights on order `R^3` edges, `||a_R||_2^2` is comparable to `R^3`. TR28 then requires `sigma_R^2/R^3 -> infinity`. Neither this divergence nor its rate is established by the present note. A fixed magnetic susceptibility lower bound does not pay an even-energy susceptibility statement.

## 7. The paid magnetic/thermal macroscopic window

Use the original magnetic normalization `b_R=V(R)^{-1/2}` of this unit, and compact bounded profiles `f,g_k`. Take

\[
h_x=b_R f(x/R),
\qquad a_{\{x,x+e_k\}}=R^{-2}g_k(x/R).
\tag{TR29}
\]

For bounded finite parameter boxes multiplying finitely many such profiles, the same source formula and decoder work simultaneously. The exact coefficient sum gives

\[
d^2(h,a)\le C\left[\frac{R^3}{V(R)}+\frac1R\right].
\tag{TR30}
\]

The established original magnetic lower bound in this unit, FE20, is `V(R)>=cR^(13/3)`. Hence

\[
\boxed{
\log(Z_{h,a}/\widehat Z_{h,a})=O(R^{-1}),
\qquad D_{\rm sym}(P_{h,a},Q_{h,a})=O(R^{-1}),
\qquad \|P_{h,a}-Q_{h,a}\|_{\rm TV}=O(R^{-1/2}).}
\tag{TR31}
\]

This is a complete normalized original-spin experiment with an explicitly specified finite-range retained action. It is uniform on each declared fixed signed source box and requires no energy-variance asymptotic. If one uses only magnetic susceptibility divergence, TR30 still yields convergence, with its displayed actual rate instead of FE20's power.

For a nonzero pure thermal profile in TR29 whose squared lattice sum is comparable to `R^3`, TR18 and TR11 give the matching forward-KL order

\[
cR^{-1}\le\inf_\eta D(P_{0,a}\Vert\eta K_0)
\le D_{\rm sym}(P_{0,a},Q_{0,a})\le CR^{-1}.
\tag{TR32}
\]

The constants depend on the fixed profile and source box. Thus the volume-order UV cost is present but disappears at the infrared-safe normalization. It is not silently set to zero.

The zero-source difference between each original smeared observable and its retained conditional mean has all fixed moment bounds from TR12; in particular the thermal difference is `O_p(R^{-1/2})`. Conditional expectation also inherits every available moment or exponential envelope of the original observable by Jensen. Mixed polynomial-probe transfer still uses those original envelopes; it is not deduced from small KL alone.

Every edge coefficient in TR29 remains at its original position in TR3. The retained thermal density for an edge incident to an odd site `x` is exactly `sigma_y tanh H_x`, with that edge's own coefficient. The six incident coefficients are not replaced by a common sampled value. At actual-variance normalization TR24, the construction likewise uses `a_R/sigma_R` without freezing. A further reduction to block-constant profiles or fewer coarse source coordinates would need its own error payment.

## 8. Geometry, prior-unit overlap, and the remaining obstruction

For a separator or boundary-only record, choose an independent set `I` lying strictly inside the erased interiors. The same lower bounds apply to every incident edge whose source coefficient is nonzero. For regular growing cells and a bulk thermal profile, these edges occupy a positive fraction of the source volume. Thus the actual-variance obstruction is not peculiar to the checkerboard choice. Retaining exact internal and outgoing energy marks, as in MT, is a substantive way to retain the missing source information; discarding those marks cannot be justified by magnetic conditional-mean sufficiency alone.

The exact checkerboard interaction TR6 is local, but it is a strong interaction on a positive density of the original spins. This note does not construct a subarea code, a period-uniform interaction norm, or an RG contraction. Subsequent integration of increasingly many spins requires control of the new conditional energy fluctuations and the retained strong law. The fixed-stage source theorem does not settle that problem.

The relevant concurrent work was read at the stated baseline:

- Session 8, `heatbath-observable-quotient.md`, HO1--HO13 and HO23--HO25: nonlinear contact concentration, finite-source entropy comparison, and the action/source distinction. The upper vanishing-contact phenomenon is inherited background here. The optimized-prior lower bounds TR18 and TR21, and the sharp energy ratio TR28, are the focus of this note.
- Session 9, `contact-gaussian-sector.md`, CN2--CN23: local contacts, their joint analytic Gaussian factorization, and the even-core application. No Gaussian contact limit is rederived or needed here.
- Session 2, `balaban-hidden-flow.md`, HF13--HF19, and `balaban-scalar-decimation.md`: every fixed scalar-anchor period has a complete exponentially local action and a massive hidden graph; the mass constants depend on the accumulated period. Its source flow concerns magnetic linear sources. Those facts do not by themselves give a period-uniform thermal conditional-variance bound. No such extension is assumed in TR1--TR32.
- Session 4, `thermal-source-comparison.md` and `two-channel-deletion.md`: paid physical changes of wired-source response and a free-deletion transmission certificate. They do not identify the adjacent-bond thermal variance ratio in TR28. Session 8's `quartic-current-projection.md` concerns the actual fixed-quartic model and its extra amplitude/source marks; no quartic projection is imported for the original hard-spin thermal calculation.

The main unresolved quantity is now demonstrated by an actual finite-source experiment: how much of the original energy variance lies beyond its mandatory local volume-order component. TV gives a separate two-sided Laplace budget conditional on original response data. The present result shows exactly when a source-independent conditional decoder may erase that local component and when it cannot, while leaving the true source normalization and prior reweighting explicit.

## Source links

- [This unit, thermal-variance-source-budget.md](https://github.com/TheorySwampland/ising-model-cache/blob/114837a7792bb32c1af6d35c535e0670de4f81aa/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/thermal-variance-source-budget.md), TV1--TV42.
- [This unit, Gaussian field equivalence](https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/gaussian-field-equivalence.md), FE20, for the already established original magnetic lower growth used in TR31.
- [Session 8, heatbath observable quotient](https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/heatbath-observable-quotient.md).
- [Session 9, contact Gaussian sector](https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/contact-gaussian-sector.md).
- [Session 2, hidden flow](https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md) and [scalar decimation](https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-scalar-decimation.md).

The quantitative lower estimates above follow from the displayed original one-site conditional formulas, conditional independence of nearest-neighbor stars, the entropy chain rule, and the elementary affinity optimization. They use no unproved critical exponent or hidden-graph mixing rate.
