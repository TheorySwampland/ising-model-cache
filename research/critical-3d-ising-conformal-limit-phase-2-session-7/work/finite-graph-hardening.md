# Quantitative hardening on a finite graph

Date: 2026-10-28 (America/Los_Angeles).

Status: author exploration, with a complete elementary derivation of the finite-graph bounds below; not independently reviewed. This addresses milestone 1 in `input/direction.md`. It does **not** establish the critical infinite-volume universality bridge or any conformal-limit claim in `input/problem.md`.

Subsequent notes in this batch prove convergence of the soft critical parameter:
[subcritical-stability.md](subcritical-stability.md) and
[critical-temperature.md](critical-temperature.md). This supplies parameter
convergence, while leaving the growing-volume thermal-error rate in (30)
unresolved. The conditional physical-source estimates are strengthened in
[source-matching.md](source-matching.md).

## 1. Statement and exact sign-amplitude decomposition

Let $G=(V,E)$ be a finite simple graph with $N=|V|\geq1$ and maximum degree at most $D$. Use free boundary conditions. For $0\leq\beta\leq B$, real $|h_i|\leq H$, and $g>0$, set

\[
 Z_g(h)=\int_{\mathbb R^V}
 \exp\!\left\{\beta\sum_{ij\in E}\phi_i\phi_j+
 \sum_i h_i\phi_i-g\sum_i(\phi_i^2-1)^2\right\}d\phi,
\]

and let $Z_I(h)$ be the corresponding Ising partition function, with spins $\sigma_i\in\{-1,1\}$, the same graph, and the same $\beta,h$. All constants below are independent of the shape and size of $G$.

Write $\phi_i=\sigma_i(1+u_i)$, where $u_i>-1$, and define

\[
 V(u)=u^2(u+2)^2,\qquad
 z_g=\int_{-1}^{\infty}e^{-gV(u)}du,\qquad
 \nu_g(du)=z_g^{-1}e^{-gV(u)}1_{\{u>-1\}}du.
\]

For a sign configuration define

\[
 b_i(\sigma)=h_i\sigma_i+\beta\sum_{j\sim i}\sigma_i\sigma_j,
 \quad J_{ij}(\sigma)=\beta\sigma_i\sigma_j,
\]

\[
 S_\sigma(u)=\sum_i b_i(\sigma)u_i+
 \sum_{ij\in E}J_{ij}(\sigma)u_i u_j,
 \qquad R_g(\sigma;h)=\mathbb E_{\nu_g^{\otimes V}}e^{S_\sigma(u)}.
\]

This gives the exact identity

\[
 Z_g(h)=z_g^N\sum_\sigma
 e^{\beta\sum_{ij\in E}\sigma_i\sigma_j+\sum_i h_i\sigma_i}
 R_g(\sigma;h).
 \tag{1}
\]

The factor $z_g^N$ is essential when comparing pressures. There is no additional factor $2^N$: the sum in (1) already counts both signs.

Put $A=H+BD$, $K=BD/2$. The main bound proved below is

\[
 -C_-\frac{N}{g}\leq\log R_g(\sigma;h)
 \leq C_+\frac{N}{g},\qquad
 g\geq g_0:=\max\{1,A^2,4K\},
 \tag{2}
\]

uniformly in $G,\beta,h,\sigma$. Explicit choices of $C_\pm$ are given next. In particular, this improves a bound based only on absolute radial displacement, whose first scale is $N/\sqrt g$, to $N/g$.

## 2. Explicit one-site estimates

Define the positive numerical constant

\[
 c_0=\int_{-1/2}^{1/2}e^{-25v^2/4}dv,
 \qquad
 L_1=\frac{3\sqrt\pi/4+1/2+1/(8e)}{c_0},
\]

and, for any $p\geq0$,

\[
 K_p=\frac{e}{c_0}\int_{\mathbb R}|v|^p e^{-v^2/2}dv
 =\frac{e\,2^{(p+1)/2}\Gamma((p+1)/2)}{c_0}.
 \tag{3}
\]

These constants are deliberately unoptimized.

For $g\geq1$, $V(u)\geq u^2$ on $u\geq-1$. On

\[
 |u|\leq (2\sqrt g)^{-1},
\]

we have $V(u)\leq25u^2/4$, so

\[
 z_g\geq c_0g^{-1/2},\quad
 \mathbb E_{\nu_g}u^2\leq\frac{\sqrt\pi}{2c_0g},\quad
 \mathbb E_{\nu_g}|u|^3\leq\frac1{c_0g^{3/2}}.
 \tag{4}
\]

The mean has an extra cancellation. Since

\[
 V'(u)=8u+12u^2+4u^3,
\]

integration of the derivative of $e^{-gV}$ over $[-1,\infty)$ gives

\[
 8\mathbb E_{\nu_g}u+12\mathbb E_{\nu_g}u^2+
 4\mathbb E_{\nu_g}u^3=\frac{e^{-g}}{g z_g}.
 \tag{5}
\]

The boundary term is positive. Using (4) and

\[
 \sqrt g\,e^{-g}\leq e^{-1}\qquad(g\geq1)
\]

in (5) yields

\[
 \left|\mathbb E_{\nu_g}u\right|\leq\frac{L_1}{g}.
 \tag{6}
\]

For $g\geq g_0$, the inequalities

\[
 A|u|\leq\frac g4u^2+\frac{A^2}{g},\qquad K\leq g/4
\]

give the useful weighted estimate

\[
 \mathbb E_{\nu_g}\left[|u|^p e^{A|u|+Ku^2}\right]
 \leq K_p g^{-p/2}.
 \tag{7}
\]

Indeed, after division by the lower bound on $z_g$, the numerator is bounded by $e\int_{\mathbb R}|u|^pe^{-gu^2/2}du$.

## 3. Proof of the uniform action and pressure bounds

For $|b|\leq A$,

\[
 \left|e^{bu+Ku^2}-1-bu\right|
 \leq (A^2/2+K)u^2 e^{A|u|+Ku^2}.
\]

Consequently, with

\[
 C_+=A L_1+(A^2/2+K)K_2,
 \qquad C_-=A L_1+K L_1^2,
 \qquad C_R=C_++C_-,
 \tag{8}
\]

we have

\[
 \mathbb E_{\nu_g}e^{bu+Ku^2}\leq1+C_+/g\leq e^{C_+/g}.
\]

The edge bound $2|u_i u_j|\leq u_i^2+u_j^2$ implies

\[
 S_\sigma(u)\leq\sum_i(b_i u_i+K u_i^2),
\]

so independence gives the upper half of (2). For the lower half use Jensen on the original $S_\sigma$, retaining its signed linear terms:

\[
 \log R_g\geq\mathbb E S_\sigma
 \geq-\frac{N A L_1}{g}-\frac{N K L_1^2}{g^2}
 \geq-C_-N/g.
 \tag{9}
\]

Thus (2) is proved without an expansion in graph size or an assumption about Ising correlations.

For the normalized finite-volume pressure the conclusion is

\[
 -\frac{C_-}{g}\leq
 \frac1N\log\frac{Z_g(h)}{z_g^N}-\frac1N\log Z_I(h)
 \leq\frac{C_+}{g}.
 \tag{10}
\]

If thermodynamic pressures are taken along a sequence for which they exist, (10) passes to those pressures. It does not by itself pass to Gibbs-state correlation functions or determine a critical point.

## 4. Sign laws, real sources, and conditional radial moments

Let $P$ denote the Ising law and $Q$ the sign marginal of the soft law at the same $G,\beta,h$. Put

\[
 W=C_RN/g.
\]

By (1)–(2),

\[
 e^{-W}\leq\frac{dQ}{dP}(\sigma)\leq e^W.
 \tag{11}
\]

In particular, for any nonnegative function $F$ of the signs,

\[
 e^{-W}\mathbb E_PF\leq\mathbb E_QF\leq e^W\mathbb E_PF,
\]

and

\[
 |\mathbb E_QF-\mathbb E_PF|
 \leq(e^W-1)\mathbb E_P|F|
 \tag{12}
\]

for every real or complex $F$. A useful bounded-observable version is

\[
 \|Q-P\|_{\mathrm{TV}}\leq\min\{1,W/4\}.
 \tag{13}
\]

For completeness, interpolate $P_t\propto e^{t\log R_g}P$. The derivative of $P_t(B)$ is $\operatorname{Cov}_{P_t}(1_B,\log R_g)$, whose absolute value is at most one quarter of the range of $\log R_g$, hence at most $W/4$. Integrate in $t\in[0,1]$. Equation (13) concerns the **sign marginal only**; a continuous soft-spin measure and its discrete Ising counterpart have total-variation distance one as measures on $\mathbb R^V$.

For a real source $v$, with both $h$ and $h+v$ in the fixed componentwise interval $[-H,H]$, define

\[
 W_g(v;h)=\log\mathbb E_{g,h}e^{\sum_i v_i\phi_i},\qquad
 W_I(v;h)=\log\mathbb E_{I,h}e^{\sum_i v_i\sigma_i}.
\]

The same interval of length $C_RN/g$ contains the two normalized partition-function errors in (10). Subtraction therefore yields

\[
 |W_g(v;h)-W_I(v;h)|\leq C_RN/g.
 \tag{14}
\]

This is a real-source statement. No assertion about the logarithm at complex sources or its zero-free domain is being made.

Conditional on any fixed sign configuration, the radial law is 

\[
 d\nu_{g,\sigma,h}(u)=R_g(\sigma;h)^{-1}e^{S_\sigma(u)}
 d\nu_g^{\otimes V}(u).
\]

For any site $i$ and $p\geq1$, apply the upper product bound with $|u_i|^p$ at the marked site, use (7) there, and use (9) in the denominator. This proves

\[
 \mathbb E_{g,\sigma,h}|u_i|^p
 \leq K_p e^W g^{-p/2}.
 \tag{15}
\]

The same inequality holds after averaging over signs. It does not require independence under the interacting radial law. A stronger amplitude estimate independent of volume is given in [critical-window.md, Sections 3–4 and 7](critical-window.md).

For $L_w(\phi)=\sum_iw_i\phi_i$ and $L_w(\sigma)=\sum_iw_i\sigma_i$, Minkowski gives the quantitative coupling bound

\[
 \|L_w(\phi)-L_w(\sigma)\|_{L^p(\mu_{g,h})}
 \leq\varepsilon_p(w):=
 K_p^{1/p}e^{W/p}\frac{\|w\|_1}{\sqrt g}.
 \tag{16}
\]

For a bounded real Lipschitz function $F$, for example,

\[
 |\mathbb E_{g,h}F(L_w(\phi))-\mathbb E_{I,h}F(L_w(\sigma))|
 \leq\operatorname{Lip}(F)\varepsilon_1(w)
 +2\|F\|_\infty\min\{1,W/4\}.
 \tag{17}
\]

## 5. Physical source moments and pressure derivatives

### 5.1 Moment transfer using available normalized moment bounds

Set $X=L_w(\sigma)$, $Y=L_w(\phi)$, and

\[
 M_k=\|X\|_{L^k(P)},\qquad k\geq1.
\]

Combining (11), (12), and (16) gives

\[
 \boxed{
 |\mathbb E_{g,h}Y^k-\mathbb E_{I,h}X^k|
 \leq (e^W-1)M_k^k
 +k\varepsilon_k(w)
 \big(e^{W/k}M_k+\varepsilon_k(w)\big)^{k-1}.}
 \tag{18}
\]

To see the second term, use $Y=X+(Y-X)$, the inequality

\[
 |Y^k-X^k|\leq k|Y-X|(|X|+|Y-X|)^{k-1},
\]

and Hölder. This estimate avoids multiplying the sign-law error by the worst-case bound $\|w\|_1^k$ whenever a useful moment bound is already known.

The direction can be reversed: from (11) and (16),

\[
 \|X\|_{L^k(P)}\leq e^{W/k}
 \big(\|Y\|_{L^k(\mu_{g,h})}+\varepsilon_k(w)\big).
 \tag{19}
\]

Thus normalized moment bounds supplied by a soft-spin construction also suffice. Mixed moments follow by the same telescoping and Hölder argument, or by polarization applied to real linear combinations of sources.

### 5.2 Completely explicit finite-graph bounds without an input moment estimate

An integration-by-parts refinement makes the first conditional radial moment $O(g^{-1})$, rather than $O(g^{-1/2})$. For the conditional radial law, let

\[
 \mathcal B_i=\frac{e^{-g}}{z_gR_g}
 \mathbb E_{\nu_g^{\otimes(V\setminus\{i\})}}
 e^{S_\sigma(u)|_{u_i=-1}}.
\]

The same boundary calculation as in (5) gives

\[
 8g\mathbb E u_i=
 \mathbb E\left(b_i+\sum_{j\sim i}J_{ij}u_j\right)
 +\mathcal B_i-12g\mathbb E u_i^2-4g\mathbb E u_i^3.
 \tag{20}
\]

At $u_i=-1$ the physical spin at $i$ is zero. Algebraically, the remaining coefficients are $b_j-J_{ij}$ for neighboring sites, which are exactly the coefficients of the graph with site $i$ removed, and still satisfy the bound $A$. Therefore

\[
 \mathcal B_i\leq c_0^{-1}e^{A-g}\sqrt g\,e^W.
\]

With (15) in (20), an explicit convenient choice is

\[
 D_1=\frac A8+\frac{BDK_1}{8}+\frac{3K_2}{2}+
 \frac{K_3}{2}+\frac{e^{A-1}}{8c_0},
\]

for which

\[
 |\mathbb E_{g,\sigma,h}u_i|\leq D_1e^W/g.
 \tag{21}
\]

For any ordered list $i_1,\ldots,i_k$, repetitions allowed, expand the product of $1+u_{i_\ell}$. Terms with one $u$ use (21). A term with $q\geq2$ factors is bounded by Hölder and (15) by $K_qe^Wg^{-q/2}\leq K_qe^W/g$. Hence, with

\[
 D_k=kD_1+\sum_{q=2}^k\binom{k}{q}K_q,
\]

we obtain

\[
 \left|\mathbb E_{g,\sigma,h}
 \prod_{\ell=1}^k(1+u_{i_\ell})-1\right|
 \leq D_ke^W/g.
 \tag{22}
\]

It follows that

\[
 \left|\mathbb E_{g,h}\prod_{\ell=1}^k\phi_{i_\ell}
 -\mathbb E_{I,h}\prod_{\ell=1}^k\sigma_{i_\ell}\right|
 \leq\min\{2,W/2\}+D_ke^W/g.
 \tag{23}
\]

For linear observables with weights $w^{(1)},\ldots,w^{(k)}$, multiply the right side of (23) by $\prod_\ell\|w^{(\ell)}\|_1$. This is an explicit bound, but it is less useful than (18) for normalized critical observables.

Pressure derivatives are joint cumulants of the corresponding physical linear observables. The ordinary moment-cumulant identity now supplies an explicit bound of every fixed order. More precisely, put

\[
 \eta_k=\max_{1\leq j\leq k}\{\min(2,W/2)+D_je^W/g\},\quad
 T_k=\max_{1\leq j\leq k}\{1+D_je^W/g\}.
\]

Then the difference of the order-$k$ joint cumulants is at most

\[
 \eta_k\left(\prod_{\ell=1}^k\|w^{(\ell)}\|_1\right)
 \sum_{r=1}^k \left\{\begin{matrix}k\\r\end{matrix}\right\}
 r! T_k^{r-1},
 \tag{24}
\]

where the braces are Stirling numbers of the second kind. For pressure per vertex, divide by $N$. This follows by telescoping the product of moments for each partition with $r$ blocks; its cumulant coefficient has absolute value $(r-1)!$. No susceptibility or correlation-decay hypothesis is hidden in (24).

## 6. First nontrivial effective interaction

For a fixed finite graph and bounded $\beta,h$, the elementary Laplace expansion gives, uniformly in the finitely many sign configurations,

\[
 \log R_g(\sigma;h)=
 \frac1{16g}\sum_i\big(b_i(\sigma)^2-3b_i(\sigma)\big)
 +O_{G,B,H}(g^{-2}).
 \tag{25}
\]

The remainder in this displayed formula is a **fixed-graph** remainder. A bound proportional to $N/g^2$ in a local interaction norm requires an additional argument; it is not being inferred from finite-dimensional Laplace asymptotics. The separate local argument in [local-effective-action.md, LE3–LE4](local-effective-action.md#1-result-and-scope) supplies this uniform-volume remainder strengthening.

Here is the coefficient calculation. For the one-site integral with linear tilt, put $v=\sqrt g\,u$. Its Gaussian weight is $e^{-4v^2}$; the correction in the exponent is

\[
 (bv-4v^3)g^{-1/2}-v^4g^{-1}.
\]

The centered Gaussian has moments $\mathbb Ev^2=1/8$, $\mathbb Ev^4=3/64$, $\mathbb Ev^6=15/512$. The coefficient of $g^{-1}$ in the integral divided by its leading Gaussian value is

\[
 \mathbb E\left[\tfrac12(bv-4v^3)^2-v^4\right]
 =(b^2-3b+3)/16.
\]

Division by the untilted $z_g$ removes $3/16$. The edge term in the rescaled exponent is $g^{-1}\sum J_{ij}v_i v_j$, whose leading Gaussian expectation vanishes for distinct sites. Thus it contributes no additional coefficient at order $g^{-1}$, proving the coefficient in (25). Odd half-integer coefficients vanish by parity. Splitting at fixed small $|u_i|$, Taylor expanding with remainder near the unique radial minimum, and using $V(u)\geq u^2$ outside that neighborhood gives the fixed-graph remainder stated in (25).

In particular,

\[
 \mathbb E_{\nu_g}u=-\frac3{16g}+O(g^{-2}),\qquad
 \mathbb E_{\nu_g}u^2=\frac1{8g}+O(g^{-2}).
\]

At zero field, (25) becomes

\[
 \log R_g(\sigma;0)=
 \frac{\beta^2|E|}{8g}
 -\frac{3\beta}{8g}\sum_{ij\in E}\sigma_i\sigma_j
 +\frac{\beta^2}{8g}
 \sum_i\sum_{\substack{j<k\\j,k\sim i}}\sigma_j\sigma_k
 +O_{G,B}(g^{-2}).
 \tag{26}
\]

The ordering $j<k$ is any fixed ordering of vertices. The same endpoints can appear through different middle vertices; they are counted with that multiplicity. Formula (26) exhibits an order-$g^{-1}$ nearest-neighbor correction and distance-two couplings. Hardening is therefore not, even at first order, solely a change of the nearest-neighbor temperature.

The source terms at this order are

\[
 \frac1{16g}\sum_i\left[
 h_i^2-3h_i\sigma_i+2\beta h_i\sum_{j\sim i}\sigma_j\right].
 \tag{27}
\]

They record both a change of the physical linear observable and a local quadratic source term. Replacing physical $\phi$ by its sign without tracking these terms loses observable information, despite the useful quantitative estimates above.

## 7. Scale windows and exactly what remains conditional

For a sequence of finite graphs and common linear sources, the elementary sufficient hardening conditions are

\[
 \frac{N_a}{g_a}\longrightarrow0,\qquad
 \frac{\|w_a\|_1}{\sqrt{g_a}}\longrightarrow0.
 \tag{28}
\]

Equation (17) then transfers finite-dimensional weak limits. Equations (18)–(19) transfer every fixed mixed moment whenever either model supplies the corresponding bounded absolute moments. These are sufficient conditions, not a claim of an optimal volume exponent. They do not assume a high-temperature or weak-coupling Ising regime.

For lattice points in a fixed physical box and

\[
 w_{a,x}=c\,a^{3-\Delta}f(ax),\quad
 f\in C_c^\infty,\quad\Delta\in(1/2,1),
\]

one has $N_a=O(a^{-3})$, $\|w_a\|_1=O(a^{-\Delta})$. Thus

\[
 g_a a^3\longrightarrow\infty
 \tag{29}
\]

already implies both conditions in (28). The amplitude part has size at most a constant times $a^{-\Delta}/\sqrt{g_a}$, which vanishes since $\Delta<3/2$. For a growing physical box of side $L(a)$, the sign-law condition becomes $g_a\gg L(a)^3a^{-3}$; source support and tails must be accounted for separately.

The same estimate also gives a finite-dimensional real log-generating-function error $O(N_a/g_a)$ for sources $v_{a,x}=\sum_\ell t_\ell w^{(\ell)}_{a,x}$ whose componentwise size stays bounded. The total $\ell^1$ norm of the source need not be bounded for (14).

If the two models are compared at different inverse temperatures $\beta_g$ and $\beta_I$, the range of the additional Ising log weight is at most

\[
 2|E|\,|\beta_g-\beta_I|\leq DN|\beta_g-\beta_I|.
\]

One may therefore replace $W$ in the sign comparison by

\[
 W_{\mathrm{tot}}=C_RN/g+DN|\beta_g-\beta_I|,
 \tag{30}
\]

using a common upper bound on the inverse temperatures. The radial estimates themselves continue to use the soft-model parameters. A bare assertion $\beta_c(g)\to\beta_c$ does not supply the growing-volume requirement $N|\beta_c(g)-\beta_c|\to0$. An $O(g^{-1})$ critical shift, if separately proved with a uniform constant, would be compatible with (29); it is not proved here.

Other missing inputs are equally explicit:

- A critical infrared theorem uniform in a hardening window satisfying (28), with the same physical length and field normalization.
- Control of the critical tuning and all induced local interactions, including those displayed in (26).
- Compatibility of the growing free box with the prescribed infinite-volume critical free state. The uniform pressure bound does not give a uniform local-state comparison after sending $N\to\infty$ at fixed $g$.
- Fixed, finite, nonzero normalization amplitude and a common pure-power exponent; moment or Binder-ratio transfer does not identify either.
- The subsequent OS, clustering, separated-point regularity, and full Möbius covariance requirements of the original problem.

The main output is therefore a concrete finite-volume hardening ledger: an $O(N/g)$ sign action error, an $O(1/g)$ pressure error, an explicit real-source bound, physical-moment transfer with a usable scale window, and the first generated interactions. It is a bridge component, not a universality theorem.
