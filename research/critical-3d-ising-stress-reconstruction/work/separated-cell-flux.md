# Bounded empty-region measurements for an array of two-source translations

Use the separated nonnegative unit bumps \(f,g\) and compact solenoidal displacement \(v\) of [the collar variance bound](collar-stress-variance.md), with unit reading \(s_\mu<0\) on the product normalized by the variance of its first bump. On any compact family of normalized tangent laws excluding pure white, this reading is bounded above in absolute value and bounded away from zero. The same is true for the normalized dilations under the white-endpoint exclusion of that paper.

Here is a constructive upper counterpart for independent two-bump experiments of a common diameter \(r\). At centers \(c_i\) separated by at least \(D r\) take one copy \(F_i\) of the actual normalized product in each cell. For every \(\epsilon>0\), there are centered ordinary original-spin measurements \(J_i\) supported wholly away from **all** of these magnetic bumps, with
\[
 \left\|\big[\mathbb E J_i F_j-s_\mu(r)\delta_{ij}\big]_{ij}\right\|_{\ell^2\to\ell^2}
         \le\epsilon,\qquad
 \operatorname{Var}\left(\sum_i t_i J_i\right)\le C\sum_i|t_i|^2 .                \tag{1}
\]
The assertions are stated after the native limit at each fixed finite array, with arbitrarily small additional errors before it. Here \(s_\mu(r)\) is the actual relative-translation reading at radius \(r\), hence the unit reading in the dilated law. The constants \(C,D\) are uniform in the array, error tolerance and source scale on the indicated family. Each measurement is supported within \(C_\epsilon r\) of its center, where \(C_\epsilon\) is independent of the number of cells. For arrays with step radii tending to zero one may send the tolerance to zero slowly so that this physical footprint shrinks. The individual tests in (1) are the original unmodified magnetic pairs.

## Off-diagonal bounds before inversion

In unit coordinates fix a nonzero nonnegative smooth \(h\) in a small open subset of the empty strain collar. Use \(P=X(h)^2-\mathbb E X(h)^2\) divided by the same single-bump variance as the pair \(F\); scale, translate and normalize accordingly to obtain \(P_i\). The diagonal \(\mathbb E P_i F_i\) is strictly positive on each nonwhite normalized tangent by [local quadratic detection](positive-word-bond.md). It has a positive compact-family minimum \(u\), by magnetic moment continuity. The measurable subtraction is a scalar and leaves the spin support in the same patch.

Take the second common translation difference \(\widetilde P_i=P_i-2\tau_{rb}P_i+\tau_{2rb}P_i\) with \(|b|\) large. Its last two copies stay in empty patches and their individual covariance with \(F_i\) is bounded by \(C/|b|^2\) uniformly, by the two cross pairings and the single-bump variance estimate in the preceding paper. Thus the new diagonal \(a_{ii}\ge u/2\) on taking \(|b|\) sufficiently large, once and for all. Enlarge \(D\) to keep all translated patches away from every magnetic bump in every allowed array. Put \(a_{ij}=\mathbb E\widetilde P_i F_j\). For \(i\ne j\),
\[
             |a_{ij}|\le C_b (r/|c_i-c_j|)^4 .
\]
Indeed the same separated OS estimate bounds the centered two-cluster covariance on complex translation disks by \(C(r/d)^2\); just two derivatives of the collar translation cost another \(d^{-2}\), and the two differences supply \(r^2|b|^2\). The collar Gram has an upper bound on \(\ell^2\), by (2) of the preceding paper applied to the smooth positive profile \(h\) on both legs. Its variance normalization differs from that of \(f\) by a bounded factor on the compact family.

Divide row \(i\) and its original observable by \(a_{ii}\), and write the resulting cross matrix as \(I+E\). The absolute row and column sums of \(E\) are at most \(C_b D^{-4}\), by packing equal-radius balls in three dimensions. Fix \(D\) so both are less than \(1/4\). Deleting entries at distances greater than \(LDr\) costs at most \(C_b D^{-4}/L\) in these two norms, by dyadic summation. Write \(E_L\) for the truncated matrix.

## Local inversion on the actual probes

Use the polynomial \(B_k=\sum_{n=0}^k(-E_L)^n\) on the vector of normalized collar observables, then multiply each output by \(s_\mu(r)\). Its operator norm is at most \(4/3\), and its rows use only patches in a \((kLD+C_b)r\) neighborhood. All these patches still miss all the original bumps. In operator norm the normalized cross error is at most \((1/4)^{k+1}+(4/3)\|E-E_L\|\). Choose \(L,k\) for (1); the collar Gram upper bound and the bounded target readings give the variance bound there. This construction works also for an arbitrary bounded prescribed diagonal in place of the true readings.

At every fixed stage all inserted quantities are finite linear combinations of centered squares of ordinary smooth magnetic smears; the coefficients may be computed from the measured tangent or its convergent native Gram entries. Fixed-array magnetic moments transfer the two finite matrices in (1) to original spins. Taking mesh thresholds separately after fixing each array, radius and tolerance gives the shrinking-footprint diagonal. This calibrates a family of shrinking pair experiments through empty regions with bounded ordinary fluctuations. It does not supply a single distribution on arbitrary macroscopic masks or calibrate a mixed pair consisting of one bump from each of two different cells.
