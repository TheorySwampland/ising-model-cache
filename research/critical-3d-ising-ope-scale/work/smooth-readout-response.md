# Freezing the local field with a smooth fixed far readout

Status: a new quantitative reduction on the inherited critical good scales. Smoothing the **far source**, without assuming regularity or a scaling limit for the spin two-point function, pays the difference between the native weighted walk and a simple-walk representation to order \(\rho^2\). The latter uses one fixed local odd observable, independent of the far readout. Its remaining contact correction is \(O(r^{-1})\). This does not establish the positive nonlinear lower bound.

The main signed target remains (C20) in [common-green-response](common-green-response.md). The present note pays the cost of replacing its source-dependent local compensation and Green kernel; it does not introduce an independently sufficient physical assumption disguised as an error estimate.

## 1. The far source supplies the regularity

Work in the translation-invariant infinite-volume free Ising state, first at fixed \(0<\beta\le\beta_c\). Use the geometry in [stopped-scale-response, §1](stopped-scale-response.md): the near parent is
\[
A_R=[-3R,-2R-1]\times[0,R-1]^2,
\]
and
\[
w_R(a)=\frac{m(a/R)}{S_R},\qquad
S_R=\sum_a m(a/R),\qquad
M_R=\sum_a w_R(a)\sigma_a,
\tag{S1}
\]
where \(m\ge0\) is a fixed nonzero smooth function compactly supported in \((2,3)\times(0,1)^2\). For all large \(R\), \(S_R\asymp R^3\). Put
\[
F_x=\langle\sigma_xM_R\rangle=\sum_a w_R(a)G(x-a).
\]
All buffers, exit neighbors, and one-step shifts of the far support are inside the fixed SQ margins. On the unbounded critical sequence, the inherited input is
\[
c h_R\le G(x-a)\le C h_R,
\qquad c h_R\le F_x\le C h_R
\tag{S2}
\]
for this separated geometry. No derivative estimate for \(G\) is part of the input.

Let
\[
(P_0f)(x)=\frac16\sum_{z\sim x}f(z),\qquad L_0=I-P_0.
\]
Here \(L_0\) is the **normalized** simple-walk Laplacian; the unit-conductance Laplacian used in the contact note is \(6L_0\).

**Smooth-readout estimate.** Uniformly on the enlarged near window,
\[
|F_{x+e}-F_x|\le C h_R/R,
\qquad |(L_0F)_x|\le C h_R/R^2.
\tag{S3}
\]
Indeed translation invariance moves differences onto the deterministic coefficients:
\[
F_{x+e}-F_x
=\sum_a\bigl(w_R(a+e)-w_R(a)\bigr)G(x-a),
\]
and
\[
(L_0F)_x
=-\frac16\sum_{i=1}^3\sum_a
\bigl(w_R(a+e_i)+w_R(a-e_i)-2w_R(a)\bigr)G(x-a).
\]
The coefficient sums in absolute value are at most \(C/R\) and \(C/R^2\), respectively: each summand is \(O(R^{-4})\) or \(O(R^{-5})\), and only \(O(R^3)\) terms occur. Apply the upper bound in (S2). This proves (S3) without differentiating \(G\).

For the native \(H_x=\sum_{z\sim x}F_z\) and \(\theta_x=F_x/H_x\), it follows that
\[
H_x=6F_x+O(h_R/R^2),\qquad
\theta_x=\frac16+O(R^{-2}).
\tag{S4}
\]
The constants in (S2)–(S4) are independent of \(R\) and of \(0<\rho\le1/8\); dependence on the fixed smooth source and the SQ geometry is allowed.

## 2. A fixed local observable and a common simple Green function

Define at every near site
\[
T_x=\tanh\!\left(\beta\sum_{z\sim x}\sigma_z\right),\quad
A_x=1-T_x^2,\quad
\xi_x=\sigma_x-T_x,
\]
\[
\boxed{D_x^0=T_x-\frac16\sum_{z\sim x}\sigma_z.}
\tag{S5}
\]
Unlike \(B_x\) in the native-walk formula, \(D_x^0\) depends only on the fixed physical coupling and the six local spins. In particular, the same observable is used at all \(R\). Conditional expectation at \(x\), which is outside the far support, gives
\[
\langle\xi_xM_R\rangle=0,\qquad
\langle D_x^0M_R\rangle=(L_0F)_x.
\tag{S6}
\]

Fix a positive dyadic \(\rho\le1/8\), and take dyadic \(R\) large enough that \(r=\rho R\) is an integer. For a cell \(\tau\) of side \(r\) let \(\Omega\) be its concentric threefold buffer; after translation these lattice cubes are \([0,r-1]^3\) and \([-r,2r-1]^3\). Let \(\mu\) be the uniform probability on the cell, extended by zero. Stop simple random walk only at its first exit \(T_\partial\) from \(\Omega\), and set
\[
G_0=(I-(P_0)_\Omega)^{-1},\qquad
a_z=\sum_x\frac{\mu_x}{F_x}G_0(x,z)\ge0,
\]
\[
U=\sum_x\frac{\mu_x}{F_x}\sigma_x,\qquad
U_{\rm out}^0=\sum_x\frac{\mu_x}{F_x}E_x^0[\sigma_{X_{T_\partial}}],
\]
\[
D_G^0=\sum_{z\in\Omega}a_zD_z^0,\qquad
\Xi_G^0=\sum_{z\in\Omega}a_z\xi_z.
\tag{S7}
\]
The expectation in \(U_{\rm out}^0\) averages only the auxiliary walk, leaving a linear spin observable. All its coefficients are nonnegative. The occupation identity gives the exact equality of observables
\[
\boxed{U-U_{\rm out}^0=D_G^0+\Xi_G^0.}
\tag{S8}
\]
There is one common Green weight for all second near labels. No random-current sampling measure is replaced.

Write
\[
b=\langle U_{\rm out}^0M_R\rangle=1+e_F,
\qquad e_F=-\sum_z a_z(L_0F)_z.
\tag{S9}
\]
This is exact, by (S6) and \(\langle UM_R\rangle=1\). The coefficient \(b\) is positive. Since every path exits at a point separated from the original cell by a distance in \([r+1,2r]\) in the \(\ell^\infty\) metric, the mixed source pair \((U_{\rm out}^0,U)\) has precisely the one-moving-endpoint shell geometry. Its far readout is still \(M_R\).

## 3. The normalization and contact errors are paid

Uniformly over starting points in \(\Omega\),
\[
E_x^0 T_\partial\le C r^2.
\tag{S10}
\]
For completeness, the stopped martingale \(|X_n-c_\Omega|^2-n\), with any fixed cube center \(c_\Omega\), gives
\(E_x(T_\partial\wedge n)=E_x|X_{T_\partial\wedge n}-c_\Omega|^2-|x-c_\Omega|^2\le Cr^2\).
Both the interior and its one-step exit boundary have radius at most \(Cr\). Monotone convergence proves (S10).

Using (S2), (S3), (S7), and (S10),
\[
\boxed{|e_F|\le C_F(r/R)^2=C_F\rho^2.}
\tag{S11}
\]
In particular this is a second-order error in the fixed ratio; summing a pointwise \(O(R^{-1})\) walk drift over \(O(r^2)\) steps would give an incorrect, divergent budget. The source factors at the endpoints have been retained exactly.

Let \(t_y=\operatorname{Cov}(A_y,M_R^2)\) and put
\[
d_0=\frac12\sum_y\frac{\mu_y a_y}{F_y}\,t_y.
\tag{S12}
\]
The local-even-response bound (C1)–(C4) in [common-green-response](common-green-response.md) proves
\[
|t_y|\le C_\beta F_y^2.
\]
Its proof applies Newman's recursive Gaussian inequality to the two far spin insertions and expands the bounded six-spin even function \(A_y\) in its finite Walsh basis; it assumes no sign for \(t_y\). Consequently, using \(F_y/F_x\asymp1\),
\[
|d_0|\le C\sum_{x,y}\mu_x\mu_yG_0(x,y)
\le C/r.
\tag{S13}
\]
The final inequality is the three-dimensional Fourier Green-energy calculation in [contact-bound](contact-bound.md), multiplied by six for the present Laplacian convention. It uses \(\sum\mu=1\) and \(\|\mu\|_\infty=r^{-3}\). Thus (S13) is uniform across the macroscopic cell partition.

Define the already identity-subtracted responses
\[
\eta_{\rm in}=\frac12\operatorname{Cov}(U^2,M_R^2),\qquad
\eta_{\rm out}^0=\frac{\operatorname{Cov}(U_{\rm out}^0U,M_R^2)}{2b},
\qquad
N_D^0=-\frac12\operatorname{Cov}(D_G^0U,M_R^2).
\tag{S14}
\]
GKS and Lebowitz give \(0\le\eta_{\rm in},\eta_{\rm out}^0\le1\), because all linear source coefficients in their definitions are nonnegative. The square \(M_R^2\) is identical in every expression.

**Simple-Green response lemma.** The exact scale comparison is
\[
\boxed{
\eta_{\rm in}=(1+e_F)\eta_{\rm out}^0-N_D^0+d_0,
\qquad |e_F|\le C_F\rho^2,\quad |d_0|\le C/r.
}
\tag{S15}
\]
To prove the identity, multiply (S8) by \(U\) and take covariance with \(M_R^2\). Conditioning at each \(z\) gives
\[
\operatorname{Cov}(\xi_z\sigma_y,M_R^2)
={\bf1}_{\{z=y\}}t_y,
\]
because \(E[\xi_z\mid\sigma_{\{z\}^c}]=0\) and
\(E[\xi_y\sigma_y\mid\sigma_{\{y\}^c}]=A_y\).
Substitution proves (S15), including the diagonal contact and its sign convention.

Perform (S7)–(S15) separately in each buffer and average uniformly over the cells. Define the output response using the positive weights \(b\), normalized by their cell average. The identity and bounds then hold with averaged \(N_D^0,d_0,e_F,\eta_{\rm in}\). No output hitting distribution is assumed to be a broad physical test function; only \(\eta_{\rm out}^0\le1\) is used.

## 4. Comparing with the native potential without comparing signed integrands

The preceding reduction is quantitatively connected to the original signed target. Keep
\[
P(x,z)=F_z/H_x
\]
and let \(u_P(x)=E_x^P[f(X_{T_\partial})]\) for an arbitrary boundary function \(0\le f\le1\). Thus \(0\le u_P\le1\) and \(u_P=Pu_P\) inside \(\Omega\). A direct multiplication gives
\[
L_0(Fu_P)=(L_0F)u_P.
\tag{S16}
\]
The simple-walk harmonic function with the same boundary values as \(Fu_P\) is
\(w(x)=E_x^0[F_{X_{T_\partial}}f(X_{T_\partial})]\).
The killed Green formula for (S16) and (S3), (S10) therefore imply
\[
\boxed{
\left|u_P(x)-E_x^0\!\left[\frac{F_{X_{T_\partial}}}{F_x}
f(X_{T_\partial})\right]\right|\le C\rho^2.
}
\tag{S17}
\]
This uniform boundary-measure comparison pays the change of walk. It does not compare the absolute values of long, signed interior sums.

Apply (S17) with \(f(z)=K_{zy}\), for each \(y\) in the inner cell. Let
\[
A_P=\sum_{x,y}\mu_x\mu_y E_x^P[K_{X_{T_\partial},y}],
\quad
A_0^F=\sum_{x,y}\mu_x\mu_y E_x^0\!\left[
\frac{F_{X_{T_\partial}}}{F_x}K_{X_{T_\partial},y}\right].
\]
Then \(|A_P-A_0^F|\le C\rho^2\). Write \(D_{\rm in}=1-\eta_{\rm in}\) and \(N_0=D_{\rm in}-A_P\) as in (C7). Since \(b\eta_{\rm out}^0=b-A_0^F\), (S15) yields
\[
N_D^0-N_0=e_F+(A_P-A_0^F)+d_0.
\tag{S18}
\]
The common-Green lemma gives \(N_0=-\tfrac12\operatorname{Cov}(B_GU,M_R^2)-d\), with \(|d|\le C/r\), and \(0\le N_0-N\le C/r\). Therefore
\[
\boxed{
\left|N_D^0+\frac12\operatorname{Cov}(B_GU,M_R^2)\right|
\le C_*\rho^2+C/r,
\qquad |N_D^0-N|\le C_*\rho^2+C/r.
}
\tag{S19}
\]
These comparisons hold for the parent-cell averages as well. They pay the entire source-dependent compensation and walk change, to the displayed accuracy, in the actual state.

### The attempted cubic Wick lower bound and its exact obstruction

The local cubic coefficient \(a_3<0\) suggests trying to retain a favorable triple-Wick contribution in \(-\operatorname{Cov}(D_G^0U,M_R^2)\). The following exact calculation tests that step before making any approximation. For three distinct neighbors \(i,j,k\) of a root \(x\), a separate near insertion \(y\), and the same \(M=M_R\), write \(u_n\) for ordinary joint spin cumulants, extended multilinearly to the magnetic slots. Put \(F_{ijk}=\langle\sigma_i\sigma_j\sigma_kM\rangle\). The cumulant of the composite variable is
\[
\begin{split}
\kappa_4(\sigma_i\sigma_j\sigma_k,\sigma_y,M,M)
={}&u_6(i,j,k,y,M,M)\\
&+\sum_{\rm cyc}G_{ij}u_4(k,y,M,M)\\
&+\sum_{\rm cyc}G_{iy}u_4(j,k,M,M)\\
&+2\sum_{\rm cyc}F_i u_4(j,k,y,M)
+2\sum_{\rm cyc}G_{iy}F_jF_k.
\end{split}
\tag{S19a}
\]
The cyclic sum has three terms. To verify (S19a), expand the six-variable moment into its even cumulant partitions: a block of six, blocks of sizes four and two, and three blocks of size two. The partitions with the two magnetic slots paired together cancel \(\langle\sigma_i\sigma_j\sigma_k\sigma_y\rangle\langle M^2\rangle\). The two choices of a \(yM\) pair, including the remaining four-cumulant and pairing partitions, cancel \(2F_{ijk}F_y\). The remaining partitions are exactly the displayed terms. This is an exact moment identity, not a Gaussian factorization.

Now make the actual zero-gain compensation
\[
Z_{ijk}=\sigma_i\sigma_j\sigma_k
-\frac{F_{ijk}}{H_x}\sum_{z\sim x}\sigma_z,
\qquad \langle Z_{ijk}M\rangle=0.
\]
Define
\[
C_{jk}^{MM}=\operatorname{Cov}(\sigma_j\sigma_k,M^2)
=u_4(j,k,M,M)+2F_jF_k,
\]
\[
\mathcal L_{ijk;y}
=\sum_{\rm cyc}G_{ij}u_4(k,y,M,M)
-\frac{F_{ijk}}{H_x}\sum_{z\sim x}u_4(z,y,M,M).
\]
Then multilinearity of \(\kappa_4\) makes (S19a) precisely
\[
\boxed{
\operatorname{Cov}(Z_{ijk}\sigma_y,M^2)
=u_6+\mathcal L_{ijk;y}
+\sum_{\rm cyc}G_{iy}C_{jk}^{MM}
+2\sum_{\rm cyc}F_i u_4(j,k,y,M).
}
\tag{S19b}
\]
The apparent positive triple-Wick term has already combined with a local four-point term of the same order. GKS and Lebowitz give only
\[
0\le C_{jk}^{MM}\le2F_jF_k,
\qquad
-G_{jy}F_k-G_{ky}F_j\le u_4(j,k,y,M)\le0.
\tag{S19c}
\]
For the second lower bound apply GKS to \(\sigma_j\sigma_k\) and the positive spin polynomial \(\sigma_yM\), and subtract the three pairings; the upper bound is Lebowitz. Thus the first response in (S19c) is allowed to be much smaller than its crossed Wick value, and the last term of (S19b) has an allowed negative size of the same product-of-correlations order as the putative positive term. No estimate used here supplies a vanishing relative error.

Nor does \(\langle Z_{ijk}M\rangle=0\) cancel \(\mathcal L_{ijk;y}\): it matches one magnetic leg, not the four-cumulant with the same remote square. This obstruction persists even if that linear-response remainder could separately be paid. Newman gives an upper bound for the local even response, not its needed lower bound. The six-point cumulant in (S19b) has been retained, and no sign or smallness assumption on it was used. The quintic Walsh part is also retained in \(B_G\); there is no justification for discarding its fixed nonzero coefficient.

Consequently the attempted cubic-Wick closure has not obtained (S20). In particular, convergence of broad macroscopic moments to Gaussian moments would not by itself remove these cumulants containing a fixed microscopic cluster; doing that would assume the local-to-macroscopic OPE estimate that is being sought. This is a specific failed algebraic estimate, in addition to the finite-Ising sign certificates below.

## 5. The same remaining inequality and its physical meaning

The chosen target is still
\[
-\frac12\,\overline{\operatorname{Cov}(B_GU,M_R^2)}
\ge\delta\,\eta_{\rm in}(\rho R,R)+o(1),\qquad\delta>0,
\tag{S20}
\]
at one fixed \(\rho>0\) on unbounded critical SQ scales. The bar means the specified uniform cell average. Through (S19), a sufficient estimate using the fixed local observable \(D_x^0\) is
\[
\overline{N_D^0}\ge\delta\,\eta_{\rm in}+C_*\rho^2+o(1).
\tag{S21}
\]
Neither (S20) nor (S21) has been proved. Alternatively, if only \(\overline{N_D^0}\ge\delta\eta_{\rm in}+o(1)\) were obtained, (S15) would give
\[
\eta_{\rm in}\le\frac{1+C_F\rho^2}{1+\delta}+o(1).
\]
It is essential to require \(\delta>C_F\rho^2\) at the selected fixed ratio; merely calling \(\rho^2\) small does not pay this comparison when \(\delta\) may itself depend on \(\rho\).

The attempted use of local Walsh coefficient signs still fails: (S5) has linear coefficient \(a_1-1/6\), cubic coefficient \(a_3<0\), and quintic coefficient \(a_5>0\). None makes the mixed covariance in (S14) a positive-coefficient spin polynomial. The [innovation-correction proof](innovation-correction.md) and [two-walk-response calculation](two-walk-response.md) give exact Ising obstructions to promoting local innovation or positive path averaging to the missing sign. Those finite-graph failures do not refute (S20) in the infinite-volume critical state.

Exact \(\beta_c\) enters (S2): the same separated geometry has uniform comparison and unsuppressed variance-normalized Wick weight on arbitrarily large records. It is not used to pretend that (S15), a conditional-spin identity, is intrinsically critical. At fixed \(\beta<\beta_c\) and \(R\gg\xi_\beta\), the uniform response comparison over an \(O(R)\) near window need not hold, and the physical Wick weight is independently bounded by \(Ce^{-cR/\xi_\beta}\), as established in the pinned backend. Dividing by the small crossed gains in (S14) cannot restore that weight. Nothing here excludes near-critical \(r,R\ll\xi_\beta\), and no ordered state is used.

The far source is held fixed during every near-scale comparison. A simultaneous dilation \((r,R)\mapsto(2r,2R)\) changes \(M_R\). The fixed local formula (S5) is replicated under that operation, but the Green-weighted response is not proved comparable; (S4) and (S19) alone are not an iterable strict contraction. The finite-chain physical-weight result from the previous commit remains the precise statement available for such dilations.

The limit order is the free thermodynamic limit, then a fixed positive \(\rho\), then \(R\to\infty\) along the SQ sequence. An optional later \(\rho\downarrow0\) does not replace a fixed-ratio bound. If (S20) closes, the already paid inequality \(B_R(g)\ge c\rho^3(1-\eta_{\rm in})\), separation truncation, and inherited moment convergence deliver the requested non-Gaussian field subsequence. No exponent, Coulomb-amplitude branch, numerical spectrum, or pre-existing CFT enters this reduction.
