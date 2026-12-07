# All-order Ward reconstruction on analytic bulk sources, and its localization cost

Fix any actual convergent magnetic sequence in the [updated foundation](../input/foundation.md), with $X_a(f)=b(a)\sum_u f(au)\sigma_u$. All finite Schwartz moments converge on that sequence. This note constructs one symmetric, shrinking-support, ordinary spin tensor whose mixed Ward identities hold for all fixed magnetic orders with **unchanged three-dimensional magnetic smears** in the class
$$
 \mathcal A=\left\{f\in\mathcal S(\mathbb R^3):\ \int e^{\tau|p|}|\widehat f(p)|\,dp<\infty
                      \text{ for some }\tau>0\right\}.                             \tag{1}
$$
The tensor variable can be tested by arbitrary compact smooth tensor tests. The magnetic smears can cross the tensor insertion, overlap one another and have different, arbitrarily small analytic scales. Examples include all smooth band-limited Schwartz probes and heat-regularizations of compact smooth volume probes at any fixed positive time. There is also a simultaneous limit on **all** Schwartz magnetic smears when the heat length in their readout tends to zero on a single slow schedule. This second conclusion uses a modified readout with infinite spatial tails. The end of the note proves a failure and a quantitative gain lower bound for using these particular tensor templates on compact magnetic tests without that modification.

## An extension with the prescribed unit charge

Let $C_k$ denote the translation-invariant tempered magnetic cumulants, including their collision terms. For $k\ge2$ one may use the following symmetric connected one-tensor distribution:
$$
 L^{(k)}_{\mu\nu}(x;\mathbf y)=\sum_{i=1}^k
  \big[\partial_\mu G_0(x-y_i)\,\partial_{y_i^\nu}
      +\partial_\nu G_0(x-y_i)\,\partial_{y_i^\mu}
      -\delta_{\mu\nu}\,\nabla G_0(x-y_i)\cdot\nabla_{y_i}\big] C_k(\mathbf y),
 \qquad -\Delta G_0=\delta.                                             \tag{2}
$$
These products are well defined globally. For index $i$ use independent coordinates $y_i$, $x-y_i$ and $y_j-y_i$ for $j\ne i$. The derivative of the translation-invariant cumulant in the original $i$th position is Lebesgue measure in the anchor times a distribution in the external differences; it does not act on the additional coordinate $x-y_i$. Equation (2) uses tensor products in these independent variables. Equivalently in coordinates $x$ and $r_j=y_j-x$ there is a tempered relative distribution $L^{(k)}(0;\mathbf r)$ independent of $x$; the relative variables $r_i$ and $r_j-r_i$ give the same factorization. By the product rule and $-\Delta G_0=\delta$, its $x$-divergence is $-\sum_i\delta(x-y_i)\partial_{y_i^\nu} C_k$. Set the vacuum and odd connected insertions to zero, by spin-flip symmetry.

At $k=2$ we choose the [canonical same-mass kernel](spectral-face.md) for the regular covariance, adding $-c\delta_{\mu\nu}\delta(x-y_1)\delta(x-y_2)$ for the covariance contact as in [the native contact proof](native-contact-stress.md). It gives the same divergence and is tempered. The Yukawa terms have independent external relative variables; on bounded boxes the products of either two first derivatives or $m^2$ times the two kernels have $L^1$ norm bounded by $C/(1+m^2)$, integrable against the mass measure. The same estimate with polynomial spatial weights decaying at infinity gives temperedness. This choice recovers the free mass-diagonal prescription on a Gaussian branch across every magnetic order.

The target mixed tensor at order $n$ is the finite sum
$$
 S_{\mu\nu,I}=\sum_{\varnothing\ne J\subset I}L^{(|J|)}_{\mu\nu}(x;\mathbf y_J)
                                    M_{I\setminus J}(\mathbf y_{I\setminus J}),     \tag{3}
$$
where $M$ are the full original moments and $I$ is the external label set. Summing over the partition block containing each differentiated external slot proves that its divergence is the Ward right side for $M_I$, with the unit coefficient. This is an extension of the closed charge to open tensor data. The higher-order open kernels in (2) are a choice of right inverse for divergence. Cumulants are used only at fixed orders as finite combinations of converging moment measures; no proposed all-order cumulant inequality is used.

## Local spin readouts extracting labelled external slots

For a finite set $U$ of $k$ distinct lattice sites put
$$
 E_U(\sigma)=\frac{\prod_{u\in U}\sigma_u}{2^k p_U(\sigma_U\mid \sigma_{U^c})},
$$
where $p_U$ is the finite-set conditional spin probability in the critical Gibbs state. The denominator is strictly positive, depends on the boundary nearest neighbors and the displayed signs, and at fixed $k$ is uniformly bounded away from zero. Conditional summation gives
$$
 \mathbb E(E_U F)=\mathbb E\left[\prod_{u\in U}d_u F\right],\qquad
 d_u F=(F|_{\sigma_u=1}-F|_{\sigma_u=-1})/2 .
$$
It applies to arbitrary functions of the original spins and allows neighboring marked sites. In particular $E_U$ is centered and depends only on $U$ and its nearest neighbors.

Choose distinct physical offsets $s_1,\ldots,s_k$ in a small ball, and translate by $x$, rounding the center and offsets to the lattice. At every fixed stage the $k$ sites are distinct for all sufficiently fine meshes. For $I=\{1,\ldots,n\}$ and fixed smooth smears the mixed response of $b(a)^{-k}E_U$ tends to
$$
 \sum_{\alpha:\{1,\ldots,k\}\hookrightarrow I}
       \bigg[\prod_{j=1}^k f_{\alpha(j)}(x+s_j)\bigg] M_{I\setminus\mathrm{im}\alpha}.
                                                                            \tag{4}
$$
If $k>n$ it vanishes identically. For details remove all sites of $U$ from every external smear and expand the product. For a nonzero term each site must occur an odd number of times in distinct external slots. Each such occurrence costs $b(a)f_i(au)$. The leading terms use each marked site once. Replacing the remaining external fields by their full values costs $O_{n,k}(b(a))$ at fixed stage, uniformly in the center on compact sets and the selected offsets. Higher multiplicities cost extra factors of $b(a)$. The moment bounds on the original spin field control each spectator product, also after deletion of finitely many spins. For external tests in a bounded sufficiently strong Schwartz seminorm the same bounds hold uniformly. $b(a)\to0$ follows already from the diagonal terms in the variance of the nonnegative window. This proves (4) with the moments of the original magnetic limit, not with Wick spectators. In particular at $n=k=2$ a test supported away from the entire footprint cannot contribute even at finite mesh.

## Approximating all relative Ward kernels at once

For each stage $N$ and even $2\le k\le N$, approximate the relative kernel $L^{(k)}(0;\cdot)$ by finite linear combinations of point evaluations on $k$-tuples of distinct offsets in the ball of radius $1/N$. The topology for this statement is essential. In the Fourier variables $p=(p_1,\ldots,p_k)$ let $F$ denote the Fourier distribution giving the kernel's action on products of Fourier transformed smears (absorb the conventional Fourier signs and constants). Translate the external smears relative to $x$ by the multiplier $e^{ix\cdot\sum_jp_j}$. As $F$ is tempered, there is some finite Schwartz seminorm $q_m$ and constant at this order bounding its action. First convolve $F$ with a compact smooth unit mollifier at a sufficiently small momentum scale: the smoothed $F_N$ is a smooth function of polynomial growth and
$$
 |\langle F_N-F,\varphi\rangle|\le N^{-1}q_{m+1}(\varphi).
$$
This is just the first-order translation estimate on the Schwartz seminorm of the mollified test.

Fix $\tau_N=1/N$ and write $w(p)=e^{-\tau_N|p|}$. The functions $w(p)\exp(i\sum_j s_j\cdot p_j)$ for offset tuples in *any* open set of distinct offsets in the small ball span a dense subspace of $C_0(\mathbb R^{3k})$. Otherwise a finite complex measure annihilates that subspace. After multiplication by $w$ its Fourier transform is analytic in a complex tube of positive width and vanishes on an open set of real arguments, hence identically. Fourier uniqueness and $w>0$ force the measure to vanish. Since $w F_N\in C_0$, there is a finite exponential sum $A_N^{(k)}(p)$ with such offsets and
$$
 |A_N^{(k)}(p)-F_N(p)|\le N^{-1} e^{\tau_N|p|}\qquad (p\in\mathbb R^{3k}).       \tag{5}
$$
Use reality by taking the real part of the physical measure, and symmetrize in the slots. The kernel is already symmetric in the slots, and the operations preserve the error bounds with symmetric mollifiers and seminorms. Six choices suffice for tensor indices. Replace each atomic tuple of the resulting measure by its translated $b(a)^{-k}E_U$, with its real coefficient divided by $k!$, and sum these constructions for all even $k\le N$. This is one native tensor for that stage; its physical support is bounded by $1/N+O(a)$. Formula (4) now builds in the required spectator factors and supplies exactly the combinatorics of (3). The templates use the tangent moments but are independent of the number and placement of the eventual probes.

For every fixed tuple from (1), the right side of (5) integrated against the absolute value of its product Fourier tests is bounded by $C_{\mathbf f}/N$ for all large $N$. The mollification estimate vanishes as well, locally uniformly over the stress center. The bounds also apply after any fixed number of center derivatives of the limiting kernels tested on these smears (use a smaller positive exponential weight). The resulting convergence integrated against a smooth compact tensor test yields all unit Ward contacts (3) with analytic magnetic smears, including when those smears vary in every coordinate across the support of the tensor test.

Replace each fixed-stage formula by its native realization using (4), taking $N$ sufficiently slowly along the given magnetic sequence. To make this choice independent of the probes, unperturbed spectator moment convergence is uniform in bounded balls of a sufficiently strong Schwartz seminorm. Indeed the common moment estimate is multilinear in a fixed continuous seminorm; bounded balls of a strictly stronger weighted $C^j$ seminorm are totally bounded in that seminorm by compact restriction, equicontinuity, and a weighted tail cutoff. The finite slot expansion and rounding in (4) obey bounds on the same kind of external test family. At stage $N$ pay all fixed coefficient sums, enforce distinct native sites, and bound the native difference by $1/N$ on the compact center boxes, all orders through $N$ and the unit balls of such seminorms. At each fixed external order one may use the same sufficiently strong seminorm independent of the current stage: only terms $k\le n$ contribute for that order. Repeated use of a coarser common mesh threshold for the first $N$ orders preserves these estimates. This supplies a single sequence on the original magnetic convergence subsequence, rather than an extraction per analytic test.

There is a further simultaneous statement. Replace each fixed $f\in\mathcal S$ by $f_{\tau_N}=e^{\tau_N^2\Delta}f$ in the **native source readout**. Then
$$
 e^{\tau_N |p|}\prod_i e^{-\tau_N^2|p_i|^2}
      = e^{\tau_N|p|-\tau_N^2|p|^2}\le e^{1/4}.
$$
The same inequalities in (5) and the preceding diagonal apply. Each heat-smoothed $f_{\tau_N}$ tends to $f$ in Schwartz space, uniformly on bounded stronger seminorm balls in any fixed weaker seminorm. Therefore (3) with the *unsmoothed limiting smears* is obtained for every fixed magnetic order, with the same stress, heat length and magnetic subsequence. By the magnetic moment bounds the difference $X_a(f_{\tau_N})-X_a(f)$ itself tends to zero in every finite $L^p$ on that sequence. For this regulated mixed convergence one also has the distributional form on joint compact tests: the preceding product bounds, including weighted derivatives in the external Fourier variables and compact center norm bounds, are continuous in finitely many fixed Schwartz seminorms per slot at each fixed order. Expanding a joint compact smooth test on a larger rectangle into a rapidly summable smooth tensor series with per-slot cutoffs, those fixed seminorms cost a fixed polynomial in the Fourier labels. Termwise convergence plus the summable tails yields the joint distribution statement, applying the same heat smoothing in each magnetic variable.

## A lower bound on the price of removing the magnetic smoothing

For a tangent with nonzero regular Yukawa measure, take a small tensor mask about the origin and smooth nonnegative source bumps near $Re_1$ and $2Re_1$ for large fixed $R$. Choose the $22$ tensor component. At the centers, its canonical two-source value is strictly negative: the two Yukawa gradients are parallel with nonzero product, their transverse components vanish, and the mass-squared term has the same sign. By continuity this remains true in sufficiently small neighborhoods. The compact supports can be taken mutually disjoint and arbitrarily far from the mask. Equation (4) then gives exactly zero for the unmodified source bumps on every sufficiently fine mesh: at $n=2$ only the two-site readout can contribute and it requires one slot to hit each marked site. The canonical target is nonzero.

Let $A_N$ be the total absolute coefficient sum of the continuum two-slot evaluation formula for this tensor component, including the harmless factorial convention. For the heat-smoothed versions the preceding estimates, already before native approximation, give the prescribed nonzero limit for each such fixed triple of bumps. At distance at least $d$ from the support of either source,
$$
 |e^{\tau_N^2\Delta} f(x+s)|\le C_f\tau_N^{-3}e^{-d^2/(4\tau_N^2)}
$$
for all the relevant offsets if $d$ is chosen below the separation from the enlarged mask. Applying this inequality on both source legs gives
$$
 \liminf_{N\to\infty}\tau_N^2\log(1+A_N)\ge d^2/2 .
$$
The same templates work for arbitrarily distant pairs, so the liminf is infinite. The nonzero signal with shrinking heat length uses amplification of the infinite physical tails of the source regularization. A compactly supported approximate identity of vanishing range would still yield exactly zero for these probes. This rules out passing from (1) to arbitrary unchanged compact magnetic smears by continuity for this construction. Controlling that step requires an insertion with a genuine separated response, such as the [buffered bulk faces](compatible-box-charge.md). The conclusions on the analytic source domain and with the specified heat regularization do not require a tensor–tensor norm bound or establish one.
