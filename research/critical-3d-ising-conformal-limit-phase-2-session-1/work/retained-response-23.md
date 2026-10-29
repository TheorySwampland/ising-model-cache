# Local coupling control of the actual Gaussian response

Twenty-fourth exploration batch for phase-2-session-1. Date: 2026-10-28 (America/Los_Angeles). Starting remote main: 89a25c04e947ccdd0e4eee49ca8d233b15c1842e; preceding own batch: b12b656a2e39c96ae898f13a3ee988b22b349e07. The repository guide and unit ENTRY.md were read in full. This is an author exploration derivation, not an independent review or a claim of literature priority.

## Outcome

A local doubled-coupling budget pays the complete original Gaussian response on arbitrary finite graphs, even when their number of cyclic edges and total coupling grow without bound. Set
\[
T_{ij}=\tanh(2J_{ij}),\qquad
\rho=\max_i\sum_jT_{ij}<1,\qquad
u_i=1-\rho.
\]
For every original nonnegative source, the actual Gaussian observation of every original overlap coordinate has
\[
\operatorname{Var}(E[X^2/C\mid Y(t)])
\le (e^2-e)B_\rho\,t^2e^{-2t}A,
\]
for \(0\le t\le1\), where the same original source, variance, and allocation define
\[
A=C^{-2}\sum_i u_i^2(EX\sigma_i)^4,
\qquad
B_\rho=\frac{c^2\rho^2}{(1-\rho)^8},
\qquad
c=\max_e\frac{2J_e}{\tanh(2J_e)}.
\]
The ratio at a zero edge is taken to be one. Moreover,
\[
\Delta_t^{\mathrm G}\ge \frac14tA
\qquad
\left(0<t\le\frac{1}{1+4(e^2-e)B_\rho}\right).
\]
The proof treats each original replica pair as a four-state site under its actual Gaussian vertical coupling. It also pays the full source variance using the genuine doubled-coupling phase domains. No global bound on the added coupling mass, forest representation of the full graph, or source concentration in finitely many blocks is required.

This is a secondary controlled regime. Its original spin covariance is uniformly bounded, and the signal of a diffuse source vanishes. It therefore does not supply the growing collective critical mode sought by direction 1. In particular, sparsity of observations in a critical model cannot be substituted for the local coupling assumption above.

## 1. Original model and the local budget

Let \(V\) be a finite vertex set and let the original model be a free zero-field ferromagnetic pair-Ising law with finite couplings \(J_{ij}=J_{ji}\ge0\). Every energy sum counts each unordered edge once. Write
\[
T_{ii}=0,\quad T_{ij}=\tanh(2J_{ij}),\quad
\rho=\|T\|_{\infty}<1,\quad
R=(I-T)^{-1},\quad
u_i=1-\rho.
\tag{DO1}
\]
Symmetry implies \(\|T\|_{\rm op}\le\rho\), and \(R\) has nonnegative entries with row and column sums at most \((1-\rho)^{-1}\).

For two independent original replicas \(\sigma,\tau\), let \(q_i=\sigma_i\tau_i\). Under arbitrary real overlap fields \(h_i\), the actual two-replica posterior has density proportional to
\[
\exp\!\left\{
\sum_{\{i,j\}\in E}J_{ij}(\sigma_i\sigma_j+\tau_i\tau_j)
+\sum_i h_i\sigma_i\tau_i
\right\}.
\tag{DO2}
\]
This is the original pair model on two layers with vertical couplings. It is not being called a pair-Ising law on \(q\). The four-state variable at site \(i\) is \((\sigma_i,\tau_i)\).

The Gaussian experiment
\(Y_i(t)=\sqrt t\,u_iq_i+Z_i\)
produces precisely DO2, with \(h_i=\sqrt t\,u_iY_i(t)\). These fields may have either sign and arbitrary magnitude.

## 2. A finite conditional-coupling variance estimate

The elementary estimate used here is proved explicitly, including its dependence on the influence matrix.

Consider any finite-state Gibbs specification whose single-site conditional total-variation influences are bounded by a nonnegative symmetric matrix \(T\), with zero diagonal and row sum at most \(\rho<1\). For a function \(F\), write \(d_i=\operatorname{osc}_i F\), the largest difference obtained by changing site \(i\) alone.

For DO2, changing the neighboring four-state site \(j\) changes the log weight at site \(i\) by
\[
J_{ij}\bigl[\sigma_i(\sigma_j'-\sigma_j)
+\tau_i(\tau_j'-\tau_j)\bigr].
\]
The oscillation of this function of \((\sigma_i,\tau_i)\) is at most \(8J_{ij}\). Two measures whose relative log density has oscillation at most \(a\) have total-variation distance at most \(\tanh(a/4)\): on each event the odds ratio changes by at most \(e^a\), and maximizing the difference of the corresponding two logistic probabilities gives that value. Consequently
\[
\boxed{\quad
c_{ij}^{\rm TV}\le\tanh(2J_{ij})=T_{ij}.
\quad}
\tag{DO3}
\]
The vertical field cancels in the likelihood ratio, so the bound is uniform over all \(h\). Conditioning some sites preserves the same influence bound on the remaining principal submatrix.

For completeness, take two conditional Gibbs laws on a set \(W\), with boundary conditions differing only at a single outside site \(i\). Couple their random-scan heat-bath chains using maximal conditional couplings at each update. A stationary coupling exists in the finite state space. If \(\delta_j\) denotes its disagreement probability at \(j\in W\), the influence bound and stationarity imply
\[
\delta_j\le T_{ji}+\sum_{k\in W}T_{jk}\delta_k.
\]
Iteration, using \(\rho<1\), gives
\[
\delta_W\le(I-T_W)^{-1}T_{W,i}.
\tag{DO4}
\]
For any function, differences of its expectations under the two laws are therefore bounded by \(\sum_{j\in W}d_j\delta_j\).

Now expose the sites in a fixed order and form the Doob martingale for \(F\). When site \(i\) is exposed, the range of its conditional expected value is at most
\[
d_i+\sum_{j>i}d_j
\bigl[(I-T_{\{j>i\}})^{-1}T_{\{j>i\},i}\bigr]_j
\le(R^{\mathsf T}d)_i.
\]
The last inequality just allows additional nonnegative walks in the full resolvent. A random variable with range length \(a\) has variance at most \(a^2/4\). Orthogonality of martingale differences consequently gives
\[
\boxed{\quad
\operatorname{Var}(F)
\le\frac14\|R^{\mathsf T}d\|_2^2
\le\frac{1}{4(1-\rho)^2}\sum_i d_i^2.
\quad}
\tag{DO5}
\]
This proof does not require pair spins at each site; it applies to the four-state posterior DO2. Infinite-field pins follow, when needed, by continuity from finite fields.

For \(F=\sum_i z_i u_iq_i\), the four-state coordinate oscillation is \(d_i=2u_i|z_i|\). DO5 and the allocation DO1 therefore yield
\[
\boxed{\quad
\operatorname{Cov}_h(D_uq)\preceq I
\quad\text{for every actual overlap field }h.
\quad}
\tag{DO6}
\]
At \(h=0\), this includes the original admissibility
\(D_u(G\circ G)D_u\preceq I\).
DO6 pays the positive-time posterior condition directly. It is not inferred from that prior admissibility.

## 3. A source-sensitive oscillation of the complete phase-domain moment

Fix the original nonnegative source
\[
X=\sum_{x\in V}w_x\sigma_x,\quad w_x\ge0,\quad
C=EX^2>0,\quad g_i=EX\sigma_i.
\]
Let
\[
M(q)=E[X^2\mid q],\qquad m(q)=M(q)/C.
\]
For a set \(D\subseteq V\), let
\[
C(D)=E_{D,2J}\left(\sum_{x\in D}w_x\sigma_x\right)^2,
\]
where the graph is induced by \(D\), with free boundary and doubled original couplings. Conditional on the complete overlap, the first replica is the product of the two such sign-domain laws. Thus the exact source moment is
\[
\boxed{\quad M(q)=C(D_+(q))+C(D_-(q)).\quad}
\tag{DO7}
\]
This uses the same full original record as the Gaussian experiment, before noise is added.

We need a uniform original-graph bound on the correlations in every domain and along a single-vertex insertion. For any zero-field ferromagnetic graph with couplings \(K_e\le2J_e\), the high-temperature subgraph expansion gives
\[
G^{(K)}_{xy}
\le\sum_{\gamma:x\to y\ {\rm simple}}\prod_{e\in\gamma}\tanh K_e
\le R_{xy}.
\tag{DO8}
\]
To see the first inequality, every subgraph with odd boundary \(\{x,y\}\) contains a simple \(x\)-to-\(y\) path. Select one by a fixed rule and delete its edges. The remaining subgraph is even, its weight factors from the path weight, and dropping the disjointness constraint only increases the sum. Division by the even-subgraph partition sum proves the inequality. The case \(x=y\) follows from \(G_{xx}=1\le R_{xx}\). Domain restriction and decreased couplings preserve the bound.

Define the deterministic source potential
\[
a=Rw,\qquad a_i=w_i+\sum_jT_{ij}a_j,
\qquad
c=\max_e\frac{2J_e}{\tanh(2J_e)}.
\tag{DO9}
\]
The ratio at zero is one; if there are no positive edges, put \(c=1\). By DO8, every source covariance \(E[X_D\sigma_i]\) encountered below is at most \(a_i\).

Let \(D\) exclude \(i\), and insert \(i\) together with its doubled-coupling edges to \(D\). First adjoin \(i\) as an isolated spin, then increase those couplings. The nonnegative increment
\[
\Delta_i(D)=C(D\cup\{i\})-C(D)-w_i^2
\]
has a source-sensitive upper bound. At each zero-field intermediate pair model, the original Lebowitz four-point inequality, contracted with the positive source coefficients, gives
\[
0\le\frac{\partial}{\partial K_{ij}}E X_D^2
=\operatorname{Cov}(X_D^2,\sigma_i\sigma_j)
\le2(E X_D\sigma_i)(E X_D\sigma_j)
\le2a_i a_j.
\tag{DO10}
\]
Here \(X_D\) includes the newly inserted spin when appropriate. The lower sign follows from GKS. The upper sign is exactly
\(\kappa_4(X_D,X_D,\sigma_i,\sigma_j)\le0\), after subtracting the two cross pairings.

Integrating the added couplings and using DO9 yields
\[
\boxed{\quad
0\le\Delta_i(D)
\le4a_i\sum_jJ_{ij}a_j
\le2c\,a_i\sum_jT_{ij}a_j
=2c\,a_i(a_i-w_i).
\quad}
\tag{DO11}
\]
No count of the domain vertices or its internal cyclic edges occurs in this bound.

When \(q_i\) flips, it is removed from one phase domain and inserted into the other. The isolated \(w_i^2\) terms cancel in DO7. The change of \(M\) is the difference of two numbers in the interval of DO11, and therefore
\[
\boxed{\quad
\operatorname{osc}_i M
\le2c\,a_i(a_i-w_i).
\quad}
\tag{DO12}
\]
The inequality retains the actual full internal overlap record. It does not replace the source by a projected boundary source.

## 4. Paying the full even variance relative to the same signal

Apply DO5 at zero overlap field to the four-state original two-replica law and the function \(M(\sigma\tau)\). DO12 gives
\[
\operatorname{Var}M
\le\frac{c^2}{(1-\rho)^2}
\sum_i a_i^2(a_i-w_i)^2.
\tag{DO13}
\]
The row and column bounds on \(T\) and \(R\), or Jensen followed by summation, imply
\[
\|a\|_4\le(1-\rho)^{-1}\|w\|_4,\qquad
\|a-w\|_4=\|Ta\|_4\le\rho\|a\|_4.
\]
Holder's inequality consequently yields
\[
\sum_i a_i^2(a_i-w_i)^2
\le\frac{\rho^2}{(1-\rho)^4}\sum_iw_i^4.
\tag{DO14}
\]

For the same constant original allocation \(u_i=1-\rho\), define
\[
A=C^{-2}\sum_i u_i^2g_i^4.
\]
Source positivity and the original nonnegative correlations give \(g_i\ge w_i\). Combining DO13–DO14 therefore gives the paid same-source comparison
\[
\boxed{\quad
\operatorname{Var}(m)\le B_\rho A,\qquad
B_\rho=\frac{c^2\rho^2}{(1-\rho)^8}
\le\frac{\operatorname{arctanh}(\rho)^2}{(1-\rho)^8}.
\quad}
\tag{DO15}
\]
The last inequality uses monotonicity of \(\operatorname{arctanh}(x)/x\) and \(T_e\le\rho\). At \(\rho=0\), take \(B_\rho=0\); the model is independent and \(M=C\).

The same proof permits any observation set containing the source support: set \(u_i=1-\rho\) on that set and zero outside. DO6 still holds, and \(C^2A\ge(1-\rho)^2\sum_iw_i^4\) is unchanged. The displayed full-record version keeps every vertex available.

## 5. Actual positive-time response and its range

The actual overlap law is centrally symmetric, and \(m(-q)=m(q)\). DO6 is the hypothesis QP1, and DO15 is the source comparison QP11, in [retained-response-22.md](retained-response-22.md). Apply their proved Gaussian parity theorem, with \(c_*=e^2-e\):
\[
\operatorname{Var}(E[m\mid Y(t)])
\le c_*B_\rho t^2e^{-2t}A,
\qquad 0\le t\le1.
\]
The same admissible allocation gives the original odd projection
\(E r_{Y(t)}^2\ge tA/(1+t)\). Thus
\[
\boxed{\quad
\delta_X\ge\Delta_t^{\mathrm G}
\ge
\left[\frac{t}{1+t}-c_*B_\rho t^2e^{-2t}\right]A
\ge\frac14tA,
\quad
0<t\le\frac{1}{1+4c_*B_\rho}.
\quad}
\tag{DO16}
\]
All quantities use the original source \(X\), the original variance \(C\), the original coordinates, and the same actual Gaussian output. The physical comparison is the inherited GA interface; the quadratic conversion is QP10–QP12.

For example, every graph of maximum degree \(d\) with
\(d\tanh(2J_*)\le\rho<1\) and \(J_e\le J_*\) falls within the theorem, regardless of how many cycles it contains. A growing cubic box is permitted at couplings satisfying \(6\tanh(2J_*)<1\). Its total coupling outside every spanning forest can grow proportionally to its volume, so this result is not obtained by assigning a uniform global deformation budget in DP.

The coupling regime is essential. With
\(T^{(1)}_{ij}=\tanh J_{ij}\) and
\(\rho_1=\max_i\sum_jT^{(1)}_{ij}\le\rho\), the same path expansion gives
\[
0\le G_{ij}\le[(I-T^{(1)})^{-1}]_{ij},
\qquad
\|G\|_{\rm op}\le(1-\rho_1)^{-1}\le(1-\rho)^{-1}.
\tag{DO17}
\]
Thus this class does not contain the unbounded original collective covariance required by the intended compact critical signal mechanism.

More quantitatively, for the full constant allocation,
\[
\begin{aligned}
A
&=(1-\rho)^2\,\frac{\|Gw\|_4^4}{C^2}\\
&\le
\frac{1}{(1-\rho)^2}
\frac{\sum_iw_i^4}{(\sum_iw_i^2)^2}.
\end{aligned}
\tag{DO18}
\]
Here the row and column bounds give
\(\|G\|_{4\to4}\le(1-\rho)^{-1}\), and GKS gives
\(C\ge\sum_iw_i^2\). Any source family with vanishing participation ratio on the right has \(A\to0\). For a regular nonnegative compact test profile spread over a growing three-dimensional box, that ratio is of order the inverse number of source sites. Consequently DO16 is a genuine source-dependent positive-time theorem but not a uniform macroscopic deficit for such a diffuse family.

## 6. What remains unpaid

The general prior allocation still supplies only the unweighted averaged inequality
\[
E\,\operatorname{Cov}(D_uq\mid Y(t))
\preceq D_u(G\circ G)D_u\preceq I
\]
by total covariance. In the QP Poisson–Bochner argument, however, that matrix is paired with a vector field depending on the same output. The averaged inequality alone does not bound the resulting weighted integral.

The simultaneous [square-block work](overlap-posterior-23.md), SQ1–SQ20, records a cyclic amplification of this distinction. The separate [quadratic Gram budget](overlap-quadratic-23.md), QG9–QG19, controls an initial response coefficient and the finite-time best quadratic output readout, but does not by itself bound the complete nonlinear predictor. Neither ingredient is promoted here to an averaged critical posterior theorem.

DO6 pays a stronger, pointwise budget by the local condition DO1. This offers a concrete alternative to a bounded global deformation mass, while making the cost and its limited collective-mode range explicit. Applying it to a sparse critical observation grid would require proving its actual conditional influence estimates after the hidden original spins are retained or integrated. Small prior pair correlations on the grid do not prove those estimates.

The needed inherited input from the zero-field ferromagnetic source calculus is the original GKS/Lebowitz inequality used in DO10. The phase-domain law DO7 and the physical Gaussian interface were established in the earlier AV/GA work. The parity mechanism is QP3–QP12; the complete local QP proof was read for this application. DP's comparison and obstruction were read to identify the global-budget boundary being improved here. The four-state conditional coupling estimate, source-sensitive domain oscillation, and their joint full-response consequence DO15–DO16 are derived in this note.

No unchanged theorem was independently audited, and no numerical scan was used. The original fixed critical cubic model, compact-source positive signal floor, fixed pure-power normalization, full real-spacing field limit, Schwartz mixed moments, complete OS property, and Möbius/SCT covariance remain open.
