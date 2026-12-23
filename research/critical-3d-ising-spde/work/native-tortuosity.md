# Native backbone crossings at a growing spatial resolution

2026-11-30. The zero-field Langevin response and a single sourced Ising current have exactly the same law for the two roots. Their spatial ranges can nevertheless be distinguished even after retaining only occupied boxes of diverging lattice width. On the branch \(p_*=1\), Gaussianization would also force an explicit violation of the Aizenman–Burchard straight-crossing estimate for a macroscopically long piece of the *original odd-edge backbone*. Both conclusions quantify what a comparison of the two microscopic representations would have to overcome.

## Spatial capacity of the original path

Use the [fixed compact positive probe](../input/problem.md) with variance-one coefficients \(a_x\), \(F=Ga\), \(g_R=\chi_R/R^3\), and \(D_R=3-\mu Y_R^4\). On a finite free box take the root pair with probability proportional to \(a_xa_yG_\Lambda(x,y)\). In one experiment take the complete source component \(S\) of the odd edges of a single current with these roots; let \(N_R\) denote this law. In the other take the visited vertex set \(V\) of the [positive Langevin response](langevin-response.md), normalized by its own total mass; denote this law by \(L_R\). Its two-point identity gives the same pair distribution, including repetitions. At any fixed \(R\) all finite-box assertions below are made in sufficiently large free boxes before increasing \(R\). Equivalently one can take the resulting upper or lower limits; the native bound itself uses only local approximants or the previously constructed complete free-exhaustion record. [Native record localization](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md)

For a compact set \(E\) in rescaled Euclidean coordinates put
\[
 \mathcal C_{s,\delta}(E)=
 \left[\inf_{\nu\in\mathcal P(E)}
    \iint(\delta\vee|x-y|)^{-s}\,d\nu(x)d\nu(y)\right]^{-1}
\]
and set the empty capacity to zero. Euclidean and maximum distance give equivalent quantities with fixed constants. For fixed \(p_*<s<3/2\), take running records of \((1+n)^sG(ne_1)\), with \(R=\lfloor n/M\rfloor\) for sufficiently large fixed \(M\). The MMS comparisons and shell summation give \(g_R\asymp G(ne_1)\) and
\[
 G(x-y)\le C_s g_R\big[R/(1+|x-y|)\big]^s,\qquad F_x\ge c\sqrt{g_R}
 \tag{1}
\]
on any prescribed collection of bounded macroscopic windows fitting inside the record margin. The second bound follows by summing the physical source against \(G(x-y)\ge G(ne_1)\) there. The same lower bound holds on a fixed positive plateau of the probe at arbitrary scales, by the volume overlap and fixed-ratio susceptibility comparison. [Strict axial records and the exterior test window](response-intersection.md)

The native comparison is
\[
 \mathbb E_{N_R}\mathcal C_{s,1/R}((S\cap RQ)/R)\le C D_R .           \tag{2}
\]
Here \(Q\) is any fixed window to which (1) applies. Indeed, on a finite graph with normalized source the native-capacity theorem bounds \(\mathbb E\sup_{e\ge0,\ {\rm supp}(e)\subset S}(e\cdot F_\Lambda)^2/(e^\top G_\Lambda e)\) by \(2D_{R,\Lambda}\). It proves this with *one* native odd component, sampled independently of an auxiliary sourced-plus-vacuum component used to bound its hitting probability. Testing on any probability charge supported inside the window gives (2) by (1), volume monotonicity, and convergence of its finitely many source potentials for each fixed \(R\). With only the ordinary three-dimensional infrared bound \(G(z)\le C/(1+|z|)\), the same proof gives
\[
 \mathbb E_{N_R}\mathcal C_{1,1/R}((S\cap RQ)/R)
       \le C D_R/x_R,\qquad x_R=\chi_R/R^2,                           \tag{3}
\]
when \(F\ge c\sqrt{g_R}\) in this window. [Native capacity inequality (2.7)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md) · [Critical infrared bound](https://arxiv.org/html/2404.05700v2)

## What mesoscopic observation loses

Tile the lattice by disjoint cubes of integer side \(m\), and retain the rescaled centers of those cubes that meet \(S\cap RQ\). Call this set \(P_m(S;Q)\). Suppose that from each such meeting vertex a path in \(S\) reaches maximum-norm distance \(m\). This holds when all roots are a fixed macroscopic distance outside \(Q\) and \(m=o(R)\), or whenever \(S\) has diameter more than \(2m\). If \(Q^+\) is any fixed positive enlargement of \(Q\), then
\[
 \mathcal C_{s,m/R}(P_m(S;Q))
       \le C_s h_s(m)\,\mathcal C_{s,1/R}((S\cap RQ^+)/R),
 \quad h_1(m)=1+\log m,\quad h_s(m)=m^{s-1}\ (s>1).                 \tag{4}
\]
To prove it, replace each unit of charge at a retained center by equal mass on \(m\) vertices of \(S\), one on each successive lattice shell about its meeting vertex, taken along the local path. These vertices stay in \(RQ^+\). For every lattice point \(y\), the inverse-power sum against this local probability is at most
\[
 \frac{C_s}{m}\sum_{j=0}^{m}(1+j)^{-s}
 \le C_s m^{-s}h_s(m).
\]
Indeed the distance to a shell point is at least the difference between its radial index and the radius of \(y\). This controls the full interaction of any two local replacement measures whose centers are within \(10m\) of one another. Beyond \(10m\) all distances are comparable to the original center distance, at a fixed change of this constant if necessary. Integrate over the original charges and take the infimum. The same proof bounds the capacity of the linearly interpolated path at cutoff \(m/R\) because projection onto centers moves points by at most \(C m/R\). The loss in (4) uses the connectivity of the actual range.

There is an observable difference between the two actual root experiments. On strict records with \(\max(1,p_*)<s<3/2\), choose the exterior cube \(Q\) in the [response intersection estimate](response-intersection.md). That estimate, by its single-range capacity conclusion with exponent between \(s\) and \(3-s\), gives \(L_R(\mathcal C_{s,1/R}((V\cap RQ)/R)>c)>c\). Enlarging the kernel cutoff decreases energy, and moving to an occupied center changes the cutoff kernel by at most a constant factor. Together with (2)–(4) this yields a common, deterministic coarse detector \(E_m\) such that
\[
 L_R(E_m)\ge c,\qquad N_R(E_m)\le C_s m^{s-1}D_R,\qquad
 E_m=\{\mathcal C_{s,m/R}(P_m(\cdot;Q))>c_0\}.                       \tag{5}
\]
In particular for \(1\ll m=o(R)\) with \(m^{s-1}D_R\to0\), data processing for the binary detector gives a lower bound \(c\log[1/(m^{s-1}D_R)]-C_s\) on the relative entropy of the coarse response law with respect to the coarse native law. The assertion allows infinite relative entropy. It also applies after adjoining the common roots. Hence the obstruction persists for a coupling constrained to match the two roots. Indeed, for any coupling, with probability at least \(c-o(1)\) a positive-capacity portion of the response range in \(RQ\) stays farther than \(m\) from the native component. For this last form take an energy-\(O(1)\) probability charge on the marked response sites from the single-range conclusion. Its mass within distance \(m\) of the native component is at most \(C\sqrt{\mathcal C_{s,m/R}(P_m(S;Q^+))}\), by projecting that portion of the charge to nearby centers and using the variational definition. Apply (4) in one further fixed enlargement, still disjoint from the roots. The charge remaining outside has energy bounded after renormalization. This conclusion involves spatial marks only and is compatible with arbitrarily different clocks in the two representations.

## Forced straight runs on a Gaussianizing branch

Consider the conditional branch \(p_*=1,\ D_R\to0\). Fix a cylinder aspect ratio \(\sigma\ge1\), any \(A>0\), and any \(\varepsilon>0\). There are unbounded physical scales, integers \(k_R\to\infty\), and deterministic collections of \(k_R\) well-separated cylinders of that aspect ratio in a fixed macroscopic window for which
\[
  \mathbb P_{N_R}\{\text{one original ordered backbone crosses every cylinder lengthwise}\}
         \ \ge\ e^{-\varepsilon k_R},\qquad
  \min_j\{\text{cylinder length in lattice units}\}
         \ \ge\ \min\{\sqrt R,D_R^{-A}\}.                              \tag{6}
\]
Crossing a cylinder means traversing it between its two end faces within that cylinder. The collection can depend on the scale and the specified parameters. Its choice precedes sampling the current. In particular any uniform Aizenman–Burchard H2 bound on this native experiment for one fixed aspect, down to the indicated mesoscopic resolution for one fixed \(A\), would exclude the \(p_*=1\) Gaussianizing branch.

Here are the quantifiers and the geometric argument. In a fixed positive region select two small separated source balls. For the strict \(s>1\) record law of (1), the event that the ordered roots fall in these balls has probability at least a fixed \(c_s>0\), by their \(a_xa_yG(x-y)\) weights. From the first root follow the usual ordered odd-edge backbone up to the first time its linear interpolation attains Euclidean distance \(r_0R\) from that root, with small fixed \(r_0>0\). This piece lies within a fixed interior compact window, and its endpoint span after rescaling is exactly \(r_0\). It is contained in the original \(S\) up to interpolation. Conditioning on the positive-probability root event costs only \(c_s^{-1}\) in (2). [Backbone definition and its factorization, §2.2](https://arxiv.org/html/2011.02814#S2.SS2)

Use the finite-cutoff Cantor construction of Aizenman and Burchard. For a large integer \(b\), pick \(\gamma=b+1/8<\sqrt{b(b+1)}\). At the scales \(r_0\gamma^{-j}\) their straight runs have width \(9/\sqrt\gamma\) times the length. If no nested chain indexed by \(j_1<\cdots<j_n\) satisfies \(n\ge\max(j_n,j_0)/2\) before the cutoff \(\delta\), their construction gives, for \(\gamma^s<\sqrt{b(b+1)}\),
\[
             \mathcal C_{s,\delta}(\gamma_{\rm path})
                    \ge c_{\gamma,s,r_0}\gamma^{-s j_0}.              \tag{7}
\]
One takes \(\delta=r_0\gamma^{-j_{\max}}\). The initial arc in the construction may be trimmed to this fixed span; no random root location enters the length grid. Formula (7) is the finite-cutoff estimate (5.22) of the paper. Its branching factor is \(\sqrt{b(b+1)}\); in particular the strict comparison here is \(\gamma^s<\sqrt{b(b+1)}\). [Aizenman–Burchard, §§5–6, equations (5.2), (5.14), (5.22), (6.2)–(6.4)](https://arxiv.org/pdf/math/9801027)

Choose \(\gamma\) sufficiently large in terms of \(\sigma,\varepsilon\), and then choose
\[
 1<s<\min\{3/2,\,1+1/(2A),\,\log(\sqrt{b(b+1)})/\log\gamma\}.
\]
The corresponding strict records exist because \(p_*=1\). Set \(m_R=\lceil\min(\sqrt R,D_R^{-A})\rceil\) and choose the last cutoff \(\delta\) comparable to \(C_{\gamma,\sigma}m_R/R\), a fixed factor large enough that all short test cylinders extracted below still have lattice length at least \(m_R\). By (2) and (4), the conditional expected left side of (7) is at most \(C_s e_R\), where \(e_R=m_R^{s-1}D_R\to0\). Take \(j_0\) to be the integer part of the smaller of \(j_{\max}/2\) and \(\log(1/e_R)/(2s\log\gamma)\). Then \(j_0\to\infty\), and the conditional probability of absence of the indicated nested chain is \(O_{\gamma,s}(\sqrt{e_R})\).

For clarity, the counting step that produces *deterministic* cylinders is needed here. In the fixed compact window, the possible nested sequences of discretized long cylinders ending at scale \(j\), for a given sequence of radii, number at most \(C_\gamma\gamma^{6j}C^j\) by gridding the two endpoints at each scale, as in (6.2) of Aizenman–Burchard. There are at most \(2^{j+1}\) choices of scales. Each chain of \(n\ge\max(j,j_0)/2\) long traversals yields one deterministic family of at least \(n(c\sqrt\gamma/\sigma-C)\) mutually well-separated, aspect-\(\sigma\) short cylinders in their interiors, all traversed by the same backbone arc. This is the packing in the proof of their Lemma 6.1, including a fixed margin to absorb discretization. Families can be chosen of size at most \(C_{\gamma,\sigma}j\). The values of \(\gamma\) below can be increased to absorb all fixed factors. If every such family had unconditional crossing probability less than \(e^{-\varepsilon k}\), summing over the grids and then over \(j\ge j_0/2\) would give \(O(e^{-c_\gamma j_0})\). Indeed the exponent per \(j\) from grid positions and choice of scales is \(O(\log\gamma)\), whereas the suppression exponent is at least \(c\varepsilon\sqrt\gamma/\sigma\). This contradicts the positive unconditioned probability of a nested chain for large \(R\). It proves (6) with \(k_R\ge c_{\gamma,\sigma}j_0\). Finite-box approximants may first be used at each \(R\): the events concern a finite segment up to exit from a fixed physical window, and the grids then form a finite family. The same conclusion follows directly for the free-exhaustion law.

There is also a version with the Coulomb kernel itself. Along scales where the two separated source balls have uniformly positive weight and (3) holds on the initial arc, assume \(D_R/x_R\to0\). Any \(1\ll m_R=o(R)\) with \((1+\log m_R)D_R/x_R\to0\) may be used as the minimum cylinder length in (6). Use \(s=1\) throughout its proof and use (3) instead of (2). This includes the positive Coulomb-amplitude hypothesis \(G(x)\sim c/|x|\), under which the existing classical-field result gives \(D_R\to0\). The criterion with \(s>1\) also treats a vanishing Coulomb residue at \(p_*=1\). [Coulomb branch and original native-capacity restriction](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-coulomb-geometry.md)

## Limitation of tube confinement

For a prescribed coordinate-monotone tube of width \(w\) and length \(l\), an earlier free-domain Simon–Lieb argument bounds its end-to-end correlation by \(C(1+l)^{-1}\exp[-c l/(1+w)^2]\). With a global upper \(G(z)\le C(1+|z|)^{-p}\), the same slicing gives \(C_p(1+l)^{-p}\exp[-c_p l/(1+w)^{2/p}]\): a slice at distance \(d\) has \(O((1+w)^2)\) crossing edges and each incoming leg costs \(O((1+d)^{-p})\); take \(d=C_p(1+w)^{2/p}\) before iterating through half the tube. For fixed aspect \(l=\sigma w\) the exponential tends to one for \(p<2\). Moreover, conditioning on all exterior parity bonds cannot give a uniform single-cylinder crossing cost less than one. In a finite cubic graph one can prescribe exterior odd arms linking the two external sources to two opposite cap vertices, all other edges crossing the boundary even, with no further odd exterior edges. This has positive original probability; given those parities the two interior odd sources force a cap-to-cap path in every completion. Its probability without this exterior conditioning has not been paid. [Earlier native tube estimate (3) and (6)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-current-geometry.md)

Equation (6) constrains an actual Gaussianizing branch. It does not establish H2 or a positive Binder amplitude. A route to exclude that branch is an averaged crossing upper for these ordered segments which accounts for the exterior parity law and is strong enough across many separated cylinders. The Langevin range supplies positive capacity on strict records, while (5) quantifies the information needed to give its geometry to the native current.
