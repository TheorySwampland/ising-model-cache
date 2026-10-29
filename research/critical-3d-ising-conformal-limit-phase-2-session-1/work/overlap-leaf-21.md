# Full-record source-leaf transfer through a paid ferromagnetic core

Date: 2026-10-29 UTC. Starting published main and own preceding batch: 32083393201365103a4f30769edec0cf21c25e83. Root AGENTS.md and the unit ENTRY.md were read in full. This is new theorem development in the exploration, without an independent audit or a literature-priority claim.

The exact original full-overlap identities and conditional free-domain law are inherited from AV and its preceding sources. The physical positive source-projection monotonicity is already covered by SD27–SD29 of [overlap-projection-20.md](overlap-projection-20.md). The new theorem controls the complete overlap after simultaneously restoring arbitrarily many source-bearing leaves. Its payment includes a controlled amount of the core response; charging only the physical projection loss would be false even for one edge. Unlike BD-A in [overlap-decoration-18.md](overlap-decoration-18.md), this transfer allows an arbitrary paid ferromagnetic core and assumes no bound on a leaf coupling or on their sum. Every leaf overlap remains observed.

The universal moment consequences in Section 7 are the root contributor's companion results in [overlap-moment-21.md](overlap-moment-21.md), obtained from AV21–AV23 and pinned GHS. They are used with their full-overlap scope, without a signed marked-kernel comparison or a partial-channel convexity claim.

## 1. Model, source projection, and the theorem

Let \(H_0=(V_0,E_0)\) be an arbitrary finite free zero-field ferromagnetic pair-Ising graph. Attach a finite set of new leaves \(\mathcal L\). Leaf \(\ell\) has a unique core neighbor \(v_\ell\) and coupling \(J_\ell\in[0,\infty)\), finite but otherwise unrestricted. No edges join two new leaves. Put
\[
\theta_\ell=\tanh J_\ell,\qquad
s_\ell=1-\theta_\ell^2,\qquad d_\ell=1+\theta_\ell^2.
\]
The original positive source and its exact retained-spin projection are
\[
X=\sum_{v\in V_0}w_v\sigma_v+\sum_{\ell\in\mathcal L}b_\ell\sigma_\ell,
\qquad w_v,b_\ell\ge0,
\]
\[
Z=E[X\mid\sigma_{V_0}]
=\sum_{v\in V_0}a_v\sigma_v,\qquad
a_v=w_v+\sum_{\ell:v_\ell=v}t_\ell,\qquad t_\ell=b_\ell\theta_\ell.
\tag{LD1}
\]
The core marginal is exactly its original Ising law. Summing a pendant spin contributes a spin-independent factor at its neighbor.

For a source \(Y\) in its specified original graph, write
\[
C_Y=EY^2,\quad F_Y=-\tfrac12\kappa_4(Y),\quad
T_Y(q)=E[YY'\mid q],\quad M_Y(q)=E[Y^2\mid q],\quad
N_Y=ET_Y(q)^2.
\]
For a root \(x\), write
\[
\alpha_x^Y=E[Y\sigma_x],\quad
A_x^Y(q)=E[Y\sigma_x\mid q],\quad
\mathcal T_x^Y=-\kappa_4(Y,Y,Y,\sigma_x),\quad
k_x^Y=E[q_xT_Y(q)A_x^Y(q)].
\tag{LD2}
\]
For \(Y=X\), \(q\) is the full original overlap including every leaf. For \(Y=Z\), it is the full core overlap \(q^0=q|_{V_0}\). These records are kept distinct.

Define
\[
r_\ell=t_\ell^2\frac{s_\ell}{d_\ell},\qquad
\omega_*=\max_{\ell:\theta_\ell>0}\frac{s_\ell}{d_\ell},
\qquad
\Gamma=\frac{\omega_*(2+\omega_*)}{3}.
\tag{LD3}
\]
An empty maximum is assigned zero. Zero-coupling leaves have \(r_\ell=0\) and need no compensation allowance. Positive-coupling leaves with a currently zero source weight are kept in the maximum, so the constant depends only on couplings and applies simultaneously to zero-weight queried roots. One has \(0\le\Gamma\le1\).

### Theorem LD-A: response and all-root mixed transfer

Suppose, for the projected source \(Z\) in the actual core, that
\[
N_Z\le L F_Z,\qquad
k_v^Z\le\frac L2\mathcal T_v^Z\quad(v\in V_0),
\qquad L\ge1.
\]
Set
\[
L_{\rm leaf}=(1+3\Gamma)L-\Gamma\le4L-1.
\]
Then, for the full original source and full original overlap,
\[
\boxed{
N_X\le L_{\rm leaf}F_X,\qquad
k_x^X\le\frac{L_{\rm leaf}}2\mathcal T_x^X
\quad(x\in V_0\cup\mathcal L).
}
\tag{LD4}
\]
The scalar assertion requires only the scalar core assumption; the mixed assertion requires only the corresponding mixed assumptions. Separate scalar and mixed constants can therefore be transferred by the same formula.

The constants are independent of the number of leaves, their placement among core vertices, their source weights, and the largest or total leaf coupling. The core is not required to be a forest or to have a bounded covariance operator. If \(Z=0\), its assumptions are interpreted as the trivial zero identities.

The same-source normalized response satisfies
\[
R_X=\frac{N_X}{C_X^2}\le L_{\rm leaf}\delta_X,
\qquad
\operatorname{Var}\!\left(\frac{M_X}{C_X}\right)
\le(L_{\rm leaf}-1)\delta_X.
\tag{LD5}
\]

## 2. Positive marked coefficients of the actual core response

For the core overlap, let
\[
B_{uv}(q^0)=E[\sigma_u\sigma_v\mid q^0],\qquad
\rho_{uv}(q^0)=q_uB_{uv}(q^0).
\]
The function \(\rho_{uv}\) is globally increasing in \(q^0\). To see this, if both endpoint signs are plus, it is a nonnegative free doubled-domain correlation and increases as its plus domain grows. If both are minus, it is the negative of the corresponding minus-domain correlation and increases as that domain shrinks. If the signs differ, it vanishes. An increasing flip at either endpoint moves from a negative value to zero or from zero to a positive value. Repeated endpoints give \(\rho_{uu}=q_u\), which is increasing as well.

By original replica independence, \(E\rho_{uv}=E[\sigma_u\tau_v]=0\). The actual overlap FKG property LI5 therefore proves
\[
\boxed{\mathscr R_{uv,xy}:=E[\rho_{uv}\rho_{xy}]\ge0.}
\tag{LD6}
\]
This is an entrywise sign statement. The proof uses the actual overlap law and no current-law substitution.

For any nonnegative source \(Z=\sum_v a_v\sigma_v\),
\[
N_Z=\sum_{u,v,x,y}a_ua_va_xa_y\,\mathscr R_{uv,xy}.
\]
Thus its quartic source coefficients are nonnegative. We will also use the stronger inherited actual-domain identity
\[
3N_Z-F_Z=2E(F_+(q^0)+F_-(q^0)).
\tag{LD7}
\]
Every conditional \(F_\pm\) is a free doubled-domain fourth deficit. Its quartic coefficients are nonnegative by the ordinary Lebowitz inequality, including coincident marks. Hence \(3N_Z-F_Z\) also has nonnegative quartic coefficients. This is the coefficient consequence of AV22 recorded in the root's UM companion.

Two exact diagonal-pair identities will be useful:
\[
\mathscr R_{uu,vx}=G_{uv}G_{ux},\qquad
\mathscr R_{uv,uv}=E[B_{uv}^2].
\tag{LD8}
\]
The first follows by the tower property:
\(E[q_u\rho_{vx}]=E[\sigma_u\tau_u\sigma_v\tau_x]\).
All formulas remain valid when physical sites coincide.

## 3. Exact independent leaf records

Sample each original replica by first sampling the entire core and then writing
\[
\sigma_\ell=\varepsilon_\ell\sigma_{v_\ell},
\]
where the edge spins \(\varepsilon_\ell\) are mutually independent, independent of the core, and have means \(\theta_\ell\). The second replica has independent copies \(\varepsilon_\ell'\). Define the leaf-relative overlap and its centered version by
\[
\xi_\ell=q_\ell q_{v_\ell}
=\varepsilon_\ell\varepsilon_\ell',
\qquad
z_\ell=\xi_\ell-\theta_\ell^2.
\]
The \(\xi_\ell\)'s are independent of the complete core experiment and of each other, with
\[
Ez_\ell=0,\qquad Ez_\ell^2=s_\ell d_\ell,\qquad
\mu_\ell:=E[\varepsilon_\ell\mid\xi_\ell]
=\frac{\theta_\ell(1+\xi_\ell)}{d_\ell}
=\theta_\ell+\frac{\theta_\ell}{d_\ell}z_\ell.
\tag{LD9}
\]
Exchange of the replicas gives the same conditional mean for \(\varepsilon_\ell'\). The full original record is exactly equivalent to \((q^0,\xi)\), since each parent overlap is retained.

In this section abbreviate
\[
A_v=A_v^Z(q^0),\qquad
\alpha_v=\alpha_v^Z,\qquad
V_{\rm leaf}=\sum_\ell b_\ell^2s_\ell.
\]
Expanding the source pair and distinguishing a leaf paired with itself from two different labels gives
\[
\begin{aligned}
T_X(q^0,\xi)
={}&T_Z(q^0)
+\sum_\ell z_\ell q_{v_\ell}
\left[
b_\ell^2+
\frac{2b_\ell\theta_\ell}{d_\ell}(A_{v_\ell}-t_\ell)
\right]\\
&+2\sum_{\ell<m}z_\ell z_m
\frac{b_\ell\theta_\ell}{d_\ell}
\frac{b_m\theta_m}{d_m}\,
\rho_{v_\ell v_m}(q^0),
\end{aligned}
\tag{LD10}
\]
and
\[
\begin{aligned}
M_X(q^0,\xi)
={}&M_Z(q^0)+V_{\rm leaf}
+\sum_\ell z_\ell
\frac{2b_\ell\theta_\ell}{d_\ell}(A_{v_\ell}-t_\ell)\\
&+2\sum_{\ell<m}z_\ell z_m
\frac{b_\ell\theta_\ell}{d_\ell}
\frac{b_m\theta_m}{d_m}\,
B_{v_\ell v_m}(q^0).
\end{aligned}
\tag{LD11}
\]
For example, a leaf paired with itself contributes \(b_\ell^2q_{v_\ell}\xi_\ell\) to \(T_X\), but the constant \(b_\ell^2\) to \(M_X\). Distinct leaves have the product of the two conditional means in LD9. This accounts for every term and keeps the true source kernel.

The core conditional correlation matrix has nonnegative entries and unit diagonal. Therefore \(A_{v_\ell}-t_\ell\ge0\) pointwise. Averaging over the independent \(\xi\)'s yields
\[
E[T_X\mid q^0]=T_Z,\qquad
E[M_X\mid q^0]=M_Z+V_{\rm leaf}.
\tag{LD12}
\]
In particular, revealing all core overlaps first has odd innovation budget \(N_Z\) and physical budget \(F_Z\), for the full original source \(X\).

## 4. The exact projection loss and the extra even response

The centered monomials \(z_\ell\) and \(z_\ell z_m\) for different index sets are orthogonal. Squaring LD10–LD11 and using
\(\rho_{uv}^2=B_{uv}^2\) gives
\[
\boxed{
\operatorname{Var}M_X-\operatorname{Var}M_Z
=\mathcal E,
}
\]
\[
\mathcal E
=4\sum_\ell r_\ell E(A_{v_\ell}-t_\ell)^2
+4\sum_{\ell<m}r_\ell r_m E B_{v_\ell v_m}^2
\ge0.
\tag{LD13}
\]
This is exactly the even innovation caused by restoring all leaf records after the core record. No posterior distribution has been replaced.

The linear coefficient of \(T_X\) in LD10 equals the corresponding coefficient of \(M_X\), plus \(b_\ell^2\), with the harmless factor \(q_{v_\ell}\). The quadratic coefficients have identical squares. Consequently
\[
\boxed{
N_X=N_Z+\Delta F+\mathcal E,
}
\tag{LD14}
\]
where
\[
\begin{aligned}
\Delta F
&=\sum_\ell D_\ell,\\
D_\ell
&=b_\ell^4s_\ell d_\ell
+4b_\ell^3\theta_\ell s_\ell(\alpha_{v_\ell}-t_\ell)
\ge0.
\end{aligned}
\tag{LD15}
\]
The inherited physical identity \(F=N-\operatorname{Var}M\), applied to the two specified full-overlap experiments, shows that this \(\Delta F\) is exactly \(F_X-F_Z\).

One may also write
\[
D_\ell
=4b_\ell^3\theta_\ell s_\ell\alpha_{v_\ell}
+b_\ell^4s_\ell(1-3\theta_\ell^2).
\]
This is the ordinary conditional-cumulant expression obtained from the independent edge spins:
their third cumulants are \(-2\theta_\ell s_\ell\) and their fourth cumulants are \(-2s_\ell(1-3\theta_\ell^2)\). The positive form LD15 is preferable for comparison and differentiation.

Since
\[
\alpha_{v_\ell}-t_\ell
=w_{v_\ell}+\sum_{v\ne v_\ell}w_vG_{v_\ell v}
+\sum_{m\ne\ell}t_mG_{v_\ell v_m},
\]
\(\Delta F\) has nonnegative coefficients in all the original nonnegative source weights. Hence its derivative with respect to any original source weight is nonnegative as well.

The physical projection monotonicity in LD15 is a special case of SD27–SD29. The additional result here is the exact complete-record excess \(\mathcal E\) and its uniform payment below.

## 5. A source-label coefficient payment for all leaf records

Regard each original core weight and each projected mean of a positive-coupling leaf as a separate source label. Zero-coupling leaves have no projected label and contribute only to \(\Delta F\). Several labels may occupy the same core site. For a generic label \(a\), let its weight be \(t_a\) and its core location be \(p(a)\); a core label simply has weight \(w_v\). For a leaf label set
\[
\omega_a=s_a/d_a;
\]
for a core label set \(\omega_a=0\). Then \(r_a=\omega_at_a^2\), and
\[
A_{p(a)}-t_a
=\sum_{b\ne a}t_bB_{p(a)p(b)}.
\]
The quartic polynomial \(\mathcal E\) in LD13 has nonnegative coefficients.

### Lemma LD-B: compensated coefficient comparison

Coefficientwise in these independent nonnegative source labels,
\[
\boxed{
\mathcal E\le\Gamma(3N_Z-F_Z).
}
\tag{LD16}
\]

**Proof.** A nonzero monomial of \(\mathcal E\) has one of two label-multiplicity patterns.

If the labels are \(a,a,b,c\), with \(a,b,c\) distinct, its coefficient in \(\mathcal E\) is
\[
8\omega_a\,\mathscr R_{p(a)p(b),p(a)p(c)}.
\]
Its coefficient in \(N_Z\) is
\[
4\mathscr R_{p(a)p(a),p(b)p(c)}
+8\mathscr R_{p(a)p(b),p(a)p(c)}.
\]
Its coefficient in \(F_Z\) is
\(12G_{p(a)p(b)}G_{p(a)p(c)}\).
Using LD8, its coefficient in \(3N_Z-F_Z\) is therefore exactly
\[
24\mathscr R_{p(a)p(b),p(a)p(c)}.
\]
The desired comparison follows from
\(\omega_a/3\le\omega_*(2+\omega_*)/3=\Gamma\).

If the labels are \(a,a,b,b\), with \(a\ne b\), the coefficient in \(\mathcal E\) is
\[
4(\omega_a+\omega_b+\omega_a\omega_b)\,
\mathscr R_{p(a)p(b),p(a)p(b)}.
\]
The first two terms come from the single-label sum in LD13; the last comes from its pair sum. The coefficients in \(N_Z\) and \(F_Z\) are, respectively,
\[
2G_{p(a)p(b)}^2+
4\mathscr R_{p(a)p(b),p(a)p(b)},
\qquad
6G_{p(a)p(b)}^2.
\]
Thus the coefficient in \(3N_Z-F_Z\) is exactly
\(12\mathscr R_{p(a)p(b),p(a)p(b)}\).
Since
\[
\omega_a+\omega_b+\omega_a\omega_b
\le2\omega_*+\omega_*^2=3\Gamma,
\]
the claimed comparison follows.

Every other label-multiplicity pattern has coefficient zero in \(\mathcal E\). The corresponding coefficients of \(3N_Z-F_Z\) are nonnegative by LD7. This covers coincident physical sites as well as distinct sites, since only the formal source labels were required to be distinct. \(\square\)

In particular, the universal version is \(\mathcal E\le3N_Z-F_Z\). This bounds an entire layer of leaf records at once. It does not sum a fixed loss over the number of added leaves.

## 6. Proof of scalar and all-root transfer

Combining LD14 and LD16 gives
\[
N_X
\le F_X+(1+3\Gamma)N_Z-(1+\Gamma)F_Z.
\tag{LD17}
\]
If \(N_Z\le LF_Z\), then
\[
N_X\le F_X+
\big((1+3\Gamma)L-(1+\Gamma)\big)F_Z.
\]
The bracket is nonnegative when \(L\ge1\). Since \(F_Z\le F_X\), this proves
\(N_X\le L_{\rm leaf}F_X\).

For the mixed assertion, differentiate the proved coefficient inequality LD16, not the scalar response assumption. Couplings and overlap laws do not depend on source weights, so for any original root \(x\),
\[
\partial_{w_x}N_X=4k_x^X,\qquad
\partial_{w_x}F_X=2\mathcal T_x^X.
\]
Here a leaf's source variable is \(b_\ell\). Define the projection coefficient and parent by
\[
\lambda_x=1,\ p(x)=x\quad(x\in V_0),\qquad
\lambda_\ell=\theta_\ell,\ p(\ell)=v_\ell\quad(\ell\in\mathcal L).
\]
Then
\[
\partial_{w_x}N_Z=4\lambda_xk_{p(x)}^Z,\qquad
\partial_{w_x}F_Z=2\lambda_x\mathcal T_{p(x)}^Z.
\]
Nonnegative coefficients of \(\Delta F\) give
\[
\mathcal T_x^X\ge\lambda_x\mathcal T_{p(x)}^Z.
\tag{LD18}
\]
The value of \(\Gamma\) depends only on the fixed leaf couplings. The coefficient inequalities can therefore be differentiated with that same constant, including at zero source weights by polynomial continuity.

Differentiating LD14 and LD16 yields
\[
\boxed{
k_x^X\le
(1+3\Gamma)\lambda_xk_{p(x)}^Z
+\frac12\mathcal T_x^X
-\frac{1+\Gamma}{2}\lambda_x\mathcal T_{p(x)}^Z.
}
\tag{LD19}
\]
Under the core mixed bound, the right side is at most
\[
\frac12\mathcal T_x^X
+\frac{(1+3\Gamma)L-(1+\Gamma)}2
\lambda_x\mathcal T_{p(x)}^Z
\le\frac{L_{\rm leaf}}2\mathcal T_x^X.
\]
The coefficient is nonnegative, so LD18 justifies the last step. No division by \(\theta_\ell\), \(\alpha_x\), or \(\mathcal T_x\) is used. A zero-coupling leaf has \(r_\ell=0\) and obeys the same conclusion directly.

Thus the single stated \(\Gamma\) applies simultaneously to every final root, including zero-weight roots. In particular, the universal constant \(4L-1\) has the all-root scope in LD4.

## 7. Complete rooted consequences from the universal moment closure

The UM companion establishes, on every finite original ferromagnetic graph with its full overlap,
\[
(E(A_x^X)^2)^2
\le\frac32\alpha_x^Xk_x^X
-\frac14\alpha_x^X\mathcal T_x^X,
\]
\[
E(A_x^X)^4\le\frac{3N_X-F_X}{2}.
\tag{LD20}
\]
The first inequality follows from AV21, the positively pinned GHS bound on each root-aligned domain, and Cauchy–Schwarz
\((EA^2)^2\le(EA)(EA^3)\).
For the second, the single-query inequality inside the actual free domain containing \(x\) gives
\(A_x(q)^4\le F_{D_x(q)}\le F_+(q)+F_-(q)\);
then use AV22. These are the root contributor's universal moment deductions.

Consequently Theorem LD-A supplies, for every core or leaf root,
\[
\boxed{
(E(A_x^X)^2)^2
\le\frac{3L_{\rm leaf}-1}{4}\,
\alpha_x^X\mathcal T_x^X,\qquad
\max_xE(A_x^X)^4
\le\frac{3L_{\rm leaf}-1}{2}\,F_X.
}
\tag{LD21}
\]
Thus no separate fourth-norm input for the leaf decorations is required. The inherited ST20 scalar lower bound \((\alpha_x^X)^3\le k_x^X\) remains available. The raw second-moment estimate also bounds \((\operatorname{Var}A_x^X)^2\).

By AV21, the actual annealed rooted doubled-domain cumulant in the final graph satisfies
\[
\boxed{
E_{\nu_x}\mathcal T_x^{D_+,2J}
\le\frac{3L_{\rm leaf}-1}{2}\mathcal T_x^X.
}
\tag{LD22}
\]
This is a paid geometric class for the random-domain comparison requested after AV, with every added leaf record retained.

## 8. The core allowance is necessary

The overlap-identity contributor supplied a useful exact boundary for any attempted payment using only \(F_X-F_Z\). Take a one-edge model with
\[
X=t\sigma_u+w\sigma_x,\qquad
\theta=\tanh J\in(0,1),\qquad
Z=(t+w\theta)\sigma_u.
\]
Writing \(\kappa=\tanh(2J)=2\theta/(1+\theta^2)\), LD13–LD15 specialize to
\[
F_X-F_Z
=4\theta(1-\theta^2)tw^3+(1-\theta^4)w^4,
\]
\[
\boxed{
N_X-N_Z
=(F_X-F_Z)+4\theta(\kappa-\theta)t^2w^2.
}
\tag{LD23}
\]
For fixed \(t>0\) and \(\theta\in(0,1)\), the ratio of the last term to the physical projection loss diverges as \(w\downarrow0\). A uniform inequality charging all restored-record response only to the physical projection loss is therefore false, even on one edge.

Theorem LD-A pays precisely such quadratic mixed terms from the core response polynomial. This allowance is part of the proved mechanism, rather than an artifact of treating leaf records independently.

## 9. Growing collective modes, iteration, and the original-model boundary

The theorem permits a growing covariance eigenvalue without any change to its constant. For example, attach \(m\) leaves of a fixed \(\theta>0\) at one core vertex. Their covariance submatrix has diagonal one and off-diagonal \(\theta^2\), so its constant-vector eigenvalue is
\[
1+(m-1)\theta^2\longrightarrow\infty.
\]
This holds for any surrounding core. The theorem remains uniform in \(m\), and permits sources at all of these leaves and throughout the core. A core family with a paid uniform certificate, such as the inherited bounded-coupling forest or triangle-block class, therefore yields a full-record decorated family with growing collective modes. The new transfer also permits an arbitrary paid cyclic core and arbitrarily strong leaf couplings; it does not require a forest transmission representation.

Repeated leaf-restoration rounds can be applied when the corresponding projected sources and intermediate graphs satisfy the preceding round's conclusions. If round \(j\) uses \(\Gamma_j\), then
\[
L_j-\frac13
=(1+3\Gamma_j)\left(L_{j-1}-\frac13\right),
\]
hence
\[
L_m=\frac13+
\left(L_0-\frac13\right)\prod_{j=1}^m(1+3\Gamma_j).
\tag{LD24}
\]
A fixed number of pruning rounds has a uniform bound independent of their widths. A uniform bound on \(\sum_j\Gamma_j\) also controls this product. No bound independent of an arbitrary number of unrestricted rounds is claimed.

In the compensated reveal formulation of AV, revealing the core first retains its entire original compensation and all possible \(AB=0\) histories. Restoring the leaves adds odd innovation \(\Delta F+\mathcal E\), physical payment \(\Delta F\), and even innovation \(\mathcal E\). LD16 is the additional source-geometric estimate that pays this excess from the already retained core response. It neither discards the cross-flip variation term nor assumes harmonic balance at each leaf reveal.

A cubic-lattice source in a macroscopic interior is not an arbitrary collection of one-contact pendant spins. The nearest unpaid extension is a comparable full-record estimate for two-contact source-bearing regions. Their relative records generally depend on the retained edge overlap, so the independent centered-record orthogonality used in LD10–LD13 cannot be imposed without proof. No original critical-cubic uniform bound, Binder lower bound, or conformal-limit conclusion follows from the present leaf theorem alone.

## 10. Provenance and scope

The original free-domain law, physical response identity, source-label interpretation, and AV annealed domain identities are inherited. SD already proves the physical projection monotonicity in this setting; it does not by itself pay the complete leaf-record response. BD already treats distributed rooted attachments over its transmitted forest, using full rooted block certificates. The present proof instead uses independent pendant-edge records over an arbitrary paid core and proves an explicit complete-record compensation polynomial.

The signal contributor derived the leaf-record expansion, exact nonnegative excess, coefficient payment, all-root transfer, and iteration. Global monotonicity of \(\rho_{ab}\) and its nonnegative marked coefficients were reached jointly with the root contributor. The root contributor supplied the universal coefficient positivity of \(3N-F\), the moment closure used in Section 7, and its companion manuscript. The overlap-identity contributor supplied the one-edge gap-only obstruction in Section 8. These are coordinated theorem developments, not independent audits. No numerical scans, unproved current-law identification, signed marked-kernel order, or partial-record convexity is used.
