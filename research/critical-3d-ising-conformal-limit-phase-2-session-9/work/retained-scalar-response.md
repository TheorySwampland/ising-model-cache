# Retained scalar response: an explicit field redefinition and a paid derivative remainder

Date: 2026-10-28 (America/Los_Angeles). Session 9, second exploratory batch. Baseline: `56d8b6748f6528c962bb6f63b45124b61c485f04`.

The complete local [ENTRY.md](https://github.com/TheorySwampland/ising-model-cache/blob/56d8b6748f6528c962bb6f63b45124b61c485f04/research/critical-3d-ising-conformal-limit-phase-2-session-9/ENTRY.md) was reread for this continuation. This note extends the first-batch scalar Hessian calculation. It is an author derivation, not an independent review of that batch.

**Third-batch continuation.** [Matched scalar response](matched-scalar-response.md) applies the inherited fixed-local-odd projection theorem to $B$ and $qH$: their normalized smooth fields match fixed multiples of the original spin field in every finite $L^p$, under the stated M0 premise and unconditionally at actual variance normalization. The matching is qualitative; the explicit response remainder below retains its separate $O(R^{-1})$ rate. [Analytic scalar response](analytic-scalar-response.md) extends that quantitative response identity to entire sources and every fixed polynomial. [Contact representatives](contact-representatives.md) gives a radius-two representative for $B$. The even core remains uncontrolled. Statements below about unidentified odd matching describe the second-batch boundary, now advanced by these notes.

## Status and strongest result

The local scalar anisotropy contact has a response decomposition into an explicit even scalar core and an explicit odd local field-redefinition insertion. All remaining contact and profile errors tend to zero at the target powers. Under one stated positive-bump second-moment bound, the odd insertion is uniformly bounded in $L^2$, and a lattice-difference part of it is paid with an additional $a^2$ factor.

More concretely, for $P_w=\sum_x w(ax)P_x$, a fixed bounded smooth cylinder $F(\Phi_a(f_1),\ldots,\Phi_a(f_n))$, and the local fields $D_x$ and $B_x$ defined below,

$$
\operatorname{Cov}(P_w,F)
=\operatorname{Cov}(D_w,F)
+\sum_{r=1}^n E\!\left[
\partial_rF\,\Psi_a(B,wf_r)\right]
+O\!\left(a\sqrt M+b_a^2a^{-3}\right).
\tag{RS1}
$$

Here $\Psi_a(B,h)=b_a\sum_xh(ax)B_x$. The $M$ is the actual positive-bump bound specified in Section 4, not an assumed field limit or an operator-matching hypothesis. The scalar core $\operatorname{Cov}(D_w,F)$ is not estimated by (RS1).

At variance normalization $b_R=\operatorname{Var}(\sum_x\sigma_x\rho(x/R))^{-1/2}$, the error is **unconditionally $O(R^{-1})$ on every sufficiently large real scale $R$ in the original critical free Ising state**. This follows from the classical critical lower two-point bound and the exact normalization, not from a guessed critical exponent. The field-redefinition insertion is uniformly bounded, but has not been identified with the original spin field or a thermal response.

The one-site conditional-score method, odd-local-observable pairing bounds, and the distinction between a retained scalar predictor and operator matching are inherited methods. Relevant previous work is [metric-field-response.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/metric-field-response.md), especially MF9 and MF13--MF25, and [metric-predictor-response.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/metric-predictor-response.md), especially its true marginal/conditional-field distinction. They do not supply the specific $P$-core and field $B$ derived here.

## 1. Model, operators, and the exact three-part expansion

All expectations are in the original zero-field nearest-neighbor infinite-volume free state at $\beta=\beta_c$. The algebra first holds in finite free boxes containing the required stars and then passes to this state. It never changes the Gibbs law.

Choose an orthonormal basis $q^1,q^2$ of the traceless diagonal vectors in $\mathbb R^3$ and define the symmetric lattice operators

$$
(L_\alpha f)(x)=\frac12\sum_{i=1}^3q_i^\alpha
[f(x+e_i)+f(x-e_i)].
\tag{RS2}
$$

Their kernels have zero total mass and zero first moment. The scalar contact is

$$
P_x=\sum_{\alpha=1}^2(L_\alpha\sigma(x))^2.
\tag{RS3}
$$

This is the same $P_x$ as the first-batch note because the center spin in its directional bonds squares to one.

At every site set

$$
m_x=\tanh\Big(\beta\sum_{y\sim x}\sigma_y\Big),\quad
q_x=1-m_x^2,\quad \xi_x=\sigma_x-m_x.
\tag{RS4}
$$

The symbol $q_x$ denotes a conditional variance and is distinct from the fixed vectors $q^\alpha$. All these quantities refer to the original nearest-neighbor specification. In particular $q_x\ge\operatorname{sech}^2(6\beta)$.

Let $w_x$ be any finite coefficient array. Define

$$
D_x=\sum_\alpha(L_\alpha m(x))^2+
\frac16\sum_{u\sim x}q_u,\qquad D_w=\sum_xw_xD_x,
\tag{RS5}
$$

$$
d_w(u)=\frac13\sum_{x\sim u}w_x,
\quad
\ell_u(w)=2\sum_\alpha[L_\alpha(w L_\alpha m)](u)-d_w(u)m_u,
\tag{RS6}
$$

$$
I_w=\sum_u\ell_u(w)\xi_u.
\tag{RS7}
$$

The coefficient $\ell_u(w)$ depends only on spins of the parity opposite to $u$, so it is independent of $\sigma_u$ in the one-site conditional identity.

For each star $x$, its six neighbors are of one parity. The quadratic remainder is

$$
N_w=\sum_xw_x\sum_{\substack{u<v\\u,v\sim x}}
2\sum_\alpha l^\alpha_{xu}l^\alpha_{xv}\,\xi_u\xi_v,
\qquad l^\alpha_{x,x\pm e_i}=q_i^\alpha/2.
\tag{RS8}
$$

Repeated unordered pairs in (RS8) may be combined. Its total absolute coefficient mass is at most $3\sum_x|w_x|$, from the explicit opposite-pair coefficients $1/3$ and diagonal-pair coefficients $-1/6$ at each star.

**Exact identity.** On every configuration,

$$
\boxed{P_w=D_w+I_w+N_w.}
\tag{RS9}
$$

To check it, expand $\sigma_u=m_u+\xi_u$ in each square in (RS3), and use the exact Boolean relation

$$
\xi_u^2=q_u-2m_u\xi_u.
$$

The diagonal coefficient satisfies $\sum_\alpha(l_{xu}^\alpha)^2=1/6$. The constant part is (RS5); the linear coefficient is

$$
2\sum_{x,\alpha}w_xl^\alpha_{xu}(L_\alpha m)(x)
-\frac13m_u\sum_{x\sim u}w_x,
$$

which equals (RS6) by symmetry of $L_\alpha$. The off-diagonal part is (RS8).

For each fixed star, $D_x$ is its conditional expectation after its six neighbors are integrated with the opposite parity retained. Thus $ED_x=EP_x$. Also $EI_w=EN_w=0$. No mutual orthogonality of the full-lattice $I_w,N_w$ is asserted: combining the two parity expansions need not preserve their separate conditional orthogonality.

### Relation to the averaged-parity convention

If $\mathcal E$ and $\mathcal O$ denote the two full parity records, then exactly

$$
C_{P,w}:=\frac12\{E[P_w\mid\mathcal E]+E[P_w\mid\mathcal O]\}
=\frac12(P_w+D_w).
\tag{RS10}
$$

Therefore the response form using the averaged core has **one half** of the field-redefinition term in (RS1):

$$
\operatorname{Cov}(P_w,F)
=\operatorname{Cov}(C_{P,w},F)
+\frac12\sum_rE[\partial_rF\,\Psi_a(B,wf_r)]
+O(a\sqrt M+b_a^2a^{-3}).
\tag{RS11}
$$

The fully local core $D_w$ in (RS1) removes $P_w$ from the right-hand side. The averaged convention (RS11) is convenient when combining other coupling responses; its half factor must be retained.

## 2. Exact contacts against smooth cylinders

Let

$$
\Phi_a(f)=b_a\sum_x\sigma_x f(ax),\qquad
X_a=(\Phi_a(f_1),\ldots,\Phi_a(f_n)),
$$

with fixed Schwartz functions $f_r$. Let $F\in C_b^2(\mathbb R^n)$; complex-valued characteristic cylinders are included componentwise. The weight is $w_x=w(ax)$ for fixed real $w\in C_c^\infty(\mathbb R^3)$.

The one-site Boolean derivative identity is

$$
E[\xi_u G]=E[q_u\partial_u^BG].
\tag{RS12}
$$

Since $\ell_u(w)$ is independent of $\sigma_u$, Taylor's formula at the actual field vector gives

$$
E[I_w F(X_a)]
=\sum_{r=1}^nE\!\left[
\partial_rF(X_a)Y_{a,r}(w)\right]
+O(b_a^2a^{-3}),
\tag{RS13}
$$

where

$$
Y_{a,r}(w)=b_a\sum_u f_r(au)q_u\ell_u(w).
\tag{RS14}
$$

Indeed, for the spin increment vector $v_u=b_a(f_1(au),\ldots,f_n(au))$,

$$
\left|\partial_u^BF(X_a)-v_u\cdot\nabla F(X_a)\right|
\le\|D^2F\|_\infty|v_u|^2.
$$

Summing the bounded local coefficients over their $O(a^{-3})$ support pays the displayed error. This includes every collision with a source; no disjoint-support assumption is made.

Distinct neighbors of one star are nonadjacent. Conditioning on all other spins gives

$$
E[\xi_u\xi_vG]=E[q_uq_v\partial_u^B\partial_v^BG].
\tag{RS15}
$$

The mixed Boolean derivative of $F(X_a)$ is bounded by $\|D^2F\|_\infty|v_u||v_v|$. Consequently

$$
\boxed{|E[N_wF(X_a)]|\le C_{w,\mathbf f,F}b_a^2a^{-3}.}
\tag{RS16}
$$

Equations (RS9), (RS13), and (RS16) are exact/model-local statements with paid Taylor errors. They require no magnetic moment hypothesis.

## 3. The actual odd field left by the linear innovation

For a constant formal profile $w=1$, (RS6) becomes

$$
\ell_u(1)=2\left[\sum_\alpha L_\alpha^2-I\right]m(u).
$$

Define the bounded, finite-range, spin-odd cubic scalar

$$
\boxed{A_u=2q_u\left[\sum_\alpha L_\alpha^2-I\right]m(u).}
\tag{RS17}
$$

For a smooth profile, $q_u\ell_u(w)-w(au)A_u$ is a finite sum of fixed local odd functions with coefficients $O(a)$. This follows by writing every occurrence of $w(a(u+\delta))$ as $w(au)$ plus its difference; the offsets $\delta$ belong to a fixed finite set. Hence the deterministic bound is

$$
\|Y_{a,r}(w)-\Psi_a(A,wf_r)\|_\infty
\le C|b_a|a^{-2}.
\tag{RS18}
$$

At the target powers this already tends to zero as $a^{1-\Delta}$. A sharper $L^2$ version under a stated M0 premise is proved in the next section.

It is invalid to call the $\sum_\alpha L_\alpha^2$ term a harmless fourth derivative without addressing its microscopic multiplier $q_u$. The exact useful decomposition is instead

$$
A=B+2\sum_\alpha L_\alpha J_\alpha,
\qquad J_\alpha=q L_\alpha m,
\tag{RS19}
$$

$$
\boxed{B=-2qm-2\sum_\alpha[L_\alpha,q]L_\alpha m,}
\tag{RS20}
$$

with multiplication by $q$ understood as an operator. In particular

$$
([L_\alpha,q]h)(u)
=\sum_\delta l_\delta^\alpha(q_{u+\delta}-q_u)h_{u+\delta}.
$$

The fields $J_\alpha$ and $B$ are fixed bounded local odd functions of the original spins. They need not be measurable with respect to one fixed parity record separately; the response decomposition no longer requires that after (RS13). The sum in $B$ is a cubic scalar. Its support lies within a fixed radius three of its anchor.

For a smooth compact $g$, exact summation by parts gives

$$
\Psi_a(A-B,g)
=2b_a\sum_{x,\alpha}(L_\alpha g_a)(x)J_\alpha(x),
\quad g_a(x)=g(ax).
\tag{RS21}
$$

Since $L_\alpha$ kills constants and linear functions, $L_\alpha g_a=O(a^2)$ on a fixed compact set. Thus the unconditional deterministic cost in (RS21) is $O(|b_a|a^{-1})$. Together with (RS18) and (RS16), the full response identity (RS1), with the weaker error

$$
O(|b_a|a^{-2}+b_a^2a^{-3}),
\tag{RS22}
$$

already holds without M0. For $b_a=ca^{3-\Delta}$, $1/2<\Delta<1$, this error vanishes.

The surviving field $B$ is not a pure lattice difference. On the all-plus configuration $m=\tanh(6\beta)$ and $q=\operatorname{sech}^2(6\beta)$ are constant, so its commutators vanish and

$$
B=-2\tanh(6\beta)\operatorname{sech}^2(6\beta)\ne0.
\tag{RS23}
$$

Every finite translation-covariant sum of lattice differences vanishes on this configuration. This elementary observation rules out deleting $B$ by that algebraic argument. It is not a positive macroscopic amplitude statement.

## 4. A stated M0 premise and its local-odd consequence

Fix **one** nonzero nonnegative function $\rho\in C_c^\infty(\mathbb R^3)$. It is chosen independently of all later compact profiles and cylinder tests. On a specified mesh set $\mathcal A$, with the same normalization $b_a$ throughout, assume only

$$
\boxed{M:=\sup_{a\in\mathcal A,\ a\le a_0}
E\left[\left(b_a\sum_x\rho(ax)\sigma_x\right)^2\right]<\infty.}
\tag{M0}
$$

The mesh set can be the full interval of sufficiently small positive real $a$ or a specified subset. No extrapolation to unobserved meshes, field convergence, pure power, or lower amplitude is part of this premise. The following elementary extension shows that $\rho$ and $b_a$ need not be reselected when the profiles or tests change.

### One fixed bump controls every fixed compact region

Choose $z_0\in\mathbb R^3$, $r>0$, and $c_\rho>0$ such that

$$
\rho(z)\ge c_\rho\quad\text{on }z_0+[-2r,2r]^3.
$$

Such a cube exists by nonnegativity, continuity, and nonvanishing of $\rho$. For sufficiently small original mesh values $a\in\mathcal A$, let

$$
N_a=\lfloor r/a\rfloor,\qquad
I_a=[-N_a,N_a]^3\cap\mathbb Z^3,
$$

and choose an integer vector $v_a$ with $|av_a-z_0|_\infty\le a/2$. Then $a(v_a+I_a)$ lies in the displayed positivity cube. Translation invariance and $G\ge0$ imply

$$
\begin{aligned}
E\left[\left(b_a\sum_{x\in I_a}\sigma_x\right)^2\right]
&=E\left[\left(b_a\sum_{x\in v_a+I_a}\sigma_x\right)^2\right]\\
&\le c_\rho^{-2}
E\left[\left(b_a\sum_x\rho(ax)\sigma_x\right)^2\right]
\le c_\rho^{-2}M.
\end{aligned}
\tag{M0a}
$$

Every integer translate of $I_a$ has the same second moment. Given any fixed compact set $K\subset\mathbb R^3$, its sampled sites $K/a\cap\mathbb Z^3$ can be covered by at most $n_{K,\rho}$ integer translates of $I_a$, where $n_{K,\rho}$ does not depend on sufficiently small $a$: the boxes have physical side bounded below by a positive multiple of $r$. Positivity of $G$ followed by the $L^2$ triangle inequality now gives

$$
\left\|b_a\sum_{x\in K/a}\sigma_x\right\|_2
\le n_{K,\rho}c_\rho^{-1}\sqrt M.
\tag{M0b}
$$

The same argument, first taking absolute values of coefficients inside the nonnegative covariance sum, gives

$$
\left\|b_a\sum_x t_{a,x}\sigma_x\right\|_2
\le C_{K,\rho}\epsilon_a\sqrt M
\quad\text{if }\operatorname{supp}t_a\subset K/a,
\quad |t_{a,x}|\le\epsilon_a.
\tag{M0c}
$$

Only exact lattice translations at the **same** mesh value were used. Neither $b_a$ nor the mesh argument was rescaled. The sufficiently-small-mesh threshold may depend on $\rho$, and the constants may depend on $K,\rho$; no uniformity over growing compact regions is claimed. Fixed bounded lattice offsets are accommodated by a fixed enlargement of $K$. Thus one original M0 bound controls every fixed compact test region without changing the normalization.

### Local odd observables at that same normalization

**Local-odd transfer lemma.** If $O_x$ is the translate of any fixed bounded local spin-odd observable, and real coefficients $t_{a,x}$ are supported in $K/a$ and bounded by $\epsilon_a$, then

$$
\left\|b_a\sum_x t_{a,x}O_x\right\|_2
\le C_{O,K,\rho}\epsilon_a\sqrt M.
\tag{RS24}
$$

It holds also for finite sums of such observables with different coefficient arrays, and for either parity restriction.

**Proof and inherited input.** Expand $O$ in its finite odd Walsh basis. For two odd monomials, the zero-field ferromagnetic Ising pairing upper bound implies

$$
|E[O_xO_y]|\le C_O\sum_{d\in\mathcal D}G(y-x+d),
\quad G(z)=E[\sigma_0\sigma_z],
\tag{RS25}
$$

where $\mathcal D$ is a fixed finite offset set. Every pairing of the two odd label groups must have at least one cross-group pair; all other two-point factors are at most one. Repeated or overlapping physical sites are kept as repeated labels, so this reasoning also covers collisions. Absolute Walsh coefficients and the finite number of pairings enter $C_O$.

The finite Ising pairing inequality and this local-odd method are inherited inputs, documented in the 3.3.10 [moment-transfer.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/moment-transfer.md), Section 3, and [metric-field-response.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/metric-field-response.md), MF8--MF9. The novelty here is their use at the original M0 normalization for the explicit scalar response field, not the pairing inequality itself.

Multiply (RS25) by the absolute coefficient arrays and reindex each bounded offset. Both resulting arrays are supported in a fixed enlargement of $K/a$ and remain bounded by $\epsilon_a$. Since $G\ge0$, each cross sum is bounded by the covariance sum of the common enclosing compact region. Equations (M0a)--(M0c) bound that sum by $C_{K,\rho}M$ at the unchanged normalization $b_a$. This proves (RS24), with constants also depending on the fixed local observable and its offsets. No pointwise power for $G$ is needed. $\square$.

Applying (RS24) to the finite odd local functions in (RS18) gives

$$
\|Y_{a,r}(w)-\Psi_a(A,wf_r)\|_2\le Ca\sqrt M.
\tag{RS26}
$$

Applying it to (RS21) gives

$$
\|\Psi_a(A-B,wf_r)\|_2\le Ca^2\sqrt M,
\qquad
\|\Psi_a(B,wf_r)\|_2\le C\sqrt M.
\tag{RS27}
$$

The bounded first derivatives of $F$ allow these $L^2$ estimates to be inserted in (RS13). This proves (RS1) and (RS11). It also proves a uniform bound on the entire difference between the full scalar response and its explicit core:

$$
|\operatorname{Cov}(P_w,F)-\operatorname{Cov}(D_w,F)|
\le C\sqrt M+O(b_a^2a^{-3}).
\tag{RS28}
$$

No estimate on $\operatorname{Cov}(D_w,F)$ follows from (RS28). The local scalar core is even, so the odd-group crossing argument cannot simply be reused for it.

## 5. Actual variance normalization: an unconditional all-scale corollary

Keep the **same fixed nonzero nonnegative bump** $\rho$ from Section 4. For every sufficiently large real $R\ge R_0(\rho)$, define

$$
V_R=E\left[\left(\sum_x\rho(x/R)\sigma_x\right)^2\right],
\quad b_R=V_R^{-1/2},\quad a=R^{-1}.
\tag{RS29}
$$

The positivity cube ensures $V_R>0$ on all these scales. The M0 second moment is exactly one at each such scale, and the translated-cube extension applies to every fixed compact profile at this single normalization. The preceding proof therefore gives the error

$$
O(R^{-1}+R^3/V_R).
\tag{RS30}
$$

Even without a rate, the explicit sufficient condition $V_R/R^3\longrightarrow\infty$ makes this error vanish. The positivity cube and nonnegative correlations give $V_R\ge c_\rho R^3\chi_{c_\rho R}$ by displacement multiplicity, where $\chi_s=\sum_{|z|_\infty\le s}G(z)$. Thus divergence of the finite susceptibility is one sufficient input.

For the exact critical model a stronger public bound is available. The classical lower two-point estimate reproduced as Eq. (1.7) of Duminil-Copin--Panis is $G(z)\ge c(1+|z|_\infty)^{-2}$ in dimension three; their Eq. (1.6) records the upper bound $G(z)\le C(1+|z|_\infty)^{-1}$. Their model and infinite free-volume prescription are specified in (1.1)--(1.3). The relevant source was directly read in this continuation:

[Duminil-Copin and Panis, arXiv:2404.05700v2, (1.1)--(1.7)](https://arxiv.org/html/2404.05700v2#S1.E7).

Retaining two fixed positive subcubes of the bump, containing order $R^3$ sites each and separated by distances at most a constant times $R$, gives

$$
V_R\ge c_\rho R^4.
\tag{RS31}
$$

The stated upper bound similarly gives $V_R\le C_\rho R^5$, though it is not needed for the response error. These counting bounds hold for all sufficiently large real $R$, using integer floors only in the counts.

Combining (RS30)--(RS31) proves

$$
\boxed{\begin{aligned}
\operatorname{Cov}(P_{w,R},F(X_R))
={}&\operatorname{Cov}(D_{w,R},F(X_R))\\
&+\sum_rE[\partial_rF(X_R)\,
b_R\sum_u(wf_r)(u/R)B_u]+O(R^{-1}).
\end{aligned}}
\tag{RS32}
$$

The displayed odd fields have uniformly bounded $L^2$ norms. The averaged-core version has the half factor in (RS11). Changing the fixed compact profile $w$ or the finite list of cylinder tests changes only the constants: the original bump $\rho$ and the same sequence $b_R$ remain in force. This is an unconditional statement about the prescribed original critical model at the explicitly running variance normalization. It does not supply a fixed power normalization, a limiting exponent, a field limit, or thermal matching.

## 6. What remains, and why this is a useful retained interface

The first batch removed a positive quadratic conditional noise but left its linear innovation unestimated. This note identifies that innovation, pays its full collision terms, and reduces it to the local field $B$. It also pays the actual lattice-difference term in (RS19), retaining its commutator rather than replacing a microscopic coefficient by a smooth one.

The new scalar-response interface has two unresolved parts:

* The even core $D_x=\sum_\alpha(L_\alpha m)^2+\frac16\sum_{u\sim x}q_u$ is explicit, but its source response remains to be estimated or compared with an appropriate scalar coupling direction.
* The odd field $B$ has a controlled magnetic-normalized second moment. There is no proof that it tends to a fixed multiple of the original spin field, a descendant, or zero. Its support is larger than the one-star four-dimensional cubic odd basis of the inherited MF18, so that basis cannot be silently declared complete for this field.

The insertion $\sum_rE[\partial_rF\,\Psi_a(B,wf_r)]$ is called a field-redefinition response only in its exact finite-cylinder derivative sense. It is not a claim of an invertible continuum change of variables or a redundant RG eigenoperator. A thermal interpretation requires an additional comparison, with its coefficients and remainder controlled in the same response topology.

The result does not estimate a changed Gibbs law at finite source, does not differentiate an already taken limit, and does not establish a Ward identity. Its actual-model content is the explicit decomposition (RS9), the paid response formula (RS32), and the exact boundary between the controlled odd insertion and the still unknown even scalar core.

## Sources and inherited-method boundary

* First-batch session 9 [work/quadratic-anisotropy-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/56d8b6748f6528c962bb6f63b45124b61c485f04/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/quadratic-anisotropy-response.md), Sections 1 and 7: actual scalar Hessian and one-parity quadratic innovation. This continuation derives the linear component and does not rerun the first-batch validation.
* `ising-model@ad44e35149b82033b1705c47aabe30227b469c73`, 3.3.10 [work/metric-field-response.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/metric-field-response.md): original conditional response, local odd pairing bounds, nonlinear retained scalar predictor, and its unmatched scalar sector. Read fully in this continuation.
* The same source commit, 3.3.5 [work/metric-predictor-response.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/metric-predictor-response.md): genuine induced conditional field, repeated projections, and retained-law limitations. Read fully; no theorem about its pressure or second conditional layer is used here.
* The same source commit, 3.3.10 [work/shell-cancellation-response.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/shell-cancellation-response.md), especially the displayed M0/translated-box and one-spin connected-bound material: consulted for the inherited normalization boundary; its two-local-spin fused gap is not assumed solved.
* Duminil-Copin--Panis, the primary paper linked above: only the original model/free state and stated classical lower/upper two-point estimates are used in the unconditional variance-normalized corollary.

No new numerical test or independent-review pass was needed for these finite algebraic identities and analytic bounds. All research changes in this batch are confined to session 9.
