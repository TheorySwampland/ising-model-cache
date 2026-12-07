# Intersecting coordinate gaps and the magnetic contact on their intersection

Fix one of the [original magnetic subsequences](../input/foundation.md), with limit \(X\). For \(J\subset\{1,2,3\}\) install one complete cut \(x_j=s_j\) for each \(j\in J\), between lattice rows \(k_j,k_j+1\), where \(ak_j\to s_j\). Write \(F=(f_1,\ldots,f_n)\) for arbitrary ordinary smooth compact magnetic profiles. All the profiles may cross all the cuts. For \(S\subset J\) read the same spin word after replacing **each** of its spin locations \(p\) by
\[
       L_S(p)=p+\sum_{j\in S} e_j\,1_{\{p_j>k_j\}} .
\]
Denote this magnetic expectation by \(A_{a,S}(F)\). The coordinate maps commute, which specifies the reading also where the planes meet. Every summand is an original Gibbs spin experiment. For instance one may copy the indicated spins only in a large finite box containing the profiles, as in the [regional likelihood construction](sharp-region-translation.md). External closure cannot affect this reading. Define
\[
       W_{a,J}(F)=a^{-|J|}\sum_{S\subset J}(-1)^{|S|}A_{a,S}(F).
\]
At one plane this is precisely the ordinary one-step gap reading used to compute the [row Hamiltonian](crossing-plane-hamiltonian.md). At intersecting planes this definition uses the joint coordinate deformation. Identifying a product of different full-row logarithms with this reading would require a further theorem.

For \(h_j>0\) let \(A_{S,F}(\boldsymbol h)\) denote the same volume-source experiment on \(X\), shifting the future parts forward by \(h_j e_j\) in the directions \(j\in S\). Put \(D_\varnothing(F)=\mathbb E\prod X(f_i)\) and
\[
 D_J(F)=\lim_{\boldsymbol h\downarrow0}
 \frac{\sum_{S\subset J}(-1)^{|S|}A_{S,F}(\boldsymbol h)}
      {\prod_{j\in J}h_j}.
\]
These limits exist with independently decreasing widths. If \(c\) is the tangent's white covariance coefficient, the native limit is
\[
 \boxed{\displaystyle
 \lim_a W_{a,J}(F)=
 \sum_{\mathcal B}
 \left(\prod_{(B,p)\in\mathcal B}
 c\int_{\cap_{j\in B}\{x_j=s_j\}} f_{p_1}f_{p_2}\,dS\right)
 D_{J\setminus\bigcup_{(B,p)\in\mathcal B}B}
       (F\setminus\!\bigcup_{(B,p)\in\mathcal B}p).}                 \tag{1}
\]
Here \(\mathcal B\) is an unordered collection of pairs \((B,p)\), the \(B\)'s are disjoint nonempty subsets of \(J\), and the \(p\)'s are disjoint unordered pairs of magnetic slots. The empty collection contributes \(D_J(F)\). A single magnetic pair can carry two transverse cuts and produce a line integral. Three cuts on one pair evaluate \(c f_{p_1}f_{p_2}\) at the vertex. Distinct separated parallel cuts instead have the [separate-pair rule](multiple-plane-contact.md).

## Convergence of the microscopic difference

On test coefficients in direction \(j\), denote the pushforward by \(U_j\). It retains the past, leaves row \(k_j+1\) vacant and translates the future. With \(d_{a,j}=(I-U_j)/a\),
\[
 d_{a,j}f(ap)=1_{\{p_j>k_j\}}\frac{f(ap)-f(ap-ae_j)}a
     +a^{-1}1_{\{p_j=k_j+1\}}f(ap-ae_j).
\]
Telescope \(I-U_j^{\otimes n}\) along the ordered slots and multiply these identities over \(j\). In each term a map \(\nu:J\to[n]\) assigns exactly one differentiated slot to each direction. The other slots, before the assigned slot in that ordering, still carry \(U_j\). All maps belonging to different axes commute, even within one slot. Expand the differentiated slots into smooth bounded backward differences with half-space clips and normalized sharp rows. There is at most one normalized row per axis in the whole product. Several directions can act on one slot.

Here is a bound uniform in the cuts on compacts. Write \(R=1/a\), \(b\) for the spin normalization, \(G\) for its lattice two-point function before normalization and \(\chi_R\) for its box susceptibility. From the [original comparison](sharp-region-translation.md) we use \(b^2R^3\lesssim1/\chi_R\), \(\sum_{|v|\le CR}G(v)\lesssim_C\chi_R\), \(G(v)\lesssim(1+|v|)^{-1}\) and \(\chi_R\gtrsim R^{4/3}\). Apply the even Ising moment upper bound by pairings to the absolute coefficients. For a covariance pair with \(r\) normalized sharp rows in distinct coordinates, fix its relative displacement \(v\). At most \(O(R^{3-r})\) choices of one endpoint remain. Its normalized absolute contribution is thus \(O(1)\) after the \(v\)-sum. Odd moments vanish.

In the undifferentiated \(U_j\)'s a bounded smooth translation error costs \(O(a)\). Their extra vacant rows can also be suppressed. An unnormalized extra row in axis \(j\) costs \(O(a)\) in its pair if that pair has no normalized row in \(j\). Otherwise the normalized row lies on its *other* slot. Their two row conditions force \(v_j=O(1)\). In the latter case the displacement sum is \(O(R)\) by the infrared bound and the contribution is \(O(R/\chi_R)\). Additional row conditions only decrease these bounds. Thus all undifferentiated \(U_j\)'s may be replaced by the identity. This argument permits coincident source supports and a white component of arbitrary size.

To identify the remaining limit use the common translation invariance of the joint spin moment. Average every coefficient of a term under the same translation \(a\ell\), against \(a^3\kappa(a\ell)\) normalized to mass one, with \(\kappa\) smooth and compactly supported. Each normalized sharp row fixes one integer \(\ell_j\) and cancels its mesh weight \(a\). Each remaining clipped direction has just one half-space inequality in \(\ell_j\). Its endpoint depends on the coordinate of the slot marked by \(\nu(j)\). Shift this summation coordinate by that endpoint, turning it into a fixed half-line. The smooth coefficients and all their required differences are now ordinary functions of the magnetic labels and of the free averaging coordinates. Uniform Riemann convergence on the common compact box gives a smooth limiting joint test, also if several fixed coordinates belong to the same slot. The joint absolute moment measures have bounded mass on that box by the same pair estimate without rows. Ordinary mixed moment convergence extends to smooth joint tests by finite product approximation.

Denote the resulting transverse reading by \(M_X^\perp\). Equivalently it evaluates the formal marked tests by smoothing them *together* as just described, with
\[
 d_j f=\partial_j(1_{\{x_j>s_j\}}f)
      =1_{\{x_j>s_j\}}\partial_j f+\delta_{\{x_j=s_j\}}f.
\]
Then \(\lim_a W_{a,J}=\sum_{\nu:J\to[n]}M_X^\perp(\bigotimes_i\prod_{j:\nu(j)=i}d_j f_i)\). The value is independent of the averaging kernel by the microscopic construction. This also proves convergence when the lattice cuts move toward their specified macroscopic positions.

## Independent positive widths and the white contribution

Use the [magnetic Gibbs decomposition](gibbs-contact-flux.md) \(X=Y+W_c\) in law, with independent white Gaussian \(W_c\) and regular \(Y\). Its absolute regular moment densities are bounded by pairings of the locally integrable regular covariance \(K\), as in the [parallel contact calculation](multiple-plane-contact.md). Each positive gap is a volume-preserving injection of the original half-spaces into disjoint translated regions. Consequently the inner product of any two simultaneously transported profiles is unchanged. Wick expansion of \(W_c\) in the macroscopic experiment takes every contracted pair out as \(c\int f_i f_k\), independent of all widths. Only the regular slots undergo the rectangular differences.

For \(Y\) repeat the telescope above. Now \(d_{j,h}=(I-U_{j,h})/h\) consists of a clipped smooth difference quotient and \(h^{-1}\) times a strip of width \(h\) carrying the shifted profile. For each covariance pair at fixed relative displacement the center constraints in distinct coordinates give volume \(O(\prod h_j)\) over the normalized strips in that pair. Integrating \(K\) over a fixed compact displacement box gives a uniform bound, independent of all width ratios. An extra unnormalized vacant strip in direction \(j\) costs \(O(h_j)\) unless the pair already has a normalized strip in that direction. In that case its two endpoints require \(|v_j|\le h_j\), so the cost is at most \(C\int_{|v_j|\le h_j,\,|v|\le C}K(v)\,dv=o(1)\). Thus the unused \(U_{j,h}\)'s can again be suppressed. Average by a common translation. Each normalized strip averages its fixed coordinate over a length \(h_j\); the other clipped coordinates integrate over moving half-lines as above. The common tests converge uniformly as all widths vanish. This proves existence of \(D_J\) and identifies its regular part with the same transverse marked limit.

Finally expand the native transverse reading using the independent splitting. For a particular white pair and a nonempty set \(B\) of directions assigned to either of its two slots, sum over which of the slots each direction hits. In one coordinate, integration by parts gives
\[
 \langle d_j u,v\rangle+\langle u,d_j v\rangle
     =\int_{x_j=s_j}uv\,dS .
\]
Here both trace terms contribute and the half-space bulk integral subtracts one of them. Since the marked directions in \(B\) are distinct, iterating this identity gives exactly \(\int_{\cap_{j\in B}\{x_j=s_j\}}uv\,dS\). Formally one may first smooth each one-dimensional step independently, perform the integration by parts, then send the smoothing widths to zero. The common-translation argument gives precisely that limit, including on the white diagonal. Independent factors in this expansion are stationary, so their readings at simultaneously translated profiles are constant in the common shift. Unhit white pairs combine with the regular marked reading on the remaining slots to give the corresponding \(D\). Grouping the hit pairs yields (1).

For example take two nonnegative nonzero profiles supported in bounded opposite cells with a positive margin to each cut. Then their contact vanishes and their mixed reading is strictly positive whenever \(K\ne0\). Indeed across all the cuts the relative displacement increases by \(h_j\operatorname{sgn}(v_j)\) in coordinate \(j\). In the positive heat-kernel representation of the [regular Yukawa mixture](../input/foundation.md), each Gaussian integrand acquires the factor \(\prod_{j\in J}(|v_j|/(2t))\) after the signed derivatives, with \(t\) the heat time. Separated supports allow differentiation under the mass and heat integrals by the positive distance and the exponential bounds on Gaussian derivatives. This gives a nonzero regular signal on intersecting cuts, in addition to the possible line or vertex contact when sources actually meet their intersection. The construction gives integrated complete-cut responses on magnetic words; the local stress representative and the selection of \(c\) remain open.

## Reading the white coefficient at a vertex

Let \(k=|J|\ge1\), fix \(p\in\cap_{j\in J}\{x_j=s_j\}\), and use the two unamplified profiles \(f_\epsilon(x)=f((x-p)/\epsilon)\), \(g_\epsilon(x)=g((x-p)/\epsilon)\), for fixed smooth compact \(f,g\). For the order of limits \(a\to0\) first, then \(\epsilon\downarrow0\), (1) gives
\[
 \lim_{\epsilon\downarrow0}\epsilon^{k-3}\lim_a
       W_{a,J}(f_\epsilon,g_\epsilon)
    =c\int_{\cap_{j\in J}\{u_j=0\}} f(u)g(u)\,dS(u).             \tag{2}
\]
Indeed only a single white pair carrying all \(k\) directions survives among the contact terms, since a nonempty derivative of the empty word vanishes. In the regular reading at positive widths \(h_j\le\epsilon\), telescope direction by direction. A smooth derivative of a rescaled profile costs \(O(\epsilon^{-1})\). At fixed separation \(v\) a pair with \(r\) normalized strips in distinct coordinates has center volume at most \(C\epsilon^{3-r}\prod_{\ell=1}^r h_{j_\ell}\). The \(k-r\) other differences cost \(O(\epsilon^{-(k-r)})\). Terms with unused translations have the same enlarged support bound, or one may suppress them upon taking the independent width limit as proved above. Thus the entire regular contribution is bounded by
\[
   C_{f,g}\,\epsilon^{3-k}
                  \int_{|v|\le C\epsilon}K(v)\,dv .
\]
Local integrability makes this \(o(\epsilon^{3-k})\), uniformly in the relative widths. In particular three transverse one-mesh normal gaps tested by bounded shrinking bumps have raw mixed reading tending to \(c f(0)g(0)\) without a macroscopic subtraction or a power of \(\epsilon\). Choosing both profiles equal to one at their centers reads \(c\) directly.
