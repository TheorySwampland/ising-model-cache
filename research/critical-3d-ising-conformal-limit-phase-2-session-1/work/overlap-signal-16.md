# Parallel-path endpoint sources: closing the two-terminal potential budget

Date: **2026-10-29 UTC**. Prior published base: `8de4c3c5d47a721221363166dc0a0ba0b031f6cd`.

**Source and provenance.** The inherited cycle and cactus identities CP1–CP33, and the two-terminal reduction CT1–CT15, are recorded in [overlap-signal-15.md](overlap-signal-15.md), with CT in §10. The PT1–PT19 derivation below was developed in the current exploration batch. The capacity implication uses the previously established cone-capacity identity. No independent audit was performed for this batch. The extension concerns actual positive sources supported on the two junction terminals; it supplies neither an all-source theorem nor an upgrade to the original full cubic critical model.

This note closes CT10 and CT11 from [overlap-signal-15.md](overlap-signal-15.md), §10 (CT1–CT15), for arbitrary finite families of internally disjoint paths, with arbitrary finite nonnegative pair couplings and zero external field. The source is supported on the two junction terminals. The argument is analytic and uses the actual Ising correlations throughout. It does not extend the all-source cactus theorem to arbitrary interior-supported sources, and does not establish inverse Z-signs for the whole graph.

## 1. Result and capacity consequence

Let the terminals be \(a,b\), and let the graph be a finite family of internally disjoint paths from \(a\) to \(b\). Direct edges are permitted as paths with no interior vertices; parallel direct edges can equivalently be combined by adding their couplings. Put

\[
G_{ij}=\langle\sigma_i\sigma_j\rangle,\qquad K=G\circ G,
\qquad p_i^{ab}=G_{ia}G_{ib},\qquad v^{ab}=K^{-1}p^{ab}.
\]

Then

\[
\boxed{v^{ab}\ge0,\qquad v_a^{ab},v_b^{ab}\ge G_{ab}/2.}
\tag{PT1}
\]

Consequently, for every actual nonnegative endpoint source \(w=x e_a+y e_b\), \(x,y\ge 0\),

\[
\boxed{K^{-1}(Gw)^{\circ2}\ge(Gw)\circ w\ge0.}
\tag{PT2}
\]

Indeed the left-hand side is \(x^2 e_a+y^2 e_b+2xy v^{ab}\), and the right-hand side has terminal entries \(x^2+G_{ab}xy\) and \(y^2+G_{ab}xy\).

The same conclusions hold for every observation set \(I\) containing both terminals, with \(G,K\) replaced by their restrictions to \(I\). Integrating unobserved path interiors replaces each series segment by the product of its edge parameters and combines any resulting parallel direct edges; the marginal is another graph of the same class. The source remains supported on the observed terminals.

For a nonzero such source, set \(C=w^TGw\) and \(h_I=(G_Iw_I)^{\circ2}/C\). The earlier cone-capacity theorem therefore gives

\[
A_{\rm diag}(I)=A_Z(I)=A_{\rm signed}(I)=h_I^TK_I^{-1}h_I.
\tag{PT3}
\]

This is equality of the initial capacities. It does not assert equality or monotonicity of the corresponding positive-time physical responses. Observation sets omitting a terminal, and sources supported at arbitrary interior sites, are not covered by this consequence.

## 2. The exact two-terminal quantities being bounded

For each path \(j\), let \(p_j=\prod_{e\in\text{path }j}\tanh J_e\). Its endpoint correlation after the other paths are included is

\[
r:=G_{ab}=\tanh\!\left(\sum_j\operatorname{arctanh}p_j\right)<1.
\tag{PT4}
\]

For an interior site on a given path, let \(u_i,v_i\) be the products from the two ends, so \(u_i v_i=p\). Set

\[
A_i=\frac{u_i(1-v_i^2)}{1-p^2},\qquad
B_i=\frac{v_i(1-u_i^2)}{1-p^2},\qquad c_i=A_iB_i.
\tag{PT5}
\]

Then \(\mathbb E[\sigma_i\mid\sigma_a,\sigma_b]=A_i\sigma_a+B_i\sigma_b\). Take independent replicas, \(q_i=\sigma_i \tau_i\), and put

\[
\alpha=\frac{2r}{1+r^2},\quad
\nu=\frac{2(1-r^2)^2}{1+r^2},\quad
M=\begin{pmatrix}1&r^2\\r^2&1\end{pmatrix},\quad
U_i=(A_i^2+\alpha c_i,\ B_i^2+\alpha c_i).
\]

Subtracting the conditional overlap mean given all four terminal spins gives the path residual covariance \(D_j\), which is positive definite by finite-model full support. Distinct path residuals are uncorrelated. CT5 and CT9 of [overlap-signal-15.md](overlap-signal-15.md), §10, give, with

\[
z_j=D_j^{-1}c_j,\quad m_j=c_j^Tz_j,\quad
L_a^{(j)}=\sum_{i\in H_j}A_i^2z_i,\quad
L_b^{(j)}=\sum_{i\in H_j}B_i^2z_i,
\quad m=\sum_jm_j,
\]

the identities

\[
v_H^{ab}=\frac{\nu z}{2(1+\nu m)},\qquad
v_a^{ab}=\frac{r/(1+r^2)-(\nu/2)\sum_jL_a^{(j)}}{1+\nu m},
\tag{PT6}
\]

and the analogous expression for \(b\). Thus the stronger rooted claim PT1 follows once

\[
z_j\ge0,\qquad
\sum_j\bigl(L_a^{(j)}+rm_j\bigr)\le\frac{r}{2(1-r^2)},\qquad
\sum_j\bigl(L_b^{(j)}+rm_j\bigr)\le\frac{r}{2(1-r^2)}.
\tag{PT7}
\]

The next sections compute each summand and prove these bounds.

## 3. Chain notation and telescoping identities

Consider a path with \(n\) edges and parameters \(0<t_1,\ldots,t_n<1\), and put \(p=\prod_e t_e\). Zero-product paths are handled separately in Section 7. Define

\[
\theta_e=t_e^2,\quad
d_e=\frac{1-\theta_e}{1+\theta_e},\quad
\mathcal S=\sum_{e=1}^n d_e,\quad
d=p^{-1}-p>0,\quad \eta=p^{-1}+p>2,
\]

\[
\kappa=\frac{\eta-2r}{d}=\frac{1+p^2-2pr}{1-p^2}>0,
\qquad H=2-\eta r,
\qquad \Delta=\kappa d^2-2H\mathcal S.
\tag{PT8}
\]

For interior vertices \(i=1,\ldots,n-1\) set

\[
\omega_i=\frac{d_i+d_{i+1}}2
=1-\frac{\theta_i}{1+\theta_i}-\frac{\theta_{i+1}}{1+\theta_{i+1}}>0.
\tag{PT9}
\]

Let \(H_0\) be the ordinary chain correlation matrix with edge parameters \(\theta_e\), and let \(Q=H_0^{-1}\). Direct multiplication gives the familiar tridiagonal precision

\[
Q_{i,i-1}=-\frac{\theta_i}{1-\theta_i^2},\quad
Q_{ii}=1+\frac{\theta_i^2}{1-\theta_i^2}
+\frac{\theta_{i+1}^2}{1-\theta_{i+1}^2}
\quad(1\le i\le n-1),
\]

with endpoint diagonals \((1-\theta_1^2)^{-1}\) and \((1-\theta_n^2)^{-1}\). Its interior row sums are \(\omega_i\); its endpoint row sums are \(E_0=(1+d_1)/2\) and \(E_n=(1+d_n)/2\). In particular

\[
\mathbf1^TQ\mathbf1=1+\mathcal S.
\]

Write \(x_i=\prod_{e\le i}\theta_e\) and \(P=p^2\). The vectors \((x_i)\) and \((P/x_i)\) are the endpoint columns of \(H_0\), so \(Qx=e_0\) and \(Q(P/x)=e_n\). Therefore

\[
\sum_{i=1}^{n-1}\omega_i x_i=1-E_0-E_nP,
\qquad
\sum_{i=1}^{n-1}\omega_i P/x_i=1-E_n-E_0P.
\]

Substitute

\[
A_i^2=\frac{x_i-2P+P^2/x_i}{(1-P)^2},\quad
B_i^2=\frac{P(x_i-2+1/x_i)}{(1-P)^2},\quad
c_i=\frac{p(1+P-x_i-P/x_i)}{(1-P)^2}.
\]

The exact telescoping identities are

\[
\boxed{
c^T\omega=\frac{\eta\mathcal S-d}{d^2},\quad
\sum_iA_i^2\omega_i=\frac{\eta}{2d}-\frac{2\mathcal S}{d^2}-\frac{d_1}2,
\quad
\sum_iB_i^2\omega_i=\frac{\eta}{2d}-\frac{2\mathcal S}{d^2}-\frac{d_n}2.
}
\tag{PT10}
\]

These formulas retain the entire dependence on path subdivision through \(\mathcal S\) and the two endpoint-edge parameters. No claim that the covariance depends only on the total path product is needed.

## 4. Closed formula for the residual potential

The needed closed formula is

\[
\boxed{\Delta>0,\qquad D_j^{-1}c=\frac{d}{\kappa\Delta}\,\omega.}
\tag{PT11}
\]

Here is a derivation keeping all denominators explicit. Marginalizing the other paths closes the present path with an effective edge

\[
s=\frac{r-p}{1-rp}\in[0,1).
\]

The cycle squared-kernel identity from the cactus proof, or direct multiplication of its tridiagonal doubled-edge precision, gives on every interior row of the full path matrix

\[
(QK)_{i,k}=\kappa\,\mathbf1_{i=k}+b\omega_i,
\qquad b=\frac{1-\kappa^2}{2}.
\tag{PT12}
\]

For completeness, the cycle has total parameter \(ps\) and squared kernel \(aH_c+b\mathbf1\mathbf1^T\), where \(a=(1+(ps)^2)/(1+ps)^2\), \(b=2ps/(1+ps)^2\). Its doubled-edge precision equals \(\gamma Q\) on interior rows, with \(\gamma=(1+(ps)^2)/(1-(ps)^2)\). Thus \(a/\gamma=(1-ps)/(1+ps)=\kappa\), proving PT12 also when \(s=0\).

Extend \(A,B,c,U\) to the endpoints with \(A_0=B_n=1\), \(A_n=B_0=c_0=c_n=0\). The conditional residual covariance, extended by zero endpoint rows and columns, is

\[
D=K-UMU^T-\nu cc^T.
\]

On interior rows the harmonic identities above yield

\[
Q(A^{\circ2})=Q(B^{\circ2})=-\frac{2}{d^2}\omega,
\qquad Qc=\frac{\eta}{d^2}\omega,
\qquad A_i^2+B_i^2=1-\eta c_i.
\]

Since \(QU=((\alpha \eta-2)/d^2) \omega (1,1)\), and

\[
\frac{(\alpha\eta-2)(1+r^2)}{d^2}=b,
\qquad
\frac{\nu\eta}{d^2}-b(\eta-2\alpha)=\frac{2\kappa H}{d},
\]

subtracting the conditional-mean terms in PT12 gives the exact matrix identity

\[
Q_{HH}D_j=\kappa I-\frac{2\kappa H}{d}\omega c^T.
\tag{PT13}
\]

Multiply by \(D_j^{-1}c\). Because \(Q_{HH}c=(\eta/d^2)\omega\), the resulting vector is a scalar multiple \(z=q\omega\). For \(n\ge 2\), every component of \(c\) and \(\omega\) is positive, and positive definiteness of \(D_j\) gives \(q=(c^TD_j^{-1}c)/(c^T\omega)>0\). Solving the scalar equation using PT10 gives

\[
q=\frac{\eta}{\kappa d^2\bigl(1-2H(\eta\mathcal S-d)/d^3\bigr)}
=\frac{d}{\kappa\Delta}.
\]

The simplification uses \(d^2=\eta^2-4\) and

\[
d^3-2H(\eta\mathcal S-d)=\eta(\kappa d^2-2H\mathcal S)=\eta\Delta.
\]

The denominator cannot vanish: the pre-division scalar equation has nonzero right-hand side \(\eta/(\kappa d^2)\). Since \(q,d,\kappa\) are positive, this also proves \(\Delta>0\). Thus PT11 entails no hidden sign or denominator assumption. It proves \(z\ge 0\) directly.

## 5. Each path spends at most an explicit endpoint allowance

Combining PT10 and PT11 gives

\[
\boxed{
L_a^{(j)}+rm_j
=\frac{1}{2\kappa d}-\frac{d\,d_1}{2\kappa\Delta}
\le\frac{p}{2(1+p^2-2pr)}.
}
\tag{PT14}
\]

The formula for \(b\) replaces \(d_1\) by \(d_n\). To see the cancellation, the numerator before multiplication by \(d/(\kappa \Delta)\) is

\[
\sum_i(A_i^2+rc_i)\omega_i
=\frac\kappa2-\frac{H\mathcal S}{d^2}-\frac{d_1}2
=\frac{\Delta}{2d^2}-\frac{d_1}2.
\]

Every correction subtracted in PT14 is nonnegative. This exact formula is the missing local allocation of the terminal allowance; merely summing the earlier cycle bound would not provide it.

## 6. The parallel-path addition inequality

For any finite family \(p_j\in[0,1)\) and \(r=\tanh\!\bigl(\sum_j\operatorname{arctanh}p_j\bigr)\),

\[
\boxed{\sum_j\frac{p_j}{1+p_j^2-2p_jr}\le\frac{r}{1-r^2}.}
\tag{PT15}
\]

If all \(p_j=0\), the claim is immediate. Otherwise put \(x_j=\operatorname{arctanh}p_j\), \(X=\sum_jx_j>0\). Hyperbolic identities transform PT15 into

\[
\sum_j\frac{\sinh(2x_j)}{\cosh(X-2x_j)}\le2\sinh X,
\]

or equivalently, for \(N\) paths,

\[
\sum_j\tanh(X-2x_j)\ge(N-2)\tanh X.
\tag{PT16}
\]

There is at most one negative number among \(X-2x_j\). If there is none, each lies in \([0,X]\); concavity of \(\tanh\) there gives \(\tanh t \ge  (t/X)\tanh X\), and summation proves PT16.

If one is negative, write it as \(-a\), with \(0<a\le X\). All the others lie in \([a,X]\), and their sum is \((N-2)X+a\). If \(a<X\), apply the chord lower bound for the concave function \(\tanh\) on \([a,X]\) to each of them. The total coefficient of \(\tanh a\) is exactly one, and the total coefficient of \(\tanh X\) is \(N-2\). Subtracting \(\tanh a\) from the negative argument proves PT16. If \(a=X\), all other \(x_j\) vanish and equality is immediate. The one-path case is also equality.

Summing PT14 and applying PT15 proves PT7 for both terminals. This proves PT1 and PT2. It also closes the weaker CT10 inequalities because the proved rooted bounds are stronger than mere nonnegativity.

More explicitly, if all terms with \(p_j=0\) are omitted, the terminal margin is

\[
v_a^{ab}-\frac r2
=\frac{\nu}{4(1+\nu m)}\left[
\frac{r}{1-r^2}-\sum_j\frac{p_j}{1+p_j^2-2p_jr}
+\sum_j\frac{d_j\,d_{j,1}}{\kappa_j\Delta_j}
\right]\ge0.
\tag{PT17}
\]

This displays the nonnegative parallel-addition margin and the nonnegative corrections from the first edge of each path separately. The last-edge version gives the margin at \(b\).

## 7. Zero edges, direct edges, and scope of the closure

If a path has \(p=0\), then PT5 gives \(c=0\) at every interior vertex. Consequently \(z=0\), \(m=L_a=L_b=0\). Its contribution to PT15 is also zero. Such paths may have components attached to either terminal or isolated internal components; the preceding zero contribution statement does not require those components to be removed.

If \(n=1\) and \(p>0\), there is no interior, so again \(m=L_a=L_b=0\). The formulas remain consistent: \(\mathcal S=d/\eta\) and \(\Delta=d^3/\eta>0\); the two terms on the right of PT14 cancel exactly. Thus direct edges use no interior allowance. No infinite coupling or singular covariance is admitted.

This closes endpoint-source potentials on arbitrary theta and parallel-path blocks, including all observed marginals that retain the two terminals. The all-source cactus theorem still has a stronger source quantifier. Neither PT1 nor PT2 establishes the sign of every entry of \(K^{-1}\), and the inverse-Z and arbitrary-source corrections CT14 and CT15 remain separate questions.

## 8. A degree-two insertion identifies the next all-source inequality

The following algebra gives a short exact interface without claiming an additional closure theorem. Suppose an old ferromagnetic marginal on \(V\) is enlarged by a new spin \(c\) whose conditional mean is \(A \sigma_a+B \sigma_b\), \(A,B\ge 0\). Assume that this enlargement is an actual pair model with the specified old marginal; the required coupling adjustment at \(a,b\) is part of that assumption. Write \(u=A e_a+B e_b\), \(k=(Gu)^{\circ2}\), and

\[
z=K^{-1}k=A^2e_a+B^2e_b+2ABK^{-1}p^{ab},
\qquad s=1-k^TK^{-1}k>0.
\]

When PT1 applies to the old endpoints, \(z\ge 0\). The enlarged squared kernel has inverse

\[
\widetilde K^{-1}=\begin{pmatrix}
K^{-1}+zz^T/s&-z/s\\-z^T/s&1/s
\end{pmatrix}.
\tag{PT18}
\]

For an actual source of old weights \(w\ge 0\) and new weight \(t\ge 0\), put \(\bar w=w+tu\), \(\bar g=G\bar w\), and \(\delta=1-u^TGu>0\). The new source correlation is \(\widetilde g_c=u^T\bar g+\delta t\). Therefore its potential is exactly

\[
\boxed{
\widetilde v_c=\frac{(u^T\bar g+\delta t)^2-z^T\bar g^{\circ2}}s,
\qquad
\widetilde v_V=K^{-1}\bar g^{\circ2}-z\widetilde v_c.
}
\tag{PT19}
\]

For a source supported only on the old vertices, positivity at the inserted vertex would require \((Ag_a+Bg_b)^2\ge z^Tg^{\circ2}\). Even if that holds, the subtraction in the second formula must preserve the old-coordinate signs. Nonnegative regression coefficients alone therefore do not prove all-source heredity. PT19 specifies the additional actual-source inequalities an insertion argument would have to pay; no generic vector counterexample or unsupported full-graph extension is inferred from it.
