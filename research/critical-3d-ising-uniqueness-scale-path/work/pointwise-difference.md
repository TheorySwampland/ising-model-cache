# A pointwise Yukawa expansion for the lattice two-point function

For the infinite nearest-neighbor critical free state put $G(x)=\langle\sigma_0\sigma_x\rangle$, $R=|x|_2$, and write $g$ for its Fourier density with inverse measure $d^3k/(2\pi)^3$. Use the actual finite positive axial Stieltjes measure $\rho$, with
$$
 S(u)=\int\frac{\rho(dy)}{u+y},\quad
 L(R)=\int e^{-R\sqrt y}\rho(dy),\quad
 N_R=\rho([0,R^{-2}]),\quad K(x)=\frac{L(|x|)}{4\pi|x|}.
$$
The two input estimates are the [original and folded complex chart bound (5), including removal of the corner term](https://github.com/TheorySwampland/ising-model-cache/blob/0dd18ade0ad6215cea7328773518aaeaf87253e4/research/critical-3d-ising-lorentzian/work/spectral-binder-sum.md) and the [magnetic transfer support at nonzero transverse momentum](https://github.com/TheorySwampland/ising-model-cache/blob/0dd18ade0ad6215cea7328773518aaeaf87253e4/research/critical-3d-ising-lorentzian/work/lattice-magnetic-cone.md). These are research results for the original model. With their stated status, for every fixed product $\Delta^\alpha$ of forward coordinate differences (including the empty product),
$$
       |\Delta^\alpha[G-K](x)|\le C_\alpha R^{-2-|\alpha|}
                  \qquad(R\ge 2+2|\alpha|).                       \tag{1}
$$
In particular $G(x)=K(x)[1+O((RN_R)^{-1})]$ on **all** large radii, uniformly in direction. Indeed $L(R)\ge e^{-1}N_R$, while the [critical low-mass reserve](spectral-split.md) gives $N_R\sqrt{S(R^{-2})}\to\infty$ and $S(R^{-2})\le R^2\rho([0,\infty))$. This removes the additional logarithmic growth or stretched infrared hypothesis from the [earlier positive smoothing argument](pointwise-yukawa.md). It does not require a positive atom at zero.

For the vector of forward nearest-neighbor differences (1) gives
$$
 \nabla_{\!d}G(x)=
 -\frac{x}{4\pi R^3}\bigl[L(R)-RL'(R)\bigr]+O(R^{-3}).           \tag{2}
$$
The Hessian of $K$ is $O(R^{-3})$, since each fixed power of $R\sqrt y$ times $\exp(-R\sqrt y)$ is bounded. The leading vector has magnitude at least $L(R)/(4\pi R^2)$. Thus the error divided by its magnitude tends uniformly to zero, including lattice points with zero transverse coordinates. This controls both direction and magnitude of the native spatial gradient. Components whose radial projection is zero retain the absolute error bound.

## Complexifying the radius in a coordinate plane

Hold the third frequency $v$ real. Fix $0<d\ll1$ and use $(k_1,k_2)=\zeta(\cos z,\sin z)$, $|\zeta/d-1|<\epsilon$. In the original coordinates and the folded coordinates $(k_1+k_2,k_1-k_2)$, write $q_i=\tan^2(k_i^{\rm chart}/4)$. The cited joint chart bound is
$$
 |F_{\rm chart}|\le C B^{-1}\delta^{-2}+ C_N B^N\delta^{-3},\qquad
 |q_i|\asymp B\le1,\quad \sum_i|\arg q_i|\le\pi-\delta.          \tag{3}
$$
All constants are uniform in real $v$. In the diagonal chart $g$ is twice the even-sublattice density minus $g(\pi+k_1,\pi+k_2,v)$. The latter is uniformly bounded and analytic in a fixed complex neighborhood of this corner, by the same chart at $B=1$.

For every real angle $\phi$, choose the original or the diagonal chart so that both direction cosines in that chart have absolute value bounded below by a fixed positive constant. Finite open angle sectors with this property cover the circle. In either chart the variables are, up to signs and a fixed dilation, the sine and cosine at an angle $z'$ with $\operatorname{Re}z'$ bounded away from both coordinate axes and $|\operatorname{Im}z'|=|\operatorname{Im}z|$. Let $M=\exp(2|\operatorname{Im}z|)$. For $M\ge2$ the principal arguments of the two squared components at real radius $d$ are of opposite signs and stay a fixed distance from $0$ and $\pm\pi$. Indeed the two absolute half-arguments have tangents $u=|\tan(\operatorname{Re}z')|\tanh|\operatorname{Im}z'|$ and $v'=|\cot(\operatorname{Re}z')|\tanh|\operatorname{Im}z'|$. They are bounded above and below; their product is $\tanh^2|\operatorname{Im}z'|$. The addition formula gives a deficit at least $c/M$ from $\pi$ in the sum of the two absolute arguments. Replacing $d$ by $\zeta$ adds the same $2\arg\zeta$ to both arguments. For fixed sufficiently small $\epsilon$ this preserves their signs, their principal branches and **exactly** their sum of absolute values. For $1\le M\le2$, compactness on the chosen sectors gives a fixed margin, which persists for the same small disk of radii.

Replacing coordinate squares by the $q_i$ costs $O(d^2M)$ in argument. Thus the common angular strip $M\le M_*=c_0/d$ lies inside one of the two charts, taking $c_0$ sufficiently small. There $|q_i|\asymp d^2M$. The sectors overlap in vertical strips containing real angles. Their holomorphic continuations agree there, first at real $\zeta$ by the identity theorem in $z$ applied to the folding identity, then throughout the radius disk by the identity theorem in $\zeta$. The same argument continues the cubic period $\pi/2$ in $z$. Exceptional real fibers of the chart construction can be filled using the punctured continuous representative: approach the fiber by regular real fibers, use locally uniform boundedness in the chart interiors, and identify each holomorphic limit by its real values. Equivalently one can use slightly smaller common strips before taking the limit. At the strip boundaries use (3) with $B\asymp d^2M_*$, $\delta\asymp 1/M_*$. This gives $C d^{-2}M_*$, uniformly in $\zeta$.

For fixed such $\zeta$ shift the angular Fourier contour to the strip boundaries. By period $\pi/2$, the frequency $4n\ne0$ coefficient has modulus at most $C d^{-2} M_*^{1-2|n|}$. Summing the nonzero modes on $|\operatorname{Im}z|\le c$, with any fixed small $c>0$, gives
$$
   |g(\zeta\cos z,\zeta\sin z,v)-g(\zeta,0,v)|\le C/d.             \tag{4}
$$
Both sides inside the difference are taken on the same glued holomorphic chart. The radius disk in (4) is essential for estimating the Fourier inverse of the angular error.

## Pure coordinate derivatives of the multiplier

Fix $k\ne0$ real with $r=|k|\ll1$ and a coordinate $i$. Select a plane containing $i$ and a largest component of $k$ (if $i$ is largest, add either other coordinate). Its radius $d\ge r/\sqrt3$. Keep the other two coordinates real and move $k_i$ to $k_i+w$, $|w|<c'r$. In the selected plane the resulting polar radius is the branch $d'=\sqrt{(k_i+w)^2+k_j^2}$ near $d$. It stays inside the disk in (4). The angular branch near the original real angle has imaginary part $O(c')$, by $e^{iz}=(k_i+w+ik_j)/d'$. Thus (4) bounds the first rotation's difference by $C/r$, holomorphically in $w$. Rotate $(d',k_\ell)$ onto the first axis in its plane, with the unused coordinate zero and real. Its complex radius $r'=\sqrt{(d')^2+k_\ell^2}$ lies in the corresponding disk about $r$; the second angular branch again has imaginary part $O(c')$. Its cost is at most $C/r$. The intermediate values $g(d',0,k_\ell)$ from the two charts agree by analytic continuation from real $d'$.

On the last axis the exact multiplier is $S(2(1-\cos r'))$. Since $2(1-\cos r')=(r')^2+O(r^4)$ and both real parts are bounded below by $cr^2$, replacing its argument by $(r')^2$ costs $O(\rho([0,\infty)))$ in the whole disk. Hence the error $E(k)=g(k)-S(|k|^2)$ has an analytic continuation of modulus $C/r$ in each such coordinate disk. Cauchy's inequality gives, for every fixed $m\ge0$,
$$
                    |\partial_{k_i}^{\,m} E(k)|\le C_m r^{-1-m}.   \tag{5}
$$
No bound on derivatives involving multiple coordinates is needed below.

## Fourier inversion at one lattice site

Use a smooth cutoff $\chi=1$ near zero, supported strictly inside the low-momentum ball. On an annulus $|k|\asymp u=2^{-j}$, (5) bounds the $L^1$ mass of the localized error by $Cu^2$. After inserting the multiplier $\prod_i(e^{ik_i}-1)^{\alpha_i}$ of $\Delta^\alpha$ (or its conjugate in the opposite inverse convention), that mass is $C_\alpha u^{2+|\alpha|}$, and its $m$th pure derivative has mass at most $C_{\alpha,m}u^{2+|\alpha|-m}$. This follows by the product rule also for a rescaled smooth annulus cutoff. Integrate by parts in a coordinate where $|x_i|\ge R/\sqrt3$, and sum the smaller of the mass bound and the derivative bound times $R^{-m}$. Splitting at $u=1/R$ and taking $m>2+|\alpha|$ gives $C_\alpha R^{-2-|\alpha|}$.

For the remaining lattice frequencies, each coordinate fiber, with real transverse momentum $p$, is a positive mixture of circle Poisson kernels $P_h(t)=(1-e^{-2h})/[(1-e^{-h+it})(1-e^{-h-it})]$, possibly including a constant. Off a fixed ball about the origin, either the real coordinate angle stays away from $0\bmod 2\pi$, or at least one component of $p$ stays away from zero. In the latter case the cited hard cone gives $h\ge c>0$ on the fiber support. In either case there is a fixed complex disk about the coordinate angle where each kernel has modulus at most a fixed multiple of its value at the real center, uniformly in its allowed energy. This follows by comparing each denominator factor to its value at the center. Positivity and the real infrared bound on the compact set away from zero give uniform bounds on every pure coordinate derivative. The statement is needed only on almost every transverse fiber. The smooth cutoff therefore makes $(1-\chi)g$ have arbitrarily fast inverse-Fourier decay on lattice sites by integration by parts, also at any fixed translate. For the empty difference one could instead use just the [native nearest-neighbor gradient estimate (1)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/two-point-regularity.md): convolution with the fixed, mean-one lattice Schwartz inverse of $\chi$ changes $G(x)$ by $O(R^{-2})$.

On $\mathbb R^3$, the inverse Fourier transform of $S(|k|^2)$ is $K(x)$ by the Yukawa formula and finiteness of $\rho$, understood distributionally at the origin. Every pure derivative of order $m\ge2$ of $(1-\chi)S(|k|^2)$ is integrable, by $O_m(|k|^{-2-m})$ at infinity. Its inverse thus decays arbitrarily fast away from the origin, also at each of the finitely many translates in $\Delta^\alpha$. Together these estimates prove (1).

## Summability of the relative error

For any sites $x_j$ at radii $2^j$, the relative errors and hence the entire late upward logarithmic variation satisfy
$$
 \sum_j\left|\frac{G(x_j)}{K(x_j)}-1\right|<\infty,\qquad
 \lim_{J\to\infty}\ \sup_{(x_j)}\sum_{j\ge J}
 \bigl[\log(2^{j+1}G(x_{j+1}))-\log(2^jG(x_j))\bigr]_+=0 .       \tag{6}
$$
Both statements are uniform in direction. They also hold on a dyadic mesh with a fixed positive multiple of $2^j$ wherever such radii are realized; sites at radii rounded **up or down by a bounded amount** are covered by using $|L'(R)|\le C/R$, $L(R)\ge e^{-1}N_R$ at the unrounded radius, and the summability below. In (6) the radial comparison $L$ is nonincreasing.

Here is why the pointwise error bound itself is summable. Divide the measure by its fixed total mass and put $a_j=4^{-j}S(4^{-j})$, $n_j=\rho([0,4^{-j}])$ in that normalization. Both are nonincreasing, $0<a_j\le1$, and the critical reserve gives $e_j=(2^j n_j)^{-1}\le C\sqrt{a_j}$ eventually. Splitting the Stieltjes integral at $4^{-j}$ gives $a_{j+d}\le n_j+4^{-d}$. Partition the indices $j\ge0$ into intervals $4^{-\ell-1}<a_j\le4^{-\ell}$, $\ell\ge0$. In such an interval the indices $j\le3\ell$ cost at most $C(1+\ell)2^{-\ell}$ in $\sum e_j$. Those with $j>3\ell$ and $n_j\ge4^{-\ell-1}/2$ cost at most $C\sum_{j>3\ell}4^\ell2^{-j}\le C2^{-\ell}$. After the first index where $n_j<4^{-\ell-1}/2$, the same interval lasts at most $\ell+2$ further indices, since $a_{j+\ell+2}\le n_j+4^{-\ell-2}<4^{-\ell-1}$. Their cost is at most $C(1+\ell)2^{-\ell}$. Summing in $\ell$ proves $\sum e_j<\infty$; finitely many initial indices may be omitted. Fixed multiples of $2^j$ follow by the same argument with the spectral variable rescaled. Uniformity in direction follows directly from (1).

The monotone positive function $L$ still carries the undetermined radial scale dependence. Neither (1) nor (6) selects its fixed-ratio limits or the full field law.

## Signed shell flux and variation at every lattice layer

Write $\Delta_{\rm lat}G(x)=\sum_{i=1}^{3}[G(x+e_i)+G(x-e_i)-2G(x)]$ and $\Phi(R)=-\sum_{|x|<R}\Delta_{\rm lat}G(x)$. The order-two estimate in (1) and the central-difference formula give
$$
 \Delta_{\rm lat}G(x)=B(R)+O(R^{-4}),\qquad
 B(R)=\frac1{4\pi R}\int y e^{-R\sqrt y}\rho(dy)\ge0 .             \tag{7}
$$
Indeed the continuum Laplacian of each Yukawa kernel off its pole is $y$ times that kernel, and fourth derivatives of $K$ are $O(R^{-5})$. The radial function $B$ obeys $B(R)\le C R^{-3}$, $|B'(R)|\le C R^{-4}$, and $\int_{|z|\ge R} B(|z|)\,d^3z=\int_{y>0}(1+R\sqrt y)e^{-R\sqrt y}\rho(dy)$. Replacing this integral by its sum over lattice centers of norm at least $R$ costs $O(R^{-1})$: integration over each unit cube incurs the local gradient bound and the boundary layer has volume $O(R^2)$. Therefore $\Delta_{\rm lat}G\in\ell^1$, and its negative part has exterior sum at most $C/R$. The absolutely convergent total sum of $-\Delta_{\rm lat}G$ is $\rho(\{0\})$, since its Fourier multiplier $\sum_i2(1-\cos k_i)g(k)$ tends there as $k\to0$, by (5) at $m=0$ and dominated convergence for $|k|^2 S(|k|^2)$. It follows that
$$
           \Phi(R)=\int(1+R\sqrt y)e^{-R\sqrt y}\rho(dy)+O(R^{-1}).
                                                                        \tag{8}
$$
Consequently $\Phi(R)\ge cN_R>0$ eventually. The sum of *all* its positive jumps in a dyadic shell $[2^j,2^{j+1}]$ is bounded by $C2^{-j}$, by (7). Since the minimum flux on that shell is at least $cN_{2^{j+1}}$, the same shell's positive logarithmic variation is at most $C/(2^j N_{2^{j+1}})$. Summability in (6) thus gives
$$
  \lim_{T\to\infty}\ \sup_{T\le r_0<\cdots<r_m}
       \sum_{a=0}^{m-1}[\log\Phi(r_{a+1})-\log\Phi(r_a)]_+=0 .      \tag{9}
$$
This bound includes every lattice radius crossed by a sphere of growing real radius.

The analogous statement holds for the actual on-axis amplitude $nq(n)=nG(ne_1)$ along consecutive integers. The empty and first differences in (1) imply $\Delta[nq(n)-L(n)/(4\pi)]=O(n^{-2})$. Monotonicity of $L$ bounds the positive amplitude increment by $Cn^{-2}$, and both endpoint amplitudes are at least $cN_{n+1}$. Summing $1/(n^2N_{n+1})$ over dyadic shells gives again a constant times the summable series in (6). Hence the tail positive variation of $\log(nq(n))$ tends to zero on the full integer mesh. These one-sided estimates still permit an undetermined accumulated decrease.

## An all-radius price for the native ball ratio

Let $A(r)=r^{-3}\operatorname{Var}\sum_{|x|\le r}\sigma_x$, $D(r)=[A(2r)+A(3r)]/[2A(r)]$, and $H(v)=(1-3v/2+v^3/2)\mathbf1_{0\le v\le1}$. The continuum version evaluated on the unscaled Yukawa mixture is
$$
 A_Y(r)=\frac{4\pi}{3}\int_0^{2r}s L(s)H(s/(2r))\,ds,\qquad
       |A(r)-A_Y(r)|\le Cr.                                         \tag{10}
$$
The volume of overlap of two balls at displacement $x$, divided by $r^3$, is $(4\pi/3)H(|x|/(2r))$. The corresponding lattice-point count divided by $r^3$ differs by $O(1/r)$ from this weight, by unit-cube boundary comparison; its total error against $G$ is $O(\chi_{2r}/r)=O(r)$ by the infrared bound. Replacing $G$ by $K$ in the remaining weighted lattice sum costs $O(r)$ by (1), treating a fixed neighborhood of zero separately. Finally the unit-cube error for the weighted $K$ costs $O(r)$ since $|\nabla K(x)|\le C/|x|^2$, $K(x)\le C/|x|$, and the radial weight has Lipschitz constant $C/r$. These estimates apply at every real radius.

Consequently $D(r)=[A_Y(2r)+A_Y(3r)]/[2A_Y(r)]+O(r/A(r))$, since $A_Y(tr)\le t^2 A_Y(r)$ for $t\ge1$, by rescaling the integral and monotonicity of $L$; also $A(r)\asymp\chi_r\gg r$. In particular, the upper bound is $D(r)\le13/2+O(r/A(r))$. The lower endpoint has a one-sided price on every sufficiently large radius:
$$
 D(r)-1\ge c\,\frac{r^2 N_r}{A(r)},\qquad
       [D(r)-1]\,\frac{A(r)^{3/2}}{r^2}\ \longrightarrow\ \infty .   \tag{11}
$$
Indeed each spectral component's contributions to $A_Y(2r)-A_Y(r)$ and $A_Y(3r)-A_Y(r)$ are nonnegative by the pointwise growth of the overlap weight. For $r\sqrt y\le1$ each difference is at least $cr^2$: restrict $s$ to $[r/2,r]$, where the increase in $H$ has a fixed positive lower bound and $e^{-s\sqrt y}\ge e^{-1}$. The $O(r)$ error in the difference is absorbed since $rN_r\to\infty$. The divergence in (11) now uses $N_r\sqrt{S(r^{-2})}\to\infty$ and $A(r)\asymp S(r^{-2})$. The strictly positive lower gap may shrink with scale and does not by itself exclude a white subsequence.
