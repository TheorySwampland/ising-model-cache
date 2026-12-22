# Spatial localization of nonlinear pin responses and normalized source marks

Date: 2026-10-27 (America/Los_Angeles). Phase 2, session 1. This continuation starts from main 9511aeb7d09e57e4bb755330e9caa0b088659833, after reading the complete unit ENTRY and root repository instructions. It records complete author derivations, not an independent review or a literature-priority claim.

## 1. Outcomes and the exact probability law

All spatial applications below use the prescribed infinite-volume critical free nearest-neighbor Ising state on \(\mathbb Z^3\). No effective measure replaces that state. Finite-source tilts and one-spin conditional distributions are taken in that same probability space.

There are two different localization conclusions.

* For a variance-one positive Gaussian or Poisson spatial source, every actual finite-strength, single-pin conditional covariance budget has a uniform spatial density envelope. The estimate includes signed tests whose coefficients are bounded by a fixed multiple of the source coefficients. It is an absolute bound, including the possibility that all response vanishes.
* For the Poisson source, the normalized positive source marks of the variance, fourth defect, and every fractional functional \(F_p\), \(2<p<4\), satisfy uniform spatial Harnack, density, and tail estimates. These bounds do not require a positive lower bound for the corresponding functional. Their discrete entropy is \(3\log R+O(1)\), where \(R\) is the radius in lattice units.

The positive pinned third-cumulant remainder also has a normalized Harnack and density bound whenever its total mass is positive. Its normalized tail requires an additional ratio, retained explicitly below.

These are statements about a single marked location. They do not assert separation of two marked locations, a nonzero total defect, a fixed amplitude, or uniqueness of the limiting field.

## 2. Inherited identities and notation

Let
\[
X=\sum_iw_i\sigma_i,\qquad w_i\ge0,\quad
\sum_iw_i<\infty,\qquad E_0X^2=1.
\tag{ML1}
\]
Write
\[
g_i=E_0(X\sigma_i),\quad
\eta=\sup_i g_i^2,\quad
\nu_i=w_i g_i,\quad
S=\sum_iw_i g_i^3.
\tag{ML2}
\]
Then \(g_i\ge0\), \(\sum_i\nu_i=1\), and \(0\le S\le\eta\).

At the actual tilt \(d\mu_t=e^{tX}d\mu_0/M_X(t)\), put
\[
m_i(t)=E_t\sigma_i,\quad v_i(t)=1-m_i(t)^2,\quad
c_i(t;Z)=\operatorname{Cov}_t(\sigma_i,Z).
\]
For signed linear tests \(Z,W\), define
\[
\begin{aligned}
A_i(t;Z,W)
 &=w_i\frac{2m_i(t)}{v_i(t)}c_i(t;Z)c_i(t;W),\\
Q_i(t;Z,W)
 &=\frac{w_iv_i(t)}2
 \{\operatorname{Cov}_t(Z,W\mid\sigma_i=-1)
   -\operatorname{Cov}_t(Z,W\mid\sigma_i=+1)\}.
\end{aligned}
\tag{ML3}
\]
The preceding magnetic-inverse-01 identity, also used in parallel session 2's collective-response, is
\[
-w_i\kappa_t(\sigma_i,Z,W)=A_i(t;Z,W)+Q_i(t;Z,W),
\qquad
-\partial_t\operatorname{Cov}_t(Z,W)=\sum_i(A_i+Q_i).
\tag{ML4}
\]
Each \(A_i\) and \(Q_i\) is a positive semidefinite form. The sign of \(Q_i\) and the signed single-coordinate covariance monotonicity use the explicitly adopted Phase 1 full signed absolute-field comparison. They are not deduced from entrywise GHS alone.

The fixed-\(\ell^1\) infinite-volume passage is the one already paid in magnetic-inverse-01 and -02: finite boxes, then source truncations, with positive pin probabilities and bounded densities at each fixed source. This note estimates the individual summands.

## 3. A per-pin mixed-moment estimate

Let \(Z=\sum_i z_i\sigma_i\) with
\[
|z_i|\le Lw_i.
\tag{ML5}
\]
For the Poisson profile used below, every fixed Schwartz test at the same lattice amplitude has such a coefficient bound, since its ratio to the positive polynomially decaying profile is bounded. For the Gaussian profile, every fixed compactly supported smooth test has such a bound. Thus the signed directions include the original test classes at their stated scope.

For nonnegative integers \(a,b\), expansion in spin monomials, zero-field GKS positivity, and the full Ising pairing bound give
\[
\begin{aligned}
|E_t(X^aZ^b)|
 &\le L^b\partial_t^{a+b}e^{t^2/2},\\
|E_t(\sigma_iX^aZ^b)|
 &\le L^b g_i\partial_t^{a+b}(t e^{t^2/2})
 \qquad(t\ge0).
\end{aligned}
\tag{ML6}
\]
Here \(M_X(t)\ge1\), so it is harmless to drop the denominator when taking these upper bounds.

For clarity, the second estimate has a factor \(g_i\) before the exponential series is summed. For every \(k\ge0\),
\[
0\le E_0(\sigma_iX^{2k+1})
 \le(2k+1)!!\,g_i(E_0X^2)^k=(2k+1)!!g_i,
\]
whereas the even powers give zero by spin flip. In every pairing, the distinguished \(\sigma_i\) is paired with one of the \(2k+1\) source occurrences. Replacing the coefficients of each \(Z\) by their absolute values and using (ML5) gives (ML6). Repeated spin labels cause no difficulty.

Fix \(T<\infty\), and set
\[
H_T=3(1+T)^4e^{T^2/2},\qquad C_T=26H_T^4.
\tag{ML7}
\]
The polynomials multiplying \(e^{t^2/2}\) in its first four derivatives are
\[
1,\quad t,\quad t^2+1,\quad t^3+3t,\quad t^4+6t^2+3.
\]
All required moments in a fourth cumulant with one distinguished spin and three source insertions are bounded by (ML6) with constant \(H_T\). The sum of the absolute partition coefficients in a fourth cumulant is
\[
1+7+12+6=26.
\]
Consequently
\[
|\kappa_t(\sigma_i,Z,Z,X)|
 \le C_TL^2g_i,\qquad 0\le t\le T.
\tag{ML8}
\]

At zero field, \(\kappa_0(\sigma_i,Z,Z)=0\). Differentiating that third cumulant along the actual source \(tX\), then integrating (ML8), gives
\[
|\kappa_t(\sigma_i,Z,Z)|\le C_TtL^2g_i.
\tag{ML9}
\]
Its negative is nonnegative by the inherited signed covariance monotonicity. Combining with (ML3)--(ML4) proves the individual positive bound
\[
\boxed{
0\le Q_i(t;Z,Z)\le C_TtL^2\nu_i
\qquad(0\le t\le T).
}
\tag{ML10}
\]
This bound does not use a small-\(\eta\) approximation. It holds at every fixed variance-one positive source.

For a finite vector \(Z_1,\ldots,Z_k\) with coefficient bounds \(L_1,\ldots,L_k\), the matrix \(Q_i(t;Z_j,Z_l)\) is positive semidefinite, its diagonal obeys (ML10), and
\[
|Q_i(t;Z_j,Z_l)|\le C_TtL_jL_l\nu_i.
\tag{ML11}
\]
More directly, every linear combination is covered by (ML10) with \(L=\sum_j|a_j|L_j\). Thus the result keeps the complete signed test matrix.

## 4. The predictor error and the actual integrated measure

Entrywise positive-field covariance comparison gives
\[
0\le m_i(t)\le tg_i,\qquad
|c_i(t;Z)|\le Lg_i.
\tag{ML12}
\]
If \(T^2\eta<1\), then \(v_i(t)\ge1-t^2\eta\) and
\[
0\le \sum_i A_i(t;Z,Z)
\le \frac{2tL^2S}{1-t^2\eta}.
\]
It follows that
\[
\boxed{
0\le\int_0^T\sum_iA_i(t;Z,Z)\,dt
\le L^2\frac{S}{\eta}[-\log(1-T^2\eta)]
\le L^2[-\log(1-T^2\eta)].
}
\tag{ML13}
\]
All nonzero positive sources have \(\eta>0\). The zero-source case is interpreted separately.

For physical pin locations \(x_i\), define the positive matrix-valued measures
\[
\mathcal Q_R(dt,dx;Z_j,Z_l)
 =\sum_iQ_i(t;Z_j,Z_l)\,dt\,\delta_{x_i}(dx).
\tag{ML14}
\]
For every Borel set \(E\),
\[
\mathcal Q_R([0,T]\times E;Z,Z)
\le \frac{C_TT^2L^2}{2}\sum_{x_i\in E}\nu_i.
\tag{ML15}
\]
The same argument on \([0,\varepsilon]\) gives an \(O(\varepsilon^2)\) bound, including the spatial weight. There is no concentration of a nonzero budget at zero strength.

The total mass has its original interpretation:
\[
\mathcal Q_R([0,T]\times\mathbb R^3;Z,W)
=\operatorname{Cov}_0(Z,W)-\operatorname{Cov}_T(Z,W)
-\int_0^T\sum_iA_i(t;Z,W)\,dt.
\tag{ML16}
\]
Cauchy--Schwarz in the positive \(A\) form extends (ML13) to mixed tests. In particular the predictor error tends to zero at the earlier actual Gaussian/Poisson rate \(\eta=O(R^{-1})\), for every fixed coefficient-dominated test vector.

The integrand in (ML14) is the original untransported conditional covariance difference. It is distinct from the relative inverse remainder tested on \(\mathsf C_t^{-1}Z\). Both total response descriptions remain related by magnetic-inverse-02; no equality between their individual pin allocations is asserted.

## 5. The positive zero-strength pin measure

The following identity is inherited from the frozen pinned-GHS notes and was also used in parallel session 2's conditional-nonlinearity. It is not a new attribution:
\[
K_X:=-\kappa_4(X)=3-E_0X^4
=2S+P_X,\qquad
P_X=\sum_iw_i[-\kappa_3(X\mid\sigma_i=+1)].
\tag{ML17}
\]
Ordinary GHS in the plus-pinned graph makes every summand of \(P_X\) nonnegative. Define
\[
\Pi_i=w_i[-\kappa_3(X\mid\sigma_i=+1)],\qquad
\Lambda_i=w_i[-\kappa_4(\sigma_i,X,X,X)].
\tag{ML18}
\]
Their exact relation is
\[
\Lambda_i=\Pi_i+2w_i g_i^3,\qquad
\sum_i\Lambda_i=K_X,\qquad \sum_i\Pi_i=P_X.
\tag{ML19}
\]
Indeed spin flip gives
\[
-\kappa_3(X\mid\sigma_i=+1)
=3g_i-E_0(\sigma_iX^3)-2g_i^3.
\]
Zero-field GKS therefore yields the useful individual domination
\[
\boxed{0\le\Pi_i\le3\nu_i,\qquad
0\le\Lambda_i\le3\nu_i.}
\tag{ML20}
\]
For the last inequality use directly
\(-\kappa_4(\sigma_i,X^3)=3g_i-E_0(\sigma_iX^3)\).

The finite-strength measure begins with this same original statistic:
\[
Q_i(0;X,X)=0,\qquad
\partial_tQ_i(0;X,X)=\Pi_i.
\tag{ML21}
\]
The one-pin response is thus uniformly spatially dominated both at its zero-strength derivative and on every bounded positive-strength interval.

## 6. Actual Gaussian and Poisson spatial envelopes

### 6.1 Gaussian shape

Let
\[
p_R(i)=e^{-|i|^2/(2R^2)},\quad
W_R=\sum_ip_R(i)\sigma_i,\quad
V_R=E_0W_R^2,\quad X_R=W_R/\sqrt{V_R},
\quad R\ge1.
\]
Integer source-center translates are equivalent. The previously sourced Gaussian comparison gives, with \(\lambda_R=(G*p_R)(0)\),
\[
(G*p_R)(i)\le\lambda_R,\qquad
V_R\ge cR^3\lambda_R.
\]
Hence
\[
\boxed{
\nu_{R,i}
=\frac{p_R(i)(G*p_R)(i)}{V_R}
\le CR^{-3}e^{-|i|^2/(2R^2)}.
}
\tag{ML22}
\]
With \(x_i=i/R\), the probability measures \(\nu_R\) have tails
\[
\nu_R(|x|>L)\le Ce^{-cL^2}\qquad(L\ge2).
\tag{ML23}
\]
The constants are uniform for all real \(R\ge1\). No pointwise critical power law has been inserted.

### 6.2 Poisson shape, including fractional centers

Let \(s=3-\Delta\), \(1/2<\Delta<1\), and
\[
p_{R,c}(i)=\left(1+\frac{|i-c|^2}{R^2}\right)^{-s},
\quad W_{R,c}=\sum_ip_{R,c}(i)\sigma_i,\quad
X_{R,c}=W_{R,c}/\sqrt{E_0W_{R,c}^2},
\quad x_i=(i-c)/R.
\tag{ML24}
\]
The source comparison in symmetry-04, Section 9, gives uniformly in \(c\in\mathbb R^3\)
\[
\boxed{
\nu_{R,c,i}\le C_sR^{-3}(1+|x_i|^2)^{-s}.
}
\tag{ML25}
\]
It uses the positive Gaussian mixture, the maximum of \(G*p_{R,0}\) at zero, the lower variance \(V_R\ge c_sR^3\lambda_R\), and bounded weight comparison with a nearest integer center. In particular
\[
\nu_{R,c}(|x|>L)\le C_sL^{3-2s}
=C_sL^{-2\alpha},\qquad
\alpha=s-\tfrac32\in(\tfrac12,1),\quad L\ge2.
\tag{ML26}
\]

Equations (ML10), (ML15), and (ML20) transfer these envelopes directly to the actual conditional response and pinned third-cumulant measures. If \(E\) is a set of \(n\) lattice pins, then
\[
\begin{aligned}
\mathcal Q_R([0,T]\times E;Z,Z)
 &\le C_{T,s}L^2 nR^{-3},\\
\sum_{i\in E}\Pi_i&\le C_snR^{-3}.
\end{aligned}
\tag{ML27}
\]
Thus \(o(R^3)\) individual pins cannot carry a nonvanishing absolute macroscopic budget.

For a physical ball of radius \(\varepsilon\), the right sides are bounded by constants times \((\varepsilon+R^{-1})^3\). Spatial tails obey (ML23) or (ML26), multiplied by the displayed strength and test constants.

### 6.3 Continuum measure consequences

Replace each atom at \(x_i\) by uniform mass on its lattice cell of side \(R^{-1}\). This only interpolates the location record; the spin probability law and every total budget are unchanged. The bounded-Lipschitz distance between the atomic and interpolated measures is at most their total mass times \(\sqrt3/(2R)\).

The interpolated measures have the density envelopes in (ML22)/(ML25), with harmless constants (and a slightly wider Gaussian). Their weak limits therefore have absolutely continuous spatial densities. Every fixed finite test vector has subsequential matrix-valued limits of (ML14), with density bounded by \(C_Tt\) times the corresponding spatial envelope on each compact strength interval. The positive-semidefinite property passes to these limits.

This compactness statement allows the zero measure. It does not prove a nonzero limit.

## 7. A stronger normalized result for Poisson source marks

The preceding absolute bounds could lose information when divided by a small defect. The following independent argument avoids that division for a natural family of normalized marks.

Let \(\mathcal F\) be one of
\[
V(w)=E_0W_w^2,\qquad
\mathcal K(w)=-\kappa_4(W_w),\qquad
F_p(w)\quad(2<p<4),
\tag{ML28}
\]
with degree \(d=2,4,p\), respectively. For any nonzero nonnegative summable source, \(\mathcal F>0\). For \(\mathcal K\), repeated-label terms alone give
\(\mathcal K(w)\ge2\sum_iw_i^4>0\). The Lee--Yang product gives the corresponding strict positivity of \(F_p\).

The inherited source results used here are:

1. \(\mathcal F\) is convex and homogeneous of degree \(d\) on the positive cone.
2. Its coordinate derivative is nonnegative and order-preserving:
   \[
   u\le v\quad\Longrightarrow\quad
   D\mathcal F(u)[e_i]\le D\mathcal F(v)[e_i].
   \tag{ML29}
   \]
3. \(\mathcal F\) is invariant under integer translations.

For \(V\), these are covariance positivity. For \(\mathcal K\), coordinate Hessian entries are positive sums of \(-\kappa_4\), while full signed convexity is the already credited fourth-form result. For \(F_p\), the coordinate Hessian is the positive Mellin integral of \(G_{ij}-\operatorname{Cov}_{tw}(\sigma_i,\sigma_j)\), which is entrywise nonnegative; full convexity uses the inherited signed comparison. Thus (ML29) does not silently follow merely from matrix positive semidefiniteness.

Euler's formula defines a probability distribution
\[
\boxed{
\omega_i^{\mathcal F}
=\frac{w_iD\mathcal F(w)[e_i]}{d\,\mathcal F(w)},
\qquad \sum_i\omega_i^{\mathcal F}=1.
}
\tag{ML30}
\]
For \(V\) this is \(\nu_i\); for \(\mathcal K\) it is \(\Lambda_i/K_X\). Common multiplication of the source by any positive scalar leaves \(\omega\) unchanged.

Take \(w_i=p_{R,c}(i)\) from (ML24); normalization by the actual variance therefore makes no difference to these marked laws.

### 7.1 Discrete Harnack and a volume bound

The deterministic source has
\[
|\nabla_x\log(1+|x|^2/R^2)^{-s}|\le s/R.
\]
For any integer displacement \(h\),
\[
e^{-s|h|/R}w_i\le w_{i+h}\le e^{s|h|/R}w_i.
\tag{ML31}
\]
Translate the source and its marked coordinate together. Translation covariance of the gradient, (ML29), and its degree-\((d-1)\) homogeneity yield
\[
\boxed{
e^{-ds|h|/R}\omega_i^{\mathcal F}
\le\omega_{i+h}^{\mathcal F}
\le e^{ds|h|/R}\omega_i^{\mathcal F}.
}
\tag{ML32}
\]
No ratio involving \(V^{d/2}/\mathcal F\) occurs.

Summing the lower inequality over the order-\(R^3\) sites with \(|h|\le R\) gives
\[
\boxed{\sup_i\omega_i^{\mathcal F}\le C_sR^{-3}.}
\tag{ML33}
\]
Constants can be chosen uniformly for \(d\in[2,4]\), and hence for the entire fractional family. Any \(n\) pins carry at most \(C_sn/R^3\) of the normalized mark mass.

### 7.2 A relative radius bound with the true lattice translations

Convexity and homogeneity imply that
\[
N_{\mathcal F}(w)=\mathcal F(w)^{1/d}
\]
satisfies the positive-cone triangle inequality. One proof is to write
\((u+v)/(N_{\mathcal F}(u)+N_{\mathcal F}(v))\) as a convex combination of the two unit-sublevel sources. It also gives the directional bound
\[
D\mathcal F(w)[v]\le
d\,\mathcal F(w)^{(d-1)/d}\mathcal F(v)^{1/d}
\qquad(v\ge0).
\tag{ML34}
\]

The positive Poisson mixture established in symmetry-04 is, in the present height-one convention,
\[
p_{LR,c}(i)
=L^3\int p_{R,c+y}(i)\,Q_{LR,R}(dy),\qquad L\ge1,
\tag{ML35}
\]
where \(Q_{LR,R}\) is an actual probability measure on continuous source translations. This identity concerns deterministic source coefficients.

For each \(y\), choose an integer \(n(y)\) with
\(|y-n(y)|\le\sqrt3/2\). Equation (ML31), now for that bounded continuous displacement, gives
\[
p_{R,c+y}\le e^{s\sqrt3/(2R)}p_{R,c+n(y)}.
\]
Monotonicity, homogeneity and actual integer stationarity then imply
\[
N_{\mathcal F}(p_{R,c+y})
\le e^{s\sqrt3/(2R)}N_{\mathcal F}(p_{R,c}).
\]
Apply Jensen to the convex function \(N_{\mathcal F}\) in (ML35):
\[
\boxed{
N_{\mathcal F}(p_{LR,c})
\le L^3e^{s\sqrt3/(2R)}N_{\mathcal F}(p_{R,c}).
}
\tag{ML36}
\]
At fixed \(R\), these are legitimate \(\ell^1\) mixtures: the summed source norm is uniformly bounded in the fractional center, and finite mixtures followed by deterministic source convergence justify Jensen. The factor in (ML36) explicitly pays the difference between continuous source translations and exact lattice stationarity.

### 7.3 Uniform tails without a defect floor

Let \(w^{>L}_i=w_i\mathbf1_{\{|i-c|>LR\}}\). For \(L\ge1\),
\[
w^{>L}\le2^sL^{-2s}p_{LR,c}.
\tag{ML37}
\]
Indeed, if \(u=|i-c|^2/R^2\ge L^2\), then
\[
\left(\frac{1+u/L^2}{1+u}\right)^s\le(2/L^2)^s.
\]
Combine (ML34), (ML36), and (ML37):
\[
\begin{aligned}
\omega^{\mathcal F}(|x|>L)
 &=\frac{D\mathcal F(w)[w^{>L}]}{d\mathcal F(w)}\\
 &\le\frac{N_{\mathcal F}(w^{>L})}{N_{\mathcal F}(w)}
 \le2^se^{s\sqrt3/(2R)}L^{3-2s}.
\end{aligned}
\]
Thus
\[
\boxed{
\omega^{\mathcal F}(|x|>L)\le
\min\{1,A_sL^{-2\alpha}\},\qquad
A_s=2^se^{s\sqrt3/2}.
}
\tag{ML38}
\]
The estimates are uniform in real \(R\ge1\), fractional center, candidate \(\Delta\) on compact subintervals of its range, and \(2<p<4\). They apply even on a sequence where the fourth defect or fractional functional tends to zero.

## 8. Regular limiting mark densities, moments, and entropy

Equations (ML33) and (ML38) give tightness and bounded densities after cell interpolation. There is also local regularity.

Set the nodal values to \(R^3\omega_i^{\mathcal F}\), and use the nonnegative tensor-product hat interpolation on the grid of spacing \(R^{-1}\). Each hat integrates to \(R^{-3}\), so the interpolant is again a probability density. Its bounded-Lipschitz distance from the atomic measure is \(O(R^{-1})\). The nearest-neighbor case of (ML32) and (ML33) bounds each nodal difference by \(C_s/R\); hence these interpolants have a uniform Lipschitz constant.

Along subsequences they converge locally uniformly to a continuous probability density \(\rho\). Passing the full displacement inequality (ML32) gives
\[
\boxed{
e^{-ds|x-y|}\rho(y)\le\rho(x)\le e^{ds|x-y|}\rho(y).
}
\tag{ML39}
\]
The tail bound prevents total mass from escaping, so \(\rho\) is nonzero somewhere. Consequently it is strictly positive everywhere and its logarithm is \(ds\)-Lipschitz. Different subsequences may still yield different densities.

More quantitatively, choose a fixed \(L_0\) with \(A_sL_0^{-2\alpha}\le1/2\). At least half the discrete mass lies in \(|x|\le L_0\). Some site there has mass at least \(c_sL_0^{-3}R^{-3}\); (ML32) transports this to every fixed physical ball. Thus the limiting density has a positive lower bound on each compact set, with constants depending on that set and \(s\), not on a defect floor.

For every \(0<q<2\alpha\), layer-cake integration of (ML38) gives
\[
\sup_{R,c,\mathcal F}E_{\omega^{\mathcal F}}|x|^q<\infty.
\tag{ML40}
\]
In particular the physical first moments are uniformly integrable, since \(2\alpha>1\).

Let \(H(\omega)=-\sum_i\omega_i\log\omega_i\). The maximum-atom bound gives \(H(\omega)\ge3\log R-C_s\). For an upper bound, compare with the lattice probability proportional to
\((1+|x_i|)^{-3-\delta}\), for any fixed \(\delta>0\). Its normalizing sum is comparable to \(R^3\), uniformly in the fractional center. Nonnegativity of relative entropy gives
\[
H(\omega)\le3\log R+C_{s,\delta}
 +(3+\delta)E_\omega\log(1+|x|).
\]
The last expectation is bounded by (ML38). Therefore
\[
\boxed{H(\omega^{\mathcal F})=3\log R+O_s(1).}
\tag{ML41}
\]
This is the entropy of the unchanged source-mark distribution. It is not an entropy estimate for an adaptive current history or a retained effective density.

Under stereographic projection to the source sphere, (ML38) also gives vanishing mass in shrinking neighborhoods of the point corresponding to spatial infinity. On every fixed finite spatial patch, (ML39) supplies a positive regular density. These facts do not determine the joint pair-angle law or any quadrupole moment.

## 9. What also holds for the pinned remainder marks

Write the inherited positive pin tensor as
\[
H_i(a,b,c)
=-\kappa_4(\sigma_i,\sigma_a,\sigma_b,\sigma_c)
 -2G_{ia}G_{ib}G_{ic}
=-\kappa_3(\sigma_a,\sigma_b,\sigma_c\mid\sigma_i=+1).
\tag{ML42}
\]
Ordinary GHS gives \(H_i(a,b,c)\ge0\), including repeated labels. The tensor is translation covariant in all its indices, and
\[
\Pi_i=w_i\sum_{a,b,c}w_aw_bw_c H_i(a,b,c).
\tag{ML43}
\]
For Poisson weights, simultaneous translation of the four coefficient factors in (ML43) gives
\[
e^{-4s|h|/R}\Pi_i\le\Pi_{i+h}\le e^{4s|h|/R}\Pi_i.
\tag{ML44}
\]
Thus, whenever \(P_X>0\),
\[
\boxed{
\sup_i\frac{\Pi_i}{P_X}\le C_sR^{-3},
}
\tag{ML45}
\]
with the same discrete Harnack property. No positive lower bound on \(P_X\) is used for this normalized density estimate.

For the actual nearest-neighbor critical state and the full positive Poisson source, \(P_X>0\) at every fixed mesh. For example, take distinct \(i,a\). Finite energy and a positive nearest-neighbor path give \(0<G_{ia}<1\), and
\[
H_i(a,a,a)=2G_{ia}(1-G_{ia}^2)>0.
\]
The corresponding term of (ML43) is strictly positive.

A normalized tail needs more care. Since \(\Pi_i\le\Lambda_i\), the proved bound is
\[
\boxed{
\frac{\sum_{|x_i|>L}\Pi_i}{P_X}
\le A_sL^{-2\alpha}\frac{K_X}{P_X}.
}
\tag{ML46}
\]
The factor \(K_X/P_X\) cannot be removed by the present proof. The positive polynomial \(P_X\) is not known to have the convex-root property used in (ML34)--(ML36).

In fact that generic convex-root shortcut already fails on a two-spin ferromagnet of correlation \(\rho\in(0,1)\):
\[
P(w_1,w_2)=2\rho(1-\rho^2)(w_1w_2^3+w_2w_1^3).
\tag{ML47}
\]
It is zero on either coordinate axis and positive on their sum, so \(P^{1/4}\) cannot satisfy the positive-cone triangle inequality. This finite example rules out that shortcut, not the target critical model or a stronger model-specific tail estimate.

If \(K_X\ge k_*>0\) along a sequence, then the actual \(\eta=O(R^{-1})\) and (ML17) imply \(P_X/K_X\to1\). More generally, a bound on \(\eta/K_X\) strictly below \(1/2\) keeps \(K_X/P_X\) bounded. In those regimes (ML46) gives tightness of the normalized pinned-remainder marks as well.

Uniform density by itself does not give tightness on an unbounded space: a normalized pin measure can move outward. This distinction is retained.

## 10. Relation to moment limits and the next geometric estimate

For any bounded real pin multiplier \(\varphi_i\), put
\[
Y_\varphi=\sum_iw_i\varphi_i\sigma_i.
\]
Then the original marked identities give
\[
\sum_i\varphi_i\Lambda_i
=-\kappa_4(Y_\varphi,X,X,X),
\]
\[
\sum_i\varphi_i\Pi_i
=-\kappa_4(Y_\varphi,X,X,X)
 -2\sum_i\varphi_iw_ig_i^3.
\tag{ML48}
\]
The last term has absolute value at most \(2\|\varphi\|_\infty\eta\). Therefore joint moment convergence of \(X\) and the actual weighted test \(Y_\varphi\) identifies every subsequential unnormalized pinned measure by the limiting mixed fourth cumulant. There is no exchange of a merely real-axis error bound with differentiation.

At positive strength, (ML4) similarly gives the spatially tested conditional budget
\[
\sum_i\varphi_iQ_i(t;Z,W)
=-\kappa_t(Y_\varphi,Z,W)
 -\sum_i\varphi_i A_i(t;Z,W).
\tag{ML49}
\]
The integrated error is paid by (ML13), and finite-strength tilted moments pass on any actual moment-convergent family with its existing exponential bounds. The localization estimates are thus compatible with the original field hierarchy.

A useful remaining target is now an actual positive conditional covariance contrast on a fixed macroscopic source region and a fixed positive-strength interval. Equations (ML10)--(ML27) prevent a nonzero absolute signal from being carried by a vanishing number of pins or hidden arbitrarily far away. Equations (ML32)--(ML41) additionally control normalized Poisson source marks even if the total functional tends to zero.

None of these bounds forces the total signal to be positive. Nor does a spread single-mark law separate two or more marks. Independent spins illustrate the latter logical point exactly: their normalized fourth-defect root distribution is spread over order \(R^3\) sites, while all four occurrences in each contributing fourth cumulant are at the same site. That is a scope check on the geometric conclusion, not a replacement for the critical Ising state.

The original non-Gaussian floor, fixed pure-power amplitude, all-real-mesh higher-law uniqueness, and full special conformal covariance remain open.

## 11. Source ledger

* [magnetic-inverse-01.md](magnetic-inverse-01.md): the exact single-coordinate conditional covariance identity, with tilted means retained.
* [magnetic-inverse-02.md](magnetic-inverse-02.md): the relative covariance inverse, its full explicit-operator bound, and actual Gaussian/Poisson maximal-influence estimates.
* [normalization-03.md](normalization-03.md) and [normalization-04.md](normalization-04.md): the fractional Mellin family, full signed convexity, coordinate Hessian representation, and the source derivative estimates. The positive-cone norm and derivative argument used above is reproduced explicitly.
* [symmetry-04.md](symmetry-04.md), Sections 2--3 and 9: the actual positive Poisson radius mixture and the uniform fractional-center variance comparisons. [symmetry-05.md](symmetry-05.md) develops the separate spatial jump-production budget in this same batch; its jump variable is not the source-mark variable studied here.
* [Frozen Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md): the adopted full signed field-envelope comparison and fourth-root Minkowski input, already attributed in provenance-01.
* [Frozen Phase 1 unit 3.3.3, pinned-root-source-flux-and-whole-defect-boundary.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/pinned-root-source-flux-and-whole-defect-boundary.md): the earlier positive pin decomposition and Gaussian susceptibility comparisons. Their identities are inherited, not newly claimed.
* [Parallel session 2, collective-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/9511aeb7d09e57e4bb755330e9caa0b088659833/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/collective-response.md) and [conditional-nonlinearity.md](https://github.com/TheorySwampland/ising-model-cache/blob/9511aeb7d09e57e4bb755330e9caa0b088659833/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md), read in full: the actual finite-source integrated budget, its pressure-normalized predictor error, and scalar pin diagnostic. This note adds individual spatial domination, signed coefficient-dominated tests, and normalized mark localization.
* [Parallel session 2, current-pressure.md](https://github.com/TheorySwampland/ising-model-cache/blob/9511aeb7d09e57e4bb755330e9caa0b088659833/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md), read in full for route selection: its additional actual-model exclusions are not needed for any localization estimate proved above.

No numerical experiment or additional independent audit is used.

