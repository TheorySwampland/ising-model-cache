# Conditional momentum on a finite patch with two actual magnetic buffers

An additive assignment of the **true** spatial translation generator can have a nonzero, uniformly bounded magnetic matrix element on a fixed finite patch, with both probes a fixed positive physical distance from the time cut. Here the localization is by conditional prediction of the original row. It gives a comparison for constructing a spin insertion and is different from putting a microscopic cyclic permutation on that patch. Its remaining nonlocality can be seen directly in its row kernel.

## Native form and its additive bound

Use the original stationary infinite-plane row law $\pi$ at time zero, with Hilbert space $L^2(\pi)$. The row process and conditional preparations from the two half-spaces are as in [the plane construction](plane-energy-measure.md). Choose the positive tangential shift $U$ on row observables and put $D=(U-U^{-1})/(2ia)$. Thus $D$ is Hermitian and kills constants. Choose the convention in which its continuum symbol on test profiles is $\xi_i$; reversing shift convention changes its sign. If $u,v$ are the original conditional predictions of two time-separated magnetic probe products on opposite sides, $\langle u,Dv\rangle$ is the full-plane centered relative translation quotient in Hermitian convention. The norms of $u,v,Du,Dv$ are uniformly bounded for fixed smooth magnetic products with native moment bounds. Indeed global translation transports each test profile simultaneously, finite differences fall on smooth tests, and one can use conditional Jensen for the preparations. The statements below use only fixed finite magnetic orders.

Fix a bounded macroscopic patch $P$, for example an open square. Reveal the sites of $P_a$ first in a specified order, then exhaust the rest of the plane. At each reveal let $E_x$ be the increment of the orthogonal projections onto the revealed row sigma-fields. They are mutually orthogonal on the native row space, with sum $I-E_{\rm const}$. For any set of revealed sites define
$$
 \mathcal J_a(S;u,v)=\tfrac12\sum_{x\in S}
       \big(\langle E_xu,E_xDv\rangle+\langle E_xDu,E_xv\rangle\big).
 \tag{1}
$$
One fixed order gives all subsets, so subdivision and gluing are exact. For a partition, the sum of the absolute values is bounded by
$$
 \tfrac12(\|u\|_2\|Dv\|_2+\|Du\|_2\|v\|_2)
$$
by orthogonality and Schwarz. The sum over the plane is exactly $\langle u,Dv\rangle$. These identities are valid on the infinite row by ordinary martingale convergence. For the first patch the answer is independent of the internal or subsequent ordering: writing $\Pi_P=\mathbb E[\,\cdot\mid \sigma(P_a)]-\mathbb E$, (1) is the matrix element of $(\Pi_P D+D\Pi_P)/2$. In the mean-zero magnetic sector the centering of this projection has no effect. This family privileges the initial patch. It specifies compatible refinements once it has been chosen, and does not assert equality of assignments from distinct orderings.

There is also a symmetric two-block choice: average the two orders in which $P$ and its complement are revealed. On the mean-zero row space the coefficient for $P$ becomes the positive contraction $(\Pi_P+I-\Pi_{P^c})/2$, and the coefficient for the complementary block is exactly its complement. Here $\Pi_{P^c}$ is ordinary conditional prediction given the entire complementary row on that space. The first-patch coefficient and the symmetric choice both admit the positive test below.

## Near the face with a strictly positive buffer

Use the [actual microscopic-plane trace subsequence](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/actual-plane-trace.md), with the native row field $S_a(g)=(R/A_R)\sum_y g(ay)\sigma_{0,y}$. Choose a fixed compact smooth real $g$ supported strictly inside $P$, varying in direction $i$, and a second test $f$ whose profile is the continuum Hermitian tangential derivative of $g$. These tests and their derivatives are inside $P$ even after a one-step shift at sufficiently small mesh. The limiting row covariance is a nonzero positive Yukawa mixture, so the squared row norm of its tangential derivative test is strictly positive.

Prepare the two states by reflecting the same type of smooth positive normal smearing, of total mass one and supported on $[h,2h]$, on the two sides of the face, using the profiles $f,g$ respectively. For arbitrarily prescribed small error one can choose $h>0$ **fixed before the lattice limit**, so that $u,v,Du,Dv$ are all within that error in $\limsup L^2(\pi)$ of the corresponding zero-row traces. The original trace approximation proves this for ordinary fields on the same probability space. Conditional Jensen transfers it to the predicted fields. The same approximation holds for tangential derivatives by smooth difference approximation and the trace covariance bound. Consequently all four components left outside the initial patch projection are small. In particular
$$
 |\langle u,Dv\rangle-\mathcal J_a(P;u,v)|
 \le \tfrac12\big(
 \|(I-\Pi_P)u\|\,\|(I-\Pi_P)Dv\|
 +\|(I-\Pi_P)Du\|\,\|(I-\Pi_P)v\|\big)
$$
on this odd sector. The error is quadratic in the four approximation bounds. Meanwhile the full-plane pairing is arbitrarily close to the strictly positive squared derivative norm by the same trace comparison. This gives finite macroscopic area and strictly separated *unmodified* magnetic sources for which the initial-patch form captures arbitrarily close to the entire native momentum response. The choice of $h$ depends on the requested accuracy. No claim of an exact closed-surface identity at an arbitrary prescribed $h$ is used here.

## A positive test at any prescribed macroscopic buffer

Fix any $h>0$, a nonzero tangential wave number $p>0$ in direction $i$, and a nonnegative nonzero smooth normal profile $g_h$ supported in $[h,2h]$. Take a compact smooth envelope $\eta$ of unit spatial $L^2$ norm and let
$$
 f_B(w)=B^{-1}\eta(w/B)e^{ip w_i}, \qquad w\in\mathbb R^2.
$$
For each sufficiently large, but **finite**, physical $B$ choose $P$ to contain the support with a fixed margin. Prepare the reflected pair with this same complex wave packet. Complex tests here abbreviate polarized real magnetic measurements. Write $u$ for its odd upper-half row prediction and take its conjugately paired reflected copy on the other side. Conditional prediction is a contraction, and
$$
 \|\Pi_P u\|\ \ge\ 
        |\langle S_a(f_B),u\rangle|/\|S_a(f_B)\| .
 \tag{2}
$$
The right side uses just an actual mixed bulk/trace two-point function and a native trace two-point function.

To verify that this test works at fixed $h$, the order of estimates is first the actual trace limit for each $B$, then large $B$ only to select a fixed test. For the Yukawa covariance in that limit use $\omega=(|\xi|^2+m^2)^{1/2}$ and $\nu_\xi(dm)=\eta_{\rm mass}(dm)/(2\omega)$. Put $b_h(\omega)=\int g_h(t)e^{-t\omega}dt$. The limits of the row squared norm, of the numerator pairing in (2), and of $\|u\|^2$ are respectively the averages against $|\widehat f_B(\xi)|^2\,d^2\xi$ of
$$
 A_j(\xi)=\int b_h(\omega)^j\,\nu_\xi(dm),\qquad j=0,1,2 .
$$
The last identity uses the original reflection/row Markov formula, so its squared temporal factor corresponds to the actual reflected pair. Use unitary spatial Fourier normalization. All three functions are strictly positive and continuous at $\xi=p e_i$. The trace bound in the pinned note gives $\eta_{\rm mass}([0,M])\le C(1+M)^{1/2}$, so at high mass the defining integrals are uniformly finite on compact momentum sets; near $\xi=0$ they are bounded by $C(1+|\xi|^{-1})$ and at large $|\xi|$ they are bounded. Rapid decay of $\widehat\eta$ then gives convergence of the packet averages to $A_j(pe_i)$ as $B\to\infty$. Also $\lim_{B\to\infty}\limsup_{a\to0}\|(D-p)u\|=0$: at fixed $B$ the derivative passes to the original smooth probe and its reflected norm has weight $|\xi_i-p|^2 A_2(\xi)$. Thus a large finite $B$ gives a strictly positive lower bound in (2), bounded $\|u\|$, and arbitrarily small $\|(D-p)u\|$.

For the initial patch,
$$
 \mathcal J_a(P;u,u)
 \ge p\|\Pi_P u\|^2-\|u\|\,\|(D-p)u\| .
$$
For the symmetric two-block assignment the same inequality holds with $p\|\Pi_Pu\|^2/2$ on the right, since its coefficient is a positive contraction dominating $\Pi_P/2$. Choosing $B$ as above proves a positive lower limit for both constructions. The patch can depend on the fixed buffer and wave number; it does not grow with mesh. This obtains a nonzero flux test on the actual trace subsequence without dividing by a vanishing area overlap or requiring a Gaussian magnetic law.

## Meaning of the localization

The first-patch quantity is exactly computable from conditional predictions on the native spins **inside $P$**, including for the derivatives of the prepared probes. Equivalently its projection pairs two independent copies of the row glued only on $P$: on a finite section the uncentered projection has gluing density $\mathbf1_{s_P=t_P}/\pi_P(s_P)$ relative to the independent copies, with $\pi_P$ the original patch marginal. Subtract one for the centered projection. This replica identity is optional; (1) is already a form on the one native row Hilbert space.

It does not give a local matrix acting on that row. Indeed in the symmetric representation the uncentered projection has kernel $\Omega(s)\Omega(t)\mathbf1_{s_P=t_P}/\pi_P(s_P)$, which can join different exterior configurations. Centering drops out of its anticommutator with $D$. For instance take a periodic section much larger than $P$, choose an $x_i$-varying configuration $t$ with no two-step periodicity on the interior of $P$ and with a change of that coordinate outside $P$, and let $s$ be its one-step global translate. In the kernel of $\Pi_P U+U\Pi_P$ both uncentered projection terms are positive there, while those for the opposite shift vanish by the interior pattern. Thus $(\Pi_P D+D\Pi_P)/2$ has an actual nonzero transition between configurations differing outside $P$. Exact gluing and the separated nonzero test have been achieved at the conditional-prediction level; identifying a strictly local spin insertion with the same buffered matrix elements remains the reconstruction problem.

## A positive-thickness collar captures the entire one-field charge in any open patch

There is a sharper result for a collar of **any fixed positive physical thickness** $d$. Keep the Hilbert space on the *central native row*. For a set of transverse columns $S$, project onto the closed span of
$$
 w_Y=\mathbb E[Y\mid \sigma_0]-\mathbb E Y,
 \qquad \operatorname{supp}Y\subset S\times[0,d],
$$
where the prediction uses the future half. Denote the projection by $\Pi_S^d$. One can take all $L^2$ test functions of the indicated spins. As sites are added these are nested closed subspaces; their orthogonal projection increments give (1) and its variation bound verbatim. The full slab includes the whole central row, so the exhaustive projection is exactly the identity on mean-zero states. The opposite external preparation is represented by normal reflection in the same row Hilbert space. There is no identification of the upper and lower endpoint functions in the ordinary probability space of an entire slab.

Consider a magnetic moment tangent whose **separated reflected two-point function** is a nonzero radial Yukawa mixture with positive tempered mass measure, as on the actual trace subsequence. A bulk contact distribution has no effect on the following argument. No sharp-time trace and no Gaussian higher-point assumption are needed. For a linear magnetic test above time zero its limiting OS inner products factor through the wavefunctions
$$
 \psi_f(\xi,m)=\int_0^\infty e^{-t\omega}\widehat f(t,\xi)\,dt,
 \qquad \omega=(|\xi|^2+m^2)^{1/2},\qquad
 d\mu=\frac{d^2\xi\,d\eta_{\rm mass}(m)}{2\omega},
$$
with spatial Fourier conventions as above. This is just spatial Fourier transformation of the Yukawa kernel at time separation $t+s>0$.

The wavefunctions with $f$ supported in **any** nonempty open box $O\subset P\times(0,d)$ span a dense subspace of the closed one-magnetic space. Indeed for a vector $\psi$ orthogonal to them, the function
$$
 H_\psi(t,w)=\int \overline{\psi(\xi,m)}\,e^{-t\omega+i\xi\cdot w}\,d\mu
$$
vanishes on that box, up to the harmless Fourier sign choice. It is real analytic throughout the connected domain $t>0,w\in\mathbb R^2$: on smaller complex tubes with $|\operatorname{Im}w|<\operatorname{Re}t$ use $|\xi|\le\omega$ and Cauchy–Schwarz. The mass is locally finite, the possible massless $|\xi|^{-1}$ is locally integrable in two spatial dimensions, and exponential damping dominates polynomial growth at infinity, also after differentiating. Analytic uniqueness makes $H_\psi$ vanish throughout the positive half-space, which means $\psi$ is orthogonal to every one-magnetic preparation. This proves the stated density without a cyclicity premise for the full interacting theory.

Consequently, for every fixed linear bulk magnetic preparation $u_a$ with a positive normal buffer, on the indicated tangent one has
$$
 \|(I-\Pi_P^d)u_a\|_2+\|(I-\Pi_P^d)D u_a\|_2\longrightarrow0.
$$
For any accuracy, first choose a *fixed* continuum local linear combination in $O$ approximating the target wavefunction. Its native conditional preparation belongs to $\Pi_P^d$. The squared native prediction distance converges to the squared OS wavefunction distance because it is a finite combination of **reflected bulk magnetic moments** at positive separations. The same argument handles $D u_a$, whose lattice difference passes to the smooth tangential derivative. Local approximants can be different for different accuracies and their ordinary magnetic test norms need not stay bounded.

For arbitrary fixed one-field preparations on opposite sides, and any such first patch, (1) therefore gives
$$
 \mathcal J_a^d(P;u_a,v_a)-\langle u_a,Dv_a\rangle\longrightarrow0 .
$$
In particular this includes any fixed positive time buffers and nonzero full-plane momentum tests, even if the initial patch is horizontally far from both sources. The phenomenon has a precise consequence for a fixed finite partition into $n$ blocks each containing an open patch. In any order the first block receives the whole limiting one-magnetic charge; each later block receives zero, by orthogonality and the vanishing residuals for all four prepared vectors. Giving all block orders equal probability consequently gives every block exactly $1/n$ of the full translation response in this limit. The fraction does not encode area or distance.

Thus the sharp-row finite-patch signal above is not promoted to a geometric tensor by adjoining an arbitrarily thin but fixed physical preparation slab and localizing solely by its predicted Hilbert subspace. Even linear magnetic probes in one small open box suffice to create this loss of positional information in the one-field sector. Strictly local matrices, or estimates that also control the **cost** of preparing these row vectors from each patch, impose additional information absent from the projection.

One such cost can already be measured for linear preparations. Fix a nonzero magnetic OS vector from a compact bulk test $F=\partial_i^j F_0$ at positive times. If a patch box is separated tangentially from its support by distance $D_0\ge1$, any linear test $Y$ there satisfies
$$
 |\langle\psi_F,\psi_Y\rangle|\le C_{F_0,j}D_0^{-1-j}\|Y\|_{L^1}.
$$
In the reflected bulk pairing integrate the derivatives onto the Yukawa kernel. At separation $r\ge D_0$ its order-$j$ derivative for mass $m$ is bounded by $C_j r^{-1-j}(1+mr)^j e^{-mr}$; integrating in the positive tempered mass law is uniformly bounded after extracting $r^{-1-j}$. Thus approximating this nonzero vector within half its norm forces $\|Y\|_1\ge c_{F_0,j}D_0^{1+j}$. Arbitrarily high fixed orders are available by choosing the magnetic probe accordingly. This estimate explains why the unpenalized density statement allows the first patch to claim the entire flux, while a construction with a uniform local test budget can still distinguish physically distant patches.
