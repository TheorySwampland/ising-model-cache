# Magnetic pressure, pure-power scaling, and a non-Gaussian compactness criterion

Date: 2026-10-27. Research note for Phase 2, session 2. The full Physics Atlas #13 proposition is not proved here. The results below are implications with explicit model inputs; no independent review or formal verification is claimed.

## 1. Purpose and exact model

Use the critical nearest-neighbor ferromagnetic Ising free state on Z^3 specified in `../input/problem.md`. Write the dimensionless homogeneous magnetic pressure increment as

\[
P(h)=\lim_{L\to\infty}\frac{1}{|\Lambda_L|}
 \log\frac{Z_{\Lambda_L}(\beta_c,h)}{Z_{\Lambda_L}(\beta_c,0)},\qquad P(0)=0.
\tag{PS1}
\]

The limit is independent of the usual finite-volume boundary prescription. This note uses the exact arbitrary-source comparison derived in [source-growth.md](source-growth.md): for finitely supported real lattice sources,

\[
\log\mathbb E_{\mu_{\beta_c}^{\mathrm f}}
 e^{\sum_x h_x\sigma_x}
 \le \sum_x P(|h_x|).
\tag{PS2}
\]

Its input is finite-torus reflection positivity/chessboard dissemination followed by nonnegative-source ferromagnetic monotonicity and the thermodynamic limit. The signed-source step follows from the nonnegative zero-field even correlations. This is an input established in the companion note, not a consequence of scale or conformal invariance.

The motivation is to isolate a genuinely nonlinear condition which can provide both source regularity and non-Gaussianity. An upper magnetic pressure exponent must be proved for this same critical lattice model; it is not supplied by the constructive-RG vocabulary.

## 2. A conditional pure-power compactness theorem

**Assumption P(p).** There are p in (1,2), C_0 finite, and h_0>0 such that

\[
P(h)\le C_0 h^p\qquad(0\le h\le h_0).
\tag{PS3}
\]

Because |sigma_x|=1, P(h)<=h for h>=0. Enlarging C_0 extends (PS3) to every h>=0: for h>=h_0, h<=h_0^{1-p}h^p. No large-source estimate is being imported through a small-h hypothesis.

For a fixed c>0 set

\[
\Delta=3-\frac3p,\qquad b_a=c a^{3/p},\qquad
\Phi_a(f)=b_a\sum_x\sigma_x f(ax),\qquad
\|f\|_{p,a}^p=a^3\sum_x|f(ax)|^p.
\tag{PS4}
\]

Then for every real Schwartz f and every real t,

\[
\boxed{\log\mathbb E e^{t\Phi_a(f)}
 \le C_0c^p |t|^p\|f\|_{p,a}^p.}
\tag{PS5}
\]

**Proof.** Apply (PS2) to h_x=t b_a f(ax), followed by (PS3). Since b_a^p=c^p a^3, the lattice sum is exactly the discrete L^p norm in (PS4). Truncation of the source to finite boxes and dominated convergence extend the inequality to Schwartz sources; at each fixed a, sum_x |f(ax)| is finite and spins are bounded. This proof preserves the original state and the original normalization.

### 2.1 Tail and moment control

Put q=p/(p-1)>2 and K_a(f)=C_0c^p||f||_{p,a}^p. Chernoff optimization in t gives

\[
\mathbb P(|\Phi_a(f)|\ge u)
 \le 2\exp\left[-(p-1)p^{-p/(p-1)}
 K_a(f)^{-1/(p-1)}u^q\right]
\tag{PS6}
\]

when K_a(f)>0; the zero case is immediate. Consequently, for each integer n>=1,

\[
\big(\mathbb E|\Phi_a(f)|^n\big)^{1/n}
 \le C_{p,C_0,c}\,n^{1/q}\|f\|_{p,a}.
\tag{PS7}
\]

These are uniform finite-moment estimates with a stretched-exponential tail stronger than a Gaussian tail. They control fluctuations of each smeared field and do not assert any independence between disjoint regions.

For Np>3 and 0<a<=1, the discrete norms satisfy

\[
\|f\|_{p,a}\le C_{N,p}
 \sup_x (1+|x|)^N|f(x)|.
\tag{PS8}
\]

The bound follows by splitting lattice points into unit physical annuli and counting them. In particular the second moments are controlled by one continuous Schwartz seminorm, uniformly in a. Choose a Hilbert Schwartz seminorm dominating this seminorm and then a stronger Hilbert seminorm with Hilbert-Schmidt inclusion. Summing the second-moment bound over an orthonormal basis gives a uniform second moment in a negative Hilbert Schwartz space. A further compact Hilbert inclusion gives tightness in S'(R^3). Equivalently one can use the nuclear-space tightness criterion for equicontinuous characteristic functionals.

If Phi_(a_j) converges in law in S', every finite family of evaluations converges jointly. Applying (PS7) at an order larger than the total degree and using Holder proves uniform integrability of every fixed product. Thus every mixed moment converges to the corresponding finite moment along this same subsequence. No new subsequence is selected for different moments.

Since ||f||_(p,a)^p -> ||f||_p^p, each subsequential law obeys

\[
\log\mathbb E e^{t\Phi(f)}
 \le C_0c^p |t|^p\|f\|_p^p.
\tag{PS9}
\]

Fatou/Portmanteau applied to truncated exponential functions is sufficient for the inequality; uniform exponential integrability obtained by using (PS5) with a larger |t| gives convergence as well.

### 2.2 A same-normalization nondegeneracy input proves non-Gaussianity

Assume in addition that there are a real Schwartz f_0 and v>0 with

\[
\liminf_{a\downarrow0}\mathbb E\Phi_a(f_0)^2\ge v.
\tag{PS10}
\]

Every subsequential limit then has Var Phi(f_0)>=v, by the moment convergence just proved. If that marginal were centered Gaussian with variance v_0>0, its log Laplace transform would be v_0 t^2/2, contradicting (PS9) as |t|->infinity because p<2. Spin-flip symmetry supplies centering. Therefore:

**Pressure/nondegeneracy criterion.** Under P(p) and (PS10), the fields (PS4) are tight, all mixed moments pass to each subsequential limit, and every subsequential limit has a non-Gaussian f_0 marginal.

This criterion needs no previously proved scale invariance, O(3) invariance, pointwise density, conformal identity, or fourth-cumulant lower bound. It does need the pressure exponent and the positive variance at exactly the normalization (PS4). Nondegeneracy under some other normalization would not substitute for (PS10).

For the exponent range in the original problem,

\[
\frac12<\Delta<1
\quad\Longleftrightarrow\quad
\frac65<p<\frac32.
\tag{PS11}
\]

The theorem does not provide a p in this interval. A pressure upper bound alone can yield a field that converges to zero. Even both inputs leave uniqueness of the subsequential law and the fixed two-point normalization unpaid.

### 2.3 A quantitative fourth-cumulant consequence using Lee--Yang

The same two inputs give an explicit negative fourth cumulant for a nonnegative compactly supported smear. This is useful when a later argument needs a connected four-point witness rather than only a contradiction with Gaussian growth.

Let X=Phi_a(f), with f>=0 smooth and compactly supported. At each fixed a this is a bounded finite nonnegative weighted sum of spins in the infinite free state. The finite-volume multivariate Lee--Yang theorem, followed by locally uniform convergence of the bounded-spin moment generating functions, implies that M(z)=E exp(zX) has only imaginary zeros. Spin-flip symmetry makes M even. Since X is bounded, M has finite exponential type and order at most one. Pairing the zeros in the Hadamard factorization therefore gives

\[
M(t)=\prod_j\left(1+\frac{t^2}{r_j^2}\right),\qquad
r_j>0,\qquad \sum_jr_j^{-2}<\infty.
\tag{LY1}
\]

Multiplicity is included. The linear exponential factor is zero by evenness; there is no quadratic exponential factor for this bounded fixed-a variable. Thus, writing v=E X^2 and kappa_4=E X^4-3v^2,

\[
v=2\sum_jr_j^{-2},\qquad
\kappa_4=-12\sum_jr_j^{-4}.
\tag{LY2}
\]

The elementary inequality log(1+x)>=x-x^2/2 for x>=0 yields the global lower bound

\[
\log\mathbb E e^{tX}\ge\frac{v t^2}{2}
                       +\frac{\kappa_4t^4}{24}.
\tag{LY3}
\]

Suppose log E exp(tX)<=K|t|^p for all real t, with K>0, 1<p<2, and v>0. Combining the inequalities gives, for every t>0,

\[
-\kappa_4\ge\frac{12v}{t^2}-24K t^{p-4}.
\]

Choose t^{2-p}=K(4-p)/v, which maximizes this lower bound. The result is

\[
\boxed{-\kappa_4\ge
 \frac{12(2-p)}{4-p}\,v
 \left(\frac{v}{K(4-p)}\right)^{2/(2-p)}.}
\tag{LY4}
\]

Equivalently the normalized fourth-cumulant ratio (three times the usual Binder cumulant) obeys

\[
\boxed{\frac{-\kappa_4}{v^2}\ge
 12(2-p)(4-p)^{-(4-p)/(2-p)}
 \left(\frac{v^{p/2}}{K}\right)^{2/(2-p)}.}
\tag{LY5}
\]

Here K can be K_a(f) from (PS5). A uniform positive lower bound on v and a finite uniform upper bound on K give a strictly positive bound in (LY4), uniform in the mesh. All fourth moments pass to each subsequential limit by Section 2.1, so the strict negative fourth cumulant survives that limit. There is no interchange of the infinite product with the continuum limit in this argument.

For the qualitative existence statement, the variance witness in (PS10) can be replaced by a nonnegative compact smooth witness. First truncate f_0 smoothly; (PS7) at n=2 makes the truncation error uniformly small in L2 of the field. Next dominate the absolute value of the truncated function by a nonnegative smooth compact bump. Nonnegative lattice two-point correlations imply that this domination cannot decrease its variance below the signed truncated variance. This step may change the constants and the witness, but it keeps the normalization fixed.

The Lee--Yang input is classical. A primary modern statement for nonnegative weighted Ising sums, together with the product representation for Lee--Yang variables, appears in Newman--Wu, Section 1 and Proposition 13 (see Sources). The inequalities (LY3)--(LY5) are derived here; no claim of literature novelty is made. Their pressure exponent and same-normalization variance hypotheses remain open for the target model.

## 3. What the RP1 source bound would already imply under scale invariance

This section is an independent continuum implication. It makes precise why a strong source bound cannot be treated as an innocuous substitute for the critical Ising estimates.

Let Phi be a centered random distribution on R^d, 0<Delta<d/2, and assume exact scale covariance of its law:

\[
\Phi(f(\cdot/R))\overset{\rm law}=R^{d-\Delta}\Phi(f)
\qquad(R>0).
\tag{PS12}
\]

Assume also

\[
\log\mathbb E e^{\Phi(g)}\le C(\|g\|_1+\|g\|_2^2)
\quad\text{for every real Schwartz }g.
\tag{PS13}
\]

Apply (PS13) to

\[
g_R(x)=tR^{-(d-\Delta)}f(x/R).
\]

The left side equals log E exp(t Phi(f)), while the right side is

\[
C\left(|t|R^\Delta\|f\|_1
       +t^2R^{2\Delta-d}\|f\|_2^2\right).
\tag{PS14}
\]

Writing A=||f||_1 and B=||f||_2^2, choose

\[
R^{d-\Delta}=\frac{d-2\Delta}{\Delta}\frac{|t|B}{A}
\]

for nonzero f and t. With p=d/(d-Delta), this gives

\[
\boxed{\log\mathbb E e^{t\Phi(f)}
 \le C K_{d,\Delta}|t|^p
 \|f\|_1^{(d-2\Delta)/(d-\Delta)}
 \|f\|_2^{2\Delta/(d-\Delta)}.}
\tag{PS15}
\]

Here K_(d,Delta)=r^(Delta/(d-Delta))+r^((2Delta-d)/(d-Delta)), with r=(d-2Delta)/Delta. The sum of the powers of ||f|| is p, as required by source homogeneity.

Since p<2, every nonzero marginal covered by (PS15) is non-Gaussian. Thus under nondegenerate scale invariance, (PS13) already carries enough nonlinear information to exclude Gaussianity. It cannot follow solely from a massless Gaussian comparison or from reflection positivity.

An even quicker calibration for Gaussian laws is to replace g by tg in (PS13) and let |t|->infinity. It would force

\[
\operatorname{Var}\Phi(g)\le2C\|g\|_2^2.
\tag{PS16}
\]

For a nonzero scale-covariant covariance with Delta<d/2, dilating g multiplies the variance/L2-squared ratio by R^(d-2Delta), contradicting (PS16). This obstruction concerns the strong global source bound; it does not obstruct the finite-mirror planar spectral argument in [reflection-route.md](reflection-route.md), which avoids that bound.

If the original pure-power Ising fields have a full-sequence limit, (PS12) follows directly from their exact lattice identity

\[
\Phi_a(f(\cdot/R))=R^{3-\Delta}\Phi_{a/R}(f).
\tag{PS17}
\]

A single unspecified subsequential limit does not automatically satisfy (PS12); the rescaled mesh sequence can select a different tangent. Section 2 deliberately avoids this issue.

## 4. A scalar drift for a pressure-selected normalization

The companion note constructs the normalization b_a=P^(-1)(a^3), with its own compactness theorem. For h>0 the pressure is differentiable and strictly increasing. At a point with P(b_a)=a^3,

\[
\frac{d\log b_a}{d\log a}
 =\frac{3P(b_a)}{b_aP'(b_a)},\qquad
\Delta_{\rm eff}(a)=3-\frac{3P(b_a)}{b_aP'(b_a)}.
\tag{PS18}
\]

Convexity and GHS imply, with m=P',

\[
P(h)\le h m(h),\qquad P(h)\ge\tfrac12h m(h),
\quad 1\le\frac{hP'(h)}{P(h)}\le2.
\tag{PS19}
\]

The second inequality follows from concavity of m on positive h and m(0+)>=0. Hence the elementary available bounds only give 0<=Delta_eff<=3/2. They do not put its limit in the target interval or show that it has a limit.

For a candidate Delta, the exact amplitude drift is

\[
\frac{d}{d\log a}\log\frac{b_a}{a^{3-\Delta}}
 =\Delta-\Delta_{\rm eff}(a).
\tag{PS20}
\]

Thus a finite limiting logarithmic primitive of the right side would give a positive constant pure-power amplitude. Merely showing Delta_eff(a)->Delta does not suffice: a nonsummable logarithmic correction can remain. This is the pressure counterpart of the frozen variance-normalization primitive gap, with a different concrete scalar object.

If P(h)~A h^p with A>0, then b_a~A^(-1/p)a^(3/p). Regular variation P(th)/P(h)->t^p is weaker: it permits a nonconstant slowly varying amplitude. Neither statement is established for the exact critical 3D Ising model here.

## 5. Claim boundary and next model input

What has been derived:

* an explicit power-pressure criterion for tightness and all-moment subsequential compactness;
* a same-normalization positive-variance criterion which then forces non-Gaussianity;
* an explicit strictly negative fourth-cumulant bound under those same inputs, using a nonnegative compact smear and Lee--Yang;
* a dilation argument showing how the RP1 source bound already encodes subquadratic source growth for a scale-covariant critical field;
* an exact scalar effective dimension and amplitude-drift identity for pressure normalization.

What remains a model obligation:

* prove an appropriate small-field magnetic pressure upper bound at beta_c;
* obtain nondegeneracy under that same field normalization;
* remove any slowly varying factor and prove a unique full scaling limit;
* complete the OS/clustering, pointwise regularity and special-conformal requirements of the original problem.

The companion finite-size estimate P(h)<=h m_R^+(0)+(h^2/2)chi_R exposes one promising route to the first item. It needs a matching plus-boundary magnetization estimate as well as the covariance budget. The pressure formulation does not make that missing estimate disappear.

## Source

* [Unit problem](../input/problem.md) and [entry](../ENTRY.md); remote starting commit `cc607915133250b682262c5385a8052277f363cc`.
* [Arbitrary-source pressure comparison and pressure normalization](source-growth.md): complete derivations and primary chessboard/GHS provenance.
* [Finite-mirror planar rotation route](reflection-route.md): strong source domination is not assumed for the spectral comparison.
* Aizenman, Duminil-Copin and Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, CMP 334 (2015), 719--742, [arXiv:1311.1937](https://arxiv.org/abs/1311.1937). Critical continuity supplies P'(0+)=0 when that additional endpoint fact is needed; it supplies no pressure exponent in (PS11).
* C. M. Newman and W. Wu, *Lee--Yang Property and Gaussian Multiplicative Chaos*, CMP 369 (2019), 153--170, [doi:10.1007/s00220-019-03453-0](https://doi.org/10.1007/s00220-019-03453-0), [arXiv:1708.08820v3](https://arxiv.org/abs/1708.08820v3). Section 1 states the nonnegative weighted Ising Lee--Yang property; Section 3 discusses the canonical product and weak limits. Only the bounded fixed-mesh case is needed for (LY1).

The deductions (PS4)--(PS20) and (LY3)--(LY5) are written in this note. The pressure exponent and nondegeneracy are explicitly assumptions, not borrowed conclusions from an unvetted AI manuscript.
