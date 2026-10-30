# Local Phi4_3: what is available, and what the hard-spin bridge must add

**Fourteenth-batch continuation.** [IHS](infrared-hardening-selection.md) gives a fixed-\(g\) smeared-tightness gate \(\Delta\le3/4\), pays quantitative entire-source and moment conversion from a law-only infrared certificate, and identifies when sparse favorable hardnesses cover all observation scales. The homogeneous infrared construction and convergent positive amplitude remain unproved; within-model projection or isolated favorable windows do not supply those premises.

Date: 2026-10-28 (America/Los_Angeles).

Status: source-backed exploration memorandum. The algebraic matching result and the probability example below have complete derivations. Published results are imported with their stated scope; this note is not an independent review of their proofs. No critical Ising scaling-limit theorem is claimed.

**Fifth-batch continuation.** The exact hardening comparison is now available on \(a^2g(a)\to\infty\), including the complete source functions in [nonlinear-hardening-transfer.md](nonlinear-hardening-transfer.md). [infrared-overlap-criterion.md](infrared-overlap-criterion.md) gives a conditional all-mesh bridge from a uniform soft infrared onset \(L_{\rm IR}(g)=o(\sqrt g)\), a polynomial sufficient window \(\omega>2\kappa\), and the invariant cutoff parameter \(\lambda a=4g/\beta_c(g)^2\). The needed homogeneous infrared input remains unproved; the older scope discussion below is retained.

## 1. Findings that change the next research step

Three questions must be separated:

1. Does a local continuum Phi4_3 field exist after removing the ultraviolet cutoff?
2. Is there a critical mass at which such a theory has zero physical mass?
3. Does its long-distance, anomalously normalized field converge to a non-Gaussian scale-invariant law, and does the specified nearest-neighbor Ising field converge to that same law?

The inspected literature supplies substantial inputs to the first two questions. In particular, **existence of a massless local continuum theory is not itself the missing theorem**: McBryan–Rosen already established a critical mass point with vanishing physical mass in their continuum construction. The missing input for this unit is the third question, together with uniform control as the lattice one-site law hardens.

The exact change of variables in Section 3 makes this gap quantitative. For the normalization used there, a lattice quartic coupling `g` at physical mesh `epsilon` corresponds to continuum quartic coupling

\[
\lambda_{\mathrm{eff}}=\frac{4g}{\beta^2\epsilon}.
\]

Thus `epsilon -> 0` and `g -> infinity`, with beta in a fixed positive bounded interval, necessarily require a strong-coupling continuum regime. An existence theorem separately valid for every fixed positive lambda does not supply estimates on this moving regime. The needed anomalous field multiplier also diverges relative to canonical normalization when the target exponent exceeds one half.

## 2. Primary-source ledger

The following are the theorem inputs actually inspected. The source numbers are local to this note.

| Source | Available statement and useful scope | Remaining issue for this unit |
| --- | --- | --- |
| [S1], Gubinelli–Hofmanová, Theorem 1.1 and Section 5.4 | For fixed `lambda > 0` and `m^2 in R`, ultraviolet/volume approximants are tight in tempered distributions. Every accumulation point is translation invariant, reflection positive, non-Gaussian, with stretched exponential integrability. The non-Gaussianity proof uses high-frequency Littlewood–Paley observables. | The theorem does not provide the long-distance fixed point, uniqueness of the limiting law, or estimates uniform along the coupling trajectory in Section 3. Rotation invariance and clustering are not established by this paper's construction. |
| [S2], McBryan–Rosen, Section I | In their continuum construction with fixed Wick-ordering mass, the physical mass tends continuously to zero as the bare mass parameter decreases to a critical value. In dimension three the endpoint lies in the single-phase region and has zero physical mass; a one-sided bound is `m(sigma) <= C sqrt(sigma-sigma_c)`. | This does not identify a scale-invariant long-distance law, anomalous spin normalization, or a hard-spin universality map. Identifying this construction with a particular [S1] accumulation point would itself require an argument. |
| [S3], Brydges–Mitter–Scoppola | Constructs a non-Gaussian RG fixed point and its stable manifold for sufficiently small positive epsilon in a modified-propagator model. Its covariance is proportional to `(-Delta)^(-(3+epsilon)/4)`. | The ordinary local covariance is the endpoint `epsilon = 1`; the stated small-epsilon theorem does not cover it. |
| [S4], Abdesselam | Constructs a complete massless RG trajectory from the Gaussian fixed point to the fixed point of the modified-propagator theory. | This is a model for controlling a crossover, not a theorem for the ordinary nearest-neighbor three-dimensional model. |
| [S5], Gunaratnam–Panagiotis–Panis–Severo, Theorems 1.2 and 1.3 | For each fixed `g > 0`, `a in R`, the nearest-neighbor lattice quartic model on Z3 has zero spontaneous magnetization and a unique tempered Gibbs state at its critical inverse temperature, in the paper's Gibbs-state class. | Fixed-parameter uniqueness removes a state-selection ambiguity. It gives no rate uniform in the hardening path `a = -2g`, and no scaling law. |
| [S6], Duminil-Copin–Panis, Theorems 1.2, 1.3, 1.5, 1.8; Proposition 3.2 | The reflected-current inequality and its two-point consequences extend to the Griffiths–Simon class, including all quartic one-site laws. In dimension three, existence of the usual pointwise exponent implies `eta <= 1/2`; the critical bubble diverges. | Exponent existence, a nonzero normalized fourth cumulant, and common scaling limits are not consequences of these statements. The applicability of an estimate to every `g` must not be confused with a uniform estimate for every required source response. |
| [S7], Panis | Proves Gaussianity of scaling limits under reflection positivity and effective dimension at least four, including certain long-range models in spatial dimensions at most three. | The effective-dimension condition does not give Gaussianity of the nearest-neighbor Z3 model. |
| [S8], Barashkov–Gunaratnam, version 2 | Establishes a Markov property and boundary-law structure for Phi4_3 on three-dimensional tori/cylinders; constructs the cylinder Hamiltonian and proves spectral properties. | A useful candidate for future gluing estimates, but no uniform critical large-cylinder gap or hardening comparison is supplied by the stated result. |
| [S9], Chandra–Gunaratnam–Weber | Proves surface-order magnetization large deviations in a low-temperature continuum Phi4_3 regime using contour estimates compatible with ultraviolet renormalization. | Low-temperature phase separation does not identify the critical scale-invariant limit. |

One further precise input from [S6, Proposition 3.7 and Remark 3.8] is useful for the critical-parameter problem. If Ising-type Griffiths–Simon measures `rho_k` converge weakly to a fixed Griffiths–Simon law `rho`, then

\[
\liminf_k\beta_c(\rho_k)\ge\beta_c(\rho),
\qquad
\langle\tau_x\tau_y\rangle_{\rho_k,\beta}
\longrightarrow
\langle\tau_x\tau_y\rangle_{\rho,\beta}
\quad (\beta<\beta_c(\rho),\;x,y\text{ fixed}).
\]

The approximants in this proposition are of Ising type. Directly replacing them by the continuous laws `rho_{g,-2g}` requires a separate approximation or finite-scale argument. Its subcritical, fixed-point quantifiers also do not provide a moving critical-scale comparison.

The separate [subcritical-stability.md](subcritical-stability.md) now provides
the finite-set argument directly for this family. Combined with the Wells
bound in [critical-temperature.md](critical-temperature.md), it proves
critical-parameter convergence. The growing-scale comparison remains
distinct from that unscaled result.

The search cutoff for this memorandum is 2026-10-28. No theorem closing the specified local critical infrared limit and hard-spin transfer was identified among these inspected primary sources. The scope statements above, rather than search absence, are the basis for the present research decisions.

## 3. Exact bare-parameter matching

### Proposition 3.1: lattice/continuum coupling identity

Consider a finite periodic cubic lattice, with every unoriented edge counted once, and density proportional to `exp(-H(s))`, where

\[
H(s)=-\beta\sum_{\langle xy\rangle}s_xs_y
      +g\sum_x s_x^4+a\sum_xs_x^2,
\qquad \beta>0.
\]

For an arbitrary finite graph, the elementary identity is

\[
-\beta\sum_{\langle xy\rangle}s_xs_y
=\frac\beta2\sum_{\langle xy\rangle}(s_x-s_y)^2
 -\frac\beta2\sum_x d_xs_x^2,
\tag{3.1}
\]

where `d_x` is the degree in that graph. On the periodic cubic lattice `d_x=6`, so

\[
H(s)=\frac\beta2\sum_{\langle xy\rangle}(s_x-s_y)^2
     +\sum_x\{g s_x^4+(a-3\beta)s_x^2\}.
\tag{3.2}
\]

Assign physical mesh `epsilon > 0` and set

\[
\varphi(\epsilon x)=\sqrt{\frac\beta\epsilon}\,s_x.
\tag{3.3}
\]

Then (3.2) is exactly the standard bare discretized continuum energy

\[
\epsilon^3\sum_x\left[
 \frac12\sum_{i=1}^3
 \left(\frac{\varphi(\epsilon x+\epsilon e_i)-\varphi(\epsilon x)}\epsilon\right)^2
 +\frac\lambda4\varphi(\epsilon x)^4
 +\frac{m_0^2}{2}\varphi(\epsilon x)^2\right]
\tag{3.4}
\]

if and only if

\[
\boxed{
\lambda=\frac{4g}{\beta^2\epsilon},
\qquad
m_0^2=\frac{2(a-3\beta)}{\beta\epsilon^2}.
}
\tag{3.5}
\]

**Proof.** Expanding each edge square gives (3.1). In (3.4), substitution of (3.3) gives gradient coefficient `beta/2`, quartic coefficient `lambda beta^2 epsilon/4`, and quadratic coefficient `beta epsilon^2 m_0^2/2`. Comparing with (3.2) proves (3.5). The linear change of variables has constant Jacobian, absorbed into the partition function. No limiting argument is involved. For free boxes the same calculation holds with the site-dependent boundary term `a-beta d_x/2`; no boundary condition is changed by this identity. QED.

For the unit's chosen hardening potential, constants aside,

\[
g(s^2-1)^2=g s^4-2g s^2+g,
\]

so `a=-2g` and

\[
m_0^2=-\frac{4g}{\beta\epsilon^2}-\frac6{\epsilon^2}.
\tag{3.6}
\]

This is a **bare mass identity**, not a formula for the renormalized critical mass. Matching a renormalized mass convention requires the corresponding counterterms and a critical tuning theorem; those have not been derived here.

### Corollary 3.2: the fixed-coupling ultraviolet theorem has no immediate hardening window

Suppose `b <= beta(epsilon) <= B` with fixed `0 < b <= B < infinity`. If `epsilon -> 0` and `g(epsilon) -> infinity`, then

\[
\lambda_{\mathrm{eff}}(\epsilon)
\ge \frac{4g(\epsilon)}{B^2\epsilon}\longrightarrow\infty.
\tag{3.7}
\]

Conversely, fixed positive continuum lambda and bounded beta imply

\[
g(\epsilon)=\frac\lambda4\beta(\epsilon)^2\epsilon\longrightarrow0.
\tag{3.8}
\]

Consequently these two constructions occupy different microscopic parameter trajectories. Equation (3.7) is not a no-go theorem for universality: it says exactly which uniformity is needed before a fixed-lambda existence result can enter the proposed diagonal hardening limit.

The same distinction appears under a continuum change of length scale. At a finite cutoff, put `psi_R(x)=R^(1/2) varphi(Rx)`. Direct change of variables in the continuum energy preserves the kinetic coefficient and transforms

\[
\lambda\mapsto R\lambda,
\qquad m_0^2\mapsto R^2m_0^2.
\tag{3.9}
\]

Renormalized mass conventions may add scheme-dependent corrections, but the quartic scaling in this bare identity remains. Long-distance scaling asks for a diverging effective coupling even when the starting continuum coupling is fixed.

### Corollary 3.3: the anomalous multiplier is a second independent requirement

The canonically normalized smeared lattice field associated with (3.3) is

\[
\Psi_{\epsilon,g}(f)
=\epsilon^3\sum_x\varphi(\epsilon x)f(\epsilon x)
=\sqrt\beta\,\epsilon^{5/2}\sum_xs_xf(\epsilon x).
\]

The target normalization at an exponent `Delta` satisfies the exact identity

\[
c_g\epsilon^{3-\Delta}\sum_xs_xf(\epsilon x)
=\frac{c_g}{\sqrt\beta}\,
 \epsilon^{1/2-\Delta}\Psi_{\epsilon,g}(f).
\tag{3.10}
\]

For `Delta > 1/2` and a finite nonzero limiting `c_g`, this multiplier diverges as the mesh vanishes. Therefore tightness of the canonical fixed-coupling ultraviolet field is not, by itself, tightness or nondegeneracy in the target normalization. A proof must identify the anomalous factor and control its accumulated amplitude error, including the limit `c_g -> c_infinity in (0,infinity)`.

## 4. Fixed-law non-Gaussianity need not survive an infrared limit

The following exact example isolates a logical failure that a bridge proof must avoid. It is not an Ising or Phi4_3 model and is not a counterexample to the problem statement.

### Proposition 4.1: a non-Gaussian marginal can become Gaussian at large scales

Let `N` be a unit-intensity homogeneous Poisson process in R3, and assign to each point `p` an independent symmetric sign `eta_p`. Define the random distribution

\[
\Xi=\sum_{p\in N}\eta_p\delta_p.
\]

For every real Schwartz function `f`, the series `Xi(f)` converges absolutely almost surely: its expected absolute sum is at most `integral |f|`. More generally, a polynomially weighted total variation is finite almost surely for any integrable polynomial weight, so `Xi` is tempered. Its logarithmic moment generating functional is

\[
\log\mathbb E e^{t\Xi(f)}
=\int_{\mathbb R^3}\{\cosh(tf(x))-1\}\,dx.
\tag{4.1}
\]

It has mean zero, variance `integral f^2`, and fourth cumulant `integral f^4`. Thus every nonzero real `f` has a non-Gaussian marginal. Nevertheless, for

\[
\Xi_R(f)=R^{-3/2}\Xi(f(\cdot/R)),
\]

one obtains

\[
\log\mathbb E e^{t\Xi_R(f)}
=R^3\int\{\cosh(tR^{-3/2}f(y))-1\}\,dy
\longrightarrow \frac{t^2}{2}\int f(y)^2\,dy.
\tag{4.2}
\]

The limit is Gaussian white noise. Every mixed moment of each fixed finite collection of smeared fields also converges.

**Proof of the convergence claims.** Taylor's formula gives

\[
\left|\log\mathbb E e^{t\Xi_R(f)}
-\frac{t^2}{2}\|f\|_2^2\right|
\le \frac{|t|^4}{24R^3}
 e^{|t|R^{-3/2}\|f\|_\infty}\|f\|_4^4.
\tag{4.3}
\]

Replacing `tf` by any fixed finite linear combination of test functions proves joint moment generating function convergence locally uniformly in all its source variables. Alternatively, the joint cumulants are explicit: odd cumulants vanish, the second cumulant is `integral f_1 f_2`, and the cumulant of even order `2k >= 4` is

\[
\kappa_{2k}(\Xi_R(f_1),\ldots,\Xi_R(f_{2k}))
=R^{-3(k-1)}\int\prod_{j=1}^{2k}f_j(y)\,dy.
\tag{4.4}
\]

The moment–cumulant formula now proves all fixed mixed-moment limits. Characteristic functionals converge to the white-noise characteristic functional and are uniformly continuous at zero, since the variance is exactly `||f||_2^2`; the usual nuclear-space continuity theorem gives convergence in law in tempered distributions. QED.

For this example the magnitude of the normalized fourth cumulant is

\[
\frac{\kappa_4(\Xi_R(f))}{\operatorname{Var}(\Xi_R(f))^2}
=R^{-3}\frac{\int f^4}{(\int f^2)^2}\longrightarrow0.
\tag{4.5}
\]

The underlying field is Euclidean invariant, and disjoint compact regions are independent. Reflection positivity for observables supported strictly in one half-space follows directly from independence of the two reflected halves: the reflection quadratic form is the squared modulus of an expectation. These structural facts still do not prevent (4.5).

The example has contact-supported correlations and does not have the target two-point kernel. Its role is solely to show why a non-Gaussian ultraviolet construction or a finite-scale non-Gaussian observation cannot replace a quantitative infrared witness.

## 5. A useful acceptance test for the next bridge theorem

After finite-graph hardening has been controlled, the next substantive theorem should address a fixed physical bump at increasing microscopic scale. Write

\[
M_{R,g}=\sum_x f(x/R)\phi_x,
\qquad
Q_{R,g}=
-\frac{\kappa_4(M_{R,g})}{\operatorname{Var}(M_{R,g})^2}.
\]

An admissible result must specify the critical parameter and boundary/volume prescription, and then establish a lower bound such as

\[
\liminf_{R\to\infty}\inf_{g\ge g_0}Q_{R,g}>0,
\tag{5.1}
\]

or a weaker bound along a rigorously justified common hardening/infrared window. Equation (5.1) is an **unproved research target**, not a consequence of the source ledger. If only a common window is available, its lower and upper restrictions on `g(R)` must be stated together.

For a transfer of the fourth-cumulant witness alone, relative errors are the natural currency. If two centered observables `X,Y` satisfy

\[
r=\frac{|\mathbb E X^2-\mathbb E Y^2|}{\mathbb E Y^2}<1,
\qquad
s=\frac{|\mathbb E X^4-\mathbb E Y^4|}{(\mathbb E Y^2)^2},
\]

then elementary division gives

\[
3-\frac{\mathbb E X^4}{(\mathbb E X^2)^2}
\ge
3-\frac{\mathbb E Y^4/(\mathbb E Y^2)^2+s}{(1-r)^2}.
\tag{5.2}
\]

Hence a positive gap for `Y` survives whenever `r,s -> 0`. The relative formulation matters: absolute finite-volume moment errors may be small at fixed size and still overwhelm the critical variance or its square in a growing-scale limit.

Even a successful result of this form would establish only survival of an interaction witness. The complete task would still require full-grid convergence with a fixed pure-power normalization, all mixed moments, the remaining OS properties, separated-point regularity, and Möbius covariance. The algebra here gives no shortcut from a quartic witness to those conclusions.

## Sources

- **[S1]** M. Gubinelli and M. Hofmanová, *A PDE construction of the Euclidean Phi4_3 quantum field theory*, Communications in Mathematical Physics 384 (2021), 1–75. Inspected arXiv version 4, Theorem 1.1 and Section 5.4: <https://arxiv.org/abs/1810.01700v4>, full text <https://arxiv.org/pdf/1810.01700v4>, DOI <https://doi.org/10.1007/s00220-021-04022-0>.
- **[S2]** O. A. McBryan and J. Rosen, *Existence of the critical point in phi4 field theory*, Communications in Mathematical Physics 51 (1976), 97–105. Section I, especially (1.3) and the discussion following (1.4): <https://doi.org/10.1007/BF01609341>; author-hosted full text <https://www.math.csi.cuny.edu/~rosen/5-critical-point.pdf>.
- **[S3]** D. C. Brydges, P. K. Mitter, and B. Scoppola, *Critical (Phi4)_{3,epsilon}*, Communications in Mathematical Physics 240 (2003), 281–327. Model definition (1.1), (1.6), and stated small-epsilon regime: <https://arxiv.org/abs/hep-th/0206040v2>, <https://arxiv.org/pdf/hep-th/0206040v2>, DOI <https://doi.org/10.1007/s00220-003-0895-4>.
- **[S4]** A. Abdesselam, *A Complete Renormalization Group Trajectory Between Two Fixed Points*, Communications in Mathematical Physics 276 (2007), 727–772: <https://arxiv.org/abs/math-ph/0610018v2>, <https://arxiv.org/pdf/math-ph/0610018v2>, DOI <https://doi.org/10.1007/s00220-007-0352-x>.
- **[S5]** T. S. Gunaratnam, C. Panagiotis, R. Panis, and F. Severo, *Random tangled currents for phi4: translation invariant Gibbs measures and continuity of the phase transition*, version 2 (March 2025), Theorems 1.2 and 1.3: <https://arxiv.org/abs/2211.00319v2>, <https://arxiv.org/pdf/2211.00319v2>, journal DOI <https://doi.org/10.4171/JEMS/1647>.
- **[S6]** H. Duminil-Copin and R. Panis, *New lower bounds for the (near) critical Ising and phi4 models' two-point functions*, version 2 (January 2025): <https://arxiv.org/abs/2404.05700v2>, <https://arxiv.org/pdf/2404.05700v2>. Its Proposition 3.2 records quartic membership in the Griffiths–Simon class; Proposition 3.7 and Remark 3.8 state the approximation input and its three-dimensional extension.
- **[S7]** R. Panis, *Triviality of the scaling limits of critical Ising and phi4 models with effective dimension at least four*, version 2 (April 2025): <https://arxiv.org/abs/2309.05797v2>, <https://arxiv.org/pdf/2309.05797v2>.
- **[S8]** N. Barashkov and T. S. Gunaratnam, *The Markov property for phi4_3 on the cylinder*, version 2 (December 2025): <https://arxiv.org/abs/2506.21466v2>. The version history notes a correction to the eigenvector-tightness argument and the integrability conclusion in the last part of Theorem 1.5.
- **[S9]** A. Chandra, T. S. Gunaratnam, and H. Weber, *Phase transitions for phi4_3*, Communications in Mathematical Physics 392 (2022), 691–782: <https://arxiv.org/abs/2006.15933>, DOI <https://doi.org/10.1007/s00220-022-04353-6>.
