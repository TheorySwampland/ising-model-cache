# A globally tempered local bond with a retained magnetic calibration

At zero field in the original critical free state, fix a coordinate edge \(e=(0,e_1)\) and write \(q_e=\sigma_0\sigma_{e_1}-\langle\sigma_0\sigma_{e_1}\rangle\). There is a positive lower logarithmic density of dyadic radii from which one may extract an actual single-window magnetic tangent with nonzero regular covariance, and a **translation-covariant**, centered nearest-neighbor insertion with simultaneous tempered mixed measures at every finite magnetic order. Its two-point magnetic reading is locally nonzero, and the normalization can be tested by compact source windows. In particular, the whole-space construction with a strictly positive Schwartz reference in the [earlier bond calibration](bond-moment-comparison.md) can now retain its full Ward reading after taking the joint limit. The scale selection is part of the assertion.

## One native positive normalization across space

Let \(Q_R=[-R,R]^3\cap\mathbb Z^3\) and define the bare, origin-anchored response
\[
 D(R)=\Big\langle q_e\Big(\sum_{u\in Q_R}\sigma_u\Big)^2\Big\rangle.
\]
Griffiths positivity makes this increasing. It is positive at \(R=1\) by the term with the two endpoints of \(e\), and bounded above by \(2|Q_R|^2\). Write \(a=R^{-1}\) and use the [actual window coefficient](../input/foundation.md) \(b_R=b(1/R)\). The translated local insertion is
\[
                    Y_R(p/R)=q_{p+e}/[b_R^2 D(R)],                      \tag{1}
\]
where \(q_{p+e}\) is the centered edge from \(p\) to \(p+e_1\). The same scalar coefficient is used at every center. In particular, the discrete two-source kernel with the relative magnetic sites in \(p+Q_R\) has total mass exactly one.

Here is a deterministic family of radii with the needed relative control. Put \(s_j=\log_2[D(2^{j+1})/D(2^j)]\) for \(j\ge0\). The \(s_j\) are nonnegative and \(\sum_{j<N}s_j\le A(N+1)\) for a fixed \(A\). Given \(L\), call an index good if **all** index intervals \([u,v)\) containing it have average of the \(s_j\) at most \(L\). For \(L\) sufficiently large the bad indices in \([0,N)\) have fraction at most \(C A/L\), uniformly for large \(N\). Indeed an offending interval ending beyond \(2N+2\) has average at most \(3A\), since its left endpoint is below \(N\). For shorter intervals the standard greedy covering proof on the line selects disjoint offending intervals whose triples cover the bad set. Their lengths sum to at most \(L^{-1}\sum_{j<2N+3}s_j\). At good \(j\), with \(R=2^j\), monotonicity and the bound on \([j,j+k)\) give
\[
               D(AR)/D(R)\le C_L (1+A)^L,\qquad A\ge1.                  \tag{2}
\]
The one-letter dilation argument \(A\) in (2) can vary with the mesh. In the other direction adjoining \(j\) to an interval ending at \(j\) gives \(D(R)/D(2^{-k}R)\le2^{(k+1)L}\) for \(0\le k\le j\).

The [magnetic frequency bound](transverse-scale-frequency.md) gives lower asymptotic fraction at least \(1/3\) of indices with \(\chi_{2R}/\chi_R\ge2\). Take \(L\) so that the exceptional fraction above is less than \(1/6\). On the intersection extract a convergent magnetic sequence and use annular covariance convergence from that bound. The exterior susceptibility shell carries a definite fraction of the magnetic normalization, so the limiting regular covariance \(K\) is nonzero. An additional white covariance is allowed. In fact (2) holds simultaneously on the positive-density family before extraction.

## Joint tempered limits on the full spatial domain

Write all source variables relative to the edge center. At even magnetic degree \(n\), put mass
\[
 {b_R^{n-2}\over D(R)}\,
 \big\langle q_e\prod_{i=1}^n\sigma_{u_i}\big\rangle
 \quad\text{at } (u_1/R,\ldots,u_n/R).                                  \tag{3}
\]
These measures are positive, including coincident labels. Odd degrees give zero. Their masses on \((Q_{SR}/R)^n\) for \(S\ge1\) have a uniform polynomial bound in \(S\) at each fixed degree. At degree two this is (2). For \(n=2k\), apply the [bond moment comparison](bond-moment-comparison.md) with \(M=b_R\sum_{u\in Q_{SR}}\sigma_u\). It gives the bound
\[
 C_k\,\big(\mathbb E M^2\big)^{k-1}D(SR)/D(R)
 \le C_{k,L}(1+S)^{6(k-1)+L}.
\]
For the variance use a cover by \(O((1+S)^3)\) translates of unit-scale lattice boxes, the common local second-moment bound under the exact normalization and Cauchy–Schwarz. Finite free box exhaustion gives the comparison in the infinite free state at each fixed \(R,S\).

After a single subsequence the positive relative measures at all degrees converge vaguely. Their polynomial growth pays all Schwartz tails, so they converge on every Schwartz joint test. Translating these relative kernels to the center and including the ordinary center Riemann sum yields full joint tempered measures in the center and all the magnetic labels. For compactly supported center and relative tests this follows by uniform Riemann approximation of the center integral, with bounded relative mass. General Schwartz tests follow by the polynomial bounds also on the center volume. Thus the limiting unweighted hierarchy is jointly translation-covariant, as is (1).

Taking a fixed compact nonnegative profile equal to one on \([-1,1]^3\) shows directly that relative two-source mass survives, even if cube-boundary mass accumulates. More generally, for any nonnegative smooth compact \(f,g\) both strictly positive near an insertion point \(x\), the response of (1) against \(X(f)X(g)\) has a strictly positive limit at \(x\). Choose \(\delta>0\) so both are bounded below on \(x+[-2\delta,2\delta]^3\); (3) and the reverse dyadic estimate pay \(D(\delta R)/D(R)\ge c_{\delta,L}>0\). This positivity holds simultaneously on the unrestricted family, with local uniformity when the bump lower bound is uniform. It does not force the mixed measure to charge magnetic positions separated from the insertion and from each other.

## A global Ward calibration whose reference survives spatial exhaustion

Take any strictly positive real Schwartz profile \(w\), and set
\[
 h_R(x)=\int w(x+y)w(x+z)\,d\mu_{R,2}(y,z).
\]
At lattice centers this is exactly \(\langle Y_R(x)X_a(w)^2\rangle\). On compact center sets every derivative of \(h_R\) converges uniformly to the corresponding derivative of \(h\) defined by the limiting measure: translations of a Schwartz test on a compact parameter range are compact in the Schwartz topology and the preceding estimates are uniform. The unit anchored mass and positivity of \(w\) give \(\inf_{x\in K}h(x)>0\) on each center compact. This construction can retain arbitrary tails of the chosen Schwartz profile. In particular compact magnetic cutoffs of \(w\) recover its exact limiting reading uniformly on compact center sets.

For covariance \(C=c\delta+K\), choose the smooth symmetric Newtonian primitive \(B\) with \(-\operatorname{div} B=2w\nabla(C*w)\) as in [the positive-word construction](positive-word-bond.md). The force is rapidly decreasing: all derivatives of \(C*w\) grow at most polynomially, by temperedness and transfer of derivatives to \(w\). Thus the convolution defining the primitive exists. The centered original bond tensor \(T_R(x)=B(x)Y_R(x)/h_R(x)\) has all-order joint mixed limits for compact center masks and **unrestricted spatial Schwartz source variables**. It realizes the unit Ward identity on its fixed reference pair for every compact smooth velocity. The test \(w\otimes w\) belongs to precisely the same joint topology as the other magnetic tests. For a radial strictly decreasing positive Gaussian \(w\), \(C*w\) is radial decreasing, strictly decreasing away from zero when \(K\ne0\) (equivalently convolve the positive Gaussian heat-kernel mixture of the Yukawa kernels). A compact outward radial velocity on an annulus therefore gives a strictly nonzero reference reading. No uniform lower bound for \(h_R(x)\) as the center itself escapes to infinity is used. The fully translation-covariant insertion with all variables tempered is (1); this last position-dependent multiplier calibrates its Ward response on one reference only.

## Exact test for a normalized reading in an empty laboratory

Write \(\mu_2\) for the limiting relative pair measure in (3). The following dichotomy keeps the common global normalization.

* If \(\mu_2\) is supported on \(\{y=0\}\cup\{z=0\}\), the pair response to **any** smooth compact magnetic profiles \(f,g\) is identically zero throughout every open region disjoint from both supports. More precisely, positivity, pair exchange and concentration on this union give a symmetric sum of an atom at \((0,0)\) and the two embeddings of one positive measure on punctured space. The response density therefore has the form \(A f(x)g(x)+f(x)\int g(x+z)d\lambda(z)+g(x)\int f(x+y)d\lambda(y)\). The obstruction then propagates to **every finite magnetic order**. On a compact set of centers strictly inside a common empty region, dominate all external absolute profiles by a constant times one compact nonnegative smooth \(f_0\) supported away from those centers. The normalized response of \(X(f_0)^2\) tends uniformly to zero there by the two-source measure convergence under compact translations. Coefficientwise positivity and the single-bond moment comparison bound the absolute response of any fixed even word by that same quadratic response times a bounded variance power. Odd orders already vanish. Exhaustion gives the assertion throughout the empty region. In particular all higher relative mixed measures are supported where at least one magnetic offset is zero. No smooth center multiplier can transmit any such charge through an empty region in this case.
* Otherwise select a support point \((u,v)\) with both offsets nonzero. In this case the same insertion has a globally controlled Ward calibration with a **strictly empty compact annulus carrying a nonzero translation charge**. This includes the possibility that the two offsets coincide. The measured reference is the square of one magnetic source with two support components.

Indeed choose \(r>0\) with \(8r<\min(|u|,|v|)\). Make \(w\) strictly positive on \(|x|<r\) and \(|x|>2r\), and identically zero on the intervening closed shell. Use a radial smooth inner bump and a positive radial Schwartz exterior part with a smooth flat cutoff at \(2r\). Add one nonnegative exterior bump in a small ball centered at \(t\xi\), \(|\xi|=1,\ t>3r\), with all its points projecting beyond \(2r\) in direction \(\xi\). For \(|x|\le3r\) a common small neighborhood of \((u,v)\) of positive \(\mu_2\)-mass translates both magnetic labels into the positive exterior. This bounds \(h(x)\) away from zero on this closed ball. At all other centers the lower bound on local positive windows applies. Thus the same construction of \(B Y_R/h_R\) and its joint unrestricted Schwartz limits is valid there and across the entire shell.

Choose a compact velocity equal to \(\xi\) on the inner lobe and zero outside the shell, tapering strictly inside its interior. Its strain has positive clearance from all magnetic support. The self-reading on the inner lobe is zero by rigid translation, as is the integrated inner force from the radial exterior by parity. The added off-axis bump gives the strictly nonzero cross force \(2\int f_{\rm in}(x)\xi\cdot\nabla(K*g_{\rm off})(x)dx\) by strict radial decrease of \(K\). A white contact contributes zero across the shell. Hence this ordinary strain reads a genuinely nonzero reference charge. The reference is Schwartz; compact truncations of its exterior still leave the shell empty and converge in the same joint topology, giving a nonzero reading for all sufficiently large compact truncations. Exact unit calibration here refers to the fixed untruncated reference. Deciding which support alternative the native bond realizes at these scales remains open.
