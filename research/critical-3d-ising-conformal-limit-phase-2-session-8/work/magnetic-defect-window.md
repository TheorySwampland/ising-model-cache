# A full-law window from single-spin conditional defects

Date: 2026-10-28 (America/Los_Angeles). Fifth exploration batch.
Research snapshot: `main@1f531937af2adc23b6327716f3c21a77b242da7f`.
The complete unit ENTRY and root guide were reread. These are author
derivations, not an independent proof audit or a literature-priority claim.

## 1. Result and use

This note gives a uniform neighborhood of the **actual critical law** in
which every admitted microscopic law has a close macroscopic field. The
condition is an all-record error in the single-spin conditional log-odds.
The perturbed law need not be ferromagnetic, translation invariant, or
unique. In particular the result applies simultaneously to every Gibbs
phase of a complete small multispin perturbation.

Write \(\mu_0\) for the prescribed nearest-neighbor critical Ising law,
\(\mu_h\) for its law in a homogeneous dimensionless field h, and
\(M(h)=\mu_h(\sigma_0)\), \(h\ge0\). At criticality
\(M(0)=0\) and \(M(h)\downarrow0\) as \(h\downarrow0\).
For a common field normalization c_a define
\[
 \Phi_a^\nu=c_a\sum_x\sigma_x\delta_{ax},\qquad
 \omega_a=c_a a^{-3}M(\epsilon_a).
 \tag{MD1}
\]
If the conditional half-log-odds of \(\nu_a\) differ by at most
\(\epsilon_a\) from \(\beta_c\sum_{y\sim x}\sigma_y\), uniformly
in x and the record, then
\[
 \boxed{
 W_1(\mathcal L(\Phi_a^{\nu_a}),\mathcal L(\Phi_a^{\mu_0});
             \mathcal H_4^*)\le C\omega_a .
 }
 \tag{MD2}
\]
Here \(\mathcal H_4=\{f:\langle z\rangle^4f\in H^2\}\), the same
source space as NF, QF, and TE. The bound comes from a coupling of the
entire configurations selected before any test function. It requires no
likelihood-ratio or entropy-density hypothesis.

At pressure normalization \(c_a=b_a=P^{-1}(a^3)\),
\[
 \omega_a\asymp\frac{M(\epsilon_a)}{M(b_a)}.
 \tag{MD3}
\]
Thus a negligible magnetic response to the conditional defect gives
uniform full-field comparison, all mixed moments, and two-way source
experiments. The condition \(\omega_a\to0\) is also **necessary for
uniform \(W_1\) comparison over this entire defect class**, because the
class contains the actual law \(\mu_{\epsilon_a}\). Necessity is not
asserted for the smaller class of even, critically retuned interactions.

This is a quantitative statement in the original magnetic response M.
It neither supplies a power law for M nor permits replacing MD3 by the
unsupported condition \(\epsilon_a/b_a\to0\). It does not improve QF's
special, substantially more informative hardening window.

## 2. Inputs and admissible laws

The two published inputs are used only for the reference pair model:

- [Aizenman--Duminil-Copin--Sidoravicius][ADCS], its main continuity
  theorem and nearest-neighbor reflection-positive application, give
  vanishing critical spontaneous magnetization. Appendix B records the
  passage from vanishing magnetization to equality of Gibbs states.
- [Ding--Song--Sun][DSS], Theorem 1.1 and Corollary 1.3, compare boundary
  influence and individual truncated correlations at arbitrary fields
  with their zero-field values on the same ferromagnetic graph.

No DSS statement is applied to a multispin perturbed law. The stochastic
comparison needed below is proved by a finite heatbath coupling.

At \(\beta_c\), the DSS boundary comparison and zero-field uniqueness
also give uniqueness of the reference pair model at every deterministic
finite real field profile. Indeed its plus/minus boundary influence at
each fixed site is bounded by the zero-field influence, which tends to
zero. All Gibbs states lie between the plus and minus states. In
particular \(\mu_h\) is well defined. Weak compactness as \(h\downarrow0\)
and zero-field uniqueness give \(M(h)\downarrow0\).

An admitted law \(\nu\) has strictly positive finite-volume conditionals
and a single-site conditional version satisfying
\[
 \ell_x^\nu(\eta)
 :=\frac12\log\frac{\nu(\sigma_x=+1\mid\sigma_{x^c}=\eta)}
                        {\nu(\sigma_x=-1\mid\sigma_{x^c}=\eta)},
 \qquad
 \left|\ell_x^\nu(\eta)-\beta_c\sum_{y\sim x}\eta_y\right|
       \le\epsilon .
 \tag{MD4}
\]
For Gibbs laws of the complete interactions considered here, the
specification supplies this version for every record. More generally,
an almost-sure version suffices if the finite-volume conditional laws
inherit MD4; no values on impossible histories are needed in the proof.

For a complete interaction with log-weight convention
\(\beta_c\sum_{\langle xy\rangle}\sigma_x\sigma_y+\sum_S\Phi_S\),
it is sufficient that
\[
 \sup_x\sum_{S\ni x}\|\Phi_S\|_\infty\le\epsilon.
 \tag{MD5}
\]
Flipping \(\sigma_x\) changes each summand by at most twice its
supremum norm. All coefficients and all supports in MD5 are retained.
Either complete exponential interaction norm used in RA/RT implies MD5.
There is no finite-range truncation in this implication. A temperature
error \(\delta\beta\) contributes at most \(6|\delta\beta|\).

## 3. One coupling with a magnetic disagreement budget

For a finite box, condition \(\nu\) on an arbitrary exterior record.
Run four random-scan single-spin heatbath chains with common update sites
and uniforms: the perturbed conditional law; the zero-field reference
with free boundary; the reference at field +epsilon and plus boundary;
and the reference at field -epsilon and minus boundary. Start the first
two configurations between the lower and upper configurations.

Whenever this ordering holds, monotonicity of the reference neighbor
sum and MD4 imply that both middle update probabilities lie between
the two extreme update probabilities. The middle chains need not be
ordered relative to each other. The four-way sandwich is preserved.
Taking a stationary coupling gives the correct finite marginals because
each individual finite chain has its specified positive invariant law.
Average the perturbed marginal over its actual exterior record. Exhaust
the lattice and take a weak limit of the coupling. Reference uniqueness
identifies the three reference marginals, while the perturbed marginal
stays exactly \(\nu\). Thus there is a coupling with
\[
 \sigma^-\le\tau\le\sigma^+,\qquad
 \sigma^-\le\sigma^0\le\sigma^+,\qquad
 \tau\sim\nu,\quad\sigma^0\sim\mu_0,\quad
 \sigma^\pm\sim\mu_{\pm\epsilon}.
 \tag{MD6}
\]
The notation means that each of \(\tau,\sigma^0\) lies between the
same two extremes. It does not order \(\tau\) and \(\sigma^0\).
Consequently
\[
 E|\tau_x-\sigma_x^0|
 \le E(\sigma_x^+-\sigma_x^-)=2M(\epsilon)
 \quad\text{for every }x.
 \tag{MD7}
\]
This argument is uniform over all Gibbs phase choices and all
nonstationary perturbations obeying MD4. It does not infer uniqueness
of the perturbed specification.

Let \(v_x=c_a\delta_{ax}\in\mathcal H_4^*\) and
\(u_x=\|v_x\|\). Weighted Sobolev evaluation gives
\[
 u_x\le Cc_a\langle ax\rangle^{-4},\qquad
 A_a:=\sum_xu_x\le Cc_a a^{-3}.
 \tag{MD8}
\]
Both field series converge absolutely in this Hilbert space at every
fixed a. Applying the triangle inequality and MD7,
\[
 E\|\Phi_a^\nu-\Phi_a^{\mu_0}\|\le2A_aM(\epsilon)
       \le C\omega_a,
 \tag{MD9}
\]
which proves MD2. This is a whole-field coupling, not a selection of
separate scalar couplings after seeing the source.

## 4. Uniform exponential envelopes for the entire defect class

The coupling alone does not transfer exponential moments: its
deterministic norm bound grows as \(c_a a^{-3}\). The following separate
argument pays this issue.

Put \(G(x,y)=\mu_0(\sigma_x\sigma_y)\) and
\(V(h)=\sum_{x,y}|h_x|G(x,y)|h_y|\). For finite real h,
stochastic domination from MD6, followed by Cauchy--Schwarz, gives
\[
 \begin{split}
 \nu(e^{t\sigma(h)})
 &\le\big[\mu_\epsilon(e^{2t\sigma(h_+)})
            \mu_{-\epsilon}(e^{-2t\sigma(h_-)})\big]^{1/2}\\
 &\le\exp\{|t|M(\epsilon)\|h\|_1+t^2V(h)\}.
 \end{split}
 \tag{MD10}
\]
For the first line take t nonnegative; exchange the positive and
negative parts for negative t. The second line follows by integrating
the reference pair-model source Hessian: its individual covariances
are nonnegative and bounded by G by DSS. In particular no Loewner
comparison of signed covariance matrices is asserted. Sources on the
infinite lattice follow by absolute summability.

Here is a dimension-free Hilbert implementation. For a real orthonormal
basis \((e_j)\) of the source Hilbert space set
\(h_x^j=\langle v_x,e_j\rangle\),
\(a_j=\sum_x|h_x^j|\), and
\(V_j=\sum_{x,y}|h_x^j|G(x,y)|h_y^j|\).
MD10 and a scalar Chernoff bound imply, for \(p\ge2\),
\[
 \|\Phi_a^\nu(e_j)\|_p
       \le M(\epsilon)a_j+C\sqrt p\sqrt{V_j}.
\]
Minkowski for the square norm and Cauchy--Schwarz for the coefficient
vectors use
\[
 \sum_ja_j^2\le A_a^2,\qquad
 \sum_jV_j\le\sum_{x,y}u_xG(x,y)u_y=:V(u).
 \tag{MD11}
\]
The original-law envelope in QF, or NF11--NF13 at pressure
normalization, gives
\(V(u)\le C d_a^2\), where
\(d_a=c_a\sqrt{v_a}\) and \(v_a\) is the fixed positive-reference
variance in QF1. Therefore
\[
 \boxed{
 \|\Phi_a^\nu\|_{L^p(\mathcal H_4^*)}
       \le C\sqrt p\,(d_a+\omega_a),\qquad p\ge2.
 }
 \tag{MD12}
\]
Finite projections and Fatou justify the infinite Hilbert norm. If
\(d_a+\omega_a\le B\), the standard exponential-series sum of MD12
yields
\[
 \sup_{a,\nu}\nu\exp\{c_B\|\Phi_a^\nu\|^2\}\le C_B.
 \tag{MD13}
\]
This envelope is proved for every admitted law, including nonsymmetric
ones, rather than borrowed from the original law.

## 5. Mixed moments and complete bounded source experiments

Suppose \(d_a\le B\) and \(0<\omega_a\le1/2\). Under the coupling
above put \(D=\|\Phi_a^\nu-\Phi_a^{\mu_0}\|\) and
\(S=\|\Phi_a^\nu\|+\|\Phi_a^{\mu_0}\|\). Then
\(D\le S\), \(ED\le C\omega_a\), and S has a uniform quadratic
exponential tail by MD13. Splitting at
\(S=R=C_B\sqrt{\log(e/\omega_a)}\), with a sufficiently large
constant, gives
\[
 \begin{aligned}
 \|D\|_p&\le C_{p,B}\omega_a^{1/p}
            [\log(e/\omega_a)]^{(p-1)/(2p)},\qquad 1\le p<\infty,\\
 E(DS^{m-1})&\le C_{m,B}\omega_a
            [\log(e/\omega_a)]^{(m-1)/2},\qquad m\ge1,\\
 E(DS^k e^{rS})&\le C_{r,k,B}\omega_a
            \exp\{C_{r,k,B}\sqrt{\log(e/\omega_a)}\},\qquad k\ge0.
 \end{aligned}
 \tag{MD14}
\]
For example the first expectation on the tail is bounded by a
Gaussian-tail integral. The interior is at most
\(R^{p-1}ED\). The last line absorbs the fixed power of R into the
displayed subexponential factor; the tail is made smaller by the
choice of the constant in R.

Product telescoping immediately yields
\[
 \left|E_\nu\prod_{j=1}^m\Phi_a(f_j)
              -E_{\mu_0}\prod_{j=1}^m\Phi_a(f_j)\right|
 \le C_{m,B}\omega_a[\log(e/\omega_a)]^{(m-1)/2}
                      \prod_j\|f_j\|_{\mathcal H_4}.
 \tag{MD15}
\]
If \(\omega_a\to0\), original-law tightness and MD9 transfer
tightness and every possible full-field limit. MD15 transfers all
mixed moments. It does not assert existence of a unique original limit.

For completeness, consider the actual source-tilted full configuration
laws \(\mu_0^f\) and \(\nu^f\), with their respective natural fields.
Disintegrate the zero-source coupling into kernels K and L, chosen
before f. For every \(\|f\|_{\mathcal H_4}\le r\), let
\[
 \mathcal R_{r,B}(w)=C_{r,B}w
          \exp\{C_{r,B}\sqrt{\log(e/w)}\}.
 \tag{MD16}
\]
Then
\[
 \begin{aligned}
 |\log\nu e^{\Phi_a(f)}-\log\mu_0e^{\Phi_a(f)}|
       &\le\mathcal R_{r,B}(\omega_a),\\
 \|\mu_0^fK-\nu^f\|_{\rm TV}
     +\|\nu^fL-\mu_0^f\|_{\rm TV}
       &\le\mathcal R_{r,B}(\omega_a),\\
 D_{\rm sym}(\mu_0^fK,\nu^f)
     +D_{\rm sym}(\nu^fL,\mu_0^f)
       &\le\mathcal R_{r,B}(\omega_a).
 \end{aligned}
 \tag{MD17}
\]
To verify the nonlinear step, tilt the joint coupling by X and by Y,
where X,Y are its two f-evaluations. Their normalizers are bounded below
by a constant depending only on r and B: Jensen and MD12 suffice, even
when \(\nu\) is not spin-flip symmetric. The inequality
\(|e^X-e^Y|\le|X-Y|(e^X+e^Y)\) and MD14 pay the first two bounds.
For the third use the exact identity from TE,
\[
 D_{\rm sym}(\rho^X,\rho^Y)
   =\int_0^1\operatorname{Var}_{\rho^{(1-t)X+tY}}(Y-X)\,dt.
 \tag{MD18}
\]
Its integrand is bounded by a constant times
\(E[D^2e^{rS}]\le E[DSe^{rS}]\). MD14 and data processing finish
the proof. No KL triangle inequality is used. The same weighted
Lipschitz calculation as TE12a gives \(W_1\) distance at most MD16
between the **naturally tilted field laws themselves**.

The kernels K,L can retain nonlocal information about the actual priors.
MD17 proves a comparison of experiments; it does not make those kernels
an explicit local renormalization algorithm.

## 6. The window is sufficient and sharp at its declared class

GHS makes the reference homogeneous M concave on the positive axis,
and convexity of P gives
\[
 \frac12 hM(h)\le P(h)=\int_0^h M(t)\,dt\le hM(h).
 \tag{MD19}
\]
This is also the previously recorded pressure-elasticity interval in
session 6. With \(P(b_a)=a^3\), MD19 proves MD3 with constants one
and two. In particular the neighborhood is naturally measured by the
ratio of two actual magnetic responses, rather than by an unproved
magnetic exponent.

For an explicit admissible schedule in these known quantities, choose
any positive \(r(a)\downarrow0\), and let
\[
 \epsilon_*(a)=M^{-1}\big(r(a)M(b_a)\big).
 \tag{MD20}
\]
A generalized inverse can be used. Continuity follows from reference
uniqueness and compactness. For strict increase, use the monotone
coupling at fields \(h'<h\) and the heatbath identity: the difference
of the two magnetizations is at least the minimum, over the finitely
many neighbor sums, of
\(\tanh(\beta_c S+h)-\tanh(\beta_c S+h')>0\).
Every law obeying MD4 with
\(\epsilon_a\le\epsilon_*(a)\) then satisfies
\(\omega_a\le2r(a)\). Thus the whole class has the stated explicit
field/source error budget on every real mesh. Taking \(r(a)=a^\zeta\)
gives a chosen polynomial error budget, with a conditional-defect
threshold expressed through M. It is not a proved polynomial threshold
for \(\epsilon_a\) itself.

Conversely choose a fixed nonnegative smooth compact f with nonzero
integral and normalize \(\|f\|_{\mathcal H_4}=1\). The admitted law
\(\mu_{\epsilon_a}\) has
\[
 E_{\mu_{\epsilon_a}}\Phi_a(f)-E_{\mu_0}\Phi_a(f)
 =c_aM(\epsilon_a)\sum_x f(ax)
 =\omega_a\left[\int f+o(1)\right].
 \tag{MD21}
\]
Evaluation at f is 1-Lipschitz. Combining MD21 with MD2 proves, for
sufficiently small a,
\[
 c_f\omega_a\le
 \sup_{\nu\text{ satisfying MD4}}W_1(\Phi_a^\nu,\Phi_a^{\mu_0})
 \le C\omega_a.
 \tag{MD22}
\]
The lower bound already uses an actual homogeneous nearest-neighbor
model. It shows precisely why a uniform conditional error tending to
zero, with no relation to the observation scale, is insufficient. It is
not a counterexample to the fixed zero-field critical target.

## 7. Spatial defects and retained-law applications

The same proof permits bounded deterministic site-dependent bounds
\(\epsilon_x\ge0\). Replace the two homogeneous extreme laws by the
reference pair laws at profiles \(\pm\epsilon\), and write
\(m_x(\epsilon)=\mu_\epsilon(\sigma_x)\). The field coupling and
envelope then use
\[
 \Omega_a=\sum_xu_xm_x(\epsilon),\qquad
 E\|\Phi_a^\nu-\Phi_a^{\mu_0}\|\le2\Omega_a.
 \tag{MD23}
\]
DSS source interpolation additionally gives the useful sufficient bound
\[
 m_x(\epsilon)\le\sum_yG(x,y)\epsilon_y,
 \tag{MD24}
\]
whenever the right side is finite. Prove this first for finite-support
fields, integrate the individual covariance bound along t epsilon, and
then increase the support. MD24 must not be summed formally for a
constant profile at criticality: its right side is then infinite.

There is a direct strong-retained-law application. Fix any actual
retained subset R, use the exact original conditional kernel \(K_0\),
and add a complete perturbation \(\Psi\) depending only on retained
spins to the original action. For any resulting Gibbs law
\(\widetilde\nu\), its marginal on R can differ from the original
retained law. If the hidden conditional law is unique, both laws
nevertheless use the same \(K_0\). This applies to every fixed terminal
lattice covered by HF13. If
\[
 \sup_{x\in R}\sum_{S\ni x}\|\Psi_S\|\le\epsilon_a,
 \tag{MD25}
\]
its lift is an original-lattice conditional defect of the same size,
zero off R. The exact common conditional source
\(\Gamma_f=\log K_0e^{\Phi_a(f)}\) therefore obeys
\[
 \sup_{\|f\|\le r}
 |\log\nu_R^\Psi e^{\Gamma_f}-\log\nu_R^0e^{\Gamma_f}|
 \le\mathcal R_{r,B}(\omega_a).
 \tag{MD26}
\]
This bound compares two true retained marginals. It does not keep one
prior artificially fixed. A scalar relabeling of R introduces no site
multiplicity into MD25; the interaction is lifted to the same original
sites. Period-dependent constants can still enter the construction and
localization of \(\Psi\), and are not removed by MD26.

The reference in this statement remains the exact original critical
law. If two arbitrary strong perturbed cores differ by a small action,
MD4 does not follow with that *difference* as its defect. One must bound
each full defect from the original reference, or prove a separate
comparison theorem around the other core. In particular, discarding a
\(g^{-2}\) action remainder is not automatically a \(g^{-2}\) source error.

## 8. What has and has not advanced

The new input to the observable program is an actual-law modulus for a
complete conditional-defect neighborhood, with matching necessity over
that class. It includes exponential envelopes for the competing laws
and a true-retained-law application. It therefore goes beyond a source
approximation under one fixed marginal.

It remains a shrinking neighborhood on the original lattice. It does
not prove that the critical coarse trajectory stays in this class after
physical rescaling, or that its transverse response contracts. It gives
no estimate of M at a particular power of a. For the actual quartic
hardening path, applying MD5 with \(\epsilon=O(g^{-1})\) gives only the
condition \(M(C/g)/M(b_a)\to0\); QF/TE's dedicated critical FK bridge
already proves comparison in the explicit \(a^2g\to\infty\) window and
should be used there.

All new coupling, Hilbert-envelope, nonlinear-experiment, necessity and
lift arguments are written above. The pressure-normalized original
envelopes are inherited from [NF](nonlinear-fiber-comparison.md) and
[QF](quantitative-full-law-coupling.md); the exact tilted-coupling
identity is from [TE](true-law-source-experiments.md). Conditional
uniqueness for the last application retains the stated HF13 input from
[RT](robust-terminal-kernels.md). No unchanged repository derivation was
independently re-audited.

[ADCS]: https://arxiv.org/html/1311.1937v3
[DSS]: https://arxiv.org/html/2107.09243v3

