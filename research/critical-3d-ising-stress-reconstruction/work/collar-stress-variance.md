# Fluctuations forced by two magnetic sources in disjoint cells

Let a centered original-spin insertion give the one-stress translation Ward readings on the ordinary two-source tests specified below, on the same actual magnetic moment subsequence as in the [foundation](../input/foundation.md). The statement requires just those readings. Take finitely many disjoint open balls of radii \(D r_i\), centered at \(c_i\), where \(D\) is a fixed geometric constant chosen below. The \(r_i>0\) may differ by arbitrarily large factors. There are smooth displacements \(v_i(x)=r_i v((x-c_i)/r_i)\) supported in the respective balls, all translates and dilates of the same test, such that for every real coefficient vector,
\[
  \liminf_{a\to0}\operatorname{Var}\, T_a\!\left(\sum_i t_i e(v_i)\right)
                        \ \ge\ c_*\sum_i t_i^2.                       \tag{1}
\]
The constant is independent of the number, positions and radii of the balls. The variance is the ordinary Euclidean variance of the measured spin function. No assumed stress two-insertion limit is used in the lower bound.

One choice works on **all magnetic tangents**, using a compact compression and a magnetic square in each cell. A second choice uses a compact **divergence-free** velocity equal to a translation near one of two magnetic bumps and zero near the other. The entire strain then lies in an empty collar, so its response measures transport between two disjoint, unmodified volume sources. This second bound is uniform on every tangent and at every source scale if the original variance doubling ratios stay asymptotically above the white endpoint 8. For a single scale or family of scales the precise requirement is only that the corresponding normalized dilation laws stay in a compact family with nonzero regular magnetic covariance. Pure white noise has zero relative response on those separated bumps.

## A magnetic measurement at unit scale

Write \(C=c\delta+K\) for the measured covariance, with \(K(s)=\int e^{-ms}d\eta(m)/(4\pi s)\). Fix a nonnegative nonzero compact smooth bump \(f\). On its support choose \(v(x)=x\), cutting off smoothly outside a larger ball. The response to \(X(f)^2\) is
\[
    \langle (y-z)\cdot\nabla C(y-z), f(y)f(z)\rangle
            \le -\mathbb E X(f)^2 .
\]
Indeed \(-sK'(s)\ge K(s)\); the contact term is \(-3c\delta\). The identity is distributional at the origin. For instance \(s^3K(s)\to0\) by radial monotonicity and local integrability, and \(-sK'(s)\le C'K(s/2)\) by the Yukawa formula. Take \(V(r)=\mathbb E X(f(\cdot/r))^2\) on the fixed tangent. At radius \(r\) divide the measured square by \(V(r)\). Its Ward reading on \(e(v_i)\) has absolute value at least one and common negative sign. Its centered Euclidean norm is at most \(\sqrt{2}\) by the Ising four-point bound. In particular one such cell already forces standard deviation at least \(1/\sqrt2\) for its strain insertion. Dividing the strain by \(r^3\) to spatially average the density gives a lower bound of order \(r^{-3}\).

For the empty-collar test take translated copies \(f,g\) of one sufficiently small positive bump in two disjoint balls on the first axis with \(y_1-z_1>0\) on \(\operatorname{supp} f\times\operatorname{supp}g\). Choose a compact divergence-free \(v=e_1\) near \(\operatorname{supp}f\), zero near \(\operatorname{supp}g\). For example take the curl of a cut-off linear vector potential giving \(e_1\) near the first ball. Its strain misses both magnetic supports by a positive distance. Use the normalized product \(X(f_i)X(g_i)/V(r_i)\), with both unit profiles translated and dilated about the cell center. In unit coordinates the Ward numerator is \(\iint f(y)g(z)\partial_1 K(y-z)dy\,dz<0\) whenever \(K\ne0\). Normalizing by the single-bump variance makes the ratio invariant under a change of magnetic normalization. The ratio in original coordinates equals the same unit-scale ratio on the exact normalized dilation of the magnetic law. Numerator and denominator are ordinary continuous magnetic moment functionals on the compact family of tangents, by moving the derivative onto the smooth test. The denominator is strictly positive even on pure white noise. The asserted separation from the white law thus gives a uniform lower bound on the absolute ratio. In particular the [two-window criterion](two-window-ward-criterion.md#the-white-endpoint-and-the-branch-left-for-the-stress-proof) gives this compactness condition simultaneously on all scales if its lower endpoint is avoided.

## A bounded family of magnetic probes across scales

Let \(A_i\) be either normalized product above, centered by its true mean. Within each cell use the magnetic witness
\[
             Z_i=A_i-2\tau_{r_i b} A_i+\tau_{2r_i b} A_i,
\]
where \(b\) is a fixed vector large enough that the two shifted copies of both magnetic supports miss the entire velocity support. All of these sets fit in a fixed multiple of the unit ball before scaling. Choose \(D\) sufficiently larger than that multiple, also allowing translations along the segments connecting the three copies. These are ordinary magnetic experiments. Native means and the normalizations by the corresponding native variances may be used, since they converge at each fixed radius. The Ward readings of the translated copies against the velocity of their own cell are exactly zero in the limit. This is true for all copies against every other cell as well. Consequently the limiting matrix of the mixed readings is diagonal, with negative diagonal at most \(-c_0<0\).

The limiting magnetic Gram matrix satisfies, uniformly in the packing,
\[
           \mathbb E\left|\sum_i t_i Z_i\right|^2\le C\sum_i |t_i|^2.       \tag{2}
\]
For its proof consider distinct cells at distance \(d=|c_i-c_j|\). The covariance of two centered copies of the products is analytic in their independent common translations along the unit direction of \(b\), on complex disks of radii \(c'd\) about any real parameters in the two finite-difference segments. On these disks it is bounded by \(C r_i r_j/d^2\). Here are the details of both assertions. Use a reflection normal from the first center to the second, available by the Euclidean magnetic reconstruction. Take cuts a small fixed fraction of \(d\) from each center toward the middle, moving with the individual real translations when choosing the base point. Each corresponding reflected squared norm of a centered cluster is a connected four-point function. The ordinary four-point pairing upper bound subtracting its internal product leaves the two cross terms; on these translated or reflected positive smears they cost at most
\[
                C\, r_i^{12}K(c''d)^2/V(r_i)^2 .
\]
All cross distances exceed a fixed fraction of \(d\), so white terms drop. The internal terms cancel exactly by centering. For \(s=c''d\) enlarged away from the support diameter in units of \(r_i\), monotonicity of \(uK(u)\) gives \(V(r_i)\ge c r_i^6 (s/r_i) K(s)\) by integrating the nonnegative bump on pairs at distance at most a fixed multiple of \(r_i\). Choosing \(D\) large ensures this comparison on every disjoint pair of cells. For pure white covariance the cross estimate vanishes directly. Thus the two reflected *norms* are at most \(C r_i/d\) and \(C r_j/d\).

The intervening empty transfer distance is still a fixed positive fraction of \(d\). Changing each translation along \(b/|b|\) amounts inside this gap to a longitudinal semigroup displacement and a transverse spatial translation. The magnetic spectral cone bounds the norm of the resulting operator by one for complex parameters of absolute size less than \(c'd\), by taking \(c'\) small relative to the gap. This gives the asserted joint holomorphic bound without differentiating either profile. This use of two buffered norms also applies when a mark coincides with its partner within a cluster. Cauchy's estimate for two translation derivatives in each variable, followed by the integral formula for each second difference, gives
\[
          |\mathbb E Z_i Z_j|\le C (r_i r_j/d^2)^3 .                    \tag{3}
\]
Diagonal entries are uniformly bounded by ordinary magnetic fourth moments and Cauchy–Schwarz, also for the separated pair with its equal single-bump variances.

For fixed \(i\) sort the other centers by \(d\asymp 2^k D r_i\), \(k\ge0\), allowing harmless endpoint changes. In such a shell \(D r_j\le d\) and disjointness gives \(\sum_j r_j^3\le C_D d^3\) by ordinary ball volume. The shell sum in (3) is at most \(C_D(r_i/d)^3\). The summable uniform row bound proves (2). The compensated translates are important: the uncompensated two-cluster covariance estimate in three dimensions gives only two inverse powers of distance.

Finally test the native strain combination against the native magnetic observable \(\sum_i t_i Z_{i,a}\). Its variance converges to (2) for each finite collection by fixed-order magnetic moment convergence. The diagonal Ward matrix gives a mixed limit of absolute value at least \(c_0\sum_i t_i^2\). Euclidean Schwarz proves (1). Thus even an independent collection of arbitrarily small, mutually disjoint empty collars forces a full-rank lower variance bound on their strain combinations on the stated branch. This is a necessary fluctuation estimate for any proposed local reconstruction calibrated on these two-source tests. It gives no upper variance estimate or identification of a general single stress insertion.
