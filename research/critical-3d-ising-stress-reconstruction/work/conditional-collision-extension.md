# Removing a tensor–source collision by conditional resampling

Take the original nearest-neighbor zero-field critical Ising probability measure on the lattice. A finite block surrounding a candidate insertion can be used to give a different **ordinary spin insertion** with exactly the same exterior readouts. It kills the terms in which a single magnetic spin enters the block. This yields an extension theorem for separated bulk sources that can pass through the tensor position. The theorem needs convergence on all genuinely separated configurations, including same-plane configurations at positive spatial separation.

## Exact block identity

For a finite block $B$ of sites write $p_B(s\mid\sigma_{B^c})$ for the joint Gibbs conditional probability of the signs $s$ in $B$. Every sign vector has positive conditional probability. For an observable $O$ supported on $B$ define
$$
 (E_B O)(\sigma)=
 \frac{2^{-|B|}\,\mathbb E[O\mid\sigma_{B^c}]}
      {p_B(\sigma_B\mid\sigma_{B^c})}.                                     \tag{1}
$$
The DLR specification evaluates both the numerator and the conditional table using just the exterior nearest neighbors of $B$. For example its weights on $s$ are proportional to the exponential of $\beta_c$ times the sum of $s_us_v$ over internal bonds and of $s_u\sigma_v$ over bonds leaving $B$. Hence (1) depends on the spins in $B$ and its one-site outer boundary. It is a single finite spin function and thus a spin polynomial at each fixed mesh, even if the table is large. In particular it preserves reality and spin-flip parity; using translated copies of the same block preserves translation covariance. Uniform ordinary norm bounds for this function are unnecessary below.

Let $F$ depend only on the exterior of $B$ and let $k_v$ be nonnegative integers on its sites. Summing the conditional probability table gives exactly
$$
 \Big\langle (E_B O)F\prod_{v\in B}\sigma_v^{k_v}\Big\rangle
   =\Big\langle O F\Big\rangle\;
          \prod_{v\in B}\mathbf1_{\{k_v\ {\rm even}\}} .                         \tag{2}
$$
Indeed the denominator of (1) cancels the conditional weight for each of the $2^{|B|}$ interior sign configurations. The remaining uniform sign average factors site by site. Thus a word with no interior mark sees exactly the original insertion. If one or several interior sites have odd multiplicity it sees zero. Marks of even multiplicity at any given site already multiply to one. The map preserves the vacuum expectation as well as every exterior mixed correlation.

There is an analogous exact statement for separated insertion blocks. If $B,D$ are at lattice graph distance at least two and support $O_B,O_D$, then
$$
                 \langle (E_B O_B)(E_D O_D)F\rangle
                         =\langle O_B O_D F\rangle
$$
for every $F$ outside both blocks. Indeed $E_D O_D$ is exterior to $B$, so (2) removes the first replacement. Then $O_B$ is exterior to $D$ and (2) removes the second. This works for a finite family with these gaps and for mixed replaced and unreplaced blocks. When an exact lattice reflection maps a buffered block into a disjoint block with this gap, (1) commutes with the reflection. Its reflected inner products, including the vacuum OS norm with this buffer, agree exactly with the original ones. The same holds with additional exterior probes on the two sides. It does not require independent thermal configurations and gives no estimate of an unreflected coincident norm.

## Extending a common three-dimensional kernel across the insertion

Work on a magnetic sequence of spacings tending to zero. Use $P_a(v)=a^{-3}b(a)\sigma_v$ for the unsmeared point normalization in the window convention, so the unchanged bulk field is $X_a(f)=a^3\sum_v f(av)P_a(v)$. The susceptibility convention simply uses $A_R^{-1}$ in place of $b(a)$. Let $O_{ij,a}(v)$ be one family of original spin readouts, with physical support shrinking to its center, uniformly on compact center regions. Suppose the following hold simultaneously for its fixed magnetic orders of interest, with one insertion family and the same magnetic sequence.

* At pairwise distinct $(x,y_1,\ldots,y_n)$ the kernel of $O_{ij,a}$ with the $n$ ordinary $P_a$ converges locally uniformly to $K_{ij,n}$. More explicitly one may use the piecewise constant nearest-site interpolation in all variables. Uniform convergence on native points to a continuous separated kernel also suffices.
* On the open set where the **external** points $y_i$ are pairwise distinct, $K_{ij,n}$ has a locally integrable extension in the joint variables $(x,\mathbf y)$ through each $x=y_i$. Use this ordinary $L^1_{\rm loc}$ extension for the target. No size, sign or convergence estimate for the original readout at a tensor–source collision is assumed.

Then there is a deterministic, slowly shrinking block around each center, independent of the external tests and magnetic order, such that (1) applied to this family gives the chosen $L^1_{\rm loc}$ extension as its mixed limit throughout that open set. In fact the interpolated modified magnetic kernels converge in local $L^1$ there. The result thus covers tensor smears crossing the magnetic supports and ordinary three-dimensional volume magnetic smears of mutually positive separation. Source heights relative to the tensor may vary continuously, provided the first hypothesis has already been proved on the genuinely separated configurations. An existing symmetry $O_{ij,a}=O_{ji,a}$ is preserved by the common block.

Here are details of the common mesh choice. Exhaust the joint open configurations by bounded boxes with external separations bounded below, for example center and all coordinates of size at most $N$, and $|y_i-y_j|\ge1/N$. Choose decreasing $r_N\downarrow0$ with $r_N<1/(20N)$; take a cube of lattice sup-radius $\lfloor r_N/a\rfloor$ around the nearest center site. Fixed geometry constants (or a smaller $r_N$) ensure its diameter, including rounding, is smaller than half the external distance bound. On the fixed-stage compact enlargements kept for the separated convergence, use source-to-center gaps $\ge r_N/2$ and inter-source gaps $\ge 1/(2N)$. For all sufficiently small $a$ at this stage the cube contains the support of $O_{ij,a}$ on the stage center box, and $a\ll r_N$. Choose thresholds also giving separated uniform errors at most $1/N$ for the finitely many tensor components and all orders $n\le N$ on these compacts. Increase the stage only at its common threshold on the given sequence. Thus block diameters tend to zero while retaining the complete initial spin formula.

On any fixed compact in the indicated open set the external sites are distinct for sufficiently small mesh. If an external site lies in the cube, the modified kernel vanishes by (2). On the complementary configurations it equals the original kernel exactly, with every continuum source distance from the center at least $r_N/2$. It therefore differs from $K_{ij,n}$ there by at most the stage tolerance. The omitted part of the target has absolute integral bounded by
$$
        \int_{\mathrm{compact}} |K_{ij,n}(x,\mathbf y)|
            \mathbf1_{\{\min_i |x-y_i|\le C r_N\}}\,dx\,d\mathbf y
                  \longrightarrow0 .                                          \tag{3}
$$
Only the target kernel appears on this thin set. Absolute continuity of its integral proves (3) since the finitely many collision diagonals have Lebesgue measure zero. This proves the stated local $L^1$ convergence and in particular a local uniform mass bound for the signed modified readouts.

Use $a^3\sum_v h(av)(E_B O_{ij,a})(v)$ to test the tensor. Its ordinary mixed products with the unchanged $X_a(f_i)$ give joint Riemann sums of the readout just estimated. For each smooth joint test of compact support in the above open set, replacing its values by those at the nearest grid site changes the pairing with the interpolated kernel by at most $C a\|H\|_{C^1}$ times the local absolute kernel mass on a slightly larger compact. This tends to zero. The same proof therefore gives convergence of joint distributions, and derivatives in the insertion coordinate pass to the limit by testing derivatives of $H$. If, for example, the chosen integrable tensor has the canonical two-source Yukawa divergence with its unit delta at each separate source, those contacts are obtained in the ordinary lattice mixed-product limit. The derivative of a locally integrable singular tensor can carry a point charge even when each modified readout vanishes in an entire shrinking neighborhood of that charge. A separately prescribed measure supported on the tensor–source diagonal would require its own contact term and is not produced by deleting the block.

This result isolates the localization issue in applying [the buffered box construction](compatible-box-charge.md) and the [planar source construction](planar-source-ward.md). The block operation removes a true spatial collision. If $x$ and $y_i$ are physically apart but have equal or nearly equal normal projections, (2) preserves their original response. Estimates restricted to a normal-time gap, or to a prescribed set of source heights, do not supply the separated convergence hypothesis across that remaining set. The argument makes no assertion for external source collisions, for an initial family not defined at the required bulk centers, or for a full stress distribution on the original model in the absence of this hypothesis.
