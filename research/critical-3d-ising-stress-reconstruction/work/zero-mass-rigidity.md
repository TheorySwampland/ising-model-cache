# An isolated zero mass in a sparse infinite Ising spectrum

Let an **actual Euclidean-invariant magnetic moment tangent** of the original critical Ising field have covariance
$$
 C=c\delta+w_0G_0+\sum_{j\ge1}w_jG_{m_j},\qquad
 0<m_1<m_2<\cdots,\qquad \sum_{j\ge1}\frac{w_j}{1+m_j^2}<\infty.
$$
Here $c\ge0$, $w_0\ge0$ and every listed positive atom has $w_j>0$. Assume for some $d,\delta>0$
$$
                 m_j\ge d\,j[\log(e+j)]^{1+\delta}.                \tag{1}
$$
Then the **same** magnetic tangent is Gaussian. Consequently the [native contact construction](native-contact-stress.md) gives one shrinking-support sequence of original local spin tensors, with the unit translation Ward identity including coincident magnetic contacts on that subsequence. No later ultraviolet or infrared selection is used. Finite lists are already covered by [finite-spectrum rigidity](finite-spectrum-rigidity.md).

An actual Euclidean-invariant magnetic tangent is available by the [critical selector](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md). Its mass support is undetermined. The new case is $w_0>0$ with infinitely many positive atoms, for which the row-tail integrability used in [positive-gap sparse rigidity](sparse-mass-conservation.md) fails. With a positive mass gap that proof needs only the weaker counting condition $N(M)=o(M)$. Here rotational invariance is required of the whole actual moment hierarchy. The argument below supplies the missing collision estimate and reassembly in the presence of the Coulomb tail.

## Exact compact preparations of a single mass

Let $P_j(t)$ and their truncated Lagrange products be as in [the sparse local resolution](sparse-mass-conservation.md#local-resolution-of-individual-atoms). If the zero mass is present, include $t/m_j^2$ in each positive-mass projector; the zero-mass projector is $\prod_{k\ge1}(1-t/m_k^2)$. All have value $1$ at the selected atom and $0$ at the others. In view of (1) they have zero exponential type in $m$ at $t=m^2$. In particular the convergent applications $P_j(\Delta)$ to separated analytic moments give a Helmholtz solution at each projected leg on the full distinct-point configuration space, including the harmonic equation for $j=0$. This step uses original single-leg OS positivity and analyticity, without the integrable-tail estimate.

We require a quantitative version for truly compact original magnetic tests. Write $a_{j,l}$ for the coefficients of the projector, or of any of its finite truncations. There exist constants with
$$
       |a_{j,l}|\le \frac{C_jD^l}
           {(l!)^2[\log(e+l)]^{2(1+\delta)l}} .                  \tag{2}
$$
Indeed for large $r$, split $\sum_k\log(1+r^2/m_k^2)$ at $k=\sqrt r$. The first part is $O(\sqrt r\log r)$. In the second use $m_k\ge c k(\log r)^{1+\delta}$ and the integral comparison $\sum_{k\ge1}\log(1+(R/k)^2)\le C R$ to obtain $C r/(\log r)^{1+\delta}$. Optimize the positive generating-function bound for the coefficient of $r^{2l}$ at $r=l[\log(e+l)]^{1+\delta}$. Convergent nonzero Lagrange denominators at fixed $j$ are bounded away from zero across truncations. The extra factor $t/m_j^2$ merely shifts the coefficient once, absorbed by increasing $D$.

Put $\epsilon=\delta/2$. There exists a nonnegative radial unit mollifier $\rho$ in the unit ball with
$$
       \|\partial^\alpha\rho\|_1
       \le C^{k+1} k!\,[\log(e+k)]^{(1+\epsilon)k},\qquad k=|\alpha|.
$$
To construct it, in each of three coordinates convolve probability densities uniform on intervals of lengths proportional to $1/[n(\log(e+n))^{1+\epsilon}]$ for $n\ge1$. The independent displacements have a total bounded range. Taking one derivative on each of the first $k$ interval factors costs at most $\prod_{n\le k}2/\ell_n$ in total variation; the remaining factors contain bounded densities and give derivatives of every order. For instance two further uniform factors give a continuous density, ensuring the corresponding $k$th derivative is continuous. Take a three-dimensional product, average over rotations, and rescale the support inside the unit ball. The multinomial and rotational derivative factors are bounded by $C^k$.

For $0<\ell\le1$ write $\rho_\ell(x)=\ell^{-3}\rho(x/\ell)$. The series $P_j(\Delta)\rho_\ell$ converges in $C^\infty$ with unchanged compact support. Equations (2) and the mollifier bound give
$$
 \|P_j(\Delta)\rho_\ell\|_1
 \le C_j\sum_{l\ge0}
       \left[\frac{C\ell^{-2}}{[\log(e+l)]^\delta}\right]^l
 \le \exp\{\exp(C_j\ell^{-2/\delta})\}.                           \tag{3}
$$
For the last estimate take the tail after $l\ge\exp(C'\ell^{-2/\delta})$ as a geometric series and bound all earlier powers by $(1+C\ell^{-2})^l$. Extra fixed derivatives cost only fixed powers in $l,\log(e+l)$ and $\ell^{-1}$; a further fixed derivative converting $L^1$ convergence to uniform convergence gives the stated smooth convergence. For a $\Delta v=m_j^2v$ solution on a ball, radial averaging against $\rho_\ell$ there has value $d_{j,\ell}v$ at the center, with
$$
 d_{j,\ell}=\int\rho_\ell(y)\frac{\sinh(m_j|y|)}{m_j|y|}\,dy\ge1 .
$$
This follows from the radial mean equation; at $m_0=0$ the quotient is one. Therefore
$$
                 g_{j,\ell}=d_{j,\ell}^{-1}P_j(\Delta)\rho_\ell
$$
acts **exactly** like the projected point insertion in every separated cumulant whenever its support ball stays away from other insertions. Indeed the compact mollifier and each truncated differential polynomial can first be integrated by parts against the separated analytic function. The analytic convergence of the filters and the compact $C^\infty$ convergence on the test give the same result, and the mean identity removes the mollifier on the already projected solution. Use disjoint balls when two legs are projected. In the one-field OS space the same test at distance $h>\ell$ from the cut is exactly the atom-$j$ part of the buffered point vector. Its reflected norm is $\sqrt{w_jG_{m_j}(2h)}\le C_j h^{-1/2}$, irrespective of the much larger Euclidean $L^1$ bound (3).

## A finite reflection chain instead of a bounded middle operator

Write $U_{jk}=P_j(\Delta_p)P_k(\Delta_q)U_4(p,q,z,w)$. For each nondegenerate tetrahedron choose a time direction ordering $p,z,w,q$ with minimum gap at least a constant times its absolute triple product divided by its sum of face areas, by the [barycentric construction](sparse-mass-conservation.md#bounds-at-a-collision-and-at-infinity). Let $h$ be a suitably small fixed fraction of this gap, capped by a fixed small constant. Insert the two marks with $g_{j,\ell}$ and $g_{k,\ell}$ for $\ell\asymp h$, and leave cuts between $p,z$ and $w,q$ with all buffers at least $h$. The full four-point expectation of these compact marks and the middle points bounds the cumulant after its three explicit pair subtractions. In this geometry these subtractions cost a fixed power of $1/h$: the noncontact two-point function is bounded by $C h^{-3}$ at distances $\ge h$, and pairing a projected mark with any separated magnetic point gives just its single mass kernel. In particular subtracting the middle pair times the marked pair costs at most $C h^{-4}$.

For the actual middle magnetic pair $B$, use the original row transfer with two middle point mollifiers of radius less than $h/4$ (then let that radius go to zero). At any fixed stage and any integer $n\ge1$, the original transfer matrices satisfy
$$
 |\langle u,Bv\rangle|
 \le \|u\|_{\rm OS}\|v\|_{\rm OS}^{1-1/n}
            \langle v,(B^*B)^n v\rangle^{1/(2n)}.                 \tag{4}
$$
This is Schwarz followed by spectral Hölder for $B^*B$. First apply it with smooth native preparations in the allowed lattice time direction and fixed $n$, then take the given magnetic limit. Finite-mesh shifts of the cuts converge in the smooth tests. Rotation invariance of the limiting magnetic law permits the geometric time direction above. The chain in the last factor consists of $4n$ real middle magnetic marks in reflected and translated copies of the slab and two end preparations given by the translated or reflected $g_{k,\ell}$. Every consecutive chain time and the gaps to the two endpoints are at least $h$ up to absolute constants. The native pairing domination therefore gives a bound in terms of the row
$$
      L(h,n)=1+C\sum_{a=1}^{4n+2} K(c_*a h)
        \le C'[1+h^{-3}+h^{-1}\log(2+n)].                       \tag{5}
$$
Use the standard radial monotonicity, $K(r)\le C r^{-3}$ at small distance from local integrability, and $K(r)\le C/r$ for $r\ge1$. The latter also follows directly by damping the positive mass measure at distance one. There are no diagonal contacts between different chain marks due to the positive gap; the narrow nonnegative point mollifiers preserve the bound. To count Wick pairings, first choose the partners of the two endpoints, using $O((n+1)^2)$ choices and paying at most $C(1+K(c_*h))^2\|g_{k,\ell}\|_1^2$ including the case where they pair to each other. Each remaining matching has weight summed to at most $L(h,n)^{2n}$: choose the first of the remaining points and sum its partner by the common row bound, then repeat. All limits with point insertions at fixed $h,n$ follow from separated moment continuity. Thus
$$
 \langle v,(B^*B)^n v\rangle
 \le C(n+1)^2(1+K(c_*h))^2
                    \|g_{k,\ell}\|_1^2 L(h,n)^{2n}.              \tag{6}
$$

Take $n$ at least $\log(2+\|g_{k,\ell}\|_1)$ and $\log(2+1/h)$, with $\log(2+n)\le C(1+h^{-2/\delta})$ by (3), using $\ell\asymp h$. The power $1/(2n)$ controls the potentially enormous preparation cost in (6). The two actual endpoint OS norms in (4) cost at most $C_{jk}h^{-1}$ together (one can bound each by $\max(1,C_j h^{-1/2})$). Equations (4)–(6) yield
$$
         |U_{jk}(p,q,z,w)|\le C_{jk} h^{-D},\qquad
                 D=\max(4,\,2+2/\delta).                         \tag{7}
$$
No limit $n\to\infty$ at fixed $h$ was taken and the row need not be summable on an infinite chain. It is the logarithmic growth of the true Coulomb row which permits the finite preparation cost to be paid. In the simpler case $m_j\gtrsim j^{1+\delta}$ a fixed Gevrey mollifier makes the first exponential in (3) sufficient, and the row gives the fourth power in (7).

## Reassembly with the massless channel

We detail the adaptations of [the multipole and exchange proof](sparse-mass-conservation.md#exchange-eliminates-the-pole-between-the-two-resolved-legs). Fix noncollinear distinct $q,z,w$. Near each of these punctures, (7) gives $C r^{-D}|\cos\theta|^{-D}$, where $r$ is distance to the puncture and the reference normal is perpendicular to the plane $q,z,w$. Choose $0<e<1/D$ and use the integrability of the $e$th power in angle and the local $L^e$-to-sup estimate for Helmholtz or harmonic solutions on balls in an annulus. The projected function was already analytic across the coplanar set away from collisions. This gives an all-angle $O(r^{-D})$ bound. Thus each pole has a finite sum of irregular spherical multipoles $H_l(\partial)G_{m_j}$ of order $l$ at most some fixed integer depending only on $D$, by the radial Helmholtz equation. At mass zero the two radial solutions are exactly $r^l$ and $r^{-l-1}$. Each $H_l$ is harmonic and homogeneous. Subtracting the finite singular sum extends the remainder smoothly at each puncture, by the spherical Dirichlet argument.

For $p\to\infty$ with other points fixed, the two marks can be represented **exactly** by the fixed compact preparations above, taking $\ell$ smaller than a constant times the minimum distance among $q,z,w$. The original fourth-cumulant crossover bound, integrated against the absolute two compact tests, forces $U_{jk}(p,q,z,w)\to0$ uniformly at infinity. Every fixed Yukawa or Coulomb multipole also decays. The entire Helmholtz solution vanishes by Fourier uniqueness or by the maximum principle; at mass zero the decaying entire harmonic solution vanishes by Liouville's theorem. In particular no unobserved harmonic polynomial at infinity enters the zero-mass channel.

Now the coefficient of the pole at $p=q$ is polynomial in $q$ for fixed $z,w$, for **each** trace-free multipole. In brief, extend the first-leg expansion by distributional derivatives of $G_{m_j}$, and apply $L_j=m_j^2-\Delta$ in the first leg. Away from $z,w$ this is a diagonal differential kernel $A$. Its formal transpose already has trace-free left symbol and maps local $L_j$ solutions to $L_k$ solutions, since applying the two leg equations in opposite orders gives $AL_k=L_jD$ for the diagonal second-leg residual $D$. The [trace-free intertwiner lemma](finite-spectrum-rigidity.md#finite-order-intertwiners-of-helmholtz-equations) is valid also for input or output mass zero in dimension three. It makes the coefficients polynomials. The analytic dependence on distinct triples, including collinear ones, follows as before by determining the finite multipole coefficients from independent evaluations in the nonsingular first leg.

Let $q=Rv$ tend to infinity away from $z,w$. On fixed small annuli about $z$ and $w$ the exact fixed-radius compact preparations for both marked legs and the original crossed-pair bound give a uniform bound, with no degeneracy of viewing direction. Angular integrals on two fixed spheres about each center therefore bound the multipole coefficients there independently of $R$. For each fixed nonzero $b$ with $p=q+b$, choose two smaller disjoint preparation balls. The crossed-pair bound with these two marks as one group and $z,w$ as the other yields $U_{jk}(q+b,q,z,w)\to0$. The terms centered at $z,w$ decay at those positions, including their Coulomb derivatives. An invertible set of $b$ evaluations then forces the polynomial coefficients of the $p=q$ pole to vanish at infinity, hence identically. This removes that pole for every $j,k$.

For the last mass sum one does not need a bounded middle operator. On an open set with $q$ alone beyond a plane, replace the already resolved mark $p$ by its exact small compact smooth preparation, wholly on the opposite side. Together with the two remaining magnetic points $z,w$ it is one OS test vector of finite norm: the reflected sixth moment has disjoint point coordinates and support separated from those of the compact mark. The unprojected one-field point at $q$ has positive buffer. Its partial pure-point projections converge strongly to it. Therefore $\sum_{k\le N}U_{jk}$, including $k=0$ when present, converges pointwise there to $P_j(\Delta_p)U$; the three Wick subtractions obey the same one-leg convergence. If necessary first restrict to a small open set and a fixed $\ell$ leaving all relevant separations. As functions of $p$, the summands lie in the **same finite-dimensional space** of multipoles centered only at $z,w$, with the bound on multipole order in (7) independent of $k$. The pointwise limit on the open set therefore also lies in that space. Separated analytic continuation removes the apparent singularity at $q$ on the entire punctured $p$-space. Repeating with $z$ and $w$ as the reassembled leg removes all singularities. The single projection is now an entire decaying Helmholtz or harmonic solution, hence zero. Finally single-leg OS completeness in $j$ makes $U$ vanish on an open set and then at all separated points. As before the full Ising crossed-pair inequality rules out a fourth-cumulant measure on each collision diagonal even when $c>0$, and the [corrected Lee–Yang fourth-deficit criterion](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md) gives the stated Gaussian tangent and stress construction.

The isolated zero mass is a possibility covered by this theorem; no assertion is made that the selector's spectral measure has an atom at zero, is pure point, or has the spacing in (1).
