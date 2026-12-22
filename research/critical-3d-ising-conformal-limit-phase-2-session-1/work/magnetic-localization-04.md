# Relative capture of the fourth defect by actual pin responses

Date: 2026-10-27 (America/Los_Angeles). Seventh exploration batch, starting from main df84fb4f9a4c238aff8594eac0f2bca520cc3ebe. The root guide and this unit's complete ENTRY.md were reread. These are forward author derivations, without an independent audit, formal verification, numerical premise, or historical-priority claim.

## 1. Results and inherited inputs

The previously unpaid ratio in [magnetic-localization-03.md](magnetic-localization-03.md), (ML46), is bounded below using only the already adopted two-point estimates and the old conditional projection inequality. A stronger frozen Phase 1 fourth-defect growth theorem, transferred to these profiles in this batch, then shows that the ratio tends to one. These two levels of input are kept separate below. Write
\[
X=\sum_iw_i\sigma_i,\qquad
g_i=E[X\sigma_i],\qquad V=EX^2,
\]
\[
K=-\kappa_4(X),\qquad S=\sum_iw_i g_i^3,\qquad
P_{\rm pin}=\sum_iw_i[-\kappa_3(X\mid\sigma_i=+1)].
\tag{PC1}
\]
The old positive decomposition is
\[
K=2S+P_{\rm pin},\qquad S,P_{\rm pin}\ge0.
\tag{PC2}
\]
The letter \(P_{\rm pin}\) denotes a pinned cumulant sum, not thermodynamic pressure.

For either a full Poisson profile at lattice radius \(R\), or a fixed nonnegative compact smooth profile positive on some ball, this note proves
\[
\boxed{\frac{P_{\rm pin}}K\ge\frac12-C R^{-2/3}.}
\tag{PC3}
\]
The estimate is invariant under multiplying all weights by any positive amplitude. It holds for all sufficiently large real \(R\), uniformly in fractional source centers, and needs no positive lower bound on \(K\). In particular \(P_{\rm pin}\ge K/3\) eventually.

When the additional inherited Gaussian growth theorem is used, Section 8 strengthens this to \(P_{\rm pin}/K\to1\), with an explicit vanishing relative error. The old growth theorem is not claimed here as a new lower bound; its transfer and the resulting actual-response consequences are recorded explicitly.

The finite-graph projection inequality behind this conclusion is already in frozen Phase 1, *fourth-cumulant-matrix-and-field-comparison.md*, Section 6.1. Its application here is credited explicitly. The new payment is a critical spatial estimate for its squared-correlation error, followed by the relative pin and finite-strength conclusions.

For the variance-one version of these sources, let \(Q_i(t;X,X)\) be the actual conditional covariance remainder of (ML4), and let \(\mathsf R_t\) be the actual inverse-covariance remainder of [magnetic-inverse-02.md](magnetic-inverse-02.md), (C22). For all sufficiently large \(R\),
\[
\boxed{\frac{Kt}{32}\le\sum_iQ_i(t;X,X)\le Kt,
\quad 0<t\le\tfrac12,}
\tag{PC4}
\]
and
\[
\boxed{\frac{Kt^2}{16}\le
\langle X,\mathsf R_tX\rangle_0
\le\frac12e^{t^2}Kt^2,\quad 0<t\le\tfrac12.}
\tag{PC5}
\]
Thus the proof of the fixed-strength comparison does not require a prior lower bound on \(K\) relative to the maximal-influence error. The stronger inherited growth theorem in Section 8 in fact makes that error negligible relative to \(K\) for these actual profiles; no contrary actual sequence is asserted.

For Poisson sources, the normalized, strength-integrated actual \(Q_i\) measure is tight in physical space without a \(K\) floor. Its spatial marginals satisfy a uniform absolute-continuity modulus, and its strength marginal cannot concentrate at zero. The normalized zero-strength pinned marks also inherit the density, tail and entropy conclusions previously proved only with an extra \(K/P_{\rm pin}\) factor.

Finally, applying (PC3)--(PC4) to the pressure-length bump of parallel session 2 removes the extra regression-subtraction condition in its (PL27)--(PL33). The same removal is also available from the stronger inherited growth input after its profile transfer. The two-point proof here does not need that extra input. The resulting lower bound still deteriorates with the running magnetic amplitude. No nonzero limiting fourth defect or solution of the original conformal-limit problem follows.

## 2. The existing projection inequality and its useful remainder

Initially take a finite zero-field Ising ferromagnet with finite couplings. For distinct sites \(i,j\) write \(q=G_{ij}\). The inherited signed fourth-form projection inequality is
\[
-\kappa_4(X,X,\sigma_i,\sigma_j)
\ge\frac{2q}{1-q^2}
\left(g_i^2+g_j^2-2qg_i g_j\right).
\tag{PC6}
\]
For \(q=0\) the right side is zero; for repeated sites the exact identity is
\(-\kappa_4(X,X,\sigma_i,\sigma_i)=2g_i^2\).
All appearances of \(X\) in this section have nonnegative coefficients.

The same bound can be expressed inside the ordinary one-pin law. This is a useful presentation, not a newly claimed finite-model inequality. Under \(\sigma_i=+1\), spin flip of the original zero-field state gives
\[
E_i^+\sigma_j=G_{ij},\qquad E_i^+X=g_i,\qquad
\operatorname{Cov}_i^+(X,\sigma_j)=g_j-g_iG_{ij}.
\tag{PC7}
\]
Pinning \(i\) produces nonnegative fields on the graph with \(i\) deleted. Apply the already established one-coordinate conditional covariance identity in this law, and discard its positive covariance-contrast part. Summing the coordinate derivative with weights \(w_j\) gives
\[
-\kappa_3(X\mid\sigma_i=+1)
\ge2\sum_{j\ne i}\frac{w_jG_{ij}}{1-G_{ij}^2}
\left(g_j-g_iG_{ij}\right)^2.
\tag{PC8}
\]
The constant contribution \(w_i\sigma_i=w_i\) has zero third cumulant. For \(j\ne i\), the remaining single-spin variance is positive. The sign of the discarded matrix uses the inherited full field-envelope comparison, not an upgrade of entrywise GHS to a signed matrix assertion.

Define
\[
\mathcal T=\sum_{i,j}w_iw_jg_i g_j G_{ij}^2,\qquad
U=\sum_{i,j}w_iw_jg_i^2G_{ij}^3.
\tag{PC9}
\]
Since \(1/(1-G_{ij}^2)\ge1\), multiply (PC8) by \(w_i\) and sum. We may include \(j=i\) after dropping that denominator, because its squared difference is zero. The three expanded terms give
\[
P_{\rm pin}\ge2S-4\mathcal T+2U\ge2S-4\mathcal T.
\tag{PC10}
\]
Indeed the first term is
\[
\sum_{i,j}w_iw_jG_{ij}g_j^2
=\sum_jw_jg_j^3=S.
\]
Equivalently, summing (PC6) and keeping its diagonal identities gives this conclusion through the original Schur bound. This records its exact prior provenance.

The elementary inequality \(g_i g_j\le(g_i^2+g_j^2)/2\), symmetry, and positivity also give
\[
\mathcal T\le\sum_iw_i g_i^2\,(G^{\circ2}*w)_i,\qquad
G^{\circ2}(x)=G(x)^2.
\tag{PC11}
\]
In particular, if \(e=\mathcal T/S<1/2\), then
\[
K\ge4(1-e)S,\qquad
\boxed{\frac{P_{\rm pin}}K\ge\frac{1-2e}{2-2e}.}
\tag{PC12}
\]
These statements are homogeneous and contain no division by an assumed limiting defect.

All finite-source statements pass to the prescribed infinite critical free state. First take finite free boxes with fixed marked sites. Conditioning on the ordinary spin event has probability tending to \(1/2\), and its moments converge. Then truncate the nonnegative summable source. Bounded spins and its \(\ell^1\) norm justify all cumulants and fixed-strength derivatives. The positive sums in (PC8), and the finite nonnegative expressions in (PC9), pass by Tonelli or dominated convergence. No current-conditioned or moment-constrained fiber has been substituted for the ordinary pin law.

## 3. Paying \(\mathcal T/S\) in the original critical spatial model

Let \(\chi_R=\sum_{|x|_\infty\le\lfloor R\rfloor}G(x)\).
We use the actual critical infrared bound and the adopted susceptibility lower bound
\[
0\le G(x)\le\frac{C}{1+|x|},\qquad
\chi_R\ge cR^{4/3}.
\tag{PC13}
\]
The second is the unconditional bound (BL2), proved in parallel session 2's *boundary-load.md* from its explicitly sourced Duminil-Copin--Panis inequality, MMS and infrared input. It has no bounded-pressure-amplitude premise.

The same MMS facts give, for every fixed \(c_0>0\),
\[
\chi_{c_0R}\asymp_{c_0}\chi_R
\tag{PC14}
\]
for sufficiently large \(R\). For dilation above one, bound the added shell by its volume times the axis correlation at a fixed multiple of \(R\), then bound that correlation by \(\chi_R/R^3\) using an \(\ell^1\) ball. The reverse comparison follows by applying the first one at radius \(c_0R\). This is the same fixed-dilation estimate recorded as (PL29) in *pressure-length.md*.

A useful bubble bound follows directly:
\[
B_R:=\sum_{|x|_\infty\le R}G(x)^2
\le C\sqrt{\chi_R}.
\tag{PC15}
\]
For \(L\ge1\), the infrared estimate bounds the contribution from \(|x|\le L\) by \(CL\). Outside that ball, \(G(x)^2\le C L^{-1}G(x)\), so the remainder is at most \(C\chi_R/L\). Take \(L\) comparable to \(\sqrt{\chi_R}\), with harmless integer rounding. If that radius exceeds the containing box, the first estimate alone gives the same conclusion. In particular no pointwise critical power asymptotic is assumed.

### 3.1 Full Poisson sources, including every real center

Let
\[
w_i=b\,p_{R,c}(i),\qquad
p_{R,c}(i)=\left(1+\frac{|i-c|^2}{R^2}\right)^{-s},
\qquad s=3-\Delta\in(2,5/2),
\tag{PC16}
\]
where \(b>0\), \(R\ge1\), and \(c\in\mathbb R^3\) are arbitrary. The elementary log-gradient estimate is
\(|\nabla_i\log p_{R,c}(i)|\le s/R\).
Consequently, for lattice displacements of size at most a fixed multiple of \(R\), the ratio \(w_{i+z}/w_i\) is bounded above and below by fixed constants, independently of \(i,c,b\). This yields
\[
g_i\ge c_s w_i\chi_R.
\tag{PC17}
\]

For \(1\le L\le R\), split the squared-correlation convolution at \(L\). Near \(i\), compare \(w_{i+z}\) with \(w_i\) and use the infrared square sum. Far from \(i\), use \(G^2\le C G/L\). Thus
\[
\frac{(G^{\circ2}*w)_i}{g_i}
\le C_s\frac{L}{\chi_R}+\frac C L.
\tag{PC18}
\]
Since \(\chi_R\le CR^2\), choosing \(L\) comparable to
\(\min(R,\sqrt{\chi_R})\) proves, uniformly in every site,
\[
\boxed{\sup_i\frac{(G^{\circ2}*w)_i}{g_i}
\le C_s\chi_R^{-1/2}\le C_sR^{-2/3}.}
\tag{PC19}
\]
Equations (PC11) and (PC19) pay \(\mathcal T/S\), and hence (PC3), for the complete Poisson source. The source amplitude cancels from this ratio.

### 3.2 Fixed compact positive profiles

Let \(f\ge0\) be bounded, compactly supported in a fixed ball, and bounded below by a positive constant on another fixed ball. Smoothness is not needed in this subsection. Set
\[
w_i=b\,f((i-c)/R).
\tag{PC20}
\]
All constants may depend on these two balls and on \(f\). For \(i\) in the support,
\[
g_i\le C_f b\chi_R,\qquad
(G^{\circ2}*w)_i\le C_f b B_{C_fR}.
\]
On a smaller ball of order \(R\) within the positive region, \(w_i\ge c_fb\) and \(g_i\ge c_fb\chi_R\). Therefore
\[
S\ge c_fb^4R^3\chi_R^3,\qquad
\mathcal T\le C_fb^4R^3\chi_R^2B_{C_fR}.
\tag{PC21}
\]
Equations (PC14)--(PC15) imply
\[
\boxed{\frac{\mathcal T}{S}\le C_f\chi_R^{-1/2}\le C_fR^{-2/3}.}
\tag{PC22}
\]
Fractional centers and real radii change only fixed geometric constants; lattice cubes contained in the positive ball and enclosing the support have comparable radii for all sufficiently large \(R\).

This proves (PC3) for the actual compact bump used later. It also explains why the statement is specific to broad sources. A source concentrated at one spin can have \(P_{\rm pin}=0\), and no graph-uniform positive \(P_{\rm pin}/K\) bound is asserted.

## 4. Consequences for normalized zero-strength pin marks

For Poisson weights define the original four-point tensor and the original one-pin tensor by
\[
W(i,a,b,c)=-\kappa_4(\sigma_i,\sigma_a,\sigma_b,\sigma_c),
\]
\[
H_i(a,b,c)=W(i,a,b,c)-2G_{ia}G_{ib}G_{ic}
=-\kappa_3(\sigma_a,\sigma_b,\sigma_c\mid\sigma_i=+1).
\tag{PC23}
\]
Both are nonnegative; this is the inherited pinned-GHS identity. Their respective four-mark probabilities are
\[
\mathbb L(i,a,b,c)=\frac{w_iw_aw_bw_cW(i,a,b,c)}K,\qquad
\mathbb P(i,a,b,c)=\frac{w_iw_aw_bw_cH_i(a,b,c)}{P_{\rm pin}}.
\]
For sufficiently large \(R\), (PC3) gives the pointwise domination
\[
\boxed{\mathbb P\le3\mathbb L.}
\tag{PC24}
\]
This is a comparison on the unchanged ordered four-mark space. The distinguished pin remains distinguished; no full permutation symmetry of \(H_i\) is claimed.

For its first marginal \(\pi_i=w_i[-\kappa_3(X\mid\sigma_i=+1)]/P_{\rm pin}\), the already proved Poisson Harnack and maximum-mass estimates combine with (PC24) to give
\[
e^{-4s|h|/R}\pi_i\le\pi_{i+h}\le e^{4s|h|/R}\pi_i,
\qquad \sup_i\pi_i\le C_sR^{-3},
\]
\[
\boxed{\pi\{|i-c|>LR\}\le C_sL^{-2\alpha},
\qquad \alpha=s-\tfrac32\in(\tfrac12,1).}
\tag{PC25}
\]
Here the tail is (ML38), (ML46), with the formerly unpaid ratio now bounded by three. No convexity or Minkowski theorem for \(P_{\rm pin}^{1/4}\) is assumed; the two-spin counterexample (ML47) remains valid.

The same interpolation and tail arguments as (ML39)--(ML41) now apply to \(\pi\). For clarity, the Harnack bound and \(R^{-3}\) maximum imply bounded densities and bounded gradients for the multilinear cell interpolation, while (PC25) supplies tightness. Every locally uniform subsequential limit is a probability density satisfying
\[
e^{-4s|x-y|}\rho(y)\le\rho(x)\le e^{4s|x-y|}\rho(y),
\]
hence is strictly positive everywhere. Moments of order \(q<2\alpha\) are uniformly bounded. The entropy obeys
\[
\boxed{H(\pi)=3\log R+O_s(1).}
\tag{PC26}
\]
For the upper entropy bound, compare with the normalized discrete reference
\(R^{-3}(1+|(i-c)/R|)^{-3-\delta}\), for any \(\delta>0\). Nonnegative relative entropy bounds \(H(\pi)\) by \(3\log R+C+(3+\delta)E_\pi\log(1+|x|)\); the last expectation is bounded by (PC25). The maximum-mass bound gives the matching lower bound.

More generally every established geometric upper bound for \(\mathbb L\) transfers through (PC24). This includes the explicitly scoped joint bounds developed in [symmetry-06.md](symmetry-06.md); any scale restrictions of those bounds are preserved. This comparison itself does not establish pair separation or an angular selection sign.

## 5. Relative capture at fixed positive source strength

Normalize the source in Sections 3.1 or 3.2 to \(V=1\), only for the statements of this section. Put \(\eta=\sup_i g_i^2\).
The actual Poisson estimate in magnetic-inverse-02 gives \(\eta\le C/R\). For the compact profile this follows directly from
\[
\sup_i g_i\le C_fb\chi_R,\qquad
V\ge c_fb^2R^3\chi_R,\qquad
\chi_R\le CR^2.
\]
The first bound is uniform also outside the source support. For sites within a fixed multiple of its radius, enclose the translated support in a ball of radius \(C_fR\) and use (PC14). For more distant sites, the MMS radial envelope bounds each correlation to the support by an axis correlation at a fixed multiple of \(R\), which is at most \(C\chi_R/R^3\); there are only \(O_f(R^3)\) source sites. Thus the same bound holds there.
After choosing \(R\) sufficiently large, we may simultaneously assume
\[
\mathcal T/S\le1/8,\qquad \eta\le1/4,\qquad S/K\le2/7.
\tag{PC27}
\]

### 5.1 Scalar Lee--Yang bounds with a fourth-defect factor

Write \(p(t)=\log Ee^{tX}\) and \(d(t)=1-p''(t)\). The accepted paired Lee--Yang product has nonnegative root weights \(\lambda_j\), with
\[
\sum_j\lambda_j=\tfrac12,\qquad
K=12\sum_j\lambda_j^2,\qquad 0<\lambda_j\le\tfrac12.
\]
A possible Gaussian factor in a limit cancels from the expressions below. Direct differentiation of each logarithmic factor gives
\[
d(t)=2\sum_j\lambda_j^2t^2
\frac{3+\lambda_jt^2}{(1+\lambda_jt^2)^2}.
\]
Thus, for every \(t\ge0\),
\[
\frac{Kt^2}{2(1+t^2/2)^2}\le d(t)\le\frac{Kt^2}{2}.
\tag{PC28}
\]
The lower bound discards the nonnegative numerator correction; the upper uses
\((3+x)/(1+x)^2\le3\).

For \(0\le t\le1/2\), termwise differentiation is also positive and gives
\[
-p'''(t)=4t\sum_j\lambda_j^2
\frac{3-\lambda_jt^2}{(1+\lambda_jt^2)^3},
\]
\[
Kt\,\frac{1-t^2/6}{(1+t^2/2)^3}
\le-p'''(t)\le Kt.
\tag{PC29}
\]
Only a scalar positive-source factorization is used. No alternating higher signed-cumulant tensor is inferred. The root sums and derivatives converge uniformly on these bounded real intervals by their summable variance weights.

### 5.2 The actual untransported pin response

At the original tilt \(e^{tX}\), put
\[
A_i(t)=\frac{2w_i m_i(t)c_i(t)^2}{1-m_i(t)^2},
\qquad
Q_i(t)=\frac{w_i(1-m_i(t)^2)}2
\left[\operatorname{Var}_t(X\mid\sigma_i=-1)
-\operatorname{Var}_t(X\mid\sigma_i=+1)\right],
\]
where \(c_i(t)=\operatorname{Cov}_t(X,\sigma_i)\). The inherited exact identity is
\[
-p'''(t)=\sum_i[A_i(t)+Q_i(t)],\qquad A_i,Q_i\ge0.
\tag{PC30}
\]
GHS gives \(m_i(t)\le tg_i\), \(0\le c_i(t)\le g_i\), whence
\[
\sum_i A_i(t)\le\frac{2tS}{1-t^2\eta}.
\tag{PC31}
\]
For (PC27) and \(t\le1/2\), the coefficient in (PC29) is at least
\((23/24)(8/9)^3\), whereas (PC31) divided by \(Kt\) is at most
\((4/7)(16/15)=64/105\). Their difference is greater than \(1/32\). Subtracting proves (PC4).

In particular, for \(0<T\le1/2\),
\[
\frac{KT^2}{64}\le
N_T:=\int_0^T\sum_iQ_i(t)\,dt
\le\frac{KT^2}{2}.
\tag{PC32}
\]
This is relative control. There is no error of order \(\eta\) which might exceed \(K\).

### 5.3 The actual covariance-transported remainder

Work in the original zero-field linear-observable Hilbert space. The already established relative inverse identity is
\[
\mathsf C_t^{-1}=I+\mathsf D_t+\mathsf R_t,\qquad
e^{-t^2}I\preceq\mathsf C_t\preceq I,\qquad
\mathsf D_t,\mathsf R_t\succeq0,
\]
\[
\mathsf D_t=\sum_i
\left[\int_0^t\frac{2w_i m_i(u)}{1-m_i(u)^2}\,du\right]
|\sigma_i\rangle\langle\sigma_i|.
\tag{PC33}
\]
Keeping the source action of its diagonal part, rather than replacing it by the operator-norm bound \(\eta\), gives
\[
\langle X,\mathsf D_tX\rangle_0
\le2S\int_0^t\frac{u}{1-u^2\eta}\,du
\le\frac{St^2}{1-t^2\eta}.
\tag{PC34}
\]
Spectral calculus on the bounded positive relative operator gives
\[
I-\mathsf C_t
\preceq\mathsf C_t^{-1}-I
\preceq e^{t^2}(I-\mathsf C_t).
\]
Its action on \(X\) is therefore between \(d(t)\) and \(e^{t^2}d(t)\). Subtract (PC34), use (PC28) and (PC27), and note
\[
\frac{1}{2(1+1/8)^2}-\frac{(2/7)}{1-1/16}
=\frac{32}{81}-\frac{32}{105}>\frac1{16}.
\]
This proves (PC5).

For an arbitrary fixed \(T>0\), positivity of the integral defining \(\mathsf R_t\) gives a lower bound \(c_TK\) by evaluating at \(\min(T,1/2)\); the upper bound is \(\tfrac12e^{T^2}KT^2\). Thus
\[
\boxed{\langle X,\mathsf R_TX\rangle_0\asymp_T K.}
\tag{PC35}
\]
The integrand still tests \(Z_t=\mathsf C_t^{-1}X\) in the original conditional covariance contrasts, as in (C25). It has not been replaced by \(X\), and no inverse of the entire critical lattice covariance on coefficient space is taken.

## 6. Localizing normalized actual finite-strength responses

This section supplies a fourth-defect-relative spatial bound, which is stronger for normalization purposes than the earlier absolute estimate \(Q_i\le C_Tt\nu_i\).

### 6.1 A positive-source mixed covariance-deficit estimate

For any nonnegative summable coefficients \(u\), put
\[
B(u)=\tfrac12V(u)-\log Ee^{X_u}.
\]
The inherited covariance comparison and GHS give
\[
B\ge0,\quad DB(u)[v]\ge0,\quad
D^2B(u)[v,v]=\operatorname{Var}_0X_v-\operatorname{Var}_uX_v\ge0
\]
for \(v\ge0\). Along \(u+\lambda v\), this last quantity increases with \(\lambda\), by ordinary entrywise GHS. Hence
\[
B(u+\lambda v)\ge \frac{\lambda^2}{2}D^2B(u)[v,v].
\tag{PC36}
\]
The Lee--Yang product and \(\log(1+x)\ge x-x^2/2\) give
\(B(z)\le K(z)/24\). The already proved fourth-root Minkowski inequality then implies
\[
D^2B(u)[v,v]
\le\frac{(K(u)^{1/4}+\lambda K(v)^{1/4})^4}{12\lambda^2}.
\]
Optimizing at \(\lambda=K(u)^{1/4}/K(v)^{1/4}\), with zero cases by continuity, proves
\[
\boxed{
\operatorname{Var}_0X_v-\operatorname{Var}_{tu}X_v
\le \frac43t^2\sqrt{K(u)K(v)},\qquad u,v\ge0.
}
\tag{PC37}
\]
This is a positive-test estimate. It does not claim the same fourth-root expression for an arbitrary signed \(v\).

Now use the positive-semidefinite covariance deficit under the field \(t u\), its Cauchy--Schwarz inequality, and the scalar upper bound in (PC28), whose form is unchanged without variance normalization:
\[
\boxed{
0\le\operatorname{Cov}_0(X_u,X_v)-\operatorname{Cov}_{tu}(X_u,X_v)
\le\sqrt{\frac23}\,t^2 K(u)^{3/4}K(v)^{1/4}.
}
\tag{PC38}
\]
The first sign also follows entrywise. Formula (PC37) uses monotonicity only where it is paid by GHS; it does not differentiate an inequality at an arbitrary point to invent a higher cumulant sign.

### 6.2 The spatial \(Q\) measure

Return to the variance-one Poisson source \(w\). For a deterministic site set \(E\), let \(Y_E=\sum_{i\in E}w_i\sigma_i\). Integrating the exact third-cumulant identity gives
\[
\begin{aligned}
\int_0^T\sum_{i\in E}Q_i(t)\,dt
&\le\int_0^T-\kappa_t(Y_E,X,X)\,dt\\
&=\operatorname{Cov}_0(X,Y_E)-\operatorname{Cov}_{Tw}(X,Y_E)\\
&\le \sqrt{\frac23}\,T^2K(w)^{3/4}K(w\mathbf1_E)^{1/4}.
\end{aligned}
\tag{PC39}
\]
In the middle equality the actual field path is \(tw\). Both testing observables stay fixed. The discarded \(A_i\) are nonnegative, so this is an upper bound for the actual untransported conditional response.

Normalize its finite measure:
\[
\Xi_{R,T}(dt,dx)
=\frac1{N_T}\sum_iQ_i(t)\,dt\,\delta_{(i-c)/R}(dx),
\qquad 0<t<T\le\tfrac12.
\tag{PC40}
\]
Equations (PC32) and (PC39) yield, with \(E/R\) denoting the set of physical sites \(\{(i-c)/R:i\in E\}\),
\[
\Xi_{R,T}((0,T)\times E/R)
\le C\,\frac{K(w\mathbf1_E)^{1/4}}{K(w)^{1/4}}.
\tag{PC41}
\]
No \(K\) floor enters the constant.

The already established Poisson positive-root tail estimate (ML34)--(ML38), applied to \(K\), bounds the right side for \(|i-c|>LR\) by \(C_sL^{-2\alpha}\). Thus
\[
\boxed{\Xi_{R,T}\{|x|>L\}\le C_sL^{-2\alpha}.}
\tag{PC42}
\]
For an arbitrary finite site set \(E\), positivity of the fourth tensor gives
\[
K(w\mathbf1_E)
\le\sum_{i\in E}w_i[-\kappa_4(\sigma_i,X,X,X)]
\le C_s\frac{|E|}{R^3}K(w),
\]
using the already proved \(R^{-3}\) maximum for the normalized full fourth-defect mark. Therefore
\[
\boxed{\Xi_{R,T}\{x\in E/R\}
\le C_s\min\left(1,\left(\frac{|E|}{R^3}\right)^{1/4}\right).}
\tag{PC43}
\]
In particular no \(o(R^3)\) sites can carry a positive fraction of this normalized actual response, even if \(K\to0\).

Spread each spatial atom uniformly over its cell of volume \(R^{-3}\). For a Borel spatial set \(A\), apply (PC43) to superlevel sets of the fractional cell occupations. Layer cake and
\(\int_0^1s^{-1/4}ds=4/3\) give
\[
\widehat\Xi_{R,T}(A)\le C_s|A|^{1/4}.
\tag{PC44}
\]
Here \(\widehat\Xi\) denotes the spatial marginal. These histograms have a uniform weak \(L^{4/3}\) bound. Tightness and the cell displacement \(O(R^{-1})\) imply that every subsequential spatial probability limit is absolutely continuous and satisfies the same modulus. This assertion concerns the spatial marginal; separate marginal bounds do not assert absolute continuity of the full space-strength joint law.

The strength marginal is controlled directly by (PC4) and (PC32):
\[
c\,\frac{t}{T^2}\le\frac{\sum_iQ_i(t)}{N_T}
\le C\,\frac{t}{T^2},\qquad 0<t<T.
\tag{PC45}
\]
Its mass below \(uT\) is at most \(C u^2\). Combining this with (PC42), choose fixed \(L_0\) sufficiently large and fixed \(u_0>0\) sufficiently small. Then, uniformly in large \(R\),
\[
\Xi_{R,T}\{\,|x|\le L_0,\ u_0T\le t\le T\,\}\ge\tfrac12.
\tag{PC46}
\]
This localizes a fixed fraction of the actual nonlinear response in a fixed physical region and away from strength zero. Its unnormalized mass remains of order \(K\), which may vanish.

## 7. A stronger pressure-length pin lower bound

This section adopts, read only, the actual pressure-length estimates of parallel session 2 at the fixed main snapshot. Denote homogeneous pressure by \(P(h)\), and set exactly as in that note
\[
R(h)=P(h)^{-1/3},\quad A(h)=P(h)/h^{4/3},\quad
A_*(h)=\sup_{s\ge h}P(s)/s^{4/3}.
\]
Use its fixed compact smooth bump \(0\le\psi\le1\), equal to one on \(B_2\) and supported in \(B_3\), and
\[
X_h=h\sum_i\psi(i/R(h))\sigma_i,\qquad v_h=EX_h^2.
\]
The already proved (PL19), (PL24) give
\[
v_h\le C_\psi,\qquad
K_h=-\kappa_4(X_h)\ge\frac{c}{A(h)^5A_*(h)^7}.
\tag{PC47}
\]
The pressure amplitude and record arguments proving these estimates are not repeated or newly attributed here.

This bump satisfies Section 3.2 at every sufficiently small \(h\), regardless of its amplitude. Consequently
\[
\boxed{P_{{\rm pin},h}\ge\frac13K_h
\ge\frac{c}{A(h)^5A_*(h)^7}.}
\tag{PC48}
\]
At the exact global records of level \(L\), where \(A(h_L)=A_*(h_L)=L\),
\[
\boxed{P_{{\rm pin},h_L}\ge cL^{-12}.}
\tag{PC49}
\]
There is no additional condition \(R(h_L)\ge C L^3\), \(L^5h_L^{2/3}\ll1\), or a comparison between a separately estimated residual and this small floor. Here the relative estimate (PC3) replaces that subtraction step of the parallel result. Section 8 records that the stronger inherited growth input provides another route to the same replacement, after transfer to compact profiles.

The finite-strength conclusion also applies on a fixed window in the original pressure source convention. Normalize \(Z_h=X_h/\sqrt{v_h}\) when using Section 5, then undo that normalization. If \(\mathcal Q_{X_h}(t)=\sum_iQ_i(t;X_h,X_h)\), exact rescaling gives
\[
\mathcal Q_{X_h}(t)=v_h^{3/2}\mathcal Q_{Z_h}(t\sqrt{v_h}),
\qquad K(Z_h)=K_h/v_h^2.
\]
Choose once and for all \(0<T_\psi\le(2\sqrt{C_\psi})^{-1}\). For all sufficiently small \(h\),
\[
\boxed{\frac{K_ht}{32}\le\mathcal Q_{X_h}(t)\le K_ht
\quad(0<t\le T_\psi),}
\]
\[
\boxed{\int_{T_\psi/2}^{T_\psi}\mathcal Q_{X_h}(t)\,dt
\ge\frac{c_\psi}{A(h)^5A_*(h)^7}.}
\tag{PC50}
\]
Every pin contributing here lies in the fixed physical support of \(\psi\). The field strength interval is fixed and bounded away from zero. At exact records its lower bound is \(c_\psi L^{-12}\).

Thus a positive finite-scale conditional-response budget at the pressure-length bump is now explicit, with exactly the paid magnetic amplitude loss. This differs from local-pressure-response (LP29), whose pressure-density-sized lower bound uses boxes of the longer localization length. Neither statement supplies a uniform nonzero limit at a fixed pressure-scale test.

## 8. Stronger inherited growth and asymptotic equivalence

### 8.1 What the frozen fourth-defect theorem adds

There is an additional, stronger actual-model input. Frozen Phase 1's *gaussian-law-flow-gradient-energy.md*, (6.1), records the native-capacity and weighted-radial-growth theorem
\[
R^{3/4}\log(2+R)\,\mathcal B_G(R)\longrightarrow\infty,
\qquad \mathcal B_G(R)=K_G(R)/V_G(R)^2.
\]
It is an unconditional statement on the full sufficiently large real tail for the original complete Gaussian source. It is also explicitly adopted as (BC4) in *fourth-block-collision-separation.md*. This theorem was already available; neither its growth exponent nor its critical input is newly proved here.

The profile-transfer proof in [normalization-06.md](normalization-06.md), Section 10, now pays its use for the sources of this note. The Gaussian mixture representation bounds the Poisson variance by a constant times the Gaussian variance, while pointwise positive-source domination bounds its fourth defect from below. For a compact profile positive on a ball, the old uniform Gaussian four-mark tail allows a narrower Gaussian to be restricted to that ball while retaining a fixed fraction of its fourth defect. Pointwise comparison pays the variance in the other direction. The proof includes the real-center Gaussian theta correction before dividing by the fourth defect. Consequently, for either source family, uniformly in fractional centers and independently of its positive amplitude,
\[
\boxed{
R^{3/4}\log(2+R)\,\mathcal B_R\longrightarrow\infty,
\qquad \mathcal B_R=K_R/V_R^2.
}
\tag{PC51}
\]
The comparison with the centered Gaussian is at \(R\) for Poisson sources and at \(R/L_f\), for a fixed \(L_f\), for compact profiles. Constants may depend on the fixed profile. The scale factor does not change (PC51).

Let
\[
\eta_R=\sup_i g_i^2/V_R,\qquad
\delta_R=\frac{2S_R}{K_R}.
\]
Since \(\sum_iw_i g_i=V_R\), one has \(S_R\le\eta_RV_R^2\).
The already paid influence bound \(\eta_R\le C/R\), together with (PC2) and (PC51), yields
\[
\boxed{
0\le\delta_R\le\frac{C}{R\mathcal B_R}
=o\!\left(R^{-1/4}\log(2+R)\right),
\qquad
\frac{P_{{\rm pin},R}}{K_R}=1-\delta_R\longrightarrow1.
}
\tag{PC52}
\]
Thus adoption of the stronger old growth theorem gives more than the two-point-only bound (PC3). In particular it would already remove the formerly unpaid ratio in ML46 once this profile transfer is made. Sections 2--3 remain a useful weaker-input derivation, and the finite-strength and spatial response constructions above retain their explicit actual laws. They should not be read as claiming that the old growth input allows \(K_R/V_R^2\) to be smaller than the maximal influence on these profiles.

### 8.2 The actual four-mark laws become equivalent

On the same ordered mark space as in Section 4 define the normalized regression law
\[
\mathbb G_R(i,a,b,c)
=\frac{w_iw_aw_bw_cG_{ia}G_{ib}G_{ic}}{S_R}.
\]
It is a probability because its numerator sums to \(S_R\). The exact pinned identity (PC23) gives
\[
\boxed{
\mathbb L_R=(1-\delta_R)\mathbb P_R+\delta_R\mathbb G_R,
\qquad
\|\mathbb L_R-\mathbb P_R\|_{\rm TV}\le\delta_R\longrightarrow0.
}
\tag{PC53}
\]
Here total variation is \(\sup_A|\mu(A)-\nu(A)|\). This is a finite-mesh identity followed by a quantitative actual-model estimate. It does not replace the distinguished pin by a symmetric mark at finite \(R\).

The two families therefore have the same joint subsequential limits in physical coordinates. Since \(\mathbb L_R\) is permutation symmetric, every such limit of \(\mathbb P_R\) is also fully permutation symmetric. All bounded joint tests, including bounded angular tests and bounded relative-coordinate tests, have differences at most twice their supremum norm times \(\delta_R\). Uniform integrability, where separately paid by the multi-mark tails in symmetry-06, extends this agreement to the stated subcritical product moments. This conclusion does not create all-scale relative separation or a non-Gaussian floor.

### 8.3 Fixed-strength responses retain asymptotically all of their budget

Return to \(V_R=1\) and the actual quantities of Section 5. For a fixed \(0<T<\sqrt6\), set
\[
c_T=\frac{1-T^2/6}{(1+T^2/2)^3}>0.
\]
The same termwise Lee--Yang calculation as (PC29) gives
\(-p'''(t)\ge c_TKt\) on \(0<t\le T\). For sufficiently large \(R\), \(T^2\eta_R<1\), and (PC31) gives
\[
0\le\frac{\sum_iA_i(t)}{-p'''(t)}
\le\frac{\delta_R}{(1-T^2\eta_R)c_T}.
\]
Therefore
\[
\boxed{
\sup_{0<t\le T}
\left|1-\frac{\sum_iQ_i(t)}{-p'''(t)}\right|
\le C_T\delta_R\longrightarrow0,
\qquad 0<T<\sqrt6.
}
\tag{PC54}
\]
No passage to a limiting scalar law is needed. The denominator is positive on this interval by the displayed finite-scale lower bound.

For every fixed \(T>0\), with no restriction \(T<\sqrt6\), the integrated identity gives
\[
N_T=d(T)-\int_0^T\sum_iA_i(t)\,dt,
\qquad
0\le\int_0^T\sum_iA_i(t)\,dt
\le\frac{S_RT^2}{1-T^2\eta_R}.
\]
The same bound holds for \(\langle X,\mathsf D_TX\rangle_0\) by (PC34). Write
\[
J_T=\langle X,(\mathsf C_T^{-1}-I)X\rangle_0\ge d(T)>0.
\]
Using the lower bound in (PC28) yields
\[
\boxed{
0\le1-\frac{N_T}{d(T)}
\le \frac{\delta_R(1+T^2/2)^2}{1-T^2\eta_R},
\qquad
0\le1-\frac{\langle X,\mathsf R_TX\rangle_0}{J_T}
\le \frac{\delta_R(1+T^2/2)^2}{1-T^2\eta_R}.
}
\tag{PC55}
\]
Thus the integrated untransported pin response asymptotically exhausts the scalar covariance deficit, and the transported inverse remainder asymptotically exhausts the source action of the full inverse increment. These are two separate comparisons. In particular \(N_T\), \(J_T\), and their underlying response measures have not been identified with one another.

The extra conclusions in this section come from combining an explicitly credited old defect-growth theorem with the present profile transfer and actual response identities. They remain compatible with \(\mathcal B_R\to0\); the quantitative growth bound is not a positive limiting floor.

## 9. Remaining obstruction and failed shortcuts

The new bounds are relative:
\[
P_{\rm pin}/K\longrightarrow1,\qquad
\langle X,\mathsf R_TX\rangle_0\asymp_T K,
\]
and the normalized actual pin response is spatially tight with a nondegenerate strength marginal. All are compatible with \(K\to0\). The pressure lower bound in (PC48)--(PC50) can also tend to zero because the current and running amplitudes can diverge. No assertion of their boundedness is made.

Several tempting substitutions remain invalid.

* The generic fourth-root triangle inequality for \(P_{\rm pin}\) is false, as the two-spin example in ML47 shows. Its tail control here comes from the original \(K\), the spatially paid ratio, and the positive tensor comparison.
* A constant-spin or isolated microscopic source does not satisfy (PC3); its \(P_{\rm pin}\) may vanish. The critical broad-source squared-correlation payment is essential.
* The finite-strength spatial estimate uses the true integrated \(Q_i\), while the inverse action retains the covariance-transported test \(\mathsf C_t^{-1}X\). These two measures are not silently identified.
* No mixed higher-cumulant sign is obtained from the scalar Lee--Yang product. The mixed bound (PC37) instead uses convexity, GHS monotonicity where applicable, and the old fourth-root Minkowski theorem.
* Ordinary spin pins preserve a ferromagnetic conditional model with the stated field envelope. Exact block-moment constraints are different. The actual constrained-fiber sign obstruction in [retained-response-06.md](retained-response-06.md) does not affect this proof, and this proof does not assign GHS to those fibers.

The next unpaid estimate is the size of \(K\) itself, or an equivalent positive floor for the actual response already localized in (PC46). Summing the old rooted source-growth term across scales is not a substitute: the frozen pinned-root source-flux note already proves that its normalized tail is integrable. Fixed pure-power amplitude, full-real-mesh law uniqueness, and special conformal covariance remain open.

## 10. Source and derivation record

* Frozen Phase 1, [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7, read in full for this application: full signed field-envelope order, exact conditional Schur identities, Section 6.1 projection bound, and fourth-root Minkowski are prior inputs.
* Frozen Phase 1, [pinned-root-source-flux-and-whole-defect-boundary.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/pinned-root-source-flux-and-whole-defect-boundary.md), blob a5688d03ef921ff7eda9e95cd98717e75394dd36, read in full: the earlier positive pin identity and its earlier provenance, and the finite all-real rooted-flux tail. None is claimed as a new result here.
* Frozen Phase 1, [gaussian-law-flow-gradient-energy.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-law-flow-gradient-energy.md), blob 40df2e0064ab7415e42bf4893a81209dc0cc439c, read in full: Section 6, especially (6.1), explicitly records the existing unconditional Gaussian normalized fourth-defect growth theorem and its native-capacity/radial-growth provenance. The growth theorem is an inherited input, not a result of this batch.
* Frozen Phase 1, [fourth-block-collision-separation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fourth-block-collision-separation.md), blob 69b2d6aa2cc34ae6d0581ffad514faed5881eb8b, read in full: (BC4) adopts that same growth bound; its existing Gaussian mark-tail input is used in the profile transfer, with its primary scope and source recorded in normalization-06.
* [normalization-06.md](normalization-06.md), Section 10: this batch's explicit variance/fourth-defect comparisons transfer the old Gaussian growth theorem to full Poisson and fixed compact positive profiles, with real-scale and fractional-center errors paid before normalization. Section 8 above uses only that transfer, the old pin identity, and the previously paid influence estimate.
* [magnetic-inverse-01.md](magnetic-inverse-01.md), (I9)--(I12), and [magnetic-inverse-02.md](magnetic-inverse-02.md), (C15)--(C25): the actual conditional decomposition, bounded relative inverse, and covariance-transported response.
* [normalization-03.md](normalization-03.md), (M9)--(M13), and [normalization-04.md](normalization-04.md): scalar Lee--Yang factorization with Gaussian-component conventions and the accepted covariance-deficit framework.
* [magnetic-localization-03.md](magnetic-localization-03.md), (ML32)--(ML46): the existing full-mark Poisson geometry, positive-root tail estimate and the previously unpaid pinned tail ratio. Sections 3--6 above supply the new relative and actual-response payments.
* Parallel session 2, [boundary-load.md](https://github.com/TheorySwampland/ising-model-cache/blob/df84fb4f9a4c238aff8594eac0f2bca520cc3ebe/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md), blob b758f7a1e91cd4b2ed42f3ef687b1286030559a8: unconditional \(\chi_R\ge cR^{4/3}\), with the published DCP, MMS and infrared inputs already read and adopted in the preceding batch.
* Parallel session 2, [pressure-length.md](https://github.com/TheorySwampland/ising-model-cache/blob/df84fb4f9a4c238aff8594eac0f2bca520cc3ebe/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-length.md), blob 2a63dbe410b33380718f7dc0e7d8e961fac1d728, and [local-pressure-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/df84fb4f9a4c238aff8594eac0f2bca520cc3ebe/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/local-pressure-response.md), blob 36ef47bc11cde48d81f4abe829c547518616f1fb, both read in full: actual pressure-length fluctuation bounds and running amplitudes, and the distinct longer-box localization estimates. Only the new pin capture and fixed-strength deduction from their paid total fourth defect are claimed here.

The new calculations and applications are the broad-source bubble payment of the old projection bound using only two-point inputs, the explicit relative finite-strength and transported-action bounds, fourth-defect-relative localization of the actual response, and the pressure-length pin consequence. With the separately credited old fourth-defect growth input and this batch's profile transfer, one obtains the stronger asymptotic pin capture and actual-law comparisons in Section 8. All source amplitudes, actual probability laws and scale restrictions remain explicit.

