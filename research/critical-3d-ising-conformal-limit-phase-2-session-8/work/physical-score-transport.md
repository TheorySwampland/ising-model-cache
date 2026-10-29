# Physical even scores: an exact checkerboard tangent and a volume-free fiber bound

Date: 2026-10-28 (America/Los_Angeles). Source snapshot:
`b5775d1ec486153a2fba37a7ec23cbb7b6e922b5`.
Status: exploratory derivation, not independently reviewed or formally
verified. The full conformal scaling-limit problem remains open.

## 1. Result and provenance

This note treats an actual extensive physical score rather than an
arbitrary bounded global perturbation. It gives an exact first
checkerboard-decimation tangent for the leading hardening score from
session 7, including the derivative of the conditional source kernel.
The averaged kernel contribution is bounded by the original source
variance envelope, uniformly in the surrounding volume. No hidden mass,
susceptibility bound, nonnegative source, or critical interpolation is
required for that statement.

The retained score is explicit and local but remains strong. Its response
is the unresolved part; the calculation does not establish contraction
or remove the thermal direction.

Conditional centered-spin identities are inherited methodology.
In particular, session 9 already subtracts a degree-two checkerboard
innovation for its anisotropy Hessian and pays its slow-source error
in [quadratic-anisotropy-response.md][QA], Sections 6--7. We use the same
elementary product-conditioning mechanism. The additional estimate here
is for the degree-one innovation with an **odd local coefficient**, which
has a source-variance bound uniform in ambient volume. We then calculate
the complete retained and kernel tangents of session 7's particular
hardening score. No literature-priority claim is made.

## 2. A local covariance estimate at arbitrary real fields

Let \(V\) be a finite graph with ferromagnetic pair couplings, zero-field
law \(\mu\), and real field tilt

\[
 d\mu_h=\frac{e^{h\cdot\sigma}}{\mu(e^{h\cdot\sigma})}\,d\mu,
 \qquad G_0(x,y)=\mu(\sigma_x\sigma_y).
 \tag{PS1}
\]

For a function \(a\), let \(\operatorname{osc}_z a\) be its maximum
change when only spin \(z\) is changed. Then

\[
 |\operatorname{Cov}_{\mu_h}(a,\sigma_y)|
 \le\frac12\sum_z(\operatorname{osc}_z a)
                   \operatorname{Cov}_{\mu_h}(\sigma_z,\sigma_y)
 \le\frac12\sum_z(\operatorname{osc}_z a)G_0(z,y).
 \tag{PS2}
\]

Here and below every sum is finite until a limit is explicitly taken.
To prove the first inequality, put \(p=\mu_h(\sigma_y=1)\). The
conditional laws with \(\sigma_y=1\) and \(\sigma_y=-1\) admit a
monotone coupling by ferromagnetic monotonicity. In that coupling,

\[
 |E[a\mid\sigma_y=1]-E[a\mid\sigma_y=-1]|
 \le\frac12\sum_z(\operatorname{osc}_z a)
       \{E[\sigma_z\mid\sigma_y=1]-E[\sigma_z\mid\sigma_y=-1]\}.
\]

Multiplication by \(2p(1-p)\) gives the claimed covariance bound,
including \(z=y\). The second inequality is exactly the entrywise
arbitrary-field comparison of Ding--Song--Sun [DSS], Corollary 1.3.
No signed quadratic-form comparison at nonzero field is used.

Integrating along \(th\), for an odd local function \(a\) one obtains

\[
 |\mu_h(a)|\le
 \frac12\sum_z(\operatorname{osc}_z a)(G_0|h|)_z.
 \tag{PS3}
\]

Oddness is used only to make \(\mu(a)=0\). The field \(h\) may have
arbitrary signs.

For the original nearest-neighbor model on a free cubic box, write
\(\tau=\tanh\beta>0\). If \(z\) is joined to \(x\) by a path of
length at most \(r\) inside the box, GKS and edge deletion give

\[
 G_0(x,y)\ge G_0(x,z)G_0(z,y)
            \ge\tau^rG_0(z,y).
 \tag{PS4}
\]

The first step applies GKS to the products \(\sigma_x\sigma_z\)
and \(\sigma_z\sigma_y\); the second keeps only a path from
\(x\) to \(z\). Hence a uniformly bounded oscillation sum on a
fixed-radius neighborhood of \(x\) can be paid by
\(C_{\beta,r}(G_0|h|)_x\). The constant is independent of the box.

## 3. An extensive even conditional score has a local source response

In the same nearest-neighbor model set

\[
 H_x=\beta\sum_{y\sim x}\sigma_y,
 \qquad m_x=\tanh H_x.
 \tag{PS5}
\]

Let \(q_x\) be an odd function independent of \(\sigma_x\), supported
within fixed graph distance \(r\) of \(x\). Assume
\(\|q_x\|_\infty\le M\), uniformly in \(x\) and volume. Define

\[
 C_x=q_x(\sigma_x-m_x),\qquad C=\sum_{x\in U}C_x
 \tag{PS6}
\]

for an arbitrary set \(U\subseteq V\). Each \(C_x\) is even and
\(\mu(C_x)=0\). For every real source there is the exact identity

\[
 \boxed{\mu_h(C_x)
   =\mu_h\{q_x[\tanh(H_x+h_x)-\tanh H_x]\}.}
 \tag{PS7}
\]

In particular the response is exactly zero if \(h_x=0\), even if
the source is nonzero nearby or far away. This is stronger than an
estimate based on the volume supporting \(C\).

The derivative of \(\tanh\) is \(\operatorname{sech}^2\), whose
derivative has absolute value at most 2. Therefore, for all real \(h_x\),

\[
 |\tanh(H_x+h_x)-\tanh H_x
            -h_x\operatorname{sech}^2H_x|\le h_x^2.
 \tag{PS8}
\]

The coefficient \(a_x=q_x\operatorname{sech}^2H_x\) is odd and
has fixed-radius support. PS3, PS4, and PS8 prove

\[
 |\mu_h(C_x)|\le
 C_{\beta,r,M}|h_x|(G_0|h|)_x+M h_x^2,
 \tag{PS9}
\]
\[
 \boxed{|\mu_h(C)|\le
 C_{\beta,r,M}\,|h|^TG_0|h|.}
 \tag{PS10}
\]

For the last step use nonnegative entries and diagonal entries one in
\(G_0\), so \(\|h\|_2^2\le |h|^TG_0|h|\). The estimate is uniform
over the set \(U\), not proportional to \(|U|\).

The same result holds with nonuniform local coefficient bounds, retaining
the weighted sum in PS9. There is no assertion that \(C\) itself has a
bounded variance or a bounded global oscillation when \(|U|\) grows.
Its controlled norm is the declared source response.

### Infinite-volume meaning

For finitely supported \(h\), only \(x\in\operatorname{supp}h\)
contribute in PS7. Finite-box limits therefore give the same bound in
the actual critical free state, with its two-point function on the
right. An unweighted infinite sum \(\sum_x C_x\) need not define a
random variable; its source-response functional is defined by these
stabilizing finite sums. For an absolutely summable source, the response
extends by absolute convergence whenever
\(|h|^TG_0|h|<\infty\). In particular every Schwartz lattice source
has this property at each fixed mesh. This is a genuine removal of
the otherwise artificial surrounding-box volume from this response.

## 4. Exact decimation tangent for a physical score

Partition a finite free cubic box into an independent hidden parity
\(I\) and the retained parity \(R\). Write the retained record as
\(\eta=\sigma_R\), its marginal as \(\nu\), and the original
conditional law as \(K_\eta\). Conditional on \(\eta\), hidden spins
are independent, with

\[
 H_x(\eta)=\beta\sum_{y\sim x}\eta_y,
 \quad m_x(\eta)=\tanh H_x(\eta),\quad x\in I.
 \tag{PS11}
\]

The exact physical source is

\[
 \Gamma_h(\eta)=h_R\cdot\eta+
 \sum_{x\in I}\log\{\cosh h_x+m_x(\eta)\sinh h_x\}.
 \tag{PS12}
\]

Now perturb the original law by an arbitrary even score \(F\):
\(d\mu_t=e^{tF}d\mu/\mu(e^{tF})\). Let
\(K_{t,\eta}\) be its conditional kernel and
\(\Gamma_{t,h}=\log K_{t,\eta}(e^{h\cdot\sigma})\). At \(t=0\),

\[
 \dot\nu_0/\nu=KF-\mu(F),\qquad
 \dot\Gamma_{0,h}=K_hF-KF,
 \tag{PS13}
\]

where \(K_h\) is the product conditional law with means
\(m_x^h=\tanh(H_x+h_x)\). Hence

\[
 \boxed{\mathcal L_{\mu,F}(h)
 =\mathcal L^{\Gamma}_{\nu,KF}(h)
       +\nu_h^{\Gamma}(K_hF-KF).}
 \tag{PS14}
\]

Both terms are necessary. The first-order retained density is \(KF\),
but that fact does not permit deletion of the second term. PS14 is the
specialization of the exact general identity in
[observable-quotient.md](observable-quotient.md), with a fully explicit
original-model conditional kernel.

## 5. The leading hardening score: complete formulas

Session 7's local hardening expansion [LE], LE3 and LE23, identifies the
zero-source coefficient of \(g^{-1}\) as

\[
 F=\frac1{16}\sum_{x\in V}(H_x^2-3\sigma_xH_x),
 \qquad H_x=\beta\sum_{y\sim x}\sigma_y.
 \tag{PS15}
\]

No expansion or truncation is performed in computing its tangent below.
All sums use only actual neighbors in the free box.

For \(y\in R\), put \(M_y=\sum_{x\sim y}m_x\). Conditional
independence gives the exact retained score

\[
 \boxed{\begin{split}
 \overline F(\eta):=KF
 =\frac1{16}\bigg[&
   \sum_{x\in I}(H_x^2-3H_xm_x)\\
 &+\sum_{y\in R}
   \left\{\beta^2\left[M_y^2+\sum_{x\sim y}(1-m_x^2)\right]
                        -3\beta\eta_yM_y\right\}\bigg].
 \end{split}}
 \tag{PS16}
\]

This is an explicit bounded-range even function of the retained spins.
It is generally multispin when written in their Walsh basis. The
formula does not project it onto a guessed list of relevant operators.

Let \(\xi_x=\sigma_x-m_x\), \(x\in I\), and let \(n_{xz}\) be the
number of common retained neighbors of distinct hidden sites \(x,z\).
Then

\[
 F-\overline F
   =\sum_{x\in I}A_x(\eta)\xi_x
      +\sum_{\{x,z\}\subset I}B_{xz}\xi_x\xi_z,
 \tag{PS17}
\]
\[
 A_x=\frac1{16}\left[
       -6H_x+2\beta^2
          \sum_{y\sim x}\ \sum_{\substack{z\sim y\\z\ne x}}m_z
                    \right],
 \qquad B_{xz}=\frac{\beta^2}{8}n_{xz}.
 \tag{PS18}
\]

To check these formulas, expand each square
\(\beta^2(\sum_{x\sim y}\sigma_x)^2\) as its constant diagonal
plus unordered off-diagonal pairs. Its diagonal is unchanged by
conditioning. Each off-diagonal pair produces
\(m_x\xi_z+m_z\xi_x+\xi_x\xi_z\). The term
\(-3\sum\sigma_xH_x\) counts every edge twice, which accounts for
the coefficient \(-6H_x\). This derivation also works at the free
boundary without an artificial degree-six completion.

The coefficients \(A_x\) are odd retained-local functions of graph
radius at most three, uniformly bounded in volume. Also
\(\sum_{z\ne x}B_{xz}\le\beta^2D(D-1)/8\) for maximum degree \(D\).

Writing \(d_x=m_x^h-m_x\), the complete kernel derivative is

\[
 \boxed{\dot\Gamma_{0,h}
       =\sum_{x\in I}A_xd_x
            +\sum_{\{x,z\}\subset I}B_{xz}d_xd_z.}
 \tag{PS19}
\]

This identity includes every real source order. It is not a source
Taylor approximation. The first sum is bounded after averaging by
PS10, and \(|d_x|\le|h_x|\) gives

\[
 \left|\nu_h^\Gamma
       \sum_{\{x,z\}}B_{xz}d_xd_z\right|
 \le\frac{\beta^2D(D-1)}{16}\|h_I\|_2^2.
 \tag{PS20}
\]

Consequently the physical tangent satisfies the volume-free estimate

\[
 \boxed{\left|\mathcal L_{\mu,F}(h)
           -\mathcal L^\Gamma_{\nu,\overline F}(h)\right|
       \le C_\beta |h|^TG_0|h|.}
 \tag{PS21}
\]

The expected source response of the extensive degree-one and degree-two
fiber score is controlled. The response of the explicit extensive
retained score \(\overline F\) is not thereby controlled.
The two full responses on the left of PS21 may separately grow when
the surrounding box grows; the uniform difference bound does not assert
that either infinite-volume physical-coupling derivative exists.

### A visible thermal component, without a thermal calibration

The exact retained positive log weight at zero source is
\(V_R(\eta)=\sum_{x\in I}\log(2\cosh H_x)\). Therefore

\[
 T_R:=\partial_\beta V_R
      =\sum_{x\in I}\Big(\sum_{y\sim x}\eta_y\Big)m_x,
 \qquad
 \overline F=-\frac{3\beta}{8}T_R+\frac{\beta^2}{16}Q_R,
 \tag{PS22}
\]

where

\[
 Q_R=\sum_{x\in I}\Big(\sum_{y\sim x}\eta_y\Big)^2
       +\sum_{y\in R}\left[M_y^2+\sum_{x\sim y}(1-m_x^2)\right].
 \tag{PS23}
\]

This is an algebraic decomposition into an explicitly known thermal
tangent and an additional local even score. It does not say that
\(Q_R\) has zero thermal component in a critical observable norm,
nor that these two directions form a closed critical tangent space.

## 6. Fixed-range even scores and higher conditional degree

There is a useful extension that separates the special hardening
coefficients from the mechanism. Suppose

\[
 F=\sum_B J_B\sigma_B,\quad |B|\text{ even},\quad
 |B|\le p,\quad\operatorname{diam}(B)\le r,\quad
 \sup_x\sum_{B\ni x}|J_B|\le\kappa.
 \tag{PS24}
\]

Use connected graph-distance neighborhoods for the diameter condition;
all coefficient constants below may depend on fixed \(p,r,\beta\).
Replace every hidden spin in each monomial by \(m_x+\xi_x\).
One obtains an exact finite expansion

\[
 F=KF+\sum_{\emptyset\ne A\subseteq I}c_A(\eta)
                             \prod_{x\in A}\xi_x,
 \qquad
 K_hF-KF=\sum_{A\ne\emptyset}c_A(\eta)\prod_{x\in A}d_x.
 \tag{PS25}
\]

Each \(c_A\) has parity \((-1)^{|A|}\). The sum of coefficient
suprema incident to a fixed hidden site is at most \(2^p\kappa\),
and their supports lie within fixed distance \(r+1\) of that site.
Indeed each original monomial produces at most \(2^p\) subsets,
and \(|m_x|\le1\). The degree-one coefficients are odd local
functions, so PS10 applies to their sum.

For the remaining degrees and \(\|h\|_\infty\le H\), select two
different sites of each \(A\). Since \(|d_x|\le|h_x|\),

\[
 \left|\prod_{x\in A}d_x\right|
 \le\max(1,H^{p-2})\frac{h_u^2+h_v^2}{2}.
\]

The coefficient incidence bound pays the sum over all terms. Thus

\[
 \left|\nu_h^\Gamma(K_hF-KF)\right|
 \le C_{\beta,p,r,H}\kappa\,|h|^TG_0|h|,
 \tag{PS26}
\]

while the contribution of conditional degrees at least two alone is
at most \(C_{p,H}\kappa\|h\|_2^2\). This extends the particular
quadratic innovation mechanism already used in [QA]. It does not
extend the pair-model DSS inequality to the perturbed multispin law:
all estimates are at the original reference law \(t=0\).

The complete interaction remainder in [LE] is controlled as local
functions, not directly by the Walsh norm in PS24. Applying PS26 to
it requires an explicit conversion with its support-cardinality
weights and constants; no such conversion or nonlinear interpolation
estimate is silently assumed here.

## 7. Source scales, and what is still missing

If a declared real source family has

\[
 \sup_h |h|^TG_0|h|\le V_*<\infty,
 \tag{PS27}
\]

the conditional-source part of the hardening tangent has observable
norm at most \(C_\beta V_*\), uniformly in the ambient box. In the
linearized hardening expansion, its coefficient \(g^{-1}\) therefore
costs at most \(C_\beta V_*/g\). This is a statement about the
identified first-order coefficient; it is not an estimate of the
complete finite-\(g\) hardening error.

For target-type Schwartz weights
\(h_{a,x}=c a^{3-\Delta}f(ax)\), the usual critical pointwise
infrared upper bound gives only

\[
 |h_a|^TG_0|h_a|\le C_fa^{1-2\Delta},\qquad
 \|h_a\|_2^2\le C_fa^{3-2\Delta}.
 \tag{PS28}
\]

Thus the degree-two and higher conditional noise already vanishes
throughout the target interval \(1/2<\Delta<1\), whereas the
degree-one estimate need not vanish at fixed coefficient. With the
hardening coefficient \(1/g\), its sufficient first-order window is
\(g a^{2\Delta-1}\to\infty\). This is much weaker than the window
needed for the entire physical pair-score response in [LR]; the
difference is accounted for by the unbounded retained response, not
by assuming it absent. A variance-normalized nonnegative envelope
instead gives PS27 directly.

The full first-order soft source also has the explicit additional term
from [LE], LE24:

\[
 Q(h,\sigma)=\frac1{16}\sum_x
     (2h_xH_x-3h_x\sigma_x+h_x^2).
 \tag{PS29}
\]

Integrating the entrywise covariance estimate gives
\(|\mu_h(\sigma_x)|\le(G_0|h|)_x\). PS4 therefore proves
\(|\mu_hQ(h,\sigma)|\le C_\beta |h|^TG_0|h|\).
Combining PS14, PS19 and PS29 gives a completely specified linearized
hardening source comparison after the first actual decimation:
the retained response of PS16, plus explicit local source terms with
the bound just proved. No term in the kernel derivative is discarded.

### The next mathematical estimate

One must now control
\(\mathcal L^\Gamma_{\nu,Q_R}(h)\), after a justified thermal and
normalization calibration, on a source family that changes correctly
under physical dilation. PS23 identifies this retained observable
exactly. It is not made small by the source-local fiber estimate.

After the first checkerboard elimination, the retained action is
multispin. A second elimination cannot reuse the product-kernel proof
unless the corresponding hidden geometry and conditional estimates
are supplied. The fixed-period original-spin constructions in session
2 can provide a different conditional framework, but no iteration
closure or scale-uniform constant is asserted by this note.

In particular, the calculation supplies neither a critical projection
\(\Pi\), a strict transverse contraction factor, nor attraction of
the original trajectory. It replaces an unspecified physical score
and a global oscillation cost by explicit retained/fiber quantities.

## Sources

- [DSS] Ding--Song--Sun, [A New Correlation Inequality for Ising models
  with external fields](https://arxiv.org/html/2107.09243v3), Corollary
  1.3, equation (1.4): entrywise comparison on the same finite pair
  graph with arbitrary real fields. Primary text consulted directly.
- [GKS/FKG] Lebowitz, [GHS and other inequalities](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf),
  Section 1, equations (1.5)--(1.7), states the GKS and FKG inputs.
  We use neither GHS for a multispin perturbation nor an arbitrary-field
  Loewner inequality.
- [LE] Session 7, [local-effective-action.md][LE], LE3, LE23--LE24:
  the previously derived complete hardening action and first source
  correction. These are repository exploratory inputs, not published
  theorems.
- [LR] Session 7, [localized-response.md][LR], LR8 and LR19--LR30:
  the susceptibility-based bound for the complete first-order pair
  response and the scope of its finite-box hardening windows.
- [QA] Session 9, [quadratic-anisotropy-response.md][QA], Sections 6--7:
  prior conditional-score mechanism and its quadratic slow-source
  subtraction. This note does not claim that mechanism as new.
- This unit, [observable-quotient.md](observable-quotient.md): exact
  retained-score plus changing-kernel derivative and the distinction
  between source reconstruction and two-law contraction.

[LE]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/local-effective-action.md
[LR]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/localized-response.md
[QA]: ../../critical-3d-ising-conformal-limit-phase-2-session-9/work/quadratic-anisotropy-response.md
