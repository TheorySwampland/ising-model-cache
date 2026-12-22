# Curvature reduces to one actual scalar descendant

Date: 2026-10-28 (America/Los_Angeles). Fourth exploration batch, starting from main at 64f94979ed2fff7b8623f0e20c02447b33f4c6db. The session-9 ENTRY.md was reread in full. This is an author derivation and source adoption, without an additional independent review.

**Fifth-batch continuation.** The [scalar-annulus note](scalar-improvement-annuli.md)
constructs the associated improvement on its actual staggered grids,
retains the linked trace contact, and bounds its magnetic response uniformly
over expanding conformal annuli. Target-power M0 makes this response vanish
for every radius schedule. The whole random observable has a narrower,
explicit radius window. The [Laplace extension](even-core-laplace-control.md)
also supplies all finite mixed moments of the fixed-test even fields.
Neither result proves the unconditional scalar susceptibility deficit or
controls the raw signed stress remainder.

## 1. New conclusion

The retained curvature in the preceding [scalar-center note](scalar-center-curvature.md) has a sharper original-model description. Its raw shear part and all differences between the three even face-diagonal orientations vanish in ordinary $L^2$ at rate $O(a^{1/2})$. After retaining the exact midpoint grids and paying the changes of anchor, only one scalar remains:

$$
\boxed{\mathcal K_a(w)
=-\frac16\,\mathcal E_a^\square(\Delta w)
+O_{L^2(\mu_c)}(a^{1/2}).}
\tag{B4.1}
$$

Here $\mathcal K_a(w)$ is the actual centered random observable whose covariance is the complete curvature in B3.29, and

$$
\mathcal E_a^\square(h)
=a^2\sum_{x\in\mathbb Z^3}
h\!\left(a(x+\tfrac12(1,1,1))\right)
\big(E^\square_x-\mu_c E^\square_x\big).
\tag{B4.2}
$$

The bounded local observable $E^\square_x$ is the average of the twelve two-spin face-diagonal products of the unit cube based at $x$. It is invariant under the full cubic symmetry group about the cube center. Formula (B4.1) uses its actual cube centers.

This removes all anisotropic order-one curvature channels without assuming an anomalous exponent or a local-odd matching rate. It does **not** prove that the remaining scalar descendant vanishes.

There is also a sharp criterion phrased in its actual nonnegative covariance:

$$
C_\square(y)
=\operatorname{Cov}(E^\square_0,E^\square_y),
\qquad
\chi_\square(R)=\sum_{|y|_\infty\le R}C_\square(y).
\tag{B4.3}
$$

The following three conditions are equivalent on all sufficiently large real scales:

1. $\chi_\square(R)=o(R)$.
2. $\mathcal E_a^\square(h)\to0$ in $L^2$ for every fixed $h\in C_c^\infty(\mathbb R^3)$.
3. $\mathcal K_a(w)\to0$ in $L^2$ for every fixed $w\in C_c^\infty(\mathbb R^3)$.

The original infrared bound gives only $\chi_\square(R)\le CR$. If the first condition fails, there are a fixed compact smooth $w$ and a sequence of real meshes along which the norm of $\mathcal K_a(w)$ stays positive. This is a conditional dichotomy for a specified original-Ising observable, not an assertion that either branch has been settled.

## 2. Actual random observables and the curvature convention

All expectations are in the prescribed zero-field critical nearest-neighbor infinite-volume free Ising state $\mu_c$. Let $e_1,e_2,e_3$ be the coordinate vectors and $u=e_1+e_2+e_3$.

For $i<j$, use the two products on the plaquette based at $x$:

$$
A^-_{ij}(x)=\sigma_{x+e_i}\sigma_{x+e_j},
\qquad
A^+_{ij}(x)=\sigma_x\sigma_{x+e_i+e_j}.
\tag{B4.4}
$$

Their common physical midpoint is
$z_{ij}(x)=a(x+(e_i+e_j)/2)$. Define

$$
E_{ij}(x)=\frac12(A^-_{ij}(x)+A^+_{ij}(x)),
\qquad
Q^0_{ij}(x)=\frac{\beta_c}{2}(A^-_{ij}(x)-A^+_{ij}(x)).
\tag{B4.5}
$$

The notation $Q^0_{ij}(x)$ here indexes the actual plaquette by its integer base; its physical position remains $z_{ij}(x)$. Cubic symmetry gives a common mean $m_{\rm d}=\mu_cE_{ij}=G(e_1+e_2)$ and $\mu_cQ^0_{ij}=0$.

For fixed real $w\in C_c^\infty$, the centered curvature observable is exactly

$$
\begin{aligned}
\mathcal K_a(w)=-\frac{a^2}{12}\sum_{i<j}\sum_x
\big[&
(\partial_i^2+\partial_j^2)w(z_{ij}(x))
       (E_{ij}(x)-m_{\rm d})\\
&+\frac{2}{\beta_c}\partial_i\partial_jw(z_{ij}(x))
       Q^0_{ij}(x)\big].
\end{aligned}
\tag{B4.6}
$$

Consequently the retained response in B3.29 is
$\mu_c[\mathcal K_a(w)\Phi_a(f)\Phi_a(g)]$ with no extra lattice-volume factor. Internal and external spin coincidences remain part of these actual covariances. In particular, nothing replaces a product $\sigma_y^2$ by a Wick contraction.

### A useful strengthening of the preceding Taylor remainder

Write $P_w=\sum_xw(ax)P_x$, with the exact scalar from the preceding notes, and define the actual-grid leading observable

$$
\begin{aligned}
\mathcal H_a(w)={}&\frac13\sum_{i,x}w(ax)
\{\sigma_{x-e_i}\sigma_{x+e_i}-G(2e_i)\}\\
&-\frac13\sum_{i<j,x}w(z_{ij}(x))
\{A^-_{ij}(x)+A^+_{ij}(x)-2m_{\rm d}\}.
\end{aligned}
\tag{B4.7}
$$

The exact opposite-diagonal weight identity B3.24, expanded through second order, gives

$$
\boxed{P_w-\mu_cP_w
=\mathcal H_a(w)+\mathcal K_a(w)+\mathcal R_a(w),
\qquad \|\mathcal R_a(w)\|_2\le C_w a^2.}
\tag{B4.8}
$$

This is now an ordinary random-variable estimate. To justify the rate, the even Taylor remainder assigns coefficients $O(a^4)$ to a fixed finite collection of actual pair observables on $O(a^{-3})$ anchors. Lebowitz and the original infrared bound give, for every pair of these fixed local records,

$$
|\operatorname{Cov}(F_x,H_y)|
\le C(1+|x-y|)^{-2}.
\tag{B4.9}
$$

Thus a coefficient array bounded by $Aa^r$ on a fixed compact physical support has variance at most

$$
C A^2 a^{2r}
\sum_{x,y\in\Lambda_{C/a}}(1+|x-y|)^{-2}
\le C A^2 a^{2r-4}.
\tag{B4.10}
$$

Use $r=4$ for (B4.8). The finitely many overlapping or identical pairs are covered by $G(0)=1$ and bounded spins. No field normalization or moment hypothesis is needed in (B4.8).

## 3. Signed variance bounds remove the anisotropic channels

### 3.1 The actual shear

The inherited shear-spectral estimate S3 proves, for every finite signed array $h$,

$$
\operatorname{Var}\sum_xh_x
\{\sigma_x\sigma_{x+e_i+e_j}
-\sigma_{x+e_i}\sigma_{x+e_j}\}
\le C\sum_x|h_x|^2.
\tag{B4.11}
$$

Its displayed interface identifies this observable as $-2Q^0_{ij}/\beta_c$ at exactly the plaquette center used in (B4.6). Applying (B4.11) to the smooth profile in the second line of (B4.6) gives

$$
\left\|\frac{a^2}{6\beta_c}
\sum_{i<j,x}\partial_i\partial_jw(z_{ij}(x))Q^0_{ij}(x)
\right\|_2\le C_w a^{1/2}.
\tag{B4.12}
$$

This uses the ordinary signed variance theorem. It requires no separating reflection plane or support condition on an external observable.

### 3.2 A face-diagonal application of the same matrix slicing method

For $\{i,j,k\}=\{1,2,3\}$, set

$$
E_i(x)=E_{jk}(x)
=\frac12\{\sigma_x\sigma_{x+e_j+e_k}
+\sigma_{x+e_j}\sigma_{x+e_k}\},
\qquad D_{ij}(x)=E_i(x)-E_j(x).
\tag{B4.13}
$$

The inherited anisotropic-bond proof extends to these specified records because its actual reflection and line-kernel hypotheses hold exactly:

* Exchanging coordinates $i,j$ maps $E_i(x)$ to $E_j(\rho_{ij}x)$, hence maps $D_{ij}(x)$ to $-D_{ij}(\rho_{ij}x)$.
* Relative to $q(x)=x_i-x_j$, all spins occurring in $D_{ij}(x)$ have coordinates in $q(x)+\{-1,0,1\}$.
* $D_{ij}=D_{ik}-D_{jk}$ holds pointwise.
* Along each body-diagonal line, expansion into the finitely many pair covariances and (B4.9) give an absolutely summable kernel.

For completeness, the matrix argument can be recorded without appealing to a representation-theoretic irrelevance claim. Let $v=e_i-e_j$ and fix one of the two parity classes of $q$. For any finite tangential set, form
$X_n=(D_{ij}(r+nv+z))_z$ and $C_n=\mu_c[X_0X_n^{\mathsf T}]$.
Reflection in $q=q(r)$ and translation give $C_{-n}=C_n=C_n^{\mathsf T}$; ordinary covariance positivity gives $-C_0\preceq C_1\preceq C_0$.
For $n\ge2$, reflection in $q=q(r)+n$ maps $X_n$ to $-X_0$ and all endpoints lie strictly on its positive side. Original diagonal site-plane reflection positivity therefore gives $A_n=-C_n\succeq0$.

The covariance of the average of $L$ consecutive layers gives
$\sum_{n\ge2}A_n\preceq C_0/2+C_1\preceq3C_0/2$.
The ordinary matrix Fourier density consequently satisfies
$0\preceq\mathcal C(t)\preceq6C_0$. Matrix Parseval, followed by the two parity classes, proves

$$
\operatorname{Var}\sum_xh_xD_{ij}(x)
\le12\sum_c
\operatorname{Var}\sum_{x_i-x_j=c}h_xD_{ij}(x).
\tag{B4.14}
$$

Every layer may have its own signed tangential profile. Thus the identity
$D_{ij}=D_{ik}-D_{jk}$ permits a second application of (B4.14), for the two other diagonal normals, to the already sliced arrays. Each resulting intersection is a line parallel to $u=(1,1,1)$. The line estimate

$$
|\mu_c[D_{ij}(0)D_{ij}(nu)]|
\le C(1+|n|)^{-2}
\tag{B4.15}
$$

and one-dimensional Schur then give the new specified-observable consequence

$$
\boxed{\operatorname{Var}\sum_xh_xD_{ij}(x)
\le C\sum_x|h_x|^2.}
\tag{B4.16}
$$

The proof has used the ordinary covariance form twice; no multiplication of different OS forms is involved. The local width fixes the exceptional first lag, and (B4.15) includes every collision through its bounded short-distance terms. These facts are what allow the inherited method to apply to face diagonals rather than assuming that its nearest-neighbor theorem already covered them.

In particular,

$$
\left\|a^2\sum_xh(ax)(E_i(x)-E_j(x))\right\|_2
\le C_h a^{1/2}.
\tag{B4.17}
$$

## 4. Complete center bookkeeping and the single scalar

First replace only the deterministic weight in the even part of (B4.6):
$h_{jk}(z_{jk}(x))$ by $h_{jk}(ax)$, where
$h_{jk}=(\partial_j^2+\partial_k^2)w$.
The difference is $O(a)$ on a fixed compact collar. In (B4.10), its coefficient after the outside $a^2$ has $r=3$, so the resulting random-variable error is $O_{L^2}(a)$.

Define $\overline E(x)=(E_1(x)+E_2(x)+E_3(x))/3$ and
$h_i=(\Delta-\partial_i^2)w$. The exact algebra

$$
\sum_ih_iE_i
=2(\Delta w)\overline E
+\frac13\sum_{i<j}(h_i-h_j)(E_i-E_j)
\tag{B4.18}
$$

combined with (B4.17) removes the second term after multiplication by $a^2$. Hence the even curvature equals

$$
-\frac{a^2}{6}\sum_x(\Delta w)(ax)
\{\overline E(x)-m_{\rm d}\}
+O_{L^2}(a^{1/2}).
\tag{B4.19}
$$

To obtain a fully cubic representative at one actual center, set

$$
\boxed{E^\square_x
=\frac16\sum_{i=1}^3\{E_i(x)+E_i(x+e_i)\}.}
\tag{B4.20}
$$

Each $E_i$ is half the sum of the two diagonals on one face; the six faces in (B4.20) therefore give coefficient $1/12$ to each of the twelve pairs. Its mean is again $m_{\rm d}$.

The difference from the anchor average is the exact finite difference

$$
E^\square_x-\overline E(x)
=\frac16\sum_i(E_i(x+e_i)-E_i(x)).
\tag{B4.21}
$$

In a compactly weighted sum, move this integer shift onto the weight:

$$
\sum_xh(ax)(E_i(x+e_i)-E_i(x))
=\sum_x\{h(a(x-e_i))-h(ax)\}E_i(x).
\tag{B4.22}
$$

The coefficient is $O(a)$; (B4.10) again gives an $O_{L^2}(a)$ error after multiplication by $a^2$. Replacing $h(ax)$ by $h(a(x+u/2))$ is another deterministic $O(a)$ coefficient change at the same integer cube anchor, with the same paid error. It is not a reindexing of a half-integer grid as the vertex grid.

Equations (B4.12), (B4.19)--(B4.22) prove (B4.1), with all plaquette, vertex and cube centers explicitly retained. Together with (B4.8) they give the optional whole-observable form

$$
P_w-\mu_cP_w
=\mathcal H_a(w)-\frac16\mathcal E_a^\square(\Delta w)
+O_{L^2}(a^{1/2}).
\tag{B4.23}
$$

The unscaled leading fusion observable $\mathcal H_a(w)$ remains unestimated.

For any family of actual observables $F_a$ with $\sup_a\|F_a\|_2<\infty$,

$$
\mu_c[\mathcal K_a(w)F_a]
=-\frac16\mu_c[\mathcal E_a^\square(\Delta w)F_a]
+O_w(a^{1/2})\sup_a\|F_a\|_2.
\tag{B4.24}
$$

Thus the reduction applies at actual spin-field variance normalization to every fixed polynomial cylinder and to compact families of entire sources, using the inherited uniform spin moments and exponential envelopes. It also holds under the original M0 premise wherever those uniform moments are used. No quantitative local-odd projection is needed.

## 5. The exact scalar susceptibility criterion

Because (B4.20) is a positive average of even spin monomials, GKS gives
$C_\square(y)\ge0$. Lebowitz applied to each of the finitely many pair pairs, followed by $ab\le(a^2+b^2)/2$, gives a finite offset set $\mathcal D$ with

$$
0\le C_\square(y)
\le C\sum_{\delta\in\mathcal D}G(y+\delta)^2
\le \frac{C'}{(1+|y|)^2}.
\tag{B4.25}
$$

All three inequalities concern the original measure. They include repeated endpoints; no collision set has been deleted. In particular $\chi_\square(R)\le CR$.

For every compact bounded $h$, the exact variance sum gives

$$
\boxed{\|\mathcal E_a^\square(h)\|_2^2
\le C_h\,a\,\chi_\square(C_h/a).}
\tag{B4.26}
$$

For a nonnegative compact bump $\rho_0\ge1$ on $[-2,2]^3$, overlap counting also gives

$$
\|\mathcal E_{1/R}^\square(\rho_0)\|_2^2
\ge c_{\rho_0}\,\frac{\chi_\square(R)}{R}
\quad(R\ \hbox{sufficiently large}).
\tag{B4.27}
$$

To see the lower bound, keep displacements $|y|_\infty\le R$ and the $cR^3$ cube anchors for which both endpoints of the translated bump lie in its unit plateau. All retained summands are nonnegative. Integer rounding and the cube-center shift only change the fixed constants.

Consequently conditions 1 and 2 in Section 1 are equivalent; (B4.1) gives $2\Rightarrow3$.

### Why a surviving scalar cannot hide from every Laplacian weight

It remains to prove $3\Rightarrow1$, rather than declaring that a zero-integral weight removes the scalar.

Suppose $\chi_\square(R_n)/R_n\ge\epsilon>0$ along real $R_n\to\infty$, and let $a_n=1/R_n$. On cells $a_n(y+[-1/2,1/2)^3)$ define

$$
H_n(v)=a_n^{-2}C_\square(y).
\tag{B4.28}
$$

The last inequality in (B4.25) bounds these nonnegative functions by
$C(a_n+|v|)^{-2}$. They are uniformly bounded in $L^p$ on every compact set for any $1<p<3/2$. Extracting a diagonal weak subsequence gives

$$
H_n\rightharpoonup H,\qquad
0\le H(v)\le C|v|^{-2},
\tag{B4.29}
$$

locally in $L^p$. A fixed compact nonnegative test equal to one on a slightly enlarged unit cube has integral against $H_n$ at least $\epsilon$; hence $H\ne0$.

For compact smooth $h,k$, ordinary Riemann sums for their translated product, together with the locally integrable bound in (B4.29), give the covariance limit

$$
\mu_c[\mathcal E_{a_n}^\square(h)\mathcal E_{a_n}^\square(k)]
\longrightarrow
Q_H(h,k)
:=\iint h(x)k(y)H(y-x)\,dx\,dy.
\tag{B4.30}
$$

For clarity, the lattice expression is
$a_n\sum_y C_\square(y)
[a_n^3\sum_xh(a_n(x+u/2))k(a_n(x+y+u/2))]$.
The bracket converges uniformly to $\int h(z)k(z+a_ny)\,dz$ on the relevant compact displacement set, with $O(a_n)$ error. The total mass multiplying that error is bounded by (B4.25). This proves (B4.30) while retaining the cube centers and all near-diagonal contributions.

The limiting bilinear form $Q_H$ is positive semidefinite. If condition 3 held, (B4.1) and (B4.30) would give
$Q_H(\Delta w,\Delta w)=0$ for every compact smooth $w$. Cauchy--Schwarz for this positive form then gives $Q_H(\Delta w,h)=0$ for every pair $w,h$. Equivalently $\Delta H=0$ in the sense of distributions.

A distributional harmonic function which is locally integrable is smooth. The global bound $0\le H(v)\le C|v|^{-2}$ forces this harmonic function to be zero: it is bounded and tends to zero at infinity, so the usual harmonic Liouville theorem applies. This contradicts $H\ne0$.

Therefore some fixed compact smooth $w$ has $Q_H(\Delta w,\Delta w)>0$, and

$$
\lim_n\|\mathcal K_{a_n}(w)\|_2^2
=\frac1{36}Q_H(\Delta w,\Delta w)>0.
\tag{B4.31}
$$

This proves the claimed equivalence and the saturated alternative. A nonzero curvature variance does not by itself give a nonzero mixed response with the spin field; independence or orthogonality to that field has not been excluded.

## 6. Spin infrared unsaturation is sufficient, without an exponent

Define the actual truncated susceptibility and bubble

$$
\chi_{\rm s}(R)=\sum_{|y|_\infty\le R}G(y),
\qquad
\mathscr B(R)=\sum_{|y|_\infty\le R}G(y)^2.
\tag{B4.32}
$$

The finite shifts in (B4.25) give
$\chi_\square(R)\le C\mathscr B(R+C_0)$.
Hence

$$
\mathscr B(R)=o(R)
\quad\Longrightarrow\quad
\mathcal K_a(w)\to0\ \hbox{in }L^2
\tag{B4.33}
$$

for every fixed $w$, with the explicit bound obtained by combining
(B4.1) and (B4.26).

Under the already known infrared upper bound, bubble unsaturation and susceptibility unsaturation are equivalent; no strictly positive exponent is needed. Put
$r_R=\chi_{\rm s}(R)/R^2$ and $s_R=\mathscr B(R)/R$.
Cauchy--Schwarz gives

$$
r_R^2\le C s_R.
\tag{B4.34}
$$

For $1\le L\le R$, split the bubble into the inner cube and its complement. The infrared bound yields

$$
\mathscr B(R)
\le C L+\frac{C}{L}\chi_{\rm s}(R).
\tag{B4.35}
$$

Choosing $L$ comparable to $\min(R,\sqrt{\chi_{\rm s}(R)})$, with rounding absorbed, proves

$$
s_R\le C\big(\sqrt{r_R}+R^{-1}\big).
\tag{B4.36}
$$

Thus, on all real scales,

$$
\boxed{\mathscr B(R)=o(R)
\quad\Longleftrightarrow\quad
\chi_{\rm s}(R)=o(R^2).}
\tag{B4.37}
$$

For the positive compact bump used to define the spin variance $V_R$, elementary overlap counting supplies constants $\eta,M,c,C>0$ with

$$
cR^3\chi_{\rm s}(\eta R)
\le V_R\le CR^3\chi_{\rm s}(MR).
\tag{B4.38}
$$

Consequently the corresponding **all-scale** condition $V_R=o(R^5)$ is equivalent to either condition in (B4.37). The fixed dilation factors in (B4.38) are retained; no equivalence along an arbitrary unrescaled sparse sequence is inferred from that display alone.

The earlier two-spin response bound $O(V_R/R^5)$ already vanishes under this condition. The new statement is stronger in its observable scope: it controls the entire curvature random variable in $L^2$, and therefore all uniformly $L^2$-bounded probes through (B4.24). More specifically, $\chi_\square(R)=o(R)$ suffices even when no spin infrared-unsaturation estimate is available. No converse comparison of $\chi_\square$ with the spin bubble has been established here.

## 7. Boundary of the result

The quantitative advancement is unconditional:

* The actual-grid Taylor remainder is $O_{L^2}(a^2)$.
* The raw shear curvature is $O_{L^2}(a^{1/2})$.
* The three even face-diagonal orientations coincide at the $a^2$ normalization up to $O_{L^2}(a^{1/2})$.
* All center changes used to form one cubic cube scalar cost only $O_{L^2}(a)$.

The remaining curvature is the explicit scalar descendant in (B4.1). Its vanishing is equivalent to the actual scalar susceptibility condition in Section 5 and follows from the stronger spin infrared-unsaturation condition in Section 6. None of these little-$o$ conditions is proved unconditionally here.
The companion [even-core thermal envelope](even-core-thermal-envelope.md),
EC32, proves suppression at the target pure power under M0 on the same
meshes: the variance of the $a^2$ even field is at most
$C\sqrt M\,a^{5/2}/|b_a|$, which vanishes for $\Delta>1/2$.

Local-odd projection does not remove this even channel. A qualitative projection error cannot be multiplied by an inverse mesh power, and ordinary centering does not identify an even thermal scaling field. The result neither constructs a normalized conserved stress nor proves a scalar OPE, the required trace Ward identity, a fixed pure-power spin limit, or non-Gaussianity.

All constants above concern fixed compact profiles. Expanding shells require their explicit support and derivative budgets.

## Source record

* [Scalar center curvature at baseline 64f94979](https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/scalar-center-curvature.md): the exact actual-midpoint identity B3.24 and curvature B3.29 used to define (B4.6)--(B4.8).
* [Actual plaquette shear: signed variance and a two-direction Dirichlet bound](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/shear-spectral-estimate.md), S3 and Section 7: the inherited ordinary signed variance and exact relation to $Q^0_{ij}$. Read in full in this batch. The stronger OS refinements are not needed here.
* [Anisotropic bond variance, fixed source version](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance.md): the diagonal-reflection matrix slicing method, applied here only after establishing the exact transformation, support width, algebra and line estimate for the new face-diagonal records. Read in full in this batch.
* [Analytic scalar response at the same baseline](https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/analytic-scalar-response.md): inherited uniform moment and compact entire-source bounds used only when applying (B4.24) to normalized spin-field probes.
* [Duminil-Copin--Panis, arXiv:2404.05700v2, equation (1.6)](https://arxiv.org/html/2404.05700v2#S1.E6): the original critical infrared upper bound already directly checked in the earlier batch and reused here. No positive anomalous exponent or asymptotic saturation theorem is imported.

The face-diagonal variance application, the reduction to one cube scalar with paid centers, the random-variable Taylor remainder, and the observable-specific susceptibility dichotomy are the additions in this batch. The general signed shear theorem and matrix slicing method are inherited inputs.

