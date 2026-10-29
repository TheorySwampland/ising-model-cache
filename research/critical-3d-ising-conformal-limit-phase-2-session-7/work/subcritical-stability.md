# Stability of each fixed subcritical interval under hardening

Date: 2026-10-28 (America/Los_Angeles). Status: author derivation from the stated published finite-set criterion and the estimates in this unit; not independently reviewed.

## 1. Result

The companion [critical-temperature.md](critical-temperature.md) supplies
the opposite critical-parameter bound by an all-order Wells comparison.
Combining it with SS4 below proves full critical-parameter convergence.
The proof and fixed-subcritical estimates in this note remain separate.

For the nearest-neighbor soft-spin family

\[
 d\mu_{\Lambda,g,b}(\phi)\propto
 \exp\left\{b\sum_{\{x,y\}\in E(\Lambda)}\phi_x\phi_y
 -g\sum_{x\in\Lambda}(\phi_x^2-1)^2\right\}d\phi,
 \tag{SS1}
\]

use free boundary conditions, zero field, and unordered edges, each counted once. Let

\[
 G_{g,b}(x)=\langle\phi_0\phi_x\rangle_{g,b},\qquad
 \chi_g(b)=\sum_{x\in\mathbb Z^3}G_{g,b}(x),\qquad
 \beta_c(g)=\inf\{b\geq0:\chi_g(b)=\infty\}.
\]

Write \(\beta_c^I\) for the corresponding unit-coupling Ising critical parameter. The following conclusions hold.

**Theorem SS.** For every fixed \(0<\beta<\beta_c^I\), there exist a finite cube \(S=\Lambda_R=[-R,R]^3\cap\mathbb Z^3\), \(R\geq1\), and an explicitly specified finite \(g_\beta\), such that

\[
 \beta<\beta_c(g)\qquad(g\geq g_\beta).
 \tag{SS2}
\]

Moreover, put \(\ell=R+1\) and

\[
 M_\beta=1+\frac{1+6\beta}{4g_\beta}.
\]

Then uniformly in \(g\geq g_\beta\), \(0\leq b\leq\beta\), and \(x\in\mathbb Z^3\),

\[
 0\leq G_{g,b}(x)
 \leq M_\beta\,2^{-\lfloor |x|_\infty/\ell\rfloor},
 \qquad
 \chi_g(b)\leq2M_\beta|S|.
 \tag{SS3}
\]

In particular,

\[
 \boxed{\liminf_{g\to\infty}\beta_c(g)\geq\beta_c^I.}
 \tag{SS4}
\]

The constants depend on the chosen fixed subcritical \(\beta\) and its finite cube \(S\). No estimate of their growth as \(\beta\uparrow\beta_c^I\), and no power-law rate for SS4, is asserted.

## 2. Published input, model scope, and edge convention

The external input is Duminil-Copin–Panis [DP], **version 2**, Definition 1.1 and equations (1.9)–(1.11). For either Ising or a discrete quartic single-site law, their finite-set quantity is

\[
 q_{\rho,b}(S)
 =b\sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
       \langle\tau_0\tau_x\rangle_{S,\rho,b}.
 \tag{SS5}
\]

The finite-set expectation is at free boundary. Their sharp length is the infimum of scales containing such a set with \(q_{\rho,b}(S)<1/2\), and it is infinite at the model's critical parameter. Their discussion of (1.11), including its proof in footnote 3, uses Simon–Lieb iteration with this same quantity.

The onsite law in SS1 is exactly \(\rho_{g,a}\) of [DP, (1.2)] with \(a=-2g\), since its remaining constant cancels on normalization. Proposition 3.2 covers every \(g>0\), \(a\in\mathbb R\). Thus the Griffiths inequalities, the finite-set criterion, and Simon–Lieb apply for each member of the hardening family. No uniformity in the quartic parameters is inferred from unspecified constants in [DP, (1.11)].

There is no factor-of-two conversion of inverse temperature. Although the introductory display in [DP, (1.1)] uses a compressed \(x,y\) summation, Definition 2.1 defines currents on \(\{\{x,y\}:x\sim y\}\), and (2.2) assigns \(\beta^{n_e}/n_e!\) to each unordered edge. This agrees with SS1. In SS5 a boundary edge is counted once, oriented by its endpoint \(x\) inside \(S\).

For clarity, the Simon–Lieb form used below is

\[
 \langle\tau_0\tau_z\rangle_{\rho,b}
 \leq
 b\sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
 \langle\tau_0\tau_x\rangle_{S,\rho,b}
 \langle\tau_y\tau_z\rangle_{\rho,b},
 \qquad z\notin S.
 \tag{SS6}
\]

Its factors are physical two-point functions; no unit-variance normalization or extra diagonal factor is inserted.

## 3. Choose one finite Ising certificate

Fix \(0<\beta<\beta_c^I\). The susceptibility definition [DP, (1.3)] gives

\[
 \chi_I(\beta)=\sum_xG_{I,\beta}(x)<\infty.
\]

Griffiths monotonicity in the volume and positivity imply

\[
 \begin{aligned}
 q_{I,\beta}(\Lambda_R)
 &\leq \beta\sum_{\substack{x\in\Lambda_R,\ y\notin\Lambda_R\\x\sim y}}
 G_{I,\beta}(x)\\
 &\leq6\beta\sum_{|x|_\infty=R}G_{I,\beta}(x)
 \longrightarrow0.
 \end{aligned}
 \tag{SS7}
\]

Thus choose and fix \(R\geq1\) such that

\[
 q_{I,\beta}(S)<\frac14,\qquad S=\Lambda_R.
 \tag{SS8}
\]

Only this fixed finite set will be hardened. In particular, the finite-volume approximation is not being applied to an expanding correlation volume at this step. Write

\[
 n=|S|=(2R+1)^3,\qquad
 m=|\partial_E S|=6(2R+1)^2.
\]

Here \(\partial_E S\) is the set of edges crossing from \(S\) to its complement; corner vertices can contribute several different edges.

## 4. Transfer the certificate with an explicit threshold

Take the constants of [finite-graph-hardening.md](finite-graph-hardening.md), equations (8), (22), and (23), with

\[
 B=\beta,\qquad D=6,\qquad H=0.
\]

To avoid confusing its constant \(C_R\) with the radius \(R\), write

\[
 \mathfrak C=C_R(\beta,6,0),\qquad
 \mathfrak D_2=D_2(\beta,6,0),\qquad
 g_0=\max\{1,36\beta^2,12\beta\}.
\]

These are the explicitly defined finite constants in that note. For \(g\geq g_0\), its second-moment comparison gives, for every \(x\in S\),

\[
 \left|
 \langle\phi_0\phi_x\rangle_{S,g,\beta}
 -\langle\sigma_0\sigma_x\rangle_{S,I,\beta}
 \right|
 \leq
 \min\left\{2,\frac{\mathfrak Cn}{2g}\right\}
 +\frac{\mathfrak D_2}{g}e^{\mathfrak Cn/g}.
 \tag{SS9}
\]

Set

\[
 E_S=\frac{\mathfrak Cn}{2}+e\mathfrak D_2,\qquad
 g_\beta=\max\{g_0,\mathfrak Cn,8\beta m E_S\}.
 \tag{SS10}
\]

If \(g\geq g_\beta\), then the right side of SS9 is at most \(E_S/g\). Summing over boundary edges yields

\[
 q_{g,\beta}(S)
 \leq q_{I,\beta}(S)+\frac{\beta m E_S}{g}
 <\frac14+\frac18=\frac38<\frac12.
 \tag{SS11}
\]

The numerical choices \(1/4,1/8,3/8\) simply leave a margin. They have no critical-exponent significance.

Now \(b\mapsto q_{g,b}(S)\) is nondecreasing: all its correlations are nonnegative and nondecreasing by Griffiths, and its prefactor \(b\) is nonnegative. At \(b=\beta_c(g)\), the infinite sharp length of [DP] means that every finite \(S\ni0\) has \(q_{g,\beta_c(g)}(S)\geq1/2\). If \(\beta\geq\beta_c(g)\), monotonicity would contradict SS11. This proves the strict inequality SS2.

For every \(0\leq b\leq\beta\), we also have

\[
 q_{g,b}(S)\leq q_{g,\beta}(S)<\frac12.
 \tag{SS12}
\]

Since SS2 holds for each fixed \(\beta<\beta_c^I\), letting \(\beta\uparrow\beta_c^I\) establishes SS4. This limiting argument asserts no uniform bound on \(g_\beta\) near criticality.

## 5. Uniform decay without assuming uniform infrared-bound constants

The volume-independent moment estimate in [critical-window.md, Lemma 3.1](critical-window.md#3-a-volume-independent-moment-estimate), with \(p=1\), gives

\[
 \langle\phi_x^2\rangle_{\Lambda,g,b}
 \leq1+\frac{1+6b}{4g}\leq M_\beta
 \quad
 (g\geq g_\beta,\ 0\leq b\leq\beta).
 \tag{SS13}
\]

It passes to the free infinite-volume law. Higher bounds from the same lemma supply uniform integrability for this passage. Cauchy–Schwarz therefore bounds every two-point function by \(M_\beta\).

For fixed \(g,b\) in this range, define the nonnegative finite-support kernel

\[
 k_{g,b}(y)=
 b\,1_{\{y\notin S\}}\sum_{\substack{x\in S\\x\sim y}}
 \langle\phi_0\phi_x\rangle_{S,g,b}.
\]

Its total mass is \(q_{g,b}(S)<1/2\), and its support lies in
\(\{y:|y|_\infty\leq R+1\}\). By translation invariance, SS6 becomes

\[
 G_{g,b}(z)\leq\sum_y k_{g,b}(y)G_{g,b}(z-y),
 \qquad z\notin S.
 \tag{SS14}
\]

Let \(r=|z|_\infty\), \(\ell=R+1\), and \(j=\lfloor r/\ell\rfloor\). At each of the first \(j\) expansion steps, every residual argument to which SS14 is applied lies outside \(S\): after \(i<j\) steps its norm is at least

\[
 r-i\ell\geq\ell>R.
\]

Consequently \(j\) iterations cost at most \(2^{-j}\). Bound the remaining two-point function by SS13 to obtain

\[
 G_{g,b}(z)\leq M_\beta\,2^{-j}.
 \tag{SS15}
\]

For \(j=0\) this is precisely the initial Cauchy–Schwarz bound. The estimate is therefore valid at every \(z\), including \(z=0\). An equivalent conventional form is

\[
 G_{g,b}(z)\leq2M_\beta
 \exp\left\{-\frac{\log2}{R+1}|z|_\infty\right\}.
 \tag{SS16}
\]

This derivation explicitly supplies constants uniform in \(g\geq g_\beta\); it does not import untracked single-site-law dependence from a general infrared bound.

The exponential estimate first shows that \(\chi_g(b)\) is finite. We can then sum SS14 over \(z\notin S\), obtaining

\[
 \begin{aligned}
 \chi_g(b)
 &\leq \sum_{z\in S}G_{g,b}(z)+q_{g,b}(S)\chi_g(b),\\
 \chi_g(b)
 &\leq\frac{\sum_{z\in S}G_{g,b}(z)}{1-q_{g,b}(S)}
 \leq2M_\beta |S|.
 \end{aligned}
 \tag{SS17}
\]

This proves SS3. By Griffiths volume monotonicity, the same exponential majorant bounds finite free-volume two-point functions, and every finite free-volume susceptibility row sum is at most the right side of SS17. This statement is for zero-field free measures; it is not a boundary-condition-uniform statement for imposed magnetized boundary data.

## 6. A uniform source-variance consequence

For deterministic real \(w\in\ell^2(\mathbb Z^3)\) of finite support, or for a finite free volume, the zero-field mean of \(L_w=\sum_xw_x\phi_x\) is zero. Positivity, the infinite-volume correlation majorant, and the convolution bound on \(\ell^2\) give

\[
 \operatorname{Var}_{g,b}(L_w)
 \leq\chi_g(b)\|w\|_2^2
 \leq2M_\beta|S|\|w\|_2^2,
 \qquad
 g\geq g_\beta,\quad 0\leq b\leq\beta.
 \tag{SS18}
\]

The extension to summable Schwartz weights follows by convergence in \(L^2\). For \(w_{a,x}=c\,a^{3-\Delta}f(ax)\), fixed \(f\in\mathcal S(\mathbb R^3)\), and \(\Delta\in(1/2,1)\), this gives

\[
 \operatorname{Var}_{g,b}(L_{w_a})
 \leq C_{\beta,f,c}\,a^{3-2\Delta}\longrightarrow0,
 \tag{SS19}
\]

uniformly in the same \(g,b\) range. Thus the critical normalization in the target problem is uniformly degenerate throughout each fixed subcritical temperature interval. No conclusion about its behavior in a moving near-critical window follows from this estimate.

## 7. What this closes and what it leaves open

This note closes one side of the missing critical-parameter convergence: hardening cannot leave a fixed temperature strictly below \(\beta_c^I\) in the soft model's critical or ordered regime. It also provides one common exponential-decay and susceptibility bound on every fixed compact subcritical interval, for all sufficiently large hardening parameters.

The opposite inequality \(\limsup_g\beta_c(g)\leq\beta_c^I\) requires a different input; it is not supplied here. Even if both semicontinuity statements are combined, they do not supply the rate required by the crude growing-volume budget

\[
 N(a)|\beta_c(g(a))-\beta_c^I|\longrightarrow0
\]

in [finite-graph-hardening.md](finite-graph-hardening.md). The cube \(S\), its boundary size, and \(g_\beta\) in SS10 can all deteriorate as \(\beta\uparrow\beta_c^I\). Neither a polynomial rate nor a common critical infrared/hardening window is inferred.

The uniform local effective interaction in [local-effective-action.md](local-effective-action.md) and the unscaled local convergence theorem in [critical-window.md](critical-window.md) address complementary issues. SS4 is a statement about the location of criticality; it is not a scaling-limit, normalization, or conformal-covariance theorem.

## Source

[DP] Hugo Duminil-Copin and Romain Panis, *New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions*, [arXiv:2404.05700v2](https://arxiv.org/abs/2404.05700v2), 10 January 2025; [HTML](https://arxiv.org/html/2404.05700v2).
Used locations: model and critical-parameter conventions (1.1)–(1.3); Definition 1.1, (1.9)–(1.10), and the critical sharp-length statement immediately after it; Simon–Lieb iteration in footnote 3 accompanying (1.11); unordered-edge current convention in Definition 2.1 and (2.2); quartic Griffiths–Simon inclusion in Proposition 3.2.
