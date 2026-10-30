# Upper physical thermal response from wired-density displacement

Date: 2026-10-28 (America/Los_Angeles). Continuation baseline: main
`03379889`. The complete ENTRY.md was reread. These are exploratory
author derivations, not an independent verification or a claim of
priority.

**Continuation, 2026-10-29 (UTC), baseline 0c4af499.**
[Screening transport potential](screening-transport-potential.md),
ST13--ST15, retains the endpoint wired probabilities in TU19.
For \(f=\mathbf1_{B_R}\), physical exterior coupling \(\beta_c\),
all internal \(0\le J_e\le\beta_c\), and \(0\le r_e\le1\), it gives
\[
 0\le\Lambda_{J,r}^{f}(t)-\sum_e r_e\mathcal R_{J,e}(t)
 \le CtV_R\left[\varepsilon_\ell+
                  \frac{\ell+1}{R^{1/3}}\right].
\]
Here \(\mathcal R_e\) is TF's original alternative-connection
remainder and \(\varepsilon_\ell=\langle\sigma_0\rangle_{B_\ell}^+\to0\).
Taking \(\ell=\lfloor R^{1/6}\rfloor\) pays the direct bridge term
over the full physical box by \(o(tV_R)\). The estimate uses the
already adopted reflected variance lower bound and infrared/MMS
upper bound for the boundary-strip summation. It does not bound
the remainder or the ordinary boundary mean.

**Continuation, 2026-10-29 (UTC).**
[screened-cluster-susceptibility.md](screened-cluster-susceptibility.md),
SC4--SC6, pays nonzero-screening and hard-avoidance variance bounds with
the calibrated free-formation cost
\(\mathcal R_D(p)=\mu_D^{\rm free}\prod_x(1+p_x\sigma_x)\),
\(p_x=1-e^{-h_x}\); for hard avoidance of \(A\), this is
\(2^{|A|}\mu_D^{\rm free}(\sigma_A=+)\). Its posterior-path
supermartingale, SC33--SC35, pays conditional variances at bounded
revealed-mark stopping times on each fixed normalized horizon.
These results do not bound the ordinary wired mean or provide a
positive fractional saving in the complementary-energy subtraction
TU27.

**Further continuation, 2026-10-28 (America/Los_Angeles), baseline
532eb5b8.**
[screening-concentration-and-cancellation.md](screening-concentration-and-cancellation.md),
CC4--CC10, now pays a positive adjacent complementary-energy fraction
in TU27, with exact conditional-vacancy constants and a stronger
critical-bulk consequence. CC11--CC24 also give logarithmic formation
costs and polynomial conditional-fluctuation bounds. The thermal
estimate still has its spatial volume cost; scale-improving
cancellation and the ordinary wired-mean bound remain open.

## 1. Result and exact scope

The nonnegative remainder in
[thermal-screening-flow.md](thermal-screening-flow.md), TF11, admits an
upper bound in the same ordinary-plus FK law. The useful intermediate
quantity is the loss of wired density under the screening source. A
published conditional-cluster association theorem then compares that
loss with the response to an actual negative spin field. The resulting
upper bound retains the spatial free two-point function, has no
exponential loss, and remains finite when a chosen internal coupling
is cooled to zero.

Let `D` be a finite induced subgraph of `Z^3`, with its ordinary physical
plus exterior represented by one vertex `g`. Retain each physical
exterior edge, including parallel edges after identification. The
physical exterior couplings remain fixed throughout. Internal couplings
`J_e` are nonnegative. Write `phi_J` for the resulting `q=2` FK law,
`C=C_g cap D`, and `I_x=1_{x in C}`. For nonnegative weights `f,g` on `D`,
use different typefaces for the exterior vertex and the weight vector
when needed, and put

\[
 \begin{gathered}
 F=\sum_{x\in D}f_x\sigma_x,\qquad
 G=\sum_{x\in D}g_x\sigma_x,\qquad
 W_f=\sum_xf_xI_x,\qquad m_f=\mathbb E W_f,\\
 Q_J^f(t)=\mathbb E e^{-tW_f},\qquad
 d\phi_{J,t}^f=\frac{e^{-tW_f}}{Q_J^f(t)}d\phi_J,\qquad t\ge0,\\
 b_f^J(x)=\sum_{z\in D}f_zG_{D,J}^{\rm free}(z,x),\qquad
 C_{D,J}^{\rm free}(f,g)=\sum_xg_xb_f^J(x).
 \end{gathered}
 \tag{TU1}
\]

The free correlation in TU1 has the same internal couplings and **no**
exterior plus field. Let `nu_(J,-tf)` be the ordinary-plus spin measure
with the additional physical field `-t f_x` at each site. The first
result is the mixed-source comparison

\[
 \boxed{
 0\le m_g-\mathbb E_{J,t}^fW_g
 \le m_g-\nu_{J,-tf}(G)
 \le t\,C_{D,J}^{\rm free}(f,g).
 }
 \tag{TU2}
\]

This is a displacement bound from the original law. It does not assert
an entrywise covariance bound at every screening tilt.

For a deterministic internal-edge profile `r_e>=0`, define

\[
 \Lambda_{J,r}^f(t)
 =-\left.\frac{d}{da}\log Q_{J+ar}^f(t)\right|_{a=0}.
\]

The thermal upper bound is

\[
 \boxed{
 0\le\Lambda_{J,r}^f(t)
 \le 2t\sum_{e=xy\in E(D)}r_e
               [b_f^J(x)+b_f^J(y)].
 }
 \tag{TU3}
\]

At zero couplings, derivatives are the appropriate one-sided limits.
For two internal coupling arrays `0<=J^-<=J^+`, with exactly the same
physical exterior couplings, integration gives

\[
 \boxed{
 0\le\log\frac{Q_{J^-}^f(t)}{Q_{J^+}^f(t)}
 \le 2t\sum_{e=xy\in E(D)}(J_e^+-J_e^-)
                   [b_f^{J^+}(x)+b_f^{J^+}(y)].
 }
 \tag{TU4}
\]

Thus TU4 covers a nonuniform partial cut, including complete deletion
of its chosen internal bonds. The random complement is always the
actual complement of the physical wired cluster; no regular box is
substituted for it.

For `D=B_(2R)`, `f=1_(B_R)`, all internal couplings equal to `beta`,
and all physical exterior couplings fixed at `beta_c`, let
`V_R=Var_(mu_beta_c)(S_(B_R))` retain its original infinite-volume free
meaning. A concrete consequence, valid for the entire interval
`0<=beta<=beta_c`, is

\[
 \boxed{
 -\partial_\beta\log Q_{\beta,R}^{\rm int}(t)
 \le96\,tV_R,\qquad
 0\le\log\frac{Q_{\beta_c-\delta,R}^{\rm int}(t)}
                    {Q_{\beta_c,R}^{\rm int}(t)}
 \le96\,\delta tV_R
 \quad(0\le\delta\le\beta_c).
 }
 \tag{TU5}
\]

The constant is not optimized. These are actual upper responses, not
an energy-susceptibility premise. At `t=lambda/sqrt(V_R)`, however,
the upper cost is `96 delta lambda sqrt(V_R)`. It does not bound the
ordinary standardized mean `u_R`.

## 2. Conditional-cluster association and negative vertex tilts

The new published input is van den Berg--Häggström--Kahn,
[arXiv:math/0408176v1](https://arxiv.org/pdf/math/0408176v1),
Theorem 2.1, Section 2.1, printed page 9. Its setting is a finite FK
graph with edge-dependent probabilities in `(0,1)` and `q>=1`.
Conditional on two disjoint vertex sets not connecting, increasing
functions of the first open cluster and decreasing functions of the
second are positively associated. Taking the first set to be the
physical exterior vertex and ignoring the second cluster gives

\[
 \text{the law of }(I_x)_{x\in D}\text{ conditional on }
 I_x=0\ (x\in A)\text{ is positively associated}
 \quad\text{for every }A\subset D.
 \tag{TU6}
\]

The theorem uses the edge clusters; vertex membership is an increasing
function of that cluster. Removing the fixed factor `q` of the cluster
containing the exterior vertex changes only normalization, so the
physical wired graph has precisely the required FK law. Parallel
physical edges are retained. Vanishing edge parameters are obtained
by finite-graph limits.

Here is the full preservation argument needed for a finite negative
vertex tilt. Call a probability law on a finite binary vector
*downward associated* if every conditioning of a set of coordinates
to zero, whenever it has positive probability, is associated.

First consider one associated law `rho`, one coordinate `I_i`, and
assume that `rho(. | I_i=0)` is associated. For bounded increasing
functions `A,B`, let

\[
 a_j=\mathbb E_\rho[A\mid I_i=j],\qquad
 b_j=\mathbb E_\rho[B\mid I_i=j],\qquad
 c_j=\operatorname{Cov}_\rho(A,B\mid I_i=j).
\]

Write `p=rho(I_i=1)`. When `0<p<1`, original association applied to
`(A,I_i)` and `(B,I_i)` gives

\[
 a_1-a_0\ge0,\qquad b_1-b_0\ge0.
 \tag{TU7}
\]

Tilting by `z^(I_i)`, `0<z<=1`, changes the probability of `I_i=1`
to `p_z=zp/(1-p+zp)<=p` and leaves both conditional distributions
unchanged. The covariance as a function of a new mixing probability
`v` is exactly

\[
 H(v)=(1-v)c_0+vc_1
             +v(1-v)(a_1-a_0)(b_1-b_0).
 \tag{TU8}
\]

By TU7 it is concave in `v`. Its values at `v=0` and `v=p` are
nonnegative by the two assumed association statements. Hence
`H(p_z)>=0`. This proves association after the one-coordinate tilt.
If `p` is zero or one, the finite tilt is constant and nothing changes.

To retain the assertion under every further zero-conditioning, apply
this argument simultaneously to `rho(. | I_x=0, x in A)` for each
admissible set `A`. If `i in A`, the tilt is constant. Otherwise the
two needed endpoint laws are the conditionings on `A` and on
`A union {i}`; both are associated by downward association. Thus one
negative coordinate tilt preserves **downward** association. Induction
over the finite set of coordinates proves

\[
 \boxed{
 d\rho_{\mathbf h}\propto
       \exp\{-\sum_xh_xI_x\}\,d\rho,quad h_x\ge0,
 \quad\Longrightarrow\quad
 \rho_{\mathbf h}\text{ is downward associated}.
 }
 \tag{TU9}
\]

Apply TU9 to TU6 with `h_x=t f_x`. The wired **vertex-set law** under
`phi_(J,t)^f` is associated. This conclusion does not assert the FKG
lattice condition or association for arbitrary functions of the
screening-tilted bond configuration. Only functions of `C` are used
below.

## 3. Comparison with a physical negative spin field

Work in the original ordinary-plus Edwards--Sokal coupling. Conditional
on the wired vertex set `C`, the spins on `C` equal plus, while the
spins on `S=D\setminus C` have the actual zero-field free Ising law
with the induced internal couplings. Define its normalized source
partition function

\[
 Z_S(tf)=\mu_{S,J}^{\rm free}
             \left(e^{t\sum_{x\in S}f_x\sigma_x}\right)
       =\mu_{S,J}^{\rm free}
             \left(e^{-t\sum_{x\in S}f_x\sigma_x}\right).
 \tag{TU10}
\]

For fixed nonnegative source, this quantity increases under enlargement
of `S`. One direct proof starts with the smaller graph and independent
new vertices. Each new vertex contributes `cosh(t f_x)>=1`. Turning on
the missing ferromagnetic bonds cannot decrease the normalized source
partition function: the logarithmic derivative of that ratio is the
two-point function in the nonnegative source minus its zero-field
value, which is nonnegative by GKS. Consequently `Z_(D\C)(tf)` is a
decreasing function of `C`.

Now reweight the original joint coupling by `exp(-tF)`. Its spin
marginal is exactly `nu_(J,-tf)`. Its marginal on `C` is

\[
 \frac{Z_{D\setminus C}(tf)}
      {\mathbb E_{J,t}^f Z_{D\setminus C}(tf)}
 \;d\psi_{J,t}^f(C),
 \tag{TU11}
\]

where `psi_(J,t)^f` is the screening-tilted wired-set law. Conditional
on `C` in this reweighted coupling, the remaining spins have source
`-tf` on their actual free complement. Spin-flip symmetry and GKS give

\[
 \mathbb E_{\nu_{J,-tf}}[G\mid C]
 =W_g+\mu_{S,J,-tf}^{\rm free}
                   \left(\sum_{x\in S}g_x\sigma_x\right)
 \le W_g.
 \tag{TU12}
\]

Under `psi_(J,t)^f`, `W_g` is increasing and the factor in TU10 is
decreasing. Their covariance is nonpositive by TU9. Therefore

\[
 \nu_{J,-tf}(G)
 \le
 \frac{\mathbb E_{J,t}^f[W_gZ_{D\setminus C}(tf)]}
      {\mathbb E_{J,t}^f Z_{D\setminus C}(tf)}
 \le\mathbb E_{J,t}^fW_g.
 \tag{TU13}
\]

Original FK association also gives `E_(J,t)^f W_g<=m_g`. Finally,
Ding--Song--Sun's arbitrary-real-field covariance comparison, at the
same finite-graph scope already used in WM5, gives

\[
 \begin{aligned}
 m_g-\nu_{J,-tf}(G)
 &=\int_0^t\operatorname{Cov}_{\nu_{J,-sf}}(F,G)\,ds\\
 &\le t\sum_{x,z\in D}g_xf_zG_{D,J}^{\rm free}(z,x).
 \end{aligned}
 \tag{TU14}
\]

This proves TU2. The physical boundary fields may coexist with negative
interior fields along this integral; the arbitrary-field scope is
essential. No signed matrix comparison is used.

In particular, with
`k_f(t)=log E exp[-t(W_f-m_f)]`, TU2 gives the derivative estimate
`0<=k_f'(t)<=t C_(D,J)^free(f,f)`. Integrating recovers the centered
Laplace bound in WM. Here the derivative and mixed-source comparisons
are additional information beyond that Laplace envelope.

## 4. Upper control of the conditional energy and the Russo remainder

For an internal edge `e=xy`, split the exact conditional energy from
WC7 and TF5 into two parts:

\[
 \begin{aligned}
 q_e(C)&=a_e(C)+b_e(C),\\
 a_e(C)&=I_xI_y,\\
 b_e(C)&={\bf1}_{\{x,y\notin C\}}
                 G_{D\setminus C,J}^{\rm free}(x,y).
 \end{aligned}
 \tag{TU15}
\]

The function `a_e` is increasing in `C`. The function `b_e` is
decreasing: after enlarging `C`, it is either zero or a correlation in
a smaller induced free domain, bounded above by the old correlation.
Write `Delta_t A=E A-E_(J,t)^f A`. In the **original** FK law,
`exp(-tW_f)` and `b_e(C)` are both decreasing. Thus
`E_(J,t)^f b_e>=E b_e`. Also
`I_x+I_y-I_xI_y=1_{x in C or y in C}` is increasing. Together with
TF's projected-connectivity sign, these facts give

\[
 0\le\Delta_tq_e
 \le\Delta_ta_e
 \le\Delta_t(I_x+I_y).
 \tag{TU16}
\]

This particular argument needs only original-law FKG, not the new
screened-cluster association theorem.

Let `Xi_e(t)` and `R_e(t)` be the exact quantities of TF10, with
`tau_e=tanh(J_e)` and `p_e=1-exp(-2J_e)`. The identities already proved
there read

\[
 \Delta_tq_e=\tau_e\Xi_e+\mathcal R_e,\qquad
 \Lambda_{J,e}^f=\Xi_e+\Delta_tq_e,\qquad
 \mathcal R_e\ge0.
 \tag{TU17}
\]

For positive couplings, define the deterministic vertex weights
`ell_r(x)=sum_(e incident to x) 2 r_e/p_e`, using only differentiated
internal edges. TU16--TU17 give the sharper response form

\[
 \boxed{
 0\le\sum_er_e\mathcal R_e
 \le\sum_er_e\Delta_tq_e
 \le\Delta_tW_{d_r},\qquad
 \Lambda_{J,r}^f(t)\le\Delta_tW_{\ell_r},
 \quad d_r(x)=\sum_{e\ni x}r_e.
 }
 \tag{TU18}
\]

Indeed `Xi_e<=Delta_t q_e/tau_e` and
`1+1/tau_e=2/p_e`. TU2 then upper-bounds the last quantity by
`t C_(D,J)^free(f,ell_r)`. This already controls the entire remainder
by an actual wired-source response.

To remove the denominator `p_e`, use the direct cut flux itself.
Conditional on `C`, the source mass `A_y` of the free FK cluster of
`y in S` has mean
`sum_(z in S) f_z G_(S,J)^free(z,y)<=b_f^J(y)`. The screening tilt
depends only on `C`, so it does not change this conditional free law.
Since `1-exp(-tA_y)<=tA_y`,

\[
 \begin{aligned}
 \Xi_e(t)
 &\le t\,\mathbb E_{J,t}^f\left[
       I_x(1-I_y)b_f^J(y)
       +I_y(1-I_x)b_f^J(x)\right]\\
 &\le t\max\{b_f^J(x),b_f^J(y)\}
 \le t[b_f^J(x)+b_f^J(y)].
 \end{aligned}
 \tag{TU19}
\]

TU2 and TU16 separately give
`Delta_t q_e<=t[b_f^J(x)+b_f^J(y)]`. Adding them in TU17 proves TU3.
Finite-graph continuity extends this bound to an edge whose coupling
is zero. The coefficient `2` can be replaced edgewise by the displayed
sum-plus-maximum expression; no optimization is needed here.

Taking `t` down to zero in TU18 gives, for positive couplings,

\[
 0\le D_rm_f
 \le\operatorname{Cov}_{\phi_J}(W_f,W_{\ell_r})
 \le C_{D,J}^{\rm free}(f,\ell_r).
 \tag{TU20}
\]

For the last inequality, conditional cluster coloring gives
`Cov_spin(F,G)=Cov_FK(W_f,W_g)+E C_(S,J)^free(f,g)`, and the remaining
term is nonnegative. The same zero-field covariance comparison then
applies. TU3 supplies the variant without inverse edge probabilities.

## 5. Finite cooling and the original nested boxes

Let `J(s)=J^+-s r`, `0<=s<=delta`, with
`J^- = J^+-delta r>=0`. Keep all physical exterior couplings fixed.
Along this path,

\[
 \begin{aligned}
 \log\frac{Q_{J^-}^f(t)}{Q_{J^+}^f(t)}
 &=\int_0^\delta\Lambda_{J(s),r}^f(t)\,ds\\
 &\le2t\int_0^\delta\sum_{e=xy}r_e
                   [b_f^{J(s)}(x)+b_f^{J(s)}(y)]\,ds.
 \end{aligned}
 \tag{TU21}
\]

Free zero-field volume and coupling monotonicity imply
`b_f^(J(s))<=b_f^(J^+)` entrywise, proving TU4. The same argument
permits a piecewise continuously differentiable monotone path, with
the corresponding actual source potential inside the integral. This
is a spatially weighted cost: a bond is charged by the free response
of its endpoints to the original observed source.

For the nested boxes in TU5, free correlations on `D` at every
`beta<=beta_c` are bounded by the original infinite critical free
two-point function. Since every internal degree is at most six,

\[
 \sum_{e=xy\in E(D)}[b_f^J(x)+b_f^J(y)]
 \le6\operatorname{Cov}_{\mu_{\beta_c}}(S_{B_R},S_{B_{2R}}).
 \tag{TU22}
\]

To compare these two source sizes with a fixed constant, partition
`B_(2R)` into eight Cartesian pieces, each contained in a translate of
`B_R`: use `[-2R,0]` and `[1,2R]` in each coordinate. Each piece has
variance at most `V_R`, by nonnegative correlations and translation
invariance. The triangle inequality in `L^2(mu_beta_c)` yields

\[
 V_{2R}\le64V_R,\qquad
 \operatorname{Cov}_{\mu_{\beta_c}}(S_{B_R},S_{B_{2R}})
 \le\sqrt{V_RV_{2R}}\le8V_R.
 \tag{TU23}
\]

TU3, TU22 and TU23 prove TU5. No reflected lower variance estimate,
critical exponent, or continuity of the critical magnetization is
needed for this upper bound.

On TF's independently paid near-critical interval
`delta_R=min{beta_c/2,(12 chi_(4R))^(-1)}`, the old lower bound and the
new upper bound now give the genuine two-sided comparison

\[
 c\delta\,\frac{tN_R}{1+\sqrt3t\sqrt{V_R}}
 \le
 \log\frac{Q_{\beta_c-\delta,R}^{\rm int}(t)}
               {Q_{\beta_c,R}^{\rm int}(t)}
 \le96\delta tV_R,\qquad 0\le\delta\le\delta_R.
 \tag{TU24}
\]

The upper half is valid on the longer interval in TU5. At fixed
normalized source `t=lambda/sqrt(V_R)`, it proves bounded logarithmic
change when `delta sqrt(V_R)` is bounded. On TF's maximal certified
interval its upper expression is of order
`lambda sqrt(V_R)/chi_(4R)`; there is no argument here making that
quantity uniformly bounded or closing `u_R`.

## 6. A source-shift comparison when the cooling profile is observed

The exact displacement bound TU18 also gives a nonlinear comparison
which retains the mean explicitly. Suppose on a cooling path that
all differentiated couplings satisfy `p_e(s)>=p_*>0` and
`d_r(x)<=D_0 f_x`. Put `K=2D_0/p_*`, let
`L(s,t)=log Q_(J(s))^f(t)`, and let `m(s)=E_(J(s)) W_f`.
The function `K W_f-W_(ell_r(s))` is increasing in `C`, so original
FKG and TU18 give

\[
 0\le\partial_sL(s,t)
 \le K[m(s)+\partial_tL(s,t)].
 \tag{TU25}
\]

Integrate along `t(s)=t+K(delta-s)>=0`. Since
`dL(s,t(s))/ds=partial_s L-K partial_t L`, one obtains

\[
 \boxed{
 \log Q_{J^-}^f(t)
 \le\log Q_{J^+}^f(t+K\delta)
       +K\int_0^\delta m(s)\,ds.
 }
 \tag{TU26}
\]

The mean decreases under cooling, so the last integral is at most
`delta m(0)`, but it is not uniformly bounded after normalization.
This statement applies directly to profiles supported on edges whose
endpoint degrees are dominated by the observed source. For full-box
cooling and an inner-box source, TU5 is the mixed-source comparison
that avoids this domination requirement. The additive bound TU4,
unlike TU26, also allows cooled bonds to reach zero.

## 7. Retained cancellation, limitations, and sources

The finer thermal cancellation has not disappeared. The exact
conditional-energy difference is

\[
 \Delta_tq_r
 =\Delta_ta_r
  -\left(\mathbb E_{J,t}^f b_r-\mathbb E b_r\right),
 \qquad
 \mathbb E_{J,t}^f b_r-\mathbb E b_r\ge0.
 \tag{TU27}
\]

TU16 drops the last nonnegative free-complement contribution to obtain
an upper bound. A substantial quantitative saving in this subtraction
could improve TU3. No such lower saving is asserted here. In
particular, the new upper theorem does not pay TC22's original
adjacent third-cumulant cancellation or identify an optimal macroscopic
cut profile.

The logical additions are: association of the negatively tilted wired
vertex set, proved from the published conditional-cluster theorem;
the physical negative-field comparison TU2; an explicit spatial upper
cost for original internal thermal changes TU3--TU4; and the nested-box
two-sided estimate TU24. The proof never assigns FKG to the full tilted
bond law, changes the physical exterior boundary, or replaces an actual
random complement by an unperforated box.

The source ledger is:

- van den Berg--Häggström--Kahn,
  [arXiv:math/0408176v1](https://arxiv.org/pdf/math/0408176v1),
  Theorem 2.1. The finite inhomogeneous statement and its proof setting
  were opened at the needed scope. TU7--TU9 and the spin-field marginal
  argument are given here in full.
- Ding--Song--Sun,
  [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3/(1.4), for the arbitrary-real-field entrywise covariance
  bound already adopted in [wired-mass.md](wired-mass.md), WM5.
- Original finite FK positive association and free ferromagnetic
  correlation monotonicity, at the scopes already used in
  [wired-cluster-score.md](wired-cluster-score.md) and TF.
- TF10--TF12 for the exact physical-edge Russo identity and its
  nonnegative remainder. Those identities are imported unchanged;
  TU15--TU19 supply the new upper estimate.

The full original problem and the ordinary boundary-load criterion
remain open at this stage. The upper thermal comparison is a proved
intermediate estimate, not a non-Gaussian scaling-limit construction.
