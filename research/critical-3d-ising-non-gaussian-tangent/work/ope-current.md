# Annular collision in the crossed current channel

Exploration note, 2026-11-23. This gives an annealed criterion from actual critical-current laws, not a Binder lower bound. The point is to separate the needed native mass from the amount of two-point overlap supplied by the scale geometry. A uniform conditional glue step based only on crossings of the two annular arms is false.

## Crossed channel

Take \(a,b\) near \(0\), \(c,d\) far away, for example in two small pairs at distance \(R\) from one another. All four marks are distinct. Use the original homogeneous critical free state and first work on a finite free graph. The weighted avoidance identity of [TC2–3](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/trace-current-avoidance.md) gives for the \(ac\mid bd\) channel
\[
 P_{\rm phys}:=\mathbb P^{ac,bd}(a\leftrightarrow b)
   =\frac{D_4(a,b,c,d)}{2G(a,c)G(b,d)}.
\]
Here \(D_4\) is the positive Wick-minus-four-point difference, and the probability uses only the two indicated currents. A positive lower bound, uniform in macroscopic four-window geometries with the required crossed weight, gives a mixed four-point deficit. For a Binder conclusion the geometry and weight must retain a positive fraction of the original normalized four-source measure, as for fixed nonzero separations in the earlier OPE criterion.

Let \(S\) be the native odd-edge source component for \(ac\). Let \(K\) independently have the \(bd\) sourced-plus-vacuum union component law. The fixed-endpoint comparison [§2, (9)–(10)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md) gives
\[
 P_{\rm phys}\ge \tfrac12\mathbb P(S\cap K\ne\varnothing).
\]
This comparison requires only one native arm and does not replace the physical currents by two independent augmented components.

## Annealed annular estimate

Let \(A_i=\{x:5s_i/4\le|x|_\infty\le7s_i/4\}\), where \(s_{i+1}\ge8s_i\), \(s_1\ge 8(1+|a|_\infty+|b|_\infty)\). Around the near pair take the following explicit two-point gates, with common constants:
\[
 G(a,x),G(b,x)\asymp g_i>0,\qquad
 \frac{G(x,c)}{G(a,c)},\ \frac{G(x,d)}{G(b,d)}\asymp1
 \quad (x\in A_i),\qquad
 \sup_{x\in A_i,\ y\in A_j}G(x,y)\le Cg_j,\quad g_j\le Cg_i\quad (i<j).
\tag{1}
\]
For instance the first and last gates hold if the selected annuli are comparable on the full shell \([s_i,2s_i]\), since \(x-a,x-b\) and \(y-x\) are there at the appropriate radii. The far-leg gate is separate. The local relative-gradient estimate in [GWI §1, (3)–(6)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-window-pair-source-iic.md) pays it on sufficiently small power windows, not on every fixed fraction of remote distance. One can also impose it on selected regular-direction geometries; no macroscopic family or universal regular variation is asserted here.

Write
\[
 B_i=\sum_{|u|_\infty\le 4s_i+2}G(u)^2,\quad
 \lambda_i=\frac{s_i^3g_i^2}{B_i},\quad
 \alpha_i=\frac{\mathbb E|S\cap A_i|}{s_i^3g_i},\quad
 L=\sum_i\lambda_i.
\]
Then
\[
 \boxed{\displaystyle
 P_{\rm phys}\ \ge\
 c\frac{(\sum_i\lambda_i\alpha_i)^2}{L+L^2}.}
\tag{2}
\]
The constants depend only on the comparison constants in (1), and not on the number of shells. This is a sufficient original-law OPE criterion. It uses no fresh-current restart, no approximation of a native mass from below by an augmented mass, and no independence between shells.

Indeed, set \(Z_i=|S\cap K\cap A_i|/(s_i^3g_i^2)\). Independence of the sampled records, and \(\mathbb P(x\in K)=G(b,x)G(x,d)/G(b,d)\), give \(\mathbb E Z_i\ge c\alpha_i\). For either the augmented law \(K\), or an *upper* bound for \(S\) obtained by independently augmenting \(ac\), the two-visit inequality (13) of the fixed-endpoint comparison gives, for \(x\in A_i,y\in A_j\),
\[
 \mathbb P(x,y\text{ visited})\le C G(x,y)(g_i+g_j).
\]
This includes \(x=y\) through \(G(x,x)=1\). On one shell the product bound for the independent records gives
\[
 \mathbb E Z_i^2\le
 \frac{Cg_i^2 |A_i|B_i}{s_i^6g_i^4}\le C/\lambda_i.
\]
For \(i<j\), (1) gives each record \(\mathbb P(x,y\text{ visited})\lesssim g_j(g_i+g_j)\lesssim g_i g_j\). The required \(g_j\le Cg_i\) holds for \(g_i=G(s_ie_1)\) by axial monotonicity. Thus \(\mathbb E Z_i Z_j\lesssim1\). Summing with deterministic weights \(\lambda_i\), the first moment is at least \(c\sum_i\lambda_i\alpha_i\), and the second is at most \(C(L+L^2)\). Cauchy–Schwarz on the event of positive count and the physical comparison prove (2). Finite-box formulas pass for fixed marks and fixed shells by fixed-source complete-record free exhaustion as used in the fixed-endpoint note; the upper bounds and comparisons are on the infinite-volume spin coefficients. No simultaneous window/exhaustion limit is used.

Thus it would suffice to pay \(L\gtrsim1\) and a weighted mean native mass fraction \(\sum_i\lambda_i\alpha_i/L\gtrsim1\), on the same original fixed-relative-scale OPE sector. The present estimate does not pay either there. Conversely for \(L\gtrsim 1\), a vanishing crossed deficit forces this weighted native mass fraction to zero on the tested configurations. The known bubble divergence is not such an attached native mass bound, and the lower bound on two independently augmented IIC meetings in [BI](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/independent-iic-intersections-and-bubble-growth.md) leaves the \(\alpha_i\) unpaid. In particular replacing a native arm by an augmented one on the first-moment side would remove exactly the remaining input. The forced path provides only \(\mathbb E|S\cap A_i|\gtrsim s_i\) on shells crossed by a guaranteed source path; this may be a vanishing fraction of \(s_i^3g_i\). GWI's existing small-power windows do not capture any fixed-relative-separation near pair. As recorded in [HR §5–6](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/hit-conditioned-iic-total-law-and-restart-boundary.md), replacing a short sourced factor by a fresh vacuum after a hit is not available.

## Conditional capacity over separated shells

The first-moment sufficient condition in (2) discards the geometry of an individual native record. There is a less restrictive condition retaining that record. Center all shells on the *augmented* root \(b\). Require only its half of (1): \(G(b,x)\asymp g_i\) and \(G(x,d)/G(b,d)\asymp1\) for \(x\in A_i\), together with the same cross-shell bounds. There is no lower bound on \(G(a,x)\), and no requirement that \(a\) be in the inner ball. The native arm must actually reach a shell to contribute. Set
\[
 S_i=S\cap A_i,\qquad
 H_i(S)=g_i\operatorname{Cap}_G^+(S_i)
       =g_i\sup_{\nu_i\in\mathcal P(S_i)}
                 \frac{1}{\sum_{x,y}G(x,y)\nu_i(x)\nu_i(y)},\qquad
 H_*=\sum_i H_i(S),
\]
with \(H_i=0\) for an empty shell. The original-law estimate is
\[
 \boxed{\displaystyle P_{\rm phys}\ge c\,E\frac{H_*}{1+H_*}.} \tag{3}
\]
For its proof fix the actual sampled \(S\). On each nonempty \(S_i\) take arbitrary nonnegative probability weights \(\nu_i\) on \(S_i\), and set \(Y_i=g_i^{-1}\sum_x\nu_i(x)\mathbf1_{\{x\in K\}}\). The one-hit formula gives \(E_KY_i\ge c_0\). With \(h_i=g_i/\sum_{x,y}G(x,y)\nu_i(x)\nu_i(y)\), the already paid two-hit estimate gives \(E_K Y_i^2\le C/h_i\) and \(E_K Y_iY_j\le C\) for separated shells. The latter holds pointwise for arbitrary \(S_i,S_j\), because the two-hit upper bound at \(x\in A_i,y\in A_j\) is at most \(C g_i g_j\), and each set of weights sums to one. Use weights \(h_i\) conditional on \(S\), ignoring empty shells. The weighted count has conditional first moment at least \(c_0\sum_i h_i\) and second moment at most \(C(\sum_i h_i+(\sum_i h_i)^2)\). Cauchy–Schwarz and optimization over each \(\nu_i\) give the displayed bound for the augmented meeting probability conditional on \(S\). The fixed-endpoint comparison and the expectation over \(S\) give (3), with zero assigned when all shells are empty. At fixed shells there are finitely many possible vertex sets and optimization is measurable; each nonempty set's simplex is compact and energy is strictly positive by its positive diagonal and nonnegative entries. Uniform weights yield the explicit lower certificate \(H_i\ge g_i|S_i|^2/\sum_{x,y\in S_i}G(x,y)\), but are not required.

This is an aggregation of the fixed-endpoint capacity test (14), not a replacement for the latter. In contrast to an unrestricted density lower bound in (2), (3) can be paid by a much smaller native set spread well in the covariance kernel, or by multiple individual shell capacities that are small but have a sum of order one. For a fixed OPE ratio, a bounded number of shells with radii comparable to \(R\) can be used; because the shells are now centered at \(b\), there are additionally strictly smaller shells, but a lower bound on their actual native reach from \(a\) is required. First-arrival conditioning is not part of (3). To advance, prove that \(H_*\) has a fixed positive lower quantile in the original crossed law at fixed OPE ratio, or find useful localization of sufficient capacity on a native approach to \(b\).

## Compatibility and the native mass gap

This uses the one-box mass second moment already in [Native and augmented collision, §Square-root native mass, (15)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md), but adds the separated-annulus summation with fixed crossed marks for OPE use. The positivity comparisons, one-/two-visit inputs and single-denominator capacity are all credited to the old fixed-endpoint note. In (3) the aggregation estimate is deterministic once the one native component has been sampled. No proof of the native input follows from the deterministic cross-shell cost.

For perspective, if \(G(z)\asymp(1+|z|)^{-p}\) uniformly, \(1\le p<3/2\), \(g_i\asymp s_i^{-p}\) and \(B_i\asymp s_i^{3-2p}\), so \(\lambda_i\asymp1\). The far-leg ratios are uniformly comparable as long as all shells stay a fixed fraction short of the remote port. In particular on the hypothetical \(A_c>0\) branch of [native momentum](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md), the proved uniform directional asymptotic \(G(z)\sim A_c/|z|\) supplies every two-point gate. At the same scales (2) still requires expected native mass of order \(s_i^2\) in a shell, not the linear mass supplied by a forced path. The strongest directly relevant [native mass lower tail, NMT5 and NMT31](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md) only reaches total mass scale \(\ell_s\asymp s^p\) for the complete Gaussian source mixture (also \(\ell_s\asymp s\) on the Coulomb branch from NMT1); it is not a statement of adequate \(s^{3-p}\) mass on a prescribed shell or after a fixed-pair conditioning. This mismatch remains even granting localization and the source transfer for free. The weighted thermal decomposition [NT8](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-thermal-response-and-even-remainder.md) does give an old lower bound on native shell edge mass by the positive local bond response (for fixed marks, replace the source variance with \(G(a,c)\) in the same finite parity derivative). Its nonnegative remainder consists of deleted-domain even-population loss. Neither term is proved to supply the required shell density.

There is a converse on the \(A_c>0\) branch that warns against aiming for this density on two-point grounds alone. Fix four independent nonnegative smooth mark profiles on separated OPE windows at fixed nonzero ratios, with common shell about the first pair at \(s=\rho R\) obeying (1) uniformly through these windows. With just this shell, (2) implies \(D_4(a,b,c,d)\gtrsim R^{-2}\alpha_1(a,c)^2\). The classical mixed-moment limit is Gaussian on this branch by [classical field limit, (4)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md). In its fourth-moment deficit, the normalization is exactly \(R^{-10}\) for the four unscaled mark profiles. Summing the lower bound over the two independent \(b,d\) windows (weight of order \(R^6\)) gives \(R^{-6}\sum_{a,c} f_a(a/R)f_c(c/R)\alpha_1(a,c)^2=o(1)\). Thus the original fixed-source native shell mean is \(o(R^2)\) after averaging over \(a,c\) against the fixed profiles. This does not prove the Coulomb branch occurs. It shows that (2) cannot extract positive shell density purely from those two-point gates, which already hold in that branch. The smaller-capacity test (3) is the more direct remaining geometric target.

## Path payoff at mesoscopic separation on the Coulomb branch

Still on the \(A_c>0\) branch, suppose \(r=1+|a-b|_\infty\), and the two far ports satisfy \(\min\{|c-b|_\infty,|d-b|_\infty\}\ge R\), with \(r<R/80\). Take separated shells centered at \(b\) with \(8r\le s_i\le R/8\). The augmented-leg ratio is comparable throughout them: both \(|x-d|_2\) and \(|b-d|_2\) are comparable on each shell, with uniform constants. The covariance asymptotic supplies \(g_i\asymp 1/s_i\) and the cross-shell estimates. Any native \(a\)-to-\(c\) path crosses all these shells. It traverses \(c_1s_i\) integer sup-norm levels in each shell. Pick one site per level. The sup-norm radius is 1-Lipschitz, so sites at levels \(k\) apart have sup-norm distance at least \(k\). Thus the uniform probability weights on these selected sites have energy at most \(C\log(2+s_i)/s_i\) by the upper Coulomb bound including \(G(0)=1\). These are genuine fixed-source paths in every record, and they give \(H_i\ge c/\log(2+s_i)\).

More generally, on any separated shell family where the one augmented arm's gates hold, the same traversing path and the actual MMS upper bound \(G(z)\le \bar g(|z|_\infty)\), \(\bar g(k)=G(ke_1)\), give
\[
 H_i\gtrsim\frac{s_i g_i}{L_{\rm ax}(s_i)},\qquad L_{\rm ax}(s)=1+\sum_{1\le k\le s}\bar g(k).
\]
This just keeps the precise one-shell transversal energy of [the fixed-endpoint path note, (16)–(17)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md) rather than using \(G(z)\lesssim1/|z|\). On a complete geometric shell sequence with \(L_{\rm ax}(s_i)-L_{\rm ax}(s_{i-1})\asymp s_i g_i\) and bounded consecutive \(L_{\rm ax}\) ratios, the resulting sum is comparable to \(\log[L_{\rm ax}(s_{\max})/L_{\rm ax}(s_{\min})]\), up to the first shell's term. Indeed \((L_i-L_{i-1})/L_i\le\log(L_i/L_{i-1})\le (L_i-L_{i-1})/L_{i-1}\). An order-one increment in this axial clock need not hold for the general branch. The current-window and relay restrictions remain as in [the earlier augmentation relay analysis](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/augmentation-relay-log-modulus.md); this calculation makes no path-crossing assumption beyond the one native arm's guaranteed presence on the tested shells.

Inserting the Coulomb estimate in (3) yields an actual conditional-branch crossed-current bound:
\[
 P_{\rm phys}\ge c\min\left\{1,\
       \sum_{8r\le s_i\le R/8}\frac{1}{\log(2+s_i)}\right\}.
 \tag{4}
\]
For a geometric progression of ratio eight, \(r\le R^\delta\) with fixed \(0<\delta<1\) gives an order-one collision probability for all large \(R\), uniformly in the displayed far-port geometry. For example there are at least \(c_\delta\log R\) shells and each contributes at least \(c/\log R\). If \(r=\rho R>0\) with fixed small \(\rho\), the *certificate* in (4) is only of order \(\log(1/\rho)/\log R\). This is a concrete distinction between two orders of OPE limits: the original two crossed currents can collide at order one on a mesoscopic OPE geometry even in the hypothetical Gaussian classical branch, while fixed-relative separations are the ones needed for a Binder floor. It is not an upper estimate on the actual fixed-relative collision probability. The underlying path-energy argument is the one-shell transversal of the old fixed-endpoint note; (4) sums its actual shell capacities against a harmonic weight tied to the nearby second root. The unweighted native-path capacity tested against a smooth bulk probe is a different criterion, with the Coulomb tube obstruction recorded in [Coulomb capacity and decorated native paths](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-coulomb-geometry.md).

## Annular crossing alone does not glue

The geometric obstruction is within TC6's exact two-current completion. Fix complete parity backgrounds consisting only of the two paths \((0,0,j)\), \((r,0,j)\) for \(0\le j\le R\) in the respective colors, with \(1\ll r\ll R\) or fixed \(r/R\) sufficiently small. Each is a legal parity background of positive probability in every finite free box containing the paths. Both parity paths cross every concentric annulus in the range \(4r\le s\le R/2\) with outer radius \(2s\). The two paths' separation is \(r\), and there is no other parity component transmitting a connection. Conditional on the backgrounds the remaining edges open at \(p=\tanh^2\beta_c\) independently. By the coupling bound \(\beta_c<1/3\) in [even current components §Critical coupling bound](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-defect/work/even-current-component.md), \(5p<1\).

Any connection must contain a self-avoiding all-completion bridge from the last vertex on the first path to the first subsequent vertex on the second, of length at least \(r\). Counting even paths in the whole cubic lattice gives
\[
 \mathbb P(\text{connect}\mid\text{specified parities})\le
 (R+1)\sum_{n\ge r}6\,5^{n-1}p^n
 \le C(R+1)(5p)^r .
\]
One can restrict to an annulus to obtain the same upper bound for its local glue. Since even global connection is exponentially unlikely for fixed \(r/R>0\), optimization over every possible independent completion opportunity in TC19 cannot supply a uniform positive conditional hazard on this parity information. This does not show that separated conductors are typical and does not rule out a history with less information, an average under the original parities, or a mechanism exploiting source-free parity loops. Those are genuine geometric inputs that the two-crossing condition omits.

## Fixed-ratio capacity: tested close-pair input

On a single shell of radius \(s\asymp R\), suppose the angular and far-leg gates hold and \(G(z)\lesssim(1+|z|_\infty)^{-p}\), \(g_s\asymp s^{-p}\). For a probability charge \(\nu\) on the original native shell set, let \(F_\nu(u)=(\nu\otimes\nu)(|x-y|_\infty\le u)\). The exact sufficient *type* of bound for \(H_s\gtrsim1\) in (3) is a scale-summed weighted close-pair estimate:
\[
 \sum_{\substack{u\text{ dyadic}\\1\le u\le Cs}}
             (s/u)^p F_\nu(u)\lesssim1 .
 \tag{5}
\]
Indeed, splitting distances, including the diagonal, into these shells bounds \(\nu^\mathsf T G\nu\) by \(Cs^{-p}\) times this sum. A sufficient but stronger example is \(F_\nu(u)\lesssim(u/s)^{p+\epsilon}\), \(\epsilon>0\), uniformly through the scales, on a fixed positive fraction of actual native records. For a single representative per radial level, one only controls \(F_\nu(u)\lesssim u/s\). In the Coulomb case this leaves the entire logarithmic sum, giving (4) rather than a fixed-ratio floor.

The direct existing two-visit argument does not supply (5). On comparable macroscopic source geometry, summing the augmented upper comparison over \(x\) in the shell and then over \(y-x\) within radius \(u\) gives
\[
 E\#\{(x,y)\in S_s^2:|x-y|_\infty\le u\}
 \lesssim s^3 g_s\chi_u,\qquad \chi_u=\sum_{|z|_\infty\le u}G(z).
\]
For a two-sided power with \(1\le p<3/2\), the upper bound at coarse \(u\asymp s\) is of order \(s^{6-2p}\), already larger than \(s^{2p}\), the squared mass from the scale of the only unconditional NMT lower-tail input even if it were localized to this shell and transferred to these endpoints. This checks the concrete failure of dividing the known close-pair upper budget by the known lower mass, not the law of the actual optimized charge. [Earlier stopped-band estimates](native-energy.md) constrain full containment in a prelisted family, or require a partly cooled Green-function estimate to constrain missed mass. Neither gives (5). In the Coulomb case, the previously documented filled tube of polynomial submacroscopic width can escape the paid narrow corridor while retaining only order \(s/\log s\) capacity; one transverse branch or more confinement exclusions therefore cannot substitute for a multi-radius bound on the weighted pair counts. No fixed-ratio shell capacity was obtained by either attempt.

## Same-color even completion does not repair a thin native arm

A local enlargement was tested after the [remote anchor](ope-heat.md) reduced the second current to one IIC. In the *first* finite-source current, reveal its complete odd graph. The positive counts on all parity-even edges are independent conditional on this graph, with parameter \(p_0=1-\operatorname{sech}\beta_c\). They can be embedded in independent Bernoulli edges of parameter \(p_0\) on the whole lattice, using arbitrary auxiliary independent indicators on odd edges, which are already occupied. Keep the actual native odd component \(S\), and add just the independent open components of this field meeting \(S\); call the result \(W(S)\). This is an occupied subconfiguration of the same original current, not its full occupied source component: it deliberately does not use additional odd edges of the other parity components. Since \(\beta_c<1/3\), \(5p_0<1\).

Under fixed two-sided \(G(z)\asymp(1+|z|_\infty)^{-p}\), conditional on a nonempty \(S\),
\[
 E\!\left[\operatorname{Cap}_G^+(W(S))\mid S\right]
 \lesssim \operatorname{Cap}_G^+(S)
       \left[1+\log\!\frac{|S|}{\operatorname{Cap}_G^+(S)}\right]^p .
 \tag{6}
\]
For its local version on a deterministic finite set \(A\), before optimization, one has for \(h\ge1\)
\[
 E[\operatorname{Cap}_G^+(W(S)\cap A)\mid S]
 \lesssim (1+h)^p\operatorname{Cap}_G^+(S\cap A^{+h})
          +C |A|e^{-ch}.
 \tag{7}
\]
Here \(A^{+h}\) is the sup-norm \(h\)-neighborhood. To prove this, a positive unit charge on the distance-\(h\) neighborhood of any set \(T\) can be pushed to nearest sites in \(T\). The old energy is at least \(c(1+h)^{-p}\) times the pushed energy by the two-sided kernel comparison and the triangle inequality. Thus the neighborhood costs at most \(C(1+h)^p\operatorname{Cap}_G^+(T)\) in capacity. A point of \(W(S)\cap A\) farther than \(h\) from \(S\cap A^{+h}\) can only be supplied by a self-avoiding Bernoulli path of length at least \(h\) starting at that point. Its probability is at most \(C(5p_0)^h\). Capacity is subadditive for this nonnegative kernel: split a normalized charge between the two sets, drop cross terms, and minimize the sum of the resulting two squared mass fractions divided by the separate capacities. Also \(\operatorname{Cap}_G^+(D)\le |D|\) by the diagonal \(G(0)=1\). This proves (7). In the global calculation, the same path count from vertices of \(S\) bounds the conditional expected number of added points outside its \(h\)-neighborhood by \(C|S|e^{-ch}\). Optimizing between this term and the near capacity proves (6).

For a path of \(O(R)\) vertices with Coulomb capacity of order \(R/\log R\), (6) gives only \(O(R\log\log R/\log R)\) after the even enlargement. More generally if \(S\) is contained in a polynomial-submacroscopic tube of radius \(R^\alpha\), \(0<\alpha<1\), about a path of length \(O(R)\), then at \(h=C\log R\) the sharper deterministic capacity bound for the widened tube gives the same \(O(R/\log R)\) order, with a negligible expected capacity contribution from outside. This uses the old [Coulomb tube estimate](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-coulomb-geometry.md) on the resulting tube of radius \(R^\alpha+h\), not just the uniform projection bound. These are conditional restrictions on this particular enlargement, not evidence that typical native paths lie in such tubes. Even completion alone therefore cannot convert an effectively one-dimensional backbone into the fixed-ratio Coulomb shell charge needed at the remote anchor. A genuinely new conditional-branch gain must use the distribution of the other odd components or new angular spread of \(S\) itself. The geometric rate for either remains unpaid.

The next actual alternating layer makes the limitation explicit. After revealing the full native odd record, the other odd components have the sourceless parity law on the deleted graph \(D=\mathbb Z^3\setminus S\) with its original normalizer, as in [native exterior-loop attachment](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-spreading-response.md). The artificial-use Bernoulli indicators above are independent of this law, conditional on the record. Let \(W_1\) additionally include every actual odd component \(C_u^{\rm odd}\) in \(D\) whose root \(u\) is in \(W(S)\). On a finite free graph, label switching for a pair of independent vacuum currents gives
\[
 P_D^{\rm odd}(u\leftrightarrow v)
 \ \le\ P_D^{\varnothing,\varnothing}(u\leftrightarrow v
          \text{ in the positive union})=G_D(u,v)^2 .
\]
The first inequality only adds a second vacuum for an upper bound. Thus with \(\psi(z)=C e^{-c|z|_\infty}\) an upper bound on Bernoulli connectivity,
\[
 P(v\in W_1\setminus W(S)\mid S)
 \le \sum_{u\in D}P(u\in W(S)\mid S)\,G_D(u,v)^2
 \le \sum_{s\in S}\sum_u\psi(u-s)G(u-v)^2.
 \tag{8}
\]
For fixed \(S\), conditional independence for the first sum is valid precisely because the selection \(W(S)\) has not revealed any other odd component. These upper bounds can be proved on finite boxes and passed for fixed native records and observation windows by exhaustion, then a nonnegative countable sum. On the Coulomb branch the last convolution is bounded by \(C\sum_{s\in S}(1+|s-v|_\infty)^{-2}\), not an exponentially decaying kernel. Its available per-seed bound summed over a ball of radius \(R\) is of order \(R\). So this actual first layer no longer has the perturbative tail of (7), and the inherited squared-kernel bound provides neither a contraction for repeating the exploration nor a positive capacity gain. No replacement of \(S\) by \(W(S)\) or \(W_1\) in (3) is justified by (6)–(8); to use the enlargement in a positive lower bound would also require a comparison valid for that changed geometry. Earlier augmentation-relay estimates compare whole meeting laws on specified serial or forest graphs; they do not give these conditional geometric estimates.

## A volume-filling Hausdorff limit does not control capacity

In the Coulomb case, let \(R\) be integer and choose integer \(m_R\to\infty\) with \(m_R^2=o(\log R)\). In the cube \([0,R]^3\), take the connected nearest-neighbor mesh \(T_R\) made up of the axis-parallel line segments whose two fixed coordinates belong to \(\{\lfloor jR/m_R\rfloor:0\le j\le m_R\}\), each extending across the entire cube. Every point of the cube is within \(O(R/m_R+1)\) of the mesh, so \(R^{-1}T_R\) converges in Hausdorff distance to \([0,1]^3\). There are at most \(3(m_R+1)^2\) line segments. The old Coulomb line-capacity upper bound \(CR/\log R\), and capacity subadditivity established above, give
\[
 \operatorname{Cap}_G^+(T_R)\le C(m_R+1)^2\,R/\log R=o(R).
\]
The same upper bound holds for any shell-restricted subset. Thus even a macroscopic set limit filling a whole cube cannot by itself pay the shell capacity in (3): subscale concentration of trial charges still matters. This is a deterministic geometry guard, not a statement that these meshes are admissible two-source parity records or typical native geometries.

## An adjacent marked edge does not renew a large exterior loop

Test the actual exterior-loop attachment of [the plaquette fibre theorem](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-spreading-response.md). Reveal the full original native record first, so the outside odd graph is sourceless on its actual deleted domain \(D\). On a finite free graph, for a proposed outside edge \(e=uv\), let \(t=\tanh\beta_c\), \(g_e=G_{D\setminus e}(u,v)\), and put \(q_e=P_D^{\rm odd}(\eta_e=1)\). High-temperature parity weight with the \(e\)-factor extracted gives
\[
 q_e=\frac{t g_e}{1+t g_e},
 \qquad
 \mathcal L_D(\eta\setminus\{e\}\mid\eta_e=1)
       =P_{D\setminus e}^{uv,{\rm odd}} .
 \tag{9}
\]
If \(g_e=0\), the conditioning is unavailable. On the event \(\eta_e=1\), deleting \(e\) does not change the vertex set of its component: in an even graph every edge of a nonempty connected component lies on a cycle. Write \(L_e(r)\) for the conditional probability that the resulting \(u\)-component has a vertex at sup-norm distance at least \(r\) from \(u\).

There is a uniform upper bound on the exact **product** cost:
\[
 \boxed{\quad q_e L_e(r)\le\tfrac12\pi_{\rm FK}^{\rm w}(r),\quad
 \pi_{\rm FK}^{\rm w}(r)=\phi_{\mathbb Z^3,\beta_c}^{\rm w}
                            (0\leftrightarrow\partial\Lambda_r)
                          \longrightarrow0 .\quad}
 \tag{10}
\]
Here the Bernoulli field used to compare spin models is an independent edge addition of parameter \(t\) to a *sourceless parity*, not the physical even-count field \(p_0\) in (6)–(8). Indeed, augment \(\eta\) by iid Bernoulli\((t)\) edges, writing \(\omega\) for the positive union. The joint weight for an even \(\eta\subseteq \omega\) is proportional to \(t^{|\omega|}(1-t)^{|E(D)\setminus\omega|}\), independent of the choice of even subgraph of \(\omega\). Summing over the \(2^{|\omega|-|V(D)|+k(\omega)}\) choices gives the free FK law with \(q=2\) and \(p=2t/(1+t)=1-e^{-2\beta_c}\). Conditional on \(\omega\), \(\eta_e\) vanishes for a closed edge or a bridge; otherwise toggling a cycle containing \(e\) shows \(P(\eta_e=1\mid\omega)=1/2\). The extension event implies \(u\)'s FK arm. Domain monotonicity gives the wired whole-lattice upper bound, and three-dimensional [critical magnetization continuity](https://arxiv.org/abs/1311.1937) implies that the wired FK state has no infinite cluster, giving the limit in (10). All finite estimates are uniform in the deleted free domain; for an infinite actual complement exhaust after fixing the native record, \(e\), and the arm radius. No conditioning on a growing observation window is passed to an IIC law.

If a length-\(\ell\) alternative detour for the edge survives in \(D\setminus e\), with \(\ell\) fixed independently of \(r\), then \(g_e\ge t^\ell\) by GKS and the exact chain correlation. Thus \(L_e(r)\to0\) *uniformly* on these locally well-conditioned attachments. This condition requires a detour in the unused domain itself, not a square containing deleted native sites. If the conditioning was cheap enough to occur with fixed positive probability, it has not produced a macroscopic branch with fixed positive probability. A rare edge may have a large conditional \(L_e\); e.g. a long isolated even cycle has that property and pays an exponentially small \(q_e\). The unconditioned birth of a long component touching \(u\), whether the designated \(e\) was used or not, is also at most \(\pi_{\rm FK}^{\rm w}(r)\) by the same coupling without the factor \(1/2\).

For integer \(r\ge2\), take the guard \(A=\Lambda_{r-1}(u)\cap D\). The [native confinement comparison](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-current-geometry.md#source-and-inherited-confinement-identity) yields
\[
 q_e\left(1-\frac{G_{D[A]\setminus e}(u,v)}
                    {G_{D\setminus e}(u,v)}\right)
 \le q_e L_e(r)\le\tfrac12\pi_{\rm FK}^{\rm w}(r).
 \tag{11}
\]
Thus the adjacent-pair domain response in this particular proposed renewal has no order-one product amplitude, even before applying a native plaquette toggle. At a fixed length transverse scale a toggle still transfers an already available component as the fibre theorem says; it does not supply the component.

The hit-law tilt is exact: if a source-preserving policy first chooses \(e\) with probability \(\kappa_e(S)\) given only the native record, then the law of \((S,e)\) on seeing \(\eta_e=1\) is proportional to \(Q(dS)\kappa_e(S)q_e(D_S)\). It is not the original native mark law. The bound also applies for an unexplored edge after revealing complete disjoint exterior odd components, insofar as the remaining exterior is again a genuinely sourceless deleted graph. A bounded number of such fresh seeds per tested scale cannot pay a macroscopic extension by the individual-arm test (10). Selection after partial exterior reveals need not retain a sourceless law, and pooling a growing family of overlapping candidates need not behave like independent trials. Neither possibility is ruled out here. The product obstruction is for the tested one-edge renewal, not for genuine many-seed odd-loop attachment or for the final fixed-ratio energy target.


A finite deterministic candidate family \(P\) in the remaining domain, or one chosen measurably from the native record alone, can be tested jointly without assuming independence. Write \(N_r^{\rm odd}\) for its count of occupied odd edges whose odd component exits radius \(r\) around the designated endpoint. Conditional on the native record,
\[
 \mathbb P(N_r^{\rm odd}>0\mid D)\le E[N_r^{\rm odd}\mid D]
 \le \tfrac12 E_{\phi_D^{\rm f}}
       \#\{e=uv\in P:e\text{ lies on an open cycle and }u\text{ has an FK arm to radius }r\}
 \le \tfrac12 |P|\pi_{\rm FK}^{\rm w}(r).
 \tag{12}
\]
There is also a nonovercounting form. In each FK sample let \(P_r(\omega)\) be the open proposed edges with an FK arm at the designated endpoint, and let \(k_r(\omega)\) be the rank of the restriction of the even cycle space of \(\omega\) to those edges. Then the exact conditional probability that some edge in \(P_r(\omega)\) is odd is \(1-2^{-k_r(\omega)}\), since the restriction is uniform on its image. This bounds the odd extension event above; it is not the probability of a long odd path. The rank equals \(|P_r(\omega)|+k(\omega)-k(\omega\setminus P_r(\omega))\), with \(k\) the number of components, by subtracting the two cycle-space dimensions. In particular, cycles concentrated around the same ports may drastically reduce the effective count. If all designated endpoints lie in a ball of radius \(\ell<r/2\), there is a different bound by one FK annular arm from that ball to distance \(r-\ell\) from its center, since any candidate extension implies this event. This bound needs no candidate count. For a cover by multiple such balls the corresponding annular arm probabilities can be summed. These tests exclude a fixed gain when the displayed cyclic-arm budget or cover probability vanishes; neither is shown to vanish for a growing family along a real length-\(R\) native arm.

The reverse implication fails on a simple fixed FK support even after requiring the arm's edges to be nonbridges. For a complete two-rail ladder with \(m\) unit plaquettes, every edge lies on a cycle. The uniform sourceless parity is the XOR of independent fair plaquette bits. Conditioning the first top edge to be odd fixes the first bit to one. For each subsequent cell, if its bit vanishes then both horizontal edges across that cell are absent, obstructing the odd arm. If every bit is one the entire top rail is an odd path. The conditional probability of reaching the last column is exactly \(2^{-(m-1)}\), even though the FK arm reaches it with certainty on this support. This is the one-vacuum, edge-conditioned variant of the earlier [two-source ladder test](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fk-parity-cut-transfer.md#5-a-fixed-endpoint-ladder-check). It excludes a support-uniform FK-to-odd lower bound of that kind, not a distributional estimate for critical FK on the actual deleted domain. A collective attachment proof still needs a lower bound on sufficiently spread long **odd** components after revealing the real native arm and honoring the selection tilt.

## Collective revelation of complete odd components

A guarded exploration does give a lower renewal inequality without ever conditioning a candidate on its own success. Keep the exposed native record fixed and write \(D\) for its actual sourceless deleted exterior. Before observing this exterior, choose an ordered finite list of candidate vertices \(u_1,\ldots,u_n\) in \(D\). The list and the tests may depend on the native record. Assign each candidate a deterministic good-record test \(B_i(T,\zeta_T)\) on the complete odd component record at \(u_i\), with the same test after every deletion. Examples include an oriented contact edge being odd, an excursion to a prescribed guard, and \(\operatorname{Cap}_G^+(T\cap A_s)\ge c/g_s\) for an OPE shell of interest. Use the original ambient \(G\) for the test, not a covariance updated to match the revealed domain. Write \(q_i=q_i(D)\) for the *unconditioned* probability of this test in one vacuum parity on \(D\). If an odd edge is required, \(q_i\) includes its occupation price in (9).

The reuse of unconditioned \(q_i\) goes through an exact lower comparison for whole records. On a finite free domain write \(Y_D=\sum_{\partial \eta=\varnothing}t^{|\eta|}\) for the vacuum high-temperature polynomial, with the product of the \(\cosh\) factors already **removed**. If the specified complete \((T,\zeta_T)\) has nonzero probability and \(T\cap U=\varnothing\), its probability after deleting \(U\) is multiplied by
\[
 \frac{Y_{D\setminus(U\cup T)}Y_D}{Y_{D\setminus U}Y_{D\setminus T}}\ge1 .
\]
The individual record weights factor as \(t^{|\zeta_T|}Y_{D\setminus T}/Y_D\) with all crossing parities zero. The inequality is the even-polynomial vertex log-supermodularity used in [native and augmented collision, (6)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md): the single-vertex insertion ratio \(Y_{A+v}/Y_A\) expands as a sum of positive products of incident \(t\)'s times even spin correlations in \(A\). These correlations increase by GKS when \(A\) is enlarged. Thus the insertion ratios increase, giving the displayed comparison. This is about exact component records disjoint from \(U\); it is not stochastic monotonicity of parity connectivity.

Reveal **all** complete components in candidate order, skipping candidates already in earlier components. This is a single original vacuum sample on \(D\). Its remaining conditional law is the vacuum parity law on the deleted complement after each complete reveal. Let \(U_{i-1}\) be the deleted union before inspecting candidate \(i\), and \(h_i\) the conditional probability of a new success there, zero when the candidate has been deleted. For an independent fresh vacuum parity in all of \(D\), apply the record comparison to records avoiding \(U_{i-1}\). Then
\[
 h_i\ge q_i-P_D(C_{u_i}\cap U_{i-1}\ne\varnothing,\ B_i)
      \ge q_i-\sum_{v\in U_{i-1}}G_D(u_i,v)^2 .
 \tag{13}
\]
If \(u_i\in U_{i-1}\) the first subtracted probability equals \(q_i\), so the same statement covers duplicates. The last bound uses only the already proved two-sourceless switching upper bound for odd connectivity. Because the list was chosen before reading this exterior, \(U_{i-1}\) is exactly the union of the components of the earlier list members in the original sample, irrespective of which ones were skipped. Set \(\Gamma=\sum_i q_i\) and \(\mathcal L=\sum_i\sum_{v\in U_{i-1}}G_D(u_i,v)^2\). Averaging in the original exterior law proves
\[
 E_D\mathcal L\le \sum_{j<i}\Xi_D(u_j,u_i),\qquad
 \Xi_D(x,y)=\sum_{v\in D}G_D(x,v)^2G_D(y,v)^2 .
 \tag{14}
\]

Here is the resulting guarded first-success inequality, valid when \(\Gamma>0\):
\[
 P_D(\text{at least one new successful component})
 \ \ge\ 1-e^{-\Gamma/2}
          -\frac{2}{\Gamma}\sum_{j<i}\Xi_D(u_j,u_i) .
 \tag{15}
\]
All \(h_i\) are defined even after the first success, by the same full-reveal protocol. The process \(\mathbf1_{\{\text{no success through }i\}}\exp(\sum_{j\le i}h_j)\) is a nonnegative supermartingale, since its conditional one-step multiplier before success has mean \((1-h_i)e^{h_i}\le1\). On no success and \(\mathcal L\le\Gamma/2\), (13) makes this final process at least \(e^{\Gamma/2}\). Markov on that process and on \(\mathcal L\) gives (15). This loses only an overlap budget, counts no component twice, and does not replace a deleted domain by an independent original model. The fresh copy is solely the comparison measure in (13). For an infinite actual exterior, keep the full native record and finite candidate list fixed before exhausting free boxes. Parity is dominated by FK with the vanishing wired arm from (10), uniformly over these deleted domains; finitely many root components are almost surely finite and their complete-record laws converge by fixing a large guard then exhausting. Thus (13)–(15) pass with no uniform limit for growing candidates assumed.

In the original model the infrared upper bound gives \(\Xi_D(x,y)\le C/(1+|x-y|_\infty)\), unconditionally. For separation \(d\ge2\), near either endpoint sum the \(O(d)\) mass of \((1+|v-x|_\infty)^{-2}\) against an \(O(d^{-2})\) upper bound for the other factor; the rest is bounded by dyadic radii \(s\gtrsim d\) with summable contribution \(O(1/s)\). At \(d<2\), summability of the fourth power gives a uniform bound. Thus for \(n\asymp L/\ell\) eligible ports on distinct radial levels spaced by \(\ell\) along a trace of extent \(L\), the overlap budget is \(O(n\log(2+n)/\ell)\). If each isolated test had \(q_i\ge q\), choosing the spacing of order \(\log L/q\) would make this budget a sufficiently small fraction of \(\Gamma\), and \(Lq^2\gtrsim\log L\) with a sufficiently large constant would make the right side of (15) positive. For an excursion of mesoscopic radius \(s\) with a hypothetical per-port lower \(q_s\gtrsim s^{-\alpha}\) and \(L\asymp R\), this pays \(s=R^\delta\) with \(2\alpha\delta<1\), if the required eligible ports and test probabilities survive in the same actual deleted domain. Neither this lower tail nor the supply of such ports is proved. A prescribed short local alternative detour by itself only makes the individual edge conditioning available; it does not pay \(q_s\).

On the positive Coulomb branch the budget is intrinsic: \(\Xi_D(x,y)\lesssim G(x-y)\), so sample the list independently from a preassigned nonnegative probability charge \(\nu\) on eligible ports with all \(q_i(D)\ge q\). Duplicate selections incur the diagonal term in (14). After averaging the list, \(E\mathcal L\lesssim n^2\nu^\mathsf T G\nu\). Taking \(n\) a sufficiently large constant times \(q^{-1}\) shows that \(q^2\operatorname{Cap}_G^+(\text{eligible ports})\) sufficiently large suffices for a positive probability of a good component under the original exterior law; the radial spacing bound is one explicit charge. This does not assume any lower bound on the isolated hazard from FK alone.

Finally, (15) pays only **finding** an exterior component. To transfer it, the actual [plaquette fibre theorem](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-spreading-response.md) needs a predetermined compatible family (disjoint attached reference components or a stable native core when its anchor edges are removed); it then retains trial-charge capacity with its fixed Bernoulli factor. One qualifying component of capacity \(\gtrsim1/g_s\) in the target shell \(A_s\), if attached with a controlled fibre or inverse load, supplies \(H_s\gtrsim1\) in (3). A single mesoscopic excursion of capacity \(s\) located at distance \(\asymp R\) from the anchored root instead pays only \(O(s/R)\) at the Coulomb scale; many such finds require both retention and a cross-component energy bound, not simply a hit count. Choosing a first-success plaquette after exterior reveals can have large inverse surgery load under the original law; (15) has not paid it. Thus the new collective result removes dependence from the guarded search with an explicit budget, without proving the remaining native shell capacity.

## Protected plaquette fibre: the exact exterior law

Here is a restricted record-invariant retention mechanism for (15). On a finite cubic free graph, fix the two source marks, a canonical complete native record \((S_0,\zeta_0)\), and a predetermined vertex-disjoint family of plaquettes. Each has an occupied anchor \(u_iv_i\) in \(\zeta_0\) and an opposite edge \(e_i=p_iq_i\) in \(D=H\setminus S_0\). For the protected-core branch of retention, require that deleting all these anchors from \(\zeta_0\) leaves a connected subgraph on *all* vertices of \(S_0\), containing both source marks. This protects the native core regardless of the tested toggle outcomes. The canonical law itself needs no such stability. The fibre event is that, from the parity outside the tested plaquettes, the canonical choice of the two crossing edges absent at every plaquette is possible and has exactly the specified core record. This event is determined by edges outside the tested plaquettes; no good exterior component or exterior disjointness is required in the conditioning. If the specific arrangement has no compatible canonical core record, that stratum is unavailable.

For each such outside record, the canonical odd graph is uniquely \(\zeta_0\cup\eta_D\), where \(\eta_D\) is sourceless on \(D\) and its edge \(e_i\) is reconstructed from the outside parity values. Conversely every sourceless \(\eta_D\) occurs in one such fibre. The two plaquette choices have the exact weight ratio \(t^{2-2\eta_D(e_i)}\) of the [old plaquette fibre](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-spreading-response.md). After summing the original-current fibre choices, the canonical exterior has law
\[
 \mathbb P_D^{\rm can}(\eta_D)
 \ \propto\ t^{|\eta_D|}\prod_i(1+t^{2-2\eta_D(e_i)})
 \ \propto\ \prod_{e\notin\{e_i\}}t^{\eta_D(e)}
              \prod_i \left(\frac{2t}{1+t^2}\right)^{\eta_D(e_i)} .
 \tag{16}
\]
Thus it is exactly sourceless on the *same deleted domain* with coupling \(2\beta_c\) on the opposite-edge matching and \(\beta_c\) elsewhere. In particular simply using the undoubled vacuum on that domain would give the wrong canonical law. This is a marginal and then a conditional distribution of the original physical current, not a new sampling prescription: given this canonical exterior, the actual plaquette bits are independent with probabilities \(t^{2-2\eta_D(e_i)}/(1+t^{2-2\eta_D(e_i)})\ge p_*:=t^2/(1+t^2)\). If a test of a canonical complete exterior component finds a qualifying component touching \(p_i\) (or \(q_i\)) for an index \(i\), choose an index using only this canonical exterior. The selector is unchanged under every within-fibre toggle. Conditional on that exterior, activation of the selected ear has probability at least \(p_*\) and, under the protected-core requirement, the fibre theorem includes that whole canonical component in the actual native record. This gives (15), applied to the doubled matching law in (16), followed by fixed-factor capacity retention, **within this protected stratum**. No inverse surgery multiplicity is incurred there. The probability that a predetermined or genuinely outside-edges-selected family has such a protected stratum in the original native law is not bounded below here. In particular a family chosen after reading tested bits is not covered.

### Sparse doubled matching retains the overlap kernel

Let \(G_0\) be the undoubled \(D\) correlation. Assume the opposite edges' selected endpoints occupy distinct sup-norm radial levels separated by \(\ell\) about a fixed reference point, with \(\ell\ge L_0\log(2+n)\) and \(L_0\) a sufficiently large model constant. Denote their \(2n\) sites by \(P\) and \(k(x,y)=(1+|x-y|_\infty)^{-1}\). The actual \(G_0\) is bounded by \(Ck\) uniformly in \(D\). For \(G_s\) increasing the opposite-edge couplings by \(s\beta_c\), \(0\le s\le1\), the two-point derivative and the Lebowitz inequality give the entrywise matrix comparison \(G_s'\le G_s V G_s\), \(V\) the nonnegative swap matrix on each opposite pair weighted by \(\beta_c\) and zero elsewhere. Its cooperative comparison with the equality Riccati solution gives
\[
 G_s(P,x)\le (I-sG_0(P,P)\beta_c J)^{-1}G_0(P,x),
 \tag{17}
\]
where \(J\) swaps the two sites in each pair. For example, the equality solution is obtained by summing \(G_0+sG_0VG_0+s^2G_0VG_0VG_0+\cdots\). The comparison follows on each finite graph by entrywise differential comparison: increasing any matrix entry increases every entry of \(MVM\) on nonnegative matrices, so an upper equality solution started infinitesimally above \(G_0\) cannot be crossed before any fixed time in its interval of existence. Equivalently, the sum of positive parts of the difference obeys Grönwall on the bounded interval. The inverse is valid on all of \([0,1]\) since its matrix has maximum row sum at most \(2\beta_c+C\log(2+n)/\ell<1\). Here \(2\beta_c<1\) follows from the rigorous bound cited above. This is a ferromagnetic two-point comparison, not monotonicity of the sourceless parity components.

To retain decay in (17), split \(sG_0(P,P)\beta_c J\) into its local two-by-two blocks and off-block entries. The inverse of each \(I-\text{local block}\) has row norm bounded by \((1-2\beta_c)^{-1}\). Multiplying off-block entries by these inverses gives a nonnegative matrix \(B\), with diagonal blocks zero, row sum \(\delta\le C\log(2+n)/\ell\), and block entries bounded by \(Ck_{ij}\), with \(k_{ij}\) measured between selected endpoints. Let \(U=(I-B)^{-1}\) and \(K=\max_{i\ne j}\|U_{ij}\|/k_{ij}\), using maximum-row block norm. From \(U=I+BU\), \(\|U\|_\infty\le(1-\delta)^{-1}\), and
\[
 k_{i l}k_{l j}\le k_{ij}(k_{i l}+k_{l j})
\]
by the triangle inequality, one obtains \(K\le C+C K\log(2+n)/\ell\). Thus off-block inverse entries are bounded by \(C k_{ij}\). For arbitrary \(x\), the same kernel inequality controls \(\sum_j k_{ij}k(u_j,x)\le Ck(u_i,x)\): both row potentials are bounded because \(|x-u_j|_\infty\) is at least the difference between their radial levels, with one nearest port accounted for separately. The one-step endpoint shifts within each pair only affect constants. It follows that
\[
 G_1(u,x)\le C(1+|u-x|_\infty)^{-1}\quad(u\in P),
 \qquad
 \Xi_D^{\rm can}(u,v)\le C(1+|u-v|_\infty)^{-1}\quad(u,v\in P).
 \tag{18}
\]
The last inequality uses the same convolution of two inverse-square bounds as (14). The same comparison holds after further vertex or edge deletions, or weakening of surviving couplings: the retained boosts form a subset of the same matching, the undoubled graph comparison only uses GKS and the ambient infrared bound, and all radial row-sum budgets only decrease. For fixed \(S_0\), marks and family, the canonical event is finite-range because it specifies a finite core and its finite edge boundary. Equation (16) therefore passes to the infinite free extent by taking outer limits first at fixed family; the finite matching reweighting has a bounded density at each fixed family size. The estimates (17)–(18) are uniform in the outer graph and pass on fixed two-point coefficients. These upper estimates recover the same overlap budget for the canonical law, but give neither isolated good-component hazards nor a positive probability of protected core strata, and do not authorize a dense field of doubled bonds.

### Disjoint exterior components instead of a protected core

For the same canonical law (16), an alternative to the all-anchors-removable requirement is the other branch of the old fibre theorem: the canonical \(T_i=C_{p_i}^{\rm odd}\cup C_{q_i}^{\rm odd}\) should be pairwise disjoint. Test this as an *event* under the unconditioned doubled exterior, not as another hypothesis in the law (16). Under (18) two-vacuum switching bounds
\[
 P_D^{\rm can}(\exists i<j:T_i\cap T_j\ne\varnothing)
   \le \sum_{i<j}\ \sum_{\substack{u\in\{p_i,q_i\}\\v\in\{p_j,q_j\}}}
                       G_1(u,v)^2
   \le C n/\ell^2 .
\]
The last sum uses the inverse-square power of the separated radial levels. Thus subtract \(Cn/\ell^2\) from the lower first-success probability in (15), then use the same \(p_*\) retention factor on the disjointness event. Each removed anchor is then replaced by its own exterior detour, and other selected ears cannot cut that detour in a shared odd component. This pays retention in a sparse compatible canonical family even if removing all its anchors by itself disconnects \(S_0\). With \(n\asymp L/\ell\), the overlap-of-ears cost is small when \(L/\ell^3\ll1\); at the weakest radial first-success threshold of the preceding section, \(\ell\) of order \(\sqrt{L\log L}\) meets it. It remains necessary that the original canonical stratum supply enough such eligible ears with a good isolated hazard. This neither proves a typical supply of ears nor changes the source law.

### The per-record cost of the matching boost

For a specified complete even record \((T,\zeta_T)\), its exact boosted-to-original probability ratio on \(D\) is
\[
 \prod_{\substack{i:e_i\text{ odd}\\\text{in }\zeta_T}}
     \frac{\tanh(2\beta_c)}{t}
 \frac{Y_{1,D\setminus T}}{Y_{0,D\setminus T}}\frac{Y_{0,D}}{Y_{1,D}} .
 \tag{19}
\]
The partition cost sees every boosted edge through the domain response, not just the ones in \(T\). Indeed \(\partial_{\beta_e}\log Y_D=G_D(e)-\tanh\beta_e\); at an edge surviving \(D\setminus T\) the two \(\tanh\) terms cancel, leaving the nonnegative deletion difference \(G_{s,D}(e)-G_{s,D\setminus T}(e)\) in the penalty. A removed edge contributes \(G_{s,D}(e)-\tanh\beta_e\). In the sparse regime of (18), the absolute change in \(G_{s,D}(p_i,q_i)\) when deleting \(T\) is at most \(C\min(1,\sum_{z\in T} k(p_i,z)^2)\): remove the at most \(6|T|\) incident couplings along a monotone interpolation and integrate the same Lebowitz derivative upper bound, with both marked endpoints ports so (18) applies throughout. If one endpoint was removed, it is an isolated spin at the end of that interpolation and the resulting two-point is zero. The lost \(\tanh\) term can only reduce this upper bound on the penalty. Consequently, for a candidate \(i\) whose whole good record \(T\) is contained in a ball of radius \(s_0\le\ell/4\) about its port and has \(|T|\le C_0\ell^2\), (19) is bounded below by a fixed positive constant. Its own edge costs \(O(1)\); the other edges' costs sum to \(O(|T|/\ell^2)\) by the radial spacing. Thus a truly guarded original isolated hazard at such mesoscopic size transfers to the doubled law at constant loss and can then use (15) and the fixed retention factor, provided the protected stratum is available. For a macroscopic excursion or an arbitrary after-the-fact family, (19) does not give such a constant. Revealing some complete exterior components inside an already fixed family leaves the corresponding doubled weights on the remaining deleted domain, but adding new test squares after reading their bits is not a valid way to refresh this fibre.

## Invariant dominoes along an actual source trail

Continued in [Invariant dominoes along an actual source trail](native-trail-domino.md).

## A fixed-ratio path payoff on actual SQ scales

Use the same original single native \(ac\) arm and the physical comparison in (3). The inherited [SQ11–SQ15](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md) hold on an unbounded critical sequence with \(h_R\gtrsim R^{-3/2}\) and an axial past-scale upper \(q(k)=G(ke_1)\le C h_R[(R+1)/(k+1)]^{3/2}\) up to every fixed test margin inside the record. Together with \(q(k)\le C/(1+k)\), this gives, for \(s\asymp R\) in those margins,
\[
 1+\sum_{k\le Cs}q(k)\ \lesssim\ 1+\log_+(R^3h_R^2).
 \tag{59}
\]
Indeed the two upper bounds cross at \(k+1\asymp R^3h_R^2\); using the infrared bound below the crossover gives the logarithm, and the \(3/2\) envelope above it gives an \(O(1)\) tail. If the crossover exceeds the upper integration limit simply truncate the logarithmic part. The positive \(O(1)\) diagonal covers the bounded-crossover case.

Choose broad positive separated near and far source windows of fixed shapes: \(a,b\) lie in the inner ball of a shell of width and radius fixed multiples of \(R\) about \(b\), while \(c,d\) are outside at larger fixed multiples; the near-pair separation can be a fixed small positive \(\rho R\). Keep the shell, the windows and all relevant displaced pairs inside the SQ margins, with the augmented \(b\)-shell and shell-\(d\) distances bounded below by fixed multiples of \(R\). The genuine \(a\)-to-\(c\) native path crosses a sequence of \(\asymp R\) radial levels of that shell on every record. One vertex per level gives energy \(\lesssim R^{-1}[1+\log_+(R^3h_R^2)]\) by (59) and MMS. The augmented one-/two-visit comparison on the actual \(bd\) window has \(g_i\asymp h_R\) by SQ. The one-shell case of (3) therefore yields, uniformly over the separated mark windows,
\[
 P_{\rm phys}\ \gtrsim_\rho\
  \frac{Rh_R}{1+\log_+(R^3h_R^2)}
 \ \gtrsim_\rho\ R^{-1/2}.
 \tag{60}
\]
The first displayed expression is bounded above by a fixed constant since \(Rh_R\lesssim1\). The second inequality follows by putting \(A=R^{3/2}h_R\gtrsim1\), because \(A/[1+\log_+(A^2)]\) has a positive infimum in that range. This proves a lower bound on an actual fixed-ratio crossed law without assuming the Coulomb branch or using two independently augmented arms. Positive broad averaging preserves (60) by pointwise uniformity and the crossed weights \(G(a,c)G(b,d)\asymp h_R^2\), but does not turn it into an order-one floor.

There is a sharper distinction at bounded SQ height \(A=R^{3/2}h_R\asymp1\). The selected linear traversal then has \(\operatorname{Cap}^+_G\asymp R\): (59) gives the lower and the diagonal gives the upper \(\operatorname{Cap}^+_G(S)\le|S|\). To pay (3) even in this regime, a shell-supported optimized native charge must have at least \(c/h_R\asymp R^{3/2}\) eligible vertices. That count is already the order of the *augmented* one-visit mean in the shell, \(R^3h_R\asymp R^{3/2}\). Thus a small extra gain over linear length cannot suffice here: success would require recovering a nonvanishing share of the augmented mass scale **in the native law**, plus controlling its energy. On the other extreme \(h_R\asymp R^{-1}\), the same guaranteed charge gives \(1/\log R\), as in the Coulomb benchmark, rather than a fixed lower constant. Neither observation bounds the true native shell from above. The crossover bound is a finite-size baseline; the required native geometry remains open.

## Low SQ height: transfer of the Gaussian native lower tail to a separated window

Suppose along an SQ subsequence \(R^{3/2}h_R\asymp1\). The Gaussian lower-tail scale in [NMT1 and NMT5](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md) is \(\ell_s=\lambda_s/\mathcal B_s\), **not** \(h_R^{-1}\). Fix a large constant \(M\) and then choose a fixed small \(s/R=\delta>0\), so \(Q_{Ms}\) and a surrounding margin lie well inside the SQ record. For this Gaussian width \(s\), one has
\[
 \lambda_s\asymp_\delta R^{3/2},\qquad
 \mathcal B_s\asymp_\delta\log R,\qquad
 \ell_s\asymp_\delta R^{3/2}/\log R.
 \tag{61}
\]
For the upper bounds, sum the SQ \(3/2\) envelope inside the record (\(G^2\) contributes a logarithm); beyond the record use axial monotonicity and MMS to bound \(G\) by \(C h_R\), then sum Gaussian tails. The lower bound on \(\lambda_s\) follows from the SQ lower on \(Q_s\), and the lower bound on the actual \(\mathcal B_s\) is [SQ5](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md). The missing logarithm is intrinsic to the lower-tail scale furnished by NMT, not to the transfer below.

Let the native \(a,c\) source law initially be the **full** NMT Gaussian mixture \(\pi_s(a,c)=w_s(a)w_s(c)G(a,c)/V_s\), followed by its original one-current odd source component \(S\). Choose the constants in this order: first \(M\) so that containment failure is below \(1/8\) by NMT4; then \(\delta\) to fit the SQ margins; then a small constant \(t_0\) so that \(P(|S|<t_0\ell_s)<1/8\) by NMT5. Both endpoints belong to \(S\). Finally the source coincidence and close-source restriction can discard at most \(1/8\) by taking a fixed \(\epsilon>0\) small enough: Gaussian convolution, \(V_s\asymp s^3\lambda_s\), and the SQ past envelope give
\[
 \pi_s(|a-c|_\infty\le\epsilon R)
 \le C\lambda_s^{-1}\sum_{|v|_\infty\le\epsilon R}G(v)
 \le C_\delta(\epsilon+R^{-1})^{3/2}.
\]
Thus containment, the native mass event, and source separation have positive joint probability independent of \(R\). No containment theorem for the conditioned source-sector law is needed.

Partition the containing box into finitely many fixed rescaled small cubes of side less than \(\epsilon/20\). Pigeonhole the positive joint probability by the \(a,c\) cubes; one ordered pair works on a subsequence with a positive lower bound. Their separation is \(\asymp R\), and on that sector the Gaussian coefficients are bounded above and below by constants and \(G(a,c)\asymp h_R\). Hence the lower probability of the good event transfers to broad independent \(a,c\) distributions, for example the uniform law on the selected cubes, using pointwise upper domination of the restricted Gaussian pair probability by the uniform product. The cube partition can be refined by any further fixed factor to permit a chosen smaller positive OPE ratio. Choose independent broad marks \(b,d\) in two small cubes near the respective \(a,c\) cubes, disjoint from them and each other, so the two near-pair separations and the two crossed separations all lie in their assigned fixed positive ranges. All marks remain inside the available SQ margins.

Use one original native \(S\) and, *conditional on the endpoints only*, the independent \(bd\) source-plus-vacuum component \(K\) of (3). In \(Q_{Ms}\) remove the balls of radius \(\gamma R\) around \(b,d\), calling the resulting region \(\Omega(b,d)\). For any fixed good native record, the chance over \(b,d\) that a given vertex is removed is at most \(C(\gamma+R^{-1})^3\), by the upper density \(CR^{-3}\) of these broad marks. Choose \(\gamma>0\) small enough that the expected remaining mass is at least \(|S|/2\). At each retained vertex the augmented one-visit probability \(G(b,v)G(v,d)/G(b,d)\) is at least \(c h_R\). For \(Z=|S\cap K\cap\Omega(b,d)|\), the good-event lower thus gives \(E Z\gtrsim h_R\ell_s\gtrsim1/\log R\).

For the second moment use the **unconditioned** actual currents given the endpoints, never currents conditioned on the good event. The \(bd\) two-visit bound is \(C h_R G(v,v')\) on \(\Omega\). The native upper from augmentation is instead the endpoint-sensitive bound
\[
 \frac{C G(v,v')}{G(a,c)}
       [G(a,v)G(c,v')+G(a,v')G(c,v)].
\]
Multiplying the bounds cancels \(h_R/G(a,c)\) up to a constant. If \(|v-v'|\le |a-c|/4\), at least one of \(G(a,v),G(c,v')\) is \(O(h_R)\) by the SQ margins, and similarly for the other product. Thus summing the close part gives
\[
 C h_R
 \left(\sup_{a}\sum_{v\in Q_{Ms}}G(a,v)\right)
 \left(\sup_{v}\sum_{v'\in Q_{Ms}}G(v,v')^2\right)
 \lesssim R^3h_R^2\log R.
\]
For the remaining pairs, \(G(v,v')^2\le C h_R^2\), so summing the two source factors separately gives \(C R^6h_R^4\). Include repeated \(v=v'\) in the close bound with \(G(v,v)=1\): the one-visit identity is then precisely one of the two terms for each upper. These endpoint-sensitive estimates require no exclusion of neighborhoods of \(a,c\), which could remove more expected mass than NMT supplies. Since \(R^{3/2}h_R\asymp1\), they give \(E Z^2\lesssim\log R\).

Cauchy–Schwarz and the physical original-current comparison now yield on this subsequence of bounded-height SQ scales
\[
 \boxed{\quad \mathbb E_{\rm broad\ sector}\,P^{ac,bd}(a\leftrightarrow b)
       \ \gtrsim\ (\log R)^{-3} .\quad}
 \tag{62}
\]
The pointwise physical comparison is applied only given the original four marks and then averaged; the auxiliary augmentation never changes the law of the native arm. Because the four source regions are disjoint and all crossed \(G\)'s are \(\asymp h_R\), a fixed positive outer envelope transfers this deficit to its variance-normalized Binder with fixed constants. If desired, place \(b,d\) by fixed dyadic offsets smaller than one tenth the separation of the selected cube centers and refine all four cube widths by a further fixed dyadic factor; this realizes a small positive near/far ratio sector, not convergence only at a vanishing ratio. The physical scale here remains comparable to the original record scale \(R\) by fixed constants. All marked comparisons can be taken in the actual complete-record free state by fixed-\(R\) free exhaustion: first take the fixed Gaussian law and its complete-record facts at that width, then restrict to the fixed endpoint sector and use finite-window switching bounds. No rate of exhaustion uniform in \(R\) is needed.

Only the upper \(\mathcal B_s\lesssim\log R\) is used for (62); the Hardy lower in (61) diagnoses the precise size of the old \(\ell_s\), not a premise of the collision bound. Compared with NMT30 this puts the same logarithmic bound into an actual separated four-source fixed-ratio sector. It remains vanishing: it does not yield a non-Gaussian subsequence. No stopped-spin, Green forcing, or cross-readout comparison is used.

## Testing a short-distance split of the localized native charge

At bounded SQ height, let \(A=S\cap\Omega(b,d)\) in the sector of (62). The same broad-mark exclusion shows
\[
 P\bigl(S\subset Q_{Ms},\ |A|\ge cR^{3/2}/\log R\bigr)\ge c'
\]
for fixed \(c,c'>0\): condition on a good native record and use Markov on the removed fraction, whose mean is at most \(C\gamma^3\). Call this event \(E\) and let \(\nu_A\) be the uniform probability charge on \(A\). Here both source laws and broad \(b,d\) distributions are exactly as in (62). The one-region case of (3), with \(g\asymp h_R\), turns a bounded quantile of \(\nu_A^\mathsf T G\nu_A/h_R\) into its reciprocal scale for the physical collision. A quantile of order \((\log R)^2\) would remove one logarithm.

For a deterministic split \(1\le L\le c_0R\), with \(c_0\) smaller than a quarter of the fixed \(a,c\) gap, the endpoint-sensitive two-visit estimate in (62), now used only on the original native arm for an upper bound, gives
\[
 E\!\sum_{\substack{v,v'\in A\\ |v-v'|_\infty\le L}}
     G(v,v')
 \ \le\ C R^3h_R\,\mathcal B_{\le L},\qquad
 \mathcal B_{\le L}=\sum_{|q|_\infty\le L}G(q)^2 .
\]
Indeed one of the two endpoint legs in every product is \(O(h_R)\), canceling \(G(a,c)\) in the two-visit denominator, and the remaining source leg sums to \(O(R^3h_R)\). The other kernel factor is the explicit charge energy. On \(E\) this implies
\[
 E\!\left[1_E\frac{(\nu_A^\mathsf T G\nu_A)_{\le L}}{h_R}\right]
 \le C(\log R)^2\mathcal B_{\le L},
 \qquad
 1_E\frac{(\nu_A^\mathsf T G\nu_A)_{>L}}{h_R}
 \le C(R/L)^{3/2}.
 \tag{63}
\]
The latter bound is deterministic from the SQ past envelope and the probability charge. The two logs multiplying the short energy are from the squared lower mass in its denominator, not from differentiating any source normalization.

To get an \(O((\log R)^2)\) guarantee from the stated far upper itself requires \(L\gtrsim R/(\log R)^{4/3}\). At such a cutoff the paid short upper still includes \(\mathcal B_{\le L}\asymp\log R\), by the critical Hardy lower and the SQ upper; bounding that factor uniformly would instead require bounded \(L\). Applying the same averaged two-visit bound to the complementary band rather than the deterministic far upper simply partitions the original squared kernel, whose full cost is logarithmic. The older [NMT27–28](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md) gives a fractional moment of normalized short energy only after paying its \(K_s\asymp(\log R)^3\); it does not improve (63). Hence this short/far splitting of the uniform native charge, using the available estimates, does not remove any logarithm. This is not a lower bound on native energy: a genuinely better energy estimate on the good mass event or a nonuniform, provably better charge could still remove one.

## Combined lower bound without a bounded-height hypothesis

The sector transfer of (62), unlike its identification (61) of the exact mass scale, requires no bound on \(A_R=R^{3/2}h_R\). Keep \(M,\delta\) fixed as there. For \(s=\delta R\), \(\lambda_s\asymp R^3h_R\), and both the Gaussian bubble \(\mathcal B_s\) and the finite-window bubble needed for the second moment are at most \(C A_R^2\log(2+R)\). Indeed the SQ past envelope gives the shell sum \(CA_R^2/(1+k)\) up to the record margin, and the Gaussian tail past that margin is \(O(A_R^2)\) by monotonicity; for the finite-window bubble there is no tail. Combining the past envelope with the infrared bound would improve the displayed upper to \(CA_R^2[1+\log_+(R/A_R^2)]\), but is not needed here. The lower-tail probability in NMT5 is uniform at the deterministic scale \(\lambda_s/\mathcal B_s\), not only at bounded height. CT's containment probability is likewise uniform, and the close-endpoint estimate cancels \(h_R\) between its numerator and \(\lambda_s\). Thus the same subsequence pigeonhole and broad mark exclusions work whether or not \(A_R\) stays bounded.

In (62) the first moment is consequently at least \(c/\log(2+R)\). The near-pair part of the second moment is at most \(C A_R^4\log(2+R)\), and its separated part at most \(CA_R^4\). This gives the sector mean lower \(c/[A_R^4\log(2+R)^3]\). On the **same** sector one can also use (60): take the cubes and near-mark offsets sufficiently small compared to the separation of the selected \(a,c\) centers, then center a shell at \(b\) at, for example, a radius between one quarter and two fifths of that separation. The \(ac\) path crosses it; the distances to \(b,d\) are \(\asymp R\) with fixed constants, and all needed displacements fit the SQ margin by the choice of \(\delta\). The lower from (60) is at least \(c A_R R^{-1/2}/\log(2+R)\), using \(A_R\lesssim R^{1/2}\) by infrared. The maximum of the two lower bounds is at least their weighted geometric mean with weights \(1/5\) and \(4/5\), respectively:
\[
 \boxed{\quad
 \mathbb E_{\rm broad\ sector}P^{ac,bd}(a\leftrightarrow b)
 \ \ge\ cR^{-2/5}[\log(2+R)]^{-7/5}
 \quad}
 \tag{64}
\]
on an unbounded subsequence of actual SQ records. Here the exponent \(1/5\) is assigned to the \(A_R^{-4}\) term and \(4/5\) to the \(A_R\) term, so \(A_R\) cancels. As in (62), the same crossed weights and fixed outer plateau allow this as a lower on a normalized fixed-shape fourth deficit. This is an unconditional finite-size baseline, not an order-one bound.

## Testing a separated-source mass response at scale \(1/h_R\)

In NMT the mass-scale logarithm enters before any native charge is chosen. NMT13 upper bounds the **auxiliary** subcritical bubble by a critical local Gaussian bubble \(\mathcal B_s\) plus its susceptibility-dependent far tail. Integrating the original susceptibility differential inequality produces the term \(\mathcal B_s/u\) in NMT17. The row-sum estimate in NMT20 then divides this by \(\lambda_s\). At bounded SQ height \(\lambda_s\asymp h_R^{-1}\), so this term is of order \(\log R\), not a useful Laplace-transform upper, at \(u\asymp h_R\). The other term of NMT20 can be made small by choosing a large fixed prefactor in \(u=Lh_R\).

Changing the deterministic positive source to a localized cross-sector pair does not improve that row-sum proof. For coefficient functions \(f,g\ge0\) supported in a fixed \(O(R)\) box inside the SQ margins, local Schur bounds give
\[
 V_c(f,g):=\sum_{a,c}f(a)g(c)G_c(a,c)
 \le C R^3h_R\|f\|_2\|g\|_2 .
\]
The proof of NMT18 is termwise in the endpoints and so applies to the exact critical law with weights \(f(a)g(c)G_c(a,c)/V_c(f,g)\), preserving the *same* coefficients at the auxiliary temperature. But plugging \(V_{\beta(u)}(f,g)\le\chi_{\beta(u)}\|f\|_2\|g\|_2\) into that proof cannot yield a better denominator scale by reshaping \(f,g\). No native stochastic comparison between sources is used. Also at every fixed \(L>0\), the actual auxiliary bubble \(B_{\beta(Lh_R)}\) diverges along the sequence: finite-window correlations converge monotonically to \(G_c\) as \(Lh_R\to0\), and the critical bubble is unbounded. Thus an \(O(1)\) upper on the actual bubble is not a viable replacement for NMT13 there.

A direct test that avoids the susceptibility altogether is possible on the same separated sector, but requires a new temperature response. For fixed distinct marks \(a,c\), the original record identity (NMT18) and its sourceless exterior monotonicity give
\[
 E_{Q_c^{ac}} e^{-u|\xi|}
 \le \frac{G_{\beta(u)}(a,c)}{G_c(a,c)}
 \le C\exp[-c R m_{\beta(u)}],
 \qquad \beta(u)=\operatorname{arctanh}(e^{-u}\tanh\beta_c).
 \tag{65}
\]
Here \(|a-c|_\infty\asymp R\) within the SQ margins, and \(m_\beta\) is the actual axial spin mass. For the last inequality use MMS to bound \(G_\beta(a,c)\) by the axial correlator at that distance, the positive normal transfer measure to extract \(e^{-m_\beta\lceil |a-c|_\infty/2\rceil}\), and \(G_{\beta(u)}(\lfloor|a-c|_\infty/2\rfloor e_1)\le Ch_R\) by critical monotonicity and SQ. The lower \(G_c(a,c)\gtrsim h_R\) cancels this amplitude. The identity is first finite-volume for fixed marks, and passes by original complete-record free exhaustion at fixed \(R\); the auxiliary correlation needs only the ordinary spin limit.

If \(R m_{\beta(Lh_R)}\) were sufficiently large at some fixed \(L\) on the SQ subsequence, (65) with \(u=Lh_R\) would give a uniform positive chance for \(|S|\gtrsim_L1/h_R\) on the original separated sector, by the elementary Laplace lower-tail test and \(|\xi|\le3|S|\). Localization could then use the previously paid full-source containment and a sector of positive source weight. This derivation does not assume that the necessary response holds. The current SQ/NMT estimates at \(u=Lh_R\) do not give the required magnetic-mass crossover, nor directly a strict separated ratio below one. Thus this fixed-source test separates an exact bubble-free Laplace comparison from the missing attenuation estimate at distance \(R\); it has not improved the native lower tail.
