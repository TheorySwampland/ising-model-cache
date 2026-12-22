# Positive magnetic fields, inverse covariance, and a quantitative fractional Hessian

Continuation batch, 2026-10-27 UTC (2026-10-26 America/Los_Angeles).

## Result and relation to prior work

This note gives a quantitative finite-field refinement of an **existing** Phase 1 matrix comparison. For a finite zero-field pairwise Ising ferromagnet, let \(G\) be its zero-field covariance and \(C_h\) its covariance at a nonnegative external field. Then

\[
\boxed{
C_h\preceq
\left(G^{-1}+\operatorname{diag}(\sinh^2 h_i)\right)^{-1}.
}
\tag{I1}
\]

The inverse-covariance increment has an exact positive-semidefinite conditional-covariance remainder. Independent spins saturate (I1), and every interacting graph saturates it for a field supported at a single site.

The source-sensitive version has a useful formulation without a matrix inverse. Let \(X=W_w=\sum_iw_i\sigma_i\), \(w\geq0\), \(V=E_0X^2>0\), \(g=Gw\), and let \(Z=\sum_i z_i\sigma_i\) have arbitrary real coefficients. For every \(t\geq0\),

\[
\boxed{
\operatorname{Var}_0Z-\operatorname{Var}_{tw}Z
\geq
\frac{t^2}{1+\frac32Vt^2}
\sum_i w_i g_i(Gz)_i^2.
}
\tag{I2}
\]

Here the tilted measure is the original law weighted by \(e^{tX}\); the covariance includes its actual mean. The \(t^2\) endpoint of (I2) is the quantitative signed fourth-form inequality already proved in Phase 1. The finite-strength denominator, inverse comparison, and exact magnetic remainder are the development retained here.

Combining (I2) with the complementary Mellin family in [normalization-03.md](normalization-03.md) gives, for \(2<p<4\),

\[
\boxed{
D^2F_p(w)[z,z]\geq
\frac p2\left(\frac{3V}{2}\right)^{(p-4)/2}
\sum_i w_i g_i(Gz)_i^2.
}
\tag{I3}
\]

This pays an explicit positive part of the signed source Hessian at arbitrary source support. All scalar inequalities pass to absolutely summable sources in the prescribed infinite critical free state. Matrix inverses there are taken only on finite recorded coordinate sets containing the changed-field support.

The prior input is the full absolute-field Loewner theorem. Frozen Phase 1 unit 3.3.2 already proves \(C_H\preceq C_g\) for \(H\geq|g|\), its positive-field monotonicity, and the signed fourth-form lower used at the small-field endpoint. A different, thermal inverse flow is already in Phase 1 unit 3. The present derivation credits both below. These are complete author-level arguments, without a separate review or a historical-priority claim. No critical exponent, macroscopic non-Gaussian floor, full-sequence limit, or conformal covariance is proved.

## 1. Finite graph and exact one-coordinate remainder

Let the graph have finitely many vertices, finite nonnegative pair couplings, and external field \(h_i\geq0\). Write

\[
m_i=E_h\sigma_i,\qquad v_i=1-m_i^2,\qquad
C_h(i,j)=\operatorname{Cov}_h(\sigma_i,\sigma_j).
\tag{I4}
\]

Finite couplings and fields give full support, \(v_i>0\), and \(C_h\succ0\). The latter follows because a nonzero linear function of all binary coordinates cannot be constant on the full configuration space.

The inherited positive-field Loewner monotonicity gives

\[
N_i(h):=-\partial_{h_i}C_h\succeq0.
\tag{I5}
\]

Binary differentiation supplies

\[
N_i e_i=2m_i C_h e_i,\qquad
(N_i)_{ii}=2m_i v_i.
\tag{I6}
\]

For instance \(\partial_{h_i}\operatorname{Cov}_h(\sigma_j,\sigma_i)
=-2m_i\operatorname{Cov}_h(\sigma_j,\sigma_i)\), since \(\sigma_i^2=1\). If \(m_i>0\), the Schur inequality for the \(i\)-th row of \(N_i\) gives

\[
N_i\succeq\frac{2m_i}{v_i}
C_h e_i e_i^{\mathsf T}C_h.
\tag{I7}
\]

If \(m_i=0\), the right side is zero and (I5) proves the same conclusion. Congruence by \(C_h^{-1}\) yields

\[
\boxed{\partial_{h_i}C_h^{-1}
\succeq \frac{2m_i}{1-m_i^2}e_ie_i^{\mathsf T}.}
\tag{I8}
\]

There is an exact conditional formula behind the inequality. Order the coordinates as \(i,R\), where \(R\) comprises the remaining vertices. Conditional on \(\sigma_i=\pm1\), let \(\mu_i^\pm\) and \(\Sigma_i^\pm\) be respectively the mean vector and covariance matrix on \(R\), and put

\[
a_i=\tfrac12(\mu_i^+-\mu_i^-),\qquad
p_i=\tfrac12(1+m_i),\qquad
\overline\Sigma_i=p_i\Sigma_i^++(1-p_i)\Sigma_i^-.
\]

These two conditional laws, hence \(a_i,\Sigma_i^\pm\), do not depend on the field \(h_i\) being varied. The law of total covariance gives

\[
C_h=
\begin{pmatrix}
v_i&v_i a_i^{\mathsf T}\\
v_i a_i&\overline\Sigma_i+v_i a_i a_i^{\mathsf T}
\end{pmatrix}.
\tag{I9}
\]

On the graph with vertex \(i\) removed, the conditional fields are \(h_R+J_{iR}\) and \(h_R-J_{iR}\). The first is nonnegative and dominates the absolute value of the second. The inherited absolute-field comparison, applied to these actual conditional graphs, therefore proves

\[
\Sigma_i^--\Sigma_i^+\succeq0.
\tag{I10}
\]

Let a tilde extend an \(R\times R\) matrix by a zero row and column at \(i\). Since \(\partial_{h_i}m_i=v_i\), differentiating (I9) gives the exact identity

\[
N_i=
\frac{2m_i}{v_i}C_h e_i e_i^{\mathsf T}C_h
+\frac{v_i}{2}\widetilde{(\Sigma_i^--\Sigma_i^+)}.
\tag{I11}
\]

Consequently

\[
\boxed{
\partial_{h_i}C_h^{-1}
=\frac{2m_i}{v_i}e_ie_i^{\mathsf T}
+\frac{v_i}{2}C_h^{-1}
\widetilde{(\Sigma_i^--\Sigma_i^+)}
C_h^{-1}.
}
\tag{I12}
\]

Every term in the remainder is an actual conditional covariance at the current field. The subtraction of the two conditional means has already been included in (I9).

## 2. Positive magnetic paths and the explicit diagonal

Let \(\gamma\) be a piecewise continuously differentiable coordinatewise increasing path from \(h^0\) to \(h^1\), with \(0\leq h^0\leq h^1\). Define

\[
d_i[\gamma]=
\int_\gamma \frac{2m_i(h)}{1-m_i(h)^2}\,dh_i.
\tag{I13}
\]

Integrating (I12) gives

\[
C_{h^1}^{-1}-C_{h^0}^{-1}
=\operatorname{diag}(d_i[\gamma])+\mathcal R_\gamma,
\qquad \mathcal R_\gamma\succeq0.
\tag{I14}
\]

The left side is path independent; the allocation between the diagonal and the positive remainder can depend on the path.

At nonnegative fields, \(m_i(h)\geq\tanh h_i\). First set all fields except \(h_i\) to zero: global spin flip gives \(E_{h_ie_i}\sigma_i=\tanh h_i\). Increasing the other fields can only increase that mean, by ferromagnetic covariance nonnegativity. The function \(x\mapsto2x/(1-x^2)\) is increasing on \([0,1)\). Therefore

\[
d_i[\gamma]\geq
\int_{h_i^0}^{h_i^1}\sinh(2u)\,du
=\sinh^2h_i^1-\sinh^2h_i^0.
\tag{I15}
\]

It follows that the corrected inverse covariance itself is monotone:

\[
\boxed{
C_{h^1}^{-1}-\operatorname{diag}(\sinh^2h^1_i)
\succeq
C_{h^0}^{-1}-\operatorname{diag}(\sinh^2h^0_i).
}
\tag{I16}
\]

Taking \(h^0=0\) and reversing the order under positive-definite inversion proves (I1). More generally,

\[
C_{h^1}\preceq
\left(C_{h^0}^{-1}
+\operatorname{diag}(\sinh^2h_i^1-\sinh^2h_i^0)\right)^{-1}.
\tag{I17}
\]

The displayed denominator is automatically positive definite; no small-field condition is needed.

### Two exact equality cases

For independent spins, \(G=I\) and \(C_h=\operatorname{diag}(\operatorname{sech}^2h_i)\), so (I1) is an equality at every field.

For any interacting zero-field graph, apply a field only at \(i\). Even spin expectations are unchanged by this single tilt, while \(m_j=\tanh h_i\,G_{ji}\). Thus

\[
C_{h_ie_i}=G-\tanh^2h_i\,Ge_ie_i^{\mathsf T}G,
\qquad
C_{h_ie_i}^{-1}=G^{-1}+\sinh^2h_i\,e_ie_i^{\mathsf T}.
\tag{I18}
\]

Equivalently, spin flip makes \(\Sigma_i^-=\Sigma_i^+\), so the conditional remainder vanishes along this path. These are exact calibrations of the coefficient in (I1).

## 3. A source-sensitive all-strength estimate

Let \(h=tw\) with \(w\geq0\), \(w\ne0\). Set

\[
X=w\cdot\sigma,\quad V=w^{\mathsf T}Gw,\quad
g_i=E_0(\sigma_iX)=(Gw)_i,\quad
D_w=\operatorname{diag}(w_i g_i).
\tag{I19}
\]

The exact diagonal along this straight path is

\[
d_i(t)=\int_0^t
\frac{2w_i m_i(uw)}{1-m_i(uw)^2}\,du.
\tag{I20}
\]

This retains correlations between the source and its field site, which the field-coordinate bound (I15) alone does not.

Write \(M_w(u)=E_0e^{uX}\). By global spin flip,

\[
m_i(uw)=\frac{E_0[\sigma_i\sinh(uX)]}{M_w(u)}.
\tag{I21}
\]

For \(u\geq0\), every coefficient in the numerator's power series is nonnegative: \(w\geq0\), and every even spin product has nonnegative expectation by GKS. In particular the numerator is at least \(u g_i\). On the positive source ray, the inherited covariance order gives

\[
\frac{d^2}{du^2}\log M_w(u)=\operatorname{Var}_{uw}X\leq V.
\]

Both initial pressure and its first derivative vanish, hence \(M_w(u)\leq e^{Vu^2/2}\). We obtain

\[
m_i(uw)\geq u g_i e^{-Vu^2/2}.
\tag{I22}
\]

Using \(1-m_i^2\leq1\) in (I20) now gives

\[
\boxed{
d_i(t)\geq \zeta_V(t)w_i g_i,\qquad
\zeta_V(t)=\frac{2}{V}(1-e^{-Vt^2/2}).
}
\tag{I23}
\]

Combining (I14) with (I23) proves the source-sensitive inverse comparison

\[
\boxed{
C_{tw}\preceq
\left(G^{-1}+\zeta_V(t)D_w\right)^{-1}.
}
\tag{I24}
\]

Along this same ray, (I15) and (I23) both bound each \(d_i(t)\). Thus their coordinatewise maximum can also be used in (I24). Their sum is not asserted to be a lower bound.

To remove the inverse from a scalar consequence, set \(B=G^{1/2}D_wG^{1/2}\succeq0\). Zero-field spins have \(G_{ii}=1\), so

\[
\operatorname{Tr}B=\sum_iw_i g_i=V,\qquad
0\preceq B\preceq VI.
\tag{I25}
\]

Functional calculus then gives

\[
\begin{aligned}
G-C_{tw}
&\succeq G^{1/2}\{\zeta_V B(I+\zeta_V B)^{-1}\}G^{1/2}\\
&\succeq \frac{\zeta_V(t)}{1+V\zeta_V(t)}\,G D_wG.
\end{aligned}
\tag{I26}
\]

The exact coefficient on the second line is

\[
\frac{2(1-e^{-Vt^2/2})}
{V(3-2e^{-Vt^2/2})}.
\tag{I27}
\]

The elementary inequality \(1-e^{-x}\geq x/(1+x)\), \(x\geq0\), and monotonicity of \(a/(1+Va)\), imply

\[
\frac{\zeta_V(t)}{1+V\zeta_V(t)}
\geq\frac{t^2}{1+\frac32Vt^2}.
\tag{I28}
\]

Evaluating (I26) in an arbitrary signed vector \(z\) proves (I2).

### The small-strength endpoint is inherited

Expanding (I2) at \(t=0\) yields

\[
-\kappa_4(Z,Z,X,X)
\geq2\sum_iw_i(Gw)_i(Gz)_i^2.
\tag{I29}
\]

This is precisely the signed-source lower already present in frozen Phase 1 unit 3.3.2, Section 6. It calibrates the finite-strength bound and is not counted as a new fourth-order inequality.

## 4. Pressure loss and the fractional source Hessian

Let

\[
R_w(t)=\tfrac12Vt^2-\log E_0e^{tX},\qquad
S_w=\sum_iw_i(Gw)_i^3.
\tag{I30}
\]

Then \(R_w(0)=R_w'(0)=0\). Taking \(z=w\) in (I2) and integrating twice proves

\[
\boxed{
R_w(t)\geq
S_w\int_0^t(t-u)\frac{u^2}{1+\frac32Vu^2}\,du.
}
\tag{I31}
\]

The coefficient is positive for every \(t>0\). With \(a=3V/2\), its integral is explicitly

\[
\frac{t^2}{2a}
-\frac{t}{a^{3/2}}\arctan(\sqrt a\,t)
+\frac{\log(1+at^2)}{2a^2}.
\tag{I32}
\]

The expansion starts at \(t^4/12\), consistently with (I29). Formula (I31) remains an original-pressure inequality, with no rescaling of the variance during the tilt.

Now use the family developed in [normalization-03.md](normalization-03.md):

\[
F_p(w)=\frac1{c_p}\int_0^\infty R_w(t)t^{-p-1}\,dt,
\qquad
c_p=-\frac{\pi}{p\sin(\pi p/2)}>0,\quad 2<p<4.
\tag{I33}
\]

That note pays both endpoints and proves the signed Hessian identity

\[
D^2F_p(w)[z,z]=\frac1{c_p}\int_0^\infty
t^{1-p}\{\operatorname{Var}_0Z-\operatorname{Var}_{tw}Z\}\,dt.
\tag{I34}
\]

Applying (I2), all terms are nonnegative and the required scalar integral is

\[
\begin{aligned}
\frac1{c_p}\int_0^\infty\frac{t^{3-p}}{1+at^2}\,dt
&=\frac1{c_p}\frac{-\pi}{2\sin(\pi p/2)}
a^{(p-4)/2}\\
&=\frac p2\,a^{(p-4)/2}.
\end{aligned}
\tag{I35}
\]

This proves (I3), a quantitative contribution to the macroscopic signed Hessian without a new assumption on sixth or higher unintegrated cumulant tensors.

For clarity, define

\[
\mathcal S(w,z)=\sum_i w_i(Gw)_i(Gz)_i^2.
\tag{I36}
\]

On a finite graph with \(w_i>0\) at every vertex, this quadratic form is positive definite in \(z\), since \(G\) is invertible and \(g_i>0\). If the positive source has smaller support, directions whose zero-field covariance with every source site vanishes are allowed to have zero lower bound. Uniform coercivity as the source support grows is not asserted.

### Insertion in the exact smoothing budget

In a translation-invariant state, let \(f_\tau\geq0\) evolve under a finite-rate translation jump generator
\(\partial_\tau f_\tau=\sum_e a_e(T_ef_\tau-f_\tau)\), \(a_e\geq0\).
For \(z_e=T_ef_\tau-f_\tau\) and \(w_{\theta,e}=(1-\theta)f_\tau+\theta T_ef_\tau\), the exact budget in normalization-03 is

\[
-\partial_\tau F_p(f_\tau)=
\sum_e a_e\int_0^1(1-\theta)
D^2F_p(w_{\theta,e})[z_e,z_e]\,d\theta.
\tag{I37}
\]

Translation invariance and the covariance Hilbert-space triangle inequality give
\(V(w_{\theta,e})\leq V(f_\tau)\). Because \((p-4)/2<0\), (I3) implies

\[
\boxed{
-\partial_\tau F_p(f_\tau)\geq
\frac p2\left(\frac{3V(f_\tau)}2\right)^{(p-4)/2}
\sum_e a_e\int_0^1(1-\theta)
\mathcal S(w_{\theta,e},z_e)\,d\theta.
}
\tag{I38}
\]

All \(w_{\theta,e}\) remain nonnegative and every \(z_e\) is the actual signed source difference. A nonzero positive source in the fixed critical state has positive variance. The zero source has identically zero production and is treated separately. Smoothing can lower the original source variance; no variance compensation or recovery of the original pure-power normalization is inferred from (I38).

## 5. Finite records in the prescribed infinite critical state

The matrix statements have a precise infinite-volume use with inverses only on finite recorded coordinate sets.

Take a finite recorded set \(D\) containing every site at which the field is changed. Other nonnegative background fields can be included by finite-volume approximation whenever the resulting tilted state is specified. The direct application here is a field of finite support in \(D\), tilting the prescribed infinite-volume critical free law. Write \(G_D\) and \(C_{h,D}\) for its recorded zero-field and tilted covariance matrices.

In finite free boxes containing \(D\), all arguments above apply. Restrict the conditional vectors and matrices in (I9)--(I12) to the other recorded sites. Conditional comparison remains valid because it is first proved on the entire finite conditional graph and then restricted to its covariance submatrix. It does not require the marginal on \(D\) to be a pairwise Ising model.

The finite-energy property for finitely many sites and finite couplings gives strictly positive probability to every recorded spin pattern in the limiting Gibbs law. Finite field tilts preserve this property. Thus \(G_D,C_{h,D}\succ0\), and convergence of their entries allows inversion and passage of the finite-record inequalities. In particular

\[
C_{h,D}\preceq
\left(G_D^{-1}+\operatorname{diag}_{D}(\sinh^2h_i)\right)^{-1}.
\tag{I39}
\]

The exact conditional remainder also passes: probabilities of \(\sigma_i=\pm1\) are positive, and all recorded observables are bounded. The conditional law retains its unrecorded exterior through the finite-volume limit.

If a changed field site is absent from \(D\), first enlarge \(D\) to contain it. Formula (I12) uses \(e_i\) in the record and does not supply a closed diagonal identity on an arbitrarily smaller record.

For the scalar inequalities (I2), (I3), and (I31), first use finite source and test supports in a common finite record, and pass the boxes to the prescribed critical free state. Then take \(w\geq0\) and \(z\) absolutely summable and truncate their supports. The sources and all fixed real tilts converge by their deterministic bounds. Moreover

\[
\mathcal S(w,z)\leq \|w\|_1^2\|z\|_1^2
\]

because \(|G_{ij}|\leq1\), so absolute convergence passes its sum. The Mellin Hessian passage is paid as in normalization-03: near zero the integrand is \(O(t^{3-p})\), and at infinity deterministic covariance bounds give \(O(t^{1-p})\), locally uniformly in the \(\ell^1\) source and direction norms. This proves the scalar inequalities for the actual fixed critical free state and summable sources.

At each fixed mesh, the Poisson sources used in this unit satisfy these conditions. The bounds do not assert uniformity of their \(\ell^1\) norms as the mesh vanishes.

## 6. What this advances, and the remaining macroscopic cost

The exact magnetic remainder adds a finite-strength budget to positive-field covariance order. It also yields a finite-strength quantitative lower in every signed testing direction, and consequently the explicit fractional-Hessian and smoothing-production bounds (I3), (I38).

The zero-strength rooted fourth-form bound was already known. Keeping its source signal at finite strength does not automatically prevent that signal from vanishing under a macroscopic limit. To illustrate the limitation without assuming an unproved exponent, suppose hypothetically that a smooth normalized three-dimensional source has the expected pure-power estimates

\[
w_i\asymp a^{3-\Delta},\qquad (Gw)_i\asymp a^\Delta
\]

on \(O(a^{-3})\) source sites, with \(\Delta>0\), and bounded nonzero source variance. Then

\[
S_w=\sum_iw_i(Gw)_i^3=O(a^{2\Delta})\longrightarrow0.
\tag{I40}
\]

Thus the explicit lower in (I31) can disappear even in the hoped-for scaling regime. These displayed scaling assumptions are illustrative and are not proved here. A collective, scale-sensitive contribution beyond this rooted signal remains necessary for a uniform non-Gaussian floor.

Likewise, (I38) controls a real smoothing loss but does not prove the original pressure law, a relative angular modulus, or uniqueness of a tangent. The conditional remainder in (I12) identifies a possible additional contribution; no uniform positive lower for that remainder on the actual critical cubic graph has been paid.

The magnetic and thermal flows have distinct parameters. The existing thermal statement is
\((G^{-1}+J)'=G^{-1}TG^{-1}\succeq0\) at zero field under increasing pair couplings. The present corrected inverse is \(C_h^{-1}-\operatorname{diag}(\sinh^2h_i)\), and its path changes the actual external field. Neither supplies the missing low-frequency dispersion.

## 7. Sources and provenance

* [Frozen Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), read in full in this continuation; blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7. Sections 2--3 prove the conditional and full signed absolute-field covariance order; Section 6 proves (I29); Section 7 proves positive-cone fourth-root Minkowski. These are inherited inputs.
* [Frozen Phase 1 unit 3, native-scale-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md), blob 7db1748327847662e001bc7c4babf0a05b32af74. The prior thermal inverse flow and finite-record caution are retained with their original scope.
* [normalization-03.md](normalization-03.md), this continuation: complementary subtracted-pressure Mellin family, signed Hessian, paid tails, and exact smoothing identity. Formula (I3) combines that identity with the finite-strength estimate derived here.
* [normalization-02.md](normalization-02.md) supplies a local conditional-projection presentation of the inherited envelope comparison. Its provenance correction identifies the original Phase 1 theorem.
* GKS spin-product nonnegativity and ferromagnetic covariance nonnegativity are used in their finite pairwise model form, followed by the specified free-volume and deterministic source limits. The prior comparison ultimately uses Ding--Song--Sun, [A new correlation inequality for Ising models with external fields](https://arxiv.org/abs/2107.09243), through the fully derived Phase 1 matrix theorem.

No finite numerical search is a premise of any displayed assertion.
