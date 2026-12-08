# The axial stress test on the odd bonds crossing a single layer

In the nearest-neighbor model a reflected magnetic experiment can be measured by a signed change in the distribution of the **odd crossing bonds of one current**. For the axial four-magnet test the squared norm of this change gives the full magnetic spin-two spectral weight in the small-scale limit. At the pure-power Gaussian endpoint its norm instead decays as the square root of the pair splitting. If the lattice lower decay exponent exceeds one, a variance-one sum of local functions of that pattern has vanishing response to every fixed buffered magnetic pair whenever the diameter of each function is \(o(\sqrt{\log R})\) lattice units at window width \(R\). The coefficients can extend over the entire cut. This loss uses neither Gaussianity nor conformal symmetry.

## An isometry across a nearest-neighbor cut

Start with a finite free box invariant under reflection \(\theta\) in a plane bisecting lattice bonds. Its two halves are mirror copies. Every bond crossing the plane has one endpoint on each of the adjacent rows, with a common transverse label \(e\). Write \(t=\tanh\beta_c\), \(b_e=\sigma_{e,-}\sigma_{e,+}\), and let \(\mu_H\) be the free law of one half with all crossing bonds deleted. For any even polynomial \(F\) in spins strictly on that side and any subset \(S\) of the cut, put
\[
  g(S)=\mu_H(\sigma_S),\qquad g_F(S)=\mu_H(F\sigma_S),
  \qquad \sigma_S=\prod_{e\in S}\sigma_{e,-}.
\]
Expand each gluing factor as \(\cosh\beta_c(1+t b_e)\). On even subsets of the cut define the probability and real amplitude
\[
  \pi(S)=\frac{t^{|S|}g(S)^2}{\sum_U t^{|U|}g(U)^2},\qquad
  L_F(S)=g_F(S)/g(S).
\]
The connected free half graph has \(g(S)>0\) for even \(S\); both numerators vanish on odd subsets by spin flip. The resulting identities are
\[
  \mathbb E_\pi L_F=\langle F\rangle,\qquad
  \mathbb E_\pi[\overline{L_F}L_H]=\langle (\theta\overline F)H\rangle .   \tag{1}
\]
Here \(H\) in the second identity is any other even observable in the same half. Indeed each crossing-bond subset contributes the product of the two indicated half expectations. The even-subgraph expansion on the whole graph has weight proportional to \(t^{|\omega|}\) and constraint \(\partial\omega=\varnothing\). Its crossing set has law \(\pi\); equivalently \(S\) records edges with odd occupation in the zero-source random current. All other current edges have been summed. With centering, the norm of \(L_F-\mathbb E_\pi L_F\) is the maximum response to centered microscopic functions of this cut of variance one. The upper bound is Schwarz, and its normalized representer realizes equality whenever the norm is positive. A before-and-after comparison uses precisely the native vacuum law \(\pi\) in this maximization.

For bond statistics \(N_e=1_{e\in S}\), expansion in the crossing factors also gives
\[
 \mathbb E_\pi\!\left[L_F\prod_{e\in D}N_e\right]
 =\left\langle F\prod_{e\in D}\frac{t(b_e-t)}{1-t^2}\right\rangle       \tag{2}
\]
for sets of distinct bonds \(D\). To select every edge in \(D\), replace \(1+t b_e\) in the expansion by \(t b_e\) there and divide back by the original factor inside the glued spin expectation. Before applying (2), products of cut indicators must have repeated factors reduced by \(N_e^2=N_e\). In particular \(\operatorname{Cov}_\pi(L_F,N_e)=\alpha\langle F;b_e\rangle\), where \(\alpha=t/(1-t^2)\) and the semicolon denotes connected correlation.

## Uniform cost of linear cut statistics

Suppose the axial lower decay exponent \(p_*\) of the [short-range transport discussion](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md) exceeds one. This includes \(p_*=3/2\). There are constants \(c,C>0\) such that every finitely supported real array \(v\) of crossing bonds satisfies
\[
 c\sum_e v_e^2\le \operatorname{Var}_\pi\sum_e v_e N_e
           \ \le\ C\sum_e v_e^2 .                                        \tag{3}
\]
Take the transverse section to be a rectangular free box of even width in one direction and width at least two in the other. Such sections exhaust the infinite model. Constants do not depend on the box or the location of the array.

For the upper bound choose \(1<q<p_*\). The definition of the liminf and the axial comparison \(G(x)\le G(\|x\|_\infty e_1)\) imply \(G(x)\le C_q(1+|x|)^{-q}\) in infinite volume. Free finite-volume correlations are dominated by these by bond monotonicity. For distinct bonds (2) gives \(\operatorname{Cov}_\pi(N_e,N_f)=\alpha^2\langle b_e;b_f\rangle\). The ferromagnetic four-spin pairing bound leaves the two crossed products after subtracting the internal pairing. Their upper bound is \(C_q(1+|e-f|)^{-2q}\). The sum over a two-dimensional row is uniformly bounded; the diagonal indicator variance is at most one. This proves the upper bound by the row-sum estimate. The axial comparison is Proposition 4.2 in [Aizenman–Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and φ⁴ models*](https://www.ihes.fr/~duminil/publi/20194dising.pdf#page=21).

The lower bound uses only the nearest-neighbor graph and \(0<t<1\). Match transverse labels in adjacent pairs \((e,f)\) along the even-width coordinate. Toggle the four edges of the elementary plaquette straddling the plane through each such pair in the even subgraph. The toggles preserve the source constraint and have disjoint supports. Conditional on their joint orbit, the choices of toggle are independent since the weight is \(t^{|\omega|}\). Both choices have conditional probability at least \(\eta=t^4/(1+t^4)\). Write \(s_e=1-2N_e\). The conditional variance of the sum in (3) is at least
\[
             \eta(1-\eta)\sum_{(e,f)} (v_es_e+v_fs_f)^2 .
\]
The squares on the right are invariant on the orbit. A second straddling plaquette through \(e\) in the perpendicular transverse direction misses \(f\) and reverses \(s_es_f\); the same bounded weight ratio gives each relative sign probability at least \(\eta\) in the full law. Thus the mean of each square is at least \(2\eta(v_e^2+v_f^2)\). This proves (3) also for arrays of alternating signs. These elementary plaquette moves and the two-dimensional summation explicitly retain the geometry of the original cut.

It follows from (2)–(3) that the squared norm of the projection of the centered amplitude onto the span of the centered \(N_e\) lies between
\[
       \frac{\alpha^2}{C}\sum_e |\langle F;b_e\rangle|^2
       \quad\text{and}\quad
       \frac{\alpha^2}{c}\sum_e |\langle F;b_e\rangle|^2.              \tag{4}
\]
Indeed the response to a linear cut statistic is \(\alpha\sum_e v_e\langle F;b_e\rangle\); maximize its square over arrays of cost one. Formula (4) holds uniformly for arrays depending on the mesh and includes the full spatial pattern on the cut.

## What every fixed microscopic range loses

In fact for \(p_*>1\) **every additive statistic of parity patterns of fixed lattice diameter** loses its response to a buffered quadratic magnetic experiment in the continuum limit, even after optimal normalization by the cut variance. The claim allows arbitrary spatial coefficients, which may change with the mesh. Work in symmetric free boxes of sufficiently large transverse widths, including all tested cut bonds. Infinite-volume bounds for any finite array follow by exhaustion, using (2) for convergence of its moments. Fix a lattice diameter \(D\). Expand each local function multilinearly in the \(N_e\), combine identical monomials, and discard constants. Write the resulting statistic as \(V=\sum_T v_T N_T\), \(N_T=\prod_{e\in T}N_e\), where \(T\ne\varnothing\) and \(\operatorname{diam}(T)\le D\). There are finitely many shapes up to translation. Then
\[
   c_D\sum_T |v_T|^2\le \operatorname{Var}_\pi V
                                \le C_D\sum_T |v_T|^2 .                 \tag{5}
\]

For the upper bound, the covariance of two separated cut monomials is, by (2), a fixed linear combination of truncated spin correlations between local even words in the corresponding neighborhoods. For disjoint even sets \(A,B\) the switching identity expresses their covariance as \(G(A\cup B)\) times the probability under currents with sources \(A\cup B,\varnothing\) that some union component has an odd number of \(A\)-marks. Here \(G(U)=\langle\sigma_U\rangle\). On this event every pairing of the marked sites formed by paths in the parity subgraph of the *first* current must include at least two cross pairs. Each path lies in one union component, odd \(A\)-count forces a cross pair, and the total number of cross pairs is even.

For completeness, the total first-current weight, divided by the sourceless partition sum, with any particular canonical endpoint pairing is bounded by the product of the corresponding two-point functions. Its parity graph is weighted by \(t^{|\omega|}\) with the prescribed boundary. Starting at the least remaining source in a fixed order, walk along the first available occupied incident edge until hitting another remaining source. Erase each traversed edge and the earlier tested absent edges. Internal parity ensures the walk cannot stop prematurely. Given the recorded path, the remaining parity graph has the remaining source set in the graph with all recorded edges erased. The normalized path weight is the product of its occupied edge weights times the ratio of sourceless even-subgraph partition sums of the reduced and original graphs. Weights of allowed paths between the specified two endpoints sum to at most their two-point function: applying the same walk to just these two sources allows every one of these paths with the same weight. Iterate, using ferromagnetic bond monotonicity for each reduced-graph two-point function. Summing over pairings that have at least two cross pairs gives a bound \(C_{|A|,|B|}\max_{i\in A,j\in B}G(i-j)^2\); empty words contribute zero. For \(A\) consisting of two buffered magnetic slots, both slots must connect across. This argument uses the original four-source or multisource weights before estimating the two paths. For translated fixed neighborhoods the resulting covariance bound is summable on the plane just as in (3). Overlapping supports give only finitely many terms with bounded covariance. This proves the upper bound of (5).

The lower bound follows from the parity-block argument below (7a). For fixed range the change from cut signs to indicators and its inverse have bounded coefficient norms after constants are discarded. Indeed a nonempty subset has only a bounded number of supersets of diameter at most \(D\), and each monomial expands into a bounded number of subsets, with both bounds depending only on \(D\). This proves (5) in the indicator basis as well.

Now let \(R=1/a\), let \(b(a)\) be the original magnetic normalization, and set \(c_R=b(a)R^3\). From the window variance in [the foundation](../input/foundation.md),
\[
                 c_R^2\, G(\lfloor\delta R\rfloor e_1)\le C_\delta
                        \qquad(\delta>0).                                \tag{6}
\]
Indeed \(c_R^{-2}\asymp R^{-3}\sum_{|x|_\infty\le R}G(x)\); a fixed positive fraction depending on \(\delta\) of these sites have \(\ell^1\) distance at most \(\min(\delta,1)R\) and MMS monotonicity bounds their correlations below by the axial value. Fix a quadratic \(F=X_a(f)X_a(g)\) for two smooth volume sources supported in a bounded region strictly on one side with physical clearance from the cut. Formula (2) and the two-cross-pair estimate bound \(|\operatorname{Cov}_\pi(L_F,N_T)|\) by \(C_{f,g,D}c_R^2 G(\lfloor s_T\rfloor e_1)^2\). Here one may take \(s_T\) to be the minimum lattice sup-distance between either source support and either adjacent row endpoint of any bond of \(T\), up to harmless rounding. Terms with coincident magnetic slots give zero covariance. On the part of the plane within \(O(R)\) of the projected supports we have \(s_T\ge\delta R\) for some \(\delta>0\); beyond a sufficiently large multiple of \(R\) it grows at least linearly with transverse distance to a fixed origin. Use (6) to pay for one power of \(G\) and bound the other by \(C(1+s_T)^{-q}\). Counting sites in the plane gives
\[
       \sum_{T:\,\operatorname{diam}T\le D,\ T\ne\varnothing}
                 |\operatorname{Cov}_\pi(L_F,N_T)|^2
                            \le C_{f,g,D,q}\, R^{2-2q},
                   \qquad 1<q<p_* .                                     \tag{7}
\]
By (5) the maximum connected response over all such additive statistics of variance at most one is \(O_{f,g,D,q}(R^{1-q})\). The rate concerns each fixed buffered pair (or finite linear combination) and its fixed smooth test functions. The bound holds on the entire mesh sequence. No assumption on the Gaussianity or conformal symmetry of a magnetic tangent enters this loss. The estimate is uniform over the whole cut in sufficiently large free boxes and also passes to the infinite cut for finite arrays.

The range can grow with the mesh. A more quantitative version, in the Walsh basis of cut signs \(s_e=1-2N_e\), is
\[
  |\operatorname{Cov}_\pi(L_F,V)|\le C_{f,g,q}\exp[C(1+D)^2]\,
          R^{1-q}\sqrt{\operatorname{Var}_\pi V},                        \tag{7a}
\]
for \(D=o(R)\) and boxes of transverse widths at least \(16(D+1)\). Here \(C\) can be taken independent of \(D,R,F\); the fixed support clearance and its rounding enter the prefactor and the sufficiently large mesh scale. In particular every \(D=o(\sqrt{\log R})\) still loses the signal. For a fixed \(q>1\) so does \(D\le c_{q,\beta_c}\sqrt{\log R}\) with a sufficiently small positive constant.

To see the lower norm bound with explicit dependence, write \(V=\sum_T w_T s_T\) up to a constant, where \(s_T=\prod_{e\in T}s_e\). Tile the finite cut by rectangles of side lengths between \(L=8(D+1)\) and \(2L\), merging small terminal intervals. Round \(D\) up to an integer. Enlarge each tile on the cut by \(2D+2\) in each direction, clipping at the section sides, and color the tiles by their two indices modulo four. Enlarged tiles of one color have mutual distance greater than \(D\). In each enlarged tile with \(n\asymp(1+D)^2\) sites take any transverse nearest-neighbor spanning tree. The straddling plaquettes for its edges generate all even sign flips of the \(n\) crossing bonds, since the mod-two incidence map of the tree is bijective onto even subsets. Their products toggle at most \(4(n-1)\) edges of the full parity graph. On every orbit the resulting law of cut signs therefore dominates the uniform law of its parity class with density at least \(t^{4(n-1)}\). Choices on distinct tiles of this color factor conditionally on the orbit.

Distinct nonconstant Walsh characters of degree at most \((2D+1)^2<n/2\) are orthonormal on each such uniform parity class. Indeed two characters agree up to sign only when identical or complementary. Assign each nonempty \(T\) to the tile of its lexicographically first site. After fixing the exterior signs of the enlarged tile, the coefficient of its assigned \(s_T\) equals exactly \(w_T\). Any other term agreeing there would have to contain both the anchor and a site outside the enlarged tile, exceeding range \(D\). No term meets two enlarged tiles of the same color. Use the lower density bound in the infimum over constants defining conditional variance and then Walsh orthogonality. Summing over the color classes gives
\[
            \operatorname{Var}_\pi V\ge e^{-C(1+D)^2}\sum_T |w_T|^2 .
\]
The dual correlation bound has the same exponential dependence. By (2) the Walsh character \(s_T\) inserts the physical factor \(\prod_{e\in T}(1-t b_e)/(1+t b_e)=\exp(-2\beta_c\sum_{e\in T} b_e)\). The sum of the absolute spin-monomial coefficients of this factor is at most \(e^{2\beta_c|T|}\). In the preceding path estimate for two external slots \(p,q\) versus an even local set \(A\), start the canonical walk at \(p\); on the switching event it must end at some \(u\in A\). Start the next walk at \(q\); it ends at \(v\in A\setminus\{u\}\). The untested spin moment on the residual graph is at most one. The resulting covariance bound uses only \(|A|(|A|-1)\) choices, with product \(G(p-u)G(q-v)\). There are at most \(2^{(2D+1)^2}\) shapes per anchor. Thus the squared-sum bound (7) in the Walsh basis costs at most \(e^{C(1+D)^2}\) times the previous spatial integral, whose buffer and far-tail estimates are uniform for \(D=o(R)\). Duality with the variance lower bound proves (7a). This restriction concerns the lattice diameter of each pattern; the linear combination may cover the whole cut.

## The protected channel and the Gaussian endpoint

On a contact-free conformal radial magnetic tangent with \(K(x)=A|x|^{-2\Delta}\), \(1/2<\Delta<3/2\), let \(r=2^{-k}r_0\), and use the 108 positive quadrature weights, signed angular factors and the odd central-inversion subtraction of [the finite axial test](axial-current-contrast.md). Both members of the reflected experiment are prepared with inner radius \(r\), so its norm is \(\widetilde m_{2k}\): radial contraction for \(k\) steps acts on each copy. To use a native bond-reflection plane, set \(q=e_3\) and map the unit ball to a half-space by
\[
       C(x)=\frac{x-q}{|x-q|^2}+\frac q2 .
\]
The unit sphere maps to the plane perpendicular to \(q\) through the origin and Kelvin reflection becomes reflection in this plane. Move each inner label to \(C(x)\) with weight \(|x-q|^{-2\Delta}\), retaining the original pair prefactor \(r^{2\Delta-4}\). At fixed \(r\) these transformed pairs have positive internal separation and clearance from the cut. Use ordinary smooth volume smears, followed by their point limits, and realize the plane by the midpoint of two adjacent lattice rows. Center the finite-volume experiment \(F_{r,a}\) by its full-box magnetic expectation. The limiting mean before this centering is zero by the original antipodal subtraction. The reflected magnetic covariance of the resulting observable at fixed \(r\) converges to the stated radial norm by magnetic covariance and ordinary moment convergence. If the tangent is a pure-power Gaussian field, the Cayley calculation uses Wick's formula and the two-point inversion law alone.

In detail the limits below take free boxes to infinite volume for each fixed mesh \(a\) and smooth test, then the given magnetic subsequence, then the shrinking endpoint smears, before taking \(k\to\infty\). Boxes symmetric about the chosen bond plane give the same critical free limit. The normalization of the magnets is always the original window normalization. By (1),
\[
 \lim_{k\to\infty}\lim_{\rm stages}
      \|L_{F_{r,a}}-\mathbb E_\pi L_{F_{r,a}}\|_{L^2(\pi)}^2
               =\lim_{k\to\infty}\widetilde m_{2k}=p,                  \tag{8}
\]
the squared weight of the coupled spin-two primary in the normalization of the axial test. Only the norm needs a limit; the cut configurations live on different lattices. The variational bound is uniform even on statistics which inspect an increasing number of microscopic crossing bonds.

On a pure-power Gaussian tangent the Wick expansion from the axial test with \(h=r^2\) gives, at fixed small \(r\),
\[
  \lim_{\rm stages}\|L_{F_{r,a}}-\mathbb E_\pi L_{F_{r,a}}\|^2
     =\frac{64A^2}{75}\Delta^2(\Delta+1)\,r^{4\Delta-2}
                  +O_{A,\Delta}(r^{4\Delta+2}).                         \tag{9}
\]
In particular at \(\Delta=3/4\) the maximum response to **all** native cut statistics of unit variance is \(A\sqrt{21}/5\,r^{1/2}+O_A(r^{9/2})\).

On a conformal branch with \(p_*>1\), if \(p>0\), (7)–(8) together locate the signal more sharply. At every fixed split and every fixed endpoint smearing, the norm of the projection onto **all additive fixed-range microscopic parity statistics** goes to zero with the mesh. After the endpoint smears and split shrink, the squared norm in the orthogonal complement tends to \(p\), for every fixed range bound. Thus any native cut statistic that carries a nonvanishing normalized protected response cannot be built out of monomials with lattice diameter uniformly \(o(\sqrt{\log R})\), by (7a) at fixed experimental resolution. The statement allows submacroscopic physical diameters; it does not supply a lower bound on \(p\) or exclude the axial endpoint. The comparison separates two distinct estimates at that endpoint: vanishing of every fixed-range additive response follows from finite plaquette toggles and planar summability, while vanishing of the optimal arbitrary cut response in (9) uses the Gaussian magnetic law.
