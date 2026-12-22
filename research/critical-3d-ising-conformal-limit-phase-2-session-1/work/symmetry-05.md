# A positive spatial Lévy budget for the actual Poisson dilation

Date: 2026-10-27 (America/Los_Angeles). Sixth exploration batch, continuing from main `9511aeb7d09e57e4bb755330e9caa0b088659833`. The root `AGENTS.md`, this unit's complete `ENTRY.md`, and current status were read. Only this new manuscript is written. All arguments below are analytic author derivations; no independent review or literature-priority claim is made.

## 1. What this continuation adds

The positive radius mixing in [symmetry-04.md](symmetry-04.md) has an explicit, strictly positive spatial Lévy density. For the parameters of the prescribed source,

\[
\frac12<\Delta<1,\qquad s=3-\Delta,\qquad
\alpha=s-\frac32\in(\tfrac12,1),
\tag{L1}
\]

the density at unit radius is

\[
\boxed{
n_\alpha(y)=\frac1{\pi^3|y|}
\int_0^\infty
\frac{v e^{-v|y|}}{J_\alpha(v)^2+Y_\alpha(v)^2}\,dv,
\qquad y\ne0.
}
\tag{L2}
\]

Its short-distance order is \(|y|^{-4}\), while its long-distance order is \(|y|^{-3-2\alpha}\). It gives a convergent, positive Dirichlet expression for the actual lattice dilation production, retaining the signed source differences and the magnetic interpolation fields.

This representation supplies spatial estimates which were absent from the preceding finite-mixture formula. Write \(\overline{\mathcal F}_a(r)\) for the average over one source-center lattice cell, and let \(\mathcal P_{\mathcal F,a}^{A}(r)\) denote the part of its production carried by translation vectors in A. For \(\mathcal F=F_p\), \(2<p<4\), for the fourth defect \(\mathcal K\), and for the variance V, we prove

\[
\boxed{
0\le\mathcal P_{\mathcal F,a}^{\{|y|<\varepsilon r\}}(r)
\le C\varepsilon\overline{\mathcal F}_a(r),\qquad
0\le\mathcal P_{\mathcal F,a}^{\{|y|>Lr\}}(r)
\le C L^{-2\alpha}\overline{\mathcal F}_a(r)
}
\tag{L3}
\]

for \(0<\varepsilon\le1\le L\), uniformly in mesh and source radius. Thus the production, measured in units of the original functional, cannot be hidden in translations at the lattice mesh or at an arbitrarily large multiple of the source radius. The bounds remain valid when the functional tends to zero: their right sides contain that same functional, rather than an unrelated error subsequently divided by an unknown defect floor. They do not imply a positive lower bound for total production in those units.

The conditional covariance remainder from [magnetic-inverse-02.md](magnetic-inverse-02.md) can also be inserted into every signed spatial direction in this budget. For \(\beta=(p-2)/2\), we obtain a positive decomposition

\[
\mathcal P_{F_p,a}^{A}
=\mathcal P_{p,a}^{\mathrm{cond},A}
 +\mathcal E_{p,a}^{A},\qquad
0\le\mathcal E_{p,a}^{A}
\le C_p\zeta_*^\beta\mathcal P_{V,a}^{A},
\tag{L4}
\]

where \(\zeta_*\) is the maximal squared single-spin influence over the translated endpoint sources. For the actual critical Poisson source,

\[
\zeta_*\le C(a/r)^{2-2\Delta},\qquad
\zeta_*\le C(a/r)\overline V_a(r).
\tag{L5}
\]

The first bound retains the problem's original pure-power amplitude; the second gives the variance-normalized version. No variance or non-Gaussian lower bound is used. A further coordinatewise derivative estimate in Section 8 retains the actual covariance profile, improving the spatial information in a purely Hilbert-norm derivative bound.

These are statements about the prescribed critical nearest-neighbor free Ising law on \(\mathbb Z^3\). The Bessel calculation itself is deterministic. No continuum scaling law, full-sequence limit, conformal invariance, or new critical exponent bound is assumed or proved.

## 2. The positive Stieltjes representation of the radius symbol

The normalized deterministic kernel and its transform, already derived in symmetry-04, are

\[
P_r(x)=\frac{\Gamma(s)}{\pi^{3/2}\Gamma(\alpha)}
\frac{r^{2\alpha}}{(r^2+|x|^2)^s},\qquad
\widehat P_r(\xi)=\phi_\alpha(r|\xi|),
\]

\[
\phi_\alpha(x)=\frac{x^\alpha K_\alpha(x)}{2^{\alpha-1}\Gamma(\alpha)},
\qquad
-x\partial_x\log\phi_\alpha(x)
=q_\alpha(x):=x\frac{K_{\alpha-1}(x)}{K_\alpha(x)}.
\tag{L6}
\]

We now derive the positive resolvent representation, including its normalization. Put

\[
f_\alpha(z)=\frac{K_{\alpha-1}(\sqrt z)}
 {\sqrt z K_\alpha(\sqrt z)},\qquad
z\in\mathbb C\setminus(-\infty,0],
\tag{L7}
\]

with the principal square root. Then

\[
\boxed{
f_\alpha(z)=\int_0^\infty\frac{\rho_\alpha(v)}{z+v}\,dv,
\qquad
\rho_\alpha(v)=\frac2{\pi^2v[J_\alpha(\sqrt v)^2+Y_\alpha(\sqrt v)^2]}.
}
\tag{L8}
\]

Here is a direct proof, so that positivity is not inferred merely from the sign of a real Fourier quotient.

First, the denominator in L7 has no zero on the slit plane. If \(K_\alpha(\sqrt z)=0\), the decaying function
\(u(x)=x^\alpha K_\alpha(x\sqrt z)\), \(x\ge1\), would satisfy

\[
(x^{1-2\alpha}u')'=z x^{1-2\alpha}u,\qquad u(1)=0.
\]

Multiplication by \(\bar u\) and integration gives

\[
-\int_1^\infty x^{1-2\alpha}|u'|^2dx
=z\int_1^\infty x^{1-2\alpha}|u|^2dx.
\tag{L9}
\]

Decay follows from \(\operatorname{Re}\sqrt z>0\). The nonzero solution would force z to be negative real, outside the domain. This proves analyticity of L7 there.

At \(z=-t^2+i0\), the Bessel connection formula gives

\[
K_\nu(it)=-\frac{i\pi}{2}e^{-i\pi\nu/2}H_\nu^{(2)}(t),
\quad
f_\alpha(-t^2+i0)
=\frac{H_{\alpha-1}^{(2)}(t)}{tH_\alpha^{(2)}(t)}.
\tag{L10}
\]

The real Wronskian identity

\[
J_{\alpha-1}(t)Y_\alpha(t)
-Y_{\alpha-1}(t)J_\alpha(t)=-\frac2{\pi t}
\]

therefore yields

\[
\operatorname{Im} f_\alpha(-t^2+i0)
=-\frac2{\pi t^2[J_\alpha(t)^2+Y_\alpha(t)^2]}.
\tag{L11}
\]

The sum of squares never vanishes, again by the Wronskian. The standard small- and large-argument Bessel formulas give, uniformly for the keyhole contour in the slit plane,

\[
f_\alpha(z)=O(|z|^{\alpha-1})\quad(z\to0),
\qquad
f_\alpha(z)=O(|z|^{-1/2})\quad(|z|\to\infty).
\tag{L12}
\]

The small contour contribution to Cauchy's formula is \(O(\varepsilon^\alpha)\); the large contribution is \(O(R^{-1/2})\). Both vanish. Taking the difference of the two boundary values and using L11 gives exactly L8. This also excludes any omitted atom, polynomial, or killing term. These facts use only \(0<\alpha<1\), which includes L1.

For traceability, the standard formulas used here are NIST DLMF [10.27.8](https://dlmf.nist.gov/10.27.E8), [10.5.2](https://dlmf.nist.gov/10.5.E2), [10.30.2](https://dlmf.nist.gov/10.30.E2), and [10.40.2](https://dlmf.nist.gov/10.40.E2). The quotient representation L8 and its application below are derived here, without a claim that this special-function identity is new to the literature.

Define \(\psi_\alpha(z)=zf_\alpha(z)\). Equations L6 and L8 give

\[
\psi_\alpha(z)=\int_0^\infty\frac z{z+v}\rho_\alpha(v)dv,
\qquad q_\alpha(x)=\psi_\alpha(x^2).
\tag{L13}
\]

In particular \(\psi_\alpha\) is a positive mixture of resolvent symbols. The representation is stronger than its nonnegativity on the positive real axis.

## 3. From the resolvent to the spatial jump density

For \(z\ge0\),

\[
\frac z{z+v}=\int_0^\infty(1-e^{-zu})v e^{-vu}\,du.
\]

Tonelli in L13 therefore proves

\[
\psi_\alpha(z)=\int_0^\infty(1-e^{-zu})m_\alpha(u)du,
\quad
m_\alpha(u)=\frac2{\pi^2}
\int_0^\infty\frac{e^{-uv}}
 {J_\alpha(\sqrt v)^2+Y_\alpha(\sqrt v)^2}dv>0.
\tag{L14}
\]

Mix the three-dimensional heat densities:

\[
n_\alpha(y)=\int_0^\infty
(4\pi u)^{-3/2}e^{-|y|^2/(4u)}m_\alpha(u)du.
\tag{L15}
\]

The elementary Yukawa resolvent

\[
\int_0^\infty (4\pi u)^{-3/2}
e^{-|y|^2/(4u)-vu}du
=\frac{e^{-\sqrt v|y|}}{4\pi|y|}
\]

and the substitution \(v=t^2\) give L2 with precisely its displayed constant. In particular

\[
\boxed{
q_\alpha(|\xi|)
=\int_{\mathbb R^3}(1-\cos(\xi\cdot y))n_\alpha(y)dy.
}
\tag{L16}
\]

There is no Gaussian part. For a check of the normalization by an exact endpoint identity, at \(\alpha=1/2\) one has
\(J_{1/2}(t)^2+Y_{1/2}(t)^2=2/(\pi t)\), so L2 gives
\(n_{1/2}(y)=1/(\pi^2|y|^4)\) and L16 gives \(q_{1/2}(|\xi|)=|\xi|\). This is an analytic identity, not a numerical check or an assumption at the parameter range in L1.

### The two spatial regimes

The usual real Bessel asymptotics imply

\[
J_\alpha(t)^2+Y_\alpha(t)^2\sim\frac2{\pi t}
\quad(t\to\infty),
\]

\[
J_\alpha(t)^2+Y_\alpha(t)^2\sim
\frac{2^{2\alpha}\Gamma(\alpha)^2}{\pi^2}t^{-2\alpha}
\quad(t\downarrow0).
\tag{L17}
\]

These follow respectively from DLMF [10.17.3--4](https://dlmf.nist.gov/10.17) and [10.7.3--4](https://dlmf.nist.gov/10.7). Substitution into the positive Laplace integral L2 gives

\[
\boxed{
n_\alpha(y)\sim\frac1{\pi^2}|y|^{-4}\quad(|y|\downarrow0),
\qquad
n_\alpha(y)\sim c_\alpha|y|^{-3-2\alpha}
\quad(|y|\to\infty),
}
\]

\[
c_\alpha=\frac{\Gamma(2\alpha+2)}
 {\pi 2^{2\alpha}\Gamma(\alpha)^2}.
\tag{L18}
\]

For example, rescale \(t=v/|y|\) in L2 and use L17. The reciprocal sum of squares is bounded by a fixed multiple of \(\min(t,t^{2\alpha})\). Its separate bounds by \(Ct\) and \(Ct^{2\alpha}\) supply the respective integrable Laplace majorants in the two limits. Positivity and continuity on the remaining compact intervals then imply the global comparisons

\[
n_\alpha(y)\asymp
\begin{cases}
|y|^{-4},&0<|y|\le1,\\
|y|^{-3-2\alpha},&|y|\ge1.
\end{cases}
\tag{L19}
\]

Constants may depend on \(\alpha\), uniformly if it stays in a compact subinterval of \((1/2,1)\). In particular

\[
\int (1\wedge|y|^2)n_\alpha(y)dy<\infty,
\quad
\int_{|y|<\varepsilon}|y|^2n_\alpha(y)dy\le C\varepsilon,
\quad
\int_{|y|>L}n_\alpha(y)dy\le C L^{-2\alpha}.
\tag{L20}
\]

At radius r set

\[
n_{\alpha,r}(y)=r^{-3}n_\alpha(y/r).
\tag{L21}
\]

Its symbol is \(q_\alpha(r|\xi|)\), the derivative with respect to **log radius**. Thus the short-jump density is comparable to \(r|y|^{-4}\), and the long-jump density to \(r^{2\alpha}|y|^{-3-2\alpha}\). Omitting the factor r in the short-jump regime would correspond to a different time convention.

### The finite-radius mixing law is infinitely divisible

The probability \(Q_{R,r}\) from symmetry-04 has transform
\(\phi_\alpha(R|\xi|)/\phi_\alpha(r|\xi|)\). Integrating L6 and L16 gives

\[
\widehat Q_{R,r}(\xi)
=\exp\left\{\int_{\mathbb R^3}
(\cos(\xi\cdot y)-1)N_{R,r}(y)dy\right\},
\]

\[
\boxed{N_{R,r}(y)=\int_r^R n_{\alpha,u}(y)\,\frac{du}{u}>0.}
\tag{L22}
\]

This is an explicit positive Lévy measure for each finite radius change. It is consistent with the earlier Bessel stopping-time construction. It describes a convolution evolution depending on radius, and does not replace that evolution by a stationary process in \(R-r\).

## 4. The exact original-lattice Dirichlet formula

Retain the original positive source, with no variance adjustment,

\[
w_z(i)=w_{a,z,r}(i)
=ca^s\left(\frac{2r}{r^2+|ai-z|^2}\right)^s,
\qquad X_z=\sum_iw_z(i)\sigma_i.
\tag{L23}
\]

The deterministic relation \(B_r=C_s r^\Delta P_r\), together with L6 and L16, proves the exact vector identity

\[
\boxed{
r\partial_rw_z=\Delta w_z+
\frac12\int_{\mathbb R^3}
(w_{z+y}+w_{z-y}-2w_z)n_{\alpha,r}(y)dy.
}
\tag{L24}
\]

This is an absolutely convergent integral in \(\ell^1(\mathbb Z^3)\). Near zero the symmetric second difference is \(O(|y|^2)\) in that norm; outside a neighborhood of zero, the translated source norms are uniformly bounded and the Lévy tail has finite mass. It is not legitimate to drop the symmetric compensation and treat the first difference as absolutely integrable near zero.

We use source functionals \(\mathcal F\) with the following properties on the positive cone: degree-d homogeneity, differentiability twice along the displayed source segments, a positive semidefinite signed Hessian, nonnegative coordinate derivatives, and nonnegative coordinate Hessian entries. The relevant cases are

\[
(\mathcal F,d)=(F_p,p),\quad(\mathcal K,4),\quad(V,2).
\tag{L25}
\]

For \(F_p\), the accepted formula is

\[
D^2F_p(b)[\delta,\delta]
=\frac1{c_p}\int_0^\infty t^{1-p}
\{\operatorname{Var}_0X_\delta
-\operatorname{Var}_{tX_b}X_\delta\}\,dt,
\quad c_p=-\frac\pi{p\sin(\pi p/2)}>0.
\tag{L26}
\]

The signed positivity is the inherited full field-envelope Loewner input. Entrywise positivity follows from the inherited entrywise covariance comparison; its integrated first derivative is the positive magnetization deficit. For \(\mathcal K\),
\(D^2\mathcal K(b)[\delta,\delta]=-12\kappa_4(X_\delta,X_\delta,X_b,X_b)\); the signed PSD statement is the frozen fixed-pair theorem, and entrywise nonnegativity is the usual ferromagnetic fourth-cumulant sign. For V, these facts follow from its Hessian \(2G\). These inputs are credited in the source record, not counted again as new comparisons.

Write \(\langle\cdot\rangle_z=a^{-3}\int_{[0,a]^3}\cdot\,dz\). Let

\[
\delta_{z,y}=w_{z+y}-w_z,\qquad
b_{z,y,u}=(1-u)w_z+uw_{z+y},\qquad 0\le u\le1.
\tag{L27}
\]

Every base field b is a nonnegative source in the original law. The difference \(\delta\) is signed. Define its center-averaged symmetrized Bregman energy by

\[
\begin{aligned}
\mathfrak e_{\mathcal F}(y)
&=\frac12\left\langle
\big( D\mathcal F(w_{z+y})-D\mathcal F(w_z)\big)
[w_{z+y}-w_z]\right\rangle_z\\
&=\frac12\int_0^1
\left\langle D^2\mathcal F(b_{z,y,u})
[\delta_{z,y},\delta_{z,y}]\right\rangle_zdu\ge0.
\end{aligned}
\tag{L28}
\]

Both functions and the paired derivative expressions are a-periodic in z. This uses exact integer-translation invariance of the original critical free law. Applying \(D\mathcal F(w_z)\) to L24, using Euler's identity and changing the center variable in the two compensated terms proves

\[
\boxed{
\mathcal P_{\mathcal F,a}(r)
:=d\Delta\overline{\mathcal F}_a(r)
-r\partial_r\overline{\mathcal F}_a(r)
=\int_{\mathbb R^3}\mathfrak e_{\mathcal F}(y)
n_{\alpha,r}(y)dy.
}
\tag{L29}
\]

One can first restrict to \(\varepsilon<|y|<L\), perform the finite integral and periodic change of variable, and then pass to the compensated integral using L24. The positive expression L28 and the bounds in the next section give an independent integrable majorant. Thus L29 is a paid infinitesimal formula, beyond the mere existence of a derivative of finite Jensen gaps.

For every symmetric measurable set A, define

\[
\mathcal P_{\mathcal F,a}^{A}(r)
=\int_A\mathfrak e_{\mathcal F}(y)n_{\alpha,r}(y)dy.
\tag{L30}
\]

All such pieces are nonnegative. In the variance case,

\[
\mathfrak e_V(y)=\left\langle
\operatorname{Var}_0(X_{z+y}-X_z)\right\rangle_z,
\quad
\mathcal P_{V,a}^{A}
=\left\langle\int_A
\operatorname{Var}_0(X_{z+y}-X_z)n_{\alpha,r}(y)dy\right\rangle_z.
\tag{L31}
\]

In the fractional case, L26 and L28 make L29 a positive integral over y, u, and t of the original magnetic signed covariance loss. No selected-current law is introduced.

## 5. Uniform spatial localization of the production

### Small jumps cost only their squared relative displacement

The exact Poisson profile has

\[
|\nabla_z\log w_z(i)|
=\frac{2s|ai-z|}{r^2+|ai-z|^2}\le\frac sr.
\tag{L32}
\]

Consequently, for \(h=|y|/r\),

\[
e^{-sh}w_z(i)\le w_{z+y}(i)\le e^{sh}w_z(i),
\qquad
|\delta_{z,y}(i)|\le(e^{sh}-1)b_{z,y,u}(i).
\tag{L33}
\]

The latter holds for every u, since b lies between its endpoints coordinate by coordinate. Nonnegative coordinate Hessian entries and Euler differentiation now give

\[
\begin{aligned}
D^2\mathcal F(b)[\delta,\delta]
&\le D^2\mathcal F(b)[|\delta|,|\delta|]\\
&\le(e^{sh}-1)^2D^2\mathcal F(b)[b,b]\\
&=d(d-1)(e^{sh}-1)^2\mathcal F(b).
\end{aligned}
\tag{L34}
\]

Convexity gives
\(\langle\mathcal F(b_{z,y,u})\rangle_z\le\overline{\mathcal F}_a(r)\), since the two endpoints have the same center average. Therefore

\[
\boxed{
0\le\mathfrak e_{\mathcal F}(y)
\le\frac{d(d-1)}2(e^{s|y|/r}-1)^2
\overline{\mathcal F}_a(r).
}
\tag{L35}
\]

For \(|y|\le r\), the right side is at most
\(C_{d,s}(|y|/r)^2\overline{\mathcal F}_a(r)\). Combining this with L20--L21 proves the first bound of L3.

### Arbitrarily distant jumps have a uniform per-jump cost

Expand the first line of L28. The two diagonal terms average to \(d\overline{\mathcal F}\) each. Both cross terms are nonnegative because the coordinate derivative and the opposite endpoint source are nonnegative. Hence

\[
\boxed{0\le\mathfrak e_{\mathcal F}(y)
\le d\overline{\mathcal F}_a(r)\quad\hbox{for every }y.}
\tag{L36}
\]

The second bound of L3 follows immediately from the Lévy tail L20. In particular, with
\(A_{\varepsilon,L}=\{\varepsilon r\le|y|\le Lr\}\),

\[
\boxed{
0\le\mathcal P_{\mathcal F,a}(r)
-\mathcal P_{\mathcal F,a}^{A_{\varepsilon,L}}(r)
\le C(\varepsilon+L^{-2\alpha})
\overline{\mathcal F}_a(r).
}
\tag{L37}
\]

For example, the entire contribution from \(|y|\le a\) is
\(O(a/r)\overline{\mathcal F}_a(r)\) when \(a\le r\). The production at the source scale can therefore be studied using fixed macroscopic translates with a uniformly controlled discarded budget. This is exact after the source-center average. The previously proved exponential center alias transfers the total dilation identity back to the original center; L37 itself does not need an alias estimate.

The factor \(\overline{\mathcal F}\) in L37 is deliberate. These are uniform bounds for the finite measures
\(\mathfrak e_{\mathcal F}(y)n_{\alpha,r}(y)dy/\overline{\mathcal F}\), whose total masses can tend to zero. They are not claimed to be probability measures normalized by total production, since a lower bound for \(\mathcal P_{\mathcal F}/\overline{\mathcal F}\) has not been proved.

### Strict positivity at each mesh uses the original local DLR law

For V and \(F_p\), every nonempty positive-volume annulus has strictly positive production at every fixed a and r. This is an actual-model statement, although not a uniform lower bound.

First, any nonzero signed \(\ell^1\) source \(Z_\delta\) has positive zero-field variance. If \(\delta_i\ne0\), conditional variance at site i gives

\[
\operatorname{Var}_0Z_\delta
\ge\delta_i^2\,E_0[\operatorname{Var}(\sigma_i\mid\sigma_{j\ne i})]
\ge\delta_i^2\operatorname{sech}^2(6\beta_c)>0.
\tag{L38}
\]

This uses the prescribed finite nearest-neighbor coupling and its exact DLR conditional law. If b is strictly positive at every site, then at the actual tilt \(tX_b\),

\[
E_{tX_b}\sigma_i\ge\tanh(tb_i-6\beta_c)\longrightarrow1
\quad(t\to\infty).
\]

For signed \(\delta\in\ell^1\), dominated convergence consequently gives
\(\operatorname{Var}_{tX_b}Z_\delta\to0\). For instance apply
\((\sum_i|\delta_i||\sigma_i-1|)^2
\le\|\delta\|_1\sum_i|\delta_i||\sigma_i-1|^2\).
Together with L26 and L38 this proves

\[
D^2F_p(b)[\delta,\delta]>0\quad(\delta\ne0).
\tag{L39}
\]

Every Poisson endpoint and every interpolation b in L27 is strictly positive, and \(\delta_{z,y}\ne0\) for \(y\ne0\). Equations L28 and L31 prove the assertion. The strength needed in this proof may grow with the source scale; it supplies no scale-uniform coercivity. It is therefore insufficient to infer a nonzero limiting production.

## 6. The variance budget has a controlled spectral scale as well

For comparison with the spatial jump localization, retain the exact covariance spectral measure \(\mu_G\) and all reciprocal-lattice copies from symmetry-04. With
\(x_{\theta,n}=r|\theta+2\pi n|/a\),

\[
\overline V_a(r)=C_a(r)
\int\sum_n\phi_\alpha(x_{\theta,n})^2\mu_G(d\theta),
\qquad
C_a(r)=c^2C_s^2a^{-2\Delta}r^{2\Delta},
\tag{L40}
\]

\[
\mathcal P_{V,a}(r)=2C_a(r)
\int\sum_n q_\alpha(x_{\theta,n})
\phi_\alpha(x_{\theta,n})^2\mu_G(d\theta).
\tag{L41}
\]

The standard K asymptotics used earlier give

\[
q_\alpha(x)\sim
\frac{2^{1-2\alpha}\Gamma(1-\alpha)}{\Gamma(\alpha)}x^{2\alpha}
\quad(x\downarrow0),
\qquad
q_\alpha(x)=x+\frac{1-2\alpha}{2}+O(x^{-1})
\quad(x\to\infty).
\tag{L42}
\]

Thus the positive symbol is comparable to
\(x^{2\alpha}/(1+x)^{2\alpha-1}\). The part of L41 with \(x<\varepsilon\le1\) is at most
\(C\varepsilon^{2\alpha}\overline V_a(r)\).

There is also a uniform exponential high-frequency tail, without an assumed critical spectral density. For \(x\ge L\ge1\), the same asymptotics and continuity imply

\[
q_\alpha(x)\phi_\alpha(x)^2
\le C e^{-L/2}\phi_\alpha(x/2)^2.
\tag{L43}
\]

The exact source profile satisfies \(w_{a,z,r/2}\le2^s w_{a,z,r}\) pointwise. Nonnegative G therefore gives
\(\overline V_a(r/2)\le2^{2s}\overline V_a(r)\). Inserting L43 into L41 and using L40 at radius \(r/2\), with its scalar factor retained, gives

\[
\boxed{
\mathcal P_{V,a}^{\mathrm{freq}\{x>L\}}(r)
\le C e^{-L/2}\overline V_a(r).
}
\tag{L44}
\]

The reciprocal copies have not been discarded in this argument. Low-frequency mass can still concentrate near zero after normalization; neither L42 nor L44 pays a lower bound for \(\mathcal P_V/\overline V\). The bounds identify the frequencies which can carry its order-one part, rather than assuming where the critical spectral mass lies.

## 7. Conditional covariance remainders inside every spatial direction

This section adopts the complete relative-operator identity proved in magnetic-inverse-02, rather than rederiving it. On the zero-field linear-spin Hilbert space, for each actual positive base source b and field strength t, it reads

\[
\mathsf C_{b,t}^{-1}=I+\mathsf D_{b,t}+\mathsf R_{b,t},
\qquad \mathsf D_{b,t},\mathsf R_{b,t}\succeq0.
\tag{L45}
\]

Here \(\mathsf C_{b,t}\) represents the tilted covariance relative to the original covariance inner product. The operator \(\mathsf R\) is the integral of actual opposite-pin conditional covariance differences with the original covariance transport retained. Put

\[
\mathsf A_{b,t}=(I+\mathsf R_{b,t})^{-1},\qquad
\zeta(b)=\sup_i(E_0[X_b\sigma_i])^2.
\]

The proved estimate, valid also for the unnormalized source, is

\[
0\preceq\mathsf A_{b,t}-\mathsf C_{b,t}\preceq I,
\qquad
\|\mathsf A_{b,t}-\mathsf C_{b,t}\|
\le-\log(1-t^2\zeta(b))\quad(t^2\zeta(b)<1).
\tag{L46}
\]

In particular the difference is bounded by \(2t^2\zeta(b)\) below
\(T_b=(2\zeta(b))^{-1/2}\), and by 1 above that threshold. Integrating the **Hessian** Mellin weight, rather than the scalar pressure weight, gives for every signed source \(Z_\delta\)

\[
\begin{aligned}
0\le\mathcal E_p(b)[\delta,\delta]
&:=\frac1{c_p}\int_0^\infty t^{1-p}
\langle Z_\delta,
(\mathsf A_{b,t}-\mathsf C_{b,t})Z_\delta\rangle_0dt\\
&\le B_p^{H}\zeta(b)^\beta\operatorname{Var}_0Z_\delta,
\end{aligned}
\]

\[
\beta=\frac{p-2}{2},\qquad
B_p^{H}=\frac{2^\beta}{c_p}
\left(\frac1{4-p}+\frac1{p-2}\right).
\tag{L47}
\]

Indeed the two integrals are
\(2\zeta\int_0^{T_b}t^{3-p}dt\) and
\(\int_{T_b}^\infty t^{1-p}dt\). Both have the common factor
\(2^\beta\zeta^\beta\). No uniform-in-mesh inverse bound is required at the large strengths in this calculation; the order bound by I in L46 suffices.

The remaining positive Hessian integrand is

\[
\mathcal H_p^{\mathrm{cond}}(b)[\delta,\delta]
=\frac1{c_p}\int_0^\infty t^{1-p}
\langle Z_\delta,[I-\mathsf A_{b,t}]Z_\delta\rangle_0dt\ge0.
\tag{L48}
\]

It is finite because it is bounded by L26. We do not assert that L48 by itself is the Hessian of an independently defined source functional. Only its displayed positive form is used. Equations L26 and L45--L48 give the exact equality

\[
D^2F_p(b)[\delta,\delta]
=\mathcal H_p^{\mathrm{cond}}(b)[\delta,\delta]
 +\mathcal E_p(b)[\delta,\delta].
\tag{L49}
\]

Let \(\zeta_*:=\sup_{z,i}(E_0[X_z\sigma_i])^2\). The interpolation in L27 has nonnegative coefficients and its influence is the same convex interpolation of endpoint influences, so \(\zeta(b_{z,y,u})\le\zeta_*\), uniformly even for arbitrarily distant y. Define

\[
\mathcal P_{p,a}^{\mathrm{cond},A}
=\frac12\int_A n_{\alpha,r}(y)dy\int_0^1
\left\langle\mathcal H_p^{\mathrm{cond}}(b_{z,y,u})
[\delta_{z,y},\delta_{z,y}]\right\rangle_zdu.
\tag{L50}
\]

Tonelli, L31, and L47 now yield the precise local version of L4:

\[
\boxed{
0\le\mathcal P_{F_p,a}^{A}-\mathcal P_{p,a}^{\mathrm{cond},A}
\le\frac{B_p^{H}}2\zeta_*^\beta\mathcal P_{V,a}^{A}.
}
\tag{L51}
\]

The base source in \(\mathsf R\) is always \(b_{z,y,u}\), not silently the endpoint \(w_z\). All center shifts, signed directions, and the complete range of positive strengths remain present.

### The original Poisson scale pays the explicit part

Symmetry-04, Section 9, proves for every fractional center and \(R=r/a\ge1\)

\[
\sup_i(E_0[X_z\sigma_i])^2\le C R^{2\Delta-2},\qquad
\sup_i(E_0[X_z\sigma_i])^2\le C R^{-1}V(w_z).
\tag{L52}
\]

These use the actual critical Gaussian infrared susceptibility estimate, the positive Gaussian mixture for the Poisson profile, and the lower bound for its actual variance. No pointwise critical power law is needed. Centers within one mesh cell give pointwise-comparable source vectors with constants independent of R; positivity of G consequently gives
\(\sup_zV(w_z)\le C\overline V_a(r)\). Thus L52 proves L5, and L51 gives both forms

\[
\boxed{
0\le\mathcal P_{F_p,a}^{A}-\mathcal P_{p,a}^{\mathrm{cond},A}
\le C_p(a/r)^{(1-\Delta)(p-2)}\mathcal P_{V,a}^{A},
}
\tag{L53}
\]

\[
\boxed{
0\le\mathcal P_{F_p,a}^{A}-\mathcal P_{p,a}^{\mathrm{cond},A}
\le C_p(a/r)^{(p-2)/2}
\overline V_a(r)^{p/2-1}\mathcal P_{V,a}^{A}.
}
\tag{L54}
\]

The first is at the original fixed amplitude. The second is invariant under a common amplitude change of all the endpoint sources when both sides are scaled by degree p. Their domains include every symmetric annulus in L37.

For a simple total-budget corollary, the source derivative satisfies
\(r\partial_rw_z\ge-s w_z\) coordinatewise. Since the derivative of V is nonnegative,

\[
0\le\mathcal P_{V,a}(r)
\le2(\Delta+s)\overline V_a(r)=6\overline V_a(r).
\tag{L55}
\]

Consequently the error in the entire production is at most
\(C_p(a/r)^{(p-2)/2}\overline V_a(r)^{p/2}\). This does not establish its smallness **relative to** \(\mathcal P_{F_p}\) or \(F_p\) when those quantities collapse. It identifies exactly what is paid without such a floor.

## 8. A coordinatewise gradient bound retaining the covariance profile

There is a short auxiliary improvement over an arbitrary signed Hilbert-norm derivative bound. For any nonnegative summable source w in the original law, write

\[
X=X_w,\quad V=E_0X^2,\quad g_i=E_0[X\sigma_i],
\quad m(t)=E_{tX}X,\quad c_i(t)=\operatorname{Cov}_{tX}(\sigma_i,X).
\tag{L56}
\]

The exact cumulant differentiation gives

\[
c_i'(t)+2m(t)c_i(t)
=\operatorname{Cov}_{tX}(\sigma_i,X^2)\ge0.
\tag{L57}
\]

For the sign, expand \(X^2\) with nonnegative coefficients and apply GKS to \(\sigma_i\) and each spin product \(\sigma_j\sigma_k\) in the actual nonnegative field. Repeated indices cause no problem. Finite free boxes and summable-source truncation pass the same inequality to the prescribed infinite free state.

Multiplying L57 by \(M_w(t)^2\), where \((\log M_w)'=m\), proves

\[
\boxed{
c_i(t)\ge M_w(t)^{-2}g_i\ge e^{-Vt^2}g_i.
}
\tag{L58}
\]

The last step uses the already paid positive-source sub-Gaussian bound. The inherited entrywise comparison also gives \(c_i(t)\le g_i\). Since
\(t g_i-E_{tX}\sigma_i=\int_0^t(g_i-c_i(u))du\),
the derivative formula from symmetry-04 and Tonelli imply

\[
\begin{aligned}
0\le DF_p(w)[e_i]
&\le\frac{g_i}{c_p}\int_0^\infty t^{-p}
\int_0^t(1-e^{-Vu^2})du\,dt\\
&=\frac{g_i}{(p-1)c_p}
\int_0^\infty u^{1-p}(1-e^{-Vu^2})du.
\end{aligned}
\]

The gamma integral already evaluated in normalization-04 therefore gives

\[
\boxed{
0\le DF_p(w)[e_i]
\le\frac{A_p}{p-1}V^{p/2-1}g_i,
\qquad A_p=\frac{p}{2\Gamma(p/2)}.
}
\tag{L59}
\]

For any other positive source f this retains its spatial covariance overlap:

\[
0\le DF_p(w)[f]
\le\frac{A_p}{p-1}V(w)^{p/2-1}
\operatorname{Cov}_0(X_w,X_f).
\tag{L60}
\]

In particular the cross terms in the expansion of L28 can be bounded by actual translated-source covariances. This supplies a concrete spatial comparison, but replacing that overlap by a uniform macroscopic decay would require further critical information.

For the Mellin root probability \(\nu_{p,w}(i)=w_iDF_p(w)[e_i]/(pF_p(w))\), L59 states

\[
\boxed{
\nu_{p,w}(i)\le
\frac{A_p}{p(p-1)}\frac{V(w)^{p/2}}{F_p(w)}
\frac{w_i g_i}{V(w)}.
}
\tag{L61}
\]

The final factor is the actual variance-root probability. Its Poisson spatial profile and maximal-site estimate are already controlled by symmetry-04. Equation L61 leaves the defect-to-variance ratio explicit. It must not be described as a uniform density bound for the normalized nonlinear root measure when that ratio diverges.

## 9. What the new representation does and does not close

The previous positive dilation statement now has a completely specified spatial generator. The estimates L3 and L37 show that its order-one contribution in units of \(F_p\), \(\mathcal K\), or V must come from translations at finite multiples of the source radius. This removes a possible explanation in which positive production at all meshes is carried only by ever smaller lattice jumps or by an ever more remote tail. The local-DLR argument also proves strict finite-mesh production for \(F_p\) and V.

Those two facts do not yield a uniform positive amount of production. A sequence of the finite measures in Section 5 can converge to the zero measure while obeying every spatial tail bound. Equivalently, all annular signed covariance-loss energies may become small. The source-comparison and variance bounds do not preclude that event. No new angle or quadrupole sign is obtained by replacing this missing lower response with positivity alone.

The conditional decomposition L50--L54 locates the remaining signed spatial response in an explicit original-law collective resolvent. It gives a precise way to combine spatial translations with conditional-pin estimates. The pin field, however, changes along each source segment. A lower estimate must control those actual fields and the signed translated differences together; an endpoint-only scalar remainder floor would not by itself suffice.

The variance spectral formula shows the same limit of the approach. Its multiplier has a known fractional order at small frequencies and an order-one symbol at large frequencies, and the high-frequency budget is exponentially controlled. The critical spectral mass can still move toward zero relative to the source scale unless additional information prevents it. No new fixed pure-power exponent, amplitude, full-real-mesh convergence, non-Gaussian floor, or complete Möbius identity follows from these estimates.

The parallel session-2 candidate-exponent restriction is not an input to this manuscript and is not counted as a conclusion here. The entire calculation works on the original candidate interval in L1.

### Sources and inherited inputs

* [symmetry-04.md](symmetry-04.md), Sections 2--4: the deterministic Poisson transform, exact positive radius mixing, and original center-average construction; Sections 6--7: the all-strength center alias; Sections 8--9: exact covariance spectral formula and critical Poisson single-spin influence estimates. The explicit Lévy density, compensated generator, spatial budgets, and their conditional-Hessian insertion are developed in the present note.
* [normalization-03.md](normalization-03.md) and [normalization-04.md](normalization-04.md): the existing \(2<p<4\) pressure-deficit functional, its signed Hessian and upper covariance comparison, summable-source passages, and the gamma integral used in L59. The elementary coordinatewise GKS argument L57--L59 is supplied in full here.
* [magnetic-localization-03.md](magnetic-localization-03.md), from the same batch: normalized Poisson source-mark Harnack, density, and tail bounds which do not need a defect floor. Those marks are distinct from the jump-length variable in L29--L37. The weaker covariance-profile comparison L61 retains its own displayed ratio and is not substituted for that normalized localization theorem.
* [magnetic-inverse-02.md](magnetic-inverse-02.md), read in full for this continuation, especially C20--C33 and C37f--g: the original conditional remainder, relative-operator identity, and all-signed diagonal error bound. Its scalar Mellin budget is not counted again; L47--L54 insert that operator result into every spatial Hessian direction.
* [Frozen Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), Sections 2--3 and 7, blob `0737ca3d32e3fbb2078b86e61830b2560bdb92c7`: the full signed field-envelope theorem, fixed-pair fourth forms, and fourth-root convexity, all prior inputs whose complete original source was read in the earlier provenance continuation. No navigation label is used as a proof.
* [Frozen Phase 1 unit 3.3.3, pinned-root-source-flux-and-whole-defect-boundary.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/pinned-root-source-flux-and-whole-defect-boundary.md), Section 2, blob `a5688d03ef921ff7eda9e95cd98717e75394dd36`: the Gaussian critical infrared susceptibility input, already read in full and carried into the Poisson estimate in symmetry-04.
* NIST DLMF [10.5](https://dlmf.nist.gov/10.5), [10.7](https://dlmf.nist.gov/10.7), [10.17](https://dlmf.nist.gov/10.17), [10.27](https://dlmf.nist.gov/10.27), [10.30](https://dlmf.nist.gov/10.30), and [10.40](https://dlmf.nist.gov/10.40): the specific connection, Wronskian, and asymptotic formulas cited beside their uses. The positive measure, contour argument, and actual-model applications are written out above.

No numerical computation is used as evidence for any displayed assertion.
