# A common Green potential and its paid innovation correction

Status: a new uniform estimate in the original Ising law. The target signed potential in [stopped-scale-response](stopped-scale-response.md) can be replaced, up to \(O(r^{-1})\), by the covariance of one common Green-weighted compensated local field. This eliminates its target-dependent killed Green functions and pays every innovation correction used below. It does not prove the positive lower bound for that covariance.

All observables use the same fixed nonnegative far magnetic source \(M=\sum_a w_a\sigma_a\), at fixed \(0<\beta\le\beta_c\), after the free thermodynamic limit. Keep \(F_x,T_x,A_x,\theta_x,B_x,P,Q,K\) from the stopped-response note. In particular \(Q(X,Y)=-\kappa_4(X,Y,M,M)\). A near domain \(\Omega\), its exit vertices, and the local stars used below are disjoint from the far source.

## 1. A local even response costs two crossed gains

For any finite even set \(A\) disjoint from the far source,
\[
0\le\operatorname{Cov}(\sigma_A,M^2)
\le\sum_{\substack{u,v\in A\\u\ne v}}F_uF_v.
\tag{C1}
\]
The upper bound follows from the recursive Gaussian correlation inequality
\[
\langle \sigma_a\,\mathcal P(\sigma)\rangle
\le\sum_zG(a,z)\langle\partial_z\mathcal P(\sigma)\rangle
\tag{C2}
\]
for polynomials with nonnegative coefficients. This is Newman's Gaussian inequality, reproduced and proved in [Brydges–Fröhlich–Spencer, §5, (5.2), (5.5)–(5.7)](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1981-2002/P_81_44/P_81_44_web.pdf); the original is [Newman, *Gaussian correlation inequalities for ferromagnets*, 1975](https://doi.org/10.1007/BF00538350). Here it is applied only to square-free spin monomials in the ordinary zero-field ferromagnetic Ising law.

For distinct far sites \(a,b\), apply (C2) with \(\mathcal P=\sigma_b\sigma_A\):
\[
\langle\sigma_a\sigma_b\sigma_A\rangle
\le G(a,b)\langle\sigma_A\rangle
+\sum_{u\in A}G(a,u)\langle\sigma_b\sigma_{A\setminus\{u\}}\rangle.
\]
Subtract the first term and apply (C2) once more to the remaining correlation, with the singled-out spin \(b\):
\[
\operatorname{Cov}(\sigma_A,\sigma_a\sigma_b)
\le\sum_{\substack{u,v\in A\\u\ne v}}
G(a,u)G(b,v)\langle\sigma_{A\setminus\{u,v\}}\rangle
\le\sum_{u\ne v}G(a,u)G(b,v).
\]
For \(a=b\) the covariance is zero. Sum with \(w_aw_b\ge0\); GKS supplies the lower bound. This proves (C1). The finite-volume inequalities pass to the specified free state.

Consequently, if \(f\) is any bounded even function of a fixed finite spin set \(S\), its finite Walsh expansion gives
\[
|\operatorname{Cov}(f,M^2)|
\le
\sum_{\substack{A\subset S\\|A|\ {\rm even}}}
|\widehat f_A|
\sum_{\substack{u,v\in A\\u\ne v}}F_uF_v
\le C_{|S|}\|f\|_\infty
\left(\max_{u\in S}F_u\right)^2.
\tag{C3}
\]
One can use \(\sum_A|\widehat f_A|\le2^{|S|/2}\|f\|_\infty\); no sign is assigned to a Walsh coefficient.

There is a useful fixed-\(\beta\) version independent of SQ input. For nearest neighbors \(x,z\), GKS gives
\[
G(x,a)\ge G(x,z)G(z,a)\ge\tanh(\beta)\,G(z,a).
\]
Thus \(F_x\ge\tanh(\beta)F_z\), and the reversed inequality follows by interchanging \(x,z\). Iteration compares responses at any bounded lattice distance. In particular, for
\[
t_x:=\operatorname{Cov}(A_x,M^2),\qquad A_x=1-T_x^2,
\]
(C3) yields
\[
\boxed{\qquad |t_x|\le C_\beta F_x^2.\qquad}
\tag{C4}
\]
This proves a magnitude bound, not the sign of \(t_x\). The same argument bounds any fixed local even innovation correction after division by the corresponding nearby crossed gains.

## 2. Removing the target puncture costs only \(O(r^{-1})\)

Let \(\mu\) be a probability array on an inner \(r\)-cell, with \(\|\mu\|_\infty\le Ar^{-3}\), and use its buffered domain \(\Omega\). Assume the inherited SQ comparison \(c_{xz}=F_xF_z\asymp h_R^2\) holds on \(\Omega\) and all its exit edges. Write
\[
G=(I-P_\Omega)^{-1},\qquad
\nu=G^{\mathsf T}\mu.
\tag{C5}
\]
Thus \(\nu_x\) is the expected occupation count at \(x\), averaged over the initial law \(\mu\), before exit from \(\Omega\). It is nonnegative and does not depend on a second near label \(y\).

Let \(\omega\) be the corresponding exit law on \(\partial^+\Omega\), of total mass one, and put
\[
U=\sum_x\frac{\mu_x}{F_x}\sigma_x,\qquad
U_{\rm out}=\sum_{z\in\partial^+\Omega}\frac{\omega_z}{F_z}\sigma_z.
\tag{C6}
\]
Both have crossed gain one to the same \(M\). Set
\[
D_{\rm in}=\frac{Q(U,U)}2,\qquad
A_0=\frac{Q(U_{\rm out},U)}2,\qquad
N_0=D_{\rm in}-A_0.
\tag{C7}
\]
The \(N\) of the stopped-response note instead stops its first walk on hitting \(y\) or exiting \(\Omega\). Then
\[
\boxed{\qquad 0\le N_0-N\le H\le C/r.\qquad}
\tag{C8}
\]

To prove the first two inequalities, fix \(x,y\) and let
\[
d_y=E_y[K_{X_{\tau_{\partial}},y}],\qquad 0\le d_y\le1,
\]
where \(\tau_\partial\) is the full exit time. The strong Markov property at the first hit of \(y\), before exit, gives
\[
E_x[K_{X_{\tau_\partial},y}]
=
E_x[K_{X_\tau,y};X_\tau\notin\Omega]+H_y(x)d_y.
\]
Hence, after averaging \(\mu_x\mu_y\),
\[
N_0-N=\sum_{x,y}\mu_x\mu_yH_y(x)(1-d_y).
\tag{C9}
\]
The last bound in (C8) is the already proved [contact bound](contact-bound.md). It remains valid for every cell in the common parent partition, and therefore for their uniform average.

This replacement changes neither the physical spin law nor the far-source normalization. Its benefit is one common occupation measure \(\nu\) for all near \(y\).

## 3. The remaining innovation contact is also \(O(r^{-1})\)

Define the local conditional innovation and its Green average by
\[
\xi_x=\sigma_x-T_x,\qquad
\Xi_G=\sum_{x\in\Omega}\frac{\nu_x}{F_x}\xi_x,\qquad
B_G=\sum_{x\in\Omega}\frac{\nu_x}{F_x}B_x.
\tag{C10}
\]
Both have zero covariance with \(M\). Since
\[
\frac{\sigma_x-\theta_x\sum_{z\sim x}\sigma_z}{F_x}
=
\frac{\sigma_x}{F_x}-\sum_zP(x,z)\frac{\sigma_z}{F_z},
\]
the occupation identity, including the exit terms, gives the exact observable equality
\[
\boxed{\qquad U-U_{\rm out}=\Xi_G+B_G.\qquad}
\tag{C11}
\]
This is not an equality only after expectation.

The innovation \(\xi_x\) has conditional mean zero given all spins other than \(x\). Thus, because the far source omits \(x\),
\[
Q(\xi_x,\sigma_y)=
-{\bf1}_{\{x=y\}}\operatorname{Cov}(A_x,M^2)
=-{\bf1}_{\{x=y\}}t_x.
\tag{C12}
\]
For \(y=x\), this uses \(E[\xi_x\sigma_x\mid\sigma_{\{x\}^c}]=A_x\); for \(y\ne x\), both terms in the covariance vanish by conditioning. Define
\[
d(\mu)=\sum_{x\in\Omega}
\mu_x\nu_x\frac{t_x}{2F_x^2}.
\tag{C13}
\]
Equations (C7), (C11), and (C12) yield
\[
N_0=-\frac12\operatorname{Cov}(B_GU,M^2)-d(\mu).
\tag{C14}
\]
The innovation contribution is now completely controlled:
\[
\boxed{\qquad |d(\mu)|\le C_\beta/r.\qquad}
\tag{C15}
\]

Indeed (C4) bounds the normalized \(t_x\), so it remains to bound
\(\sum_x\mu_x\nu_x=\mu^{\mathsf T}G\mu\).
Let \(L_c\) be the killed conductance Laplacian and \(m_x=F_xH_x\). Then \(G=L_c^{-1}\operatorname{diag}(m)\). Since \(m_x\asymp h_R^2\) and \(L_c\succeq c h_R^2L_0\), entrywise nonnegativity and quadratic-form comparison give
\[
\mu^{\mathsf T}G\mu
\le C h_R^2\langle\mu,L_c^{-1}\mu\rangle
\le C\langle\mu,L_0^{-1}\mu\rangle
\le C/r.
\tag{C16}
\]
The final estimate is exactly the three-dimensional Fourier low/high-frequency calculation in the contact-bound proof: use \(|\widehat\mu|\le1\) below \(r^{-1}\), and Plancherel together with \(\|\mu\|_\infty\le Ar^{-3}\) above it.

Combining (C8), (C14), and (C15) proves the new common-potential formula
\[
\boxed{\qquad
N(r,R)=-\frac12\operatorname{Cov}(B_GU,M_R^2)+O(r^{-1}).
\qquad}
\tag{C17}
\]
The constant is uniform on the inherited SQ geometry. At \(r=\rho R\), \(\rho>0\) fixed, all displayed correction terms vanish. No target-dependent punctured Green kernel remains. For the physical parent-cell construction, perform (C5)–(C17) in each cell's own threefold buffer and then average uniformly over cells. The same error bound survives; the far source remains common to every cell.

## 4. What happens to a proposed positive two-walk contact source

The sparse innovation calculation in [averaged-potential-draft](innovation-correction.md) can be dressed by these same Green weights without taking absolute values. Let
\[
E_{xy}=\frac{Q(\xi_x,\xi_y)}{2F_xF_y}.
\]
The innovation covariance is supported on equal or adjacent sites. Nevertheless it is not covered by the DSS positivity theorem for linear spin sources.

Put \(R_U=U-U_{\rm out}\). From (C11)–(C12),
\[
\frac{Q(R_U,R_U)}2
=
\frac{Q(B_G,B_G)}2-\nu^{\mathsf T}E\nu-2d(\mu).
\]
Equivalently,
\[
\boxed{\qquad
\frac{Q(R_U,R_U)}2
=
-\frac12\operatorname{Cov}(B_G^2-\Xi_G^2,M_R^2)
+O(r^{-1}).
\qquad}
\tag{C18}
\]
DSS gives a sign to the full left side, since \(R_U\) is linear in the spins. It supplies no separate sign to either square on the right.

This is an exact cancellation relevant to the attempted intersection argument. The double-Green dressing of the local innovation term cannot be added as an independent positive interaction. It comes with the opposite innovation term inside the compensated \(B_G\) response, and the remaining single-Green source-contact term is only \(O(r^{-1})\). The finite-range support of \(E\) by itself does not license replacing its entries by positive overlap weights of two independent walks. The companion sparse-correction proof gives actual finite Ising sign obstructions; no auxiliary field is substituted here.

One can also see the distinction directly in source space:
\[
N_0=\frac12\left(
\frac{Q(U,U)}2-\frac{Q(U_{\rm out},U_{\rm out})}2
+\frac{Q(R_U,R_U)}2
\right).
\tag{C19}
\]
Thus the nonnegative DSS norm in (C18) is only one term in \(N_0\); the difference of the two positive-source deficits remains. There is no monotonicity statement between these source shapes in (C19).

## 5. Remaining critical estimate

The previous sufficient condition on \(N\) can now be tested with one explicit common Green observable per cell, with the left and right sides averaged uniformly over the parent cells as just specified:
\[
-\frac12\operatorname{Cov}(B_GU,M_R^2)
\ge \delta\,\eta_{\rm in}(r,R)+o(1)
\quad\text{on unbounded SQ scales},
\qquad r=\rho R.
\tag{C20}
\]
The target-dependent killing, innovation contact, and all factors of \(F_x\) in this reformulation are paid by (C8) and (C15). The sign and positive magnitude in (C20) are not proved.

Exact criticality is used in (C16) to make the whole macroscopic killed domain comparable to a uniformly elliptic three-dimensional conductance problem, with an unsuppressed physical Wick weight. The local response bound (C4) and the identities are valid at every fixed \(\beta>0\). At fixed \(\beta<\beta_c\), the inherited \(R\gg\xi_\beta\) cutoff still removes the physical weight; none of the unit-gain identities restores it. No assertion about ordered mixtures is made.

The unsuccessful step is now explicit: a critical one-spin flux estimate controls the deterministic occupation measure, whereas a positive two-walk overlap interpretation would need a sign for the compensated square difference in (C18), or for the mixed response in (C20). Sparse conditional innovation and DSS alone do not provide that sign.

