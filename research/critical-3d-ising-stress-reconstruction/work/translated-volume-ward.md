# Three translated volume forms determine the single-insertion Ward identity

Use the original critical free state, its [single-window tangent and moments](../input/foundation.md), and the compact-velocity convention of [the weighted-volume construction](weighted-volume-ward.md). Write \(G_F(v)\) for the unit Ward reading on an unchanged magnetic word \(F\), including the original contacts. Let \(T\) be any one local symmetric candidate whose one-insertion mixed distributions exist on smooth compact tests at the required magnetic orders. Set
\[
 r_F(v)=T_F(e(v))-G_F(v),\qquad
 \Omega=\rho(x)\,dx_1\wedge dx_2\wedge dx_3,\qquad
 \rho=e^{-x^T A x}
\]
with \(A\) positive diagonal with distinct entries. The smooth compact velocities preserving a density \(\rho'\) form \(V_{\rho'}=\{v:d(\iota_v\rho' dx)=0\}\). For arbitrary smooth compact \(v\) there is a linear differential splitting, not increasing its support,
\[
 v=v_0+v_1+v_2,\qquad
 v_0\in V_\rho,\quad v_1\in V_{e^{x_1}\rho},\quad v_2\in V_{e^{x_2}\rho}.       \tag{1}
\]
Thus **the same translation-covariant tensor exact on \(V_\rho\) for every ordinary magnetic word is exact for every compact smooth velocity**. In fact invariance of its mixed readings under just the two simultaneous translations \(a_j=\frac12 A^{-1}e_j\), \(j=1,2\), suffices. A microscopic template invariant under lattice translations with a joint distributional limit has this covariance by approximating each fixed physical shift by lattice translations, provided the joint tests converge in their test topology.

The [known bounded-range tensor](weighted-volume-ward.md) implements the starting algebra but its coefficients depend on the physical origin. Equation (1) specifies the common-candidate requirement. Three separately constructed representatives would give three different readings on the terms of (1).

## A local splitting of a compact displacement

Put \(h_j=e^{-x_j}\) and \(\Omega_j=h_j^{-1}\Omega\). The one-forms \(dh_1,dh_2,dx_3\) are a global coframe. Algebraically write
\[
 \beta=\iota_v\Omega=dh_1\wedge\alpha_1+dh_2\wedge\alpha_2 .
\]
For example assign the first two terms of the ordered coframe expansion \(dh_1\wedge dh_2, dh_1\wedge dx_3, dh_2\wedge dx_3\) to \(\alpha_1\) and the last to \(\alpha_2\). The \(\alpha_j\) are pointwise linear in \(v\) with smooth coefficients. Define \(\iota_{v_j}\Omega_j=-d\alpha_j\). These fields preserve their stated densities, and
\[
 d\iota_{v_j}\Omega=-dh_j\wedge d\alpha_j .
\]
Summing gives precisely \(d\beta\); hence \(v_0=v-v_1-v_2\) preserves \(\Omega\). All terms use at most first derivatives of \(v\), with no enlargement even of a disconnected support. Since \(\rho(x-a_j)\) is a constant times \(e^{x_j}\rho(x)\), covariance transports the same Ward identity to the other two spaces, proving the criterion. The pinned Ward functional itself is translation covariant on the given tangent. The comparison uses the co-translated magnetic words, so it also applies at every fixed order and for joint tests by continuity. Equivalently one can require covariance only on the previously calibrated strains and their co-translated magnetic words.

## One translation leaves a single plane measurement

For one displacement the exact defect space is smaller than an arbitrary three-variable pressure. With \(t=x_1\), \(u=(x_2,x_3)\), put
\[
                 \Pi(v)(t)=\int_{\mathbb R^2}\rho(t,u)v_1(t,u)\,du .
\]
Then \(V_\rho+V_{e^t\rho}=\ker\Pi\). Both summands are in the kernel, since their density-weighted plane flux is constant in \(t\) and vanishes outside the compact support. Conversely let \(\Pi(v)=0\), \(b=\operatorname{div}(\rho v)/\rho\). To split off \(w\in V_{e^t\rho}\) with \(\operatorname{div}(\rho w)/\rho=b\), prescribe \(w_1=-b\). The required transverse divergence for the two remaining components of \(e^t\rho w\) is \(g=\partial_t(e^t\rho b)\). Its integral in \(u\) vanishes at each \(t\), since \(\int\rho b\,du=\partial_t\Pi(v)\). A compact smooth transverse primitive is explicit. Take \(\eta\in C_c^\infty(\mathbb R)\) of integral one and \(\bar g(t,z)=\int g(t,y,z)dy\). Use the transverse vector
\[
 \left(\int_{-\infty}^{y}[g(t,s,z)-\eta(s)\bar g(t,z)]ds,\quad
                     \eta(y)\int_{-\infty}^{z}\bar g(t,s)ds\right).
\]
Dividing by \(e^t\rho\) gives the requested components, then \(v-w\in V_\rho\). The formula also shows continuity on fixed support boxes. The same kernel contains the algebras from every integral multiple of the one shift.

The map \(\Pi\) has a continuous right inverse on each test compact: send \(b(t)\) to \(e_1 b(t)\gamma(u)/\rho(t,u)\) with a fixed compact smooth \(\gamma\) of unit integral. Thus a candidate already exact on those two algebras has residual of the unique form \(r_F(v)=\lambda_F(\Pi v)\), where \(\lambda_F\) is an ordinary one-dimensional distribution. In particular the remaining one-insertion test for arbitrary magnetic words can use ordinary exhausted cylinders in a **single fixed normal**. Let \(\chi\) be smooth compact and one near zero, and test \(v_L=\psi(t)\chi(u/L)e_1\), \(\psi\in C_c^\infty\). Then \(\Pi v_L\to \psi(t)\int\rho(t,u)du\) in \(C_c^\infty\) and this multiplier is smooth and strictly positive. The target equals
\[
          \lim_{L\to\infty}G_F(v_L)
          =\int \psi'(t)Q_F(t)\,dt,\qquad
          Q_F(t)=\int_{x_1>t} (G_F)_1(x)\,dx .
\]
The last charge is measured with the sign of the corresponding original complete-row generator in the [crossing-plane construction](dipole-plane-charge.md). The equality uses compact support of the pinned force and integration by parts. The candidate must reproduce this reading with its own **entire cylinder strain**, including the transverse derivatives of the cutoff. This condition for all \(\psi\) is equivalent to \(\lambda_F=0\). No assumption about separate vanishing of a lateral flux is needed.

The translation requirement can fail on the original magnetic data. With nonzero regular covariance place two positive bumps in disjoint small balls separated along \(e_3\). Take \(v=\xi(x)e_3\), with \(\xi\) equal to one near the first and zero near the second. It has \(\Pi v=0\), while its true relative force has strict sign by the decreasing radial Yukawa covariance. Every pure differential site-force tensor of the weighted-volume proof reads zero here because the strain misses both sources. The splitting above explicitly makes \(v=v_0+w\). Its \(v_0\) reading is already correct; its \(w\) reading must therefore fail for that same tensor, although \(w\) belongs to the algebra translated in the orthogonal \(e_1\) direction. This realizes the missing single-shift comparison on two genuine compact magnetic sources.
