# A positive second-derivative representation of the native bond response

Keep the finite free zero-field Ising spin law with nonnegative pair couplings. Let
\(Q=\sum_e q_e\sigma_{u_e}\sigma_{v_e}\), \(q_e\ge0\), and \(M_i=\sum_x w_{ix}\sigma_x\), \(w_{ix}\ge0\), for \(1\le i\le d\). Including a missing edge with initial coupling zero is allowed. Put \(D A=\operatorname{Cov}(Q,A)\). There are finite measures \(\Lambda_{ij}=\Lambda_{ji}\ge0\) on **the joint magnetic values** \(\mathbb R^d\) such that for every smooth cylinder function
\[
 D F(M)=\sum_{ij}\int \partial_i\partial_j F(y)\,d\Lambda_{ij}(y),
 \qquad \Lambda_{ij}(\mathbb R^d)=\tfrac12D(M_iM_j).                 \tag{1}
\]
Nonnegativity is entrywise. The individual measures for several sources may depend on the monotone coupling chosen below. The covariance, their masses and all the contractions in (1) are intrinsic.

In particular all real frequencies, including an arbitrary signed combination of the nonnegative sources, satisfy
\[
 |D e^{it\cdot M}|\le \tfrac12\sum_{ij}|t_i t_j|D(M_iM_j).           \tag{2}
\]
Any signed lattice profile can be split into its two nonnegative parts. More generally (1) controls a smooth cylinder with bounded Hessian by the corresponding sum of entrywise supremum norms times the masses. For a single nonnegative profile with \(D M^2>0\), \(-2D(e^{itM})/(t^2D M^2)\), continued by one at zero, is the characteristic function of a symmetric probability measure. Its law is fixed by the physical thermal readings. These real-frequency statements supplement the [entire magnetic-source estimate](https://github.com/TheorySwampland/ising-model-cache/blob/519a4c2125cb6c132c6bffc6900a6a020d0d623e/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/thermal-source-calibration.md).

## Positive measures from an actual FK cluster merger

Increase all couplings by \(h q_e\), \(h>0\). The free FK law admits a monotone coupling of the old configuration and the new one. For instance run the single-edge heat-bath chains with common uniforms. For FK parameter two, the two possible conditional opening probabilities are \(p\) and \(p/(2-p)\) according as the endpoints are connected off the edge or are separate. Both are increasing in the edge parameter, and connecting the endpoints increases the probability. Starting from empty configurations and passing to equilibrium gives the desired coupling.

With the configurations fixed, the new cluster partition coarsens the old one. Merge clusters in any deterministic order consistent with the coarsening. At each intermediate partition assign independent unbiased signs to its blocks, as prescribed by the conditional spin law at the two endpoints of this telescoping sum. A single merge has two nonnegative magnetization vectors \(A,B\). Given the signed sum \(S\) of all other clusters, its exact change in the sign average of \(F\) is
\[
 \tfrac14\,[F(S+A+B)+F(S-A-B)-F(S+A-B)-F(S-A+B)]
 =\tfrac14\int_{[-1,1]^2} \sum_{ij} A_i B_j\,
        \partial_{ij}F(S+sA+tB)\,ds\,dt.
\]
Average over the other signs, the mergers and their coupled configurations, and divide by \(h\). Symmetrizing \(A_i B_j\) in \(i,j\) defines positive measures. Testing the equality on \(y_i y_j\) gives twice their masses as the corresponding covariance-moment difference quotient. On a fixed finite graph their supports lie in the deterministic box \(|y_i|\le\sum_x w_{ix}\). Finite-dimensional Gibbs differentiation gives the limiting masses in (1). Extract the measures jointly as \(h\downarrow0\); continuity of the Hessian proves the identity for all tests at once. Global spin sign symmetry permits symmetrization under \(y\mapsto-y\). This also proves the one-source assertion and uniqueness there by Fourier inversion. For a direct nonzero bounded test, fourth-Ursell monotonicity gives \(D M^4\le6\,\mathbb E[M^2]D M^2\). Testing (1) on the fourth power and using \(\cos u\ge1-u^2/2\) gives the explicit two-sided bound
\[
 \tfrac{t^2}{2}\big(1-\tfrac12t^2\mathbb E[M^2]\big)
 \le -D\cos(tM)/(D M^2)\le\tfrac{t^2}{2}.
\]
It holds uniformly at sufficiently small nonzero real frequencies after fixing an upper variance bound.

## Tightness under an actual quadratic calibration

The identity survives finite-free-volume exhaustion and then the original magnetic mesh limits under explicit bounds. At a given finite graph choose a nonnegative reference \(M_*=\sum w_{*x}\sigma_x\), with bounded variance, and suppose \(0\le w_{ix}\le Lw_{*x}\), \(D M_*^2>0\). Normalize all measures in (1) by \(D M_*^2\). Their masses are bounded by \(L^2/2\) by coefficientwise Griffiths positivity. They are also uniformly tight in \(y\), with all fixed absolute moments bounded. Indeed set \(t^{(k)}=\mathbf1+e_k\). These \(d\) positive vectors span \(\mathbb R^d\), and \(M_{t^{(k)}}=t^{(k)}\cdot M\) is dominated coefficientwise by \((d+1)L M_*\). For integer \(j\ge1\),
\[
 (2j+2)(2j+1)\int |t\cdot y|^{2j}\sum_{il}t_i t_l\,d\Lambda_{il}
   = D(M_t^{2j+2}).
\]
The right side is bounded by \(C_{j,d,L}\, (\mathbb E M_*^2)^j D M_*^2\) by the [single-bond moment comparison](bond-moment-comparison.md), or by the linked entire-source bound and positivity. Since \(t_i^{(k)}\ge1\) and \(\sum_k|t^{(k)}\cdot y|^{2j}\ge c_{d,j}|y|^{2j}\), the tail estimate follows separately for each component. For second-moment tightness alone, the fourth-Ursell monotonicity gives \(D(M_t^4)\le6\mathbb E[M_t^2]D(M_t^2)\). Thus no quadratic-response mass disappears at large **magnetic values**.

Apply this to the original window-normalized magnetizations and one fixed nearest-neighbor edge at every sampled center. Choose a compact nonnegative reference profile \(w_*\) positive on the desired magnetic testing region and include the reference itself among the observed coordinates. The [switching lower bound](positive-word-bond.md) ensures its denominator is positive locally uniformly in the centers at sufficiently fine mesh on every tangent with nonzero regular covariance. For each finite family of dominated profiles the center-volume integrals of the normalized \(\Lambda^a_{ij}(x,dy)\) have a common subsequential limit on center compacts; one can exhaust countably many families. The reference-coordinate diagonal mass is exactly half the center volume. Testing against a compact center mask and a continuous Hessian of polynomial growth passes to the limit, using the higher bounds above. The magnetic variables retain the exact original normalization. A prescribed symmetric reference stress multiplier can then be applied to the center variable as in the bond calibration. This gives a nonzero, quadratic-reference-normalized local response even on bounded nonlinear magnetic cylinders, with Hessian control through every fixed magnetic order. It does not determine the required unit Ward coefficients on additional independent sources. Spatial escape of an unbounded-support reference is a different question from tightness in the value variables established here.
