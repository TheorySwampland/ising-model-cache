# A temporal primitive of the native Ward force

Use the three-dimensional nearest-neighbor critical free state and the exact single-window field $X_a(f)=b(a)\sum_p f(ap)\sigma_p$ in the [foundation](../input/foundation.md). Fix one coordinate $t=x_0$ and write $u=(x_1,x_2)$. There is a single mesh-dependent symmetric tensor of centered spin functions in balls of radii tending to zero with the following one-insertion limit on **every actual magnetic tangent**. The magnetic tests are arbitrary fixed three-dimensional $C_c^\infty$ profiles, including overlaps. All are used unchanged on the original lattice. For varying tensor tests we first allow Schwartz masks $h(t,u)$, compactly supported in $u$, such that for some $\rho>0$
$$
 q_\rho(h)=\sup_u\int_{\mathbb R} e^{\rho|\omega|}
       \sum_{|\alpha|\le1}|\partial_u^\alpha\widehat h(\omega,u)|\,d\omega<\infty ,
 \qquad \widehat h(\omega,u)=\int e^{-i\omega t}h(t,u)\,dt.             \tag{1}
$$
This is a time-strip analytic test class with unrestricted transverse bump functions. The limit is the retarded symmetric primitive (4) below and has unit translation Ward divergence. The same lattice tensor also realizes this limit on every compact smooth tensor test if a common vanishing **time-only** heat width is applied to the tensor mask at the lattice readout. An explicit compact mask with strictly zero bare lattice response and nonzero retarded target distinguishes the two statements.

## Local force before taking a primitive

For $p\in\mathbb Z^3$, let $m_p=\tanh(\beta_c\sum_{q\sim p}\sigma_q)$ and use the signs of the [original conditional spin identity](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md):
$$
 L_{p,\nu}= (\sigma_{p-e_\nu}-\sigma_{p+e_\nu})
       \frac{\sigma_p-m_p}{1-m_p^2},\qquad
 F_{a,\nu}(ap)=\frac{L_{p,\nu}}{2a^4}.                                \tag{2}
$$
The integration measure is $a^3\sum_p$, so the tested coefficient is $1/(2a)$. In particular the sign in (2) is opposite to the centered spin-copy score for a positive translation. Conditional summation at $p$ gives $\langle L_{p,\nu}D\rangle=\langle(\sigma_{p-e_\nu}-\sigma_{p+e_\nu})d_pD\rangle$, where $d_pD$ is the half difference between fixing $\sigma_p=+1$ and $-1$. Thus the mean is zero, and for $D=\prod_i X_a(f_i)$ the mixed force vanishes unless $ap\in\bigcup_i\operatorname{supp} f_i$.

For each external slot put $m_{a,i}(z)=a^{-3}b(a)\langle\sigma_0\prod_{k\ne i}X_a(f_k(\cdot+z))\rangle$. On a fixed compact these have bounded derivatives at every fixed order. In an absolute even-moment pairing the pinned spin costs $O(b(a)\chi_R)$ and the other normalized pairs cost $O(1)$, also for fixed derivatives of the compact profiles. Here $R=1/a$, using integer rounding in susceptibility estimates, and $a^{-3}b(a)^2\chi_R=O(1)$ by window comparison. For odd spin counts the expectation vanishes. Along any magnetic tangent the grid samples of $m_{a,i}$ integrate against a compact smooth replacement for $f_i$ to its true limiting moment, by stationarity and the moment theorem. The derivative bounds and Riemann convergence therefore determine a unique smooth $m_i$ and give $C^k_{\rm loc}$ convergence for every fixed $k$ along this same tangent.

Expanding $d_pD$ at the central site gives $b(a)\sum_i f_i(ap)\prod_{k\ne i}X_a(f_k)$ with an $O_f(b(a)^2)$ error in $L^1$, uniformly there, by expanding in one-site omissions as in the original identity. Multiplying by the bounded difference of neighboring spins and using stationarity for the singletons gives
$$
 \langle F_{a,\nu}(ap)D\rangle
 =-\sum_i f_i(ap)\frac{m_{a,i}(ap+ae_\nu)-m_{a,i}(ap-ae_\nu)}{2a}
    + O_f(a^{-4}b(a)^2).
$$
The error is $O_f(R/\chi_R)=o(1)$ by the critical susceptibility bound $\chi_R\gtrsim R^{4/3}$ used in the [spin-copy derivation](sharp-region-translation.md). This comparison is used only to bound the error. The leading coefficient uses the actual $b(a)$ throughout. Consequently the mixed forces have uniformly bounded integrated absolute value on their common compact support and converge there, uniformly on grid points, to
$$
 F_\nu(t,u;\mathbf f)=-\sum_i f_i(t,u)\partial_\nu m_i(t,u).            \tag{3}
$$
Its action on $h$ is $\sum_i M_n(f_1,\ldots,\partial_\nu(hf_i),\ldots,f_n)$, including the original collisions. The vacuum force is identically zero.

## Symmetric retarded solution and approximation on the time strip

For a compact force in (3), define $I v(t,u)=\int_0^\infty v(t-s,u)\,ds$ and $I^2v(t,u)=\int_0^\infty s v(t-s,u)\,ds$. Set
$$
 T_{0j}=T_{j0}=IF_j,\qquad T_{ij}=0\quad(i,j=1,2),\qquad
 T_{00}=IF_0-\sum_{j=1}^2 \partial_j I^2 F_j.                          \tag{4}
$$
These are smooth mixed responses with at most linear growth in time. They vanish before the magnetic sources. Since $\partial_0 I=1$ and $\partial_0 I^2=I$, one obtains $\sum_\mu\partial_\mu T_{\mu\nu}=F_\nu$ for all three components, including the transverse cancellation in the $\nu=0$ equation. The retarded boundary condition fixes both constants of temporal integration. It selects a preferred axis and orientation. Define $Q_k h(t,u)=\int_0^\infty s^{k-1}h(t+s,u)\,ds$ for $k=1,2$. By duality $T_{00}(h)=F_0(Q_1h)+\sum_j F_j(Q_2\partial_j h)$.

At stage $N$ truncate both integrals in $Q_k$ at $s=N$, with multipliers $H_{k,N}(\omega)=\int_0^N s^{k-1}e^{is\omega}\,ds$. These are bounded continuous functions, including their values at zero. Choose finite real coefficients $c_{k\ell}$ and shifts $|s_{k\ell}|<1/N$ with
$$
 \sup_{\omega} e^{-|\omega|/N}
    \left|\sum_\ell c_{k\ell}e^{is_{k\ell}\omega}-H_{k,N}(\omega)\right|<1/N.
                                                                         \tag{5}
$$
Indeed the weighted small translates span a dense subspace of $C_0(\mathbb R)$. A finite annihilating measure multiplied by $e^{-|\omega|/N}$ has Fourier transform holomorphic for $|\Im s|<1/N$. Vanishing for $|s|<1/N$ on the real line gives vanishing identically, and Fourier uniqueness gives zero measure. Apply density to the weighted $H_{k,N}$ and average the approximation with its conjugate reflection to obtain real coefficients. This realizes also the temporal zero mode and its effect on the retarded tail. No division by a singular Fourier multiplier is required.

For these coefficients let $A_{a,k}v(ap)=\sum_\ell c_{k\ell}v(ap-a[s_{k\ell}/a] e_0)$ with nearest integer brackets. Let $D^a_j$ be the centered transverse difference divided by $2a$. Define the native tensor by (4) with $I,I^2,\partial_j,F$ replaced respectively by $A_{a,1},A_{a,2},D^a_j,F_a$. Use the same formula for both symmetric entries. Each component is a real, centered even function of spins within $1/N+3a$ of its center, irrespective of external order. Fix the two finite sums at each $N$ and write $C_N=1+\sum_{k,\ell}|c_{k\ell}|$. Take $N=N(a)\to\infty$ sufficiently slowly that $a C_N\le1/N$, for example using successively decreasing mesh thresholds. This choice is independent of the magnetic law's subsequence and of the functions being tested.

In the tested lattice mixed moment move all translations and differences onto the mask by summation by parts. Even for a noncompact time mask the mixed sum has finite support at each fixed mesh by (2); equivalently its value can be defined by compact truncation after testing. The signs on $Q_1,Q_2\partial_j$ are exactly the continuum signs above. The rounded shifts and centered difference on the mask cost at most $O(aC_N)$ times a fixed uniform bound for the first two mask derivatives, including the mixed derivatives, on undoing these approximations. By (5) the remaining uniform mask error against each truncated primitive is at most $q_{1/N}(h)/(2\pi N)$. For a fixed mask in (1) this tends to zero. On the common compact force support the omitted tails of $Q_k h$ and $Q_k\partial_j h$ tend uniformly to zero by rapid time decay. The uniform mixed absolute force bound absorbs all these errors. Only the true $Q_k h$ and $Q_k\partial_j h$ remain to pair with the lattice force; (3) and a compact Riemann sum give (4). In particular the same construction and sequence work at all fixed magnetic orders. For Ward tests use derivatives of strip masks with the requisite transverse derivatives also in (1), for example requiring (1) for every transverse derivative at one positive strip width. The limiting distribution (4) itself satisfies its divergence identity on arbitrary smooth compact vector tests.

## A shrinking heat width on the tensor mask and a strict bare-test obstruction

For any $h\in C_c^\infty(\mathbb R^3)$ set $h_N=e^{N^{-2}\partial_t^2}h$. Its Fourier transform acquires $e^{-\omega^2/N^2}$, so $q_{1/N}(h_N)$ is bounded uniformly by $e^{1/4}q_0(h)$. The heat masks are bounded in Schwartz space and tend to $h$ there. Their transverse supports are unchanged. Hence the same rounding bounds and the truncated-primitive estimates apply uniformly, and $Q_k h_N\to Q_k h$ locally uniformly, also after transverse differentiation. With this modified tensor readout the limits equal (4) for the unmodified limiting mask $h$ and the original compact magnetic sources.

The distinction is already seen with two magnetic factors. If the regular covariance $K$ is nonzero, the adopted positive Yukawa representation gives $K'(r)<0$ for $r>0$. Take two nonnegative spacetime bumps $f,g$ oriented left and right in the first transverse coordinate, with a positive gap between their transverse projections. On a transverse patch meeting only $f$, $F_1=-f\partial_1(K*g)$ has a fixed strict sign where $f>0$. A covariance contact contributes zero there. At times later than both supports, $T_{01}=IF_1$ consequently has a fixed nonzero sign on a smaller transverse patch. For pure contact covariance $c\delta$, $c>0$, instead take $g=f=\eta(t)v(u)$ with a transverse bump such that $\partial_1 v^2$ has fixed nonzero sign on a patch. Above the same time cutoff $T_{01}=-c(\int\eta^2)\partial_1 v^2$. The window variance one excludes zero covariance. In either case choose a nonnegative smooth tensor mask for this component, supported in that patch and in a bounded time interval strictly above the magnetic supports. Its retarded target is nonzero. Yet for every sufficiently fine mesh the bare mixed matrix element is identically zero at every site in the mask, since every shifted conditional force in $T_{a,01}$ has its central time outside all magnetic supports. This directly precludes distributional convergence of this native prescription to (4) on unmodified compact tensor masks. Which other native tensor can supply the open response there remains a separate reconstruction question.
