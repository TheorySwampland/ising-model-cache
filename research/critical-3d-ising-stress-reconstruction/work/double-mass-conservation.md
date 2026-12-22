# Two mass-resolved magnetic legs and conservation at fixed separation

Fix an actual magnetic moment tangent and a coordinate time. Take two cuts $s<t$, all middle sources supported strictly in the slab $(s,t)$, and magnetic marks $p^0<s$, $q^0>t$. Positive buffers are understood on each compact set of such configurations. On every tangent, a bounded middle characteristic source permits independent native mass filters on the two outer legs. For ordinary middle magnetic moments we prove the same under the one-dimensional tail condition
$$
                 \int_1^\infty K(re_0)\,dr<\infty, \tag{1}
$$
where $C=c\delta+K$ is the tangent covariance and $K=\int G_m\,\eta(dm)$ is its known Yukawa representation. The proof retains the full interacting moments, allows overlapping middle probes and includes a possible contact atom. For this ordering one obtains a conserved point-split tensor at each selected atomic mass. There is also a bounded mass-diagonal construction for every spectrum and a stronger divergence estimate for singular mass measures with the Gaussian channel normalization. A split enclosing all middle times cannot in general shrink while those sources stay fixed.

## A middle operator bounded on the two exterior OS spaces

Use the original Ising time transfer with its vacuum eigenvalue normalized to one. Let $B_a(z)$ be the transfer from the right cut to the left cut with the additional factor $\exp(\sum_j z_j X_a(f_j))$ in the slab. At fixed mesh and compact spatial supports this is a product of row multiplications and contractions. If all $z_j$ are imaginary, each multiplier is unitary. Thus $\|B_a(z)\|\le1$, and magnetic moment convergence gives a contraction between the limiting external OS vectors by testing on bounded cylinder functions, then taking their dense closure. Bounded cylinder convergence, including fixed polynomial outside legs, follows by exponential moment domination. This part holds without (1).

For ordinary overlapping middle sources assume (1). For bounded cylinder preparations $u,v$ and any integer $N\ge1$, Schwarz and spectral Hölder for $W_a=B_a(z)^* B_a(z)\ge0$ give
$$
 |\langle u,B_a(z)v\rangle|
 \le \|u\|_{\rm OS,a}\|v\|_{\rm OS,a}^{1-1/N}
             \langle v,W_a^Nv\rangle^{1/(2N)} . \tag{2}
$$
The last expectation concatenates $2N$ translated or reflected copies of the middle source, with conjugation on alternate copies. In the original measure its absolute value is bounded by the squared cylinder sup norm of $v$ times a real exponential moment. Bound the latter by $\exp[Q_a(H_N,H_N)/2]$, where $H_N$ is the sum of the $2N$ copies of a nonnegative smooth envelope for $\sum_j |z_j|\,|f_j|$. This follows from the Ising even-moment pairing bound on nonnegative tests by power series. One may use a fixed bump on the slab times $\sum_j |z_j|\|f_j\|_\infty$ for all sources in a fixed compact. Take the lattice limit for each fixed $N$; rounding the cuts to rows changes only convergent smooth tests. Each copy has bounded covariance with itself and finitely many nearby copies by local finiteness of $C$. The remaining covariance row is summable by monotonicity of $K$ and (1), since the copies recur with a fixed positive period $2(t-s)$. Thus
$$
 Q(H_N,H_N)\le C N\left(\sum_j |z_j|\|f_j\|_\infty\right)^2 .
$$
Taking $N\to\infty$ in (2) removes the cylinder sup norm and gives a bounded limiting form with
$$
 \|B(z)\|\le \exp\left[C'\left(\sum_j |z_j|\|f_j\|_\infty\right)^2\right].
 \tag{3}
$$
Its matrix elements on bounded cylinder vectors are entire by the Ising magnetic exponential bound. Local uniformity extends the holomorphic matrix elements to the entire OS spaces. Mixed Cauchy derivatives at $z=0$ therefore give bounded operators $B_F$ for every finite product $F=\prod_j X(f_j)$, with a bound $C_{n,\mathrm{box}}\prod_j\|f_j\|_\infty$, obtained by rescaling each nonzero test before taking derivatives. In matrix elements against polynomial preparations they give the original mixed moments, by approximating those preparations by bounded truncations in Euclidean $L^p$ and hence in OS norm. This row argument is related to the [bounded buffered point insertion](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-rotation-extension.md), which also supplies (1) on all actual tangents under strict upper susceptibility doubling. No uniform microscopic row-tail hypothesis was inserted in (2).

## Two simultaneous filters of the original marks

Identify the two cut spaces by translations and let $\mathcal H_1$ be the closure of single magnetic preparations. Its two-point OS inner product is the direct integral of the single-mass Yukawa inner products. Write $E(I)$ for the mass projections and $M$ for multiplication by the squared mass. More explicitly, multiplying a positive-side vector from a smooth test $g$ by $P(m^2)$ is represented by the original $P(\Delta)g$. The reflected supports are separated, so the contact part drops out. Polynomials in $m^2$ are dense in every exponentially weighted $L^2(e^{-b m}d\eta)$ by the Fourier-transform argument of the [one-leg resolution](connected-mass-response.md). This realizes bounded mass multipliers in the closed one-field space, with norms computed by the positive mass integral. Let $u(p)$ be the one-field preparation at the past mark reflected into its cut space, and $v(q)$ the one at the future mark. Point preparations and their spatial or time derivatives here are **buffered** vectors: take compact smooth mollifiers at the mark and shrink their supports. Their squared norms at mass $m$ are bounded by $C_{\alpha,h}(1+m)^{2|\alpha|}e^{-2hm}$ on compact configurations with distance greater than $h$ from the cut. This follows by integration by parts in the smooth reflected two-point kernel, with a slightly smaller $h$ for all mollifiers. The same bound and smoothness imply norm convergence of these mollifiers and all fixed derivatives. In particular
$$
                 \Delta_p u(p)=M u(p),\qquad \Delta_q v(q)=M v(q).
 \tag{4}
$$
The identities on this sector need no field equation for a product of interacting fields.

Set $A_F$ equal to the compression to $\mathcal H_1$ of $B_F-\langle F\rangle e^{-(t-s)H}$. This subtraction removes only the contraction between the two marked spins times the spectator moment. For two mass multipliers $h_1,h_2$ one has the buffered, independent resolution
$$
             L_{h_1,h_2}(p,q;F)
            =\langle h_1(M)u(p),A_F h_2(M)v(q)\rangle .
 \tag{5}
$$
Here and below the argument of a multiplier of $M$ is $\lambda=m^2$. In (5), first choose two fixed polynomials approximating the specified multipliers in an exponentially weighted norm, then take native moment limits of the corresponding marked magnetic smears, then remove the polynomial and mollifier errors. Boundedness of $A_F$ controls both replacements at once, including the terms in which both marked probes are changed. The missing product continuity in a one-leg OS Schwarz argument is exactly what the middle operator supplies. For a middle characteristic use its contraction in place of $B_F$ throughout. Nothing in (5) treats an interacting fourth cumulant as Wick contractions. General bounded operators in (5) provide bounded bilinear forms; a joint mass measure of finite total variation on arbitrary Borel subsets of the product is not needed.

## Conserved tensor from atomic channels

For an atom with $w_m=\eta(\{m\})>0$ use $h_1=h_2=1_{\{m^2\}}/\sqrt{w_m}$ and denote (5) by $L_m$. Equation (4) gives $(\Delta_p-m^2)L_m=(\Delta_q-m^2)L_m=0$ on the displayed time ordering. With $p=x-b/2,\ q=x+b/2$ and fixed $b$, define
$$
 \mathcal T^b_{\mu\nu,m}(x;F)=
 \left[\partial_{p^{(\mu}}\partial_{q^{\nu)}}-
 \frac{\delta_{\mu\nu}}2(\nabla_p\cdot\nabla_q+m^2)\right]L_m(p,q;F).
 \tag{6}
$$
Parentheses average the two index permutations. The derivative with respect to $x$ is $\partial_p+\partial_q$. The product rule gives
$$
 \partial_{x^\mu}\mathcal T^b_{\mu\nu,m}
 =\tfrac12\big[(\Delta_p-m^2)\partial_{q^\nu}
                +(\Delta_q-m^2)\partial_{p^\nu}\big]L_m=0.
 \tag{7}
$$
This is an exact source-free identity on the open set of center positions preserving the strict ordering. It holds for the complete buffered response of the filtered pair, including its connected part, even if the rest of the covariance spectrum is continuous. Each finite sum works. If all atoms are locally finite and their number up to mass $m$ grows subexponentially, one can sum (6) over all these atoms, with locally uniform convergence of all fixed derivatives by the two buffer exponentials. For a Gaussian middle product this normalization gives the usual mass channel in the single-insertion stress. In an interacting law (7) proves no coincident contact or unit open-face charge.

## Bounded diagonal compression on any mass spectrum

There is a second normalization with a uniform bound on the entire marked kernel. Partition $[0,R]$ in the squared mass variable into finitely many intervals of mesh $\epsilon$ and put $E_i=E(I_i)$. Discard the higher tail for now. Instead of normalizing each projected leg to unit channel weight, take both multipliers to be $1_{I_i}$ and sum. The resulting kernel is
$$
 L_{\epsilon,R}=\langle u(p),D_{\epsilon,R}(A_F)v(q)\rangle,\qquad
              D_{\epsilon,R}(A)=\sum_i E_i A E_i .
$$
Orthogonality gives $\|D_{\epsilon,R}(A)\|\le\|A\|$. On the included mass range, replace $M$ by a constant on each cell. The constants commute with the blocks, giving the operator estimate
$$
              \|[M,D_{\epsilon,R}(A)]\|\le2\epsilon\|A\|.
 \tag{8}
$$
The commutator has zero rows and columns on the discarded range. Let $R\to\infty$, $\epsilon\downarrow0$. On compact geometries all marked derivatives are uniformly bounded by (4) and the two-point estimates, and the tails of the corresponding marked vectors tend to zero. Along a common weak subsequence the kernels and all fixed derivatives converge locally, with
$$
                    (\Delta_p-\Delta_q)L=0 .
$$
Indeed the difference is the matrix element of (8). At fixed cuts and compact source boxes, separability of $\mathcal H_1$, smooth tests, and the multilinear bound after (3) allow simultaneous extraction for every magnetic order and every smooth middle source. For characteristic observables without (1) the same argument applies to any prescribed countable family using their contraction bound. Uniqueness of a diffuse weak block limit is not required. Translating the cuts within the strict gaps gives the same prelimit kernels because mass projections commute with the intervening free transfers on $\mathcal H_1$. One may exhaust compact timing configurations with rational choices of cuts.

Use the tensor in (6) with mass term replaced by $(\Delta_p+\Delta_q)L/2$. Its center divergence is
$$
 \tfrac14(\Delta_p-\Delta_q)(\partial_{q^\nu}-\partial_{p^\nu})L=0 .
 \tag{9}
$$
In fact the divergence of the finite-stage kernel on a compact buffer already costs only $C\epsilon\|A_F\|$. These are native point-split spin representatives: implement each finite interval with the polynomial-smeared original magnetic mark on both sides and subtract its actual internal covariance. Equation (9) uses at most three additional ordinary derivatives on the marked test functions. At a fixed mass stage all these tests are smooth and compact and ordinary lattice moment convergence applies. Increasing the finite mass/polynomial stage and shrinking the marked mollifiers slowly gives one actual mesh subsequence for each common limiting hierarchy. For all ordinary source tests at once, use the fixed-order locally finite positive native magnetic moment measures: the compact smoothed marked integrations reduce convergence on a box to local weak convergence of these measures and products of the two-point and spectator measures. The norms of the induced tests may grow with the finite stage, which is held fixed until its errors for the prescribed bounded test norm tend to zero.

A normalization check uses a rigid spatial translation $U(\xi)$ in place of the middle source, with the slab transfer. This is implemented by full-row translation at the original lattice cuts; on the one-field sector $U(\xi)e^{-(t-s)H}$ commutes with $M$ by the Yukawa direct integral. Hence the cell compression preserves its full one-field matrix element in the exhaustion limit. The same holds for its first translation derivative at $\xi=0$ on buffered vectors. This checks the global two-point momentum only. In a Gaussian tangent the compression of a centered ordinary middle magnetic product is finite rank on $\mathcal H_1$: Wick expansion leaves two exterior/spectator cross contractions times scalar spectator pairings. For a rank-one operator $|a\rangle\langle b|$ its compressed matrix element on the diffuse subspace tends to zero. Indeed it is bounded by $\max_i\|E_i a\|\,\max_i\|E_i b\|\sum_i\|E_i u\|\|E_i v\|$ there, and both maxima tend to zero by atomlessness on compact ranges and truncation of tails. Finite rank and then compact operators follow by norm approximation. Thus on a diffuse Gaussian covariance this bounded prescription gives zero against all centered ordinary middle magnetic products, although the actual translation Ward response can be nonzero. Global charge preservation and open-slab conservation alone do not supply its local Ward normalization.

## Unit channel weights on singular mass sets

For comparison use the normalized cell filters $h_i=1_{J_i}/\sqrt{\eta_m(J_i)}$, where $\eta_m$ now denotes the pushforward of $\eta$ under $\lambda=m^2$, $J_i$ can be any Borel subset of an interval $I_i$, and only positive-mass cells are used. In the $i$th copy of (6) use any $\lambda_i\in I_i$ as its squared mass. Equation (4) and (5) show that on a compact buffer the absolute value of its divergence is at most
$$
          C_{h,F}\ \operatorname{diam}(I_i).
$$
Indeed the normalized mark and all its fixed derivatives have uniformly bounded norms, even when its cell weight tends to zero, by the reflected free-mass estimate. Applying $(M-\lambda_i)$ costs at most the cell diameter times the same bound. This applies to each term of (7), and also after further center derivatives. If the chosen sector of the squared-mass measure is singular to Lebesgue measure, exhaust a full-measure null carrier by compact null sets up to null sets. Cover each compact by disjoint intervals with arbitrarily small sum of lengths; take $J_i$ to be its intersection with each interval. The absolute summed divergence tends to zero, with the *unit* channel weights used in the Gaussian stress construction. The covered mass components can exhaust the singular measure also when its closed support is dense in an interval. For an absolutely continuous mass component such interval covers with vanishing total length are unavailable in general. The unit-weight estimate bounds the divergence and its derivatives only; its undifferentiated diagonal sum can still grow with the number of channels. In particular it supplies neither a bounded limiting tensor nor the mixed Ward contact on that singular continuous sector.

The fixed chronological separation, the normalization distinction between the two interval sums, and the absence of an estimate for the unit-weight trace across a general interacting or diffuse spectrum are the remaining restrictions.

## Two magnetic probes in general position

For two separated external magnetic points, the ordering result has a larger geometric domain on the tail-integrable branch. The [rotation theorem under (1)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-rotation-extension.md) gives Euclidean invariance of the *full* magnetic tangent. Keep any fixed source-independent nonzero split $b$ in the stress above. Suppose $x-b/2,\ x+b/2,\ y_1,\ y_2$ form a nondegenerate tetrahedron. Choose a unit vector perpendicular to the plane through $x,y_1,y_2$, with sign giving $n\cdot b>0$. In time coordinate $n\cdot z$ both external points are exactly midway between the two marks, with gap $(n\cdot b)/2$ on each side. One can perturb $n$ slightly to make the two middle times strictly ordered as well. The gaps persist on a neighborhood of the tetrahedron. The bounded middle point operators of the rotation theorem then give (5) for external points there, or one may use smooth sources supported in that neighborhood and the slab bound (3).

Rotations may be used after the fixed-polynomial native moment limit. The polynomial $P(\Delta)$ and radial mollifier implementing each mass bin are invariant under this coordinate change and carry the same scalar spectral normalization. Thus these are the same native candidates, with tensor derivatives transformed covariantly. For atomic filters, their values in an overlap of two choices of ordering agree because the native polynomial sequence converges there in either representation. For the bounded cell prescription the kernels agree at every prelimit polynomial stage. A single subsequence of cell partitions suffices on all tetrahedra in general position: use a countable cover by oriented neighborhoods with strict gaps, the norm bounds and smooth-test separability on each, and diagonal extraction. At fixed $b$, conservation therefore holds for the two-source magnetic response on the entire open set of noncoplanar configurations, including the interacting contribution. This extends the split result beyond any one preassigned time slab. The gap may tend to zero on the coplanar set or as $b\to0$, so these arguments provide no bound on a distribution supported on that hypersurface and no uniform estimate when the two marked spins merge.
