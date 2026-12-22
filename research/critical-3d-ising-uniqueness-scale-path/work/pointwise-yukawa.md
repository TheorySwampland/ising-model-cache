# Relative pointwise covariance in every lattice direction

Use the critical infinite free state and assume the [quantitative angular momentum estimate (1)](https://github.com/TheorySwampland/ising-model-cache/blob/0dd18ade0ad6215cea7328773518aaeaf87253e4/research/critical-3d-ising-lorentzian/work/spectral-binder-sum.md). In its Fourier convention the finite positive zero-transverse-momentum measure $\rho$ has radial comparison multiplier $\int(|k|^2+y)^{-1}\rho(dy)$. Set
$$
 L(R)=\int e^{-R\sqrt y}\,\rho(dy),\qquad N_R=\rho([0,R^{-2}]).
$$
From the [actual low-mass estimate](spectral-split.md), $N_R\sqrt{S(R^{-2})}\to\infty$, hence $RN_R\to\infty$. On any sequence for which $RN_R/(\log R)^2\to\infty$ one has
$$
    G(x)=\frac{L(|x|)}{4\pi |x|}(1+o(1)),\qquad R=|x|\to\infty,      \tag{1}
$$
uniformly in the lattice direction. Adopting also the [stretched infrared estimate (2)](https://github.com/TheorySwampland/ising-model-cache/blob/1b5c6b95a32ef77e3d899b7b02b74aa10fb82838/research/critical-3d-ising-lorentzian/work/stretched-infrared-bound.md), the condition on $N_R$ holds on all sufficiently large real radii. That input implies $S(R^{-2})/R^2\le C\exp[-c(\log R)^\zeta]$ for fixed $0<\zeta<1/3$, so $RN_R$ dominates every fixed power of $\log R$. This all-radius conclusion inherits the research status of both cited estimates. The radial amplitude $L(R)$ can tend to zero and need not be regularly varying.

## Positive smoothing and its absolute error

Let $\varphi\ge0$ be smooth, supported in the box $[-1,1]^3$, with integral one. Use an integer center $z_0$, and $M\gg1$ with $M=o(R)$ and $|z_0-x|_\infty\le C M$. The lattice average
$$
 T(z_0,M)=M^{-3}\sum_z\varphi((z-z_0)/M)G(z)
$$
differs from the corresponding continuum average of $K(z)=L(|z|)/(4\pi |z|)$ by $O_\varphi(M^{-2})$, uniformly in the center. To prove this, apply Poisson summation to the lattice test in the central Brillouin cube. Its main Fourier factor is a phase times $\widehat\varphi(Mk)$; nonprincipal images are $O_{\varphi,n}(M^{-n})$ uniformly, for any $n$, and the torus spectral density has finite mass. In $|k|\le c$ use the cited bound on the multiplier difference, $C/|k|$. Its integral against $|\widehat\varphi(Mk)|$ is $O_\varphi(M^{-2})$ in three dimensions. Outside this ball the true spectral measure has finite torus mass. The continuum multiplier is bounded by $\rho([0,\infty))/|k|^2$, hence has rapidly decreasing total contribution there after smearing. The inverse Fourier formula for each Yukawa kernel and Fubini give the indicated continuum average. The total lattice weight is $1+O_{\varphi,n}(M^{-n})$, independently of the center.

## Uniform unsmearing with reflection positivity

By cubic symmetry take $x_1\ge x_2,x_3\ge0$; in particular $x_1\ge R/\sqrt3$. Use integral $M$, taken sufficiently small compared to $R$ below. An outer cube of radius $M$ about $x+2M(1,1,1)$ has every nonnegative coordinate at least the corresponding coordinate of $x$, so $G(z)\le G(x)$ there. The underlying [MMS reflection comparison (5.2)](https://arxiv.org/html/1912.07973v4#S5.SS1) includes reflections in mid-edge and vertex coordinate planes, and face-diagonal planes on the cubic lattice.

For the opposite inequality use an inner cube with first center coordinate $x_1-10M$. For $j=2,3$ its center coordinate is $x_j-2M$ when $x_j\ge3M$, and zero otherwise. For any lattice point $z$ of this cube first replace its coordinates by their absolute values. Large transverse coordinates are at most $x_j$. If a small transverse coordinate exceeds $x_j$, its excess is at most $M$. Move it down one while incrementing the first coordinate by one, repeatedly until it is $x_j$. Each such move from $(a,b)$ to $(a+1,b-1)$ is reflection across the integer-offset plane $y_1-y_j=a-b+1>0$. The origin and the initial point lie on its inner side, so $G$ cannot increase. All these moves together cost at most $2M$ of the first coordinate's initial slack of at least $9M$. The resulting point is componentwise bounded by $x$; ordinary outward coordinate steps reach $x$ with further nonincrease. Thus $G(z)\ge G(x)$ throughout the inner cube. Ties of the largest coordinates and zero coordinates are included. Normalized smooth averages on these cubes now sandwich $G(x)$.

For every point in either averaging region, $r=|z|=R+O(M)$. Put $\ell=M/R$. On $R\sqrt y\le 8\log R$, changing $R$ to $r$ multiplies $e^{-R\sqrt y}$ by $1+O(\ell\log R)$ when $\ell\log R$ is small. On the complement, both integrals cost $O(\rho([0,\infty))R^{-4})$ since $r\ge R/2$. And $L(R)\ge e^{-1}N_R$. Thus the continuum averages divided by $K(x)$ are $1+O(\ell\log R+R^{-4}/N_R)$. The absolute angular cost after division is $O(1/(R\ell^2 N_R))$. With rounded $M\asymp R\ell$ this gives
$$
 \frac{G(x)}{K(x)}
     =1+O\!\left(\ell\log R+\frac1{R\ell^2 N_R}+
                  \frac{R^{-4}}{N_R}+M^{-n}\right).     \tag{2}
$$
If $A=RN_R/(\log R)^2\to\infty$, take $\ell=(\log R)^{-1}A^{-1/3}$; then both leading errors are $O(A^{-1/3})$, and $R\ell\to\infty$ by finiteness of $\rho$. This proves (1). The same squeeze applies to any direction with the same constants.

Equation (1) yields $G(x)/G(x')\to1$ uniformly when $|x|=|x'|\to\infty$ under the same inputs. For separations $rR$ and $R$ it explicitly retains the one-dimensional factor $L(rR)/L(R)$; determining that radial ratio on arbitrary meshes is still necessary.

One cross-mesh inequality is uniform even over **unbounded** ratios of starting radii. Since $L(r)$ is nonincreasing, the all-radius form gives
$$
 \sup_{|y|\ge |x|\ge R}\frac{|y|G(y)}{|x|G(x)}\longrightarrow1.
$$
The lower bound one in the supremum is attained by $y=x$; for its upper bound use (1) twice and cancel the ratio of the two positive spectral Laplace transforms by monotonicity. Log convexity of $L$, by Hölder under the same positive $\rho$, also gives
$$
 r_2G(x_2)\le(1+o(1))\,[r_1G(x_1)]^{1-\theta}[r_3G(x_3)]^\theta,
 \quad r_i=|x_i|,\quad r_2=(1-\theta)r_1+\theta r_3,\quad 0\le\theta\le1 ,
$$
with error uniform as $\min r_i\to\infty$. Both conclusions share the stated input status of (1); they give all-gap one-sided control of the microscopic running amplitude, leaving the rate of its decrease open.

Under the same stretched infrared estimate, for each fixed $0<\zeta<1/3$, (2) gives the stronger uniform error $O(\exp[-c'(\log R)^\zeta])$: the low-mass bound makes $RN_R\ge \exp[c(\log R)^\zeta]$ eventually and the factor $(\log R)^2$ in $A$ is absorbed by reducing $c$. Thus for arbitrary lattice directions on successive dyadic radii $r_j=|x_j|=2^j$, the entire late upward variation satisfies
$$
 \sum_{j\ge J}
    \bigl[\log(r_{j+1}G(x_{j+1}))-\log(r_jG(x_j))\bigr]_+
           \le C\exp(-c'' J^\zeta).
$$
Indeed the increment of $\log L(r_j)$ is nonpositive and the pointwise relative errors are summable on this mesh (reducing the stretched-exponential constant absorbs the polynomial factor from summation).
