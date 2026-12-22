# Fractional Lee--Yang gauges from the covariance deficit

Continuation batch after the unit's `normalization-02.md`.

## Result and provenance

For every nonnegative summable source in the actual critical free Ising state, this note constructs a continuous family of convex homogeneous functionals indexed by \(2<p<4\). They measure the complete positive-source Lee--Yang zero family, admit signed Hessians given by positive integrals of actual magnetic covariance deficits, and obey Minkowski, source stability, and an exact smoothing budget. The source can have arbitrary, including macroscopic, support. No higher signed cumulant Hessian is assumed.

The crucial real-field comparison is **an existing Phase 1 theorem**. In full,

\[
\operatorname{Cov}_{H}\preceq\operatorname{Cov}_{g}
\quad\text{if }H\geq|g|,
\tag{M1}
\]

was already proved in frozen unit 3.3.2, `work/fourth-cumulant-matrix-and-field-comparison.md`, Sections 2--3. That source also proves the quantitative signed fourth-form lower bound and fourth-root positive-source Minkowski. Its full text was read in this batch. Those results, and their pinning/ghost reformulations in this unit, are not new mathematical results of the present batch.

The nearby Phase 1 Mellin construction in unit 3.3.8, `work/pressure-mellin-flow-batch-06.md`, was also read in full. It integrates **pressure** in the range \(1<p<2\), proving fractional root-density and ellipsoid-flow results. The present construction integrates the **variance-subtracted pressure** in the complementary range \(2<p<4\). It yields convexity with respect to all signed source directions and a finite functional under a mere variance bound, including at a Lee--Yang limit with a Gaussian component. These are the claims developed below; no literature-priority assertion is made.

The attempted extension to complete monotonicity of real-field covariance, or all-order signed cumulant positivity for arbitrary sources, remains unresolved. The results here replace that unpaid sign with an explicit positive integral over real fields. They do not establish the critical exponent, fixed amplitude, a nonzero limiting defect, full-sequence convergence, or conformal covariance.

## 1. Original source and paid real-field input

Begin with a finite zero-field pairwise ferromagnetic Ising graph. Let

\[
W_w=\sum_iw_i\sigma_i,\quad w_i\geq0,
\qquad Z_z=\sum_i z_i\sigma_i,\quad z_i\in\mathbb R,
\]

\[
V(w)=E_0W_w^2=w^{\mathsf T}Gw,
\qquad P(h)=\log E_0e^{h\cdot\sigma},
\qquad R(h)=\tfrac12h^{\mathsf T}Gh-P(h).
\tag{M2}
\]

All covariances below include their actual tilted means. The existing comparison (M1), with \(g=0\), gives on the nonnegative orthant

\[
D^2R(h)[z,z]
=\operatorname{Var}_0Z_z-\operatorname{Var}_{h}Z_z\geq0.
\tag{M3}
\]

Thus \(R\) is convex there. Its value and gradient vanish at zero, so it is nonnegative there.

Two related entrywise facts will be used separately from the matrix order. DSS gives \(G_{ij}-C_h(i,j)\geq0\), where \(C_h\) is the actual tilted covariance. Along the positive segment from zero to \(h\),

\[
\partial_iR(h)
=\int_0^1\sum_j\{G_{ij}-C_{sh}(i,j)\}h_j\,ds\geq0.
\tag{M4}
\]

Consequently \(R\) is coordinatewise increasing on this cone. Its nonnegative mixed coordinate derivatives also give

\[
R(f+g)\geq R(f)+R(g)\qquad(f,g\geq0).
\tag{M5}
\]

For example, integrate \(D R(f+sg)[g]\geq D R(sg)[g]\) over \(0\leq s\leq1\). These statements use the original probability law throughout.

For an infinite lattice source in \(\ell^1\), the finite-volume and deterministic source truncations are the same as those already paid for (M1). In particular \(|W_w|\leq\|w\|_1\), and moment generating functions converge uniformly on compact complex parameter sets. This will allow the finite formulas below to pass to the prescribed \(\mu_{\beta_c}^{\mathrm f}\), without changing its Gibbs state.

## 2. A subtracted Mellin transform and its exact constant

Fix

\[
2<p<4,\qquad
c_p=-\frac{\pi}{p\sin(\pi p/2)}>0.
\tag{M6}
\]

For a nonnegative source define

\[
\boxed{
F_p(w)=\frac1{c_p}\int_0^\infty
\left\{\frac{t^2V(w)}2-\log E_0e^{tW_w}\right\}
t^{-p-1}\,dt.
}
\tag{M7}
\]

Both endpoints are paid. At zero, spin flip and the Taylor expansion give

\[
R(tw)=\frac{K(w)t^4}{24}+O(t^6),
\qquad K(w)=-\kappa_4(W_w),
\tag{M8}
\]

while at infinity \(0\leq R(tw)\leq t^2V(w)/2\), since \(P(tw)\geq0\). Therefore the integral is finite for precisely the displayed open range by these bounds. No large-field correlation estimate is required.

At a fixed bounded positive source, the retained paired Lee--Yang factorization is

\[
E_0e^{zW_w}=\prod_j(1+\lambda_j(w)z^2),
\quad\lambda_j(w)>0,
\quad\sum_j\lambda_j(w)=V(w)/2.
\tag{M9}
\]

The zeros are counted with multiplicity, and \(\lambda_j\) is the inverse square of a positive imaginary zero height. There is no quadratic Gaussian factor for this bounded source; the precise finite-volume and \(\ell^1\) passages are retained from the cited Phase 1 factorization. A possible Gaussian factor in a limit is treated in Section 6.

The elementary identity

\[
\begin{aligned}
\int_0^\infty\{u^2-\log(1+u^2)\}u^{-p-1}\,du
&=\frac2p\int_0^\infty\frac{u^{3-p}}{1+u^2}\,du\\
&=-\frac{\pi}{p\sin(\pi p/2)}=c_p
\end{aligned}
\tag{M10}
\]

follows by integration by parts and the beta integral. The boundary terms vanish because \(2<p<4\). Every summand
\(t^2\lambda-\log(1+t^2\lambda)\) is nonnegative. Tonelli and the substitution \(u=t\sqrt\lambda\) therefore prove

\[
\boxed{F_p(w)=\sum_j\lambda_j(w)^{p/2}.}
\tag{M11}
\]

This representation does not require labeling roots continuously as the source varies. Definition (M7) itself supplies the measurable and differentiable functional. Since the roots scale by \(\lambda_j(aw)=a^2\lambda_j(w)\), or directly by substituting in (M7),

\[
F_p(aw)=a^pF_p(w),\qquad a\geq0.
\tag{M12}
\]

## 3. A macroscopic signed Hessian and its radial Schur bound

For a finite coefficient space, the integral (M7) can also be evaluated on signed sources as a real integral; its convexity is asserted only at nonnegative base points. Differentiating twice gives

\[
\boxed{
D^2F_p(w)[z,z]
=\frac1{c_p}\int_0^\infty
t^{1-p}\{\operatorname{Var}_0Z_z-
\operatorname{Var}_{tW_w}Z_z\}\,dt\geq0.
}
\tag{M13}
\]

The base \(w\) has arbitrary nonnegative support and the direction \(z\) has arbitrary signs and arbitrary support. This is a signed matrix statement for a fractional functional, not a claimed sign of any unintegrated sixth or higher cumulant tensor.

Here are the derivative endpoint bounds. In a compact set of finite source parameters, spin flip makes the covariance gap \(O(t^2)\) as \(t\to0\); hence the integrand in (M13) is \(O(t^{3-p})\). At infinity each covariance is bounded by the deterministic squared source bound, so the absolute integrand is \(O(t^{1-p})\). The same bounds on compact source sets pay differentiation under the integral. At a nonnegative base, (M1) further improves the large-field bound to

\[
0\leq\operatorname{Var}_0Z_z-
\operatorname{Var}_{tW_w}Z_z\leq\operatorname{Var}_0Z_z.
\]

These arguments also apply to \(\ell^1\) base sources and \(\ell^1\) directions by deterministic domination. If a direction is not contained in a feasible two-sided cone neighborhood, (M13) remains the directional second derivative of the real integral extension and is still nonnegative at that base.

The first derivative, when needed, is

\[
DF_p(w)[z]=\frac1{c_p}\int_0^\infty
\{t\operatorname{Cov}_0(W_w,Z_z)-E_{tW_w}Z_z\}
t^{-p}\,dt.
\tag{M14}
\]

Homogeneity and (M13) give a useful quantitative consequence. At a nonzero positive source, Euler differentiation yields

\[
D^2F_p(w)[w,w]=p(p-1)F_p(w),\qquad
D^2F_p(w)[w,z]=(p-1)DF_p(w)[z].
\]

Taking the Schur complement of this radial direction in the positive semidefinite Hessian proves

\[
\boxed{
D^2F_p(w)[z,z]
\geq\frac{p-1}{p}\frac{(DF_p(w)[z])^2}{F_p(w)}.
}
\tag{M15}
\]

Equations (M13)--(M15) are an all-strength inequality among actual magnetic covariance deficits and magnetization deficits. No auxiliary signed-field probability law is substituted for the positive source background.

## 4. Positive-source gauge, stability, and a microscopic calibration

Set

\[
N_p(w)=F_p(w)^{1/p},\qquad w\geq0.
\tag{M16}
\]

Convexity and degree-\(p\) homogeneity of \(F_p\) make its unit sublevel set convex. Scaling the two sources to that sublevel set proves

\[
\boxed{N_p(f+g)\leq N_p(f)+N_p(g),\qquad f,g\geq0.}
\tag{M17}
\]

Equivalently, (M15) is precisely the differential positivity of \(D^2N_p\) wherever \(F_p>0\). Monotonicity (M4) and superadditivity (M5), integrated with the same positive Mellin weight, give

\[
f\leq g\ \Longrightarrow\ N_p(f)\leq N_p(g),
\qquad
F_p(f)+F_p(g)\leq F_p(f+g).
\tag{M18}
\]

For a single-site source, the zero-field spin is one symmetric sign, so

\[
F_p(a\delta_i)=\gamma_p a^p,
\qquad
\gamma_p=\left(\frac2\pi\right)^p(1-2^{-p})\zeta(p).
\tag{M19}
\]

The constant follows from the zeros \(\pi(k+1/2)\) of \(\cos\). Repeated application of (M17)--(M18) yields the sharp elementary calibrations

\[
\gamma_p\sum_iw_i^p\leq F_p(w)
\leq\gamma_p\left(\sum_iw_i\right)^p.
\tag{M20}
\]

The lower bound is an equality for independent spins; the upper endpoint is approached by complete alignment. These are finite-source calibrations. For normalized critical sources the microscopic lower bound can vanish with the mesh and is not a macroscopic non-Gaussian floor.

For positive sources \(f,g\), pointwise order and Minkowski give the useful source stability inequality

\[
\boxed{|N_p(f)-N_p(g)|\leq N_p(|f-g|).}
\tag{M21}
\]

The right side uses the nonnegative coefficient envelope, not a Lee--Yang claim for the signed source itself. The zero-root formula gives

\[
N_p(w)\leq\sqrt{V(w)/2}\quad(p>2),
\tag{M22}
\]

so the right side of (M21) is bounded by
\(\sqrt{\operatorname{Var}_0W_{|f-g|}/2}\). This pays source truncation or approximation in a genuine covariance seminorm, without tracking individual zeros and without a macroscopic higher-cumulant Hessian theorem.

If desired, \(z\mapsto N_p(|z|)\) is a norm on each finite real coefficient space, by (M18), (M17), and (M20). It is an envelope norm. It must not be identified with the spectral expression (M11) for an arbitrary signed source.

## 5. A positive smoothing budget retaining the original field law

In a translation-invariant zero-field state, \(F_p\) and \(N_p\) are invariant under integer translations of the source. For a probability mass function \(\pi\) on those translations,

\[
N_p(\pi*f)\leq N_p(f),\qquad
F_p(\pi*f)\leq F_p(f),\qquad f\geq0.
\tag{M23}
\]

This follows from (M17) and homogeneity; infinite probability mixtures follow by \(\ell^1\) continuity. The expression is the functional of the averaged deterministic source. There is no replacement of the spin law by a mixture of tilted laws.

An exact production formula is available. Let a bounded lattice jump generator act on sources as

\[
Lf=\sum_e a_e(T_ef-f),\qquad a_e\geq0,
\quad\sum_ea_e<\infty,
\qquad f_\tau=e^{\tau L}f_0\geq0.
\]

Write \(d_e=T_ef_\tau-f_\tau\) and
\(f_{\tau,e,s}=f_\tau+s d_e\), \(0\leq s\leq1\). Translation invariance and the exact integral Taylor formula imply

\[
-DF_p(f_\tau)[d_e]
=F_p(T_ef_\tau)-F_p(f_\tau)-DF_p(f_\tau)[d_e]
=\int_0^1(1-s)D^2F_p(f_{\tau,e,s})[d_e,d_e]\,ds.
\]

Insert (M13) to obtain

\[
\boxed{
\begin{aligned}
-\frac d{d\tau}F_p(f_\tau)
={}&\frac1{c_p}\sum_e a_e\int_0^1(1-s)\,ds
\int_0^\infty t^{1-p}\,dt\\
&\times\left\{
\operatorname{Var}_0W_{d_e}
-\operatorname{Var}_{tW_{f_{\tau,e,s}}}W_{d_e}
\right\}\geq0.
\end{aligned}
}
\tag{M24}
\]

Every interpolated background is nonnegative. Every direction \(d_e\) may have both signs. The covariance in the last line is that of the original law with the displayed actual source tilt. Thus (M24) retains precisely the source variation, signed direction, and output normalization that its statement needs.

Integrating over \(\tau\in[0,T]\) gives the finite endpoint budget

\[
F_p(f_0)-F_p(f_T)
=\int_0^T\left[-\frac d{d\tau}F_p(f_\tau)\right]d\tau.
\tag{M25}
\]

Nonnegativity permits Tonelli in the integrated formula, and the finite endpoint values pay its finiteness. The result extends the already known fourth-defect smoothing contraction to a continuum of complete-root functionals. It is an unnormalized source budget. Replacing \(f_\tau\) by \(f_\tau/\sqrt{V(f_\tau)}\) introduces an additional radial derivative, whose sign has not been eliminated.

## 6. Uniform endpoint control and the Gaussian limit

For a positive-source Lee--Yang law with finite variance, permit the general product

\[
M(z)=e^{b z^2}\prod_j(1+\lambda_jz^2),
\qquad b\geq0,\quad\sum_j\lambda_j<\infty.
\tag{M26}
\]

Then

\[
V=2b+2\sum_j\lambda_j,\quad
K=-\kappa_4=12\sum_j\lambda_j^2,
\quad
\tfrac12Vt^2-\log M(t)
=\sum_j\{\lambda_jt^2-\log(1+\lambda_jt^2)\}.
\tag{M27}
\]

The Gaussian factor cancels exactly. Therefore (M7) and (M11) remain valid, with \(F_p=0\) for a pure Gaussian law. Since
\(0\leq x-\log(1+x)\leq\min(x,x^2/2)\),

\[
0\leq R(t)\leq\min\left(\frac{Vt^2}{2},\frac{Kt^4}{24}\right).
\tag{M28}
\]

In particular the two omitted tails of a finite strength window are explicitly bounded:

\[
\frac1{c_p}\int_0^\varepsilon R(t)t^{-p-1}dt
\leq\frac{K\varepsilon^{4-p}}{24c_p(4-p)},
\quad
\frac1{c_p}\int_A^\infty R(t)t^{-p-1}dt
\leq\frac{VA^{2-p}}{2c_p(p-2)}.
\tag{M29}
\]

Thus a family with bounded variance has uniformly paid Mellin tails: \(0\leq K\leq2V^2\), using \(EX^4\geq V^2\) and the Lee--Yang fourth sign. If its moment generating functions and variances converge on each finite real strength window, dominated convergence in (M7) proves convergence of \(F_p\) for every \(2<p<4\), uniformly for \(p\) in compact subintervals. This is a conditional continuity statement. It does not supply the required convergence of the original scaling family.

Power-sum interpolation in (M27) gives

\[
\boxed{
\left(\frac K{12}\right)^{1/4}
\leq N_p
\leq
\left(\frac V2\right)^{(4-p)/(2p)}
\left(\frac K{12}\right)^{(p-2)/(2p)}.
}
\tag{M30}
\]

For the upper bound use Hölder in the form

\[
\sum_j\lambda_j^{p/2}
\leq
\left(\sum_j\lambda_j\right)^{2-p/2}
\left(\sum_j\lambda_j^2\right)^{p/2-1},
\]

The lower bound is the monotonicity of the sequence norms
\(\|\sqrt\lambda\|_p\geq\|\sqrt\lambda\|_4\). It follows that under bounded variance, \(N_p\to0\) is equivalent to \(K\to0\). The criterion detects the same Gaussianization as the fourth defect, while retaining a continuum of spectral information about the zero family.

At each fixed law, the endpoint limits are

\[
\lim_{p\downarrow2}N_p
=\left(\frac V2-b\right)^{1/2},\qquad
\lim_{p\uparrow4}N_p=\left(\frac K{12}\right)^{1/4}.
\tag{M31}
\]

For a bounded Ising source \(b=0\). A scaling limit can acquire \(b>0\); consequently the limits in mesh and \(p\downarrow2\) need not commute. Fixed-\(p\) Gaussianization cannot be combined with (M31) to conclude that a nonzero limiting Gaussian variance vanishes.

## 7. Poisson-source differential application

Retain the exact source from this unit's `symmetry-01.md`:

\[
w_a(q;x)=ca^{3-\Delta}
\left(\frac{2r}{r^2+|ax-z|^2}\right)^{3-\Delta},
\quad q=(z,r)\in\mathbb H^4,
\quad\lambda=\Delta(3-\Delta),
\]

with an arbitrary fixed \(1/2<\Delta<1\). At every fixed mesh it is a strictly positive \(\ell^1\) source with

\[
\Delta_H w_a=-\lambda w_a.
\tag{M32}
\]

All fixed parameter derivatives on a compact hyperbolic set have summable bounds. The first derivatives are pointwise bounded in absolute coefficient value by a constant times \(w_a\), so their short source segments remain in the positive cone. The source differentiations used above therefore apply. Set

\[
n_{p,a}(q)=N_p(w_a(q;\cdot)).
\]

Convexity and one-homogeneity of \(N_p\), together with the chain rule, give the actual finite-mesh inequality

\[
\boxed{(\Delta_H+\lambda)n_{p,a}\geq0.}
\tag{M33}
\]

More explicitly, in any orthonormal hyperbolic frame \(E_\alpha\),

\[
(\Delta_H+\lambda)n_{p,a}
=\sum_\alpha
D^2N_p(w_a)[E_\alpha w_a,E_\alpha w_a]\geq0.
\tag{M34}
\]

The covariant drift is already included in \(\Delta_H\); its action on the source is precisely (M32). Equations (M13)--(M15) express the right side by convergent integrals of the original positive-field covariance deficits and their radial subtraction. No center averaging or asymptotic alias error is required for this source-functional inequality.

The fourth-root endpoint of this mechanism is already covered by prior fourth-defect convexity and is not counted again. The open fractional range supplies the new family. A limit passage for (M33) requires the corresponding source and moment convergence; a distributional subsolution inequality passes under local convergence of the functions when that convergence is established. The inequality itself neither selects \(\Delta\) nor forces a positive limit for \(n_{p,a}\).

## 8. Retained unsuccessful route and next obligation

The first route attempted in this batch was complete monotonicity of

\[
x\longmapsto\operatorname{Cov}_{\sqrt{x}W_w}(\sigma),\qquad x>0,
\]

in matrix order. It would imply every alternating even signed cumulant Hessian at zero, but neither a proof nor an actual finite Ising counterexample was obtained. A bounded exploratory scan through derivative order eight on finite graphs of up to eight vertices found no genuine negative direction. Apparent tiny negative directions arose near exact null spaces and were not retained as counterexamples. A targeted exact-arithmetic moment-series calculation for a symmetric four-spin star, with three equal leaf source coefficients and a signed center/leaf-sum direction, likewise supplied no counterexample through the finite orders examined. These absences are not mathematical evidence for complete monotonicity.

Real-field monotonicity alone cannot justify that conjecture. Nor can positivity of (M13), which averages over all positive strengths, be differentiated or Mellin-inverted into an unproved pointwise or high-order tensor sign. The four-site exterior parity obstruction therefore remains.

The new usable object is the actual covariance-deficit integral (M13), with all source directions and both strength endpoints paid. To turn it into the original scaling conclusion, a future argument must control its **variance-normalized** physical-scale drift or prove a nonzero macroscopic value. The smoothing production (M24) does not remove its normalization term, and the microscopic lower bound (M20) does not pay a critical non-Gaussian floor.

## Source record

The complete local root `AGENTS.md` and unit `ENTRY.md` were reread at the beginning of this continuation. No root instruction, input cache, or other unit was edited. Only this new manuscript was written.

* [Phase 1 fourth-cumulant matrix and field comparison](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), read in full: the paid absolute-field Loewner theorem, pinning equivalence, fourth projection bound, and fourth-root Minkowski. The complete theorem predates this session; its earlier omission from the local intake is a provenance correction.
* [Phase 1 pressure Mellin flow](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pressure-mellin-flow-batch-06.md), read in full: paired factorization for bounded summable sources, existing \(1<p<2\) pressure construction, and its physical normalization limitation.
* [Phase 1 magnetic root measure](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/magnetic-root-measure-batch-07.md), Sections 1--2 inspected: same root convention, variance/fourth-defect moments, and earlier bounded-source lower bounds. Its fixed-source bounds are not newly claimed here.
* [Own normalization-02.md](normalization-02.md): exact residual representations useful for the same paid comparison; the core field-comparison theorem is credited to the frozen Phase 1 source above.
* [Own symmetry-01.md](symmetry-01.md): exact positive Poisson source and its hyperbolic eigen equation used in (M32).

The new Mellin/gauge derivation is analytic. The finite exploratory programs are not proof certificates and are not additional model assumptions. No independent review is claimed.
