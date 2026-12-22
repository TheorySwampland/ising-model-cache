# The canonical pressure endpoint is incompatible with a nonzero actual tangent

Date: 2026-10-27. Endpoint continuation from main 7bc16c046748f691326f8229c60e1f79da1d8721, following the pressure-covariance exploration based at b3219edd59dd20d99f217498b63801de0d3044fd. The frozen covariance and rotation results are adopted at ad44e35149b82033b1705c47aabe30227b469c73, with their existing scope; they are not independently re-certified here. The argument uses the corrected Osterwalder--Schrader reconstruction theorem and the classical massless Jost--Schroer--Pohlmeyer theorem as named external theorems. No new independent review, proof-assistant verification, or literature-novelty claim is made.

## 1. Result and input ledger

Let Phi be a subsequential law of the original critical free nearest-neighbor Ising fields

\[
\Phi_a(f)=c\,a^{3/p}\sum_{x\in\mathbb Z^3}\sigma_x f(ax),
\qquad c>0,\quad 1<p<2,
\tag{EP1}
\]

with convergence of every mixed Schwartz moment. Suppose the tangent has the global source bound

\[
\boxed{
\log\mathbb E e^{t\Phi(f)}
 \le K|t|^p\|f\|_{L^p(\mathbb R^3)}^p
 \quad(t\in\mathbb R,\ f\in\mathcal S(\mathbb R^3;\mathbb R)).
}
\tag{EP2}
\]

The upper pressure premise PC1 of [pressure-covariance.md](pressure-covariance.md) supplies tightness, the stated moment convergence, and (EP2) for every tangent of (EP1). A two-sided pressure asymptotic and bounded boundary entropy are not needed in this note.

Adopt the actual-model covariance and full-rotation conclusions used in [pressure-rotation-bridge.md](pressure-rotation-bridge.md), together with the frozen positive radial mass representation identified in Section 8. The one-bump comparison PB2--PB8 applies equally to (EP1): its algebraic identity is independent of the choice of positive normalizer, and PC3 supplies the required bounded moments. Thus the nonzero branch is a scalar multiple of an actual fixed-positive-smear unit-variance tangent covered by the frozen theorems.

**Endpoint theorem.** Under precisely these inputs,

\[
\boxed{\Phi\ne0\quad\Longrightarrow\quad p>\frac65.}
\tag{EP3}
\]

Equivalently the pressure scaling dimension Delta=3-3/p of a nonzero tangent satisfies Delta>1/2. The conclusion is a necessary condition on a nonzero tangent, not a proof that any tangent is nonzero or that the critical pressure has a power asymptotic.

The endpoint p=6/5 is the substantive case. Its source estimate bounds the covariance by C/r at every radius. Positivity of the mass mixture then gives finite total spectral mass. Canonical ultraviolet dilations of this one field have a nonzero massless free covariance limit, while retaining the same strictly subquadratic source estimate. Corrected OS reconstruction and the massless Jost--Schroer theorem force the limiting field to be Gaussian, contradicting that estimate.

Several steps matter for this conclusion:

- The ultraviolet fields need not be scale copies in law of Phi. No exact scale invariance of Phi is assumed.
- A limit of clustering laws is not declared clustering merely by convergence. Positive association is transferred and clustering is proved again from the limiting Coulomb covariance.
- The OS growth condition is verified on arbitrary multi-variable Schwartz tests, not only on products of one-variable tests.
- The Gaussian conclusion is transferred back from the reconstructed theory to the entire Euclidean law. Positive Wick domination rules out contact distributions invisible to separated-time reconstruction.

## 2. A general corrected-OS growth bound from the Ising moment measures

This elementary observation also applies to the general pressure-normalized tangents of the present unit.

Let M_n be the labelled n-point moment distributions of an actual tangent. For even n they are positive Radon measures. This follows from the positive atomic lattice moment measures, uniform local mass bounds, and convergence on product tests. Their Ising pairing bound passes to the full measures:

\[
0\le M_{2m}\le
 \sum_{\pi\in\mathcal P_{2m}}
       \bigotimes_{\{i,j\}\in\pi} M_2^{(i,j)}.
\tag{EP4}
\]

Each product on the right uses disjoint label pairs; it is an ordinary product of positive two-point measures. Odd moments vanish by spin flip. The full-measure version follows by approximation with finite sums of nonnegative product functions on compact sets, or by weak convergence of the corresponding lattice measure inequalities. It includes repeated-point effects.

Fix an integer N>3 and write

\[
w(x)=(1+|x|^2)^{-N/2}.
\]

There is a finite weighted covariance

\[
J:=\iint w(x)w(y)\,M_2(dx,dy)<\infty.
\tag{EP5}
\]

For (EP2), approximate w monotonically by nonnegative compact smooth functions and apply PC17, using w in L^p. The L^p-to-L^2 extension in PC18 also identifies J with the variance of the extended evaluation Phi(w). For general pressure tangents the same argument uses SG20 and w in L^1 intersect L^2. Hence the observation does not require a covariance density or a Coulomb estimate.

For arbitrary F in S(R^(3n)), positivity and (EP4) imply, for even n,

\[
\begin{aligned}
|S_n(F)|
&\le
 \sup_{x_1,\ldots,x_n}
       \left[|F(x_1,\ldots,x_n)|
             \prod_{j=1}^n(1+|x_j|^2)^{N/2}\right]
       (n-1)!!\,J^{n/2}\\
&\le (n-1)!!\,J^{n/2}\,|F|_{Nn}.
\end{aligned}
\tag{EP6}
\]

Here the full Schwartz seminorm is

\[
|F|_k=
 \sup_{\substack{x\in\mathbb R^{3n}\\|\gamma|\le k}}
 (1+|x|^2)^{k/2}|\partial^\gamma F(x)|.
\]

The second inequality in (EP6) uses
prod_j(1+|x_j|^2) <= (1+sum_j|x_j|^2)^n; no derivative estimate is needed. Moreover,

\[
(n-1)!!\le\sqrt{n!},
\qquad
J^{n/2}/\sqrt{n!}\le e^{J/2}.
\]

Therefore

\[
\boxed{|S_n(F)|\le e^{J/2}\,n!\,|F|_{Nn}.}
\tag{EP7}
\]

For odd n the left side is zero, and S_0=1 is handled separately. Thus the hierarchy satisfies the linear-growth condition E0' of Osterwalder--Schrader II, even on all Schwartz tests rather than only on tests flat on collision sets. This is a sufficient regularity condition in the corrected reconstruction theorem; it is stronger than a statement that each S_n is separately tempered.

The source is OS II, Section IV.1, pp. 287--288, equation (4.1) and Theorem E' to R'. A modern primary-paper transcription of the same Schwartz seminorm and linear-growth condition appears in Adamo--Moriwaki--Tanimoto, Section 2.5, equations (21), (23), and Remark 2.17. Only the norm and OS axiom are used from that paper, not its two-dimensional VOA results. Exact links are in Section 8.

## 3. Endpoint covariance and finite spectral mass

Set p=6/5. Then Delta=1/2 and alpha=2 in PC2. The continuum source argument PC17--PC21 gives a positive stationary displacement measure kappa with

\[
\kappa(B_R(z))\le C R^2
\qquad(R>0,\ z\in\mathbb R^3).
\tag{EP8}
\]

In particular kappa has no atoms. The actual-tangent covariance theorem supplies

\[
\kappa(dz)=C_0(|z|)\,dz,
\]

where C_0 is nonnegative, locally integrable, continuous away from zero and radially nonincreasing. There is no remaining delta contact, by (EP8). Consequently

\[
\operatorname{vol}(B_R)C_0(R)\le\kappa(B_R)
\quad\Longrightarrow\quad
0\le C_0(R)\le A/R
\quad(R>0).
\tag{EP9}
\]

The frozen radial mass representation gives a positive measure rho on [0,infinity) such that

\[
\boxed{
C_0(r)=\frac1{4\pi r}\int_{[0,\infty)}e^{-mr}\rho(dm),
\qquad
\int\frac{\rho(dm)}{1+m^2}<\infty.
}
\tag{EP10}
\]

This identity holds for the whole locally integrable covariance distribution as well as pointwise for r>0. There is no unrecorded distribution supported at the origin.

The convention in (EP10) is inverse Fourier transform (2pi)^(-3) integral exp(ik.x). The frozen note instead writes C_0(x)=integral exp(ik.x)F(k)dk and C_0(r)=(2pi^2/r) integral exp(-mr)nu(dm). Thus rho=(2pi)^3 nu. The integration variable is mass m, not mass squared: rho is the pushforward of the usual mass-squared spectral measure under s -> sqrt(s), with no extra Jacobian unless that measure has a density. An atom at m=0 is allowed.

By monotone convergence and (EP9),

\[
M:=\rho([0,\infty))
 =\lim_{r\downarrow0}4\pi rC_0(r)
 \le4\pi A<\infty.
\tag{EP11}
\]

If Phi is nonzero then M>0. Indeed M=0 makes the contact-free two-point measure zero. Every real Schwartz evaluation then has variance zero and mean zero; a countable determining set of tests makes the whole random tempered distribution zero almost surely.

Thus, under the proposed nonzero endpoint hypothesis,

\[
0<M<\infty.
\tag{EP12}
\]

Finite M is only a spectral-mass statement. It does not already make Phi a free or scale-invariant field; the measure rho may contain any finite distribution of positive masses.

## 4. Canonical ultraviolet dilations preserve the full source budget

For R>0 define a new random tempered distribution by

\[
\Psi_R(f)=R^{-5/2}\Phi(f_R),
\qquad f_R(x)=f(x/R).
\tag{EP13}
\]

The factor is the canonical scalar normalization in three dimensions. The source estimate is exactly invariant:

\[
\begin{aligned}
\log\mathbb E e^{t\Psi_R(f)}
&\le K|t|^{6/5}R^{-3}\|f_R\|_{6/5}^{6/5}\\
&=K|t|^{6/5}\|f\|_{6/5}^{6/5}.
\end{aligned}
\tag{EP14}
\]

The same constant K works for every R, including arbitrarily small R. The continuum argument used for PC17--PC19 therefore supplies uniform moments and equicontinuity of the characteristic functionals in a fixed Schwartz seminorm. Nuclear-space tightness, as already used in the present unit's compactness arguments, supplies a subsequence R_j down to zero with

\[
\Psi_{R_j}\Rightarrow\Psi
\quad\hbox{in }\mathcal S'(\mathbb R^3).
\tag{EP15}
\]

All fixed mixed Schwartz moments pass to the limit by their uniform higher-moment bounds. The exponential source bound also passes, either by the established exponential uniform integrability or by lower semicontinuity of the positive exponential. Thus

\[
\log\mathbb E e^{t\Psi(f)}
 \le K|t|^{6/5}\|f\|_{6/5}^{6/5}.
\tag{EP16}
\]

The covariance of Psi_R has the density

\[
\begin{aligned}
C_R(z)
 &=R C_0(R|z|)\\
 &=\frac1{4\pi|z|}
       \int e^{-mR|z|}\rho(dm).
\end{aligned}
\tag{EP17}
\]

For z nonzero, finite spectral mass and dominated convergence give

\[
C_R(z)\longrightarrow
G_*(z):=\frac{M}{4\pi|z|},
\qquad
0\le C_R(z)\le G_*(z).
\tag{EP18}
\]

The Coulomb kernel is locally integrable in three dimensions and has only polynomial decay. It gives an integrable majorant after pairing with two Schwartz functions. Therefore the entire two-point distributions converge:

\[
\boxed{
\mathbb E\Psi(f)\Psi(g)
 =\frac{M}{4\pi}
    \iint\frac{f(x)g(y)}{|x-y|}\,dx\,dy.
}
\tag{EP19}
\]

In particular Psi is nonzero: take any nonnegative nonzero compact smooth f. Neither uniqueness of the limit in (EP15) nor convergence of the full dilation family is needed.

## 5. The ultraviolet limit satisfies the corrected OS hypotheses

Translations, O(3) invariance, spin flip, and polynomial reflection positivity are inherited by Psi_R from Phi. Their identities and inequalities pass to Psi by finite-dimensional convergence and uniform moment bounds. Euclidean dilation by positive R preserves the chosen positive-time half-space, so the reflection-positivity transfer has no change of domain.

Positive association for nonnegative compact smears also passes. Indeed each finite vector of such evaluations for Psi_R is a positive scalar multiple of a corresponding vector for Phi, and the latter inherits FKG from the original Ising state. Bounded continuous increasing functions allow passage to a limit directly.

Clustering must be proved again for Psi. Its covariance (EP19) satisfies the decay assumption AC2 of [association-clustering.md](association-clustering.md). The proof of Theorem AC depends only on association, finite continuous moments, stationarity, and that decay; all are now available for Psi. It gives strong mixing of the full field law and hence all-moment OS clustering. In the OS Hilbert space it also gives

\[
\ker H=\mathbb C\Omega.
\tag{EP20}
\]

No limit-exchange assertion about the clustering of Psi_R is used.

There is an especially transparent full-moment domination here. Applying (EP4) after rescaling and then (EP18) gives, at every even order and for every R,

\[
0\le M_{2m,R}\le
 \left[
 \sum_{\pi\in\mathcal P_{2m}}
       \prod_{\{i,j\}\in\pi}G_*(x_i-x_j)
 \right]\,dx_1\cdots dx_{2m}.
\tag{EP21}
\]

Each matching uses disjoint pairs, so its displayed product is locally integrable on the whole configuration space. The right side is independent of R. Passing to the limit gives the same bound for M_(2m,Psi).

Two consequences will be used:

1. The full n-point moment measures of Psi are absolutely continuous with respect to Lebesgue measure. In particular they give zero mass to every collision diagonal and to every equal-time hyperplane. This is stronger than just removing a two-point delta contact.
2. The weighted-covariance argument (EP5)--(EP7), now with the finite Coulomb integral J, verifies the corrected OS linear-growth condition for Psi.

Together with symmetry of the moment hierarchy and S_0=1, these facts pay the hypotheses of the OS II reconstruction theorem. The reconstructed theory is a Hermitian scalar local Wightman field on 2+1-dimensional Minkowski space, on a positive Hilbert space, with tempered Wightman distributions, a strongly continuous Poincare action under which the field transforms as a scalar, the forward-cone spectral condition, and a cyclic vacuum. Clustering supplies the unique invariant vacuum.

This paragraph uses the corrected reconstruction theorem with (EP7). Reflection positivity and separate temperedness alone would not be sufficient grounds for the conclusion.

## 6. Massless Jost--Schroer and the Euclidean-law contradiction

The external theorem used at this step is the massless scalar Jost--Schroer--Pohlmeyer theorem in the ordinary Wightman framework:

> A Hermitian local scalar Wightman field, with positive metric, the spectral condition and a cyclic vacuum, whose vacuum two-point distribution is that of a massless free scalar field, is that free field up to normalization and unitary equivalence.

The application has a unique vacuum as well, by (EP20). No mass gap, canonical equal-time commutation relation, or scale covariance is added as a hypothesis. The conclusion concerns every Wightman n-point distribution.

The original source is Pohlmeyer, CMP 12 (1969), 204--211. Its stated dimensional scope is one time dimension and arbitrarily many spatial dimensions, so it includes the present 2+1-dimensional field. The ordinary Wightman two-point formulation and the distinction between the massive and massless results are also explicitly recorded in the introduction of Mund's primary research paper, arXiv:1012.1454v4. Mund's separate massive *wedge-algebra* theorem is not being applied to the massless field. Section 8 records the source-access boundary precisely.

By OS reconstruction and (EP19), the Wightman two-point distribution of Psi is M times that of the canonically normalized massless scalar. Its normalization by M^(-1/2) therefore meets the theorem exactly. Consequently all reconstructed Wightman moments are free.

One more step is required to infer the entire Euclidean probability law. The reconstruction identifies the original Schwinger distributions on the open regions of strictly ordered Euclidean times with the analytic continuations of the Wightman distributions. On those regions the moments of Psi therefore equal the free Wick moments. Permutation symmetry gives equality wherever all times are distinct.

The complement of these regions is a finite union of equal-time hyperplanes. Both the actual moments and the free Wick moments are absolutely continuous, by (EP21). Hence they agree on the whole configuration space, as tempered measures:

\[
S_{2m,\Psi}(x_1,\ldots,x_{2m})
 =
 \sum_{\pi\in\mathcal P_{2m}}
      \prod_{\{i,j\}\in\pi}G_*(x_i-x_j),
\qquad S_{2m+1,\Psi}=0.
\tag{EP22}
\]

This explicitly rules out a residual Euclidean contact contribution which the separated-time reconstruction could miss. No assumption of a positive deconvolved residual field is used.

Every real linear combination of Schwartz evaluations has finite exponential moments by (EP16). Its moment generating function is determined by its moments. Equation (EP22) therefore makes every such combination Gaussian; equivalently Psi is the centered Gaussian massless free field with covariance G_*.

For nonnegative nonzero compact smooth f set v=E Psi(f)^2>0. The Gaussian conclusion and (EP16) now give

\[
\frac12v t^2
 =\log\mathbb E e^{t\Psi(f)}
 \le K|t|^{6/5}\|f\|_{6/5}^{6/5}
 \qquad(t\in\mathbb R).
\tag{EP23}
\]

Let |t| tend to infinity. Equation (EP23) is impossible. This contradiction excludes a nonzero endpoint tangent.

The contradiction uses the **global** source estimate with one constant for all real t and all spatial dilations. A small-t estimate, or a family of bounds with constants diverging as R goes to zero, would not imply (EP23).

## 7. Subcanonical exponents and the precise payoff

For 1<p<6/5, PC22 gives C_0(r)<=A r^(-beta), where beta=6-6/p<1. The same positive mass representation, without any assumption of finite total mass, then yields

\[
0\le \int e^{-mr}\rho(dm)
 =4\pi r C_0(r)
 \le 4\pi A r^{1-\beta}
 \longrightarrow0\quad(r\downarrow0).
\tag{EP24}
\]

Monotone convergence forces rho=0. The source bound removes the contact term, so the entire covariance vanishes and the field is zero. This agrees with the direct lattice infrared/zero-limit exclusion in the preceding work; it is an alternative consequence of the adopted positive mass representation.

Combining (EP24) with the endpoint argument proves (EP3). In particular, if the two-sided pressure and scalar-entropy hypotheses PE9 and PE3 give the nonzero tangents established in PE-B/PC25, they themselves force p>6/5. The strict lower inequality need not be separately stipulated inside that conditional implication.

There is also a zero-limit corollary. If PC1 holds with 1<p<=6/5, PC3 gives tightness of the entire family (EP1), and every possible tangent is zero by the preceding argument. Subsequence contradiction therefore gives Phi_a -> 0 along all real meshes a down to zero; uniform higher moments give convergence of every fixed mixed Schwartz moment to zero. This conditional full-sequence statement concerns only the zero limit, not a nonzero solution of the original problem.

No quantitative positive gap from 6/5 is obtained. The conclusion allows p arbitrarily close to 6/5 from above. It also does not identify the actual pressure exponent, exclude logarithmic corrections in a pressure-inverse normalization, prove exact scale invariance, identify a unique tangent, or provide special conformal covariance.

The proof is compatible with ordinary massive interacting fields having a Gaussian ultraviolet limit: what fails for such a field is the assumed scale-uniform, endpoint L^(6/5) subquadratic source bound. A finite total mass mixture alone does not produce a contradiction.

## 8. Sources and inherited scope

### Current unit

- [pressure-covariance.md](pressure-covariance.md), PC4 and PC17--PC22: the global source estimate, variance control, positive covariance mass bounds, contact removal and radial power upper bound.
- [pressure-rotation-bridge.md](pressure-rotation-bridge.md), PB2--PB8 and its frozen-input ledger: the exact same-mesh one-bump reduction and actual-model full O(3) law/regular hierarchy. The reduction applies to any positive normalizer with the same moment bounds, including (EP1).
- [association-clustering.md](association-clustering.md), Theorem AC and its proof: association plus covariance decay gives strong mixing, all-moment clustering and a unique OS vacuum. Its abstract implication is reapplied to Psi rather than assuming clustering passes through a weak limit.
- [source-growth.md](source-growth.md) and [pressure-tangent.md](pressure-tangent.md): characteristic-functional compactness, mixed-moment convergence, and polynomial reflection positivity. The elementary bound (EP7) additionally supplies the corrected OS II linear-growth requirement on full multi-variable tests.

### Frozen imports, unchanged commit

All frozen repository links use TheorySwampland/ising-model at **ad44e35149b82033b1705c47aabe30227b469c73**.

- [arbitrary-tangent-covariance.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md): the actual covariance tangent theorem, including its fixed-positive-smear application and spectral/radial conclusions.
- [radial-mass-representation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/radial-mass-representation.md), equations (3)--(8): the positive mass-mixture representation, weighted spectral integrability, Fourier normalization and identification of the entire contact-free distribution. This file was read in full for this derivation.
- The full-law rotation conclusion continues to depend on the precise frozen contact/regular-hierarchy sources enumerated in the current pressure-rotation bridge. The present argument does not replace those earlier proofs with cubic lattice symmetry.

### External reconstruction and massless rigidity

- K. Osterwalder and R. Schrader, *Axioms for Euclidean Green's Functions II*, Communications in Mathematical Physics **42** (1975), 281--305, [doi:10.1007/BF01608978](https://doi.org/10.1007/BF01608978), [original paper](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-42/issue-3/Axioms-for-Euclidean-Greens-functions-II-with-an-Appendix-by/cmp/1103899050.pdf). Section IV.1, equation (4.1) and the theorem E' to R', are the reconstruction input. The original paper's indexed text supplies the theorem statement. The norm convention was additionally checked in the following primary paper.
- M. S. Adamo, Y. Moriwaki and Y. Tanimoto, *Osterwalder--Schrader axioms for unitary full vertex operator algebras*, [arXiv:2407.18222v2](https://arxiv.org/html/2407.18222v2), Section 2.5, equations (21), (23), Remark 2.17. This explicitly identifies the stated linear-growth axiom with E0' of OS II; its model-specific VOA theorem is not used.
- K. Pohlmeyer, *The Jost--Schroer theorem for zero-mass fields*, Communications in Mathematical Physics **12** (1969), 204--211, [doi:10.1007/BF01661574](https://doi.org/10.1007/BF01661574), [publisher abstract](https://link.springer.com/article/10.1007/BF01661574), [original paper location](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-12/issue-3/The-Jost-Schroer-theorem-for-zero-mass-fields/cmp/1103841387.pdf). The publisher abstract explicitly verifies the dimensional scope. The full original proof was not re-audited in this exploration.
- J. Mund, *An Algebraic Jost--Schroer Theorem for Massive Theories*, [arXiv:1012.1454v4](https://arxiv.org/html/1012.1454v4), Introduction, first paragraph: the ordinary Wightman two-point theorem and its massless attribution to Pohlmeyer. Only that stated classical Wightman theorem is imported; Mund's distinct massive algebraic extension is not an input.

The new deduction is the scale-uniform source contradiction (EP8)--(EP24), with the explicit OS-growth and full-Euclidean-law steps. It remains conditional on the named frozen actual-tangent theorems and the standard published reconstruction/rigidity theorems, not on any unproved entropy or pressure lower bound.

