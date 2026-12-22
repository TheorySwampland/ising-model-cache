# A single stress insertion on an actual Gaussian Yukawa tangent

Fix one magnetic moment convergence subsequence $a\to0$ of the original critical free Ising field, with its original $X_a(f)=A_R^{-1}\sum_u f(au)\sigma_u$. **Assume** its full magnetic limit on that subsequence is centered Gaussian with the contact-free covariance
$$
 K(x)=\int_{[0,\infty)}G_m(x)\,\eta(dm),\qquad
 G_m(x)=\frac{e^{-m|x|}}{4\pi|x|},\qquad
 \int(1+m^2)^{-1}\eta(dm)<\infty .
$$
Here $m=0$ is allowed. No Gaussianity statement about the critical lattice measure or about other tangents follows. This section constructs mixed Schwinger distributions with **one** tensor insertion. On separated tests they are limits of local quadratic magnetic spin observables on the same subsequence, also when $\eta$ has infinitely many atoms or a continuous part. At coincident insertions we use a specified renormalized mixed-product prescription. A vacuum state for the tensor itself, two-tensor correlations, and convergence of unmodified lattice products at coincidence are separate questions.

A subsequent [native contact-field construction](native-contact-stress.md) obtains ordinary unmodified mixed products at coincidence with a different local lattice insertion and also accommodates a white-noise covariance term.

## The same-mass kernel and its contacts

Write $g_i=G_m(z-y_i)$, with the displayed derivatives acting on $z$. Define
$$
 B^m_{\mu\nu}(z;i,j)=
  (\partial_\mu g_i)(\partial_\nu g_j)
 +(\partial_\nu g_i)(\partial_\mu g_j)
 -\delta_{\mu\nu}\{\nabla g_i\cdot\nabla g_j+m^2g_i g_j\}.
$$
For a finite magnetic family $I=\{1,\ldots,n\}$ define
$$
 {\cal S}_{\mu\nu}(z;\mathbf y)
  =\sum_{i<j}\left[\int B^m_{\mu\nu}(z;i,j)\,\eta(dm)\right]
                  M_{I\setminus\{i,j\}} ,
 \qquad
 M_J=\sum_{\mathrm{pairings\ of}\ J}\prod_{\{p,q\}} K(y_p-y_q).
 \tag{1}
$$
Put $M_\emptyset=1$; odd moments vanish. This is the direct-integral free-field stress contraction. Only the two magnetic legs attached to the stress are constrained to carry the same mass. The coefficient of each mass's translation generator is fixed to one in its canonically normalized channel. This convention reproduces the original $\eta$ in (1) and adds no improvement.

For $z,y$ in bounded sets the $L^1(dy)$ norm of $G_m(z-y)$ is at most $C/(1+m^2)$, and that of its gradient at most $C/(1+m)$. These follow by radial integration of $e^{-mr}/r$ and $e^{-mr}(1+mr)/r^2$. Hence the $L^1(dy_i\,dy_j)$ norm of each tensor kernel is at most $C/(1+m^2)$, uniformly over $z$ on compacts. The other magnetic pairs in each term have disjoint integration variables and $K\in L^1_{\rm loc}$. Formula (1) therefore has a canonical locally integrable extension in all variables, including at the joint stress/multiple-magnetic diagonal.

For a single mass, $(-\Delta+m^2)G_m=\delta$. Applying the product rule to the two distinct leg variables gives
$$
 \partial_{z^\mu} B^m_{\mu\nu}
 =-\delta(z-y_i)\partial_{y_i^\nu}G_m(y_i-y_j)
  -\delta(z-y_j)\partial_{y_j^\nu}G_m(y_j-y_i).
$$
For justification, take independent relative coordinates $x=z-y_i,w=z-y_j$, so differentiation at fixed $y_i,y_j$ acts by $\partial_x+\partial_w$ on a tensor product of distributions. Mixed derivatives cancel in the two symmetric terms and the trace. For the mass integral first truncate $m\le M$; the left side tends to the derivative of (1) by the local $L^1$ estimate. On the right a delta followed by a derivative in the marked argument is defined by first restricting the smooth test to $z=y_i$, then pairing with the derivative of $G_m(y_i-y_j)$ in $y_i$. Integration by parts on that restricted test uses only an $L^1$ bound for $G_m$. This permits $M\to\infty$ with no assumption that $\nabla K$ is locally integrable. Summing over Wick pairs proves in the full distribution sense
$$
 \partial_{z^\mu}{\cal S}_{\mu\nu}(z;\mathbf y)
 =-\sum_i \delta(z-y_i)\,\partial_{y_i^\nu} M_I(\mathbf y).
 \tag{2}
$$
The normalization and sign agree with the local problem, including tests with coincident or overlapping supports.

## Resolving a mass interval by local magnetic smearing

Here is an approximation using only the native magnetic field. Fix a compact range of positions and a gap $d>0$ from $z$ to every magnetic source coordinate. Truncate the mass integral at $M$, divide $[0,M]$ into intervals $J$ of small mesh, omit zero-measure cells, and choose $m_J\in J$. Endpoints can be assigned by a fixed disjoint half-open convention. Put $h_J=1_J/\sqrt{\eta(J)}$. In each term of (1), replace the same-mass bilinear by its finite cell sum: use on each leg the averaged cross kernel $\int h_J(m)G_m(z-y)\eta(dm)$ or its derivative, and use $m_J^2$ for the mass term. The normalization gives exactly $\eta(J)$ times the product of two ordinary cell averages. On the specified compact separated domain all kernels and their first spatial derivatives are uniformly continuous in the bounded mass variable. Thus the cell sums approximate the truncated integral uniformly. The high-mass tail is uniformly small by exponential decay at distance $d$ and the mass bound. These statements are about cross contractions; they do not introduce extra lattice degrees of freedom.

For any $b>0$, real polynomials in $m^2$ are dense in $L^2(e^{-bm}\eta(dm))$. In fact if $w$ is orthogonal to them, evenly extend the finite signed (or complex) measure $w(m)e^{-bm}\eta(dm)$ to the full real line, with half weights at $m,-m$. It has an exponential moment of every order $c<b/2$ by Schwarz. Every even polynomial moment vanishes and odd ones vanish by symmetry; the Fourier transform is analytic in $|\operatorname{Im}\xi|<b/2$ and all derivatives at zero vanish. Fourier uniqueness gives $w=0$. Choose $b$ small relative to $d$. Polynomial replacement $h_J\rightsquigarrow p_J(m^2)$ therefore approximates each separated cross kernel and its first derivatives uniformly: use Schwarz and the square integrability of $(1+m)^C e^{-d m}e^{bm/2}$ against $\eta$, for the fixed number of derivatives. All approximation accuracies can be chosen after the number and sizes of the cells have been fixed.

Take an even smooth compactly supported unit mollifier $\rho_\ell$ of support radius $\ell<d/2$. At stage $N$ use the original linear observables
$$
 Y^a_J(z)=X_a\!\left(p_J(\Delta)\rho_\ell(z-\cdot)\right),
 \qquad
 \partial_\mu Y^a_J(z)=X_a\!\left(p_J(\Delta)\partial_\mu\rho_\ell(z-\cdot)\right).
$$
Their range is at most $\ell$ in physical units. On the Gaussian tangent the mixed magnetic cross kernel of $Y_J$ away from its support is precisely $\rho_\ell*\int p_J(m^2)G_m\,d\eta$ there: $\Delta G_m=m^2G_m$ off the leg, to every polynomial order. One may justify this by truncating masses and passing to the limit on the separated domain. Polynomial derivatives of contact terms are unobservable in that step. For each fixed polynomial family, shrinking $\ell$ recovers the desired separated cross kernels, uniformly, including their first derivatives. On the lattice form the centered local quadratic observable
$$
 T^{a,N}_{\mu\nu}(z)=\sum_J:\!\left\{
   \partial_\mu Y^a_J\,\partial_\nu Y^a_J
   -\frac{\delta_{\mu\nu}}2
       [\nabla Y^a_J\cdot\nabla Y^a_J+m_J^2(Y^a_J)^2]
                       \right\}\!:_a ,
 \qquad :D:_a=D-\langle D\rangle_a .
 \tag{3}
$$
Centering is in the true critical law of that mesh; no Gaussian subtraction is used for the native higher moments. At fixed stage, actual moment convergence sends its mixed moments to the centered tangent Gaussian polynomials. Wick's rule there gives exactly the above separated cell-sum expressions with polynomial and mollifier replacements. The same (3) is used for every magnetic order.

## One common limit and the renormalized mixed product

Here are explicit orders of approximation. At stage $N$, require tests supported in a position box of radius $N$, magnetic order $n\le N$, and first choose a smooth cutoff $c_N(z,\mathbf y)=\prod_i c(N|z-y_i|)$, where $c=0$ on $[0,1]$ and $c=1$ on $[2,\infty)$. Determine the mass cutoff, mass partition, polynomial accuracies, and $0<\ell_N<1/(2N)$ so that the kernel error of the two attached legs is uniformly small on that separated compact region. These choices may be made sufficiently accurate that the $L^1$ error of the whole Gaussian stage, after multiplication by $c_N$, is at most $1/N$ at every $n\le N$ on its box: the other factors consist of only finitely many integrable magnetic-pair kernels. The stage construction is independent of the later test functions. Without the mollification the local polynomial action at contact can involve distributions of increasingly high order. The cutoff must be applied before taking that limit.

For each fixed $N$, lattice moments of (3), multiplied by the cutoff in the *mixed test*, converge as distributions in $z,\mathbf y$ to the Gaussian stage. To see that a common slow diagonal works for all smooth tests, the native even spin-moment measures of each fixed order are positive by Griffiths and converge locally weakly along the specified subsequence by magnetic moment convergence. Indeed their masses on boxes are bounded by positive smooth product majorants and product tests determine a measure there. Odd measures are zero. Local weak convergence on a slightly larger compact set controls the bounded-Lipschitz distance after smooth compact localization. When (3) is tested with $c_N H(z,\mathbf y)$, integrate the two smooth stress legs and $z$ first. This produces a compactly supported test of the underlying magnetic moment measure of order $n+2$, of bounded-Lipschitz norm at most $C_N\|H\|_{C^1}$ for all $n\le N$. The two subtracted moments similarly pair the product of the order-two and order-$n$ measures with a smooth localized kernel. All stage constants can grow with $N$. Choose successive mesh thresholds on the same original subsequence to make the total native-to-stage error at most $\|H\|_{C^1}/N$ for every $n\le N$ on that box. Increase the stage only after its threshold, so that $N=N(a)\to\infty$ without dropping further meshes. This proves common distributional convergence. The $z$-integral may be kept continuous in (3); every spin it uses is still on the original lattice.

For globally separated tests, $c_N=1$ eventually, hence (3) itself realizes (1). For arbitrary joint magnetic tests take the multiplication by $c_{N(a)}$ as the mixed-product prescription. Since (1) is locally integrable, $c_N{\cal S}\to{\cal S}$ in local $L^1$ by dominated convergence. This proves that the prescription converges to the entire mixed distribution (1). Every fixed order uses the same radial cutoff rule, and no contact coefficient has been fitted to a magnetic test. The divergence of the resulting distribution is (2); a derivative is taken **after** this justified limit. Convergence of the bare products obtained simply by multiplying (3) by unmodified microscopic probes crossing its support is not claimed.

## A vacuum-norm test when a bounded mass interval has infinite support

In particular the limitation on the OS vacuum norm is effective for a continuous part of the mass measure. Suppose there exist infinitely many disjoint cells of positive mass in a common bounded interval, as holds also for a finite accumulation point of atoms. Take a nonzero smooth $h\ge0$ for the $12$ component of the stress on one open time half-space and a nonzero smooth $g\ge0$ on the opposite half-space, at positive time distance. Place the compact spatial projections so both transverse coordinates of $y\in\operatorname{supp}g$ exceed those of $z\in\operatorname{supp}h$. Then
$$
 b(m)=2\int h(z)\,\partial_1(G_m*g)(z)\,\partial_2(G_m*g)(z)\,dz
$$
is strictly positive and continuous on the bounded mass interval, hence bounded below there by a positive constant. The time reflected one-field norm at mass $m$ is $c(m)=\int(\theta g)G_m*g$. This is bounded on bounded mass intervals and decays exponentially for high $m$, because the two supports have a gap; $b(m)$ also decays exponentially up to a polynomial.

In the Gaussian magnetic OS space, probes $P(\Delta)g$ have reflected pairings $\int P(m^2)Q(m^2)c(m)\,d\eta$, by the same separated kernel argument. Their vacuum-subtracted squares have pairings twice the square of this integral by Wick's formula. For each cell $J$ approximate $1_J/\sqrt{\eta(J)}$ by polynomials in $L^2(e^{-\gamma m}\eta)$, with the exponent $\gamma>0$ small enough for both $c(m)$ and $b(m)$. This gives a limiting vacuum-subtracted two-field test vector for each $J$; distinct cells give orthogonal vectors, and their squared norms are $2[\eta(J)^{-1}\int_J c(m)\,d\eta]^2$, uniformly bounded. By (1), the inner product with a putative finite-norm stress vacuum vector for $h$ would be $\eta(J)^{-1}\int_J b(m)\,d\eta$, bounded uniformly below. Passing to that pairing from polynomials is justified by Schwarz in the weighted mass space and the separated supports. Bessel's inequality gives a contradiction. Thus this single-insertion construction genuinely needs a more singular form topology in the continuous-spectrum case, even for this buffered test. The argument concerns infinitely many channels in a bounded mass interval; it is silent for isolated atoms tending to infinity with only finitely many in each bounded interval.

## Scope of the construction

The finite-atom precursor uses Lagrange mass interpolation, while the above polynomials and their degrees can change with the mesh. The construction agrees with the same-mass mechanism of Dütsch–Rehren's singular stress form for generalized free fields. On infinite mass support it need not yield a fixed finite magnetic jet, a tempered local *magnetically deconvolved quadratic kernel*, or a square-integrable magnetization-measurable local stress observable. Its demonstrated locality is the vanishing support radius of one sequence of native separated-insertion approximants, supplemented by the explicit local $L^1$ extension of the **mixed Schwinger functions**. No finite vacuum norm for the mass-diagonal two-particle kernel is supplied in a continuous spectrum; arbitrarily many atoms can also require separate norm estimates. The Gaussian and contact-free hypotheses are essential inputs for this result. An interacting tangent still needs estimates of its original connected correlations.

[Finite-mass buffered interpolation](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/finite-mass-buffered-ward.md) · [Coulomb contact construction](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/coulomb-lattice-stress-contact.md) · [Finite-jet obstruction](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/finite-jet-stress-obstruction.md) · [Local magnetic quadratic-kernel obstruction](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/magnetic-locality-stress-obstruction.md) · [Dütsch–Rehren](https://arxiv.org/abs/math-ph/0209035)
