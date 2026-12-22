# Magnetic covariance and the density of usable pressure scales

Date: 2026-10-27, America/Los_Angeles. Forward exploration from main 49f1c565df74194b36742e46d1d820b2b6409726. The root repository instruction and this unit's complete ENTRY.md were read. This note develops two actual-model deductions: a positive logarithmic density of the previously selected source-growth scales, and a thermodynamic homogeneous-field resolvent bound. The latter adopts the explicitly identified Phase 1 signed covariance comparison, in the finite-field form derived by session 1. No independent certification, novelty claim, critical exponent, noncollapse theorem, or full limit is asserted.

## 1. Outcome and input boundary

Keep the original critical free nearest-neighbor state on Z^3, its homogeneous dimensionless-field pressure increment P(h), and its positive-field magnetization M(h)=P'(h). Put

\[
b(a)=P^{-1}(a^3),\qquad
\Phi_a(f)=b(a)\sum_x\sigma_x f(ax).
\tag{MS1}
\]

The elementary pressure inputs, already paid in source-growth.md and pressure-record-selection.md, are

\[
P(h)\ge A h^{4/3}\quad(0<h\le h_0),\qquad
P(h)\le h,\qquad M(h)\longrightarrow0,
\]
\[
1\le \frac{hM(h)}{P(h)}\le2.
\tag{MS2}
\]

The first bound is the classical critical magnetic lower bound; the last follows from convexity and concavity of M at nonnegative fields. These statements do not assume an exponent.

For each fixed p in (4/3,2), a set of meshes of positive lower logarithmic density has the entire large-source envelope used by the record-selection argument. Its density is at least

\[
\rho_p=\frac{3p-4}{4(p-1)}>0.
\tag{MS3}
\]

Thus the good scales cannot all be arbitrarily sparse in logarithmic time. The density tends to zero as p decreases to 4/3; no positive density at the endpoint is proved.

For the magnetic comparison write G(x-y)=E_0 sigma_x sigma_y and
C_h(x-y)=Cov_h(sigma_x,sigma_y). Define the actual scalar

\[
d(h)=\int_0^h\frac{2M(u)}{1-M(u)^2}\,du.
\tag{MS4}
\]

The thermodynamic quadratic-form inequality obtained below is

\[
\boxed{0\preceq C_h\preceq R_{d(h)}
 :=(G^{-1}+d(h)I)^{-1}.}
\tag{MS5}
\]

The inverse expression is defined by its Fourier multiplier or the variational formula below, and does not require G to be a bounded invertible operator on ell^2. In particular,

\[
2P(h)\le d(h)\le\frac{2P(h)}{1-M(h)^2},
\qquad d(h)\sim2P(h)\quad(h\downarrow0).
\tag{MS6}
\]

This advances the finite-record magnetic inverse comparison to the actual homogeneous thermodynamic field. It is not a pointwise exponential-decay claim.

## 2. Record scales occupy positive logarithmic density

Fix p in (4/3,2), take h_0 in (MS2), and set

\[
h(\ell)=h_0e^{-\ell},\qquad
F_p(\ell)=\log\frac{P(h(\ell))}{P(h_0)}+p\ell
\quad(\ell\ge0).
\tag{MS7}
\]

Let H_p(ell)=max_(0<=s<=ell) F_p(s), and let

\[
E_p=\{\ell\ge0:F_p(\ell)=H_p(\ell)\}.
\tag{MS8}
\]

Positive-field pressure is differentiable, and (MS2) implies

\[
p-2\le F_p'(\ell)
=p-\frac{h(\ell)M(h(\ell))}{P(h(\ell))}
\le p-1.
\tag{MS9}
\]

In particular F_p and its running maximum are locally Lipschitz. The running maximum is locally constant where F_p<H_p. At almost every remaining point its derivative is nonnegative and at most p-1. Hence

\[
0\le H_p'(\ell)\le(p-1)\mathbf1_{E_p}(\ell)
\quad\hbox{for almost every }\ell.
\tag{MS10}
\]

One elementary justification of the derivative assertion is to take a point where both Lipschitz functions are differentiable. Off the closed contact set F_p=H_p, the maximum is locally constant. At a contact point, a positive derivative of H_p is supplied by the present endpoint of the maximum and cannot exceed the upper derivative of F_p. Only this upper bound is needed.

The critical lower pressure bound gives

\[
F_p(\ell)\ge(p-4/3)\ell-C_p.
\tag{MS11}
\]

Since H_p(0)=F_p(0)=0, integration of (MS10), together with H_p>=F_p, yields the actual quantitative occupation estimate

\[
\boxed{
|E_p\cap[0,T]|
\ge\frac{p-4/3}{p-1}\,T-\frac{C_p}{p-1}.
}
\tag{MS12}
\]

Here and below vertical bars on sets of real scales denote Lebesgue measure. No bound on the individual gaps between record times is inferred. A set can have positive lower density and still have arbitrarily long gaps.

At ell in E_p, if 1<=s<=h_0/h(ell), the field sh(ell) corresponds to the earlier time ell-log s. Therefore

\[
F_p(\ell-\log s)\le F_p(\ell),
\qquad
\boxed{\frac{P(sh)}{P(h)}\le s^p.}
\tag{MS13}
\]

For 0<=s<=1, convexity separately gives P(sh)/P(h)<=s. Thus every record time supplies the whole source-amplitude interval, not merely a derivative estimate at its endpoint.

### The exact mesh-density conversion

Let a_0=P(h_0)^(1/3), put a=a_0e^{-L}, and let

\[
\ell(L)=\log\frac{h_0}{b(a_0e^{-L})}.
\]

The pressure identity gives

\[
P(h_0e^{-\ell(L)})=P(h_0)e^{-3L},\qquad
\ell'(L)=\frac{3P(h)}{hM(h)}\in[3/2,3].
\tag{MS14}
\]

The map is strictly increasing. The record set in the L coordinate is
mathcal E_p={L:ell(L) in E_p}. Equivalently it is the running-record set of

\[
J_p(L)=\ell(L)-\frac3pL,
\qquad F_p(\ell(L))=pJ_p(L).
\tag{MS15}
\]

From P(h)>=A h^(4/3), one has b(a)<=A^(-3/4)a^(9/4), hence

\[
J_p(L)\ge\left(\frac94-\frac3p\right)L-C_p',
\qquad J_p'(L)\le3-\frac3p.
\]

Apply exactly the running-maximum argument above to obtain

\[
\boxed{
|\mathcal E_p\cap[0,T]|
\ge\frac{3p-4}{4(p-1)}\,T-C_p''.
}
\tag{MS16}
\]

For example p=3/2 gives lower logarithmic mesh density 1/4, and p=7/5 gives density 1/8. These are densities of available upper source envelopes. They are not measured critical exponents or a statement that the actual pressure has either of these powers.

## 3. Consequences for actual pressure tangents

Consider any sequence L_j in mathcal E_p with L_j tending to infinity and a_j=a_0e^(-L_j). The existing pressure-family tightness gives field subsequences with all mixed Schwartz moments converging. The source comparison and (MS13) give, for each fixed real t and Schwartz f, eventually

\[
\log E_0e^{t\Phi_{a_j}(f)}
\le a_j^3\sum_x\Psi_p(|tf(a_jx)|),
\qquad
\Psi_p(s)=
\begin{cases}s,&0\le s\le1,\\s^p,&s\ge1.\end{cases}
\tag{MS17}
\]

The eventual restriction h_j|t| ||f||_infinity<=h_0 is sufficient. Riemann sums and the previously paid exponential integrability show that every such tangent obeys

\[
\boxed{
\log E e^{t\Phi(f)}
\le\int\Psi_p(|tf(x)|)\,dx
\le |t|\|f\|_1+|t|^p\|f\|_p^p.
}
\tag{MS18}
\]

For p<2 this excludes a nonzero Gaussian marginal. Under the adopted positive radial covariance decomposition, the same shrinking L2 test argument as RS19--RS20 removes a covariance contact term: the two right-hand terms for f_epsilon=epsilon^(-3/2) f(./epsilon) tend to zero, with powers epsilon^(3/2) and epsilon^(3-3p/2).

The tangent may still be zero. A positive logarithmic density of useful source envelopes does not supply a variance lower bound.

There is a precise weaker way to combine this result with a future noncollapse input. Fix a nonnegative compact bump psi and v>0, and let

\[
\mathcal N_v=\{L\ge0:
\operatorname{Var}\Phi_{a_0e^{-L}}(\psi)\ge v\}.
\tag{MS19}
\]

If its lower logarithmic density is greater than 1-rho_p, then (MS16) and the elementary intersection bound imply that mathcal N_v cap mathcal E_p has positive lower density. A sequence in that intersection gives a nonzero non-Gaussian tangent by (MS18), with a strictly negative fourth cumulant by the already paid finite-source Lee--Yang inequality. This implication needs no uniform-in-scale bound on u_R. The required density estimate for mathcal N_v is not proved here.

Without such an additional input, the unconditional advance is (MS16), not noncollapse. The endpoint p=4/3 envelope from the previous diagonal record selection remains valid, but that selection has no positive-density conclusion in this note.

## 4. Finite homogeneous-field inverse covariance

This section adopts the finite positive-field inverse inequality in session 1,
magnetic-inverse-01.md, (I12)--(I14), at the pinned commit
49f1c565df74194b36742e46d1d820b2b6409726. The underlying absolute-field signed covariance comparison is the previously identified Phase 1 result, not a new public theorem or a consequence of entrywise GHS alone.

On a periodic cubic torus Lambda, let G_L=C_(L,0) and let C_(L,h) be the centered covariance at uniform field h>=0. All matrices are strictly positive definite. Translation invariance gives a common magnetization M_L(h). Along the path that increases every field coordinate together, the adopted identity yields

\[
C_{L,h}^{-1}-G_L^{-1}
=d_L(h)I+\mathcal R_{L,h},\qquad
\mathcal R_{L,h}\succeq0,
\]
\[
d_L(h)=\int_0^h\frac{2M_L(u)}{1-M_L(u)^2}\,du.
\tag{MS20}
\]

This is the sum of all one-coordinate inverse derivatives along the same simultaneous homogeneous path. The remainder is the integrated sum of the positive conditional-covariance remainders from that identity. Thus

\[
C_{L,h}\preceq(G_L^{-1}+d_L(h)I)^{-1}.
\tag{MS21}
\]

This is generally stronger than substituting sinh^2 h in the diagonal because M_L(u)>=tanh u. No claim that the remainder vanishes is made.

Critical-state uniqueness identifies the zero-field local torus limit with the prescribed free state. At positive fields the usual unique positive-field state gives local convergence of C_(L,h) and M_L(h). These are the same Gibbs-state passages already used for the actual-model infrared input.

For fixed h, finite energy bounds M_L(u)<=tanh(u+6 beta_c)<1 on 0<=u<=h. Therefore dominated convergence gives d_L(h)->d(h), with d defined in (MS4). Monotonicity of M and P(h)=integral_0^h M(u)du prove (MS6). Critical continuity makes the ratio in (MS6) tend to one.

## 5. Thermodynamic passage without an inverse-limit assumption

Finite-torus Fourier multipliers need not converge pointwise for the following argument. Use the parallel-sum variational identity, valid for any positive matrix A and d>0:

\[
\langle f,(A^{-1}+dI)^{-1}f\rangle
=\inf_u\left\{
\langle f-u,A(f-u)\rangle+d^{-1}\|u\|_2^2
\right\}.
\tag{MS22}
\]

It follows by completing the square, or by minimizing in each eigenvector of A. For fixed finitely supported f and u embedded in large tori, (MS21)--(MS22) imply

\[
\langle f,C_{L,h}f\rangle
\le\langle f-u,G_L(f-u)\rangle
+d_L(h)^{-1}\|u\|_2^2.
\]

Every term now has a local limit. Hence

\[
\langle f,C_hf\rangle
\le\inf_{u\ {\rm finitely\ supported}}
\left\{\langle f-u,G(f-u)\rangle
+d(h)^{-1}\|u\|_2^2\right\}.
\tag{MS23}
\]

Use normalized Haar measure dk/(2 pi)^3 on the Brillouin torus. The actual critical infrared bound and absence of a zero-mode atom give a nonnegative integrable density g(k) for G, satisfying

\[
G(x)=\int e^{ik\cdot x}g(k)\,\frac{dk}{(2\pi)^3},
\quad \int g(k)\,\frac{dk}{(2\pi)^3}=1,\qquad
g(k)\le\frac{A_{\rm IR}}{\varepsilon(k)},
\]
\[
\varepsilon(k)=2\sum_{i=1}^3(1-\cos k_i).
\tag{MS24}
\]

The Fourier form of the adopted critical infrared bound is already in the unit's source trail. The critical zero-field uniqueness/vanishing magnetization removes its possible constant mode. No radial continuum theorem is used in this section.

Trigonometric polynomials are dense in L2((1+g)dk). Indeed continuous functions are dense for this finite measure, and uniform trigonometric approximation then suffices. Therefore the infimum in (MS23) equals the unrestricted Fourier-space infimum. Minimizing pointwise gives

\[
\inf_u\int\{g|\widehat f-\widehat u|^2+d^{-1}|\widehat u|^2\}
=\int\frac{g}{1+dg}|\widehat f|^2.
\tag{MS25}
\]

This proves (MS5) as a quadratic form on finite tests, then on its natural completion. In particular C_h is a bounded covariance operator of norm at most 1/d(h). Applying this to normalized indicators of increasing boxes and using nonnegative positive-field covariances gives

\[
\boxed{\chi(h):=\sum_x C_h(x)\le d(h)^{-1}\le[2P(h)]^{-1}.}
\tag{MS26}
\]

The first assertion does not require that summability be assumed in advance. The box quadratic forms equal a monotone-limit weighted covariance sum, bounded by 1/d.

Since x/(1+dx) is increasing, (MS24)--(MS25) further imply

\[
\boxed{
C_h\preceq
A_{\rm IR}(-\Delta+A_{\rm IR}d(h))^{-1}
}
\tag{MS27}
\]

as lattice quadratic forms. Entrywise comparison with this massive Green function, an exponential mass gap, or a correlation-length exponent does not follow just from (MS27). Fourier multiplier order does not generally preserve pointwise order of the inverse transform.

## 6. An actual positive remainder and a regularized bubble inequality

Define the positive convolution operator

\[
B_h=R_{d(h)}-C_h\succeq0.
\tag{MS28}
\]

It is the thermodynamic remainder after the explicit diagonal mass contribution has been kept. The exact covariance loss decomposes as

\[
G-C_h=(G-R_{d(h)})+B_h,\qquad
\widehat{G-R_d}(k)=\frac{d\,g(k)^2}{1+d\,g(k)}.
\tag{MS29}
\]

At a single site, G(0)=1 and C_h(0)=1-M(h)^2. Consequently

\[
\boxed{
M(h)^2\ge
\int\frac{d(h)g(k)^2}{1+d(h)g(k)}
\,\frac{dk}{(2\pi)^3}.
}
\tag{MS30}
\]

The difference between the two sides is exactly B_h(0)>=0. The integral is finite even if the zero-field bubble integral g^2 diverges, because its integrand is bounded by g. Thus (MS30) is an actual regularized bubble inequality with its correct homogeneous magnetic scale.

No lower bound for B_h at macroscopic tests is supplied. Positive semidefiniteness alone does not determine its Fourier dependence or its critical scaling.

## 7. The explicit diagonal contribution vanishes on all continuum tests

Let h=b(a), so P(h)=a^3. By (MS6),

\[
d(b(a))\sim2a^3,\qquad b(a)\le C a^{9/4}.
\tag{MS31}
\]

For a real Schwartz f put w_a(x)=b(a)f(ax), and isolate the explicitly guaranteed covariance loss

\[
D_a(f)=
\langle w_a,(G-R_{d(b(a))})w_a\rangle\ge0.
\tag{MS32}
\]

The following estimates concern D_a, not an upper bound for the complete loss G-C_h.

The infrared multiplier gives, with constants independent of small a,

\[
\frac{d\,g(k)^2}{1+d\,g(k)}
\le \frac{C d}{|k|^2(|k|^2+c d)}
\quad(k\in[-\pi,\pi]^3),
\tag{MS33}
\]

where the representative near zero is understood and bounded parts are absorbed into C. The full integral of the right side is at most C sqrt(d). Poisson summation gives

\[
\widehat w_a(k)
=b(a)a^{-3}\sum_{n\in\mathbb Z^3}
\widehat f((k+2\pi n)/a).
\tag{MS34}
\]

For arbitrary f, its supremum is at most C_f b(a)a^(-3), so

\[
0\le D_a(f)\le C_f b(a)^2a^{-6}\sqrt{d(b(a))}
\le C_f b(a)^2a^{-9/2}\le C_f.
\tag{MS35}
\]

If integral f=0, then widehat f(0)=0. The central term in (MS34) is bounded by

\[
C_{f,N}\min(|k|/a,1)(1+|k|/a)^{-N};
\]

the remaining alias sum is O_(f,N)(a^N), uniformly on the Brillouin torus. For the central term use the weaker bound C d/|k|^4 in (MS33). Radial integration below |k|=a, with the extra factor (|k|/a)^2, is O(d/a); rapid decay gives the same order above a. The squared alias term integrates to O(a^(2N) sqrt(d)). Thus

\[
D_a(f)\le
C_f b(a)^2a^{-6}\{d(b(a))/a+a^{2N}\sqrt{d(b(a))}\}.
\]

Taking N sufficiently large and using (MS31) proves the actual estimate

\[
\boxed{
\int f=0\quad\Longrightarrow\quad
0\le D_a(f)\le C_f b(a)^2a^{-4}
\le C_f a^{1/2}\longrightarrow0.
}
\tag{MS36}
\]

This includes tests with no pointwise sign restriction. The discrete sampled sum need not vanish exactly; the Poisson alias estimate pays that distinction.

For general f, (MS35) tends to zero under the additional condition b(a)=o(a^(9/4)); that condition is not asserted for the actual model. The mean-zero result (MS36) requires no such strengthening.

At pressure normalization the explicit diagonal produces a comparison mass squared of order a^3 in lattice units. Dividing by the lattice kinetic scale a^2 leaves a physical comparison mass squared of order a. It therefore does not give a nonzero continuum mass. Equation (MS36) is a sharper observable statement: the guaranteed local diagonal mechanism becomes invisible on mean-zero continuum tests. Any nonvanishing covariance loss on such tests must be carried by B_h from (MS28).

This identifies a substantive remaining collective estimate in the magnetic inverse route. Replacing B_h by zero would discard precisely the component that can survive this limit.

### A full-test upgrade using the existing tangent clustering

The lead's synthesis with association-clustering.md gives a stronger consequence. Adopt that note's full-law clustering conclusion for pressure tangents, with exactly its named frozen covariance inputs. Then

\[
\boxed{
D_a(f)\longrightarrow0
\quad\hbox{for every real Schwartz }f
\quad\hbox{along all real meshes }a\downarrow0.
}
\tag{MS37}
\]

No uniform boundary-mean, pressure exponent, nonzero tangent, or variance-limit hypothesis is added. Unlike (MS36), this upgrade uses the already adopted frozen tangent package, and no mesh rate is supplied.

Here is a proof that does not assume that finite-torus Fourier multipliers or defect kernels have limits. Fix a nonnegative compact smooth eta of integral one, let eta_L(x)=L^(-3)eta(x/L), and write f_L=f*eta_L. Then f_L is Schwartz and integral(f-f_L)=0. Positive semidefiniteness and the inequality G-R_d<=G imply the covariance-seminorm triangle inequality

\[
\sqrt{D_a(f)}
\le\sqrt{D_a(f-f_L)}
 +\sqrt{D_a(f_L)}
\le\sqrt{D_a(f-f_L)}
 +\sqrt{\operatorname{Var}_0\Phi_a(f_L)}.
\tag{MS38}
\]

Suppose a sequence of meshes violated (MS37). Pressure-family tightness supplies a subsequence converging to an actual tangent Phi, with every fixed mixed moment converging. For each fixed L, (MS36) kills the first term of (MS38). Therefore

\[
\limsup_{a\ {\rm in\ that\ subsequence}}D_a(f)
\le\operatorname{Var}\Phi(f_L).
\tag{MS39}
\]

The right side tends to zero as L tends to infinity. Indeed Phi(f_L) is the L2 average of translated Phi(f) with weight eta_L. Stationarity gives its variance as the corresponding double average of Cov(Phi(f),tau_y Phi(f)). The latter is bounded by Var Phi(f) and tends to zero as |y| tends to infinity by clustering. Split the double average into |y-z|<=R, whose weight is O_eta(R^3/L^3), and its complement, where the covariance is uniformly small once R is large. First take L to infinity and then R to infinity. This proves the required vanishing and contradicts the proposed violating sequence.

The proof also applies to the zero tangent. By Cauchy--Schwarz in the positive defect form, the mixed bilinear defects tend to zero for every pair of Schwartz tests.

Consequently the entire pressure-scale magnetic covariance response, if nonzero, is asymptotically carried by the positive remainder:

\[
\boxed{
\langle w_a^f,(G-C_{b(a)})w_a^g\rangle
=\langle w_a^f,B_{b(a)}w_a^g\rangle+o(1),
\qquad w_a^f(x)=b(a)f(ax).
}
\tag{MS40}
\]

The error tends to zero along the full mesh family. No limit for either of the two potentially nonzero terms in (MS40) is asserted. This is a localization of the missing magnetic contribution, not a proof that it is positive or has a unique scaling law.

## 8. Homogeneous response if the zero-field pressure family collapses

There is a useful exact interpretation of the remaining noncollapse problem. In the homogeneous-field state at h=b(a), define the same scaled random distribution

\[
\Phi_a^{(h)}(f)=b(a)\sum_x\sigma_xf(ax).
\]

Its mean satisfies

\[
E_h\Phi_a^{(h)}(f)
=\frac{hM(h)}{P(h)}
\left(a^3\sum_x f(ax)\right),
\qquad
1\le\frac{hM(h)}{P(h)}\le2.
\tag{MS41}
\]

The adopted covariance order C_h<=G in arbitrary signed directions gives

\[
\operatorname{Var}_h\Phi_a^{(h)}(f)
\le\operatorname{Var}_0\Phi_a(f).
\tag{MS42}
\]

If along some mesh sequence the zero-field pressure family collapses in all smeared variances, choose a subsequence on which hM(h)/P(h)->m_* in [1,2]. Then every finite vector of homogeneous-field smears converges in L2 to

\[
f\longmapsto m_*\int f.
\tag{MS43}
\]

The same statement holds in S' after the usual uniform seminorm tightness passage: the centered covariance is bounded by that of the pressure family, and the means in (MS41) are uniformly controlled continuous functionals on Schwartz space. The L2 finite-dimensional conclusion (MS43) needs only (MS42). No higher-moment convergence in this homogeneous-field experiment is required or asserted here.

This deterministic nonzero homogeneous-field limit is not a contradiction to zero-field collapse. A uniform field on the entire infinite lattice is not the finite continuum density exp(Phi(f)) for one compact f. The missing local-to-thermodynamic comparison is exactly where the scalar boundary input enters the earlier noncollapse argument. One must not identify these two tilts or exchange the limits without an additional estimate.

## 9. Source and continuation ledger

- Actual pressure inequalities and compactness: source-growth.md and pressure-record-selection.md. The latter gives the primary Duminil-Copin--Tassion source for P(h)>=A h^(4/3). Equations (MS7)--(MS18) strengthen the set of available scales by an elementary running-maximum calculation; they do not duplicate the old selection as a new noncollapse theorem.
- Finite magnetic inverse input: [session 1, magnetic-inverse-01.md](https://github.com/TheorySwampland/ising-model-cache/blob/49f1c565df74194b36742e46d1d820b2b6409726/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/magnetic-inverse-01.md), especially (I12)--(I17). Its microscopic source-sensitive signal and limitation are explicit there. This note uses the uniform thermodynamic path instead.
- Underlying signed covariance comparison: [frozen Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), Sections 2--3, blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7. It remains an adopted research proof. Entrywise GHS is not substituted for its Loewner assertion.
- Critical state and infrared inputs: Aizenman--Duminil-Copin--Sidoravicius, [arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3), Corollaries 1.4--1.5, Section 3.3 and Appendix B; Froehlich--Simon--Spencer, [author-hosted original PDF](https://math.caltech.edu/SimonPapers/65.pdf). Their precise use is already recorded in conditional-fluctuation.md.
- The nearby session 1 fractional Mellin and Poisson-angle notes were read only for orientation. No scalar pressure power, nonzero defect floor, or covariance dispersion is imported from them.

The immediate usable outputs are the positive scale density (MS16), the actual thermodynamic comparison (MS5), the regularized bubble budget (MS30), and the vanishing of its explicit diagonal contribution on mean-zero pressure-scale tests (MS36). With the existing adopted tangent clustering package, that vanishing holds for all Schwartz tests along all meshes, (MS37), so the magnetic covariance response is asymptotically entirely in the positive remainder, (MS40). The unresolved targets are a quantitative overlap of good source-growth scales with noncollapse scales and a collective estimate for B_h. The required fixed pure-power normalization, higher-moment uniqueness, and special conformal covariance remain open.
