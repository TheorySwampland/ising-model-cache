# When a sign-definite two-source stress must lie on the joining segment

The [crossing-bond cap calculation](marginal-cap-transport.md) gives a positive response with nonzero exterior mass for separated positive magnetic preparations. There is an exact test for assembling such positive readings into a symmetric tensor with the Ward normalization. The sign below is fixed by the decrease of the radial magnetic covariance. The conclusion concerns a sign-definite matrix measure with finite mass in the insertion variable, or the stated tail condition. No sign condition is assumed in the original stress problem.

Fix distinct magnetic positions \(y,z\), set \(d=y-z\), \(e=d/|d|\), and \(a=\nabla K(d)=K'(|d|)e\) with \(K'(|d|)<0\). If a symmetric stress \(T\) with \(-T\) a positive semidefinite matrix-valued measure satisfies
\[
                    T(e(v))=a\cdot[v(y)-v(z)]
\]
for compact smooth velocities, and \(-T\) has finite total trace mass, then
\[
        T_{i\nu}=K'(|d|)|d|\,e_i e_\nu\int_0^1\delta_{z+t d}\,dt .               \tag{1}
\]
In particular there is no regular exterior density of this sign with these point-source charges. The result also holds for a locally finite positive matrix measure if the trace mass on an exhausting sequence of annuli \(R<|x|<2R\) tends to zero.

Indeed test with a linear velocity times a cutoff one on \(|x|\le R\). The derivative of the cutoff costs a bounded factor times the trace mass on that annulus. Taking the linear velocity \(-x\) first proves finiteness in the tail-condition version, by positivity and cutoffs equal to one inside. For any constant matrix \(L\) one then obtains \(\int T:L=a\cdot Ld\). In particular the integrated positive matrix is exactly \((-K'(|d|))|d|e\otimes e\). Its transverse trace vanishes. Positivity of every restriction gives \(-T=e\otimes e\,\mu\) for a finite nonnegative measure \(\mu\). The Ward equation determines \(\partial_e\mu\) from the two endpoint atoms. The uniform line measure in (1) has that derivative. Their difference is a finite distributional measure invariant under translation along \(e\), hence zero: convolving with any smooth compact test yields an integrable function constant on every line parallel to \(e\). Thus (1) follows. The segment intersects any smooth cut separating its ends with precisely the required oriented total force (use smooth collars for tangencies). It can carry a nonzero charge on a set null for the nine-dimensional Lebesgue measure, as in [the concentration construction](separated-line-concentration.md).

There is also a test using only two *ordinary smooth* positive volume sources. Suppose that in their mixed readings \(-T\) is a nonnegative combination of \(u\otimes u\) over a fixed finite set of unoriented bond directions \(u\), or more generally directions with angle at least \(\theta>0\) from a chosen line \(e\). This can occur if positive centered bond covariances are simply added with nonnegative fixed directional dyads. For each such measure
\[
          \int (I-e\otimes e):(-T)\ \ge\ \sin^2\theta\int\operatorname{tr}(-T).
                                                                            \tag{2}
\]
It persists under local weak limits. Put the magnetic supports in two small disjoint balls so all their differences have angle at most \(\alpha<\theta\) to the line \(e\). For positive nonzero \(f,g\), the affine Ward pairing instead requires the integrated matrix
\[
    A=\iint f(y)g(z)[-K'(|y-z|)]|y-z|\,
          \widehat{y-z}\otimes\widehat{y-z}\,dy\,dz .
\]
It has positive trace and transverse fraction at most \(\sin^2\alpha\). Thus compression and a single transverse affine strain already contradict (2). With finite mass these measurements can be made by compact velocities followed by exhaustion. A quantitative witness is their difference \(I-e\otimes e-\sin^2\theta I\); its integrated pairing has the wrong sign by at least \((\sin^2\theta-\sin^2\alpha)\operatorname{tr} A\). This obstruction holds even with arbitrary spatially varying nonnegative weights, and without confining the magnetic labels to points. It is a statement about this particular positive assembly rule; a cap score by itself has no matrix sign or assignment of all tensor components.

The same calculation describes what an approximation with dense directions would have to do. For positive point-source readings with the correct limiting affine moment, their total transverse trace relative to the line \(y-z\) must go to zero. The Schwarz inequality for positive matrix measures then bounds the total variation of every mixed longitudinal–transverse entry by the square root of the product of the two corresponding total diagonal masses. Hence positive scalar control can only yield a tensor becoming longitudinal for each pair. If a positive limit further obeys the full Ward equation, (1) determines all its open readings. For smooth magnetic pairs whose difference directions vary this conclusion can be disintegrated when the joint measure has ordinary point-source conditional measures and the stated tail control. On separated triples, a nonzero segment delta has codimension two and fails the local critical \(H^{-1}\) test in [the wall-removal criterion](critical-wall-removal.md). This distinguishes the possible concentration of positive assemblies from a proof converging to the smooth off-diagonal Yukawa stress. A signed stress, an unbounded flux at infinity, and a charge calibration on just one fixed probe pair fall outside the hypotheses.
