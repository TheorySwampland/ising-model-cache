# A two-window shear requires a surviving scalar pair in the same OS space

Fix two nonnegative, smooth, disjoint magnetic windows and a stress patch strictly separated from both. Put both windows in the same open chamber of the cubic reflection planes through each point of the patch. For example take small balls centered at $2(3,2,1)$ and $4(3,2,1)$ and a small ball about the origin. This permits individual signs for the four-point cumulant and the full pair covariance. At the pair midpoint their signs give a local derivative bound for the **even angular contrast**. It controls the first-order shear by the monopole in each of two distinct scalar channels, with no required decay rate for that monopole. A surviving shear forces a nonzero even scalar at the original magnetic-pair normalization, with a positive reflected norm.

## Two scalar comparisons on a common plane

For a lattice reflection $\theta$ through a plane containing a lattice anchor $x$, take $w=x+v$ on the side of both windows and $d=\sigma_w-\sigma_{\theta w}$. Write $F=X_R(f),G=X_R(g)$ and
$$
T(x,v)=u_R^{-2}\operatorname{Cov}(\sigma_x\sigma_w,FG),\qquad
C(x,v)=-u_R^{-2}\kappa_4(\sigma_x,\sigma_w,F,G),\qquad W=T+C .
$$
Both $T,C$ are nonnegative by GKS and Lebowitz. $W$ is exactly the sum of the two cross pairings. The following **two signs hold at once**:
$$
T(x,v)-T(x,\theta v)\ge0,\qquad C(x,v)-C(x,\theta v)\ge0.                 \tag{1}
$$
Here $\theta v$ denotes the reflected displacement. In the notation of [conditional-shear.md](conditional-shear.md), the unscaled full difference is $2\mathbb E[U_F V_G+U_G V_F]$. The two magnetic coefficients in the open half have no negative values, so every term is nonnegative. The negative of the connected difference replaces each expectation by minus its covariance. $U_F,U_G$ increase with the disagreement set and $V_F,V_G$ decrease; use FKG. Both comparisons also hold for a window extending across the plane when its odd half-space weight is nonnegative and its even half-space weight is nonnegative. We use the separated geometry above. When $w$ is on the opposite side the signs reverse.

## An actual strictly signed angular subterm

The same law gives a lower bound beyond (1). Let $D_w$ be the event $w$ is a disagreement site and $p_w=\mathbb P(D_w)$. Conditional association on $D_w$ and $U_F=0$ outside $D_w$ give
$$
-\operatorname{Cov}(U_F,V_G)\ge \mathbb E U_F(\mathbb E V_G-\mathbb E[V_G\mid D_w]).
$$
Since $\mathbf1_{D_w}=(1-\sigma_w\sigma_{\theta w})/2$, the rightmost difference equals $\operatorname{Cov}(\sigma_w\sigma_{\theta w},\sigma_xG)/(2p_w)$. Put $a_v=G(x,w)=G(x,\theta w)$, $c_v=G(w,\theta w)$, $U_x(G)=\langle\sigma_xG\rangle$, $d_F=\langle dF\rangle$. GKS with the pairing $(\theta w,x),(w,y)$ now gives the native estimate
$$
-\kappa_4(d,\sigma_x,F,G)
\ \ge\frac{d_F}{2p_w}\big[a_v U_w(G)-c_v U_x(G)\big]_+
       +(F\leftrightarrow G).                                            \tag{2}
$$
The positive part uses the ordinary GKS covariance as a second lower bound of zero. This is a lower bound for the genuine connected function of the prescribed windows.

For an explicit example take $\theta$ normal to $e_1$, windows centered at $2e_1$ and $4e_1$ with small radii, and the stress patch about zero. For $v_1>0$, $|v_2|+|v_3|\le\epsilon v_1$, one has $a_v\ge c_v=G(2v_1e_1)$. Indeed start at $2v_1e_1$ and reflect across two shifted coordinate-diagonal site planes to transfer $|v_2|,|v_3|$ units out of its first coordinate into coordinates two and three; each image is on the same side as zero. Finally decrease the first coordinate to $v_1$ by a coordinate site or bond reflection. The inequality $G(0,p)\ge G(0,\theta p)$ for two sites on the same side of a reflection follows by folding; a bond-plane crossing edge adds only a fixed membership weight to the folded graph. This elementary construction also gives ordinary coordinate monotonicity.

On every magnetic moment tangent with a nonzero positive Yukawa part, smooth covariance profiles and their first derivatives converge uniformly on the patch. Their directional derivatives towards these two windows are strictly positive; choose $\epsilon>0$ small. For $|v|\asymp b\to\infty$, $b/R\to0$, the mean value theorem on the physical patch gives $d_F\ge c_f(b/R)u_R$, $U_x(G)\ge c_g u_R$ and $U_w(G)-U_x(G)\ge c'_g(b/R)u_R$. Therefore the left side of (2) is bounded below by
$$
 c_{f,g} u_R^2\left[ (b/R)(a_v-c_v)+(b/R)^2 a_v\right] .                \tag{3}
$$
This is uniform over a positive solid angle, also at any prescribed mesoscopic power of $R$. A measured dyadic drop of the ordinary two-point function increases the first summand. This is an *oriented* reflection contrast; (3) alone cannot survive the midpoint inversion-even projection.

## A sharper bound after the midpoint projection

Write $P_u(v)$ for $P=T,C,W$ evaluated at pair midpoint $u$ in physical coordinates, for the same microscopic vector $v$. Extend to real $u$ by fixing the pair $0,v$ and replacing every external profile $f(z)$ by $f(z+u-v/(2R))$. Translation invariance and exchange of endpoints give $P_u(v)=P_u(-v)$ exactly, including for real $u$. For $|v|\asymp b$ the first two $u$ derivatives of $T,C,W$ are uniformly bounded: move derivatives onto smooth windows and use the two-cross and pair estimates in [reflected-shear.md](reflected-shear.md). Also
$$
|\nabla_u(P_u(v)-P_u(\theta v))|\le C b/R .
$$
Indeed the anchored first derivative is a sum of the already proved reflected comparisons with a differentiated (possibly signed) probe. Moving its anchor costs $O(b/R)$ by the second-derivative bound. All bounds are uniform in the fixed macroscopic compact.

Let $\bar P_u=(P_u(v)+P_u(\theta v))/2$ and $\delta=(v-\theta v)/(2R)$ pointing towards the windows; swap the two compared displacements when necessary. Equation (1) applied to $v$ and $-v$ gives opposite inequalities for
$$
 P_{u+v/(2R)}(v)-P_{u+\theta v/(2R)}(\theta v),\qquad
 P_{u-v/(2R)}(v)-P_{u-\theta v/(2R)}(\theta v).
$$
Taylor expansion about $u$ bounds the absolute value of the midpoint contrast by $\delta\cdot\nabla_u\bar P_u+O((b/R)^2)$. The term involving $(v+\theta v)\cdot\nabla_u(P_u(v)-P_u(\theta v))/(4R)$ belongs to this error. Apply this once to $P=C$ and once to $P=T$. The smooth Wick profiles at the two exchange-related endpoints give $W_u(v)-W_u(\theta v)=O((b/R)^2)$ by ordinary midpoint Taylor expansion. We obtain
$$
|C_u(v)-C_u(\theta v)|
\ \le\min\{\delta\cdot\nabla_u\bar C_u,\
              \delta\cdot\nabla_u\bar T_u\}+O((b/R)^2).                 \tag{4}
$$
For clarity, either term in the minimum may be $O((b/R)^2)$ negative at finite mesh; the additive error covers it. Combining the two bounds also gives $|C_u(v)-C_u(\theta v)|\le \delta\cdot\nabla_u[U_f(u)U_g(u)]+O((b/R)^2)$ in the dimensionless smooth two-point profiles.

Take a nonnegative smooth envelope $H$ supported in the same chamber patch. Multiply (4) by $H R/b$, integrate in $u$, and integrate the scalar derivative by parts. The result for each $P=T,C$ is
$$
 \int H\frac{R}{b}|C_u(v)-C_u(\theta v)|\,du
 \le\frac{|v-\theta v|}{2b}\int |\partial_{n}H|\bar P_u\,du
         + O_H(b/R),                                                     \tag{5}
$$
where $n$ is the unit plane normal. The integral formulation avoids half-lattice parity; replacing it with the $R^{-3}$ midpoint sum in the actual flux costs $o(1)$ after amplification, by uniform first-derivative bounds and $b\to\infty$. A finite word of coordinate reflections and coordinate swaps reaches every cubic image. The same-chamber property ensures the signs at every generator simultaneously (reorient the comparison towards the windows). Average (5) over the shell with a smooth nonnegative radial envelope $j_0$ of $|K^0|$ to bound the absolute first-order *even* shear of [running-shear.md](running-shear.md). Its limsup is controlled separately by the local integrated masses of $T$ and $C$, with stress weight enlarged to bound the derivatives of $H$. In particular, if the full centered-pair scalar tends to zero weakly there, the first-order shear tends to zero there; the rate of scalar disappearance can be arbitrarily slow. The same conclusion holds if the negative connected scalar tends to zero instead. A locally constant scalar limit can also be used when the constants hold separately under the direction weights in (5), by using the signed integration-by-parts version before taking an absolute value on the derivative of $H$.

## A positive OS scalar forced by surviving shear

For a nonzero first-order shear on that stress patch along a subsequence, take $j_0\ge0$ smooth and radial dominating the absolute angular kernel on its shell, and $\psi\ge0$ a smooth compact patch weight dominating the derivatives in (5). Set
$$
 E_{R,b}(\psi)=\frac1{\chi_R b^3}\sum_{x,v}j_0(v/b)\psi(x/R)
  [\sigma_x\sigma_{x+v}-G(v)] .
$$
Equation (5) forces $\liminf\langle E_{R,b}(\psi)FG\rangle>0$ after restricting to a sequence of responses bounded away from zero. Moving the midpoint to this scalar anchor costs $O(b/R)$ in the scalar units. The equality of units is $R^3u_R^2=\chi_R$. The same window pair also has a strictly positive integrated scalar $C$ on the resulting subsequence.

$E_{R,b}$ is an actual centered, cubic-invariant scalar distribution at shrinking physical radius. Its mixed response with every fixed magnetic product is uniformly bounded by the two-cross estimate. Its separated reflected norm is uniformly bounded as well. For distances in $[cR,CR]$, $G(i,j)\le C_c\chi_R/R^3$: coordinate reflections bound by a correlation on the largest coordinate axis, then shifted diagonal reflections as above move that axial point into a box corner with three coordinates comparable to $R$. Coordinatewise monotonicity bounds the corner value by the mean over a smaller positive octant of that box. (Use a smaller inner cube if the fixed macroscopic separation exceeds one.) Lebowitz bounds the covariance of two scalar pairs at positive macroscopic separation by two products of such correlations. Summation and the normalization of $E_{R,b}$ give $\langle(\theta E)E\rangle\le C$ for patches bounded away from their reflection, uniformly when $b/R\to0$.

Choose a coordinate reflection separating the stress patch from both magnetic windows; the explicit same-chamber example allows this. Reflection positivity and Cauchy–Schwarz give
$$
 |\langle E_{R,b}(\psi)FG\rangle|^2
 \le \langle(\theta E_{R,b}(\psi))E_{R,b}(\psi)\rangle\,
     \langle (\theta(FG))FG\rangle .
$$
The last factor is uniformly bounded by magnetic moments. Thus the forced scalar has a positive reflected norm, not just a nonzero formal component. If the reflection position is non-integer in microscopic units choose the nearest translated site plane; keep a fixed physical buffer. Compactness in reflected-separation kernels and in all one-scalar magnetic distributions allows a common extraction. This is an OS-space witness for the scalar; full coincident products of several such scalars are not claimed.

There is a quantitative inner-scale consequence. For $r=\ell R$, $\psi_\ell(z)=\psi(z/\ell)$, one has exactly $E_{R,b}(\psi_\ell)=(\chi_r/\chi_R)E_{r,b}(\psi)$ at the same microscopic $b$, up to the ordinary rounding convention. At each fixed $\ell>0$ the reflected bound just proved applies to $r$ since $b/r\to0$. The limiting reflected norm for the appropriately dilated patch/reflection plane is bounded by $C M(\ell)$ with $M(\ell)=\lim\chi_{\ell R}/\chi_R$, uniformly as $\ell\downarrow0$ when this mass profile exists. For a homogeneous magnetic tangent with $M(\ell)=\ell^{3-2\Delta_\sigma}$ this bounds the smeared scalar's short-distance OS norm by $C\ell^{3-2\Delta_\sigma}$. It does not prove a scalar scaling eigenoperator or a numerical dimension.

The result concerns the $R/b$ first-order shear with a chamber-separated pair of probes. Its sign-selected lower bound (3) and its centered bound (5) address different projections. They neither establish the Ward normalization on this patch nor imply that a nonzero full relative-translation flux must occupy this particular patch.
