# The cost of removing a common translation of two magnetic spins

The [moving-pair construction](moving-spin-chord.md) realizes the two-source Ward distribution on every smooth joint test after averaging only a common translation along the pair's own direction. The Gaussian width \(\epsilon_a\) in units of the spin separation tends to zero. On every tangent with nonzero regular covariance the following lower bound applies to **any** sequence with that convergence and the same endpoint support property. It also quantifies failure on a fixed product of ordinary magnetic sources, even when their supports are disjoint.

Write \(Q_a(h)\) for the centered lattice stress smeared with \(h\). The support hypothesis is solely about its two-source response. At distinct lattice sites \(p,q\) in physical units,
\[
 \langle Q_a(h) Z_a(p)Z_a(q)\rangle=0
 \quad\text{when }\operatorname{dist}(\{p,q\},\operatorname{supp}h)>\ell_a,
 \qquad \ell_a\longrightarrow0 .
\]
The local score identity in the linked construction gives this exact property. It is a restriction on the representatives and need not hold for a general local stress.

For every \(0<\tau<1/2\) there is a **fixed** compact smooth velocity \(v\) such that along the full given magnetic sequence
\[
 \liminf_{a\to0}\epsilon_a^2\log\|Q_a(e(v))\|_{L^2}\ \ge\ \tau^2/2 .       \tag{1}
\]
Moreover for this same strain there exist **two fixed disjointly supported nonnegative** compact smooth magnetic profiles \(f_*,g_*\) for which
\[
 \limsup_{a\to0}e^{-\tau^2/(2\epsilon_a^2)}
   \big|\langle Q_a(e(v))X_a(f_*)X_a(g_*)\rangle\big|=\infty .              \tag{2}
\]
The pair in (2) can depend on the sequence. The conclusion concerns raw unmodified magnetic smears. The regulated limit remains finite.

## Cost of the rare translations

Choose tiny nonnegative bumps \(f,g\) of positive integral near \(0,e_1\), respectively. Let \(v\) be \(e_1\) on a ball about zero and zero outside a slightly larger concentric ball. Put both radii sufficiently close to \(1/2\). With the bump supports small enough, for all \(|s|\le\tau\), \(y\in\operatorname{supp}f,z\in\operatorname{supp}g\), both \(y+s(z-y)\) and \(z+s(z-y)\) stay a fixed positive distance from the transition annulus of \(v\). The Ward pairing is nonzero since \(v\) takes different constant values at the two supports and the measured nonzero radial Yukawa mixture has strictly negative radial derivative. Choose all margins before the mesh limit. There is also a fixed \(S\) such that \(|s|\ge S\) puts both shifted supports beyond that annulus, uniformly over the bumps, since \(|z-y|\) stays bounded below.

At mesh \(a\) abbreviate \(Q=Q_a(e(v))\) and define the unregulated joint spin sum at shift \(s\) by
\[
 Y_{a,s}=a^6\sum_{p,q} f(p-sr)g(q-sr)Z_a(p)Z_a(q),\qquad r=q-p .
\]
The Gaussian average of its pairing with \(Q\) is exactly the ordinary joint-test regulator of the moving-pair theorem. Write \(g_{\epsilon}\) for the centered scalar Gaussian density of variance \(\epsilon^2\). The average
\(\int g_{\epsilon_a}(s)\langle Q Y_{a,s}\rangle ds\) tends to a number of strictly positive magnitude. Its integrand vanishes identically for \(|s|\le\tau\) and \(|s|\ge S\) at late meshes by the support condition; the two spins in every nonzero summand are separated. For the remaining bounded \(s\), the coefficients define a uniformly bounded family of smooth joint tests on a common compact. In particular \(\|Y_{a,s}\|_2\le C\). To see this expand its square and use positivity of four-spin moments in the original zero-field ferromagnet. Absolute profile weights are bounded by a constant times a product of four copies of one fixed nonnegative compact smooth cutoff. Its magnetic fourth moment stays bounded by [the original window-normalized moment theorem](../input/foundation.md). Cauchy–Schwarz and the Gaussian tail give
\[
 0<c_1\le C\|Q\|_2\,\Pr\{|s|\ge\tau\}
       \le C_\tau\|Q\|_2\,\epsilon_a e^{-\tau^2/(2\epsilon_a^2)}
\]
at every sufficiently late mesh. This proves (1), including a polynomial prefactor for the unlogged bound.

## A single unmodified pair with divergent response

Suppose all fixed smooth products on disjoint support boxes had bounded readings after multiplication by \(e^{-\tau^2/(2\epsilon_a^2)}\). Denote the scaled bilinear form on each box pair by \(B_a\). It is continuous on the Fréchet spaces of smooth profiles supported in the respective closed boxes, with the ordinary \(C^k\) seminorms. Pointwise boundedness gives a common estimate \(|B_a(f_1,g_1)|\le C\|f_1\|_{C^k}\|g_1\|_{C^k}\). Explicitly, for each fixed \(f_1\), uniform boundedness on the second space gives a bound by some integer times some seminorm there. The countable sets of \(f_1\) satisfying each such bound for all meshes and \(g_1\) are closed and cover the first Fréchet space. Baire gives one with nonempty interior. Taking differences and rescaling in that neighborhood supplies the first seminorm. It suffices to apply this on a countable sequence \(a\downarrow0\) with the asserted regulated limit.

For \(|s|\le S\) the tests \(f(p-sr)g(q-sr)\) have bounded derivatives of every fixed order and a common compact support separated from \(p=q\). Use finite smooth partitions in \(p\) and \(q\) of box diameter much less than the minimum separation. Retained products of cutoffs have disjoint support boxes, enlarged slightly if necessary. In each such product expand the smooth joint test on a larger product cube in its Fourier series, multiplying by the two compact cutoffs. The two single-variable \(C^k\) costs are at most polynomial in frequency, and joint Fourier coefficients decay faster than that polynomial times a summable weight, uniformly in \(s\). Complex modes can be separated into real and imaginary parts. The preceding bilinear estimates therefore bound \(e^{-\tau^2/(2\epsilon_a^2)}|\langle QY_{a,s}\rangle|\) uniformly in \(a,s\). The averaged reading would then be \(O(\epsilon_a)\) by the same tail bound, contrary to the nonzero Ward value. This proves (2) for some signed real pair. Each signed smooth compact profile is a difference of two nonnegative smooth profiles in a slight enlargement of its support box, using a cutoff equal to a sufficiently large constant on its support. One of the four disjoint nonnegative pairs still has unbounded scaled response.

This estimate explains why convergence with a vanishing translation width cannot be extended by continuity to unmodified probes for the score representatives. Allowing the two-source kernel to have support between the magnetic points evades the support hypothesis of the lower bound.
