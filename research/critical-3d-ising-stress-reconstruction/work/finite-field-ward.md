# Translation Ward response at a finite magnetic source

Fix an actual window-normalized subsequence with magnetic limit \(X\). Take a bounded connected smooth domain \(D\subset\mathbb R^3\), possibly with holes. Let \(V\) be a prescribed real linear family of smooth real functions supported in \(\bar D\). Suppose:

1. Restriction to each nonempty ball \(O\Subset D\) is injective on \(V\).
2. \(V\) is the union of increasing compact absolutely convex sets \(K_j\) in the smooth test topology. Each multiple \(mK_j\) lies in some \(K_{j'}\).

There is **one centered even symmetric tensor of the original spins**, depending on this family and subsequence, for the following experiment. Write \(X_a(J)=b(a)\sum_iJ(ai)\sigma_i\) in the window convention. For every real \(J,f_1,\ldots,f_k\in V\), on the original magnetic subsequence,
\[
 \lim_a\left\langle T_a(e(v))\,e^{X_a(J)}\prod_{\ell=1}^k X_a(f_\ell)\right\rangle
 =
 -\left.\partial_{t_1}\cdots\partial_{t_k}
 \left\langle X\!\left(\operatorname{div}(J_t v)\right)e^{X(J_t)}\right\rangle
 \right|_{t=0},\qquad J_t=J+\sum_{\ell=1}^k t_\ell f_\ell .             \tag{1}
\]
Here \(v\) is any smooth compactly supported velocity, \(e(v)_{ij}=(\partial_i v_j+\partial_j v_i)/2\). The sequence is chosen before the source, its strength, velocities or probes are specified within the family. In each tensor cell only spins in a vanishing physical neighborhood of that cell are used. Overlapping, repeated and sign-changing probes enter with their full ordinary magnetic products. For \(k=0\), dividing by \(Z_a(J)=\langle e^{X_a(J)}\rangle\) gives the derivative of the limiting log partition function under the source transport \(\dot J=-\operatorname{div}(Jv)\). Differentiation also yields the responses of the normalized ensemble. Convergence holds uniformly on each \(K_j\) for all slots at any fixed order and for masks bounded in a fixed sufficiently high smooth norm.

An example is **any single prescribed real smooth envelope \(w\) with support \(\bar D\)**, times all real functions \(H\) analytic on a neighborhood of \(\bar D\). Independent analytic multipliers in all slots are allowed simultaneously. The envelope may change sign and may vanish to infinite order on interior sets. Every open ball in \(D\) contains an open subset where \(w\ne0\), so the analytic identity theorem gives condition 1. For condition 2 use \(w\) times restrictions of holomorphic functions real on \(\bar D\) and bounded by \(j\) on a complex \(1/j\)-neighborhood of \(\bar D\). These sets are absolutely convex and compact in the smooth real topology by the Cauchy estimates and interior normal convergence. Every such real analytic multiplier extends to a complex neighborhood of the compact closure, after shrinking that neighborhood. Increasing \(j\) exhausts their span. Another example is any countable algebraic basis of prescribed smooth profiles for which every nonzero finite combination has support \(\bar D\), exhausted by bounded coefficient cubes. The result applies directly to the original profiles, including a single nonanalytic \(w\) with support \(\bar D\) in (1) at every real field strength.

## The continuum response to an arbitrary mask

First take a ball. For a smooth symmetric mask \(h\), choose the ball center \(o\), set \(d=y-o\), and define
\[
 V_i^h(y)=\int_0^1 h_{ik}(o+sd)d_k\,ds+
 \int_0^1(1-s)d_jd_k(\partial_jh_{ik}-\partial_i h_{jk})(o+sd)\,ds .
\]
For \(h=e(v)\), integrating twice along the segment gives \(V^h(y)=v(y)-v(o)-\Omega(o)d\), where \(\Omega_{ik}=(\partial_kv_i-\partial_iv_k)/2\). Indeed \(d_jd_k\partial_j\partial_k v_i=d_jd_k(2\partial_j h_{ik}-\partial_i h_{jk})\); integrating the first term of the formula for \(V^h\) by parts gives this same second derivative and the initial symmetric gradient. The paths to every point of \(\bar D\) stay in the closed ball.

For the general smooth domain fix \(o\in D\). Cover \(\bar D\) by finitely many interior charts and flattened boundary charts, with convex parameter boxes or half-boxes after restriction to \(\bar D\). In each chart choose an interior point and a fixed piecewise smooth path to it from \(o\) in \(D\). Continue to \(y\) along a straight parameter segment in the chart, mapped back to \(\bar D\). Write \(\gamma\) for the resulting path and replace the preceding expression inside this chart by
\[
 \int_\gamma h_{ij}(x)\,dx_j+
 \int_\gamma (y_j-x_j)(\partial_jh_{ik}-\partial_i h_{jk})(x)\,dx_k .
\]
On a strain, the parenthesized factor equals \(\partial_k\Omega_{ij}\), and integration by parts gives the same rigid remainder on every chart. Combine the charts by a smooth partition of unity near \(\bar D\). For arbitrary masks this gives a smooth \(V^h\) up to the boundary with \(\|V^h\|_{C^1(\bar D)}\le C_D\|h\|_{C^2(\bar D)}\), since the chart segments depend smoothly on \(y\). Only existence of these finitely many local path families is used, so holes in \(D\) are allowed. Boundary chart maps extend smoothly across the boundary; their continuation, or the flat zero extension of \(J V^h\), defines the divergence as a global smooth test. Set
\[
 L(h;J)=-Z(J)^{-1}\langle X(\operatorname{div}(J V^h))e^{X(J)}\rangle,
 \qquad Z(J)=\langle e^{X(J)}\rangle .
\]
This is linear in \(h\), even in \(J\), and zero at \(J=0\). The full Euclidean invariance of the magnetic tangent annihilates the infinitesimal rigid source motion, so \(Z(J)L(e(v);J)\) is the order-zero right side of (1). Differentiation proves the continuum formula for all the words in (1). This differentiation includes the transport of each of the \(f_\ell\) as well as the biased background.

Only the [magnetic input on the original subsequence](../input/foundation.md) enters here. On a fixed compact box the zero-field pairing bound for a real smear gives \(\langle e^{t X_a(g)}\rangle\le \exp(Ct^2\|g\|_\infty^2)\), by majorizing signed moments with the absolute smear and bounding its covariance by that of a fixed smooth nonnegative cutoff. The same holds in the limit. Thus magnetic exponential moments and their fixed finite derivatives converge uniformly on compact smooth families, by the power series tails and compactness; polynomial spectators follow by polarization. Also \(Z(J)\ge1\) on real profiles. On bounded real sets the expectations defining \(L\) and each fixed source derivative are Lipschitz in the involved smears in the uniform norm (use Hölder and the exponential bound). In particular \(C^1\) approximation of every source and direction suffices for the divergence in this formula.

## Recovering a compact family from local linear measurements

Fix one \(K=K_j\) and one nonempty ball \(O\Subset D\). For any continuous linear functional \(l\) on smooth sources, the function \(J\mapsto l(J)\) on \(K\) is a uniform limit of functions
\[
                   J\longmapsto \ell_s(J)=\int_O s(x)J(x)\,dx,
                     \qquad s\in C_c^\infty(O).
\]
Indeed if a real signed measure \(\nu\) on \(K\) annihilates these functions, its smooth barycenter \(J_\nu=\int J\,d\nu(J)\) belongs to \(\|\nu\|K\). This follows by approximation by finite absolutely convex sums in the complete fixed-support smooth space, or by separation of a closed convex set. All local tests annihilate \(J_\nu\); injectivity on \(V\) forces \(J_\nu=0\). Thus \(\nu\) annihilates \(l\) as well. Hahn–Banach separation in \(C(K)\) and its measure dual give the claim. There is no uniform bound on the size of \(s\) as \(O\) shrinks.

Consequently there is a finite-rank linear map \(P_OJ=\sum_\alpha u_\alpha\ell_{s_\alpha}(J)\), with smooth \(u_\alpha\) compactly supported in \(D\), approximating the identity on \(K\) in \(C^1\) to any prescribed accuracy. To see this, first multiply by a cutoff supported just inside \(D\). Uniform flatness at \(\partial D\) follows from the common support and bounded higher derivatives on \(K\), so this costs arbitrarily little in \(C^1\), including the derivative of the cutoff. Approximate the result by local Taylor polynomials on small cubes joined by a smooth partition of unity in \(D\). The finitely many jet coefficients are continuous linear functionals on \(J\), which can now be replaced by local readings in \(O\). The same approximation works on all directions \(f\in K\) because \(P_O\) is linear.

## A lattice reading of the tilted source

For distinct sites \(A=\{i_1,\ldots,i_d\}\) use the original finite-spin observable
\[
 E_A=\frac{\prod_{i\in A}\sigma_i}{2^d\,\mu(\sigma_A\mid\sigma_{A^c})}.
\]
The denominator is evaluated at the observed spins; it is strictly positive and depends only on \(A\) and its Gibbs neighbor shell. Summing over the spins in \(A\) conditionally in the zero-field measure gives exactly
\[
 \langle E_A e^{X_a(J)}\rangle=
 \left(\prod_{i\in A}\sinh(b(a)J(ai))\right)
 \left\langle \exp\!\left(X_a(J)-b(a)\sum_{i\in A}J(ai)\sigma_i\right)\right\rangle .
\]
In particular \(E_A\) is centered for \(d\ge1\) and has parity \((-1)^d\). For \(s_1,\ldots,s_d\) in \(O\) sum this identity over ordered distinct sites with coefficients \((a^3/b(a))^d\prod s_\ell(ai_\ell)\). For fixed \(d\) this gives a local observable whose tilted expectation tends to \(Z(J)\prod_\ell\ell_{s_\ell}(J)\). Indeed \(b(a)\to0\), deleting these \(d\) terms changes the exponential by a relative \(O_d(b(a)\|J\|_\infty)\) on bounded real sets, and the deleted diagonals in the Riemann sum have volume \(O_d(a^3)\). These estimates are uniform on compact test families. They persist on bounded complex parameter disks along any fixed number of directions in \(K\), using absolute exponential bounds for the real parts, hence also for the derivatives at real sources by Cauchy's formula. Positive even degree polynomials without a constant term in the local readings give centered even representatives.

## Assembling one tensor before applying the magnetic field

For completeness the order of the approximations is important. At stage \(n\) work on \(K_n\) with at most \(n\) source derivatives. Approximate \(h\) in \(C^2(\bar D)\) by a finite sum \(\sum_b h_b H_b\), where \(h_b\) is a component jet at a node of \(D\). A smooth partition with Taylor polynomials of degree three, centered at interior nodes a distance \(O(\delta)\) from each partition cell, gives error \(O(\delta^2)\|h\|_{C^4}\) in \(C^2\) on \(\bar D\). This controls \(V^h\) in \(C^1\). Choose the mesh sufficiently fine for the first \(n\) source derivatives, using the preceding uniform expectation bounds. The resulting normalized response is a finite sum \(h_b L(H_b;J)\).

Around each node take a ball \(O_b\Subset D\) of radius at most \(1/n\), and use its own recovery map \(P_b\). Replace \(L(H_b;J)\) by \(L(H_b;P_bJ)\). Derivatives in the directions \(f\) now use \(P_b f\); the \(C^1\) error can be made arbitrarily small on the entire stage for all these directions, after the finitely many masks have been fixed. This function of \(J\) is smooth in finitely many real local readings. Approximate it on their bounded range by an even real polynomial, in the \(C^n\) norm on a symmetric box, subtracting its value at zero. For example cut off smoothly on a larger box, convolve with a narrow Gaussian, and truncate the Taylor series of the resulting entire function on the given box; symmetrization and subtraction preserve convergence since the target is even and zero at zero. The local readings of the direction slots are uniformly bounded at this fixed stage, so the coefficient error can be chosen small enough after the recovery maps have been fixed. The resulting polynomials are implemented by the conditional spin scores above.

Pair every score with its associated mask jet at its node. At finite lattice mesh evaluate these jets by finite differences at the nearest lattice node; assigning the coefficients of the difference stencil to those lattice cells yields a symmetric lattice tensor acting linearly on the mask values. The support of each score at that stage has distance at most \(2/n+O(a)\) from its assigned cells. The continuum target of each polynomial reading carries a factor \(Z(J)\), exactly restoring the unnormalized insertion in (1). Errors in replacing the mask jets are controlled after the coefficients and scores are fixed by the same finite tilted mixed readings and the uniform \(C^4\) mask bound. Taking sufficiently fine lattice thresholds at each stage makes the total errors at most \(1/n\) on its tests and then allows \(n\) to increase along the entire magnetic subsequence. This gives a mixed distribution on arbitrary masks with finite responses \(Z(J)L(h;J)\) and their derivatives; on strains it proves (1).

There is a geometric obstruction to dropping connectedness while keeping the stress on the source support. For example take two positive bumps \(w_1,w_2\) in disjoint closed balls with positive clearance and \(J=t(w_1+w_2)\). Translate the first ball rigidly by a vector along their line of centers and keep the second at rest, with strain zero near both balls. If the tangent has a nonzero regular Yukawa covariance, the cross term in the order-two Ward reading has a strict sign: the projection of every separating chord on the velocity has fixed sign and \(K'(r)<0\). The self terms vanish under rigid translation. Even a test with two copies of the *same* envelope \(w_1+w_2\) therefore forces any correct stress to read a strain in the gap or outside the supports. For chambers in direct contact a common-point construction treats independent profiles as well. [Stress at a common contact point](touching-source-chamber.md)

This construction supplies no bound on the ordinary variance or on the coefficients of the local tensor. Its use of injectivity explains the remaining issue for independent compact smooth sources: profiles that differ only outside a given observation ball produce exactly the same local linear source readings there. A single native stress for all such profiles still requires other information from the spin correlations.
