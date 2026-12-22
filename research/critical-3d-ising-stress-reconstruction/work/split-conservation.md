# A common split for normal motion and shear

The two transfer velocities in [the calibrated face construction](calibrated-shear.md) permit a test of an entire point-split tensor, with the *same* two marked positions for every component. Its divergence measures the source-free defect in correlations of two marked spins of the unperturbed model. This gives a common conservation test on magnetic tangents, and an order-one shear test on an actual trace subsequence. The relative displacement remains part of both tests.

## One tensor in an ordered time gap

Use time $t$ increasing toward the future bra. Put $a=1/R$, $s_R=\chi_R/R^2$, $d_R=\chi_R/A_R$. Fix a transverse coordinate $e$, $z=y+Le$, $b=(0,aL e)$, and write $\delta_i Z_x=(Z_{x+e_i}-Z_{x-e_i})/2$ for the unscaled central difference along a transverse axis $i$. For the mixed normal–tangential component replace the secant of length $2L$ in the previous shear by the real skew matrix
$$
 J^{b}_{i}(k)=\frac{1}{2a}\sum_y k(ay)
 [P_y\delta_i Z_z+(\delta_i Z_y)P_z],\qquad
 P_y=\lambda_R V_y+\frac{1-\gamma\lambda_R}{m_1}D_y .
 \tag{1}
$$
Now the derivative direction $i$ need not agree with the split direction. The two terms use the same marked pair as the [normal charge](calibrated-normal.md). Subtract the original vacuum term whenever a component is centered. Write $|\lambda_R|\le C/s_R$.

For clarity, (1) also has unit *equal-time* contact as $b\to0$ at a logarithmic or slower split. In its commutator with a sharp magnetic field, apply the centered even-matrix estimate of the normal proof with the distant spin spectator replaced by $\delta_i Z_z$. In detail, there the function $\langle H_y\sigma_q F\rangle/d_R$ for a centered bounded kinetic coefficient is $O(r^{-3}d_R^2)$, $r=|b|$. Its first difference in an individual good direction, multiplied by $R$, is bounded by $C_F(d_R r^{-13/4}+a r^{-7/2}+d_R^2 r^{-4})$. For $i=e$ this already applies. For $i\perp e$ use $e,e+e_i$ and subtract the two good differences at the same shifted point. The bound divided by $s_R$ tends to zero at the stated splits. The remaining means sum to $c(P)=1$. Replacing the test at the finitely many offsets by its value at the velocity center costs $O(a/s_R)$ since the uncentered marked slope has size $O(a d_R)$. The two resulting half-weighted terms converge to the same $\int k f\,\partial_i m$ when $r\to0$. This uses arbitrary finite smooth bulk preparations on the two sides of a positive time gap. At fixed positive $r$ the two terms instead sample the two displaced marked coordinates.

Take $\lambda_R s_R\to c$. Let $B_F(p,q)$ denote the limit of the dimensionless, vacuum-subtracted two-marked correlation
$$
 d_R^{-2}\left(\langle\sigma_p\sigma_q F\rangle-
                       G(p-q)\langle F\rangle\right).
$$
Here the lattice coordinates on the left are evaluated at the corresponding macroscopic marks on the right. This function and all its derivatives in the two marked variables exist on the tested compact neighborhoods with $q-p$ close to a fixed nonzero transverse separation. To verify, apply the [six-direction separated-transfer bounds](calibrated-normal.md) in any compact cone around this separation. At any required derivative order take an appropriately higher Sobolev index on the six spatial coordinates. The magnetic moment convergence, tested against two additional smooth probes, uniquely identifies every compact limit. All other legs in $F$ are smoothly smeared. This argument applies on each original magnetic moment subsequence, without a Gaussian replacement.

The resulting tensor at a fixed nonzero split is
$$
 \mathcal T^b_{\mu\nu}(x;F)=
 \left.\frac c2
 \big(\partial_{p^\mu}\partial_{q^\nu}
     +\partial_{p^\nu}\partial_{q^\mu}
     -\delta_{\mu\nu}\nabla_p\!\cdot\nabla_q\big)
       B_F(p,q)\right|_{p=x,\ q=x+b}.
 \tag{2}
$$
In an ordered gap the Hermitian normal charge has density $-\mathcal T^b_{tt}$ and (1) has density $-\mathcal T^b_{ti}$ under the future-bra orientation. Indeed the first velocity slope is $-a\partial_t$, while a spatial spin difference has slope $+a\partial_i$. An insertion of $D$ instead of $V$ has three time differences; the mixed fourth-order bound in the normal-face proof eliminates this correction in (1) even for $|\lambda_R|\asymp1/s_R$. At the same two marks the purely spatial entries of (2) are obtained directly: in its derivative products replace a spatial derivative by $\delta_i Z$ and a time derivative by $-V$, form the three terms in parentheses in (2) with these replacements, center their sum, and give the row sum the coefficient $\lambda_R/(2a)$. This last prescription is the exterior row insertion; charges for crossing a spatial rather than a time slice are specified in their own reflected orientation. Riemann sums in the time variable allow smooth spacetime tests of these densities in a gap. All components use the same $b$ and the same native magnetic normalization.

Differentiating (2) in the **position of the whole face** translates both marks. The product-rule cancellation is exact at positive splitting:
$$
 \partial_{x^\mu}\mathcal T^b_{\mu\nu}(x;F)
   =\left.\frac c2
       [\,\Delta_p\partial_{q^\nu}+\Delta_q\partial_{p^\nu}\,]
                   B_F(p,q)\right|_{p=x,\ q=x+b}.
 \tag{3}
$$
For two distant smooth magnetic probes this contains their actual connected four-point correlation in addition to the two crossed pairings. Scalar mixing can shift (3) by a gradient in $x$. A test independent of such a shift is its curl, explicitly $c(\partial_{p^\rho}\partial_{q^\nu}-\partial_{p^\nu}\partial_{q^\rho})(\Delta_p-\Delta_q)B_F/2$ at the same marks. Vanishing of this curl alone does not fix a local scalar subtraction or the normalization on closed surfaces. The remaining task on an interacting tangent is to control (3) at shrinking split after allowed mixing and to recover the closed-region contacts from the resulting flux. Differentiating one marked coordinate while holding the other fixed would give a different test.

On a Gaussian Coulomb magnetic tangent with $K(x)=A/|x|$, choose $c=1/(4\pi A)$. Outside the supports of the external sources both Laplacians of the vacuum-subtracted Wick contractions vanish; (3) is then zero at every fixed split staying in that region. As the split shrinks the ordered components of (2) converge together to the canonical free stress on separated magnetic tests. Its divergence with crossing tests is given by the Green function contact. Equivalently one can extend the mixed limiting Wick kernels across the diagonals using their local integrability in the two distinct leg differences, as in [the native Coulomb stress construction](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/coulomb-lattice-stress-contact.md). The exact lattice equal-time calibration is additional to that separated identification. For a more general Gaussian mass spectrum, the [mass-resolved construction](spectral-face.md) supplies the needed mass mixing of the renormalized single-insertion distributions.


The common split also has a direct crossing prescription on this branch. For a single component take the explicit *spin-path* difference products specified above, with the two marks at their assigned ordinary spacetime positions. Test them by ordinary multiplication by the smooth bulk magnetic probes, including probes that cross either time layer, and subtract the native vacuum times the magnetic moment. In a time gap these path products coincide with the ordered row matrices already constructed. The separated-transfer bounds for the two pinned marks remain valid when smooth bulk profiles cross the marks: their proof partitions the profiles along a good projected separation of the marks, leaves a gap for that estimate, and bounds marked-to-smooth-leg pairings by the original susceptibility row sum. It needs a nonzero **mutual split** of the two pins at this stage. At fixed split the differentiated Wick kernels therefore have the same limit on smooth bulk sources crossing the stencil. After the internal vacuum contraction is removed, each differentiated magnetic propagator ends on a distinct external variable; $\nabla K$ and $K$ are locally integrable for $K=A/|x|$. Thus translation of either leg through distance $b$ converges in local $L^1$ of the independent pair differences. The slowly increasing stages can be chosen uniformly on bounded smooth-test classes for fixed order and compact support, exactly as in the normal construction. For general joint tests at fixed order, tensor-product tests with the corresponding smooth seminorm estimates suffice (equivalently use rapidly decaying Fourier coefficients on a larger test box). This gives the canonical one-stress mixed distributions and their translation contacts on the same Coulomb magnetic subsequence, with this specified path-product prescription. The row commutator test and this ordinary spin-path product at a simultaneous insertion are different observables; their stated relations to the same ordered exterior face fix the conventions.

## An exterior test of the symmetric mixed component

On the [actual trace sequence](shear-correlation.md) the full component (2), with $c=1$, has a strictly signed response on a finite face patch with smooth sources wholly in one time half-space. This statement is at a fixed $0<r<1/4$. It survives also on trace subsequences with $s_R\to0$. Here is an argument for the microscopic spatial derivative in (1), for which the secant test alone would not identify the sign. Use lattice spins divided by $d_R$, and place $p$ near $0$, $q=p+r e$ at time zero. Put two unit-integral nonnegative smooth bumps $f,g$ at physical displacements $(h,h e_i)$ respectively from $0$ and $(0,r e)$; use radii at most $h/10$, and a positive mask supported within $h/10$ of the transverse origin. First choose $h\ll r$, then keep it fixed as the mesh tends to zero. Both marks and their attached bulk leg are thus at distances comparable to $h$ with positive normal and $i$ components of the displacement toward the bump.

Decompose the original four-point function into the pairing joining $p$ to $f$, $q$ to $g$, and its remainder $E_R$. The [GKS–Lebowitz squeeze and good transfer gaps](shear-correlation.md) give $|E_R|\le C_r$ on jointly translating the first cluster $(p,f)$ relative to the second $(q,g)$ by a small fixed fraction of $r$. The bound is uniform in $h$: both other pairings have crossed distances of order $r$. For signed differentiated profiles the absolute version costs their additional $L^1$ factors. This estimate is for the *full* correlation remainder.

For detail about the two derivatives, use the three good directions $e,e+e_t,e+e'$ with $e'\perp e$ transverse. Each separates the two entire clusters across a gap of fixed size comparable to $r$. Every fixed-order normalized pure difference in their joint relative translation costs at most $C_{r,j}h^{-3}$. The two close pairs in the squared norm of each group, including its reflection, each cost $O(h^{-3/2})$ by the trace-sequence ultraviolet bound. Taking square roots and multiplying the group norms gives $O(h^{-3})$; extra transfer differences cost only the inverse gap. The explicit paired term is constant in a joint cluster translation. A cutoff and the three-dimensional discrete Sobolev argument from the linked proof bound any second mixed joint-translation derivative by $C_r h^{-3}$, uniformly for large $R$ at fixed $h$. In these coordinates the joint derivative of the second group is minus that of the first by stationarity when both groups jointly translate. To differentiate a mark alone subtract the shifts of its smooth bump. With one such bump derivative, the amplitude bound for $E_R$ is $C_r h^{-1}$ and its pure second joint-difference bound is $C_r h^{-4}$ (divide a fixed-shape differentiated bump by its $L^1$ size first). Averaging slopes on $O(R h^{3/2})$ steps gives the first joint derivative bound $C_r(h^{-5/2}+1)$ in a good direction. Difference combinations give the same bound for an individual coordinate of a joint translation. With two bump derivatives, the amplitude bound is $C_r h^{-2}$. Telescoping the profile translations in the two marked differences now bounds the entire mixed marked derivative of $E_R$ by $C_r(h^{-3}+h^{-5/2}+h^{-2}+1)$. The finitely shifted versions used by centered differences obey the same estimates.

For the selected pairing both symmetrized mixed derivatives are positive and at least $c_r h^{-4}$ in the limit. This follows from $-U'(\ell)\ge c/\ell^2$ at small $\ell$ for the nonzero positive radial Yukawa mixture of the trace tangent, and from the directions of the two displacements throughout the bump supports. Derivatives of the two single-marked convolutions converge by transferring them to the smooth profiles. The vacuum subtraction's mixed normal-spatial derivative is zero at equal times by time reflection, including with the magnetic moment as a spectator. Thus choosing $h=h(r)$ small enough gives a strictly positive response for $\mathcal T^b_{ti}$ on these tests (the row charge (1) has the opposite sign in future coordinates). In particular at this radius the magnitude is bounded below by a positive constant in the original Ward normalization, without a hypothesis on $s_R$. The test controls a resolved two-spin separation. It does not keep a single pair of exterior probes at fixed distance while letting that separation go to zero.

## A separated curl that no scalar counterterm changes

There is an explicit test of (3) even when a separate scalar correction to the diagonal is completely unrestricted. Suppose the contact-free two-point tangent is the radial Yukawa mixture $K(r)=\int G_m(r)\,\eta(dm)$ with at least two distinct masses in its support. This is a statement about the covariance alone. Consider the two crossed pairings in $B_F$ for two external magnetic sources. The Gaussian case consists exactly of these two terms after vacuum subtraction. Define, for $d>0$,
$$
 H(d)=\frac{(\Delta K)'(d)}{K'(d)}
     =\frac{\int m^2(1+md)e^{-md}\,\eta(dm)}
            {\int (1+md)e^{-md}\,\eta(dm)} .
$$
All integrals and derivatives converge locally uniformly away from zero, and $K'(d)<0$. With $\eta_d$ the probability measure normalized from $(1+md)e^{-md}\eta(dm)$, differentiating the ratio yields
$$
 H'(d)=-d\,\mathrm{Cov}_{\eta_d}
       \left(m^2,\frac{m^2}{1+md}\right)<0 .
$$
Both functions in this covariance are strictly increasing on the nonnegative mass axis; there are two disjoint positive-mass windows. The same argument includes an atom at zero.

Take an insertion point $x$ and two sources at $y_1,y_2$ with $d_j=|x-y_j|>0$ distinct and the two displacement vectors nonparallel. Write $n_j=(x-y_j)/d_j$. As $b\to0$ the curl $\partial_\rho\,\partial^\mu\mathcal T^b_{\mu\nu}-\partial_\nu\,\partial^\mu\mathcal T^b_{\mu\rho}$ of the crossed pairings at these three points tends to
$$
 c\,K'(d_1)K'(d_2)\,[H(d_1)-H(d_2)]\,
       (n_{1,\rho}n_{2,\nu}-n_{1,\nu}n_{2,\rho}) .
 \tag{4}
$$
Indeed in the curl following (3), differentiating the first pairing gives $\nabla\Delta K_1\wedge\nabla K_2-\nabla K_1\wedge\nabla\Delta K_2$ times $c/2$. Interchanging the two legs doubles it at $b=0$. Choose a component with nonzero oriented area. The sign is strict for $c\ne0$. One may replace all three point tests by fixed nonnegative compact smooth bumps in disjoint neighborhoods retaining that sign. The two magnetic sources may both lie strictly on the same time side. All these limits for the crossed pairings are uniform on such separated compact supports; they do not use an operator product assumption for the connected correlation.

An arbitrary scalar addition $\delta_{\mu\nu}S$ has zero curl of its divergence, even distributionally. Therefore on a Gaussian tangent of more than one mass the canonical split (2) with nonzero coefficient cannot be made conserved by any scalar addition. On an actual tangent with this covariance, conservation of this particular spin-two choice modulo scalar mixing would require the two-mark derivative of the **connected four-spin function**, on these fixed separated tests, to cancel precisely the nonzero limit (4). This is a target in native magnetic normalization. A different spin-two mixing, such as the same-mass bilinear, escapes this specific necessity. For one mass $H$ is constant and a scalar mass term restores the massive free identity. For a general Gaussian mixture the [mass-resolved construction](spectral-face.md) cancels the mixed-mass obstruction by changing the quadratic channel.
