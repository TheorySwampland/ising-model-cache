# A fixed microscopic traceless tensor with a nonzero two-magnet mixed distribution

Use the critical infinite free state and the same variance normalization $A_R^2=R^3\chi_R$. Let $V$ be the full signed-permutation orbit of $(1,1,0)$; count each distinct vector once. With lattice units for $v$, set
$$
 O_{ij}(x)=\sum_{v\in V}(v_i v_j-|v|^2\delta_{ij}/3)
                    \,[\sigma_{x-v}\sigma_{x+v}-G(2v)] .
$$
It is exactly symmetric and traceless, transforms covariantly under the cubic group, and its support lies within two lattice steps of $x$. All its means vanish by cubic invariance (the constant subtraction may be suppressed). Tensor notation $O_{n_1 n_2}$ contracts onto any two of the perpendicular normals used below.

Choose once and for all the [positive window](positive-shear-kernel.md) $B^{\omega}(y)=\zeta(y)(1+a q_1+a q_2-a^2 q_1q_2)$ for each mirror type $\omega$, $q_i=n_i\cdot y$. Here $\zeta$ is a nonnegative smooth radial nonincreasing cutoff, one on a neighborhood of the origin, and $a>0$ is small enough for $B$ to be positive on its plateau and nonnegative throughout. Use the two frames $\omega=c,d$ with normals $e_1,e_2$ and $(e_1+e_2)/\sqrt2,(e_1-e_2)/\sqrt2$. The latter component is $(O_{11}-O_{22})/2$. Work with unnormalized lattice magnetic sums $S_R(f)=\sum_z f(z/R)\sigma_z$ and put
$$
 D_\omega(R)=-\langle O_{n_1n_2}(0)S_R(B^\omega)^2\rangle,\qquad
 D(R)=D_c(R)+D_d(R).
$$
There is no extra angular factor in this definition. For each $v$ in the open normal quadrant its fixed positive $(v\cdot n_1)(v\cdot n_2)$ already multiplies the orientation projection with its orbit multiplicity. Vectors on the normal walls have coefficient zero. The [double-reflection formula](double-reflection.md) makes every surviving gauged character moment and coefficient nonnegative after factoring the minus sign. In particular $D_\omega\ge0$. The centered pair two-cross estimate or Lebowitz bound gives $D(R)\le C\chi_R^2\le C R^4$.

For all large $R$, $D(R)\ge cR^{-2}>0$. In the coordinate component use $v=(1,1,0)$ so the two endpoints belong to one full four-site orbit. Here $-Q=4bc$, since $ad=bc$ there for gauged characters $a,b,c,d$. From the two positive $B$ factors select a $b$ and a $c$ at this same orbit, each with coefficient comparable to $R^{-1}$. The remaining moment $4\langle b^2c^2\rangle$ is strictly positive: it is $1/4$ times the probability of odd spin product on four distinct lattice sites, and every configuration there has strictly positive probability by finite energy. Constants account for the fixed orbit multiplicity.

## A common normalization and subsequence

For any dyadic $N$ large enough, maximize $D(R)/R^5$ over dyadic $R\ge N$. A maximizer exists because that positive ratio tends to zero. Sending $N\to\infty$ gives an unbounded sequence on which
$$
 D(LR)\le L^5D(R),\qquad L=1,2,4,\ldots .
$$
Take a magnetic moment-convergent subsequence of these records by the magnetic moment compactness used in the [two-source test](tangent-four-point.md). Use on it the single tensor normalization
$$
 \mathcal T_{ij,R}(H)=\frac{\chi_R}{D(R)}\sum_x H(x/R) O_{ij}(x).
$$
The two magnetic slots still use $A_R^{-1} S_R$.

For a bounded region of stress centers and compact supports of magnetic tests, choose a fixed dyadic $L$ sufficiently large that the relevant source coordinates and their mirror images all lie on the plateau of $\zeta((z-x)/(LR))$. An external smooth test in each of the four characters has absolute coefficient bounded by the corresponding nonnegative $B^{\omega}_{LR,x}$ coefficient times $C_L\|f\|_{C^2}$. For example a singly odd coefficient costs at most $C |(z-x)\cdot n_i|/R$, and a doubly odd coefficient at most $C |(z-x)\cdot n_1| |(z-x)\cdot n_2|/R^2$, by real test differences. Fixed multiplicities also handle points on walls. The same estimate applies in both magnetic coordinates of a joint test $F(u,y,z)$: its character coefficient is dominated by the product of the two nonnegative window coefficients times a mixed seminorm of at most two source derivatives in each coordinate. Reflect each source independently and apply the differences successively. The stress coordinate $u=x/R$ is a parameter in this estimate. Consequently the paired joint distribution obeys
$$
 \left|\frac{1}{R^3D(R)}\sum_{x,y,z} F(x/R,y/R,z/R)
         \langle O_{n_1n_2}(x)\sigma_y\sigma_z\rangle\right|
 \le C_{F,L}\frac{D(LR)}{D(R)}\le C_{F,L} L^5 ,
$$
where $C_{F,L}$ depends continuously on the displayed finite seminorm and support of $F$. The prefactor is exactly $\chi_R/[D(R)A_R^2]$. Off-diagonal components and diagonal differences span symmetric traceless tensors, and cubic rotations control the other components by the same bound. This proves a uniform distribution bound directly on all two-magnet joint tests, including overlaps. Exhaust compact supports and extract on countably many dense tests to obtain a tensor of limiting two-magnetic mixed distributions on the same magnetic tangent.

Let $H\ge0$ be smooth compactly supported with $\int H=1$ and test the two corresponding mirror components with $H(u)B^\omega(y-u)B^\omega(z-u)$. The sum of the two negative pairings equals **exactly** $R^{-3}\sum_xH(x/R)$ by translation invariance. It tends to one. Thus at least one limiting component is nonzero. This conclusion uses original spins in a microscopic, source-independent stencil with a single scalar normalization for its full cubic orbit. It establishes a two-magnet insertion. Its Ward divergence, localization away from all contacts, normalization in other magnetic orders and continuous rotation law are separate questions.

## A local decoration that strengthens the denominator bound

At a fixed full reflection orbit $V_0$, and with a bounded number of inserted source slots, insertion of $c_{V_0}^2$ into a nonnegative gauged-character moment costs at most a fixed multiplicative loss:
$$
 \langle c_{V_0}^2 M\rangle\ \ge\ c_*\langle M\rangle .
$$
To check this, retain the single-active or four-active magnitude marks in the fourfold expansion. Sum edge multiplicities for each specified parity first, giving factors $\cosh(J_e r_i r_j)$ or $\sinh(J_e r_i r_j)$. Change the marker at $V_0$ to four-active. An old nonzero single-active contribution had even parity in its sole active color and zero occupied incidence parities and source powers in the absent colors; the unchanged edge and source parities remain permissible for the four-active sign constraint. Each incidence coupling of the formerly active color is reduced by a factor at most two, while new nonzero couplings in formerly inactive colors only increase their even-edge weights. On an allowed odd edge the ratio $\sinh(t/2)/\sinh(t)$ is bounded away from zero uniformly on the bounded interval of couplings, and the even ratio is likewise bounded. There are only finitely many incident folded edges, uniformly in other vertices. Existing source amplitudes at the orbit lose at most a factor two per slot. The four-active prior is positive; the marker map has bounded multiplicity. Finally $c_{V_0}^2=1/4$ on the four-active event. This proves the bound in finite boxes with constants independent of the source distances and then in the free limit. The same argument works with any specified squared character at a full orbit and any fixed source order.

Use one local $c$ external slot as above and sum the $b$ external slot over its whole ordinary positive quadrant window. The lemma shows
$$
 D(R)\ \ge\ \frac{c}{R}\langle b_{V_0} S_R(f_b)\rangle ,
 \qquad f_b(y)=y_1\zeta(y),
$$
where fixed normalization constants of the character projection have been absorbed. Along any actual magnetic sequence with nonzero normalized covariance $K=c_0\delta+\int G_m\rho(dm)$, the right side times $R^2/\chi_R$ has a strictly positive lower limit. Indeed the covariance is the ordinary single-odd root profile; its mean at the first wall is exactly zero. Move the fixed endpoint translations onto the smooth test, Taylor-expand, and use normalized weak convergence of the covariance measure; the derivative is $\partial_1(K*f_b)(0)$. It is strictly positive for the nonzero Yukawa part by radial monotonicity (the integrand after pairing opposite points has one fixed strict sign); the delta term contributes $c_0\partial_1f_b(0)=c_0$. Only fixed smooth weights are used in this limit. Thus $D(R)\ge c_K\chi_R/R^2$ along this family. The nonzero free critical covariance tangent classification, when used for all magnetic extraction sequences, also gives a uniform lower bound by contradiction and compactness. Even along a single such unbounded subsequence with $\chi_R\gtrsim R^{4/3}$ this supplies positive polynomial growth of $U(R)=R^2D(R)$ (restrict to dyadic scales for the improved selection below).

More explicitly $U(R)$ is an integral of $\zeta(y/R)\zeta(z/R)$ against one fixed nonnegative measure on magnetic-coordinate **orbit representatives**, summing the coordinate and diagonal contributions. In either channel the allowed two magnetic characters are $b,c$ or $a,d$, so their product has total coordinate degree exactly two; the two factors of $R^{-1}$ disappear in $U$. The envelopes $q_1,q_2$ here use microscopic coordinates of the representatives with the fixed nonnegative $a$ coefficients. Wall multiplicities and inner orbit weights are scale independent. Thus $U$ is nondecreasing.

One can obtain the dyadic growth needed below directly from the native susceptibility bounds, without classifying any covariance tangent. Choose $2<\beta<q<3$. At dyadic future maxima of $\chi_R/R^\beta$ one has $\chi_{LR}\le L^\beta\chi_R$ for dyadic $L\ge1$. Such radii tend to infinity since $\chi_R\le CR^2$. Take a smooth radial $\zeta_0=1$ on the ball of radius two, nonincreasing, with $-q\zeta_0\le r\zeta'_0\le0$ and $\zeta_0=c r^{-q}$ for $r\ge4$ (integrate a smooth cutoff in the logarithmic derivative). Multiply by a smooth cutoff $\eta(r/\Lambda)$, equal to one for $r\le\Lambda$ and zero for $r\ge2\Lambda$. Write $\zeta_\Lambda$ for this new window. By cubic permutation symmetry and positivity of the original two-point function,
$$
 \sum_z G(z)\,\partial_1[y_1\zeta_\Lambda(|y|)]_{y=z/R}
 =\sum_z G(z)\,[\zeta_\Lambda(r)+(r/3)\zeta_\Lambda'(r)]_{r=|z|/R}
 \ \ge\ (1-q/3)\chi_R-C\Lambda^{\beta-q}\chi_R .
$$
Indeed the signed derivative of $\eta$ only costs $C\Lambda^{-q}$ per site in a ball of radius $2\Lambda R$, and the core contains the susceptibility cube. Choose $\Lambda$ large and fixed. Moving a unit root translation onto this smooth test has Taylor error $O_\Lambda(R^{-2}\chi_{C\Lambda R})=o(\chi_R/R)$ on these records. The folded root $b_{V_0}$ averages the two signs in the second coordinate and takes their first-coordinate odd difference, so the leading coefficient of this derivative is $1/R$. Applying the local decoration bound yields $U_\Lambda(R)\ge c_\Lambda\chi_R$ on the susceptibility records. For any earlier choice of the reference cutoff with a nonzero plateau, its $U(LR)$ dominates $c_\Lambda U_\Lambda(R)$ for one fixed sufficiently large dyadic $L$, by the positive measure formula (with fixed constants for the two choices of $a$). In particular $\limsup_{\rm dyadic}\log U(R)/\log R\ge4/3$ by the original critical susceptibility lower bound. The two sets of records have different roles: the susceptibility records prove growth; the following selection controls the insertion and its collision region on the same final radii.

Fix $0<\alpha<4/3$ (more generally, below the dyadic upper growth exponent of $U$). Take past records $r\to\infty$ of $U(r)/r^\alpha$, and starting at each $r$ choose the future maximizer of $U(R)/R^7$ as before. On these $R$ one additionally has $U(T)/U(R)\le(T/R)^\alpha$ for all dyadic $T\le R$: for $T\in[r,R]$ use the future record with exponent seven; below $r$ use the past record and then the future record. The future bound for $T\ge R$ remains the same. In the comoving positive test the fraction of mass whose two external radii are both $\le\tau R$ is at most $C\tau^\alpha$. To see this take $T$ dyadic with $T\asymp\tau R$ so its plateau covers these radii, then bound the fixed positive measure of this set by $U(T)$. Choose a small fixed $\tau$ and a smooth exterior cutoff in the two radii retaining the complement of a slightly bigger inner product of balls. Its symmetry preserves the positive character expansion. The normalized sum of the two comoving responses still has a strictly positive limit along a further extraction. This excludes concentration **entirely at simultaneous coincidence** on the double records just constructed. It does not say both magnetic legs avoid the insertion, or that the two magnetic legs are mutually separated.

## A single-collision test at the smallest field strength denominator

The decoration also tests what happens if $R^2D(R)/\chi_R$ stays bounded on an insertion subsequence with a nonzero nonlocal Yukawa covariance. In the coordinate frame take a pure $c$ magnetic window $f_\tau(y)=y_2\eta(y/\tau)$ with smooth nonnegative radial cutoff one near zero. Take a pure $b$ window $g(z)=z_1\psi(|z|)$ with a nonnegative nonzero smooth bump $\psi$ in a fixed annulus away from zero. Both windows move with the stress center. For fixed small $\tau$, the selected local $c$ slot at $(1,1,0)$ costs the same $c/R$ as above once $\tau R$ is large. All terms in this channel have the same sign. With $H\ge0$ of unit mass, the negative normalized pairing is bounded below, after taking the lattice limit, by
$$
 c\left(\liminf_R\frac{\chi_R}{R^2D(R)}\right)\partial_1(K*g)(0)>0 .
$$
Here the annulus is fixed, $\partial_1(K*g)(0)=\int (-\partial_1 k(z))z_1\psi(|z|)\,dz>0$ by strict radial decrease. The point mass contributes zero to this annular test. The bound is independent of $\tau$, even as $\|f_\tau\|_\infty=O(\tau)$. A locally finite signed measure in all three coordinates on this region would send these joint tests to zero. Thus on the indicated branch the limiting mixed tensor in this component cannot be order zero near the single-collision set with the second magnetic leg buffered. More precisely, on the folded representatives the response tested against $y_2 z_1$ times invariant cutoffs is a positive measure. Its normalized mass is uniformly bounded on compact sets by the comoving envelope. The estimate for every $\tau$ gives that measure positive mass at $y=u$ with $z$ in the remote annulus (relative coordinates in the weights are understood). This is an explicit obstruction to interpreting the nonzero field-strength witness as a regular separated three-point density with only locally integrable contact extensions. Which denominator regime occurs on the critical subsequence remains to be determined.
