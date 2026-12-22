# Shared star paths: an all-strength bound for the actual even response

Date: 2026-10-27 (America/Los_Angeles). Phase 2, session 1. Author derivation; independent review is pending. The root guide, complete unit entry and current status were reread before this continuation. This is a new research argument, not a separate review of earlier manuscripts. No numerical experiment is a proof premise.

## Result and provenance boundary

The single-edge response theorem extends to arbitrarily many positive source sites whose connecting core is a star. The observations can lie anywhere in the original tree, including the center, source leaves and their exterior branches. Different source pairs may share the center and the same observations. The original signal and the original covariance operator condition are unchanged.

Let \(T\) be a finite tree with finite ferromagnetic couplings, free boundary and zero field. Choose a vertex \(0\) and distinct neighbors \(1,\ldots,n\); their edges to \(0\) form the star core. Assume

\[
 X=w_0\sigma_0+\sum_{i=1}^n w_i\sigma_i,
 \qquad w_i\ge0,\qquad C=EX^2>0.
 \tag{SR1}
\]

There is no bound on \(n\), the sizes of the exterior branches, or the number of observations. For two independent original replicas set \(q_j=\sigma_j\tau_j\), and observe any deterministic \(I\subseteq T\):

\[
 O_j(t)=t u_jq_j+B_j(t),\qquad u_j\ge0.
 \tag{SR2}
\]

Use precisely

\[
 G_{jk}=E\sigma_j\sigma_k,\qquad
 M=D_u(G_I\circ G_I)D_u,\qquad
 h_j=EX\sigma_j,\qquad
 A=\frac1{C^2}\sum_{j\in I}u_j^2h_j^4.
 \tag{SR3}
\]

If \(\|M\|_{\mathrm{op}}\le1\), the actual response satisfies

\[
 \boxed{
 \operatorname{Var}\!\left(E[X^2/C\mid\mathscr Y_t]\right)
 \le 8t^2A,\qquad 0\le t<\infty.}
 \tag{SR4}
\]

The constant is not claimed optimal. In particular, the sharper \(1/8\) constant for a single source edge in [retained-response-03.md](retained-response-03.md) is preserved; the new result pays for arbitrarily many paths sharing a center.

An explicit bound proved below is

\[
 \operatorname{Var}(m_t)\le
 \min\left\{
 4e^{2x(t)}x(t)^2
 \left[
 \frac1{2\sqrt2}+
 \sqrt{\frac12+x(t)+\frac{x(t)^2}{4}}
 \right]^2,\quad \frac t4+2t^2
 \right\}A,
 \qquad
 x(t)=\frac23(e^{3t/2}-1).
 \tag{SR5}
\]

The first expression has order \(t^2\) at zero. The second expression controls the remainder of the strength axis. Their combination gives the constant in (SR4).

**Prior result, not a new deficit theorem.** Frozen Phase 1 unit 3.3.4 already proves
\(\delta_X\ge A/2\) for every nonnegative source on every finite forest, with this original \(M\) and \(A\): see [tree-allocation-linear-budget-batch24.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/tree-allocation-linear-budget-batch24.md), T1–T16 and §7. That original-law linear budget is stronger than the physical-deficit corollary TR5 of the preceding local note. It does not itself estimate the actual Gaussian even response. The increment here is (SR4), together with the branch-channel compression and the reciprocal-density argument used to prove it. Neither the previous forest deficit theorem nor the DSS/Loewner inputs are counted again.

## 1. The exact tree overlap and the observation branches

Write \(\rho_e=\tanh J_e\). The free original root spin is fair and the original edge products are independent with means \(\rho_e\). Hence the overlap is exactly the free pair Ising tree with edge transmissions \(\rho_e^2\), and

\[
 c_{jk}:=Eq_jq_k=G_{jk}^2.
 \tag{SR6}
\]

This is the tree representation used in the preceding note. No analogous pair-model representation is assumed on a cyclic graph.

Delete the \(n\) core edges. Let \(T_i\) be the resulting component containing core vertex \(i\), for \(i=0,\ldots,n\), and put \(I_i=I\cap T_i\). The component can be much larger than the core and can contain arbitrarily many observed vertices.

For the independent free overlap experiment on \(T_i\), let \(P_i\) denote its time-\(t\) output law and define its endpoint predictor

\[
 r_i=r_i(t,Y_i)=E_{T_i}[q_i\mid Y_i],\qquad
 B_i=\sum_{j\in I_i}u_j^2c_{ij}^2
     =\sum_{j\in I_i}u_j^2G_{ij}^4.
 \tag{SR7}
\]

The distribution of \(r_i\) under \(P_i\) is symmetric. This follows by flipping every overlap spin and every observation in \(T_i\). At a finite Gaussian time \(|r_i|<1\) almost surely. The conditional output density, relative to the fair-root component law, is exactly

\[
 \frac{dP_i(\,\cdot\mid q_i=\varepsilon)}{dP_i}(Y_i)
 =1+\varepsilon r_i(Y_i),\qquad \varepsilon=\pm1.
 \tag{SR8}
\]

The original full tree, conditional on the core overlap spins, has independent component channels of this form. Thus these are its actual observation channels; they are not independent replacement source samples.

### Compression of the original operator condition

Let \(\rho_i=\tanh J_{0i}\), \(s_i=\rho_i^2\), for \(i\ge1\), and set \(s_0=1\) as an algebraic convention for the center channel. There is no added physical edge with infinite coupling.

The original condition implies

\[
 \boxed{ B_i\le1,\qquad B_0+\sum_{i=1}^n s_i^2B_i\le1.}
 \tag{SR9}
\]

Here is the compression argument. For \(B_i>0\), take the unit observation vector supported on \(I_i\) with entries

\[
 e^{(i)}_j=\frac{u_jc_{ij}}{\sqrt{B_i}}.
\]

These vectors have disjoint supports. Compress \(M\) to their span. For two different components the unique path gives

\[
 (e^{(i)})^TMe^{(k)}
 =\sqrt{B_iB_k}\,c_{ik}.
 \tag{SR10}
\]

Within a component, the tree path formula gives \(c_{j\ell}\ge c_{ij}c_{i\ell}\). Therefore

\[
 (e^{(i)})^TMe^{(i)}
 =\frac1{B_i}\sum_{j,\ell\in I_i}
   u_j^2u_\ell^2c_{ij}c_{i\ell}c_{j\ell}
 \ge B_i.
 \tag{SR11}
\]

The compressed matrix thus dominates
\(D_{\sqrt B}c_{\mathrm{core}}D_{\sqrt B}\) by a nonnegative diagonal matrix, while the compression is at most \(I\). On the star,

\[
 c_{\mathrm{core}}
 =vv^T+\operatorname{diag}(0,1-s_1^2,\ldots,1-s_n^2),
 \qquad v=(1,s_1,\ldots,s_n)^T.
 \tag{SR12}
\]

Its diagonal and rank-one part prove (SR9). Indices with \(B_i=0\) can be omitted in the compression; their endpoint channel has \(r_i=0\) almost surely and contributes no response.

The original source signal also compresses without loss. For \(j\in T_i\), every path from a core source site to \(j\) passes through \(i\), so

\[
 h_j=h_iG_{ij},\qquad
 \boxed{A=\frac1{C^2}\sum_{i=0}^n B_i h_i^4.}
 \tag{SR13}
\]

This identity keeps the original \(C\), the original source covariances, and all observation strengths.

## 2. A binary endpoint budget with enough integrability

The following tree fact controls each real branch channel. It also explains why a second-moment bound for \(r_i\) alone would not suffice for the reciprocal-density step.

Consider a free zero-field overlap tree with root \(a\) and any finite Gaussian observation. At a posterior field, orient the tree away from \(a\). On an edge with zero-field transmission \(s\), the conditional child mean is

\[
 \tanh(H+Kq_{\mathrm{parent}}),\qquad s=\tanh K,
\]

where \(H\) is the actual cavity field from the child side. Its slope as a function of the parent sign equals

\[
 \frac{\tanh(H+K)-\tanh(H-K)}2
 =\frac{s(1-\tanh^2H)}{1-s^2\tanh^2H}\in[0,s].
 \tag{SR14}
\]

The conditional transition slopes multiply along a tree path. Consequently, for every real posterior field,

\[
 \operatorname{Cov}(q_a,q_j)
 =(1-r_a^2)\theta_j,\qquad
 0\le\theta_j\le c_{aj}.
 \tag{SR15}
\]

This is a normalized, root-specific tree bound, derived from the actual conditional transitions. It is not a general Loewner comparison with the zero-field covariance.

The innovation equation therefore has the form

\[
 dr_a=(1-r_a^2)\sum_j u_j\theta_j\,dW_j,\qquad
 \sum_j u_j^2\theta_j^2\le
 B_a:=\sum_j u_j^2c_{aj}^2.
 \tag{SR16}
\]

In particular \(Er_a(t)^2\le tB_a\). We also need

\[
 g(r)=\frac{r^2}{\sqrt{1-r^2}},\qquad
 \boxed{E g(r_a(t))\le
 x(tB_a)=\frac23(e^{3tB_a/2}-1).}
 \tag{SR17}
\]

To prove it, put \(F(r)=(1-r^2)^{-1/2}\). Direct differentiation gives
\(g''(r)=(2+r^2)(1-r^2)^{-5/2}\). The generator in (SR16), writing
\(a_t=\sum_j u_j^2\theta_j^2\), yields

\[
 \frac12a_t(1-r^2)^2g''(r)
 =a_t\bigl(F(r)+\tfrac12g(r)\bigr)
 \le B_a\bigl(1+\tfrac32g(r)\bigr).
 \tag{SR18}
\]

The last inequality uses \(F(r)=g(r)+\sqrt{1-r^2}\le1+g(r)\).
Apply Itô and Gronwall after stopping inside \((-1,1)\), then remove the stopping by Fatou. This gives (SR17), with no unknown integrability assumption at \(|r|=1\).

For \(0\le s\le1\), convexity in \(s^2\) implies

\[
 F_s(r):=(1-s^2r^2)^{-1/2}
 \le1+s^2(F(r)-1)\le1+s^2g(r),
 \qquad r^2F_s(r)\le g(r).
 \tag{SR19}
\]

For the branch \(i\), define

\[
 W_i=E_{P_i}F_{s_i}(r_i),\qquad
 dP_i^\#=\frac{F_{s_i}(r_i)}{W_i}\,dP_i,\qquad
 \tau_i=E_{P_i^\#}r_i^2.
 \tag{SR20}
\]

These are auxiliary even weights used only to bound an integral under the original output law. Since \(B_i\le1\), convexity of \(x(tB_i)\) in \(B_i\), together with (SR17)–(SR19), proves

\[
 W_i\le\exp(s_i^2B_i x(t)),\qquad
 \tau_i\le B_i x(t),\qquad
 \boxed{\prod_{i=0}^n W_i\le e^{x(t)}.}
 \tag{SR21}
\]

The last estimate uses (SR9). Its constant does not depend on the number of source arms or observations.

## 3. The original even source on the star

For a core edge let \(\eta_i=\sigma_0\sigma_i\) and
\(U_i=q_0q_i=\eta_i\eta_i'\). The \(U_i\)'s are independent under the free core law, with means \(s_i\). Set

\[
 \kappa_i=\frac{\rho_i}{1+\rho_i^2},\qquad
 \xi_i=E[\eta_i\mid U_i]-\rho_i
      =\kappa_i(U_i-s_i),\qquad
 v_i=E\xi_i^2
     =\frac{\rho_i^2(1-\rho_i^2)}{1+\rho_i^2}.
 \tag{SR22}
\]

The original source has

\[
 \begin{aligned}
 h_0&=w_0+\sum_{i=1}^n \rho_iw_i,\\
 h_i&=w_i+\rho_i(h_0-\rho_iw_i),\\
 C&=h_0^2+\sum_{i=1}^n w_i^2(1-\rho_i^2).
 \end{aligned}
 \tag{SR23}
\]

Expanding the original \(X^2\) and conditioning on the core overlap gives the exact quadratic expression

\[
 \boxed{
 C(m(q)-1)=
 2\sum_{i=1}^n b_i\xi_i+
 2\sum_{1\le i<j\le n}w_iw_j\xi_i\xi_j,
 \qquad
 b_i=w_i(h_0-\rho_iw_i).}
 \tag{SR24}
\]

Here \(m(q)=E[X^2/C\mid q]\) depends only on the core overlap even when the full original tree has exterior branches. No exterior source sites are present in (SR1). The exterior observations enter through their real channels, not through a change to (SR24).

Two elementary source estimates will pay the final sums. Put
\(k_i=\rho_i(1-\rho_i^2)\). Then

\[
 b_ik_i
 =w_i\rho_i(h_0-\rho_iw_i)(1-\rho_i^2)
 \le \frac{h_i^2}{4},\qquad w_i\le h_i.
 \tag{SR25}
\]

The first inequality is arithmetic–geometric mean applied to the two nonnegative terms in \(h_i\). The formulas remain valid when a coupling or source coefficient is zero; no division by \(\rho_i\) is used.

## 4. The actual output density and its reciprocal

Let \(P_{\otimes}=\bigotimes_{i=0}^nP_i\). Under this auxiliary product output law the \(r_i\)'s are independent and symmetric. By (SR8) and the free star law, the actual uncut output density relative to \(P_{\otimes}\) is

\[
 \boxed{
 D(r)=\frac12\left[
 (1+r_0)\prod_{i=1}^n(1+s_ir_i)
 +(1-r_0)\prod_{i=1}^n(1-s_ir_i)
 \right].}
 \tag{SR26}
\]

Equivalently \(D\) is the even part, under simultaneous sign reversal of all \(r_i\), of \(\prod_{i=0}^n(1+s_ir_i)\). It is positive at every finite Gaussian time.

Write \(\mathcal E\) for this even-part operation. A direct expectation of (SR24) against the conditional channel likelihood gives

\[
 \begin{aligned}
 N(r)=\frac2C\mathcal E\bigg[
 &\sum_{i=1}^n b_ik_ir_i
       \prod_{j\ne i}(1+s_jr_j)\\
 &+\sum_{1\le i<j\le n}w_iw_jk_ik_jr_ir_j
       \prod_{\ell\ne i,j}(1+s_\ell r_\ell)
 \bigg].
 \end{aligned}
 \tag{SR27}
\]

All products in this display include index \(0\) unless it is explicitly excluded. For example,
\(E[\xi_i(1+r_iq_i)\mid q_0]=k_ir_iq_0\), while the ordinary edge factor is \(1+s_ir_iq_0\). This proves (SR27) without a moment-closure assumption.

The exact posterior and its exact variance are

\[
 m_t-1=\frac{N(r)}{D(r)},\qquad
 \boxed{\operatorname{Var}(m_t)
       =E_{P_{\otimes}}\frac{N(r)^2}{D(r)}.}
 \tag{SR28}
\]

Thus the reciprocal output density has not been dropped. The two positive product terms in (SR26) give the useful lower bound

\[
 D(r)\ge
 \prod_{i=0}^n\sqrt{1-s_i^2r_i^2}.
 \tag{SR29}
\]

Combining (SR20), (SR28) and (SR29) yields

\[
 \operatorname{Var}(m_t)
 \le\left(\prod_iW_i\right)
     E_{\otimes P_i^\#}N(r)^2.
 \tag{SR30}
\]

The weighting is even in every coordinate. It restores orthogonality of distinct multiaffine monomials under a product law while preserving a rigorous upper bound for the original law. No sign is imposed on cross covariances of actual posterior energy predictors.

## 5. The shared-path polynomial estimate

For a multiaffine polynomial under independent symmetric coordinates, its squared norm depends only on the individual second moments. Accordingly replace \(r_i\), for this calculation only, by \(\sqrt{\tau_i}\varepsilon_i\), where the \(\varepsilon_i\)'s are independent fair signs.

Define

\[
 x_i=s_i\sqrt{\tau_i},\qquad
 y_i=b_ik_i\sqrt{\tau_i},\qquad
 z_i=w_ik_i\sqrt{\tau_i}\quad(i\ge1),\qquad
 y_0=z_0=0,
 \tag{SR31}
\]

\[
 \begin{aligned}
 L&=\sum_i y_i\varepsilon_i
          \prod_{j\ne i}(1+x_j\varepsilon_j),\\
 Q&=\sum_{i<j}z_iz_j\varepsilon_i\varepsilon_j
          \prod_{\ell\ne i,j}(1+x_\ell\varepsilon_\ell),\\
 P&=\prod_i(1+x_i^2),\qquad
 X_0=\sum_i x_i^2,\qquad
 Y_0=\sum_i y_i^2,\qquad
 Z_0=\sum_i z_i^2.
 \end{aligned}
 \tag{SR32}
\]

The auxiliary \(X_0,Y_0,Z_0\) in this section are numerical polynomial budgets, not new physical sources or channel outputs.

The following two estimates retain every shared-coordinate term:

\[
 \|\mathcal EL\|_2^2\le2PX_0Y_0,
 \qquad
 \|\mathcal EQ\|_2^2\le
 P\left(\frac12+X_0+\frac{X_0^2}{4}\right)Z_0^2.
 \tag{SR33}
\]

For the first estimate, the coefficient of \(\varepsilon_S\), for an even set \(S\), is
\(\sum_{i\in S}y_i\prod_{j\in S\setminus\{i\}}x_j\).
In its square, the equal-\(i\) contributions require an odd nonempty set of other indices. They sum to at most \(PX_0Y_0\). The unequal-\(i\) contributions sum to at most
\(P(\sum_i x_iy_i)^2\le PX_0Y_0\).

For completeness, the second bound can be obtained before projecting to even parity. Put

\[
 d_i=\frac{z_i^2}{1+x_i^2},\qquad
 a_i=\frac{x_iz_i}{1+x_i^2}.
\]

Expanding the products for two unordered pairs gives the exact identity

\[
 \frac{\|Q\|_2^2}{P}
 =\sum_{i<j}d_id_j
 +\sum_i d_i
       \sum_{\substack{j\ne k\\j,k\ne i}}a_ja_k
 +6\sum_{i<j<k<\ell}a_ia_ja_ka_\ell.
 \tag{SR34}
\]

These are respectively coincident pairs, pairs sharing one index, and disjoint pairs. Since \(\sum d_i\le Z_0\) and
\(\sum a_i\le\sqrt{X_0Z_0}\), the three contributions are at most
\(\tfrac12Z_0^2\), \(X_0Z_0^2\), and
\(\tfrac14X_0^2Z_0^2\). Orthogonal parity projection cannot increase the norm. This proves (SR33); no independence between actual path predictors was used.

Set

\[
 H_0=\sum_{i=0}^n\tau_i h_i^4.
\]

The source estimates (SR25) imply

\[
 Y_0\le H_0/16,\qquad Z_0^2\le X_0H_0.
 \tag{SR35}
\]

Indeed
\(z_i^2=w_i^2\rho_i^2(1-\rho_i^2)^2\tau_i
\le h_i^2s_i\tau_i\), and then Cauchy–Schwarz proves the second inequality. The center term is harmless since \(z_0=0\).

From (SR9), (SR13) and (SR21),

\[
 X_0\le x(t),\qquad
 H_0\le x(t)C^2A,\qquad
 P\le e^{X_0}\le e^{x(t)}.
 \tag{SR36}
\]

Apply the triangle inequality only once, between the complete \(L\) and \(Q\) polynomials, after the shared-coordinate terms in each have already been summed. Equations (SR30)–(SR36) give

\[
 \begin{aligned}
 \operatorname{Var}(m_t)
 &\le \frac4{C^2}
    \left(\prod_iW_i\right)P X_0H_0
    \left[
       \frac1{2\sqrt2}
       +\sqrt{\frac12+X_0+\frac{X_0^2}{4}}
    \right]^2\\
 &\le
 4e^{2x(t)}x(t)^2
 \left[
       \frac1{2\sqrt2}
       +\sqrt{\frac12+x(t)+\frac{x(t)^2}{4}}
 \right]^2 A.
 \end{aligned}
 \tag{SR37}
\]

This is the first all-strength expression in (SR5). Its constants are independent of the number and sizes of branches, and its source dependence is exactly \(A\).

## 6. The inexpensive large-strength bound

There is a simpler bound if one is willing to reveal the center overlap \(q_0\) in addition to the actual outputs. Conditional expectation contraction gives an upper bound for the original response:

\[
 \operatorname{Var}(m_t)
 \le
 \operatorname{Var}\big(E[m\mid Y,q_0]\big).
 \tag{SR38}
\]

This extra reveal is used only on the upper-bound side; it is not identified with the original experiment. Conditional on \(q_0\), the component outputs are independent and the centered edge predictors

\[
 \widehat\xi_i=E[\xi_i\mid Y_i,q_0]
\]

are independent and centered. Their variances \(d_i(t)\) do not depend on the sign of \(q_0\), by channel symmetry.

Here is the required binary-channel estimate with its exact normalization. For a symmetric binary channel with fair-input posterior mean \(r\), write
\(\eta=E_{\mathrm{fair}}r^2\). If the input sign has prior mean \(s\), the output density relative to the fair-output law is \(1+sr\), and

\[
 \frac{\operatorname{Var}(E[Q\mid Y])}
      {\operatorname{Var}(Q)}
 =(1-s^2)E_{\mathrm{fair}}\frac{r^2}{1+sr}
 =(1-s^2)E_{\mathrm{fair}}\frac{r^2}{1-s^2r^2}
 \le\eta.
 \tag{SR39}
\]

The second equality uses symmetry under the fair-output law. The reciprocal factor is retained in the first two expressions.

Apply this to \(U_i=q_0q_i\), whose mean conditional on \(q_0\) is \(s_i\). Together with (SR22) and \(E_{P_i}r_i^2\le tB_i\), it gives

\[
 d_i(t)\le v_i\eta_i,\qquad
 \eta_i:=E_{P_i}r_i^2\le \min\{tB_i,1\}.
 \tag{SR40}
\]

Conditional independence and centering now make the linear and quadratic terms in (SR24) orthogonal in the augmented experiment. Thus

\[
 \operatorname{Var}\big(E[m\mid Y,q_0]\big)
 =\frac4{C^2}\left[
     \sum_i b_i^2d_i+
     \sum_{i<j}w_i^2w_j^2d_id_j
   \right].
 \tag{SR41}
\]

For the linear part,

\[
 b_i^2v_i
 =[w_i\rho_i(h_0-\rho_iw_i)]^2
       \frac{1-\rho_i^2}{1+\rho_i^2}
 \le h_i^4/16.
 \tag{SR42}
\]

For the quadratic part, \(v_i\le s_i\), \(w_i\le h_i\), and (SR9) give

\[
 \begin{aligned}
 \left(\sum_iw_i^2d_i\right)^2
 &\le\left(\sum_i h_i^2s_i\eta_i\right)^2\\
 &\le\left(\sum_i h_i^4\eta_i\right)
        \left(\sum_i s_i^2\eta_i\right)
 \le t^2C^2A.
 \end{aligned}
 \tag{SR43}
\]

Consequently (SR38)–(SR43) prove

\[
 \boxed{\operatorname{Var}(m_t)\le
       \left(\frac t4+2t^2\right)A
       \quad\text{for every }t\ge0.}
 \tag{SR44}
\]

Revealing the center loses the even cancellation at very small strength, which is why this argument alone has an \(O(t)\) term. It is sufficient on the rest of the strength axis.

## 7. A uniform constant on the whole axis

For \(0<t\le1/16\), the elementary inequality \(e^z\le(1-z)^{-1}\), \(0\le z<1\), gives

\[
 \frac{x(t)}t\le\frac{32}{29},\qquad
 x(t)\le\frac2{29},\qquad
 e^{2x(t)}\le\frac{29}{25}.
 \tag{SR45}
\]

At \(0\le x\le2/29\),
\(\tfrac12+x+x^2/4\le3/5\). Therefore

\[
 \left[\frac1{2\sqrt2}+
       \sqrt{\frac12+x+\frac{x^2}{4}}\right]^2
 \le\frac{29}{40}+\sqrt{\frac3{10}}
 \le\frac{53}{40}<\frac43.
 \tag{SR46}
\]

Substitution into (SR37) yields the exact numerical estimate

\[
 \frac{\operatorname{Var}(m_t)}{t^2A}
 \le 4\frac{29}{25}\left(\frac{32}{29}\right)^2\frac43
 =\frac{16384}{2175}<8,
 \qquad 0<t\le1/16,
 \tag{SR47}
\]

whenever \(A>0\). The same undivided inequality covers \(A=0\).

For \(t\ge1/16\), (SR44) gives

\[
 \frac t4+2t^2\le6t^2.
 \tag{SR48}
\]

At \(t=0\) the even response is identically one. This proves (SR4) on the complete strength axis.

## 8. Exact source decorations and component sums

The same theorem applies to a larger actual finite Ising class by the already known one-terminal transfer.

Suppose the original graph has a retained tree \(T\), every removed connected component attaches to at most one vertex of \(T\), and observations lie on \(T\). Removed components may have cycles and may carry arbitrarily many positive source weights. Their exact conditional source means are nonnegative multiples of their sole terminal spin, and their conditional source variances are constant. Their partition factors leave the retained zero-field pair tree unchanged.

If the exact projected source
\(P=E[X\mid\sigma_T]\) is supported on a star in \(T\), put
\(C_*=EP^2\), \(\alpha=C_*/C\). The actual common-law identities are

\[
 m_t-1=\alpha(m_{*,t}-1),\qquad
 A=\alpha^2A_*,\qquad M=M_*.
 \tag{SR49}
\]

Applying (SR4) to \(P\) proves the same \(8t^2A\) bound for the original source, with no \(\alpha\) loss. If \(C_*=0\), the response is constant and \(A=0\). This extension reuses the earlier exact one-terminal reduction; it is the new star budget that enlarges the retained-source class.

An unobserved, source-free corridor can be integrated into an effective core edge when no observation or unprojected source in its interior is discarded. Its original transmission is the product along the corridor. This allows a star with longer arms under that stated restriction. An observed interior vertex cannot be suppressed by this reduction.

Independent forest components satisfying the hypothesis also add without changing the constant. Conditional simultaneous spin flip of the two original replicas within a component kills cross-component source products in the even response. The component output laws are independent; their even variances and their \(A\) contributions add with the same squared variance weights.

For the free state on a locally finite tree, fixed star-supported source and fixed finite observation versions follow by the finite connecting hull, or by free exhaustion. This refers to the specified free tree state. It is not a passage to the critical cubic lattice.

## 9. What was paid, and what is still missing

The shared-path issue is genuine even in this subclass. There are \(n(n-1)/2\) source-pair paths through the center, and they use the same root information. Equation (SR34) explicitly retains the contributions of coincident pairs, pairs with a shared leaf, and disjoint pairs. The argument never replaces the actual posterior Gram matrix by a diagonal matrix.

The output-density issue is paid at (SR28)–(SR30). Under the independent auxiliary component law, the true variance is \(E(N^2/D)\), not \(E(N^2)\). The integrability bound (SR17) controls the even product weight that bounds \(1/D\). A plain \(Er_i^2\le tB_i\) estimate would not by itself control that singular weight uniformly as a core transmission approaches one.

The exterior observation branches are also paid rather than discarded. Their exact channels obey the normalized tree influence equation (SR16), and compression of the original \(M\) supplies the dimension-free aggregate budget (SR9). The signal identity (SR13) is why the final result contains the original \(A\).

Several plausible shorter arguments remain insufficient:

* The tree posterior covariance operator bound from DSS and Perron comparison alone only gives a general \(O(t)\) reconstruction estimate. It does not identify the source factor \(A\) or the even cancellation.
* Adding separate one-edge response inequalities would leave the actual shared-observation cross terms unpaid. The earlier five-spin counterexample already prevents treating their Gram entries as universally nonnegative.
* Revealing the center from the outset gives the valid bound (SR44), but its \(tA/4\) term cannot prove a uniform quadratic weak-strength estimate. The reciprocal-density calculation is needed before using this augmentation at larger strength.
* In a general tree source, the exact even source contains products along paths with several distinct branching levels. The single common-sign representation (SR26) and the quadratic source polynomial (SR24) no longer describe all of it. Repeating the product-weight argument at successive branching levels would introduce extra factors; no volume-independent summation of those factors has been proved here.

Thus the new theorem is an unrestricted-size star-source result, with arbitrary observation branches. It is not a theorem for every source on an arbitrary tree. The existing forest inequality \(\delta_X\ge A/2\) remains broader as a statement about the physical fourth deficit.

For the critical cubic model, the retained marginal generally has higher interactions, and the retained predictor may be nonlinear. The overlap pair-tree representation, the star polynomial and the normalized path influence formula do not apply there. The discarded-response budget in [retained-response-02.md](retained-response-02.md) is unaffected. A general retained predictor estimate with the original \(A\), a positive macroscopic \(A\) floor, the specified pure-power normalization and the full conformal limit remain unproved.

## Source and development record

* [Frozen Phase 1 unit 3.3.4, tree-allocation-linear-budget-batch24.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/tree-allocation-linear-budget-batch24.md) was read in full for this continuation. It proves the original-law trace-free forest budget \(A\le L_{\mathrm{orig}}\le2\delta\), including \(\delta C^2=\mathcal S+\mathcal Q\), the exact covariance-energy excess \(\mathcal R\le\mathcal Q\), and fixed-source forest limits. Those results are used to delimit novelty, not rederived or independently audited.
* [Frozen Phase 1 unit 3.3.6, gaussian-allocation-observation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), GA1–GA20 and GA27–GA29, supplies the unchanged original Gaussian experiment, innovation calculus, even-kernel interface and original signal. It was read for that interface; no separate review cycle was performed.
* [retained-response-03.md](retained-response-03.md) supplies the preceding single-edge response result and its exact observation-law formulation. Its DSS and tree-overlap inputs are prior; the present normalized root-to-vertex bound is explicitly derived in (SR14)–(SR16).
* [Frozen Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md, §3](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md) already proves the full signed field-envelope Loewner theorem. Its provenance is recorded in [provenance-01.md](provenance-01.md); no novelty for that theorem or for DSS is claimed here.
* The exact one-terminal transfer reused in §8 is recorded in the preceding local note and in [frozen Phase 1 unit 3.3.6, batch13-two-terminal-source.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-two-terminal-source.md).

The new branch-channel compression, reciprocal-density estimate, polynomial shared-coordinate budget, and all-strength combination are derived above. All frozen Phase 1 references are at ad44e35149b82033b1705c47aabe30227b469c73. Other research units were not edited.
