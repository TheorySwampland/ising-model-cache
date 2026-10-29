# A Gaussian window for interior sources observed on a block backbone

Twenty-fourth exploration batch for phase-2-session-1. Date: 2026-10-28 (America/Los_Angeles). Starting remote main: 89a25c04e947ccdd0e4eee49ca8d233b15c1842e. Root AGENTS.md and the unit ENTRY.md were read in full. This is joint author theorem development, without an independent audit or a literature-priority claim.

This manuscript combines the already proved SD source projection and even-variance contraction with FC's reverse source-signal comparison and QP's actual Gaussian parity estimate. The new consequence is a fixed positive Gaussian window for the original interior-bearing source, observed only through its backbone overlaps. The original variance remains \(C_X\). The SD contraction itself is inherited, not a new result here.

No lower endpoint-correlation or source-regression floor is needed for the response bound relative to the actual retained signal. A separate captured-variance identity provides a quantitative signal transfer when such a floor is available. An exact path calculation shows why a signal assumption cannot be omitted.

## 1. Original source and the observed backbone

Let \(U\) be the vertex set of a finite backbone forest. Replace each edge \(e=uv\) by a finite free zero-field ferromagnetic pair-Ising block \(H_e\), with distinct terminals \(u,v\), disjoint interiors and no other contacts with the rest of the graph. Block interiors may have arbitrary size and cycles. All original couplings are finite and nonnegative.

Split the actual nonnegative source as
\[
X=X_0+\sum_eX_e,\qquad
X_0=\sum_{i\in U}w_i\sigma_i,\qquad
X_e=\sum_{x\in H_e^\circ}w_x\sigma_x,
\qquad w_x\ge0.
\]
Define
\[
C_X=EX^2>0,\qquad F_X=-\tfrac12\kappa_4(X),
\qquad \delta_X=F_X/C_X^2.
\tag{BO1}
\]
No interior source is removed from the experiment.

Integrating the block interiors gives the exact original free Ising marginal on \(U\), with edge correlation and coupling
\[
\theta_e=E[\sigma_u\sigma_v],\qquad
J_e^{\rm eff}=\operatorname{atanh}\theta_e.
\]
The exact conditional source projection is
\[
z_e=E[X_e\mid\sigma_u,\sigma_v]
=a_e\sigma_u+c_e\sigma_v,\qquad a_e,c_e\ge0,
\]
\[
Z=E[X\mid\sigma_U]=X_0+\sum_ez_e
=\sum_{i\in U}W_i\sigma_i,\qquad W_i\ge0.
\tag{BO2}
\]
These are SD1–SD2. Spin-flip symmetry gives linearity in the two terminal spins, and GKS gives coefficient positivity.

Assume the effective upper cap
\[
J_e^{\rm eff}\le B<\infty,\qquad L=e^{2B}.
\tag{BO3}
\]
Zero-correlation edges can be removed from the effective forest. Its full vertex set \(U\) is available for observation, including zero-source backbone vertices. Every original interior overlap is unobserved.

Let \(\tau\) be an independent original replica, with source \(X'\), and put \(q_i=\sigma_i\tau_i\). On \(U\), write
\[
K_{ij}=E[q_iq_j]=G_{ij}^2,\qquad
g_i=EX\sigma_i=EZ\sigma_i.
\]
For \(C_Z=EZ^2>0\), set
\[
\alpha=\frac{C_Z}{C_X},\qquad
h_i^X=\frac{g_i^2}{C_X}=\alpha h_i^Z,\qquad
h_i^Z=\frac{g_i^2}{C_Z}.
\tag{BO4}
\]
The equality of the original source-to-backbone correlations is conditional expectation, not a source replacement.

## 2. One allocation for both source descriptions

The original retained optimum and the auxiliary forest optimum are
\[
A_{X,U}=\max_{D_uKD_u\preceq I}\sum_{i\in U}u_i^2(h_i^X)^2,
\qquad
A_Z=\max_{D_uKD_u\preceq I}\sum_{i\in U}u_i^2(h_i^Z)^2.
\]
Their feasible set is identical and BO4 gives
\[
\boxed{\quad A_{X,U}=\alpha^2A_Z.\quad}
\tag{BO5}
\]
Every optimizer for \(Z\) is therefore an optimizer for the original source \(X\) on this same observation set.

The inherited full-forest result FC19–FC25 makes the optimizer explicit. If
\(v=K^{-1}h^Z\ge0\), take \(u_{*,i}^2=v_i/h_i^Z\) on \(v_i>0\), and zero otherwise. Then
\[
D_{u_*}KD_{u_*}\preceq I,\qquad
A_Z=(h^Z)^{\mathsf T}K^{-1}h^Z,\qquad
\frac{F_Z}{C_Z^2}\le A_Z.
\tag{BO6}
\]
The sign condition and reverse inequality apply because \(Z\) is a nonnegative source on the full effective forest, and every vertex of that forest is available. They are not being asserted for the unobserved full original graph.

If \(C_Z=0\), every retained source correlation vanishes and \(A_{X,U}=0\). Taking the zero allocation gives the trivial zero-response case below. We henceforth state nontrivial bounds for \(C_Z>0\).

## 3. The inherited SD variance payment retains the source residual

Write
\[
\mathsf M_X(q_U)=E[X^2\mid q_U],\qquad
\mathsf M_Z(q_U)=E[Z^2\mid q_U].
\]
The precise inherited SD9–SD15 statements are
\[
\operatorname{Var}(X_e\mid\sigma_u,\sigma_v)
=v_{0,e}-p_e\sigma_u\sigma_v,\qquad
0\le p_e\le2a_ec_e,
\]
\[
\mathsf M_X=\mathsf M_Z+\sum_ev_{0,e}-\sum_ep_eb_e,
\qquad b_e=E[\sigma_u\sigma_v\mid q_U],
\]
and
\[
\boxed{\quad
\operatorname{Var}\mathsf M_X
\le\operatorname{Var}\mathsf M_Z
\le(L-1)F_Z.
\quad}
\tag{BO7}
\]
Every expectation here is under the same exact backbone-overlap marginal of the original model. The source residual is explicit in the middle formula.

For clarity about the inherited mechanism, \(q_U\) is the overlap of a free Ising forest. Its relative edge overlaps are independent, and \(b_e\ge0\) are independent functions of those edge overlaps. The nonconstant coefficients of \(\mathsf M_Z\) in its path-product expansion are nonnegative. The residual subtracts \(p_e\) from the length-one coefficient \(2W_uW_v\), while
\(0\le p_e\le2a_ec_e\le2W_uW_v\). Covariances of the nonnegative path monomials are nonnegative. SD15 therefore pays the variance contraction, and the inherited FT full-forest estimate pays its last inequality. This is the existing SD proof mechanism, reproduced only to identify the exact input and its scope.

Combining BO5–BO7 gives the original source-dependent variance budget
\[
\begin{aligned}
\operatorname{Var}\!\left(\frac{\mathsf M_X}{C_X}\right)
&\le(L-1)\frac{F_Z}{C_X^2}\\
&=(L-1)\alpha^2\frac{F_Z}{C_Z^2}\\
&\le(L-1)\alpha^2A_Z.
\end{aligned}
\]
Thus
\[
\boxed{\quad
\operatorname{Var}(\mathsf M_X/C_X)
\le(L-1)A_{X,U}.
\quad}
\tag{BO8}
\]
The final denominator is the original \(C_X\), including every interior source variance.

## 4. The actual finite-time Gaussian conclusion

Use the original optimizer from Section 2 and observe only
\[
Y_i(t)=\sqrt t\,u_{*,i}q_i+Z_i^{\rm noise},
\qquad i\in U,
\]
with independent standard Gaussian noises. The actual law of \(q_U\) is exactly a free pair-Ising forest with edge correlations \(\theta_e^2\). Its Gaussian posterior adds fields only on \(U\). FC6–FC14 therefore give, at every output,
\[
\boxed{\quad
\operatorname{Cov}(D_{u_*}q_U\mid Y(t)=y)\preceq I.
\quad}
\tag{BO9}
\]
No assertion is made that the full original overlap, including its unobserved interiors, is a pair-Ising forest.

The function \(f(q_U)=\mathsf M_X(q_U)/C_X\) is even under \(q_U\mapsto-q_U\), and the prior law is centrally symmetric. QP10 applies to this actual function and actual posterior. The tower property gives
\[
E[f(q_U)\mid Y(t)]=E[X^2/C_X\mid Y(t)].
\]
With \(c_*=e^2-e\), BO8 yields
\[
\boxed{\quad
\operatorname{Var}E[X^2/C_X\mid Y(t)]
\le c_*(L-1)t^2e^{-2t}A_{X,U},
\qquad 0\le t\le1.
\quad}
\tag{BO10}
\]
This is the new finite-time completion of the inherited backbone variance estimate.

For the odd channel, SD12 gives the exact identity
\[
E[XX'\mid q_U]=E[ZZ'\mid q_U],
\]
which also holds after the Gaussian channel. Alternatively, the original covariance
\(E[(XX'/C_X)q_i]=h_i^X\) gives the usual Gaussian linear-projection lower bound directly:
\[
E[E(XX'/C_X\mid Y(t))^2]\ge\frac{t}{1+t}A_{X,U}.
\]
Consequently the same actual odd-minus-even contrast satisfies
\[
\boxed{\quad
\Delta_{X,t}^{\rm G}
\ge\left[\frac{t}{1+t}-c_*(L-1)t^2e^{-2t}\right]A_{X,U}.
\quad}
\tag{BO11}
\]
In particular,
\[
\boxed{\quad
\Delta_{X,t}^{\rm G}\ge\frac14tA_{X,U},
\qquad
0<t\le t_B:=
\frac1{1+4(e^2-e)(e^{2B}-1)}.
\quad}
\tag{BO12}
\]
Indeed \(t_B\le1\), \(1/(1+t)\ge1/2\), and \(c_*(L-1)t\le1/4\) in this interval.

The inherited physical Gaussian inequality is
\(\delta_X\ge\Delta_{X,t}^{\rm G}\). Every source, variance, allocation and output in BO10–BO12 belongs to one original experiment. The constants depend on the effective cap \(B\), and not on block count, depth, interior size, source weights, or collective spin covariance.

The theorem requires neither a lower endpoint correlation nor a lower source-regression coefficient. Those quantities matter only when one asks whether the actual signal \(A_{X,U}\) survives.

## 5. An original-coupling sufficient condition

For a block with terminals \(u,v\), conditioning on all spins other than \(u\) gives
\[
\left|E[\sigma_u\mid(\sigma_x)_{x\ne u}]\right|
\le\tanh\!\left(\sum_{\substack{f\in E(H_e)\\f\ni u}}J_f\right).
\]
Multiplying by \(\sigma_v\), averaging, and doing the same at \(v\) yields
\[
J_e^{\rm eff}
\le\min\left\{
\sum_{\substack{f\in E(H_e)\\f\ni u}}J_f,\,
\sum_{\substack{f\in E(H_e)\\f\ni v}}J_f
\right\}.
\tag{BO13}
\]
This is the inherited sufficient condition SD3. It uses only incident coupling within each individual block; the full graph degree or total coupling mass need not be bounded.

For simple cycle blocks with original couplings at most \(J_*\), one may take \(B=2J_*\) and \(L=e^{4J_*}\). Thus BO12 applies to arbitrary cycle lengths, arbitrary positive interior sources, and arbitrary block depth/count, with the specified two-terminal attachment geometry and backbone observation. The correlation floors in the complete-record BI theorem are not required here.

Taking the entire original graph as one block gives a two-coordinate relative window under the same terminal incident-mass cap, with arbitrary positive source throughout that graph. This does not by itself give a macroscopic signal: the retained signal is at most \((h_u^X)^2+(h_v^X)^2\), which vanishes when both individual source factors vanish.

## 6. Captured variance and a quantitative signal transfer

Let \(C_0=EX_0^2\). For an active block source put
\[
C_e=EX_e^2,\qquad
C_{z_e}=Ez_e^2,\qquad
\rho_e=C_{z_e}/C_e\in[0,1].
\]
Blocks with \(C_e=0\) are omitted from ratios. The block marginal is its original standalone law, so these are local original-source quantities.

Conditional independence of the block interiors given \(\sigma_U\) gives
\[
\boxed{\quad
C_X=C_Z+\sum_e(C_e-C_{z_e}),
\qquad
\alpha=\frac{C_Z}{C_Z+\sum_e(1-\rho_e)C_e}.
\quad}
\tag{BO14}
\]
The first identity is the law of total variance, with all residual variances retained.

All \(z_e\) and \(X_0\) are positive linear sources. Their pairwise covariances are nonnegative. Write their cross contribution as \(\Xi\ge0\). Then
\[
C_Z=C_0+\sum_e\rho_eC_e+\Xi,\qquad
C_X=C_0+\sum_eC_e+\Xi.
\]
It follows that
\[
\boxed{\quad
\alpha\ge
\frac{C_0+\sum_e\rho_eC_e}{C_0+\sum_eC_e}.
\quad}
\tag{BO15}
\]
This source-specific weighted fraction can be used without replacing the local \(\rho_e\)'s by their minimum.

In particular, if \(C_{z_e}\ge\rho_0C_e\) for every active block and a fixed \(\rho_0>0\), then
\[
\boxed{\quad
\alpha\ge\rho_0,\qquad
A_{X,U}\ge\rho_0^2A_Z.
\quad}
\tag{BO16}
\]
Here one may take \(\rho_0\le1\). A retained backbone source \(X_0\) has captured fraction one.

### A sufficient source-to-terminal correlation condition

For an interior vertex \(x\), write its positive terminal regression as
\(E[\sigma_x\mid\sigma_u,\sigma_v]=a_x\sigma_u+c_x\sigma_v\). The original GKS inequalities imply
\[
a_x+c_x
=\frac{G_{xu}+G_{xv}}{1+\theta_e}
\ge\max\{G_{xu},G_{xv}\}.
\]
Suppose every positive-weight site in block \(e\) has correlation at least \(g_0>0\) with at least one of its terminals. If \(S_e=\sum_{x\in H_e^\circ}w_x\), then \(a_e+c_e\ge g_0S_e\) and
\[
C_{z_e}=a_e^2+c_e^2+2\theta_ea_ec_e
\ge\tfrac12(a_e+c_e)^2
\ge\tfrac12g_0^2S_e^2
\ge\tfrac12g_0^2C_e.
\tag{BO17}
\]
Thus \(\rho_0=g_0^2/2\) is sufficient. If all weighted sites in a block correlate by at least \(g_0\) with one common terminal, Cauchy–Schwarz gives the sharper
\[
C_{z_e}\ge(E[z_e\sigma_u])^2
=(E[X_e\sigma_u])^2
\ge g_0^2S_e^2\ge g_0^2C_e.
\]

If in addition the projected forest sources have \(A_Z\ge a_*>0\) on a specified family, BO12 and BO16 give the same original-source margin
\[
\boxed{\quad
\Delta_{X,t}^{\rm G}\ge\frac14t\rho_0^2a_*,
\qquad 0<t\le t_B.
\quad}
\tag{BO18}
\]
The actual fraction \(\alpha\), or the weighted lower bound BO15, can replace \(\rho_0\). A positive-window theorem and a positive signal floor remain distinct inputs until they are combined in this way.

## 7. A growing family with source in every block interior

Fix one connected finite two-terminal block, with endpoint correlation \(g\in(0,1)\), and fix a nonzero positive source \(Y\) on its interior. Its projection is
\[
z=a\sigma_u+c\sigma_v,\qquad a,c\ge0,\qquad a+c>0.
\]
The local captured fraction
\(\rho=Ez^2/EY^2\) is strictly positive. Choose a fixed integer \(b\) with \(bg^2>1\), and replace every edge of the depth-\(R\) \(b\)-ary tree by this same block. Orient the terminal \(u\) toward the root. Put a copy of \(Y\) in every block, so the original source \(X_R\) occupies all these interiors. In particular, taking \(Y\) positive at every block-interior vertex makes every original interior source-bearing.

Let \(Y_\ell^{\rm lev}\) be the sum of the backbone spins at depth \(\ell\), including \(Y_0^{\rm lev}=\sigma_{\rm root}\). The projected source is the positive combination
\[
Z_R=ba\,Y_0^{\rm lev}
+(ba+c)\sum_{\ell=1}^{R-1}Y_\ell^{\rm lev}
+c\,Y_R^{\rm lev}.
\tag{BO19}
\]
For the exact backbone spin tree define
\[
D=\frac{(b-1)g^2}{bg^2-1}>1.
\]
The leaf covariance row-sum formula gives, at every level,
\[
E Y_\ell^{\rm lev}\sigma_{\rm root}=(bg)^\ell,
\qquad
\operatorname{Var}(Y_\ell^{\rm lev})
\le D\,[E Y_\ell^{\rm lev}\sigma_{\rm root}]^2.
\]
Applying covariance Cauchy–Schwarz to the positive level combination BO19 therefore yields
\[
C_{Z_R}\le D(EZ_R\sigma_{\rm root})^2.
\]
The root-only allocation is admissible and supplies a lower bound for the full optimum:
\[
A_{Z_R}\ge
\left[\frac{(EZ_R\sigma_{\rm root})^2}{C_{Z_R}}\right]^2
\ge D^{-2}.
\]
The actual observation remains the full optimal backbone allocation from Section 2; the root-only allocation is used only for this lower bound.

BO16 gives \(A_{X_R,U_R}\ge\rho^2D^{-2}\). With \(B=\operatorname{atanh}g\), BO12 now proves
\[
\boxed{\quad
\Delta_{X_R,t}^{\rm G}\ge\frac{t\rho^2}{4D^2},
\qquad 0<t\le t_B,\quad\text{for every }R\ge1.
\quad}
\tag{BO20}
\]
The block can have arbitrary fixed cyclic topology. There is an unbounded number of genuinely source-bearing blocks, and their depth is unbounded.

The original spin covariance has a growing mode: the backbone depth-\(R\) leaf covariance has row sum at least
\[
\frac{b-1}{b}(bg^2)^R\longrightarrow\infty.
\]
All local parameters and the original maximum degree remain fixed when the block and \(b\) are fixed. This family has a nonvanishing individual root source factor. It is a structural positive-signal family, not a compact critical cubic source whose individual factors must vanish.

## 8. Why captured variance cannot be omitted

Take a fixed-coupling free path with vertices \(-R,\ldots,R\), edge correlation \(\theta\in(0,1)\), retain only its two endpoints as \(U\), and use the original source \(X=\sigma_0\). The whole path is one two-terminal block. Its effective edge correlation is \(\eta_R=\theta^{2R}\), so it obeys a fixed effective cap.

The exact source projection is
\[
Z=\frac{\theta^R}{1+\eta_R}
(\sigma_{-R}+\sigma_R),\qquad
C_X=1,\qquad
\alpha=C_Z=\frac{2\eta_R}{1+\eta_R}\longrightarrow0.
\]
On the two observed endpoints,
\[
K=\begin{pmatrix}1&\eta_R^2\\ \eta_R^2&1\end{pmatrix},
\qquad h^X=(\eta_R,\eta_R).
\]
The exact diagonal optimum gives
\[
\boxed{\quad
A_{X,U}=\frac{2\eta_R^2}{1+\eta_R^2}\longrightarrow0,\qquad
A_Z=\frac{(1+\eta_R)^2}{2(1+\eta_R^2)}
\longrightarrow\frac12,\qquad
\delta_X=1.
\quad}
\tag{BO21}
\]
Thus the signal loss is exactly the factor \(\alpha^2\) in BO5. No uniform inequality \(\delta_X\le cA_{X,U}\) follows from the effective cap alone. Here \(X^2=1\), so the actual even response is zero; this example is a retained-signal obstruction, not an even-response counterexample.

## 9. Provenance and exact boundary

The original model reduction, positive source projection, residual conditional variance, and full-backbone even contraction are the already proved SD1–SD15 in [overlap-projection-20.md](overlap-projection-20.md). Their complete needed derivation was read in this continuation. The variance sign retains SD's frozen two-pin field-envelope provenance; no regression-GHS replacement is assumed.

The field-uniform forest covariance budget and reverse optimal-signal estimate are FC6–FC25 of [retained-response-21.md](retained-response-21.md), whose needed proofs were read. The actual Gaussian parity estimate and physical interface are QP1–QP12 of [retained-response-22.md](retained-response-22.md); its complete proof was read. BO8–BO12 combine these inherited results into the new finite-time conclusion for the original interior-bearing source. BO14–BO21 provide the captured-variance bookkeeping, signal condition, growing-mode family and exact retained-signal boundary.

The root contributor proposed the finite-time combination, the captured-variance identity and sufficient port-correlation payment. The source-block contributor developed the complete source-preserving proof, weighted local fraction, analytic growing interior-source family and path obstruction. This is joint theorem development, not an independent review. No numerical scan was performed.

The companion [overlap-posterior-23.md](overlap-posterior-23.md) shows that observing every square interior can destroy a uniform pointwise posterior covariance budget, even when a complete-record scalar source estimate is available. BO observes the specified backbone coordinates and pays the full original source through SD. These are different actual experiments, and their scope is kept explicit.

The theorem does not cover a block with three or more distinct attachment vertices or a general cyclic backbone. Its two-coordinate single-block specialization does not supply the collective observation theorem needed for the fixed critical cubic lattice. Its positive time is relative to the actual retained signal; without a captured-variance and projected-signal estimate it supplies no macroscopic floor. It does not establish fixed pure-power field normalization, full real-spacing convergence, complete Schwartz moments, OS structure or Möbius/SCT covariance.
