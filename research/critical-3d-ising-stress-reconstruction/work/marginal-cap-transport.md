# Original spin marginals on a translation cap

Take the critical nearest-neighbor free state, the actual window normalization $X_a(f)=b(a)\sum_x f(ax)\sigma_x$ of the [foundation](../input/foundation.md), $R=1/a$, and $d_a=a^3/b(a)$, so $d_a^2\asymp\chi_R/R^3$. The [one-step regional copy](sharp-region-translation.md) translates the old site read by each output spin in a bounded region $D$ by one fixed unit lattice vector $e$, keeping all other reads fixed. Denote its centered likelihood divided by $a$ by $J_D$. This sign corresponds to a positive translation of the enclosed sources.

There is an exact locally compatible readout of $J_D$ on every finite boundary sample. It gives a quantitative test of how much transport can be obtained by summing these native local marginals along a smooth surface. With a fixed number of well-separated sites in each patch of diameter $b=a\ell$, the true two-source response of the surface sum is given by explicit quadratic spin functions up to $O(a^4/b^6)$. At $b\gg\sqrt a$ the whole sum tends to zero. At the other end, the sum of the exact crossing-bond marginals on an exposed polar cap diverges on suitable ordinary, positive, separated bulk magnetic probes, on every tangent with a nonzero regular covariance. The lower bound is $c\chi_R/R$. No magnetic cumulant is replaced by a Gaussian value in either calculation.

## Marginal score and its quadratic projection

For a patch of sites $B=\{p_1,\ldots,p_k\}$ put $\tau(p)=p+e1_D(ap)$ and write $P_B(s)$ and $P_{\tau,B}(s)$ for the original sign distribution on the patch and that of $(\sigma_{\tau(p_i)})_i$, respectively. Repeated output values in the latter are permitted. Finite energy gives $P_B(s)>0$. The ordinary local even spin function
$$
            J_B=\frac1a\left(\frac{P_{\tau,B}(\sigma_B)}{P_B(\sigma_B)}-1\right)
                =\mathbb E[J_D\mid\sigma_B]                               \tag{1}
$$
follows by testing both sides on every sign pattern. It has mean zero and exactly the regional response on every product of sampled spins. It is the same local function for any other region making the same choices $\tau|_B$. It has the conditional tower property on nested samples. The local function itself depends on the true Ising marginals, including when tested with exterior magnetic sources. The tower property makes no additivity claim for disjoint samples.

For a pair $B=\{p,q\}$ write $G_{pq}=\langle\sigma_p\sigma_q\rangle$ and $g_{pq}=[G_{\tau(p)\tau(q)}-G_{pq}]/a$, with $G_{xx}=1$. The sign marginal has just its constant and pair terms, giving exactly
$$
                     J_B=\frac{g_{pq}}{1-G_{pq}^2}
                                  (\sigma_p\sigma_q-G_{pq}).                \tag{2}
$$
For general sparse $B$, index unordered marked pairs by $i$ and write $O_i=\sigma_p\sigma_q-G_{pq}$. The native Gram matrix $H_{ij}=\langle O_iO_j\rangle$ is positive definite, since the centered pair characters are linearly independent on the full Boolean cube and $P_B$ has full support. Thus
$$
      U_B=\sum_i (H^{-1}g)_i O_i,\qquad \langle(J_B-U_B)O_i\rangle=0        \tag{3}
$$
is its exact least-squares quadratic projection. In particular (3) preserves the transport of every pair *in the patch*, including those on the same side. Its response to any external pair uses the measured four-spin connected pair covariance.

## Sparse sample estimate, including overlapping volume probes

Fix $k$. Assume $|p_i-p_j|\ge c\ell$, $\operatorname{diam}B\le C\ell$, $\ell\to\infty$, and all the projections of the sites on the chosen translation axis $e$ differ by at least $c\ell$. This last condition is for the higher-point difference estimate; generic fixed sparse shapes have it. Write $q_\ell=G(\lfloor c'\ell\rfloor e)$ with $c'>0$ a sufficiently small fixed constant for these geometries. MMS bounds all covariances at the retained separations by $Cq_\ell$, and $q_\ell\le C/\ell$ by infrared. For even $A\subset\{1,\ldots,k\}$ denote its spin moment by $M_A$. The original pairing and separated translation bounds give
$$
       |M_A|\le C_k q_\ell^{|A|/2},\qquad
       |M_{\tau,A}-M_A|\le (C_k/\ell)q_\ell^{|A|/2}.                       \tag{4}
$$
Indeed displace the selected marks one at a time. In their $e$-order each individual step is the difference of two suffix translations. For each strict cut reserve a gap of order $\ell$, as in [the original one-cut matrix moment estimate](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md). The factor for one transfer difference is at most $C/\ell$. All distinct sites in each reflected word remain at distances at least $c'\ell$. The product of its two reflected norms costs $Cq_\ell^{|A|/2}$ by the Ising pairing bound. The bounded number of one-step displacements preserves clearance. This proof uses only the specified axis.

Expand the sign law in Walsh characters $s_A=\prod_{i\in A}s_i$:
$2^kP_B=1+\sum_{A\ne\emptyset}M_A s_A$, with only even $A$. Its nonconstant part is $O(q_\ell)$ uniformly. By (4) and (1), the difference between $J_B$ and $\sum_i g_i O_i$ is $O(q_\ell^2/b)$ in the uniform norm. Also $H=1+O_k(q_\ell)$ (identity matrix plus entrywise error); two different pairs have nonempty symmetric difference. Hence $|H^{-1}g|\le C_k q_\ell/b$. In the centered Walsh expansion of $J_B-U_B$, every coefficient of degree at least four is $O(q_\ell^2/b)$. Orthogonality in (3) improves the remaining degree-two coefficients to $O(q_\ell^3/b)$: the covariance of $s_A$ of degree $\ge4$ with a pair character is $O(q_\ell)$, since their symmetric difference has at least two sites, and $H^{-1}$ is uniformly bounded.

For compact smooth $f,g$, the [native switching inequality](tangential-face.md) bounds the mixed covariance of $s_A$ with $X_a(f)X_a(g)$ by $C_{f,g}d_a^2 q_\ell^{(|A|-2)/2}$ for even $|A|\ge2$. In detail a first crossed pair is selected by switching, a second is forced by odd parity in the remaining local and magnetic groups, and there are exactly two external labels. All other pairs are internal, each costing $O(q_\ell)$. A normalized smooth leg connected to one pinned spin costs $O(d_a)$ by the susceptibility row bound and the actual window comparison. Coincident labels between a source sum and a patch mark are allowed, keeping their labelled multiplicities or first removing the coincident crossed pair. These estimates apply to absolute profile majorants and do not require a gap from the patch. We conclude
$$
 \left|\langle(J_B-U_B)X_a(f)X_a(g)\rangle\right|
       \le C_{k,f,g}\frac{d_a^2 q_\ell^3}{b},\qquad
 \left|\langle J_B X_a(f)X_a(g)\rangle\right|
       \le C_{k,f,g}\frac{d_a^2 q_\ell}{b}.                               \tag{5}
$$
On any compact smooth surface use at most $C b^{-2}$ such patches with bounded real coefficients. This is a sum with one copy score per patch, without an additional area weight. Since $d_a^2\le Ca$ and $q_\ell\le Ca/b$, the total errors and response bounds are $C a^4/b^6$ and $C a^2/b^4$, respectively. These bounds are independent of the placement of the two bulk sources. In particular when $a^{2/3}\ll b\lesssim\sqrt a$ the remaining candidate is an explicit sum (3) tested by the true four-spin pair covariances. Its integrated coefficient and conservation in this range are undetermined.

## A lower bound for exterior transmission and the microscopic polar cap

For four distinct native spins the exact switching identity in three pairings gives
$$
 U_4(p,q,w,z)\ge -2\min\{G_{pq}G_{wz},G_{pw}G_{qz},G_{pz}G_{qw}\}.
$$
Indeed in each pairing the truncation is minus twice its two-point product times a current connection probability; see [the original four-source formula](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md). Subtracting the internal pairing therefore yields the exact determinant lower bound
$$
 \operatorname{Cov}(\sigma_p\sigma_q,\sigma_w\sigma_z)
     \ge |G_{pw}G_{qz}-G_{pz}G_{qw}|.                                      \tag{6}
$$
For nonnegative disjoint bulk profiles away from $p,q$, integration and the triangle inequality give the absolute determinant of the two columns $C_f(p)=\langle\sigma_pX_a(f)\rangle,C_g(p)$ and their values at $q$. Equivalently this is a genuine two-line lower bound even in the presence of the negative connected four-spin cumulant.

Let $D$ be a ball and take the cap around its positive $e$-pole. Each lattice column in direction $e$ whose upper exit is in a sufficiently small fixed cap has a crossing pair $p,p+e$ with $ap\in D$ and $a(p+e)\notin D$. For this pair a positive one-step copy sends both output reads to $p+e$, so (2) is simply
$$
                    J_{\{p,p+e\}}=\frac{\sigma_p\sigma_{p+e}-G(e)}
                                                    {a[1+G(e)]}.             \tag{7}
$$
There are at least $cR^2$ such columns in any fixed smaller cap, by its positive transverse projection area. Choose nonnegative nonzero $f,g$ in separated small balls strictly below and above the pole respectively, the first inside $D$ and the second outside, both buffered from the cap and from the boundary. On any actual tangent with nonzero regular covariance $K$, the functions $C_f(p)/d_a$ and $C_g(p)/d_a$ are grid samples of smooth translates of the profiles, converging locally in $C^1$ to $K*f$ and $K*g$ near this cap. This is the pinned one-field estimate of [the exact force calculation](time-analytic-force.md); a white term has no support on the chosen cap. The positive Yukawa mixture is strictly decreasing in radius. The first convolution is positive and has strictly negative $e$ derivative there, the second is positive with strictly positive derivative. By shrinking the cap there is a common positive lower bound for their Wronskian on its closure. The native one-step determinant in (6) is therefore at least $c a d_a^2$, uniformly, even as the sampled height of the smooth surface is rounded to a lattice column exit. This uses $C^1$ convergence on the chosen subsequence, with no rate relative to $a$ needed.

Consequently the sum of (7) on this cap has mixed response at least $c R^2 d_a^2\asymp c\chi_R/R\gtrsim R^{1/3}$ against the two unchanged exterior-to-the-patch magnetic tests. Every term is centered and every summand has the same nonnegative sign on those tests. The full closed-region Ward charge for the same pair is finite; it is fixed by the actual covariance derivative. Thus local marginalization supplies a surface-element-dependent native signal carrying regular two-source information, yet summing the microscopic marginal scores without a subtraction or renormalization already diverges on buffered supports. This comparison is for the indicated open cap; it does not infer divergence of a signed sum over the whole sphere by discarding the other orientations.

On a flat interface the sign comparison covers the whole face. Apply the same copy to the half-space $p\cdot e\le0$. Its action on cylindrical magnetic products is defined by the read map itself. For compact $f$ buffered below and $g$ buffered above the planar cut, the exact change in their covariance divided by $a$ is a first difference on the smooth $f$ and tends to a finite Ward value. No likelihood on the entire infinite plane is required for this assertion. Every crossing-bond marginal on the plane is (7). On nonnegative separated sources its mixed response is nonnegative by Griffiths, and a fixed disk between the two profiles already has the divergent lower bound. Adding further crossing bonds on this plane cannot repair the sum. Also, directly in the native centered pair kernel $B_a(p,r)=d_a^{-2}\operatorname{Cov}(\sigma_p\sigma_{p+r},X_a(f)X_a(g))$, $B_a(p,0)=0$, whereas (6) gives $B_a(p,\pm e)\ge ca$ in this disk. Its second symmetric physical difference at the coincident mark is therefore at least $c/a$. A uniformly bounded second derivative through that lattice coincidence is unavailable for these genuine exterior tests.

## A measured normalization with a nonzero exterior cap limit

For the ball choose one smooth cap weight $k_0\ge0$ positive on a smaller disk, and the above separated nonnegative reference profiles $f_0,g_0$, with the $e$-projections of their supports strictly ordered. Let $D_a$ be the mixed matrix element of the actual crossing-bond sum (7) with $k_0,f_0,g_0$. Let $V_a$ be the complete closed-region copy charge on $f_0,g_0$. The latter has the exact finite-mesh difference of the two-point function when the inside profile is translated one step. Its limit $V=\int f_0\,\partial_e(K*g_0)>0$ follows from the original covariance. The former satisfies $c\chi_R/R\le D_a\le C\chi_R$, since the two-crossing upper bound for one centered bond is $C d_a^2$ and there are $O(R^2)$ crossings. Hence the original-law coefficient $c_a=V_a/D_a$ is well defined at every sufficiently fine mesh of the tangent and lies between $c/\chi_R$ and $CR/\chi_R$.

On the compact product of the closed cap and the two magnetic supports, form the measure with one atom per boundary crossing and two magnetic lattice sites, at the surface crossing and the two physical source locations. Its mass is the actual mixed kernel of (7) multiplied by $c_a b(a)^2 k_0 f_0g_0$ at those positions. It is nonnegative by Griffiths and its total mass is exactly $V_a$. Thus a single further subsequence gives a nonzero finite measure of mass $V$. In particular the rescaled strictly local crossing bonds give convergent ordinary readouts on $k=k_0h$, $f=f_0v$, $g=g_0w$ for arbitrary independently varying smooth multipliers, and on their joint continuous weight versions, with all three supports mutually separated. This yields original spin transmission in an open surface patch, calibrated by one actual regional Ward charge. Neither its limiting distribution over the reference supports nor the Ward normalization for other source pairs is fixed by positivity. Weak compactness here is for the displayed weighted three-variable measure; it need not bound an unweighted density up to the edges of the supports.
