# The ordinary variance cost of a bulk translation force

Fix an actual window-normalized [magnetic tangent](../input/foundation.md). Write its covariance as \(C=cI+K\), with independent white component of variance \(c\), and \(K(r)=(4\pi r)^{-1}\int e^{-mr}\,d\eta(m)\). A *bulk force on two magnetic sources* for velocity \(v\) is a centered insertion whose covariance with every \(X(f)X(g)\) is the derivative of the measured covariance under scalar transport of both sources by \(v\). The sources are ordinary smooth volume smears and may overlap. The ordinary probability norm of this force has the following criterion.

On a bounded open cube \(U\), an ordinary finite-variance force requires that the covariance derivative restricted to \(U^2\) be a Hilbert–Schmidt kernel. If \(c>0\), this condition is also sufficient. The least-variance force then belongs to the closed span of centered quadratic magnetic readings supported in \(U\). These forces for nested cubes are related by orthogonal projection. For a smooth compactly supported velocity on all of space with \(c>0\), the criterion depends on the divergence of the velocity and the short-distance bubble
\[
                    \int_0^1 r^2 K(r)^2\,dr <\infty .                         \tag{1}
\]
More precisely, any nonzero compact velocity admits a finite-variance representative on all pairs exactly when (1) holds and its divergence vanishes. In particular a pure white tangent has zero response to every divergence-free velocity. This gives an actual same-subsequence finite-variance spin approximation for arbitrary bulk pairs in this branch. The resulting observable can use spins throughout the laboratory. Localization at the support of the strain and tests at higher magnetic orders are additional requirements for a stress.

## The quadratic space of the original spins

Let \(C_U\) denote the covariance operator on \(L^2(U)\). It is bounded by the Schur test since \(K\) is locally integrable. For finite smooth real symmetric product kernels \(H(x,y)\) supported in \(U^2\), let \(Q(H)\) be the associated sum of centered products of two magnetic fields. Then
\[
 2c^2\|H\|_{L^2(U^2)}^2
   \ \le\ \mathbb E Q(H)^2
   \ \le\ 2\|C_U\|_{\rm op}^2\|H\|_{L^2(U^2)}^2 .                         \tag{2}
\]
For the upper bound the covariance measure of two spin products in the original law is nonnegative by GKS, and bounded by the sum of the two crossed covariance products by Lebowitz. These inequalities include repeated lattice labels and pass to the limiting moment measures. Replace both kernels in the variance pairing by their absolute values. Each contraction is then bounded by the operator norm of \(C_U\otimes C_U\) on the square-integrable kernel space. For the lower bound project onto the centered second Gaussian chaos of the independent white field. The projection is exactly its centered quadratic with kernel \(H\), of variance \(2c^2\|H\|_2^2\). These arguments also apply to a contact-free actual tangent observed with independently added white noise of variance \(c>0\). In that case the two extra Gaussian cross contractions and the mixed white–magnetic contractions preserve the same upper measure inequality.

The scalar pullback uses \(X^\varphi(f)=X((f/|\det D\varphi|)\circ\varphi^{-1})\). Its derivative along \(v\) is the symmetric distribution
\[
 D_v(x,y)=-c\,(\operatorname{div}v)(x)\delta(x-y)
      +[v(x)-v(y)]\cdot\nabla K(x-y).                                   \tag{3}
\]
Here the regular term is a locally integrable function even at the diagonal. Indeed \(r|K'(r)|\le C K(r/2)\), and integration by parts off a ball costs a boundary term of order \(r^3K(r)\to0\) after the two endpoint velocities are combined. Equivalently one differentiates the regular covariance under a smooth flow using the same dilated integrable majorant.

Suppose \(J_a\) gives this derivative for all smooth pairs in \(U\) on the magnetic subsequence. Native four-moment convergence and Schwarz imply
\[
 |D_v(H)|\le (\liminf_a \operatorname{sd}J_a)\sqrt{2}\|C_U\|_{\rm op}\|H\|_2.
\]
The same holds for any ordinary tangent representative. Finite-rank smooth symmetric kernels are dense in symmetric \(L^2(U^2)\). If \(D_v\) is not Hilbert–Schmidt, the ordinary variance therefore diverges on this fixed velocity.

If \(c>0\) and \(D_v\in L^2(U^2)\), (2) makes \(Q(H)\mapsto\int D_v H\) a bounded functional. Its Riesz vector \(J_U(v)\) in the closed quadratic space is the unique minimum-variance representative even among all square-integrable random variables. For \(U_1\subset U_2\), the two functionals agree on \(U_1\), hence \(J_{U_1}\) is the orthogonal projection of \(J_{U_2}\). In particular
\[
 \frac{\|D_v\|_2}{\sqrt2\|C_U\|_{\rm op}}
 \le \|J_U(v)\|_2\le \frac{\|D_v\|_2}{\sqrt2 c}.                         \tag{4}
\]
For instance one constructs the vector by solving the finite Gram systems of a growing linearly independent list of symmetrized smooth product kernels dense in \(L^2(U^2)\), with right hand sides from (3). Coercivity in (2) gives invertibility. Approximate this vector by the corresponding finite quadratic sums of **unchanged original** lattice magnetizations and subtract their native means. For each stage the Gram norm and pair readings converge by ordinary magnetic moment convergence. A slow diagonal gives covariance convergence for all compact smooth magnetic tests and convergence of the ordinary variances to the minimum. To justify the common diagonal, enforce accuracy on a countable dense list of smooth pairs and on the variance at each stage. Bounded insertion norm, the common magnetic moment seminorm and Schwarz extend this to every smooth pair.

## Relation to the score built from the white component

In the same intrinsic positive-contact branch, the [earlier white-component score](https://github.com/TheorySwampland/ising-model-cache/blob/ca89f6650ad158b0610cae357dca73d272d00e58/research/critical-3d-ising-stress-renormalization/work/white-contact-shear.md) gives an explicit representative of variance \(\|D_v\|_2^2/(2c^2)\). In suitably small boxes the [all-order density score](https://github.com/TheorySwampland/ising-model-cache/blob/ca89f6650ad158b0610cae357dca73d272d00e58/research/critical-3d-ising-stress-renormalization/work/all-order-shear-score.md) goes further and acts on every magnetic moment. These results use the original Gibbs splitting. The minimization here needs only quadratic magnetic probes, on cubes of arbitrary size and on their exhaustion.

In fact the right-hand inequality in (4) is **strict** on each bounded cube whenever \(K\ne0\) and \(D_v|_{U^2}\ne0\) is square integrable. Write \(X=Y+W\) with the independent white field \(W\), and denote by \(\Gamma_U\) the positive bounded operator representing the covariance of centered magnetic quadratics on the real symmetric Hilbert–Schmidt kernels. Decomposing into white degrees zero, one and two gives
\[
 \langle H,\Gamma_U H\rangle=
     \operatorname{Var} Q_Y(H)+4c\|K_U^{1/2}H\|_{\rm HS}^2
                      +2c^2\|H\|_{\rm HS}^2 .
\]
For finite rank this follows by conditioning on \(Y\) in the mixed term \(2YHW\). Equation (2) extends the three orthogonal pieces by density. The nonzero regular covariance operator \(K_U\) is injective: extending a compactly supported \(L^2(U)\) function by zero, each Yukawa quadratic form is strictly positive unless that function vanishes, by its strictly positive Fourier multiplier. Thus \(\Gamma_U-2c^2I\) has trivial kernel. The minimum variance is exactly \(\langle D_v,\Gamma_U^{-1}D_v\rangle\), attained by the original magnetic quadratic with kernel \(\Gamma_U^{-1}D_v\). The spectral theorem now gives strict inequality for every nonzero derivative. Equivalently the white-component score loses a strictly positive variance on orthogonal projection to the measured quadratic space. The size of that reduction is determined by the actual four-point function.

## The shear criterion, including all-space sources

The diagonal multiplication in (3) is singular with respect to six-dimensional volume wherever \(c\operatorname{div} v\ne0\). For the regular term the upper bound above proves local square integrability when (1) holds. Conversely if \(e(v)=\operatorname{sym}\nabla v\ne0\) at an interior point of \(U\), choose a small ball and a cone of directions on which the quadratic form of \(e(v)\) has constant sign and magnitude bounded below on unit vectors. Integration along short segments gives
\[
 |[v(x)-v(y)]\cdot\nabla K(x-y)|\ \ge\ b\,r|K'(r)|\ \ge\ b K(r),
 \qquad r=|x-y|,
\]
for base points in a smaller ball and these directions. The last inequality follows by differentiating the positive Yukawa mixture. Thus failure of (1) makes (3) non-Hilbert–Schmidt on every such ball. This obstruction also applies at \(c=0\), where the converse in (4) need not hold. With pairs restricted to gaps \(\epsilon<r<r_0\) on this patch, the norm lower bound in (4) already grows at least as \(c_U(\int_{2\epsilon}^{r_0/2}r^2K(r)^2dr)^{1/2}\) when this integral diverges. This uses the dual test given by the restricted regular kernel and smooth finite-rank approximation on the separated open set.

For compactly supported divergence-free \(v\) and (1), \(D_v\in L^2(\mathbb R^6)\). At large separations at least one point must be in the fixed support of \(v\), and \(|K'(r)|\le C/r^2\) for \(r\ge1\) by the Yukawa formula and the covariance tail. The uniform upper bound in (4) now controls the nested projections on expanding cubes, which converge strongly in the original magnetic \(L^2\). Their limit gives all smooth compact pairs; the same finite Gram approximation yields a single sequence of original-spin observables as above. A compactly supported Euclidean Killing field is zero, so every nonzero compact \(v\) has a patch detecting failure of (1) if the bubble diverges. The white-free obstruction for affine shear even at finite bubble, proved using positive shrinking pairs, is recorded in the [stress renormalization unit](https://github.com/TheorySwampland/ising-model-cache/blob/8e629e4cc3690f38b2f683a099b5f12cd10677db/research/critical-3d-ising-stress-renormalization/work/local-deformation-singularity.md).

## Finite deformations in the local magnetic law

On every bounded cube a difference of two scalar-transported magnetic covariances which is not Hilbert–Schmidt already makes the local laws mutually singular. Indeed the upper bound of (2) applies also to the deformed law, with its own bounded covariance operator (the smooth coordinate change and its inverse are bounded on the test \(L^2\) over the compact under consideration). Choose finite smooth quadratic tests of kernel norm one on which the difference of expectations tends to infinity. Subtract their means in the first law and divide by that difference. The variances in both laws tend to zero, and along a common sufficiently rapid subsequence the statistics tend almost surely to zero and one, respectively. This identifies a separating event using just the original quadratic data. This proof needs no Gaussian equivalence assertion.

For a smooth diffeomorphism \(\varphi\) with \(c>0\), a nonunit absolute Jacobian anywhere in the open cube therefore gives singularity, by the delta term \(c(|\det D\varphi|^{-1}-1)\delta(x-y)\). At unit absolute Jacobian the regular covariance difference is \(K(|\varphi(x)-\varphi(y)|)-K(|x-y|)\). If \(D\varphi\) fails to be orthogonal at a point, it stretches a direction there. On a small cone and ball it stretches all short chords by a factor at least \(1+b\): keep \(D\varphi\) uniformly close to its value at that point along each segment. Since \(K((1+b)r)\le K(r)/(1+b)\), the difference fails to be Hilbert–Schmidt whenever (1) fails. When (1) holds both regular kernels are locally square integrable by change of variables.

Consequently, for **any contact-free actual magnetic tangent observed with added independent white noise of positive variance**, scalar pullback on a connected bounded cube is locally equivalent to the original law exactly when the absolute Jacobian is one throughout and either (1) holds or the map restricts to a Euclidean rigid motion there. In the other cases the laws are singular on the cube. Indeed at finite bubble, radial monotonicity gives \(K(r)\le C r^{-3/2}\), so the [matched-noise equivalence theorem](https://github.com/TheorySwampland/ising-model-cache/blob/ae89bce3a4f07b05f95b485e510be698c85d7b96/research/critical-3d-ising-uniqueness-source-flow/work/matched-noise-classification.md) applies on a box containing the cube and its image. Its finite-bubble comparison (or its Gaussian classification with a Hilbert–Schmidt perturbation of a positive white covariance) gives equivalence to white noise there. A volume-preserving pullback preserves white noise. At infinite bubble an orthogonal differential everywhere on a connected open set gives a single Euclidean rigid motion: differentiating the metric identities and permuting indices gives zero second derivatives. Euclidean invariance of the full field then gives equality of the laws. Positive intrinsic white contact suffices for the quadratic criterion (2)–(4) and the singularity implications. The finite-deformation equivalence statement uses the indicated original contact-free field plus added noise under the cited theorem's hypotheses.
