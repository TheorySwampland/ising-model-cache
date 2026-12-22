# Cubic rooted response and source concentration on block trees

Twenty-second exploration batch for phase-2-session-1. Starting main: 32083393201365103a4f30769edec0cf21c25e83. Root AGENTS.md and ENTRY.md were reread in full. This is author theorem development in the continuing exploration, without an independent audit or a literature-priority claim.

This note proves a full-original-overlap theorem for positive sources carried by a controlled number of blocks, including arbitrarily long source-bearing cycles. The number and depth of intervening source-free blocks do not enter the constant. A source-profile version can remain uniform for an unbounded number of active blocks under an explicit concentration condition.

The proof uses cubic positive-source convexity of the rooted response, derived from the actual-domain identity AV21 and the inherited fixed-pair physical cumulant positivity. It retains all original source spins and every original overlap coordinate. It also records an exact obstruction to paying the interior response solely by the physical projection loss SD27.

## 1. Original quantities and the concentration theorem

Work on a finite free zero-field ferromagnetic pair-Ising graph \(G\), with arbitrary finite nonnegative couplings. For a nonnegative linear source \(X=\sum_xw_x\sigma_x\), define

\[
\begin{gathered}
C=EX^2,\qquad F=-\tfrac12\kappa_4(X),\qquad
q_x=\sigma_x\tau_x,\qquad T(q)=E[XX'\mid q],\qquad N=ET^2,\\
A_u(q)=E[X\sigma_u\mid q],\qquad
\alpha_u=EX\sigma_u,\qquad
\mathcal T_u(X)=-\kappa_4(X,X,X,\sigma_u),\\
k_u(X)=E[q_uT(q)A_u(q)],\qquad
\mathcal H_u(X)=3k_u(X)-\tfrac12\mathcal T_u(X).
\end{gathered}
\tag{BC1}
\]

Every expectation uses the complete original overlap \(q\). The source weights do not change the spin or overlap law.

Decompose the actual source exactly as \(X=\sum_{r=1}^mX_r\), with nonnegative linear sources \(X_r\ne0\). Source supports may overlap if their weights are split explicitly. Assume that each component has an all-root full-record certificate on this same graph:

\[
k_u(X_r)\le K_r\mathcal T_u(X_r)\quad\text{for every original vertex }u,
\qquad K_r\ge\tfrac12.
\tag{BC2}
\]

The lower restriction on \(K_r\) may always be imposed by enlarging a paid constant. All block classes used below already have it.

Set

\[
\gamma_r=3K_r-\tfrac12,\qquad
\Gamma=\left(\sum_{r=1}^m\sqrt{\gamma_r}\right)^2,\qquad
L=\frac{1+2\Gamma}{3}.
\tag{BC3}
\]

### Theorem BC-A

Under BC2, the complete original experiment obeys

\[
\boxed{
\begin{gathered}
\alpha_u^3\le k_u(X)\le\tfrac L2\,\mathcal T_u(X)
\quad\text{for every original root }u,\\
N\le LF,\\
(\operatorname{Var}A_u)^2\le(EA_u^2)^2
\le\tfrac{\Gamma}{2}\,\alpha_u\mathcal T_u(X),\\
\max_uEA_u^4\le\Gamma F.
\end{gathered}
}
\tag{BC4}
\]

For a common component constant \(K\), this gives

\[
\boxed{
L=m^2(2K-\tfrac13)+\tfrac13\le2Km^2.
}
\tag{BC5}
\]

The hypothesis can be paid locally on active source carriers. Suppose \(X_r\) is supported in a connected induced subgraph \(B_r\) such that each connected component outside \(B_r\) meets it at at most one vertex. If the isolated block has the mixed bound BC2 at every vertex in \(B_r\), Section 4 proves BC2 at every vertex of the original graph with exactly the same constant. Thus arbitrarily many source-free connecting blocks, of arbitrary sizes and coupling strengths, produce no additional factor.

For a block tree, each ordinary biconnected block has this attachment property. A two-terminal block inserted on an edge of a backbone forest does too: the outside components at its two terminals are distinct. More general singly attached source carriers can also be used.

## 2. Cubic convexity and positive-source Minkowski

The actual relative-overlap identity AV21 is

\[
\mathcal H_u(X)
=E_{\nu_u}\!\left[
-\kappa_4^{D_+(q),\,2J}
(X_{D_+},X_{D_+},X_{D_+},\sigma_u)
\right]\ge0,
\tag{BC6}
\]

where \(\nu_u\) is the original overlap law conditioned on \(q_u=+1\), and \(D_+(q)\) is the root-aligned induced domain. This law depends on the original graph, not on the source weights. The domain source is the restriction of the original source. This is not an independent original-current experiment.

For a positive linear source \(W\) and signed linear direction \(H\), the inherited fixed-pair cumulant positivity gives

\[
\frac{d^2}{dt^2}\mathcal T_u(W+tH)\bigg|_{t=0}
=-6\kappa_4(H,H,W,\sigma_u)\ge0
\]

whenever the source path remains in the nonnegative cone. Indeed, contract the fixed-pair physical cumulant matrices with the positive coefficients of \(W\), retaining the signed coefficients of \(H\) in their two matrix slots. Therefore \(\mathcal T_u\) is convex on that cone. This also holds for each free conditional-domain rooted cumulant in BC6.

Restriction to a domain is linear, and \(\nu_u\) is source independent. Consequently \(\mathcal H_u\) is convex. The exact identity \(3k_u=\mathcal T_u/2+\mathcal H_u\) then makes \(k_u\) convex as well. Both functions are nonnegative homogeneous cubics on the positive source cone. Their degree-one gauges satisfy

\[
\boxed{
\begin{aligned}
k_u(X+Y)^{1/3}&\le k_u(X)^{1/3}+k_u(Y)^{1/3},\\
\mathcal H_u(X+Y)^{1/3}
&\le\mathcal H_u(X)^{1/3}+\mathcal H_u(Y)^{1/3}
\qquad(X,Y\ge0).
\end{aligned}
}
\tag{BC7}
\]

To see this directly, let \(P\) be either cubic and put \(a=P(X)^{1/3}\), \(b=P(Y)^{1/3}\). For \(a,b>0\), the vectors \(X/a\), \(Y/b\) lie in the convex unit sublevel set. Their convex combination \((X+Y)/(a+b)\) also lies there. Zero cases follow by continuity, for example after adding an arbitrarily small positive source at the root.

This is positive-source convexity and subadditivity. No signed-source norm or fixed-mark overlap-matrix positivity is asserted. The fixed-pair positivity used in the proof concerns the inherited physical cumulants.

## 3. Combining the component certificates

Let \(\tau_{ur}=\mathcal T_u(X_r)\ge0\). By BC2,
\(\mathcal H_u(X_r)\le\gamma_r\tau_{ur}\).
Cubic Minkowski gives

\[
\mathcal H_u(X)
\le\left(\sum_r(\gamma_r\tau_{ur})^{1/3}\right)^3
\le\left(\sum_r\sqrt{\gamma_r}\right)^2\sum_r\tau_{ur}.
\tag{BC8}
\]

The second inequality is Hölder with exponents \(3/2\) and \(3\). Repeated-label Lebowitz makes every coefficient of the positive-source cubic \(\mathcal T_u\) nonnegative. Thus

\[
\mathcal T_u(X)=\mathcal T_u\!\left(\sum_rX_r\right)
\ge\sum_r\mathcal T_u(X_r).
\]

This also holds when the sources share vertices. BC8 proves
\(\mathcal H_u(X)\le\Gamma\mathcal T_u(X)\), hence
\(k_u(X)\le(1+2\Gamma)\mathcal T_u(X)/6=L\mathcal T_u(X)/2\).

The exact full-record contraction identities are

\[
T(q)=\sum_uw_uq_uA_u(q),\qquad
N=\sum_uw_uk_u(X),\qquad
\sum_uw_u\mathcal T_u(X)=2F.
\tag{BC9}
\]

They give \(N\le LF\). The inherited ST20a lower bound is \(k_u\ge\alpha_u^3\).

The current joint UM7–UM9 closure gives, on every original graph,

\[
(EA_u^2)^2\le\tfrac32\alpha_uk_u-\tfrac14\alpha_u\mathcal T_u,
\qquad
\max_uEA_u^4\le\tfrac12(3N-F).
\]

Substituting \(L=(1+2\Gamma)/3\) gives the last two bounds in BC4. This completes the proof of Theorem BC-A.

### 3.1. A source-profile improvement

The count bound need not be used when the rooted component profiles are available. Define

\[
\Gamma_{\rm prof}
=\sup_{\substack{u\\\sum_r\tau_{ur}>0}}
\frac{\left(\sum_r(\gamma_r\tau_{ur})^{1/3}\right)^3}
{\sum_r\tau_{ur}}.
\tag{BC10}
\]

Roots with all \(\tau_{ur}=0\) contribute zero: BC7 then gives \(k_u(X)=0\). The same proof gives every conclusion of BC4 with
\(\Gamma_{\rm prof}\) in place of \(\Gamma\), and
\(L_{\rm prof}=(1+2\Gamma_{\rm prof})/3\).
Because \(\gamma_r\ge1\), any nonzero profile has ratio at least one; there is no negative or subunit response constant. Hölder gives
\(\Gamma_{\rm prof}\le\Gamma\).

For a concrete sufficient concentration condition, suppose \(\gamma_r\le\gamma\), and at every root the nonzero \(\tau_{ur}\), sorted decreasingly, obey

\[
\tau_{u,(j)}\le q^{3(j-1)}\tau_{u,(1)}
\quad\text{for a fixed }0\le q<1.
\]

Then summing the cube roots and retaining the largest term in the denominator gives

\[
\boxed{\Gamma_{\rm prof}\le\gamma(1-q)^{-3}.}
\tag{BC11}
\]

This permits a uniform full-record theorem with an unbounded number of active carriers when the stated source profiles are concentrated. It is a condition on the original rooted component deficits, not a consequence of bounded local couplings alone.

## 4. Exact transport from an isolated carrier to every original root

Fix one source \(Y\) supported in a carrier \(B\) with the attachment property of Section 1. For this component source, all other vertices have zero source weight, while the original Gibbs law and all original overlap coordinates remain unchanged.

Zero-field spin-flip symmetry makes the partition factor of a one-vertex attached component independent of its attachment spin. The original marginal on \(B\) is therefore its isolated free law. At fixed full overlap the same fact holds in the equal-sign conditional Ising graph. Consequently the source product response \(T_Y(q)\) and \(A_v(Y;q)\) for \(v\in B\) depend only on \(q_B\), with exactly their isolated-block values. The full \(F(Y)\) and \(N(Y)\) equal their isolated-block quantities. This is the original articulation pruning of LI14, applied to the component source.

Now let \(u\notin B\), and suppose its outside component attaches to \(B\) at \(v\). The exact conditional correlation factorization at the articulation gives

\[
A_u(Y;q)=B_{uv}^{\rm out}(q)\,A_v(Y;q_B),
\qquad
q_uq_vB_{uv}^{\rm out}=B_{uv}^{\rm out}.
\]

The outside factor is a function of the relative overlaps \(q_xq_v\) in that component. Those relative records are independent of the entire two-replica block configuration: sample each outside component pinned at its attachment spin and use zero-field spin-flip symmetry in each replica. Thus

\[
\boxed{
\begin{gathered}
\alpha_u(Y)=G_{uv}\alpha_v(Y),\qquad
\mathcal T_u(Y)=G_{uv}\mathcal T_v(Y),\\
k_u(Y)=G_{uv}k_v(Y),\qquad
\mathcal H_u(Y)=G_{uv}\mathcal H_v(Y).
\end{gathered}
}
\tag{BC12}
\]

For the mixed identity, use
\(q_u=q_v(q_uq_v)\), independence of the relative outside record, and
\(E[q_uq_vB_{uv}^{\rm out}]=EB_{uv}^{\rm out}=G_{uv}\).
The physical identity follows from conditional independence of the source and the outside root given \(\sigma_v\), together with
\(E[\sigma_u\mid\sigma_v]=G_{uv}\sigma_v\).
If \(u\) is disconnected from the source carrier, all four quantities vanish.

Hence an all-root mixed certificate on the isolated carrier holds at every original root with no extra constant. This includes queried roots inside arbitrary source-free cycles or larger source-free blocks. Their entire overlap records remain present.

Apply this argument separately to each \(X_r\), then use BC7–BC9 on their exact sum \(X\). The cross-source response is controlled by cubic Minkowski; it is not discarded by replacing \(T_X\) with the sum of the \(T_{X_r}\)'s.

## 5. Paid active-block classes

### 5.1. Arbitrarily long cycles

For a free simple cycle with couplings at most \(J_*\), CY12–CY14 give the all-root constant

\[
K_{\rm cyc}=4\Phi_3\big((\tanh J_*)^{1/3}\big),
\qquad
\Phi_3(s)=\frac{1+4s+s^2}{(1-s)^2}.
\tag{BC13}
\]

It is independent of cycle length and permits arbitrary nonnegative weights at every cycle vertex. Thus, if source weight is assigned to at most \(m\) such active cycle blocks, Theorem BC-A gives

\[
L=m^2\!\left[
8\Phi_3\big((\tanh J_*)^{1/3}\big)-\tfrac13
\right]+\tfrac13.
\]

The graph may contain arbitrarily many other source-free blocks, with arbitrary finite couplings and arbitrary depth. All their overlap records are retained.

Free forest carriers with coupling cap \(J_*\) have \(K_{\rm F}=e^{2J_*}/2\) by FT and CY19. A singleton has \(K=1/2\). Mixed active classes use their individual constants in BC3. Other already-paid full-record all-root carriers may be substituted; a partial-record certificate such as SD alone does not supply BC2.

### 5.2. A concrete condition for arbitrary active blocks

Suppose an active finite carrier satisfies
\(G_{uv}\ge g_0>0\) for every pair of its vertices. Let \(S=\sum_xw_x\) be the mass of a positive source in it. Then \(|T(q)|\le S^2\), \(A_u(q)\ge0\), and

\[
k_u\le E[|T|A_u]\le S^2\alpha_u,\qquad
\alpha_u\ge g_0S.
\]

The inherited rooted pinned-GHS bound is
\(\mathcal T_u\ge2\alpha_u^3\). Therefore

\[
\boxed{k_u\le\frac{1}{2g_0^2}\,\mathcal T_u.}
\tag{BC14}
\]

This pays the all-root local input without a conditional covariance bound. One explicit sufficient graph condition is that every pair can be joined inside the carrier by a path of at most \(D\) edges, each with coupling at least \(j_0>0\). GKS under adding the remaining ferromagnetic edges gives
\(G_{uv}\ge(\tanh j_0)^D\).
Thus uniformly bounded such path data give a uniform \(g_0\). No upper coupling bound is needed for this particular local condition.

For \(m\) active carriers with this common \(g_0\),

\[
L=m^2(g_0^{-2}-\tfrac13)+\tfrac13\le m^2g_0^{-2}.
\]

This is a full-record theorem for arbitrary active cyclic blocks under the stated local condition and source-count/profile condition. It does not remove the need to control the number or profile of active carriers.

## 6. Physical consequences and bounded extra coupling

For the full original overlap, put
\(r=T/C\), \(m_X=E[X^2/C\mid q]\), \(\delta=F/C^2\).
Write \(\mathcal I_{\rm full}=E[r^2/m_X]\), with the ratio zero when \(m_X=0\).
The actual identity \(Er^2-\operatorname{Var}m_X=\delta\) and BC4 give

\[
\boxed{
\operatorname{Var}m_X\le(L-1)\delta,\qquad
\mathcal I_{\rm full}\le\min\{1,\sqrt{L\delta}\},\qquad
\delta\ge\mathcal A_I/L
}
\tag{BC15}
\]

for any original observation set \(I\) with its original squared-correlation allocation. No interior observations have been removed. The constant may be the profile improvement of BC10.

Partial coordinate records containing a queried root inherit its mixed upper bound by ST20a and raw moment bounds by Jensen. The current UM19–UM21 all-label and Gaussian coarsening results further transfer the full upper bounds to genuine noisy overlap channels; it does not turn BC15 into a proved positive odd/even contrast at a fixed Gaussian strength.

If arbitrary ferromagnetic edge couplings are subsequently increased by total mass \(S\), the current scalar recurrence UM16–UM18 gives

\[
\boxed{
N_{\rm final}\le
L\exp\!\big((2+4\sqrt6)S\big)\,F_{\rm final}.
}
\tag{BC16}
\]

All final quantities use the final original law and the same source. This preserves a scalar full-response certificate and its UM fourth-norm consequence. The block-transport proof does not assert preservation of the all-root mixed certificate after arbitrary cross-coupling insertions.

## 7. Exact boundary of projection-loss-only payment

The new SD physical loss is nonnegative, but it cannot by itself pay the change in full source response. This fails even when both responses use exactly the same full original overlap.

Take one original ferromagnetic edge \(u-x\), with
\(\theta=\tanh J\in(0,1)\) and
\(\kappa=\tanh(2J)=2\theta/(1+\theta^2)\).
Let

\[
X=t\sigma_u+w\sigma_x,\qquad
t>0,\quad w>0,\qquad
Z=E[X\mid\sigma_u]=(t+w\theta)\sigma_u.
\]

Write \(\xi=q_uq_x\), \(b=\kappa1_{\{\xi=+1\}}\). Then
\(E\xi=\theta^2\), \(Eb=\theta\), and
\(\operatorname{Var}b=\theta(\kappa-\theta)\). Under the full pair record,

\[
T_X=q_u(t^2+w^2\xi+2twb),\qquad
T_Z=q_u(t+w\theta)^2.
\]

The exact physical difference is

\[
\boxed{
F_X-F_Z
=4\theta(1-\theta^2)tw^3+(1-\theta^4)w^4.
}
\tag{BC17}
\]

Meanwhile \(T_Z=E[T_X\mid q_u]\), so the excess is an actual orthogonal projection energy:

\[
\boxed{
\begin{aligned}
N_X-N_Z
&=E[(T_X-T_Z)^2]\\
&=(F_X-F_Z)+4\theta(\kappa-\theta)t^2w^2.
\end{aligned}
}
\tag{BC18}
\]

For completeness,
\(\operatorname{Cov}(b,\xi)=\theta(1-\theta^2)\) and
\(\operatorname{Var}\xi=1-\theta^4\); expanding
\(T_X-T_Z=q_u[2tw(b-\theta)+w^2(\xi-\theta^2)]\)
proves BC18.

For fixed \(t>0\) and fixed nonzero finite coupling, the ratio
\((N_X-N_Z)/(F_X-F_Z)\) diverges as \(w\downarrow0\).
Thus no uniform bound of the form
\(N_X-N_Z\le K(F_X-F_Z)\), or
\(E[(T_X-T_Z)^2]\le K(F_X-F_Z)\), is possible.
A multiplicative allowance involving the retained-source response can still work, as in the companion exact source-leaf theorem. This obstruction does not challenge the already paid full forest response theorem.

The same issue explains the limitation of a residual-curvature-only route based on the positive SD27 terms: each of those terms is bounded by a fixed multiple of the physical loss, whereas the full-overlap source-response excess above has a strictly lower source-weight order.

## 8. What remains open and provenance

The new full-record theorem covers a controlled number of active source carriers, or an unbounded number satisfying the explicit rooted-profile concentration condition. Inactive block count, sizes, depth, and couplings do not enter. Longer source-bearing cycles and locally controlled arbitrary active cyclic blocks are included.

It does not establish a count-independent full-record theorem for a diffuse positive source occupying arbitrarily many longer-cycle blocks. Fixed-four-mark localization remains a possible route: only finitely many blocks contain four selected marks, but a scalar finite-edge response bound on such sparse sources does not imply the coefficientwise comparison needed for the full source. Entrywise positivity of the overlap coefficients does not fill that gap by itself.

The cubic convexity argument uses the inherited fixed-pair physical cumulant positivity from the frozen TheorySwampland/ising-model commit ad44e35149b82033b1705c47aabe30227b469c73, unit 3.3.2, work/fourth-cumulant-matrix-and-field-comparison.md, Section 1. AV21 in overlap-balance-20.md supplies the exact actual-domain identity and its proof. The cubic Minkowski application BC7 and its active-source contraction BC8–BC10 are new applications developed here.

The actual all-graph raw and fourth-moment closures and scalar coupling recurrence are the current joint UM7–UM9 and UM16–UM18 in overlap-moment-21.md. Their new derivations were read for this use, not independently reviewed. The isolated-cycle certificate is CY12–CY14 in overlap-block-17.md; the forest certificate retains its FT/CY19 attribution. Articulation pruning is LI14 in overlap-source-18.md, and the nested root lower/coarsening statement is ST20a–ST20b in overlap-triangle-19.md.

The root contributor suggested the full-response source-concentration route using quartic Minkowski and supplied the current UM closure. The overlap-identity contributor developed cubic rooted/phase Minkowski, its sharper quadratic active-count constant, exact all-root carrier transport, the source-profile form, and the analytic projection-loss obstruction. The source-leaf contributor independently obtained the corresponding general leaf excess formula and its multiplicative payment. These are joint research developments, with no independent audit, numerical sweep, surrogate output law, or claim that the original critical cubic problem is solved.

