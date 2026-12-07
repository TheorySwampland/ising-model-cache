# Positive local energy and a momentum bound on the two-source wall

Take any actual magnetic moment tangent and a fixed coordinate wall at time zero. Put one smooth magnetic probe on each side at strictly positive distance. The noncontact covariance is $K=\int G_m\,\eta(dm)$; a possible $c\delta$ is invisible across this wall. The spatial normalizations and the canonical two-source tensor agree with [the two-ball flux and time-slab construction](two-ball-flux.md). The extra statements here concern positivity and a speed bound on **every measurable wall patch**, and an explicit finite-rank implementation by two native magnetic preparations. The latter directly uses two original covariances. Its full-row vacuum projection differs from the cited single-copy weak spin insertion.

## Energy and momentum on a patch

Identify the past one-field preparation by reflection, write $p\in\mathbb R^2$, $\omega=(m^2+|p|^2)^{1/2}$, and use spatial Plancherel measure $d^2p/(2\pi)^2$. The one-field inner product has additional weight $d\eta(m)/(2\omega)$. The wavefunction of a positive-time source $f$ is $u_m(p)=\int_0^\infty e^{-t\omega}\widehat f(t,p)\,dt$. On this space $H$ multiplies by $\omega$, and $P_i$ by $p_i$. Define functions of wall position $w$ by their spatial Fourier transforms,
$$
        \widehat a_{m,u}=\frac{u_m}{2\omega},\quad
        \widehat A_{m,u}=\frac{u_m}{2},\quad
        V_u=(A_{m,u},\partial_1 a_{m,u},\partial_2 a_{m,u},m a_{m,u}).
$$
For ordinary buffered probes, $a_{m,u}$ is the cross covariance propagated to the wall at fixed mass. The inward normal derivative gives $A_{m,u}$. For general finite-energy $u$ the four displayed components of $V_u$ are defined directly by their Fourier multipliers, even if $a_{m,u}$ alone has an infrared issue. The point $p=0,m=0$ has zero spatial measure.

For a Borel patch $D$ define sesquilinear forms, with all integrals over $D\times[0,\infty)$ in $d^2w\,d\eta(m)$,
$$
 \begin{split}
  E(D;u,v)&=\int_D\overline{V_u}\cdot V_v,\\
  J_i(D;u,v)&=i\int_D
       \big[\overline{\partial_i a_{m,u}}\,A_{m,v}
                   -\overline{A_{m,u}}\,\partial_i a_{m,v}\big].
 \end{split}                                                        \tag{1}
$$
Here $E=-T_{00}$ and $J_i=iT_{0i}$ in the reflected Euclidean bilinear convention, with the future-source translation convention fixed by the plane integrals below. For example $\int|V_u|^2=\int(|u_m|^2/4)(1+(|p|^2+m^2)/\omega^2)\,d^2p\,d\eta/(2\pi)^2$. Plancherel and polarization give
$$
 E(\mathbb R^2;u,v)=\langle H^{1/2}u,H^{1/2}v\rangle,\qquad
 J_i(\mathbb R^2;u,v)=\langle u,P_i v\rangle
$$
in the energy form sense. Thus $V$ is an isometry on the energy norm, and (1) gives countably additive patch measures. In particular for every reflected pair from one state,
$$
                  E(D;u,u)\ge0,\qquad
                |\mathbf J(D;u,u)|\le E(D;u,u).                   \tag{2}
$$
Pointwise the momentum density is $2\,\mathrm{Im}(\bar A\nabla a)$ after the mass integration and $2|A|\,|\nabla a|\le |A|^2+|\nabla a|^2$. For different sources and every real spatial unit direction $b$, the Hermitian matrix implementing $b\cdot\mathbf J$ between $V_u,V_v$ couples the first component only to the derivative along $b$ and has norm one. Hence $|b\cdot\mathbf J(D;u,v)|\le E(D;u,u)^{1/2}E(D;v,v)^{1/2}$. These inequalities retain the unit coefficient of the true normal and tangential generators and require no estimate on the connected four-point function.

For a nonzero strictly buffered one-field state and an open nonempty $D$, its energy there is strictly positive. Indeed zero would imply $A_{m,u}=0$ almost everywhere on $D$ for $\eta$-almost every $m$. At each such mass the positive time buffer gives analyticity in $w$ by Fourier exponential damping, so $A_{m,u}$ vanishes everywhere and $u=0$. The same argument on an open subset of the complement gives $E(D;u,u)<E(\mathbb R^2;u,u)$. These assertions exclude a point-attributed whole-plane energy for this particular positive assignment.

## Two local magnetic preparations at each wall point

Partition a bounded interval of the mass variable into cells $I$ of positive $\eta$ mass. On each of the four components project in the mass variable onto the normalized indicators $h_I=1_I/\sqrt{\eta(I)}$. Discard the higher tail. Equivalently the four cell amplitudes are $\int h_I A\,d\eta,\ \int h_I\partial_1 a\,d\eta,\ \int h_I\partial_2 a\,d\eta,\ \int m h_I a\,d\eta$. With expanding truncations and nested finer partitions the step-function projections converge strongly to the identity in $L^2(d^2w\,d\eta)$, by density of simple products. Thus the quadratic and polarized densities in (1) converge in global $L^1(d^2w)$ for all finite-energy states: apply Schwarz to each product with one component replaced by its $L^2$ error. This is total-variation convergence of the **continuum cell measures**, including the relative distribution between different patches. All finite projections already obey the patch inequalities with their own subsequently summed energies.

At any fixed finite stage the amplitudes on compact wall windows are approximated with original magnetic observables. Use compact unit mollifiers centered a distance $2\ell$ on the preparing side of the wall and supported in radius $\ell$. Approximate $h_I$ and $m h_I$ by real polynomials in $m^2$ in $L^2(e^{-b m}d\eta)$ with $b>0$ smaller than the external buffers. This density follows by the exponential-moment Fourier uniqueness of the even extension, as in [the spectral construction](spectral-face.md). Apply the corresponding $P(\Delta)$ to each translated mollifier, using the inward time derivative for $A$ and the two tangential derivatives for the spatial entries. Against a magnetic probe on the opposite side, these are ordinary original two-point measurements. First take the magnetic limit at fixed finite polynomials and mollifiers. The separated massive Green function converts $\Delta$ to $m^2$; the reserved time buffer controls all fixed derivatives and gives uniform convergence on a compact wall window as the polynomials are chosen accurately and $\ell$ is decreased. Use opposite reflected templates for the other external source. At a fixed stage the same center-translated templates work for all wall patches and for any compact bounded family of smooth, buffered magnetic probes with a common gap. One may exhaust fixed source boxes and gap bounds and then choose a common slow stage along the original magnetic subsequence.

More explicitly, each positive-side template gives a native row vector $y^a_{I,\alpha}(w)$ by conditioning its magnetic smear on the full cut row; or equivalently one may use the Perron row Hilbert vector. The stage energy density is the positive finite-rank row operator $\sum_{I,\alpha}|y^a_{I,\alpha}(w)\rangle\langle y^a_{I,\alpha}(w)|$. Combine the normal and tangential template vectors with the same Hermitian matrix as in (1) for momentum. Between two opposite magnetic sources its matrix element is exactly the indicated product of **two native covariance measurements**. It has the sign bound (2) even before taking the limits. The bulk support of each preparing template shrinks to the given wall point and the construction uses no spatial Gram inverse. For implementing the continuum global charge, first take the native limit on a fixed compact wall patch, then exhaust the plane, as in the time-slab result. No uniform finite-lattice infinite-plane tail is used.

The rank-one operator inserts a projection onto the full row vacuum between its two preparation factors. The conditional row vectors themselves can depend on the whole row. These statements about compact preparation supports, positivity and local flux fractions do not turn the finite-rank formula into an ordinary local spin multiplication. On the selected Euclidean tangent, [the time-slab span argument](two-ball-flux.md) gives a different single-copy weak realization of the same canonical kernel for all strictly time-crossed magnetic pairs. Positivity for the explicit row forms above does not imply positivity of those weak spin approximants on arbitrary multi-field states or fix a coincident-source stress insertion.
