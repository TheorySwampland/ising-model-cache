# Three scalar variance limits determine the pressure index and the exact covariance

Date: 2026-10-26, America/Los_Angeles. Continuation from main 669f471ef4ad4ad8e336b5ae7449b3077b67608b. This is forward exploration of the prescribed critical free nearest-neighbor Ising model. The scalar convergence assumption below is unproved. Frozen actual-tangent covariance and rotation results retain the explicit adopted status recorded in pressure-rotation-bridge.md; no independent re-certification or novelty claim is made.

## 1. A finite observable criterion

Use the actual magnetic pressure increment P and the pressure-inverse normalizer

\[
b(a)=P^{-1}(a^3),\qquad
\Phi_a(f)=b(a)\sum_{x\in\mathbb Z^3}\sigma_xf(ax).
\tag{PD1}
\]

Fix the single Gaussian test and its dilates

\[
\psi(x)=e^{-|x|^2/2},\qquad
\psi_R(x)=\psi(x/R).
\tag{PD2}
\]

All are real Schwartz functions. Write v_a(R)=E Phi_a(psi_R)^2.

**Assumption V3.** Along all real meshes a down to zero, the following three scalar limits exist:

\[
v_a(1)\to v_1>0,\qquad
v_a(2)\to v_2,\qquad
v_a(3)\to v_3.
\tag{PD3}
\]

The limits are finite by the actual source bound. This is not a statement along a selected subsequence. Subsequence compactness of three numbers does not imply (PD3).

**Conditional theorem.** Under (PD3), the following deductions hold.

1. There is q such that b is regularly varying at zero with index q. The pressure is regularly varying at zero with index p=3/q.
2. With the stated frozen actual-covariance inputs and the endpoint theorem adopted,

   \[
   \frac65<p\le\frac43,\qquad
   \frac94\le q<\frac52,\qquad
   \frac12<\Delta:=3-q\le\frac34.
   \tag{PD4}
   \]

3. Every pressure tangent is nonzero and non-Gaussian and obeys the same global source bound

   \[
   \log E e^{t\Phi(f)}\le |t|^p\|f\|_p^p.
   \tag{PD5}
   \]

4. Every tangent has the identical, contact-free covariance

   \[
   C(x-y)=A_\Delta |x-y|^{-2\Delta},\qquad
   A_\Delta=
   \frac{v_1}
   {2^{4-2\Delta}\pi^{5/2}\Gamma(3/2-\Delta)}.
   \tag{PD6}
   \]

   Consequently all mixed second moments converge along the full real-mesh family, even if the full probability law has several tangents.

The exponent and covariance conclusions require no independent entropy bound or two-sided pressure-power comparison. They require the unproved full-mesh variance limits (PD3). The theorem does not establish convergence of higher moments along the full family, a constant pure-power amplitude, or special conformal covariance.

## 2. Exact dilation and two multiplicatively independent radii

The exact lattice identity is

\[
\Phi_a(\psi_R)
=r_a(R)\Phi_{a/R}(\psi),\qquad
r_a(R)=\frac{b(a)}{b(a/R)}.
\tag{PD7}
\]

The actual convexity and GHS inequalities give, for s>=1,

\[
s\le\frac{P(sh)}{P(h)}\le s^2.
\tag{PD8}
\]

For completeness, convexity gives the lower bound. Concavity of M=P', with M(0+)=0, gives M(sh)<=s M(h); integration gives the upper bound. Thus for R>=1,

\[
R^{3/2}\le r_a(R)\le R^3.
\tag{PD9}
\]

Indeed P(b(a))/P(b(a/R))=R^3, and (PD8) applies with s=r_a(R). The reversed ordering applies for R<1.

Taking variances in (PD7), the full-mesh first limit in (PD3) applies to a/R as well as a. Therefore

\[
r_a(2)\to \rho(2)=\sqrt{v_2/v_1},
\qquad
r_a(3)\to \rho(3)=\sqrt{v_3/v_1}.
\tag{PD10}
\]

Both limits are positive. This use of the same limit at a, a/2 and a/3 is precisely where full-mesh convergence matters.

The ratios satisfy the exact cocycle

\[
r_a(RS)=r_a(R)r_{a/R}(S),\qquad
r_a(R^{-1})=r_{aR}(R)^{-1}.
\tag{PD11}
\]

It follows by finite multiplication that r_a(g) has a limit rho(g) for every

\[
g\in G=\{2^m3^n:m,n\in\mathbb Z\}.
\]

The function rho is a positive multiplicative homomorphism on G. It is nondecreasing, because b is increasing and r_a(R) is nondecreasing in R. The logarithmic group log G is dense in the real line: log 2/log 3 is irrational, since an integer relation would give an equality of distinct powers of 2 and 3.

An order-preserving additive homomorphism on a dense subgroup of the real line is multiplication by a constant. One direct proof is to compare integer multiples of two positive group elements and use rational upper and lower approximations to their ratio. Applying this to log rho gives

\[
\rho(g)=g^q,\qquad
q=\frac{\log(v_2/v_1)}{2\log2}
 =\frac{\log(v_3/v_1)}{2\log3},
\qquad \frac32\le q\le3.
\tag{PD12}
\]

For any R>0, choose g_-<R<g_+ in G. Monotonicity gives

\[
r_a(g_-)\le r_a(R)\le r_a(g_+).
\]

Taking limits and then taking g_-,g_+ to R yields

\[
\boxed{r_a(R)\longrightarrow R^q\quad\text{for every }R>0.}
\tag{PD13}
\]

Equivalently b(Ra)/b(a)->R^q. This proves regular variation directly; no general regular-variation theorem is required. The mechanism is of the classical Lamperti type, but only the elementary argument above is used.

The measured limits must in particular satisfy the compatibility relation

\[
\frac{\log(v_2/v_1)}{\log2}
=\frac{\log(v_3/v_1)}{\log3}.
\tag{PD14}
\]

Two radii with rationally related logarithms would not supply the dense group argument.

## 3. Inverting the normalizer and using the actual magnetic lower bound

Let h=b(a). For lambda>0 and numbers u_-<lambda^(1/q)<u_+, regular variation implies

\[
b(u_-a)<\lambda b(a)<b(u_+a)
\]

for all sufficiently small a. Applying P and dividing by P(b(a))=a^3 gives

\[
u_-^3<
\frac{P(\lambda h)}{P(h)}
<u_+^3.
\]

Letting u_-,u_+ approach lambda^(1/q) proves

\[
\boxed{
\frac{P(\lambda h)}{P(h)}\to\lambda^p,\qquad
p=\frac3q\in[1,2].
}
\tag{PD15}
\]

The classical critical magnetic lower bound already used in pressure-record-selection.md gives P(h)>=c h^(4/3) for small h. It excludes p>4/3. Here is a proof without invoking a representation theorem for slowly varying functions. If p>4/3, choose p_* between them and a fixed theta in (0,1). Equation (PD15) implies, for all sufficiently small h,

\[
P(\theta h)\le\theta^{p_*}P(h).
\]

Iterating along theta^n h_0 contradicts the lower bound c(theta^n h_0)^(4/3). Hence

\[
1\le p\le\frac43,\qquad
\frac94\le q\le3.
\tag{PD16}
\]

No upper magnetic exponent or susceptibility exponent has been inserted here.

Regular variation also controls the effective exponent in pressure-scaling.md. Convexity bounds P'(h) between the difference quotients at h/lambda,h,lambda h. Divide by P(h)/h, apply (PD15), and let lambda down to one. The result is

\[
\frac{hP'(h)}{P(h)}\to p,\qquad
\Delta_{\rm eff}(a)\to3-\frac3p=\Delta.
\tag{PD17}
\]

This does not imply convergence of the logarithmic amplitude primitive.

## 4. Source growth and all dilated Gaussian variances

The pressure source bound reads

\[
\log E e^{t\Phi_a(f)}
\le a^3\sum_x
 \frac{P(b(a)|t f(ax)|)}{P(b(a))}.
\tag{PD18}
\]

For fixed s the quotient tends to s^p. On compact s intervals the convergence is uniform: monotonicity in s and continuity of s^p allow a finite grid squeeze, including s=0. The GHS envelope bounds the quotient by max(s,s^2). Schwartz decay supplies an integrable tail uniformly in a. Splitting into a compact physical region and its tail therefore gives the source limit (PD5) for every actual tangent.

All mixed moments and exponential moments pass along each field subsequence using the already established pressure-family bounds. No global pure-power estimate at every finite mesh is assumed; the all-source inequality (PD5) is obtained after taking the continuum limit.

Moreover (PD7), (PD13) and v_(a/R)(1)->v_1 imply

\[
\boxed{v_a(R)\longrightarrow v_1R^{2q}\quad(R>0).}
\tag{PD19}
\]

Thus three scalar variance limits determine the entire Gaussian-dilation variance profile. In particular every tangent has variance v_1 on the fixed psi and is nonzero.

## 5. Gaussian smearing determines the full radial covariance

Adopt the actual-tangent covariance conclusion from pressure-rotation-bridge.md. For each nonzero tangent its stationary displacement covariance is a positive radial Radon measure

\[
\kappa=c\delta_0+C_0(|z|)\,dz,
\]

with C_0 locally integrable, continuous away from zero, and the stated outer bound C_0(r)<=A/r. These are named frozen inputs, not consequences of cubic symmetry alone.

The Gaussian autocorrelation is exact:

\[
\int_{\mathbb R^3}\psi_R(x)\psi_R(x-z)\,dx
=\pi^{3/2}R^3e^{-|z|^2/(4R^2)}.
\tag{PD20}
\]

Equations (PD19)--(PD20) imply

\[
\int e^{-s|z|^2}\kappa(dz)
=\frac{v_1}{\pi^{3/2}}\,4^{-\gamma}s^{-\gamma},
\qquad
\gamma=q-\frac32>0.
\tag{PD21}
\]

The strict positivity of gamma already follows from q>=9/4. Push kappa forward by z->|z|^2 to a positive measure lambda on [0,infinity). Its Laplace transform is (PD21). Uniqueness of the Laplace transform for measures with finite exponential tilts gives

\[
\lambda(du)
=
\frac{v_1\,4^{-\gamma}}
 {\pi^{3/2}\Gamma(\gamma)}
 u^{\gamma-1}\,du.
\tag{PD22}
\]

The inverse is checked by integrating u^(gamma-1)e^(-su). For uniqueness, tilt both candidate measures by e^(-s_0u), making them finite; equality of Laplace transforms identifies those finite measures, and removing the tilt identifies the originals.

There is no atom at u=0, hence c=0. A radial density satisfies

\[
\frac{d\lambda}{du}=2\pi\sqrt u\,C_0(\sqrt u).
\]

Substitution yields exactly (PD6), since gamma=3/2-Delta. The same conclusion can be checked directly from

\[
\iint\psi_R(x)\psi_R(y)|x-y|^{-2\Delta}\,dx\,dy
=2^{4-2\Delta}\pi^{5/2}
 \Gamma(3/2-\Delta)R^{6-2\Delta}.
\tag{PD23}
\]

No density is inferred from a pointwise asymptotic alone: the positive-measure Laplace identity determines the whole covariance, including its possible contact part.

Every tangent has the same v_1 and q, hence the same kappa. Tightness of the original pressure family and uniform integrability of all fixed products now imply full-mesh convergence of E Phi_a(f)Phi_a(g) for all Schwartz f,g. If a second moment failed to converge to (PD6), a violating mesh sequence would admit a field subsequence, whose second moment would converge to (PD6), a contradiction.

This proves uniqueness of the covariance, not uniqueness of the full field law.

## 6. The strict dimension range and non-Gaussianity

Because A_Delta>0, the exact power (PD6) and the adopted outer bound C_0(r)<=A/r force 2Delta>=1. Otherwise their ratio grows without bound as r tends to infinity. Thus p>=6/5. This also excludes the provisional p=1 endpoint without invoking an L1 version of pressure-endpoint.md.

At p=6/5, (PD5) is precisely the global endpoint source bound. The tangent is nonzero, so the endpoint theorem EP3, with its stated OS II and massless Jost--Schroer inputs, excludes equality. Together with (PD16), this proves (PD4).

Since p<2 and Var Phi(psi)=v_1>0, (PD5) excludes a Gaussian psi marginal. More quantitatively the fixed-mesh Lee--Yang inequality

\[
\log E e^{t\Phi_a(\psi)}
\ge\frac12v_a(1)t^2+
 \frac1{24}\kappa_{4,a}(\psi)t^4
\]

passes to every tangent. Although psi has unbounded support, at each fixed a its lattice sum is absolutely summable and the random variable is bounded; nonnegative compact truncations give the same Lee--Yang statement by local uniform convergence of the entire moment generating functions. Combining with (PD5) gives

\[
-\kappa_4(\Phi(\psi))
\ge
\frac{12(2-p)}{4-p}\,v_1
\left(
\frac{v_1}{(4-p)\|\psi\|_p^p}
\right)^{2/(2-p)}
>0.
\tag{PD24}
\]

No zero-product/continuum interchange is used. The same strict witness can be moved to a sufficiently large nonnegative compact truncation of psi by the uniform Schwartz-moment estimates.

The regularity, rotation, clustering and corrected OS growth results of the unit apply with their existing scope and inherited inputs. Contact removal follows directly at second order from (PD22), and at every fixed even order from the full-measure Ising pairing bound EP4: the dominating products use disjoint pairs of the locally integrable covariance density (PD6), so they are locally integrable densities on the whole configuration space. Odd moments vanish. This step does not assert a uniform finite-mesh pure-power pressure bound from regular variation alone.

## 7. Dilation acts on the tangent set; a fixed law still needs an input

If Phi_(a_j) converges to Phi, then the exact identity gives

\[
\Phi_{a_j/R}(f)
\ \Rightarrow\
R^{-q}\Phi(f(\cdot/R)).
\tag{PD25}
\]

Indeed (PD7) holds for arbitrary Schwartz f, and r_(a_j)(R)->R^q. Thus dilation with dimension Delta acts within the actual pressure-tangent set.

It follows that uniqueness of the field tangent would imply exact scale covariance of its full law. Without uniqueness, (PD25) can move from one non-Gaussian tangent to another with the same exact two-point function. Equality of a radial covariance is insufficient to identify their connected higher moments.

This specifies a narrower remaining uniqueness question than the original unnormalized compactness problem, but does not solve it.

## 8. The fixed-amplitude obligation remains visible

Write

\[
b(a)=a^qL(a).
\tag{PD26}
\]

Equation (PD13) says L(Ra)/L(a)->1. A fixed pure-power amplitude requires the stronger property

\[
L(a)\to\ell\in(0,\infty).
\tag{PD27}
\]

If (PD27) holds, multiplying the field with normalizer a^q by c=ell/sqrt(A_Delta) gives the target unit two-point amplitude. This still leaves higher-law uniqueness and special conformal covariance.

Conversely, under (PD3), a finite nonzero full-mesh variance for a field normalized by a fixed constant times a^q forces (PD27), because

\[
\operatorname{Var}\left(a^q\sum_x\sigma_x\psi(ax)\right)
=\frac{v_a(1)}{L(a)^2}.
\tag{PD28}
\]

There are useful sharper distinctions.

- Along a sequence where L(a)->infinity, the pure-power field tends to zero with every fixed mixed moment, by the uniform pressure-field bounds.
- Along a sequence where L(a)->0, the pure-power family is not tight even on psi. The Ising pairing bound gives E X^4<=3(E X^2)^2; Paley--Zygmund therefore gives P(X^2>=E X^2/2)>=1/12, while (PD28) diverges.
- Two distinct finite positive accumulation values of L give different limiting psi variances. They already obstruct the requested full-mesh moment limit.

These alternatives do not prove which case occurs in the original model.

The derivative form from pressure-scaling.md remains exact:

\[
\frac{d\log L(a)}{d\log a}
=\Delta-\Delta_{\rm eff}(a).
\tag{PD29}
\]

Equation (PD17) sends the integrand to zero, but convergence of its logarithmic primitive is additional. Scalar functions P(h)=h^p(\log(1/h))^eta at sufficiently small h illustrate this distinction: for 1<p<4/3 they obey positivity, convexity, concavity of P', and the magnetic lower bound locally, while their inverse has a nonconstant logarithmic factor. Such functions are illustrative scalar data, not constructed Ising pressures.

## 9. Why one discrete dilation alone leaves an oscillation

For an elementary illustration, set, at small h>0,

\[
\widetilde P(h)=h^p
 \exp\{\epsilon\sin(\omega\log h)\},
\qquad 1<p<4/3,
\quad
\omega=\frac{2\pi p}{3\log2}.
\tag{PD30}
\]

For sufficiently small nonzero epsilon this function has positive derivative, positive second derivative, and negative third derivative at every small h. To see all three signs uniformly, write k=p+epsilon omega cos(omega log h). Then

\[
\widetilde P'=\frac{\widetilde P}{h}k,\qquad
\widetilde P''=\frac{\widetilde P}{h^2}
 [k(k-1)+\dot k],
\]

\[
\widetilde P'''=\frac{\widetilde P}{h^3}
 [k(k-1)(k-2)+3(k-1)\dot k+\ddot k].
\tag{PD31}
\]

Dots denote log-h derivatives. At epsilon=0 the signs are strict and independent of h; bounded trigonometric perturbations preserve them for sufficiently small epsilon. Also P'(0+)=0 and the lower bound by a positive multiple of h^(4/3) hold locally.

Nevertheless

\[
\widetilde P(2^{3/p}h)=8\widetilde P(h),
\]

so its inverse normalizer has an exact ratio at mesh dilation 2, while a generic other dilation keeps a log-periodic oscillation. It is not regularly varying. This demonstrates why scalar convexity/GHS bounds and a single discrete scale do not justify a continuous exponent.

No Lee--Yang zero distribution or lattice realization is claimed for this illustrative pressure. Its role is limited to the insufficiency of the scalar inequalities actually used in the ratio argument. The second multiplicatively independent dilation in (PD3) removes precisely this scalar ambiguity.

## 10. Source and input ledger

- source-growth.md and pressure-tangent.md: actual pressure normalization, arbitrary-source inequality, compactness and mixed-moment passage.
- pressure-scaling.md, PS18--PS20: actual convexity/GHS pressure bounds and the amplitude drift identity.
- pressure-record-selection.md, RS3--RS4: the primary critical magnetic lower bound, sourced there to Duminil-Copin--Tassion, Proposition 2.3 of [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3).
- pressure-rotation-bridge.md: the explicit actual one-bump reduction and frozen radial covariance/regular hierarchy imports from TheorySwampland/ising-model at ad44e35149b82033b1705c47aabe30227b469c73.
- pressure-endpoint.md: strict exclusion of p=6/5, using corrected OS reconstruction and the massless Jost--Schroer--Pohlmeyer theorem under its named hypotheses.
- Historical context only: J. Lamperti, Semi-stable stochastic processes, Transactions of the AMS 104 (1962), 62--78. [The author's publication account](https://math.dartmouth.edu/~lamperti/cv1.html) describes the asymptotic scaling mechanism. The direct proofs (PD7)--(PD15) do not import a theorem from that paper; the publisher PDF was not accessible through the current retrieval.

The new conditional reduction is from three full-mesh scalar variance limits to regular variation, a strict admissible index range, exact full-mesh covariance convergence and non-Gaussian tangents. Proving those three scalar limits for the actual critical model remains open. A constant normalizer amplitude, uniqueness of higher moments and special conformal covariance remain separate obligations.
