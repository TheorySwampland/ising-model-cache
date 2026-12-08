# One compact magnetic reflection test can select the full Ward branch

Fix an actual window-normalized tangent, a coordinate OS mirror and any ball strictly on its positive side. The following are equivalent.

* There is a nonzero real compact smooth magnetic test \(f\) in the positive half-space with \(\mathbb E[X(\theta f)X(f)]=0\).
* The support of the regular covariance mass measure is locally finite, with \(\sum_{m>0}1/m<\infty\) over its distinct positive masses (including the finite or empty cases).
* Every such ball contains a nonzero real compact smooth test with that zero reflected reading.

In particular any one such null test on the original magnetic limit entails Wick's law and the full smooth single-insertion translation Ward identity there by [connected transfer rigidity](connected-transfer-rigidity.md). The test uses the ordinary signed magnetic smear and its actual reflected two-point moment, with the lattice limit taken first. It allows arbitrary white contact and an additional zero-mass pole. A Gaussian spectrum can also have strictly positive readings for all nonzero compact tests.

For necessity let the plane be time zero. At transverse momentum \(k\), the one-field representative of \(f\) at mass \(m\) is
\[
 L_k(\sqrt{m^2+|k|^2}),\qquad L_k(w)=\int f(t,u)e^{-wt+ik\cdot u}\,dt\,du .
\]
The squared norm integrates its absolute square against the positive shell measure. By continuity the function vanishes for every \(k\ne0\) at every supported mass. A finite mass accumulation point, including zero, gives an interior accumulation in \(\operatorname{Re}w>0\) when \(k\ne0\). For an infinite discrete tail, the real positive zeros violate the half-plane Blaschke condition when the reciprocal mass sum diverges. The latter condition for a nonzero bounded holomorphic function follows from the disk Jensen formula after a Cayley transform. Thus either alternative yields \(L_k=0\) for every \(k\ne0\). Fourier uniqueness at \(w=1+is\) then forces \(f=0\). This proves the necessity, as well as the same uniqueness statement for any compact finite signed measure strictly on the positive side.

Here is a compact smooth null test when the reciprocal sum is finite. Choose a real even compact smooth probability density \(\chi\) strictly positive on a small ball. For a constant \(a_0>0\),
\[
                  (1+|\xi|^2)|\widehat\chi(a_0\xi)|\le1 .
\]
Indeed \((1+c|k|^2)|\widehat\chi(k)|\le1\) for sufficiently small \(c>0\), by the nondegenerate quadratic expansion at zero, strict inequality in the characteristic-function bound off zero and rapid decay at infinity. Rescale. For the positive masses, convolve the operators' test kernels
\[
       (1-\Delta/m^2)\chi_{a_0/m},\qquad
       \chi_d(x)=d^{-3}\chi(x/d).
\]
Each multiplier has absolute value at most one on the real Euclidean Fourier variables. Its difference from one is \(O_{\xi}(m^{-2})\) on compacts as \(m\to\infty\). The tail product therefore converges on real Fourier compacts and equals one at zero. The radii of its convolution supports are summable. To fit an arbitrarily small ball, retain only the tail in these mollified factors; apply the finitely many initial factors as differential operators to a fixed nonzero compact smooth bump of nonzero integral in the ball, adding \(-\Delta\) if zero mass is present. Make the tail support smaller than the remaining clearance. Dominated convergence in Fourier variables against this initial Schwartz transform gives convergence of the finite convolutions in all smooth norms with fixed compact support. The resulting \(f\) is nonzero: near zero the tail product stays nonzero and the optional Laplacian multiplier vanishes only at the origin there.

For each positive atom its own factor \((1-\Delta/m^2)\) can be left to the end, leaving another compact smooth function supported in the same small ball, by the identical bounded-product estimate for the other factors. The same holds for the optional \(-\Delta\). On each shell the reflected reading therefore vanishes by integration by parts, since the Fourier–Laplace exponential solves \(\Delta u=m^2u\). White covariance is absent across this mirror. This proves sufficiency constructively and gives a test strictly inside any prescribed ball. Finally the reciprocal sum condition implies \(N(M)=o(M)\) by separating off finitely many low masses and bounding the remaining count by \(M\) times the reciprocal tail. Hence the preceding rigidity result applies.

A further consequence for every non-Gaussian tangent is that one-field point-vector matrix elements are uniformly dense in \(C(Y)\) for each compact \(Y\) strictly on one side of a cut: a finite signed annihilator would obey exactly the Fourier–Laplace argument just given. No infrared or short-distance surface estimate is needed for this one-leg conclusion. The spatial one-leg continuation used for ordinary overlapping magnetic sources is developed in [the covariant spin-derivative construction](covariant-magnetic-jet.md).
