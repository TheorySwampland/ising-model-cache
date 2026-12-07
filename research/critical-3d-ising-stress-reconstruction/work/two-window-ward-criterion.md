# Two-window criteria for native Gaussian Ward limits

Keep the exact nonnegative reference window \(\psi\), variance \(V(a)\), and the compact dilation-invariant family \(\mathcal K\) of original magnetic tangents in the [foundation](../input/foundation.md). The single measurable number
\[
              q=\limsup_{a\downarrow0}\frac{V(a/2)}{32V(a)}
\]
has the following alternatives. If \(q=1\), the original model has an actual window-normalized Gaussian Coulomb subsequence. It carries the [native local stress with all smooth one-insertion translation Ward contacts](native-contact-stress.md). Every subsequence realizing this upper endpoint converges to the same magnetic law. If \(q<1\), **every** original magnetic tangent satisfies the [time-interval slab theorem](volume-pulse-slab.md), with a common strictly positive infrared power gain. At the other endpoint, a limiting doubling ratio of 8 selects the Gaussian white law and its native Ward insertion. If neither endpoint occurs, all tangents are contact-free and have uniform power estimates at both ends of the scale range. No choice of branch or full-sequence stress convergence is assumed.

For \(\mu\in\mathcal K\) put \(w_\mu(R)=R^{-5}\mathbb E_\mu X(\psi_R)^2\), \(\psi_R(x)=\psi(x/R)\), and \(b(z)=\int\psi(u)\psi(u+z)du\). Write \(F_\mu(r)=\int e^{-mr}d\eta_\mu(m)\) for the regular covariance numerator. Direct scaling gives
\[
  w_\mu(R)=c_\mu R^{-2}\|\psi\|_2^2+
       \int\frac{b(z)}{4\pi |z|} F_\mu(R|z|)\,dz,\qquad w_\mu(1)=1 .
\]
Both terms decrease weakly with \(R\). The contact contribution decreases strictly if \(c_\mu>0\); the second decreases strictly if the mass measure gives any weight to positive masses, since \(b\) is positive near zero. Thus \(w_\mu(2)=1\) exactly for a pure Coulomb covariance, with a strictly positive amplitude uniquely fixed by \(\psi\). By original compactness and moment convergence, \(q=\max_{\mu\in\mathcal K}w_\mu(2)\in(0,1]\). Indeed before the limit the numerator of the corresponding two-window reading is exactly \(V(a/2)/V(a)\). At equality the [single-mass rigidity theorem](finite-spectrum-rigidity.md) identifies the whole magnetic law, including coincident tests. Compactness then makes this the unique accumulation law of any sequence of meshes approaching the endpoint. The native Gaussian construction applies on this very magnetic subsequence. Its mixed Ward identity concerns one stress with arbitrary products of unchanged magnetic fields.

If \(q<1\), put \(\epsilon=-\log_2 q\). The exact normalization flow gives
\[
    w_\mu(2R)=w_\mu(R)\,w_{\mathcal R_R\mu}(2)\le q\,w_\mu(R)
\]
at every radius. Iterating and using monotonicity yields \(w_\mu(R)\le q^{-1}R^{-\epsilon}\) for \(R\ge1\), uniformly on \(\mathcal K\). On a fixed annulus strictly inside the unit ball with \(b>0\), the covariance integrand bounds a fixed positive multiple of \(F_\mu(R)\) after integration. Consequently \(K_\mu(R)\le C_\psi R^{-1-\epsilon}\) for \(R\ge1\). This proves the required integrable line tail simultaneously on all the tangents, including those with white contact. At the lattice level, for every \(q'>q\) with \(q'<1\), \(V(a/2)\le32q'V(a)\) for all sufficiently small real meshes by the very definition of the limsup.

One consequence is that finding even one tangent with divergent \(\int_1^\infty K_\mu(r)dr\) already forces existence of a Gaussian Coulomb Ward subsequence of the original model. In fact it lies in the forward dilation orbit closure of that very tangent: this closure is compact, forward invariant and normalized. If its maximum of \(w(2)\) were below one, the same iteration would give an integrable tail for the starting law. Any orbit point with a pure Coulomb covariance is Gaussian by the same rigidity theorem. The inference is to an actual tangent and does not identify the initial law in general.

## Size of the covariance error at a single window

There is a linear stability estimate on each individual tangent. Put
\[
 L(m)=\iint\psi(x)G_m(x-y)\psi(y)\,dx\,dy,\qquad
 \delta=1-w_\mu(2).
\]
Then
\[
 \delta=\tfrac34 c\|\psi\|_2^2+\int[L(m)-L(2m)]\,d\eta(m).
\]
The bracket is comparable to \(L(m)\min(m,1)\) uniformly for \(m\ge0\). At zero, \(-L'(0)=(\int\psi)^2/(4\pi)>0\). At infinity, \(m^2G_m\) is an approximate identity of integral one, so \(m^2 L(m)\to\|\psi\|_2^2\). Between the endpoints use continuity and strict decrease. Thus the deficit bounds both the white coefficient and the window-weighted positive mass away from the origin.

Write \(B_m(f,g)=\langle f,G_m*g\rangle\) for real Schwartz tests, \(N(f)=\|f\|_1+\|f\|_2\). One obtains
\[
 \left|\mathbb E_\mu X(f)X(g)-\frac{B_0(f,g)}{L(0)}\right|
                    \le C_\psi\,\delta\, N(f)N(g).
\]
Indeed \(|B_0(f,g)|\le C N(f)N(g)\) by splitting the Coulomb kernel at distance one. For \(m\le1\), \(|G_m-G_0|\le m/(4\pi)\); for \(m\ge1\), \(\|G_m\|_1=m^{-2}\). These estimates bound
\(B_m(f,g)-L(m)B_0(f,g)/L(0)\) by \(C_\psi N(f)N(g)L(m)\min(m,1)\).
Integrate it and add the white contribution, using the exact identity \(c\|\psi\|_2^2+\int L\,d\eta=1\). In particular a fixed covariance reading separated from the normalized Coulomb value forces a strictly positive dyadic deficit with an explicit linear dependence. For higher magnetic moments the compactness and rigidity argument above supplies convergence at the endpoint; the displayed rate pertains to covariance.

## The white endpoint and the branch left for the stress proof

Let \(p=\liminf_{a\downarrow0}V(a/2)/(8V(a))\) and let \(u_\mu(R)=R^{-3}\mathbb E_\mu X(\psi_R)^2\). Then
\[
 u_\mu(R)=c\|\psi\|_2^2+\int b(z/R)K_\mu(|z|)dz,\qquad u_\mu(1)=1 .
\]
The autocorrelation \(b\) is radial and nonincreasing, by layer cake and the intersection volumes of balls. The difference \(b(z/2)-b(z)\) is positive on an open annulus since \(b\) is continuous, compactly supported and positive near zero. Whenever the regular covariance is nonzero it is strictly positive at every nonzero radius. Thus \(u_\mu(2)\ge1\) with equality exactly for pure white covariance. As before \(p=\min_{\mathcal K}u_\mu(2)\); at equality the [independent Gaussian white splitting](../input/foundation.md) identifies the entire law. Every sequence with doubling ratio tending to 8 converges to the same normalized white Gaussian magnetic law and carries the one-insertion Gaussian Ward construction. In addition, if an individual tangent has \(c>0\), then its normalized dilations as \(R\downarrow0\) converge to that pure white law. For compact profiles the regular covariance divided by the white scaling factor is bounded by a constant times \(\int_{|z|\le CR}K_\mu(|z|)dz=o(1)\). Normalization, compactness and the same splitting identify all cluster points. Thus a positive [crossing-plane vertex measurement](transverse-gap-contact.md#reading-the-white-coefficient-at-a-vertex) on any tangent suffices to select a Gaussian Ward subsequence in the original model.

If \(p>1\), then \(u_\mu(2R)\ge p\,u_\mu(R)\) at every radius by the exact normalization flow. Iteration toward zero and monotonicity give \(u_\mu(r)\le C r^{\log_2p}\) for \(0<r\le1\), uniformly over the whole family. In particular all white coefficients vanish and
\[
 \int_{|z|\le r}K_\mu(|z|)dz\le C_\psi r^{\log_2p}
\]
by the positive lower bound of \(b\) on a small fixed ball and rescaling the argument of \(u\). For \(r\) in a fixed compact interval bounded away from zero the same bound after enlargement of the constant follows by normalization and monotonicity of \(K\). Combined with \(q<1\), this proves uniform ultraviolet nonconcentration and an infrared line-integrable bound on every tangent in the branch in which both Gaussian endpoint criteria fail. It does not derive the general magnetic contact for a local stress from those two estimates.

There is also a linear covariance estimate at the white endpoint. With the preceding notation,
\[
 u_\mu(2)-1=\int [4L(2m)-L(m)]d\eta(m).
\]
In Fourier variables the bracket has integrand \(3|k|^2|\widehat\psi(k)|^2/[(|k|^2+4m^2)(|k|^2+m^2)]\), with the Plancherel measure. It is comparable to \(L(m)/(1+m^2)\). At zero this follows from continuity and \(L(0)>0\), at large mass from dominated convergence after multiplication by \(m^4\), with limit \(3\|\nabla\psi\|_2^2/4>0\). Write \(N_1(f)=N(f)+\|\nabla f\|_2\). Then
\[
 \left|\mathbb E_\mu X(f)X(g)-\frac{\langle f,g\rangle}{\|\psi\|_2^2}\right|
     \le C_\psi (u_\mu(2)-1)N_1(f)N_1(g).
\]
For large mass use the Fourier multiplier to bound \(|B_m(f,g)-m^{-2}\langle f,g\rangle|\le m^{-4}\|\nabla f\|_2\|\nabla g\|_2\), also with both tests equal to \(\psi\). For bounded mass use the uniform Coulomb bound above. These control the normalized difference \(B_m(f,g)-L(m)\langle f,g\rangle/\|\psi\|_2^2\) by the bracket times the displayed seminorms. Integrating and adding the exact white contribution proves the estimate.
