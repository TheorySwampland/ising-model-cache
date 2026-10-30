# Collective source modes and separated correlation paths on the critical mesh

Twenty-fifth exploration batch for phase-2-session-1. Date: 2026-10-29 (UTC). Starting remote main: `0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12`; preceding own batch: `0b0279a3e709174b94e363dde490f7096df736fb`. The root guide and unit entry were read in full. These are author exploration derivations, not an independent review or a claim of literature priority.

## Outcome

The actual critical mesh from VG19 has two different spectral properties. Its overlap covariance has an empirical eigenvalue distribution approaching the diagonal value, and every fixed number of its coordinates approaches independent unbiased spins. Nevertheless, a positive fraction of the original source direction lies in a positive spectral subspace of vanishing relative dimension. The full overlap record stays a fixed positive total-variation distance from the independent-spin law. The corresponding actual Gaussian output stays separated from the independent-input output at every fixed positive observation time.

A second result pays a class of source-sensitive higher-feature diagrams. An open spin-correlation path with the original source at its two ends has a uniformly summable squared norm. Up to a vanishing relative error, its observation labels are mutually separated by distance
\(m_R^2\asymp B_R^{2/3}\), much larger than the actual observation spacing \(m_R\asymp B_R^{1/3}\). Repeated-label paths and squared-correlation reunion diagrams have still smaller bounds. These statements concern the displayed original correlation diagrams; no posterior or cumulant expansion is assumed to have these coefficients.

The original compact source, its normalization, the critical state, and the fixed coordinate allocation are retained. No all-scale signal floor or complete even-posterior estimate is proved.

## 1. The actual source and one fixed allocation

Work in the prescribed nearest-neighbor critical free state on \(\mathbb Z^3\). Let
\[
G(x)=\mu(\sigma_0\sigma_x),\qquad
\chi_R=\sum_{x\in\Lambda_R}G(x),\qquad
B_R=\sum_{x\in\Lambda_R}G(x)^2,\qquad
Q_R=\frac{\chi_R^2}{R^3B_R}.
\]
Keep a fixed nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\), the original amplitude \(b_R>0\), and
\[
X_R=b_R\sum_x f(x/R)\sigma_x,\qquad
C_R=E X_R^2,\qquad
h_i=\frac{(E X_R\sigma_i)^2}{C_R}.
\tag{MP1}
\]
Take precisely the VG19 regular mesh \(I_R\) in a fixed positivity cube of \(f\), with spacing
\(m=m_R=\lceil B_R^{1/3}\rceil\), and put \(N=|I_R|\). The inherited estimates are
\[
N\asymp_f\frac{R^3}{B_R},\qquad
h_i\asymp_f\frac{\chi_R}{R^3}\quad(i\in I_R),\qquad
B_R\longrightarrow\infty,\qquad B_R\le C R.
\tag{MP2}
\]
They hold at all sufficiently large real \(R\). In particular \(m\to\infty\), \(m^3\asymp B_R\), and \(m^2=o(R)\).

Write \(K_{ij}=G(i-j)^2\) for the original overlap covariance on \(I_R\). Choose the constant \(C_K\ge1\) in the VG17 row-sum proof large enough that
\[
\max_i\sum_jK_{ij}\le C_K(1+B_R/m^3)\le2C_K.
\]
This is one choice of the same fixed VG allocation; it is made once, independently of \(R\). Define
\[
u_0=(2C_K)^{-1/2},\qquad
K'=u_0^2 K\preceq I,\qquad
E=K'-u_0^2I=u_0^2(K-I),\qquad
\rho=1-u_0^2<1.
\tag{MP3}
\]
The matrix \(E\) is symmetric, entrywise nonnegative, and has zero diagonal. Its row sums and operator norm are at most \(\rho\). It need not be positive semidefinite. Its operator norm is bounded by its maximum row sum; no entrywise-to-Loewner inference is used.

Let
\[
d_i=u_0h_i,\qquad A=\|d\|_2^2=\sum_{i\in I_R}u_0^2h_i^2,
\qquad \xi=d/\sqrt A.
\]
Thus \(A\asymp_f Q_R\) is the original displayed VG20 signal, \(\|\xi\|_2=1\), and \(\max_i\xi_i\asymp_f N^{-1/2}\to0\). The source amplitude has not been changed.

## 2. A nonvanishing off-diagonal row mass, with a vanishing square row mass

The unit self-correlation in VG16 must be removed before drawing conclusions about \(E\). Let \(j(n)=G(ne_1)\). MMS and the existing radial comparisons give, for \(L\ge m\),
\[
\sum_{\substack{k\in\mathbb Z^3\\0<|mk|_\infty\le L}}G(mk)^2
\le C\frac{B_L}{m^3},
\qquad
\sum_{\substack{k\in\mathbb Z^3\\0<|mk|_\infty\le L}}G(mk)^2
\ge c\frac{B_L}{m^3}-C\frac{B_{3m}}{m^3}.
\tag{MP4}
\]
For the upper bound, the shell sum is at most
\(C\sum_{k=1}^{\lfloor L/m\rfloor}k^2j(mk)^2\). Each interval
\(m(k-1)\le r<mk\) contributes at least \(cm^3k^2j(mk)^2\) to the radial bubble sum. This proves the upper estimate without adding a diagonal term.

For the lower bound, MMS gives a lower shell sum
\(c\sum_{k=1}^{n}k^2j(3mk)^2\), where \(n=\lfloor L/m\rfloor\). Group the radial sum into intervals \(3mk\le r<3m(k+1)\). The initial interval contributes at most \(CB_{3m}\), and the other intervals contribute at most
\(Cm^3k^2j(3mk)^2\), after changing a fixed constant. Since \(3mn\ge L\), this proves the second estimate. Only the previously paid radial and fixed-dilation comparisons are used.

Every row of the mesh box contains an inward grid octant of side a fixed positive multiple of \(R\). The same radial lower estimate applies to that octant. The original infrared bound gives \(B_{3m}\le Cm\), so its error in MP4 is \(O(m^{-2})\). Fixed-dilation comparison gives \(B_{c_fR}\asymp_f B_R\). Since \(B_R/m^3\) is bounded below, there is a fixed \(\ell_*>0\) such that, for every sufficiently large real \(R\),
\[
\ell_*\mathbf1\le E\mathbf1\le\rho\mathbf1.
\]
At the same time, the pointwise infrared bound and the three-dimensional summability of \(|k|^{-4}\) give
\[
\begin{aligned}
\max_{i\ne j}E_{ij}&\le C m^{-2},\\
\alpha_R:=\max_i(E^2)_{ii}
&=\max_i\sum_{j\ne i}u_0^4G(i-j)^4
\le\frac{C}{m^4}\sum_{k\in\mathbb Z^3\setminus\{0\}}|k|_\infty^{-4}
\le C m^{-4}.
\end{aligned}
\tag{MP5}
\]
The constants may depend on the fixed positivity cube and allocation, but not on the source scale. The positive lower row mass and the vanishing square row mass are simultaneous statements about the actual critical covariance.

## 3. A source direction carried by a small spectral subspace

Let \(\lambda_1,\ldots,\lambda_N\) be the eigenvalues of \(E\), including their signs. By MP5,
\[
\frac1N\sum_{a=1}^N\lambda_a^2
=\frac{\operatorname{tr}E^2}{N}\le C m^{-4},
\qquad
\frac1N\#\{a:|\lambda_a|\ge\varepsilon\}
\le\frac{C}{\varepsilon^2m^4}.
\tag{MP6}
\]
Equivalently, the empirical spectrum of \(K'=u_0^2I+E\) converges to the point mass at \(u_0^2\). This is an empirical-spectrum assertion, not an operator-norm approximation by that diagonal matrix.

The compact-source comparison in MP2 gives a fixed \(r_f>0\) with
\(\min_i d_i\ge r_f\max_i d_i\). Hence
\[
d^{\mathsf T}Ed
\ge(\min_i d_i)^2\mathbf1^{\mathsf T}E\mathbf1
\ge r_f^2\ell_* A.
\]
Put \(\gamma_f=r_f^2\ell_*>0\), decreasing it if needed without changing its scale independence, and let
\(P_R=\mathbf1_{[\gamma_f/2,\infty)}(E)\) be the ordinary spectral projection. Then
\[
\boxed{\quad
\xi^{\mathsf T}E\xi\ge\gamma_f,\qquad
\frac{\|P_Rd\|_2^2}{A}\ge\frac{\gamma_f}{2\rho},\qquad
\operatorname{rank}P_R\le\frac{4\operatorname{tr}E^2}{\gamma_f^2}
\le C_f\frac{N}{m^4}=o(N).
\quad}
\tag{MP7}
\]
For the projection bound, decompose the Rayleigh quotient along \(P_R\) and its complement. The latter has eigenvalues at most \(\gamma_f/2\), and the former has eigenvalues at most \(\rho\). Thus
\(\gamma_f A\le(\gamma_f/2)A+\rho\|P_Rd\|_2^2\).
The rank bound follows from MP6. In particular, neither entrywise small off-diagonal correlations nor a vanishing spectral fraction of exceptional modes removes the collective mode seen by this original source.

## 4. Fixed-dimensional independence and global separation

Let \(q_i=\sigma_i\tau_i\) for two independent replicas of the same critical state. For every fixed \(r\), uniformly over distinct \(i_1,\ldots,i_r\in I_R\),
\[
\left\|\mathcal L(q_{i_1},\ldots,q_{i_r})
-\operatorname{Unif}\{\pm1\}^{r}\right\|_{\rm TV}
\le C_r m^{-2}\longrightarrow0.
\tag{MP8}
\]
Here total variation is \(\frac12\sum|p-q|\). To prove MP8, use the inherited ordinary Ising Wick bound MB7. For an even subset of \(2j\) distinct labels, replica independence and \(G(i-j)\le C/m\) give
\[
E\prod_{a\in S}q_{i_a}
=\left(E\prod_{a\in S}\sigma_{i_a}\right)^2
\le[(2j-1)!!]^2(C/m)^{2j}.
\]
Odd moments vanish. Fourier expansion of a probability mass function on \(\{\pm1\}^r\), followed by the triangle inequality, bounds its total-variation distance from uniform by one half the sum of its nonempty Fourier moments. For fixed \(r\), the order-two terms dominate the stated bound. Thus MP8 uses all fixed-order original moments, not pair covariance alone. Applying the coordinatewise Gaussian channel also gives fixed-dimensional convergence of its output to the independent-input output.

The full growing vector behaves differently. Define the same original-source scalar
\[
Z_R=\sum_{i\in I_R}\xi_i u_0q_i.
\]
It has mean zero and
\[
E Z_R^2=u_0^2+\xi^{\mathsf T}E\xi\ge u_0^2+\gamma_f,
\qquad E Z_R^2\le1,
\qquad E Z_R^4\le9.
\tag{MP9}
\]
For the fourth moment, QG9 applied to the rank-one coefficient matrix \(\xi\xi^{\mathsf T}\) gives
\(\operatorname{Var}(Z_R^2)\le8\|\xi\xi^{\mathsf T}\|_{\rm F}^2=8\); add \((E Z_R^2)^2\le1\). This is a use of the already paid actual-Ising quadratic Gram theorem.

Let \(\nu_R=\mathcal L(q_{I_R})\) and let \(\pi_R\) be independent unbiased spins on the same \(I_R\). Under \(\pi_R\), the same function \(Z_R\) has variance \(u_0^2\) and fourth moment at most \(3u_0^4\le3\). For any two measures \(P,Q\) and a common real function \(F\), Cauchy--Schwarz with dominating measure \(P+Q\) gives
\[
|E_PF^2-E_QF^2|^2
\le2\|P-Q\|_{\rm TV}(E_PF^4+E_QF^4).
\]
Indeed the remaining density factor is
\(\int(p-q)^2/(p+q)\le\int|p-q|\).
Applying this to MP9 proves the actual-model obstruction
\[
\boxed{\quad
\|\nu_R-\pi_R\|_{\rm TV}\ge\gamma_f^2/24>0
\qquad\text{for all sufficiently large real }R.
\quad}
\tag{MP10}
\]
No all-scale lower bound on \(A\) or \(Q_R\) is required. The normalized source direction exists even when its unnormalized signal tends to zero.

Now retain the actual Gaussian experiment
\(Y(t)=\mathcal N+\sqrt t\,u_0q_{I_R}\), with independent standard Gaussian \(\mathcal N\). Define \(Y^{\rm ind}(t)\) using instead \(q\sim\pi_R\), with the same allocation and noise. The scalar statistic \(\xi^{\mathsf T}Y(t)\) is a standard Gaussian plus \(\sqrt t\,Z_R\). Its variance exceeds that of the independent-input statistic by at least \(t\gamma_f\). Their fourth moments sum to at most
\(6+12t+12t^2\): for the actual input use \(3+6t+9t^2\), and for the independent input use \(3+6t+3t^2\). The same Cauchy--Schwarz bound therefore gives
\[
\boxed{\quad
\|\mathcal L(Y(t))-\mathcal L(Y^{\rm ind}(t))\|_{\rm TV}
\ge\frac{\gamma_f^2t^2}{12+24t+24t^2},
\qquad t>0.
\quad}
\tag{MP11}
\]
This is a separation from the specified independent-input law, not a claim against Gaussian approximation with a correctly retained collective covariance. It is also not a lower bound on the physical source deficit. A scalar observation is a coarsening of the full coordinate channel; the signed physical odd-minus-even comparison cannot be assumed to survive that coarsening. MP10--MP11 concern actual probability laws and one common statistic only.

## 5. Open paths with the original source at both ends

For \(k\ge0\), define a tensor indexed by \(k+1\) observed labels,
\[
\mathcal P_k(i_0,\ldots,i_k)
=u_0^{k+1}\sqrt{h_{i_0}h_{i_k}}
\prod_{r=0}^{k-1}G(i_r-i_{r+1})
\prod_{r=0}^{k-1}\mathbf1_{\{i_r\ne i_{r+1}\}}.
\tag{MP12}
\]
At \(k=0\), this means \(\mathcal P_0(i)=u_0h_i=d_i\). Adjacent repeated labels are deleted explicitly; no Wick subtraction or actual cumulant identity is being assumed to do this deletion.

The squared tensor norm is exactly
\[
W_k:=\sum_{i_0,\ldots,i_k}\mathcal P_k(i_0,\ldots,i_k)^2
=d^{\mathsf T}E^kd.
\]
Consequently,
\[
\boxed{\quad
r_f^2\ell_*^k A\le W_k\le\rho^kA
\qquad(k\ge0).
\quad}
\tag{MP13}
\]
The upper bound uses \(\|E\|\le\rho\); the left side follows from \(E\mathbf1\ge\ell_*\mathbf1\) and comparability of the positive source coordinates. This lower bound only concerns the displayed positive path diagram. It is not a lower bound for a signed connected cumulant.

Without deleting adjacent repetitions, the same algebra on any original graph and any admissible allocation gives
\(\|\mathcal P_k\|_2^2=(D_uh)^{\mathsf T}(D_uKD_u)^k(D_uh)\le A\).
The strict contraction in MP13 uses this critical mesh's fixed positive diagonal allocation and the explicit removal of self-steps.

## 6. Near labels cost little in the complete path norm

Let \(s\ge0\). For \(s\ge m\), the near-step matrix
\(E^{[s]}_{ij}=E_{ij}\mathbf1_{\{|i-j|_\infty\le s\}}\) has
\[
\|E^{[s]}\|_{\rm op}
\le\eta_R(s):=\min\{\rho,\,C B_s/m^3\}.
\]
For \(0\le s<m\), put \(\eta_R(s)=0\); then \(E^{[s]}=0\). The off-diagonal sample bound MP4 proves the displayed estimate.

For every integer \(a\ge2\), MP5 also gives
\[
0\le(E^a)_{ij}
=\langle Ee_i,E^{a-2}Ee_j\rangle
\le\alpha_R\rho^{a-2}.
\]
A grid ball of physical radius \(s\) contains at most \(C(1+s/m)^3\) vertices. The symmetric matrix obtained from \(E^a\) by retaining only entries with \(|i-j|_\infty\le s\) therefore has norm at most
\[
\zeta_R(s)\rho^{a-2},\qquad
\zeta_R(s):=C m^{-4}(1+s/m)^3.
\tag{MP14}
\]
This uses a row-sum bound on a nonnegative matrix. The powers of \(E\) are not asserted to be positive semidefinite.

Let \(D_k(s)\) be the squared norm of \(\mathcal P_k\) restricted to tuples having at least one pair of labels, at distinct positions in the tuple, at physical distance at most \(s\). For neighboring positions, insert \(E^{[s]}\) into the path product. For positions \(p<q\) with \(q-p\ge2\), insert the near-entry restriction of \(E^{q-p}\). The prefix and suffix powers have total length \(k-(q-p)\). Cauchy--Schwarz and MP14 therefore give, after summing over all pairs of positions,
\[
\boxed{\quad
D_k(s)\le A\left[
k\eta_R(s)\rho^{k-1}
+\binom{k}{2}\zeta_R(s)\rho^{k-2}
\right].
\quad}
\tag{MP15}
\]
The second term is absent at \(k=0,1\), and the first is absent at \(k=0\). There are \(k\) neighboring pairs and exactly \(k(k-1)/2\) nonneighboring pairs among \(k+1\) positions. All unrestricted weights are nonnegative, so the union bound is valid even when one tuple violates several distance conditions.

For exact repeated labels take \(s=0\). There are no adjacent repetitions in MP12, and MP15 yields
\(D_k(0)\le C\binom{k}{2}m^{-4}\rho^{k-2}A\).
For the larger physical separation
\(s_R=m_R^2\), infrared bubble growth gives
\(\eta_R(s_R)\le C/m\), while \(\zeta_R(s_R)\le C/m\). Hence
\[
\boxed{\quad
D_k(m^2)\le\frac{C A}{m}
\left[k\rho^{k-1}+\binom{k}{2}\rho^{k-2}\right].
\quad}
\tag{MP16}
\]
For every fixed \(k\), the path norm carried by mutually \(m^2\)-separated labels is consequently of order \(A\), by MP13, and the omitted mass is \(o(A)\). This holds whether or not \(A\) has a positive lower bound.

No observation set is pruned. Each diagram contains finitely many labels selected from the unchanged mesh, and different diagrams may use different labels. Thus the separation in MP16 does not violate VG21 or MC27's cardinality obstruction to globally observing at spacing much larger than \(m\) while retaining the original signal.

## 7. Uniform sums over path length and reunion diagrams

For every fixed \(z\ge0\) with \(z\rho<1\), MP13 and MP15 can be summed without changing the original scale:
\[
\begin{aligned}
\sum_{k\ge0}z^kW_k&\le\frac{A}{1-z\rho},\\
\sum_{k\ge1}z^kD_k(s)
&\le A\left[
\frac{z\eta_R(s)}{(1-z\rho)^2}
+\frac{z^2\zeta_R(s)}{(1-z\rho)^3}
\right].
\end{aligned}
\tag{MP17}
\]
At \(z=1\), this gives a finite bound depending only on \(u_0\), with near-label loss \(O_f(m^{-1}A)\) at \(s=m^2\) and repeated-label loss \(O_f(m^{-4}A)\) at \(s=0\). More generally any nonnegative coefficients whose corresponding weighted sums in MP15 converge have the same paid geometric error. A factorially growing coefficient family is not automatically covered.

For a rooted closed squared-correlation walk, MP14 gives the separate estimate
\[
\boxed{\quad
\sum_i d_i^2(E^k)_{ii}
\le C m^{-4}\rho^{k-2}A\quad(k\ge2),
\qquad
\sum_{k\ge2}z^k\sum_i d_i^2(E^k)_{ii}
\le\frac{C m^{-4}z^2}{1-z\rho}A.
\quad}
\tag{MP18}
\]
There is also a two-path reunion bound. For positive integers \(r,s\), the nonnegative symmetric matrix \(E^r\circ E^s\) has row sum
\(\sum_j(E^r)_{ij}(E^s)_{ij}=(E^{r+s})_{ii}\le\alpha_R\rho^{r+s-2}\). Therefore
\[
\boxed{\quad
\sum_{i,j}d_i d_j(E^r)_{ij}(E^s)_{ij}
\le C m^{-4}\rho^{r+s-2}A,
\qquad
\sum_{r,s\ge1}z^{r+s}
\sum_{i,j}d_i d_j(E^r)_{ij}(E^s)_{ij}
\le\frac{C m^{-4}z^2}{(1-z\rho)^2}A.
\quad}
\tag{MP19}
\]
These are products of actual original correlation kernels. They do not assert that dependent FK or current connections along different paths are independent.

For application to a source feature tensor, permutations of the positions in MP12 do not change its total norm or the bad-distance event. If
\(T_k=\sum_\pi c_\pi\mathcal P_k\circ\pi\), then Minkowski's inequality gives
\[
\|T_k\|_2^2\le\left(\sum_\pi|c_\pi|\right)^2\rho^k A,
\qquad
\|T_k\mathbf1_{\rm bad(s)}\|_2^2
\le\left(\sum_\pi|c_\pi|\right)^2D_k(s).
\tag{MP20}
\]
An entrywise absolute domination by such a positive path sum gives the same upper estimates. Thus a proved connected-source path domination would inherit both the signal bound and the spatial separation payment. Establishing that domination, handling the relevant coefficient growth, and controlling the actual output likelihood denominator remain separate tasks.

## 8. Scope, attribution, and the next gap

The actual mesh, its sharp signal and cardinality order, its source comparisons, and the sampled covariance upper bound are inherited from [overlap-signal-23.md](overlap-signal-23.md), VG14--VG22. The MMS, compact-source, and infrared inputs retain the provenance in [overlap-signal-13.md](overlap-signal-13.md), SG17--SG29, and [signal-collapse-13.md](signal-collapse-13.md). The new removed-diagonal lower estimate, square-row summability, source spectral projection, and source-path geometry are derived above. No stronger critical exponent is used.

The ordinary Ising Wick inequality used for MP8 is MB7 of [retained-response-19.md](retained-response-19.md), with its existing primary Aizenman--Duminil-Copin attribution and finite-current proof. The quadratic Gram bound used in MP9 is QG9 of [overlap-quadratic-23.md](overlap-quadratic-23.md). Neither inherited result is claimed as new here.

The prior weighted FK parallel-cycle deletion and spin-independent reveal pruning are MC13--MC26 in [retained-response-14.md](retained-response-14.md), from the fifteenth batch. In particular, an actual two-replica FK common-refinement coincidence has probability \(K_{ij}=G_{ij}^2\). The reunion diagrams MP18--MP19 instead contain products of squared-correlation path weights, with a two-step return involving \(K_{ij}^2=G_{ij}^4\). Their vanishing bound cannot be substituted for the original FK coincidence probability or for MC's source-dependent geometry feedback. OI's actual posterior boundary-layer necessity in [overlap-obstruction-13.md](overlap-obstruction-13.md) is unchanged.

MP8 and MP10--MP11 establish an actual-model limitation on independent-input replacement for the growing critical mesh. They do not exclude a dependence-preserving response estimate. MP12--MP20 pay explicit source-sensitive diagrams, including their near-label error and infinite-length sums when the displayed coefficient budget is finite. They neither identify the full Gaussian predictor with those diagrams nor supply an unproved high-order cumulant or likelihood expansion. The actual complete even response remains the relevant missing quantity. The companion [retained-response-24.md](retained-response-24.md), CA7–CA22, pays a source-weighted moment hierarchy and the full nonlinear response only for one positive scalar compression. PX5 and PX14–PX20 in [overlap-compression-24.md](overlap-compression-24.md) keep its physical comparison separate.

No numerical scan, independent audit, old-file edit, or remote action was used for this manuscript. No fixed compact-source physical deficit floor, all-large-real-scale positive \(Q_R\), fixed pure-power field normalization, full field convergence, Schwartz moment convergence, complete OS structure, or Möbius/SCT covariance is obtained.
