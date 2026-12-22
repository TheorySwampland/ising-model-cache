# Poisson dilation as positive translation mixing in the original lattice law

Date: 2026-10-27 (America/Los_Angeles). Exploration with complete author-level derivations below; independent review remains outstanding. This continuation reread the unit's full `ENTRY.md` and current status. The prescribed critical infinite-volume free Ising law is retained throughout the lattice applications.

## 1. Result and scope

The Poisson source at a larger radius is an exact positive mixture of translates of the source at a smaller radius, with the known scalar factor \((R/r)^\Delta\). The mixing law is the position of an independent three-dimensional Brownian motion at a downward Bessel hitting time. Its positivity follows from the actual stopping-time construction, rather than an assumed sign of a Fourier quotient.

The original lattice law is invariant under integer translations. Averaging the source center over one lattice cell therefore turns the continuous mixing into an exact dilation inequality for the existing convex source functionals. The difference has an exact Bregman-divergence expression involving their actual signed Hessians. For the Mellin family \(2<p<4\), this is an integral of original magnetic covariance losses. For the fourth defect, it is an integral of original signed fourth forms.

A second result pays the center average. On a fixed narrow complex-center tube, every Poisson coefficient has positive real part. The multivariate Lee–Yang theorem makes the tilted normalizer zero-free for **every** real source strength \(t>0\). A holomorphic logarithm then has a bound linear in t. This controls the entire Mellin integral, including arbitrarily large t, and gives an exponentially small center alias for \(F_p\) and its fixed radius derivatives. No uniform critical variance bound is required.

Consequently the unchanged centered sources satisfy

\[
\partial_\ell\log N_p(w_{e^{-\ell},0,1})
\le\Delta+O(e^{-\gamma e^\ell}),\qquad
\partial_\ell\log\mathcal K_{e^{-\ell}}
\le4\Delta+O(e^{-\gamma e^\ell}).
\tag{B1}
\]

The corresponding Mellin and fourth-defect angular marginals have radial first moment at most \(\Delta/s\), up to the same paid error. This is a spatial estimate using the extended source and the lattice translation law. It does not give the sign relative to the stationary pair angle \(\Delta/(3s)\), a summable scale tail, a non-Gaussian floor, or the quadrupole cancellation.

The scale production also admits an upper bound by the **actual variance production** using the companion signed Hessian upper estimate in `normalization-04.md`. This retains the variance correction needed for dimensionless normalization; it does not declare its sign.

A further original-model spatial estimate in Section 9 controls every single-spin influence of the full Poisson source. At radius-to-mesh ratio \(R=r/a\ge1\), its actual variance-normalized source has maximal squared influence at most \(C/R\), uniformly in fractional lattice centers. For the prescribed pure-power source without variance renormalization, the maximal squared influence is at most \(C R^{2\Delta-2}\). The proof uses the already established Gaussian infrared bound and an explicit positive Gaussian mixture; no unknown critical power law is inserted.

## 2. The exact positive mixing law

Fix the construction parameters

\[
\tfrac12<\Delta<1,\qquad s=3-\Delta,\qquad
\alpha=s-\tfrac32\in(\tfrac12,1).
\tag{B2}
\]

Normalize the spatial kernel by

\[
P_r(x)=\frac{\Gamma(s)}{\pi^{3/2}\Gamma(\alpha)}
\frac{r^{2\alpha}}{(r^2+|x|^2)^s},
\qquad \int_{\mathbb R^3}P_r(x)\,dx=1.
\tag{B3}
\]

The Poisson weight in the preceding notes is

\[
B_r(x)=\left(\frac{2r}{r^2+|x|^2}\right)^s
=C_s r^\Delta P_r(x),
\quad C_s=\frac{2^s\pi^{3/2}\Gamma(\alpha)}{\Gamma(s)}.
\tag{B4}
\]

For Fourier convention \(\widehat P(\xi)=\int e^{i\xi\cdot x}P(x)dx\), a Gaussian integral followed by the gamma integral gives

\[
\widehat P_r(\xi)=\phi_\alpha(r|\xi|),\qquad
\phi_\alpha(x)=\frac{x^\alpha K_\alpha(x)}{2^{\alpha-1}\Gamma(\alpha)},
\qquad\phi_\alpha(0)=1.
\tag{B5}
\]

Here \(K_\alpha\) is the modified Bessel function. The probability interpretation can be established directly. Let \(R_u\) be a Bessel diffusion of dimension \(2-2\alpha\in(0,1)\), stopped on hitting zero, with generator

\[
\mathcal G=\tfrac12\partial_r^2+
\frac{1-2\alpha}{2r}\partial_r.
\tag{B6}
\]

Let \(\tau_0\) be its first hitting time of zero and let \(W_u\) be an independent standard three-dimensional Brownian motion. The bounded solution of
\(\mathcal G f=|\xi|^2f/2\), with \(f(0)=1\) and decay at infinity, is \(f(r)=\phi_\alpha(r|\xi|)\). Thus

\[
E_r e^{-|\xi|^2\tau_0/2}=\phi_\alpha(r|\xi|),
\qquad W_{\tau_0}\sim P_r.
\tag{B7}
\]

The hitting time is finite almost surely. For instance the scale function is proportional to \(r^{2\alpha}\), and the probability of escaping to level L before zero tends to zero as \(L\to\infty\). These standard hitting transforms are also recorded explicitly in Hamana–Matsumoto, equations (2.4)–(2.5), with index \(-\alpha\).

If \(R>r>0\), start the Bessel process at R and let \(\tau_r\) be its first hitting time of r. Define the genuine probability law

\[
Q_{R,r}=\operatorname{Law}_R(W_{\tau_r}).
\tag{B8}
\]

The strong Markov property at \(\tau_r\), together with independent Brownian increments, proves

\[
\boxed{P_R=Q_{R,r}*P_r,
\qquad B_R=(R/r)^\Delta Q_{R,r}*B_r.}
\tag{B9}
\]

Its Fourier transform and consistency are

\[
\widehat Q_{R,r}(\xi)
=\frac{\phi_\alpha(R|\xi|)}{\phi_\alpha(r|\xi|)},
\qquad Q_{R,r}=Q_{R,u}*Q_{u,r}\quad(r<u<R).
\tag{B10}
\]

The denominator in B10 is positive for real \(\xi\), but positivity of Q was already supplied by B8. The family is a radius-dependent convolution evolution; no stationary semigroup in \(R-r\) is asserted. No discretization of its continuous translations is needed below.

## 3. Exact mixing of original lattice sources

At mesh a and center z, retain

\[
w_{a,z,r}(x)=ca^sB_r(ax-z),\quad x\in\mathbb Z^3,
\qquad X_{a,z,r}=\sum_xw_{a,z,r}(x)\sigma_x.
\tag{B11}
\]

Equation B9 holds component by component:

\[
\boxed{
w_{a,z,R}=(R/r)^\Delta
\int w_{a,z-y,r}\,Q_{R,r}(dy).
}
\tag{B12}
\]

This is a Bochner integral in \(\ell^1(\mathbb Z^3)\). At fixed a and radius in a compact positive interval, the \(\ell^1\) norms of all translated source vectors are bounded uniformly in their real centers. In particular every random variable in B12 is still a linear source in the original spin law. The random translation is a mixing device for source coefficients; it does not replace the spin law by a mixture of Gibbs states.

Let \(\mathcal F\) be a nonnegative convex source functional on the positive cone, homogeneous of degree d. The cases used below are

\[
\mathcal F=F_p,\ d=p\ (2<p<4),\qquad
\mathcal F=\mathcal K=-\kappa_4(X^4),\ d=4,\qquad
\mathcal F=V=EX^2,\ d=2.
\tag{B13}
\]

The first is proved in `normalization-03.md`; fourth-defect convexity is the frozen Phase 1 theorem in unit 3.3.2, Section 7; variance convexity is elementary. Translation invariance of the prescribed free state makes
\(z\mapsto\mathcal F(w_{a,z,r})\) a-periodic in each coordinate. Define its **source-center average**

\[
\overline{\mathcal F}_a(r)
=a^{-3}\int_{[0,a]^3}\mathcal F(w_{a,z,r})\,dz.
\tag{B14}
\]

Convexity, B12, and integration of the periodic function over a cell give the exact inequality

\[
\boxed{
\overline{\mathcal F}_a(R)
\le(R/r)^{d\Delta}\overline{\mathcal F}_a(r),
\qquad R\ge r>0.
}
\tag{B15}
\]

For the continuous center shift y, periodicity implies
\(a^{-3}\int_{[0,a]^3}\mathcal F(w_{a,z-y,r})dz
=\overline{\mathcal F}_a(r)\) exactly. This is the step using the actual lattice translation symmetry; continuous translation invariance of the spin state is not assumed.

## 4. The complete positive dilation budget

For fixed \(R>r\), put

\[
f_{z,y}=w_{a,z-y,r},\qquad
g_z=(r/R)^\Delta w_{a,z,R}
=\int f_{z,y}\,Q_{R,r}(dy),\qquad
\delta_{z,y}=f_{z,y}-g_z.
\tag{B16}
\]

The difference \(\delta\) is signed; each interpolation
\(g_z+u\delta_{z,y}\), \(0\le u\le1\), is nonnegative. For the Bregman divergence

\[
\mathcal B_{\mathcal F}(f,g)
=\mathcal F(f)-\mathcal F(g)-D\mathcal F(g)[f-g],
\]

linearity of the derivative and \(E_Q\delta=0\) yield

\[
\boxed{
\overline{\mathcal F}_a(r)-(r/R)^{d\Delta}
\overline{\mathcal F}_a(R)
=a^{-3}\int_{[0,a]^3}\int
\mathcal B_{\mathcal F}(f_{z,y},g_z)\,Q_{R,r}(dy)\,dz.
}
\tag{B17}
\]

Every summand is nonnegative. The complete Hessian form is

\[
\mathcal B_{\mathcal F}(f,g)
=\int_0^1(1-u)D^2\mathcal F(g+u(f-g))[f-g,f-g]\,du.
\tag{B18}
\]

For \(F_p\), retain exactly the signed Hessian already proved in `normalization-03.md`:

\[
D^2F_p(b)[\delta,\delta]
=\frac1{c_p}\int_0^\infty t^{1-p}
\{\operatorname{Var}_0 X_\delta
-\operatorname{Var}_{tX_b}X_\delta\}\,dt,
\qquad
c_p=-\frac\pi{p\sin(\pi p/2)}>0.
\tag{B19}
\]

Thus B17–B19 give an explicit positive integral over translations, interpolation parameters, and actual positive magnetic fields. The field profile is the stated nonnegative interpolation b; it is not replaced by the endpoint source or by a zero-field proxy. The signed source \(\delta\), its full covariance, and all normalizations remain present.

For the fourth defect,

\[
D^2\mathcal K(b)[\delta,\delta]
=12[-\kappa_4(X_\delta,X_\delta,X_b,X_b)]\ge0,
\tag{B20}
\]

so the same dilation gap has a direct fourth-current-compatible budget. For variance, the Bregman divergence is simply

\[
\mathcal B_V(f,g)=V(f-g).
\tag{B21}
\]

At fixed mesh all source norms along B16 are bounded uniformly in z and y. The functional and derivative bounds in `normalization-03.md` justify these integrals in \(\ell^1\). Alternatively finite mixtures and finite source truncations give B17 first, followed by deterministic \(\ell^1\) approximation; the nonnegative Hessian integrals pass by their stated endpoint bounds. No high-dimensional Gaussian approximation enters.

Define the exact averaged dilation production

\[
\mathcal P_{\mathcal F,a}(r)
=d\Delta\overline{\mathcal F}_a(r)
-r\partial_r\overline{\mathcal F}_a(r)\ge0.
\tag{B22}
\]

It equals the limit of the right side of B17 divided by h when \(R=re^h\downarrow r\). The limit exists by smoothness of the left side. This statement does not interchange an infinitesimal limit with an unproved Lévy-density integral; the finite-radius budget B17 is already exact.

### Quantitative comparison to actual variance production

The companion `normalization-04.md` proves the all-support upper bound

\[
D^2F_p(b)[\delta,\delta]
\le A_p V(b)^{p/2-1}V(\delta),
\qquad A_p=\frac{p}{2\Gamma(p/2)}.
\tag{B23}
\]

Let \(M_a(r)=\sup_{z\in\mathbb R^3}V(w_{a,z,r})\). Jensen for variance gives \(V(g_z)\le M_a(r)\), and convexity of its square root gives
\(V(g_z+u\delta_{z,y})\le M_a(r)\). Substituting B23 in B18, then using B21, proves

\[
\boxed{
0\le\overline F_{p,a}(r)-(r/R)^{p\Delta}\overline F_{p,a}(R)
\le\frac{A_p}{2}M_a(r)^{p/2-1}
\{\overline V_a(r)-(r/R)^{2\Delta}\overline V_a(R)\}.
}
\tag{B24}
\]

The factor 1/2 is \(\int_0^1(1-u)du\). Differentiating this finite-gap inequality at \(R=r\) yields

\[
\boxed{
0\le\mathcal P_{F_p,a}(r)
\le\frac{A_p}{2}M_a(r)^{p/2-1}\mathcal P_{V,a}(r).
}
\tag{B25}
\]

There is also a sharper finite-step form. Since
\(D^2(V^{p/2})\succeq pV^{p/2-1}G\), B23 implies convexity on the positive source cone of

\[
J_p(w)=\frac{V(w)^{p/2}}{2\Gamma(p/2)}-F_p(w).
\]

Applying B17 to this actual functional gives

\[
\boxed{
0\le\overline F_{p,a}(r)-(r/R)^{p\Delta}\overline F_{p,a}(R)
\le\frac{\overline{V^{p/2}}_a(r)
-(r/R)^{p\Delta}\overline{V^{p/2}}_a(R)}{2\Gamma(p/2)}.
}
\tag{B25a}
\]

The bar in \(\overline{V^{p/2}}\) averages the power of the actual center-dependent variance; it is not replaced by \((\overline V)^{p/2}\) in this exact statement. The center error for that replacement, including fixed radius derivatives, is exponentially small by the variance alias and its polynomial positive lower bound.

The variance on the right is the original source variance. In particular the dimensionless ratio still has the exact signed correction

\[
r\partial_r\log\frac{\overline F_{p,a}}{(\overline V_a)^{p/2}}
=-\frac{\mathcal P_{F_p,a}}{\overline F_{p,a}}
+\frac p2\frac{\mathcal P_{V,a}}{\overline V_a}.
\tag{B26}
\]

The known scalar homogeneity cancels; B25 alone does not order the two remaining terms. This is consistent with the shape limitation in the companion note.

## 5. A fixed zero-free complex-center tube for all positive strengths

The earlier exponential center bound for the moment generating function used an upper bound of the form \(\exp(C_ta^{-\Delta})\). To treat the full Mellin integral, use the multivariate Lee–Yang zero-free region instead.

Fix a compact positive interval of real radii. The center and radius may be complexified in a small fixed tube around the real parameters. If \(z=v+iy\) and r is real, then with \(x'=ax-v\),

\[
\Re\{r^2+(ax-z)\cdot(ax-z)\}
=r^2+|x'|^2-|y|^2,
\]

\[
|\Im\{r^2+(ax-z)\cdot(ax-z)\}|
\le2|x'||y|.
\tag{B27}
\]

Taking \(|y|\) to be a sufficiently small fixed fraction of r makes the argument of this denominator uniformly small for all lattice sites. The same conclusion holds for a sufficiently small complex displacement of r: its numerator and denominator arguments remain uniformly close to zero. With the principal holomorphic powers, there are a fixed tube \(\mathcal T\) and \(\epsilon_0>0\) such that

\[
\Re w_{a,z,r}(x)\ge\epsilon_0|w_{a,z,r}(x)|>0,
\qquad
\sum_x|w_{a,z,r}(x)|\le C a^{-\Delta}=:\mathcal A_a
\quad((z,r)\in\mathcal T).
\tag{B28}
\]

The tube width is independent of a and t. Its horizontal real center is unrestricted.

For every fixed \(t>0\), the finite-volume magnetic field \(h_x=t w_{a,z,r}(x)\) lies in the right half-plane at every site. The multivariate Lee–Yang theorem therefore says that the normalized moment generating function has no zero in \(\mathcal T\). Exhaust finite free boxes with the full positive Poisson source on each box. Deterministic uniform \(\ell^1\) tails and cylinder convergence give locally uniform convergence to

\[
M_a(z,r;t)=E_{\mu_{\beta_c}^{\mathrm f}}e^{tX_{a,z,r}}.
\]

Hurwitz preserves zero-freeness: on every complex line connecting a real parameter point to a prospective zero, the limit is not identically zero because it is strictly positive at the real point. The source is absolutely summable at this fixed a. No positive homogeneous field or thermodynamic analyticity assumption is being substituted for this summable tilt.

Choose the holomorphic logarithm

\[
P_a(z,r;t)=\log M_a(z,r;t)
\tag{B29}
\]

which is real at real parameters. It is periodic in the real center with period a, since M is and the real logarithm fixes the branch. On the tube,

\[
\Re P_a=\log|M_a|\le t\mathcal A_a.
\tag{B30}
\]

At a real parameter point, spin flip gives \(P_a\ge0\). A one-variable Borel–Carathéodory estimate along a complex line through that point therefore gives, on a smaller fixed tube,

\[
\boxed{|P_a(z,r;t)|\le C t\mathcal A_a
\quad\text{for every }t>0.}
\tag{B31}
\]

For clarity, this bound can be seen without a separate growth assumption on \(\Im\log M\). On a fixed disk let \(f=P_a\), \(A=t\mathcal A_a\), and \(g=A-f\), so \(\Re g\ge0\) and \(0\le g(0)\le A\). Applying the disk Schwarz estimate to \((g-g(0))/(g+g(0))\) bounds \(|g|\) by a constant times A on a half-radius disk. The degenerate case \(g(0)=0\) is constant. Uniform complex lines give B31.

The finite-volume zero-free input is precisely the half-plane version of Lee–Yang, not merely the univariate imaginary-zero statement for a fixed real coefficient vector. A primary statement in the needed form is Fröhlich–Rodriguez, Theorem 1, equation (2.4).

There is already a useful all-strength spatial consequence. Apply the periodic-center Fourier contour argument directly to B31. For each fixed center multi-index \(\beta\) and radius derivative j,

\[
\boxed{
\left|\partial_z^\beta\partial_r^j
\{P_a(z,r;t)-\overline P_a(r;t)\}\right|
\le C_{\beta,j}\,t\,e^{-\gamma/a}
\quad\text{for all }t>0.
}
\tag{B31a}
\]

The constants do not depend on t. Fixed polynomial powers of a from Fourier differentiation and \(\mathcal A_a\) have been absorbed into the exponential. At the original center and \(r=1\), differentiating the actual normalizer and dividing by t gives

\[
\boxed{
|E_{tX_a}\partial_{z_i}X_a|\le Ce^{-\gamma/a},
\quad
\left|E_{tX_a}\partial_{z_i}\partial_{z_j}X_a
+t\operatorname{Cov}_{tX_a}
(\partial_{z_i}X_a,\partial_{z_j}X_a)\right|
\le Ce^{-\gamma/a}
\quad(t>0).
}
\tag{B31b}
\]

These are original-model translation responses at all positive source strengths. The actual covariance and second-source insertion remain together. No radial derivative has been declared zero, and the quadrupole condition does not follow from B31b.

## 6. The full Mellin integral is analytic in the center

Define the complex continuation of the variance and subtracted pressure by

\[
V_a(z,r)=EX_{a,z,r}^2,
\qquad
\mathscr H_a(z,r;t)=\tfrac12t^2V_a(z,r)-P_a(z,r;t).
\tag{B32}
\]

For \(t\mathcal A_a\) sufficiently small, spin flip and the convergent logarithm series give

\[
|\mathscr H_a(z,r;t)|\le C(t\mathcal A_a)^4.
\tag{B33}
\]

Indeed \(|M_a-1|\le\cosh(t\mathcal A_a)-1\), so the quadratic logarithm coefficient is exactly \(V_a/2\), uniformly on the tube. For larger t, B31 and \(|V_a|\le\mathcal A_a^2\) give

\[
|\mathscr H_a(z,r;t)|\le C(t\mathcal A_a)^2.
\tag{B34}
\]

Consequently, for every fixed \(2<p<4\),

\[
F_{p,a}(z,r)=\frac1{c_p}\int_0^\infty
\mathscr H_a(z,r;t)t^{-p-1}dt
\tag{B35}
\]

is holomorphic in a fixed smaller tube and satisfies

\[
\boxed{|F_{p,a}(z,r)|\le C_p\mathcal A_a^p
\le C_p a^{-p\Delta}.}
\tag{B36}
\]

Both endpoints are paid by B33–B34: split the integral at a constant multiple of \(\mathcal A_a^{-1}\). The small-strength integral is proportional to \(\mathcal A_a^4\mathcal A_a^{p-4}\), and the large-strength one to \(\mathcal A_a^2\mathcal A_a^{p-2}\). This also gives the local uniform domination needed for holomorphy. No strength cutoff depending on an unproved scaling limit is left over.

Fourier coefficients in the a-periodic real center now obey

\[
|\widehat F_{p,a}(k,r)|
\le C_p a^{-p\Delta}e^{-2\pi\rho|k|_1/a}
\tag{B37}
\]

for a fixed \(\rho>0\), by shifting the three contours. Cauchy estimates in the small complex radius neighborhood and differentiation of the Fourier series prove, for every fixed horizontal derivative \(\beta\) and radius derivative j,

\[
\boxed{
\sup_{z\in\mathbb R^3}
\left|\partial_z^\beta\partial_r^j
\{F_{p,a}(z,r)-\overline F_{p,a}(r)\}\right|
\le C_{p,\beta,j}e^{-\gamma/a}.
}
\tag{B38}
\]

Here the derivative of the average vanishes when \(|\beta|>0\). Fixed powers of a and fixed Fourier differentiation costs are absorbed by a smaller \(\gamma\). This bound holds uniformly for r in compact positive intervals. It uses bounded spins, the original lattice translation law, and the genuine multivariate Lee–Yang region. A scale-uniform variance bound or P17 is unnecessary.

The same conclusion for V and \(\mathcal K\) follows more directly from their polynomial spin-moment formulas and the deterministic source bound. For the original nonnegative real source the lower bounds

\[
\mathcal K_a(z,r)\ge2\sum_xw_{a,z,r}(x)^4
\ge c_1a^{4s-3},
\qquad
F_{p,a}(z,r)\ge(\mathcal K_a(z,r)/12)^{p/4}
\tag{B39}
\]

hold uniformly on a center cell and compact radius interval. The last inequality is the retained Lee–Yang root-norm comparison of `normalization-03.md`. These polynomial lower bounds pay division by the **actual** functional in relative alias estimates. They do not provide a macroscopic positive floor.

## 7. Original-center scale drift and angular consequence

Exact source reparametrization gives

\[
w_{a,z,r}=w_{a/r,z/r,1},\qquad
\overline{\mathcal F}_a(r)=\overline{\mathcal F}_{a/r}(1).
\tag{B40}
\]

Write \(\ell=\log(1/a)\) and
\(f_p(\ell)=F_p(w_{e^{-\ell},0,1})\). Equations B22, B38, and B40 give

\[
\boxed{
p\Delta f_p(\ell)-f_p'(\ell)
=\mathcal P_{F_p,e^{-\ell}}(1)+O(e^{-\gamma e^\ell}),
\qquad \mathcal P_{F_p,e^{-\ell}}(1)\ge0.
}
\tag{B41}
\]

Combining B41 with B39 proves B1 for \(N_p=F_p^{1/p}\). Similarly

\[
4\Delta\mathcal K(\ell)-\mathcal K'(\ell)
=\mathcal P_{\mathcal K,e^{-\ell}}(1)+O(e^{-\gamma e^\ell}),
\qquad\mathcal P_{\mathcal K,e^{-\ell}}(1)\ge0,
\tag{B42}
\]

and B39 pays its relative version in B1. These inequalities concern every sufficiently small **real** mesh. The functional and its derivative at the original center have been restored; the center average is only an exactly controlled intermediate object.

For a first-angular-moment formulation, define the nonnegative source derivative

\[
A_i(w)=DF_p(w)[e_i]
=\frac1{c_p}\int_0^\infty
\{t(Gw)_i-E_{tX_w}\sigma_i\}t^{-p}dt\ge0.
\tag{B43}
\]

Euler's identity gives \(\sum_iw_iA_i=pF_p(w)\). Thus

\[
\nu_{p,w}(i)=\frac{w_iA_i(w)}{pF_p(w)}
\tag{B44}
\]

is a probability measure on source sites. It integrates the actual sitewise nonlinear magnetization deficit from `symmetry-02.md` over positive strengths. Differentiating the Poisson weights gives

\[
\nabla_H\log N_p(w_{a,q})=s\,E_{\nu_{p,w_{a,q}}}u(q;\cdot).
\tag{B45}
\]

At the centered original lattice source, the spatial first moments vanish exactly by lattice reflections. The radial bound from B41 is

\[
\boxed{
E_{\nu_{p,w_{a,0,1}}}u_4
\le\frac\Delta s+O(e^{-\gamma/a}).
}
\tag{B46}
\]

For the fourth-defect root marginal \(\nu_0\),
\(\nabla_H\log\mathcal K=4sE_{\nu_0}u\); hence B42 gives the same upper bound

\[
\boxed{E_{\nu_0}u_4\le\Delta/s+O(e^{-\gamma/a}).}
\tag{B47}
\]

These upper bounds are stronger than the bare unit-vector bound and require the full translation structure used in B15. Their limiting target for a scale-stationary nonzero functional would be zero, which has not been proved. They also concern a one-point angular marginal, not the pair-angle value \(\Delta/(3s)\) or the quadrupole moment.

## 8. Exact spectral form of the variance budget

This section identifies the variance correction in B25 using the actual lattice covariance, without assigning it a scaling density. By lattice stationarity, let \(\mu_G\) be the finite nonnegative spectral measure on \([-\pi,\pi]^3\) characterized by

\[
G(k)=\int e^{i\theta\cdot k}\,\mu_G(d\theta),
\qquad \mu_G([-\pi,\pi]^3)=G(0)=1.
\tag{B48}
\]

Poisson summation of the deterministic smooth integrable source and then averaging the center cell remove the cross terms between different reciprocal-lattice copies. One obtains the exact positive formula

\[
\boxed{
\overline V_a(r)
=c^2C_s^2a^{-2\Delta}r^{2\Delta}
\int\sum_{n\in\mathbb Z^3}
\phi_\alpha\!\left(\frac{r|\theta+2\pi n|}{a}\right)^2
\mu_G(d\theta).
}
\tag{B49}
\]

All reciprocal copies are kept. The exponentially decaying Bessel transform justifies the sum and center integration at each fixed a. For example before averaging, the lattice Fourier source is
\(a^{-3}\sum_n\widehat B_r((\theta+2\pi n)/a)
e^{\pm i(\theta+2\pi n)\cdot z/a}\); its squared modulus has a-periodic cross phases, whose nonzero modes integrate to zero. The harmless common sign convention disappears from the square.

Using

\[
x\partial_x\log\phi_\alpha(x)
=-x\frac{K_{\alpha-1}(x)}{K_\alpha(x)}=:-q_\alpha(x),
\qquad q_\alpha(x)\ge0,
\tag{B50}
\]

equation B49 gives

\[
\boxed{
\frac{\mathcal P_{V,a}(r)}{2\overline V_a(r)}
=E_{\mathfrak m_{a,r}}q_\alpha\!\left(
\frac{r|\theta+2\pi n|}{a}\right).
}
\tag{B51}
\]

Here \(\mathfrak m_{a,r}\) is the probability measure obtained by normalizing precisely the nonnegative summands in B49. No pointwise covariance envelope, Riesz limit, or spectral regular variation is assumed. The value of B51 depends on the original near-zero spectral distribution and remains part of the unpaid normalization problem.

## 9. Vanishing single-spin influence of the full Poisson source

The following estimate uses the original critical covariance and applies to all real radii and all fractional centers. Set

\[
R=r/a\ge1,\qquad b=z/a,\qquad
p_R(x)=(1+|x|^2/R^2)^{-s},
\qquad
\lambda_R=\sum_xG(x)p_R(x).
\tag{B52}
\]

The Gaussian infrared input, already recorded at the fixed Phase 1 commit in `3.3.3/work/pinned-root-source-flux-and-whole-defect-boundary.md`, Section 2, is

\[
\chi_G(\rho):=\sum_xG(x)e^{-|x|^2/(2\rho^2)}
\le C_{\rm IR}\rho^2\quad(\rho\ge1).
\tag{B53}
\]

For \(0<\rho<1\), the bound \(0\le G(x)\le1\) and the lattice Gaussian sum give \(\chi_G(\rho)\le C\). Thus \(\chi_G(\rho)\le C(1+\rho^2)\) for all \(\rho>0\). A pointwise power-law upper bound on G is not assumed.

### Centered convolution maximum and size

The deterministic source is the positive Gaussian mixture

\[
p_R(x)=\frac1{\Gamma(s)}\int_0^\infty
u^{s-1}e^{-u}e^{-u|x|^2/R^2}\,du.
\tag{B54}
\]

Each Gaussian restricted to the lattice is positive definite, hence so is \(p_R\). Since \(s>3/2\), it is summable and its lattice Fourier transform is continuous and nonnegative. Multiplying the positive covariance spectral measure by that transform shows that \(G*p_R\) is also positive definite. Therefore

\[
\boxed{0\le(G*p_R)(i)\le(G*p_R)(0)=\lambda_R
\quad(i\in\mathbb Z^3).}
\tag{B55}
\]

The upper bound is the elementary fact that the absolute value of a positive-definite function is bounded by its value at zero; entrywise nonnegativity gives the first inequality.

Tonelli, B53, and B54 now give

\[
\begin{aligned}
\lambda_R
&=\frac1{\Gamma(s)}\int_0^\infty
u^{s-1}e^{-u}\chi_G\!\left(\frac R{\sqrt{2u}}\right)du\\
&\le C\left(1+\frac{R^2}{2(s-1)}\right)
\le C_sR^2.
\end{aligned}
\tag{B56}
\]

The integrability requirement for this particular step is only \(s>1\), which is satisfied here.

### The true variance pays the denominator

For all x and y,

\[
1+|x-y|^2/R^2
\le2(1+|x|^2/R^2)(1+|y|^2/R^2),
\]

so

\[
p_R(x-y)\ge2^{-s}p_R(x)p_R(y).
\tag{B57}
\]

Let \(W_R=\sum_xp_R(x)\sigma_x\) and \(V_R=EW_R^2\). Rearranging its nonnegative two-point sum and applying B57 yields

\[
\begin{aligned}
V_R
&=\sum_yG(y)\sum_xp_R(x)p_R(x-y)\\
&\ge2^{-s}\lambda_R\sum_xp_R(x)^2
\ge c_sR^3\lambda_R.
\end{aligned}
\tag{B58}
\]

The last bound follows by restricting x to a fixed-fraction-radius lattice ball, where \(p_R\) is bounded below. It holds for every real \(R\ge1\). In particular the denominator is the original variance; no susceptibility surrogate is substituted for it. Equations B55–B58 give

\[
\boxed{
\sup_i\left(E\left[\frac{W_R}{\sqrt{V_R}}\sigma_i\right]\right)^2
\le\frac{\lambda_R^2}{V_R}
\le C_s\frac{\lambda_R}{R^3}
\le\frac{C_s}{R}.
}
\tag{B59}
\]

### Arbitrary fractional center and the two normalizations

Choose an integer vector n nearest b. Then \(|b-n|\le\sqrt3/2\), and for \(R\ge1\),

\[
L_s^{-1}p_R(x-n)\le p_R(x-b)\le L_s p_R(x-n),
\qquad L_s=(5/2)^s.
\tag{B60}
\]

For example \(1+|x-b|^2/R^2\le(5/2)(1+|x-n|^2/R^2)\), and the reverse inequality follows by interchanging b and n. Positivity of G transfers B60 to the linear convolution and the variance. The squared normalized influence changes by at most the fixed factor \(L_s^4\). Translation by n changes neither constant.

The original Poisson source is exactly

\[
X_{a,z,r}=c\,2^sR^{-s}\sum_xp_R(x-b)\sigma_x.
\tag{B61}
\]

Its positive common amplitude cancels from its true variance normalization. Thus, with \(V_{a,z,r}=EX_{a,z,r}^2\),

\[
\boxed{
\sup_i\left(E\left[\frac{X_{a,z,r}}{\sqrt{V_{a,z,r}}}\sigma_i\right]\right)^2
\le C_s\frac ar.
}
\tag{B62}
\]

Without changing the pure-power source, B55–B56 and B60 instead give

\[
\boxed{
\sup_i|E[X_{a,z,r}\sigma_i]|
\le C_{s,c}R^{2-s}=C_{s,c}(a/r)^{1-\Delta},
\quad
\sup_i(E[X_{a,z,r}\sigma_i])^2
\le C_{s,c}(a/r)^{2-2\Delta}.
}
\tag{B63}
\]

All constants are uniform in z and in real \(a,r\) with \(r/a\ge1\); in particular they are uniform for r in compact positive intervals and all sufficiently small real a. Neither B62 nor B63 requires P17 or a supplied exponent for the actual model. The parameter \(\Delta\in(1/2,1)\) remains the chosen construction exponent.

These estimates directly supply the microscopic-influence parameter in the companion collective-resolvent decomposition of `magnetic-inverse-02.md`. They also apply to the signed angular tests with a paid original Hilbert norm: since \(|E_\alpha w_x|\le s w_x\) and G is entrywise nonnegative,

\[
\operatorname{Var}_0(E_\alpha X_{a,z,r})\le s^2V_{a,z,r}.
\tag{B64}
\]

Thus variance-normalized first-harmonic probes have uniformly bounded original covariance norm. The absolute or relative operator errors in the companion result may be applied with these norms. Dividing such an additive error by a possibly vanishing total defect would require another lower bound and is not done here. In particular B62 does not by itself control the normalized pair angle, and B63 alone supplies no uniform bound on the collective resolvent when the original source variance diverges.

## 10. What the result settles and what it leaves open

The current lattice source admits a positive dilation mechanism unavailable in a generic finite graph: its change of radius is a positive mixture of real translations, and the original state averages those translations exactly over one center cell. The all-strength zero-free estimate then pays that cell average back to the original center. This yields a genuine sign for the **amplitude-compensated** productions B41–B42, complete finite-radius signed-response budgets, and the spatial angular constraints B46–B47.

The compensation cannot be omitted. The original target-normalized functional satisfies
\(f_p'=p\Delta f_p-\mathcal P_{F_p}+\text{error}\), with two nonnegative terms of unpaid relative size. Similarly the dimensionless ratio has the two competing terms in B26. Thus the sign of \(f_p'\), convergence of \(f_p\), and cancellation of the actual pair-angle selection error remain unresolved. The polynomial lower bound B39 only controls denominators; it tends to zero and cannot establish the required non-Gaussian limit.

The present work does not reuse the invalid defect-reflection-positivity step excluded in `symmetry-03.md`, and it does not replace the actual lattice law with the Bessel process. The latter constructs only the deterministic source-mixing probability kernel.

## Source and continuation record

* [normalization-03.md](normalization-03.md): the existing \(2<p<4\) source functional, signed Hessian, positive-cone convexity, root-norm comparison, and summable-source passage. These are inputs here.
* [normalization-04.md](normalization-04.md): the companion signed Hessian upper bound B23 and the variance-normalized correction. The Poisson-radius application B24–B26 retains the actual center average and variance.
* [symmetry-01.md](symmetry-01.md), [scale-pressure-02.md](scale-pressure-02.md), and [symmetry-02.md](symmetry-02.md): the Poisson eigen-equation, earlier fixed-strength alias, exact scale-angle target, and integrated deficit measure. Their unpaid limiting inputs have not been assumed.
* Frozen Phase 1 [unit 3.3.2 `fourth-cumulant-matrix-and-field-comparison.md`](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), Sections 3 and 7: existing signed field-envelope order and fourth-defect convexity/Minkowski. The new use is the specified Poisson dilation and its original-lattice center control.
* Frozen Phase 1 [unit 3.3.3 `pinned-root-source-flux-and-whole-defect-boundary.md`](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/pinned-root-source-flux-and-whole-defect-boundary.md), read in full, Section 2, (RF5)–(RF8), blob `a5688d03ef921ff7eda9e95cd98717e75394dd36`: the actual critical Gaussian infrared input B53. Section 9 extends its source-size mechanism to the full Poisson weights and arbitrary fractional centers; the Gaussian bound itself is inherited.
* Yuji Hamana and Hiroyuki Matsumoto, [The probability distributions of the first hitting times of Bessel processes](https://arxiv.org/pdf/1106.6132), Section 2, equations (2.4)–(2.5): the Bessel hitting transforms with index \(-\alpha\). Equations B8–B12 derive the needed positive convolution directly from the stopping-time construction.
* Jürg Fröhlich and Pierre-François Rodriguez, [Some Applications of the Lee–Yang Theorem](https://arxiv.org/pdf/1205.6643), Theorem 1, equation (2.4): the finite-volume multivariate right-half-plane zero-free region. Equations B27–B38 supply its particular Poisson-tube, logarithm, Mellin, and lattice-alias application.

No numerical experiment is used in these proofs. The next useful estimate would compare the two actual productions in B26 using critical spatial information, or control their residual scale integral. B49–B51 identify the variance-side spectral quantity; B17–B20 retain the magnetic/current side without a generic angular-sign assumption.
