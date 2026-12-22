# Positive sources inside arbitrary two-terminal blocks: exact backbone response

Twenty-first exploration batch for phase-2-session-1. Starting remote main: 9d328408537c028a3687382f527a8eb20de97dbd; own preceding batch: 5aeefa3d4bc57ff6a8d635cee59b7e528b647d8f. Root AGENTS.md and ENTRY.md were reread in full. This is joint theorem development, without an independent audit or literature-priority claim.

The observation is the actual overlap on a retained backbone. The original positive source may occupy every interior vertex of every transmission block. Its source product and rooted conditional first moments have an exact projected-source representation on that record. The conditional source variance remains present and is paid explicitly.

The main theorem covers arbitrary-depth forests of arbitrary two-terminal source-bearing blocks, including longer source-bearing cycles. Its principal new response step is the even-response contraction SD15. Section 5.1 also applies the inherited fixed-pair cumulant positivity and positive-source convexity to general positive linear conditional projections, obtaining exact nonnegative physical loss formulas. These physical projection applications require no forest hypothesis. No full-interior-overlap or uniform positive finite-Gaussian-time contrast is asserted.

## 1. Model and main theorem

Let \(U\) be a finite backbone forest. Replace each edge \(e=uv\) by a finite free zero-field ferromagnetic block \(H_e\), with distinct terminals \(u,v\), disjoint interiors, and no other contact with the rest of the graph. The blocks may have arbitrary cycles and interior size. All couplings are finite and nonnegative. Split a nonnegative original source as

\[
X=X_0+\sum_eX_e,\qquad
X_0=\sum_{i\in U}w_i\sigma_i,\qquad
X_e=\sum_{x\in H_e\setminus\{u,v\}}w_x\sigma_x,\qquad w_x\ge0.
\tag{SD1}
\]

Put \(C_X=EX^2>0\) and \(F_X=-\kappa_4(X)/2=C_X^2\delta_X\). Integrating the interiors produces the exact free Ising backbone marginal with edge correlation \(\theta_e=E[\sigma_u\sigma_v]\) and coupling \(K_e=\operatorname{atanh}\theta_e\). The endpoint law of an isolated block agrees with its law in the whole network: outside that block the remaining components attach separately at its endpoints, through the backbone forest.

Set

\[
z_e=E[X_e\mid\sigma_u,\sigma_v]
=\alpha_e\sigma_u+\beta_e\sigma_v,\qquad
Z=E[X\mid\sigma_U]=X_0+\sum_ez_e=\sum_{i\in U}W_i\sigma_i.
\tag{SD2}
\]

All \(\alpha_e,\beta_e,W_i\) are nonnegative. Their positivity and the exact conditional variance are proved below.

Assume \(K_e\le B<\infty\) uniformly, and put \(L=e^{2B}\). A sufficient original-model condition is

\[
\min\left\{\sum_{\substack{f\in E(H_e)\\f\ni u}}J_f,\
\sum_{\substack{f\in E(H_e)\\f\ni v}}J_f\right\}\le B
\quad\text{for every block }e.
\tag{SD3}
\]

Only the incident mass inside the individual block appears; a backbone vertex's total degree and total incident mass across different blocks need not be bounded.

Observe \(q_U=(\sigma_i\tau_i)_{i\in U}\), for two independent original replicas. Define

\[
\begin{gathered}
\mathsf T_U=E[XX'\mid q_U],\qquad
\mathsf M_U=E[X^2\mid q_U],\qquad N_U=E\mathsf T_U^2,\\
A_{u,U}=E[X\sigma_u\mid q_U],\quad a_u=E[X\sigma_u],\quad
\mathcal T_u(X)=-\kappa_4(X,X,X,\sigma_u),\\
k_{u,U}=E[q_u\mathsf T_U A_{u,U}],\qquad F_Z=-\kappa_4(Z)/2.
\end{gathered}
\tag{SD4}
\]

### Theorem SD-A

The actual backbone-overlap experiment satisfies

\[
\boxed{
F_X\ \ge\ N_U-\operatorname{Var}\mathsf M_U\
\ge F_Z\ \ge N_U/L.
}
\tag{SD5}
\]

In particular,

\[
\boxed{
\begin{gathered}
N_U\le LF_Z\le LF_X,\qquad
\operatorname{Var}\mathsf M_U\le(L-1)F_Z\le(L-1)F_X,\\
F_X\ge F_Z,\qquad
\mathcal T_u(X)\ge\mathcal T_u(Z)\quad(u\in U).
\end{gathered}
}
\tag{SD6}
\]

Every retained root has the complete response certificate

\[
\boxed{
\begin{gathered}
a_u^3\le k_{u,U}\le\tfrac L2\,\mathcal T_u(X),\\
(\operatorname{Var}A_{u,U})^2
\le(EA_{u,U}^2)^2\le\tfrac L2\,a_u\mathcal T_u(X),\\
\max_{u\in U}EA_{u,U}^4\le\tfrac{3L}{2}F_X.
\end{gathered}
}
\tag{SD7}
\]

Constants are independent of the number, depth, interior sizes, and cycle counts of the blocks. The source is always the original \(X\); its variance \(C_X\) is never replaced by \(EZ^2\).

For a forest of simple cycles and single edges with original couplings at most \(J_*\), each cycle terminal has at most two incident block edges. Hence

\[
\boxed{B=2J_*,\qquad L=e^{4J_*}}
\tag{SD8}
\]

is valid, with arbitrary source at every cycle vertex and arbitrary cycle lengths and network depth. The record retained by this theorem is the specified backbone overlap.

## 2. Positive endpoint means and the exact variance sign

For one block write \(Y=X_e\), \(\theta=E\sigma_u\sigma_v\). Spin-flip symmetry gives
\(E[Y\mid\sigma_u,\sigma_v]=\alpha\sigma_u+\beta\sigma_v\), where

\[
\alpha=\frac{E[Y\sigma_u]-\theta E[Y\sigma_v]}{1-\theta^2},
\qquad
\beta=\frac{E[Y\sigma_v]-\theta E[Y\sigma_u]}{1-\theta^2}.
\]

GKS applied to the products \(\sigma_x\sigma_v\) and \(\sigma_u\sigma_v\), then summed with nonnegative source weights, gives \(\alpha,\beta\ge0\). Finite couplings ensure \(\theta<1\).

The conditional variance is even under simultaneous endpoint flip, so

\[
\operatorname{Var}(Y\mid\sigma_u,\sigma_v)=v_0-p\,\sigma_u\sigma_v.
\tag{SD9}
\]

The adopted two-pin field-envelope theorem gives \(p\ge0\). Conditional on endpoints, the interior fields are \(h_u+h_v\) for aligned positive pins and \(h_u-h_v\) for opposite pins, with \(h_u,h_v\ge0\). The inherited covariance order for \(H\ge|g|\) compares \(H=h_u+h_v\) with \(g=h_u-h_v\). Testing on the source weights gives the variance sign. This is exactly the paid input cited in ST23, not an assumed regression-GHS inequality.

There is also an upper bound from original GKS. Since

\[
E[Y^2\mid\sigma_u,\sigma_v]
=v_0+\alpha^2+\beta^2+(2\alpha\beta-p)\sigma_u\sigma_v
\]

and \(\operatorname{Cov}(Y^2,\sigma_u\sigma_v)\ge0\),

\[
\boxed{0\le p\le2\alpha\beta.}
\tag{SD10}
\]

Expand \(Y^2\) into a constant and even spin monomials with nonnegative coefficients to justify this GKS use. No source coefficient is divided out; in particular \(p=0\) if either endpoint mean coefficient is zero.

## 3. Exact source posteriors on the backbone record

Conditional independence of block interiors gives

\[
E[X\mid\sigma_U]=Z,\qquad
\operatorname{Var}(X\mid\sigma_U)
=V(\sigma_U)=\sum_e(v_{0,e}-p_e\sigma_u\sigma_v).
\tag{SD11}
\]

The replicas remain conditionally independent when their backbone configurations are fixed. Hence

\[
\boxed{
\begin{gathered}
E[XX'\mid q_U]=E[ZZ'\mid q_U],\\
E[X\sigma_u\mid q_U]=E[Z\sigma_u\mid q_U]\quad(u\in U),\\
E[X^2\mid q_U]=E[Z^2\mid q_U]+E[V(\sigma_U)\mid q_U].
\end{gathered}
}
\tag{SD12}
\]

The first two equalities also hold after any channel or coarsening of the \(q_U\) record. The last equality retains the variance that replacing \(X\) by \(Z\) would otherwise discard.

On the exact backbone forest, let

\[
\xi_e=q_uq_v,\qquad
b_e=E[\sigma_u\sigma_v\mid q_U]
=\kappa_e1_{\{\xi_e=+1\}},\qquad
\kappa_e=\frac{2\theta_e}{1+\theta_e^2}.
\tag{SD13}
\]

The \(\xi_e\)'s are independent with means \(\theta_e^2\). Thus the \(b_e\)'s are independent,
\(Eb_e=\theta_e\), and
\(s_e:=\operatorname{Var}b_e=\theta_e^2(1-\theta_e^2)/(1+\theta_e^2)\).
For vertices in one component,
\(E[\sigma_i\sigma_j\mid q_U]=\prod_{e\in[i,j]}b_e\); it is zero between components.

Write \(\mathsf M_Z=E[Z^2\mid q_U]\). Then

\[
\mathsf M_Z=\sum_iW_i^2+
2\sum_{i<j}W_iW_j\prod_{e\in[i,j]}b_e,
\qquad
\mathsf M_U=\mathsf M_Z+\sum_ev_{0,e}-\sum_ep_eb_e.
\tag{SD14}
\]

All path-monomial coefficients of \(\mathsf M_Z\) are nonnegative. Its length-one coefficient for \(e=uv\) is \(2W_uW_v\), and
\(p_e\le2\alpha_e\beta_e\le2W_uW_v\).
Thus the nonconstant expansion of \(\mathsf M_U\) has some length-one coefficients reduced but never made negative.

Explicitly,

\[
\operatorname{Var}\mathsf M_U
=\operatorname{Var}\mathsf M_Z+
\sum_ep_e^2s_e-
2\sum_ep_e\operatorname{Cov}(\mathsf M_Z,b_e).
\]

A path not using \(e\) has zero covariance with \(b_e\); a path using \(e\) has covariance \(s_e\) times the product of the other path means. Keeping the endpoint pair term yields
\(\operatorname{Cov}(\mathsf M_Z,b_e)\ge2W_uW_vs_e\).
Therefore

\[
\boxed{
\operatorname{Var}\mathsf M_Z-\operatorname{Var}\mathsf M_U
\ge\sum_ep_e(4W_uW_v-p_e)s_e\ge0.
}
\tag{SD15}
\]

This compares actual raw even responses under the same original backbone record and explicitly pays the conditional source variance.

## 4. The actual partial-record physical inequality

Let \(q\) now denote the full original overlap, and put
\(\mathsf M(q)=E[X^2\mid q]\), \(\mathsf T(q)=E[XX'\mid q]\).
At fixed \(q\), the plus and minus spin domains are independent free Ising models with couplings \(2J\). If \(C_+(q),C_-(q)\) are their source variances, then
\(\mathsf M=C_++C_-\), \(\mathsf T=C_+-C_-\), and

\[
E\mathsf T^2-\operatorname{Var}\mathsf M=F_X.
\tag{SD16}
\]

For a direct derivation, write \(X=Y_++Y_-\), \(X'=Y_+-Y_-\) conditionally on \(q\). The domain sources are centered and independent. Subtracting
\(EX^2X'^2=C_X^2\) from \(EX^4\) gives
\(EX^4-C_X^2=8E[C_+C_-]\), while
\(\mathsf M^2-\mathsf T^2=4C_+C_-\). These identities imply SD16.

Set \(f=\mathsf M+\mathsf T=2C_+\), \(g=\mathsf M-\mathsf T=2C_-\).
Domain enlargement and GKS make \(f\) increasing in \(q\) and \(g\) decreasing. LI5 gives lattice-FKG for the actual overlap law and every coordinate conditioning, so
\(\operatorname{Cov}(f,g\mid q_U)\le0\).
Since \(Ef=Eg=C_X\), the tower property yields

\[
\boxed{
N_U-\operatorname{Var}\mathsf M_U
=C_X^2-E[E[f\mid q_U]E[g\mid q_U]]
\le C_X^2-E[fg]=F_X.
}
\tag{SD17}
\]

No full-record identity has been falsely identified with a partial-record identity.

Apply SD16 to \(Z\) in its reduced forest, where \(q_U\) is the full overlap. SD12 and SD15 give

\[
\begin{aligned}
N_U-\operatorname{Var}\mathsf M_U
&=F_Z+\operatorname{Var}\mathsf M_Z-\operatorname{Var}\mathsf M_U\\
&\ge F_Z+\sum_ep_e(4W_uW_v-p_e)s_e
\ge F_Z.
\end{aligned}
\tag{SD18}
\]

Combining SD17–SD18 proves \(F_X\ge F_Z\) without assuming the formerly unpaid two-terminal cumulant subtractions.

Take the entire original graph as a single block with any two distinct designated vertices \(u,v\). Its interior topology is unrestricted. The same proof establishes

\[
\boxed{
F(X)\ge F(E[X\mid\sigma_u,\sigma_v])
\quad\text{for every nonnegative original source }X.
}
\tag{SD19}
\]

The projection is a positive linear combination of the two endpoint spins.

## 5. Retained-root and retained-pair physical comparisons

Fix \(u\in U\) and add \(t\sigma_u\) to the original source for arbitrary \(t\ge0\). Its projection is \(Z+t\sigma_u\), so the physical projection inequality holds for all \(t\). The preserved root correlation is
\(E[X\sigma_u]=E[Z\sigma_u]=a_u\).
Repeated-root cumulants give

\[
F(X+t\sigma_u)
=F_X+2t\mathcal T_u(X)+6t^2a_u^2+4t^3a_u+t^4.
\]

Subtract the corresponding expression for \(Z\). Terms of degree at least two cancel, and nonnegativity for all \(t\ge0\) forces

\[
\boxed{\mathcal T_u(X)\ge\mathcal T_u(Z)\quad(u\in U).}
\tag{SD20}
\]

For a single arbitrary block, SD19–SD20 pay both inequalities left open in ST24–ST25:
\(F_e\ge F_{z_e}\) and
\(\mathcal T_{u,v}(X_e)\ge\mathcal T_{u,v}(z_e)\).
No regression-sensitive GHS comparison is assumed.

For \(i,j\in U\), SD11 and preservation of source correlations also give the exact retained-pair identity

\[
\boxed{
-\kappa_4(X,X,\sigma_i,\sigma_j)
+\kappa_4(Z,Z,\sigma_i,\sigma_j)
=\sum_ep_e\operatorname{Cov}(\sigma_u\sigma_v,\sigma_i\sigma_j)
\ge0.
}
\tag{SD21}
\]

The covariance is in the exact original backbone marginal and is nonnegative by GKS. This is entrywise, not a signed-vector Loewner comparison.

### 5.1. General conditional projection: an application of inherited positivity

This subsection uses the fixed-pair physical cumulant positivity from Section 1 and the positive-source convexity from Section 7 of the adopted frozen 3.3.2 manuscript identified below. Those are inherited results. The conditional-projection corollary and explicit loss decompositions here are applications of them.

Let the original graph be any finite free zero-field ferromagnetic pair-Ising graph, with no block or tree restriction. Let \(X\) be a nonnegative linear source and let \(U\) be a retained vertex set. Assume that its exact conditional mean is also a nonnegative linear source:

\[
Z=E[X\mid\sigma_U]=\sum_{i\in U}z_i\sigma_i,\qquad z_i\ge0.
\]

This linearity is a hypothesis for general \(U\); it is not asserted for an arbitrary conditional projection. Define

\[
\begin{gathered}
H=X-Z,\qquad E[H\mid\sigma_U]=0,\qquad
W_t=(1-t)Z+tX=Z+tH,\quad 0\le t\le1,\\
D(H,H;A,B)=-\kappa_4(H,H,A,B).
\end{gathered}
\tag{SD26}
\]

The coefficients of \(H\) may have either sign. Every \(W_t\) remains a nonnegative linear source. The inherited fixed-pair statement says that
\(\big(-\kappa_4(\sigma_a,\sigma_b,\sigma_i,\sigma_j)\big)_{a,b}\)
is positive semidefinite for each fixed pair \(i,j\). Testing its first two slots on the signed coefficients of \(H\), then contracting its fixed marks with the nonnegative coefficients of \(A,B\), gives
\(D(H,H;A,B)\ge0\) whenever \(A,B\) are nonnegative linear sources. This is a statement about original physical cumulants.

Conditional centering implies \(E[Hf(\sigma_U)]=0\) for every retained-spin function \(f\). In particular, both \(EHZ\) and \(EHZ^3\) vanish. For \(\phi(t)=F(W_t)\),

\[
\phi'(0)=-2\kappa_4(H,Z,Z,Z)=0,\qquad
\phi''(t)=6D(H,H;W_t,W_t)\ge0.
\]

The second inequality is the inherited source-cone convexity in the present direction. Taylor's integral formula, expanded in \(W_t=(1-t)Z+tX\), gives the exact gap

\[
\boxed{
\begin{aligned}
F_X-F_Z
&=\int_0^1 6(1-t)D(H,H;W_t,W_t)\,dt\\
&=\frac32D(H,H;Z,Z)+D(H,H;X,Z)
 +\frac12D(H,H;X,X)\ge0.
\end{aligned}
}
\tag{SD27}
\]

Each term in the final line is nonnegative separately. The coefficients are
\(6\int_0^1(1-t)^3dt=3/2\),
\(12\int_0^1t(1-t)^2dt=1\), and
\(6\int_0^1t^2(1-t)dt=1/2\).

For a retained root \(u\in U\), put \(\psi_u(t)=\mathcal T_u(W_t)\).
All terms of \(\kappa_4(H,Z,Z,\sigma_u)\) vanish by the same conditional centering. Thus

\[
\psi_u'(0)=0,\qquad
\psi_u''(t)=6D(H,H;W_t,\sigma_u)\ge0.
\]

Integrating once more yields

\[
\boxed{
\begin{aligned}
\mathcal T_u(X)-\mathcal T_u(Z)
&=\int_0^1 6(1-t)D(H,H;W_t,\sigma_u)\,dt\\
&=2D(H,H;Z,\sigma_u)+D(H,H;X,\sigma_u)\ge0.
\end{aligned}
}
\tag{SD28}
\]

Both \(F(W_t)\) and \(\mathcal T_u(W_t)\) are therefore nondecreasing along this interpolation, since their initial derivatives vanish and their second derivatives are nonnegative.

Finally let \(A,B\) be nonnegative linear sources supported on \(U\). Conditional centering makes the entire cross cumulant \(\kappa_4(H,Z,A,B)\) vanish. Bilinearity in the first two arguments gives

\[
\boxed{
\begin{aligned}
D(X,X;A,B)-D(Z,Z;A,B)
&=D(H,H;A,B)\ge0.
\end{aligned}
}
\tag{SD29}
\]

Here \(D(P,Q;A,B)=-\kappa_4(P,Q,A,B)\) denotes the same form with possibly distinct first arguments. The nonnegativity is inherited fixed-pair positivity contracted with the positive retained sources \(A,B\). No signed comparison of an overlap response kernel is claimed.

These applications include projecting a source-bearing region that meets an arbitrary surrounding ferromagnetic graph at at most two retained vertices. The Markov property makes its interior source mean depend only on those boundary spins; spin-flip symmetry makes that mean linear, and GKS gives its nonnegative coefficients. Adding the unchanged outside source therefore satisfies the hypothesis of SD26. This conclusion has no forest requirement and includes the degree-at-most-two elimination of Section 8.

SD27–SD29 supply the more general physical explanation of SD19–SD21 and quantify the projection losses. The actual even-response contraction SD15 still uses the forest backbone and its independent overlap-edge variables; physical source convexity alone does not extend that response argument to a general retained graph.

## 6. Quantitative response and rooted certificates

The inherited FT comparison on the reduced forest gives
\(N_Z\le LF_Z\), \(L=e^{2B}\).
Since \(N_Z=N_U\), SD17–SD18 prove SD5. Also,

\[
\operatorname{Var}\mathsf M_U
\le\operatorname{Var}\mathsf M_Z
=N_Z-F_Z\le(L-1)F_Z,
\]

which proves SD6.

Condition SD3 indeed bounds \(K_e\). In an isolated block, condition on all spins except a chosen endpoint \(u\):

\[
\theta_e
=E\!\left[\sigma_v\tanh\!\left(\sum_{x\sim u}J_{ux}\sigma_x\right)\right]
\le\tanh\!\left(\sum_{x\sim u}J_{ux}\right).
\]

Use the same bound at \(v\) and monotonicity of \(\operatorname{atanh}\).

For the reduced positive source \(Z\), the paid forest marked Gram
\(M_u=\sum_iW_i\mathscr R^{ui}\succeq0\) has form on \(W,e_u\)

\[
\begin{pmatrix}
k_u(Z)&EA_u(Z)^2\\
EA_u(Z)^2&a_u
\end{pmatrix}\succeq0.
\]

The FT marked comparison gives
\(k_u(Z)\le(L/2)\mathcal T_u(Z)\), hence
\((EA_u(Z)^2)^2\le(L/2)a_u\mathcal T_u(Z)\), as in ST14.
The inherited EI19 bound is
\(\max_u EA_u(Z)^4\le(3/2)N_Z\).
Now use SD12 and SD20 to obtain the upper bounds in SD7. Its lower bound
\(k_{u,U}\ge a_u^3\) is the general nested scalar observation theorem ST20a; hidden source sites are permitted there. Zero projected source and zero root correlations require no division.

## 7. Original allocation, information, and contrast

Normalize by the original variance:
\(r_U=\mathsf T_U/C_X\), \(m_U=\mathsf M_U/C_X\). Then

\[
\boxed{
\begin{gathered}
Er_U^2-\operatorname{Var}m_U
\ge F_Z/C_X^2\ge Er_U^2/L,\\
\operatorname{Var}m_U\le(L-1)\delta_X,\qquad
\mathcal I_U:=E[r_U^2/m_U]
\le\min\{1,\sqrt{L\delta_X}\}.
\end{gathered}
}
\tag{SD22}
\]

The ratio is zero where \(m_U=0\). The information bound follows from
\(|r_U|\le m_U\), \(Em_U=1\), and Cauchy–Schwarz.

For finite \(I\subseteq U\), use the original
\(G_{ij}=E\sigma_i\sigma_j\),
\(g_i=E[X\sigma_i]=E[Z\sigma_i]\), and any nonnegative allocation with
\(\|D_u(G_I\circ G_I)D_u\|_{\rm op}\le1\).
Let
\(\mathcal A_{X,I}=C_X^{-2}\sum_{i\in I}u_i^2g_i^4\).
The actual linear witness
\(\Lambda=\sum_{i\in I}u_i^2g_i^2q_i\) satisfies
\(E[\mathsf T_U\Lambda]=\sum_i u_i^2g_i^4\) and
\(E\Lambda^2\le\sum_i u_i^2g_i^4\).
Therefore \(N_U\ge C_X^2\mathcal A_{X,I}\), so

\[
\boxed{
Er_U^2-\operatorname{Var}m_U
\ge\mathcal A_{X,I}/L,\qquad
\delta_X\ge\mathcal A_{X,I}/L.
}
\tag{SD23}
\]

This is a positive odd/even contrast for the actual hard backbone record. It yields a uniform gap whenever a specified original family has a paid positive signal floor.

Further coarsening of \(q_U\) retains the upper bounds on \(N\), raw even variance, and information by conditional-expectation contraction. Rooted bounds pass to a further coordinate record containing the queried root by ST20a and Jensen. The lower contrast is asserted for \(q_U\); no uniform finite-Gaussian-time lower contrast is proved.

## 8. Elementary degree-at-most-two source-elimination ledger

This appendix gives a constructive special case not using the field-envelope input, with a nonnegative decomposition of the physical loss.

Let \(x\) have at most two distinct neighbors \(u,v\) in any finite free ferromagnetic surrounding graph; merge parallel edges first. For two neighbors,

\[
m=E[\sigma_x\mid\sigma_{V\setminus\{x\}}]=a\sigma_u+b\sigma_v,
\quad
a=\frac{\tanh(J_{xu}+J_{xv})+\tanh(J_{xu}-J_{xv})}{2},
\quad
b=\frac{\tanh(J_{xu}+J_{xv})-\tanh(J_{xu}-J_{xv})}{2}.
\]

Thus \(a,b\ge0\), \(a+b\le1\). Eliminating \(x\) adds the nonnegative coupling
\(\operatorname{atanh}(\tanh J_{xu}\tanh J_{xv})\) between its neighbors. A one-neighbor case has \(b=0\); an isolated spin has \(m=0\).

For retained \(r\), set
\(\Delta_r=-\kappa_4(\sigma_x,\sigma_x,\sigma_x,\sigma_r)
+\kappa_4(m,m,m,\sigma_r)\).
With \(\theta=E\sigma_u\sigma_v\),

\[
\begin{aligned}
\Delta_u/2
&=(a+b\theta)-(a^3+3a^2b\theta+3ab^2\theta^2+b^3\theta)\\
&=(a+b\theta)[1-(a+b)^2]
+ab(1-\theta)[2a+b(1+3\theta)]\ge0.
\end{aligned}
\tag{SD24}
\]

The \(v\)-case is symmetric. For any other retained root,
\(E[\sigma_r\mid\sigma_u,\sigma_v]=c_r\sigma_u+d_r\sigma_v\),
with \(c_r,d_r\ge0\) by GKS. The Markov property at \(x\) and linearity in the fourth cumulant argument imply
\(\Delta_r=c_r\Delta_u+d_r\Delta_v\ge0\).
Also,
\(F(m)=a^4+b^4+4ab(a^2+b^2)\theta+6a^2b^2\theta^2
\le(a+b)^4\le1\).

Write \(X=Y+w\sigma_x\), \(Y=\sum_{r\ne x}w_r\sigma_r\), and
\(Z_x=Y+wm\). Cumulant terms with exactly one \(\sigma_x\) equal those with \(m\), by conditional expectation. Expansion gives the exact ledgers

\[
\boxed{
\begin{aligned}
F(X)-F(Z_x)
&=3w^2\operatorname{Cov}(Y^2,m^2)
+2w^3\sum_{r\ne x}w_r\Delta_r+w^4[1-F(m)]\ge0,\\
\mathcal T_r(X)-\mathcal T_r(Z_x)
&=3w^2\operatorname{Cov}(Y\sigma_r,m^2)+w^3\Delta_r\ge0
\quad(r\ne x).
\end{aligned}
}
\tag{SD25}
\]

The covariance signs follow from
\(m^2=a^2+b^2+2ab\sigma_u\sigma_v\) and GKS for the even monomials in
\(Y^2\) and \(Y\sigma_r\). Quantities on the right are from the current actual marginal graph.

Sequential elimination preserves both a positive linear source and a ferromagnetic pair marginal. Any such degree-at-most-two elimination down to retained vertices therefore has physical \(F\) and retained-root \(\mathcal T\) monotonicity. This supplies an elementary proof for two-terminal series-parallel blocks, including arbitrary longer cycles.

The same elimination gives

\[
\operatorname{Var}(X\mid\sigma_{\rm retained})
=\sum_\ell w_{x_\ell,\ell}^2
E[1-m_\ell^2\mid\sigma_{\rm retained}].
\]

With two retained terminals, the terminal-product coefficient of
\(E[\sigma_s\sigma_t\mid\sigma_u,\sigma_v]\) is
\(\operatorname{Cov}(\sigma_s\sigma_t,\sigma_u\sigma_v)/(1-\theta^2)\ge0\).
Each \(1-m_\ell^2\) has nonpositive terminal-product coefficient. This independently proves \(p\ge0\) in the elimination class.

No full-overlap response telescoping is inferred: even if \(w=0\), observing \(q_x\) can reveal information about the remaining source although the physical source loss is zero. The main theorem instead fixes and analyzes its reduced observation explicitly.

## 9. Scope and provenance

The response class is arbitrary finite two-terminal source-bearing blocks over a forest, with a uniform effective edge-coupling bound and overlap observed on the backbone. The physical projection applications SD27–SD29 hold on any original finite ferromagnetic graph whenever the exact conditional source mean is a nonnegative linear source. This includes source-bearing regions with at most two contacts to an arbitrary surrounding graph. SD21 is entrywise; SD29 tests positive retained sources. Neither is a signed marked-overlap-kernel comparison.

The theorem does not control additionally revealing every interior overlap, nor assert a lower contrast at a fixed positive Gaussian observation time. It supplies no critical-cubic allocation floor, fixed pure-power normalization, full scaling limit, or conformal covariance result.

The adopted physical cumulant, convexity, and field-envelope inputs are from [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), in frozen unit 3.3.2 at commit ad44e35149b82033b1705c47aabe30227b469c73, blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7. Section 1 supplies fixed-pair physical cumulant positive semidefiniteness, including signed test vectors in its first two slots, and Section 7 supplies convexity of \(F\) on the positive source cone. Section 2 proves the two-pin conditional covariance matrix order; Section 3 proves the full absolute-field signed Loewner order \(H\ge|g|\). Their full proofs were adopted earlier, with attribution corrected in [provenance-01.md](provenance-01.md). Sections 1 and 7 are applied in SD26–SD29; the field-envelope result gives exactly the scalar variance consequence recorded in ST23 of [overlap-triangle-19.md](overlap-triangle-19.md). These inherited results were not re-audited in this batch.

The actual overlap lattice-FKG input is LI5 of overlap-source-18.md. The forest marked comparison is FT16–FT21 of overlap-source-16.md, with raw Gram consequence ST14 of overlap-triangle-19.md. The forest fourth bound is EI19 of overlap-source-17.md. Nested scalar partial-observation monotonicity is ST20a–ST20b of overlap-triangle-19.md. Finite GKS and repeated-label cumulant identities are applied explicitly above.

The overlap-identity contributor developed the elementary source ledger, exact posterior transfer, nonnegative backbone path-monomial comparison, and source-polynomial rooted argument. The root contributor identified that the inherited field-envelope sign makes the backbone proof valid for arbitrary blocks and supplied SD21. The root then identified and derived the general positive-linear conditional-projection application and exact nonnegative losses SD26–SD29 from the inherited fixed-pair positivity and source-cone convexity; the overlap-identity contributor integrated their complete proof. The inherited positivity and convexity themselves are not new results of this continuation. SD15 remains the principal new response proof. This is joint theorem development, with no regression-sensitive GHS assumption, surrogate posterior, numerical scan, or signed extrapolation of an entrywise response estimate.

