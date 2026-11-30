# Harmonic tests on two separated pairing centers

2026-11-30. Assume the positive Coulomb amplitude branch and the support inclusion \(\operatorname{supp}\Gamma\subset D_{12|34}\cup D_{13|24}\cup D_{14|23}\), where \(\Gamma=\prod_i(-\Delta_i)U\) for the logarithmically averaged four-point deficit. The two outer Laplacian insertions with arbitrary central characteristic sources imply the following local identity. For arbitrary \(g,k\) supported in disjoint small balls \(A,B\) and independent harmonic germs \(h,l\) near these balls, the ordered pairing supported on \(x_1=x_2\in A,\ x_3=x_4\in B\) annihilates \(g\otimes h\otimes k\otimes l\). Harmonic polynomials of every degree are included. This argument supplies a separate derivation of the harmonic test in the paired-vertex analysis. [Averaged measure and Newton estimate](coulomb-vertex.md) · [Paired vertex, equation (3)](pair-vertex.md)

## Outer insertions and a central slab

Use one of the three coordinate or six face-diagonal primitive directions \(v\). Suppose \(g,k\) are supported beyond opposite boundary planes of a fixed open slab with normal \(v\), with strict margins. Put \(X,Z\) for their classical \(R^{-5/2}\)-normalized magnetizations tested with the actual rescaled lattice Laplacians, and \(W\) for a similarly normalized ordinary real source with compact support in the slab. At any two intermediate lattice cuts separating the supports, write \(e_X,e_Z\) for the squared reflection norms using the respective cuts. At real \(t\),
\[
 |\mu(Xe^{itW}Z)|\le\sqrt{e_Xe_Z},\qquad
 |\mu(Xe^{itW})|\le\sqrt{e_X},\qquad
 |\mu(Ze^{itW})|\le\sqrt{e_Z}.                                       \tag{1}
\]
The cuts may approximate macroscopic planes within a bounded number of layers. The reflected-Laplacian energy estimate is uniform under the resulting bounded translations of the rescaled test. [Summability for each mirror](reflected-laplacian.md)

For a lattice justification use the free transverse cylinder \(\{x:|\operatorname{proj}_{v^\perp} x|\le M\}\) extending infinitely in both time directions. Its integer layers \(\zeta_j=(\sigma_x:v\cdot x=j)\) are finite and edges remain within one layer or join successive layers. Conditional on a layer its past and future are independent. Indeed this finite-state one-dimensional Gibbs system has strictly positive transfer matrices, periodic up to translation with period \(|v|^2\). The product over a period is strictly positive; its Perron left and right vectors give the two-sided Markov chain and the free longitudinal limit. The mirror \(x\mapsto x-2(v\cdot x-j)v/|v|^2\) preserves both the lattice and the cylinder at **every** integer \(j\), since \(|v|^2\in\{1,2\}\), so it preserves this limit. Thus for a left variable \(X\) its squared conditional norm on the left cut is \(\|\mathbb E[X\mid\zeta_{j_1}]\|_2^2=\mu((\Theta_{j_1}X)X)\), and the corresponding formula holds for \(Z\) at the right cut. Condition the product in (1) on the entire region between cuts. The two outer conditional means depend only on their respective end layers. The bounded central phase and ordinary Schwarz give (1), including staggered face-diagonal layers. Finally all fixed local cylinder moments converge to the original free-state moments as \(M\to\infty\), by monotone free exhaustion for spin products and linearity on a finite spin space. This avoids requiring a global Markov property for an arbitrary infinite-volume Gibbs state.

For completeness set
\[
 H_R(t)=\frac{\mu(XZe^{itW})}{\mu(e^{itW})}
          -\frac{\mu(Xe^{itW})\mu(Ze^{itW})}{\mu(e^{itW})^2}.
\]
For some fixed small \(t\ne0\), the denominator is bounded away from zero uniformly in \(R\), by spin symmetry and the uniform second moment of the normalized central source. Both \(|H_R(t)|\) and \(|H_R(0)|\) are bounded by \(C\sqrt{e_Xe_Z}\). In the notation \(w(\log R)=Q_{\log R}(\varphi^{\otimes4})\asymp D_R\), the signed positive-envelope cumulant estimate yields, by two derivatives of the ordinary complex log generating function,
\[
 H_R(t)-H_R(0)=-\tfrac12t^2\kappa_4(X,Z,W,W)+O_{g,k,W,t}(w(\log R)^{3/2}).
\]
The estimate is uniform for the discretized Laplacians since they are all dominated by the same compact positive envelope. Each reflected energy is integrable in \(dR/R\). By Schwarz so is their geometric mean. Since \(w\to0\) and \(B_T=\int^{T}w(s)\,ds\to\infty\), \(\int^T w^{3/2}=o(B_T)\). Integrating the displayed estimate and polarizing \(W\) into two independent signed central sources gives
\[
 U(-\Delta g,f_2,-\Delta k,f_4)=0
       \qquad (f_2,f_4\in C_c^\infty(\text{central slab})).           \tag{2}
\]
Replacing the discretized Laplacians by smooth tests costs \(O(R^{-2})w(\log R)\) by the compact-envelope estimate. [Cumulant expansion and polarization](separated-deficit.md) · [Normalization and discretization](coulomb-vertex.md)

## Compactness of the two remaining legs

Fix \(g,k\) with disjoint compact supports \(K_1,K_3\). Contract the first and third legs to form the distribution \(T_{g,k}\) on the other two positions. The support inclusion gives
\[
       \operatorname{supp}T_{g,k}\ \subset\
             (K_1\times K_3)\cup(K_3\times K_1).                       \tag{3}
\]
Indeed the pairing \(13|24\), which would allow the other two legs to move together to infinity, requires a common point of \(K_1,K_3\). For the other pairings both remaining points are pinned to these compact supports. Testing outside the displayed set proves (3) directly for distributions of any order. No decomposition of \(\Gamma\) into distributions on intersecting planes is required.

Let \(Nf=(4\pi|\cdot|)^{-1}*f\), let \(\eta_R\) be one on \(B_R(0)\) and zero outside \(B_{2R}(0)\), and put \(-\Delta(\eta_R Nf)=f+e_R\). Then \(|e_R|\le C_f R^{-3}\mathbf1_{B_{2R}\setminus B_R}\). In the seminorm \(\|q\|_U=U(|q|^{\otimes4})^{1/4}\), homogeneity yields \(\|e_R\|_U=O_f(R^{-1/2})\). The four-linear bound therefore gives
\[
 T_{g,k}(Nf_2\otimes Nf_4)
    =\lim_{R\to\infty}U(-\Delta g,f_2+e_{2,R},-\Delta k,f_4+e_{4,R})
    =U(-\Delta g,f_2,-\Delta k,f_4).                                 \tag{4}
\]
On the left the smooth potentials may be multiplied by a fixed cutoff equal to one on an open neighborhood of \(K_1\cup K_3\). By (3) the value with the moving cutoffs is already exactly this value for all large \(R\); all normal derivatives on the support agree. On the right the errors vanish by expanding multilinearly. This deals separately with spatial escape of the other pair and the low-frequency error of the Newton inverse. [Four-linear bound and Newton cutoff](coulomb-vertex.md)

## Simultaneous approximation in the two balls

Take closed balls \(A',B'\) with disjoint slightly larger neighborhoods, containing \(K_1,K_3\) in their interiors. For the local argument shrink them so their projections on a coordinate direction are separated. Fix a single nonempty open ball \(M\) in the intervening slab. The functions \(Nf,\ f\in C_c^\infty(M)\), are dense on \(A'\cup B'\), with any prescribed finite number \(m\) of uniform derivatives, in restrictions of functions harmonic on a neighborhood of this union. Those target functions can be prescribed independently on the two neighborhoods.

Here is a direct dual proof. Any continuous linear functional annihilating the potential restrictions defines a distribution \(S\) supported on the two closed balls, of order at most \(m\), by application to restrictions of global smooth tests. Smooth extensions and a cutoff identify the same value for a local target. The annihilation condition says \(NS=0\) in \(M\) as a distribution, by symmetry of the Newton kernel. The potential \(NS\) is analytic and harmonic off the two balls; their complement is connected, hence \(\operatorname{supp}NS\subset A'\cup B'\). For any target harmonic near these balls, choose a compact smooth extension \(h\) equal to it there. Since \(-\Delta NS=S\), the functional gives \(\langle S,h\rangle=\langle NS,-\Delta h\rangle=0\). Hahn–Banach proves the density. This is the elementary Laplacian case of the Runge duality argument. [Rüland–Salo, Runge approximation](https://academic.oup.com/imrn/article-abstract/2019/20/6216/4815967)

Choose one sequence of slab potentials converging to \((h,0)\) on \((A',B')\) and an independent sequence converging to \((0,l)\). Use an order \(m\) at least as large as the order of \(T_{g,k}\) on a fixed compact neighborhood of (3). Choose \(\chi_A,\chi_B\) supported in the respective ball interiors and equal to one near \(K_1,K_3\), and multiply each approximant by \(\chi_A+\chi_B\). Equations (2)–(4) give zero along the sequences. Passing to their limit kills the crossed pairing and gives
\[
                \Gamma(g,\chi_A h,k,\chi_B l)=0 .                      \tag{5}
\]
The cutoffs specify precisely the ordered germ pairing on \(D_{12|34}\). For arbitrary disjoint compact supports choose a finite smooth partition of \(g\) and \(k\) into pieces of diameter much smaller than the distance between the supports. Each pair of pieces fits two separated balls whose projections onto some coordinate axis are disjoint. Select \(M\) separately for each pair, apply the local result, then add the finitely many pairings. This last step avoids imposing a connected-complement hypothesis on the original arbitrary compact sets.
