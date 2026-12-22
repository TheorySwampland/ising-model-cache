# A reflection-positive pair family with a paid critical hardening comparison

Date: 2026-10-29 (UTC), sixth exploration batch, starting from main
`15b515e7baef229dc48c925aa722bb5cb84227ca`.
Status: author derivations with the dependencies identified below; not independently
reviewed, formally certified, or claimed new in the literature.

The finite first-order pair truncation fails bond reflection positivity. This
note supplies an explicit replacement: a ferromagnetic Ising pair model obtained
by integrating a massive nearest-neighbor Gaussian auxiliary field. It preserves
the full set of lattice reflections used below, matches the complete quartic sign
action to order \(g^{-2}\) in the critical corridor, and has an actual critical
temperature within \(O(g^{-2})\) of the quartic critical temperature.
The full-field comparison to this particular pair family holds when
\(ag(a)\to\infty\); the original Ising comparison still has its separately
proved \(a^2g(a)\to\infty\) window.

The auxiliary representation also distinguishes two finite-volume laws which
must not be conflated. The useful fresh-box law has covariance
\((I-qA_D)^{-1}\) for its auxiliary field; it is not obtained by restricting the
infinite resolvent to \(D\).

**Seventh-batch refinement.** [susceptibility-adaptive-window.md](susceptibility-adaptive-window.md), SW13–SW31, sharpens the moving comparison parameter to \(\min\{\chi_{R_g}(N),\chi_g(N)\}/g^2\), with weighted full-field \(L^2\) error of its one-sixth power. One-side tightness at a proposed fixed exponent \(\Delta\) makes \(g(a)^2a^{3-2\Delta}\to\infty\) sufficient. This is still a comparison with the resolvent reference; fixed-strength universality with the original Ising model remains open.

## 1. Exact four-spin positivity and the need for a tail

Consider the reflection kernel
\[
 K(s,t)=\exp\{A s_0t_0+B(s_0t_1+s_1t_0)+C s_1t_1\},
 \qquad A,B,C\ge0.
 \tag{RP1}
\]
Set \(u=\tanh A,\ v=\tanh B,\ w=\tanh C\). After removing the positive
factor \(\cosh A\cosh^2B\cosh C\), the odd and even Walsh blocks are
\[
 M_{\rm odd}=
 \begin{pmatrix}
 u+v^2w&v(1+uw)\\
 v(1+uw)&w+uv^2
 \end{pmatrix},\qquad
 M_{\rm even}=
 \begin{pmatrix}
 1+uv^2w&v(u+w)\\
 v(u+w)&v^2+uw
 \end{pmatrix}.
 \tag{RP2}
\]
Their determinants are, respectively,
\[
 uw(1-v^2)^2-v^2(1-u^2)(1-w^2),\qquad
 uw(1-v^2)^2+v^2(1-u^2)(1-w^2).
 \tag{RP3}
\]
All diagonal entries are nonnegative. Thus the exact necessary and sufficient
condition for this four-spin kernel to be positive semidefinite is
\[
 \boxed{\sinh(2A)\sinh(2C)\ge \sinh^2(2B).}
 \tag{RP4}
\]
For \(A>0\), the minimum admissible far-to-far coupling is
\[
 C_{\min}(A,B)=\frac12\operatorname{arsinh}
       \frac{\sinh^2(2B)}{\sinh(2A)}
 =\frac{B^2}{\sinh A\cosh A}+O_A(B^4).
 \tag{RP5}
\]

In particular, any translation-invariant ferromagnetic pair model with a
nonzero axial interaction of largest range \(r\ge2\), and no axial interactions
beyond \(r\), fails bond RP. Select the two left sites at depths \(0,r-1\)
and their two reflections. The selected cross kernel has
\(A=J_1,\ B=J_r,\ C=J_{2r-1}=0\), contradicting RP4. The case \(A=0\)
has the same negative odd block. Pin every other spin by a reflected indicator
and cancel the two internal-half weights in the test, exactly as in
[pair-truncation-reflection.md](pair-truncation-reflection.md).
Other pair interactions then contribute only internal weights or symmetric
fields and do not remove the obstruction.

This is a statement about finite axial range and bond RP of the pair law.
It says nothing against site RP, against multispin completions, or against a
limiting continuum field.

For the quartic first-order coefficients, \(A=\beta+O(g^{-1})\) and
\(B=\beta^2/(8g)\). Therefore an admissible pair completion already needs a
distance-three term of order \(g^{-2}\). The complete second-order quartic
action derived in [reflection-positive-completion.md](reflection-positive-completion.md),
RC23–RC31, produces \(\beta^3/(64g^2)\) on the four-site path, which exceeds
the leading threshold in RP5 because
\(\sinh\beta\cosh\beta>\beta\).

## 2. A linear-temperature resolvent family

Let \(b=\beta_I\), the exact critical nearest-neighbor Ising coupling, and put
\[
 \tau=g^{-1},\qquad
 a_\tau=1-\frac{3\tau}{8},\qquad
 q_\tau=\frac{b\tau}{8a_\tau},\qquad
 \lambda_\tau=\frac{a_\tau}{q_\tau}.
 \tag{RP6}
\]
Choose \(\tau_0>0\) so that \(a_\tau\ge1/2\) and \(6q_\tau\le1/2\).
Write \(A_D\) for the nearest-neighbor adjacency matrix on a finite graph
\(D\) of maximum degree six, and
\[
 C_D=(I-q_\tau A_D)^{-1}
       =\sum_{n\ge0}q_\tau^n A_D^n.
 \tag{RP7}
\]
The finite free auxiliary law is
\[
 \frac1{Z_D}
 \exp\!\left\{-\frac12\sum_{x\in D}z_x^2+
       q_\tau\sum_{\{x,y\}\in E_D}z_xz_y+
       \sqrt{\beta\lambda_\tau}\sum_{x\in D}s_xz_x\right\}
 \prod_{x\in D}\frac{dz_x}{\sqrt{2\pi}}\,
 \frac{\delta_{-1}+\delta_1}{2}(ds_x).
 \tag{RP8}
\]
It is integrable at every finite volume. Integrating \(z\) gives the exact
ferromagnetic Ising sign action
\[
 \frac{\beta\lambda_\tau}{2}s^TC_Ds
 =\sum_{\{x,y\}\subset D,\ x\ne y}
       J^{R,D}_{xy}(\beta,\tau)s_xs_y+\text{constant},
 \qquad
 J^{R,D}_{xy}=\beta\lambda_\tau(C_D)_{xy}.
 \tag{RP9}
\]
The temperature parameter \(\beta\) is linear in the pair interaction.
This is why the first-order non-nearest-neighbor coefficient below is frozen
at \(b\), rather than inserting \(\beta\) into \(q_\tau\).

The infinite model has couplings
\[
 J^R_{xy}(\beta,\tau)=\beta\lambda_\tau
       [(I-q_\tau A_{\mathbb Z^3})^{-1}]_{xy},\qquad x\ne y.
 \tag{RP10}
\]
They are positive and exponentially summable. The finite law RP9 increases
with \(D\) in every even spin moment. Its limit is exactly the infinite free
law for RP10. Indeed, \(C_D\le C_\infty|_D\) entrywise gives one direction;
for every fixed smaller box, \(C_D(x,y)\uparrow C_\infty(x,y)\) gives the
opposite direction after a second finite-volume limit. No assertion that
\(C_D=C_\infty|_D\) is made.

At \(\tau=0\), define the family continuously as the nearest-neighbor Ising
model with coupling \(\beta\). The auxiliary parameters themselves diverge
there; only their integrated spin action has this limit.

### Complete local action accuracy

Every term in RP7 is a nearest-neighbor walk. Remove terms with equal
endpoints, which are constants in \(s\). The first two remaining orders are
\[
 J^{R,D}_{xy}
 =\beta a_\tau (A_D)_{xy}
       +\frac{\beta b\tau}{8}(A_D^2)_{xy}
       +\sum_{n\ge3}\beta a_\tau q_\tau^{\,n-1}(A_D^n)_{xy}.
 \tag{RP11}
\]
Thus NN, axial-distance-two and face-diagonal bulk couplings start as
\[
 \beta(1-3\tau/8),\qquad \beta b\tau/8,\qquad \beta b\tau/4.
 \tag{RP12}
\]
For a walk of length \(n\), assign its endpoint pair term to its entire
connected vertex support. There are at most \(C(n+1)6^n\) walks of length
\(n\) whose support contains a fixed site. Consequently, for every fixed
\(\kappa>0\), the complete \(n\ge3\) tail satisfies
\[
 \sup_x\sum_{S\ni x}e^{\kappa|S|}
       \|T_{\tau,S}\|_\infty\le C_\kappa\tau^2.
 \tag{RP13}
\]
Choose \(g_0(\kappa)\) so that \(6e^\kappa q_\tau\) is bounded away from one.
This bound is uniform in the finite graph and in \(\beta\) in a fixed
positive compact interval. It includes every walk, not a selected range
truncation.

The exact quartic sign action from
[local-effective-action.md](local-effective-action.md) is
\[
 \beta a_\tau E+
 \frac{\beta^2\tau}{16}
       \sum_x\left[\left(\sum_{y\sim x}s_y\right)^2-d_x\right]
       +R_{\beta,\tau}+\text{constant},
 \qquad \|R_{\beta,\tau}\|_\kappa\le C_\kappa\tau^2.
 \tag{RP14}
\]
Since the length-two term in RP11 has \(\beta b\) in place of \(\beta^2\),
\[
 \boxed{\|U_{\rm soft}-U_R\|_\kappa
       \le C_\kappa\{\tau^2+\tau|\beta-b|\}.}
 \tag{RP15}
\]
This holds on the actual finite free graph. In the critical corridor
\(|\beta-b|\le K\tau\), it is \(O(\tau^2)\). It is not an
\(O(\tau^2)\) approximation uniformly over all fixed temperatures.

## 3. Reflection positivity, including the auxiliary separator

Across a coordinate bond plane, RP8 has cross interaction
\(q_\tau\sum z_xz_{\theta x}\). Expand each exponential in nonnegative
powers; the two half factors are reflected copies. This proves bond RP of
the full auxiliary law and therefore of every sign observable.

Across a coordinate site plane or a diagonal plane \(x_i=\pm x_j+c\),
the full site variable is the pair \((s_x,z_x)\). Every variable on the
plane is fixed pointwise, and a nearest-neighbor Gaussian edge cannot jump
from one strict half to the other. Conditional on the plane variables,
the two halves are independent reflected copies. This proves the respective
site and diagonal RP statements.

Equivalently, the Gaussian resolvent has positive reflected cross kernels,
and multiplying by \(\beta\lambda_\tau\) preserves that property. This also
proves RP directly for the integrated pair interaction RP10. Periodized
resolvents on even tori have the same properties. The limiting free critical
state considered below inherits them.

The distinction from the finite axial pair truncation is exact: the
resolvent includes an infinite sequence of walks and all induced
displacements. Its third-axial coefficient is
\[
 \beta a_\tau q_\tau^2
   =\frac{\beta b^2}{64a_\tau}\tau^2
   =\frac{b^3}{64}\tau^2+O(\tau^3)
 \quad\text{in the critical corridor}.
 \tag{RP16}
\]
Deleting the rest of the tail need not preserve RP.

### Dispersion and critical continuity

Let \(\widehat A(k)=2\sum_{i=1}^3\cos k_i\). The pair dispersion, with the
couplings already containing \(\beta\), is
\[
 \mathcal E^R_{\beta,\tau}(k)
 =\sum_xJ^R_{0x}(1-\cos k\cdot x)
 =\frac{\beta a_\tau[6-\widehat A(k)]}
       {(1-6q_\tau)(1-q_\tau\widehat A(k))}.
 \tag{RP17}
\]
On a positive compact \(\beta\) interval this is bounded above and below
by fixed positive multiples of \(6-\widehat A(k)\), uniformly in
\(\tau\le\tau_0\). In dimension three its reciprocal is integrable.

The standard Gaussian-domination argument for RP pair interactions applies
to this exact dispersion. The continuity criterion of Aizenman,
Duminil-Copin and Sidoravicius [ADCS, Proposition 1.3 and Corollary 1.4]
then gives zero spontaneous magnetization and a unique Ising Gibbs state
at the actual critical temperature \(\beta_R(\tau)\). The hypotheses here
are the explicit positive, translation-invariant, summable, aperiodic
interaction and RP17. The theorem is applied at fixed \(\tau\) to the
linear-temperature family RP10, not to a nonlinear path of pair couplings.

## 4. Actual critical temperatures match at order \(\tau^2\)

We use session 6's complete weak-even comparison [WE], at the frozen
revision listed in the sources. Its positive FK representation and
ordinary pair envelopes apply to every real even connected interaction
whose weighted norm is sufficiently small, over a uniformly positive NN
backbone. Additional positive pair interactions are allowed.

First apply WE around the NN model to the \(O(\tau)\) correction in RP11.
This gives
\[
 |\beta_R(\tau)-b|\le C\tau.
 \tag{RP18}
\]
The corresponding bound for the actual quartic critical temperature
\(\beta_g\) was already proved in
[critical-boundary-comparison.md](critical-boundary-comparison.md), BC35.

In the common corridor, RP15 and WE compare the complete soft sign law
with the resolvent pair law by changing only NN couplings by
\(O(\tau^2)\). Since RP9 is linear in \(\beta\) and its NN derivative is
at least \(a_\tau\ge1/2\), a change \(\beta\mapsto\beta\pm C\tau^2\)
brackets these envelopes componentwise. Hence, for every finite free
box, every spin monomial and every nonnegative linear sign source,
\[
 \langle s_A\rangle_{R,D,\beta-C\tau^2,h}
 \le \langle s_A\rangle_{{\rm soft\ sign},D,\beta,h}
 \le \langle s_A\rangle_{R,D,\beta+C\tau^2,h}.
 \tag{RP19}
\]
The constant does not depend on the monomial degree or volume.

Take free limits and sum the nonnegative two-point functions. The
quartic physical and own-sign susceptibilities have the same threshold
by the existing degree-two radial FK-record comparison. Therefore
\[
 \boxed{|\beta_g-\beta_R(g^{-1})|\le Cg^{-2}.}
 \tag{RP20}
\]
Only one weak perturbation is compared to an ordinary ferromagnetic
pair reference. We do not infer an \(O(g^{-N})\) critical comparison
from two complete weak actions whose difference is \(O(g^{-N})\).
In particular, a Lipschitz bound on their conditional bond odds at the
same bond configuration would not establish stochastic order between
two possibly non-attractive bond laws.

At zero source, the same argument yields the finite inverse-pressure
comparison for a homogeneous sign source \(h>0\):
\[
 \left|\frac{h^2}{P_{{\rm soft\ sign},\beta,g}(h)}
       -\frac{h^2}{P_{R,\beta,\tau}(h)}\right|
 \le C\tau^2
 \quad (|\beta-b|\le K\tau).
 \tag{RP21}
\]
This concerns sign pressure; physical quartic sources retain their own
radial source terms.

## 5. Uniform infrared regularity and the fresh auxiliary box

Write \(G^R_\tau(x)\) for the actual infinite critical spin two-point
function at \(\beta_R(\tau)\), and
\(\chi_r^R(\tau)=\sum_{x\in\Lambda_r}G^R_\tau(x)\).
There are constants independent of small \(\tau\) such that
\[
 \boxed{
 \chi_s^R\le C(s/r)^2\chi_r^R,\qquad
 G^R_\tau(se_1)\le\frac{C\chi_r^R}{sr^2}
 \quad(s\ge r\ge1),\qquad \chi_s^R\le Cs^2.}
 \tag{RP22}
\]
The extension of the usual NN argument needs explanation because the
physical pair model has infinitely many nonzero couplings.

### 5.1 The inputs to the sliding estimate, with their uniform constants

The needed argument is the covariance-level proof in Aizenman–Duminil-Copin
[ADC, Section 5, especially Propositions 5.1, 5.3–5.4 and Theorem 5.6].
We verify its inputs for the physical spin observable, rather than applying
the stated NN scalar theorem to a different interaction.

1. **Spatial MMS and cubic symmetries.** The joint model RP8 is
   ferromagnetic in the ordered variables \(s,z\); all its finite
   conditional laws satisfy FKG, including under signed boundary fields.
   Condition on a coordinate site plane or a diagonal plane. For two
   sites in the same strict half, the difference between their same-half
   and reflected correlations is an averaged conditional covariance,
   which is nonnegative by FKG. For a coordinate bond plane, insert a
   Gaussian bridge for each crossing edge using
   \[
    e^{qzz'}=e^{-q(z^2+z'^2)/2}
          E_\eta e^{\sqrt q\,\eta(z+z')},\qquad \eta\sim N(0,1).
   \]
   Conditional on the bridges the same proof applies. The compensating
   quadratic factors are one-body factors and preserve FKG.
   Thus \(G(ne_1)\) decreases in \(n\), and
   \(G(\|x\|_\infty e_1)\ge G(x)\ge G(\|x\|_1e_1)\), with the usual
   coordinate/diagonal reflection geometry and cubic symmetries.

2. **Positive coordinate and diagonal transfer spectra.** Summing the
   \(s\)'s in RP8 leaves a *common scalar* NN prior for \(z\):
   \[
     e^{-z^2/2}2\cosh(\sqrt{\beta\lambda_\tau}\,z)\,dz.
   \]
   Given \(z\), the signs are independent, with conditional mean
   \(m(z)=\tanh(\sqrt{\beta\lambda_\tau}\,z)\). Consequently
   \[
    G_s(x)=\langle m(z_0)m(z_x)\rangle+c_\tau\mathbf1_{\{x=0\}},
    \qquad 0\le c_\tau=\langle1-m(z_0)^2\rangle\le1.
    \tag{RP23}
   \]
   The transfer operator proof uses bounded multiplication by \(m\)
   in place of multiplication by the site coordinate; positivity of the
   transfer operator is unchanged. Its finite-slice kernel is
   Hilbert–Schmidt: \(6q_\tau<1\) leaves a positive Gaussian quadratic
   tail after squaring the kernel, while the \(\cosh\) factors add only
   linear exponential growth at fixed parameters. Thus its correlation is a positive
   mixture of \(t^{|n|}\), \(0\le t\le1\), in any coordinate slicing.
   The extra contact in RP23 is an allowed mass at \(t=0\); in Fourier
   space it is the nonnegative constant \(c_\tau\).
   The diagonal slicing has conjugate one-layer operators \(T,T^*\);
   the even-layer operator \(TT^*\) is positive. Its two parity classes
   give the same folded
   Fourier monotonicity as ADC Proposition 5.4(iii). A constant contact
   preserves that inequality as well. These observations pay the two
   microscopic site types; the scalar \(z\) theorem is not applied to
   \(s=z\).

3. **Uniform physical infrared bound.** Gaussian domination is applied to
   the integrated *Ising pair interaction*, with dispersion RP17. Hence
   \(\widehat G(k)\le C/[6-\widehat A(k)]\) off the zero mode, uniformly
   in small \(\tau\) and in the relevant positive \(\beta\) interval.
   In particular every shifted Fourier term outside a fixed neighborhood
   of zero is bounded by one constant. Applying a scalar bound with
   coefficient \(1/q_\tau\) to the \(z\) field would lose uniformity and
   is not the argument used here.

4. **Critical endpoint.** First work below the critical point and on
   finite transverse tori for the positive transfer construction. The
   exponentially summable ferromagnetic pair interaction has its usual
   disordered free limit. Then pass to the critical point using RP17 and
   ADCS continuity. The physical site variance is exactly one.

For clarity, the rest of the sliding argument is numerical. The spatial
MMS comparison gives
\[
 e^{-3}\chi_L^R\le
 \widetilde\chi_L^R:=
       \sum_xe^{-|x|^2/L^2}G^R_\tau(x)\le C\chi_L^R.
 \tag{RP24}
\]
The positive transfer representation gives monotone decrease of
\(\widehat G\) in each \(|k_i|\), and monotone increase of
\(2(1-\cos k_i)\widehat G\) and \(k_i^2\widehat G\).
The diagonal folded version, with the shifted term bounded by item 3,
gives the Fourier-axis comparison with an additive uniform constant.
Applying the Gaussian Fourier-smearing calculation in ADC equations
(5.27)–(5.35) now yields
\[
 \widetilde\chi_s^R/s^2\le
 C\{\widetilde\chi_r^R/r^2+r^{-2}\}
 \le C'\widetilde\chi_r^R/r^2.
\]
The last step uses the physical contact \(G_s(0)=1\).
Together with RP24 this is the first bound in RP22. MMS gives
\(G^R(se_1)\le C\chi_s^R/s^3\), proving the other bounds.
Only the dispersion comparison, physical site variance, and geometry
enter the constants. In particular no factor \(\lambda_\tau\) or
\(q_\tau^{-1}\) remains.

### 5.2 A literal separator proves relative boundary capture

Let \(w\ge0\) be supported in \(\Lambda_N\), and \(D_L=\{|x|_\infty<L\}\),
\(L\ge2N\). Let \(V_\tau^R(w)\) be its variance in the infinite critical
pair model, and \(V_{\tau,L}^{R,\rm aux}(w)\) its variance under the fresh
finite law RP8–RP9 at the same temperature.

On an even physical torus, reflect a coordinate site plane and its
companion opposite plane. Every block on a fixed plane is fixed
pointwise. Neither an intrablock edge nor a NN Gaussian edge can jump
the plane. The finite reflected-current inequality QB10 therefore
applies after replacing each Gaussian by
\(n^{-1/2}\sum_{j=1}^n\eta_j\) with independent Ising clones.
Interblock couplings are \(q_\tau/n\), and intrablock couplings to
\(s_x\) are \(\sqrt{\beta\lambda_\tau/n}\), all nonnegative.
The source is supported only on the retained \(s_x\) vertices. Its constant is
independent of clone count, degree, and the growing intrablock coupling.

Pass the Gaussian limit at fixed \(\tau\) and finite physical torus,
then the torus limit using critical Ising uniqueness for the marginal.
Deleting the outside blocks gives exactly \(C_{D_L}\), not
\(C_\infty|_{D_L}\). This proves
\[
 0\le V_\tau^R(w)-V_{\tau,L}^{R,\rm aux}(w)
 \le12\Big(\sum_xw_x\Big)^2
             G^R_\tau(2(L-N)e_1).
 \tag{RP25}
\]
The argument uses the degree-free author-proof reflection input behind QB;
its status is unchanged.

For \(W=\sum w_x\), Cauchy–Schwarz against the box magnetization and RP22
give, exactly as in QB15,
\[
 V_\tau^R(w)\ge cW^2\chi_N^R/N^3.
\]
Combining this with RP25 yields the uniform theorem
\[
 \boxed{
 0\le1-\frac{V_{\tau,L}^{R,\rm aux}(w)}{V_\tau^R(w)}
 \le\min\{1,CN/(L-N)\}.}
 \tag{RP26}
\]
The usual FK coloring argument converts a variance loss \(\delta\) into
a \(2k\)-moment loss at most
\(C_k V_\tau^R(w)^k\delta[1+\log(1/\delta)]^{k-1}\), including mixed
signed sources dominated by \(w\). Here the integrated finite pair
couplings \(C_{D_L}\) are entrywise below the infinite ones, so ordinary
FK monotone coupling is available. The Hilbert-valued maximal-child
coloring coupling likewise costs exactly this variance loss.
No direct long-range edge is claimed to hit a physical separator; the
local auxiliary model is what supplies RP25.

## 6. A sharper moving comparison to this RP pair family

Write \(v_R=V_\tau^R(w)\), and let \(M_g(w)\) be the source in the actual
infinite critical quartic state at \(g=1/\tau\). Let \(S_R(w)\) be its
counterpart in the actual infinite critical resolvent pair state.

**Theorem RP-H.** For \(g\) sufficiently large, \(N/g\) sufficiently small,
and every \(w\ge0\) supported in \(\Lambda_N\),
\[
 \boxed{
 \left|E(M_g/\sqrt{v_R})^{2k}
           -E(S_R/\sqrt{v_R})^{2k}\right|
 \le C_k (N/g)^{2/3}
             [1+\log(g/N)]^{k-1}.}
 \tag{RP27}
\]
The same bound holds for mixed products with source magnitudes bounded
by \(w\). In particular
\[
 V_g(w)/V_\tau^R(w)=1+O((N/g)^{2/3}).
 \tag{RP28}
\]
There is one coupling for every fixed finite collection of such sources
with coordinatewise \(L^2\) difference bounded by \(C(N/g)^{1/3}\).
The constants do not depend on the source weights.

### Proof and the three paid costs

Use the fresh quartic and auxiliary boxes \(D_L\). Their respective
critical boundary costs are \(CN/L\), by QB and RP26.

At the pair critical temperature, the free auxiliary covariance row sum
is at most \(CL^2\), by RP22 and entrywise comparison with the infinite
critical covariance. The derivative of its pair interaction in \(\beta\)
has uniformly bounded row sum:
\[
 \sup_x\sum_{y\ne x}\partial_\beta J^{R,D}_{xy}
 \le \lambda_\tau\sum_{n\ge1}(6q_\tau)^n\le C.
 \tag{RP29}
\]
The Lebowitz/GHS matrix response bound therefore controls a temperature
change \(|\delta\beta|\le Cg^{-2}\), as long as \(L^2/g^2\) is small.
Explicitly, the positive resolvent bound for
\(G'\le G\dot JG\) gives covariance and variance ratios
\(1+O(L^2/g^2)\). The GHS source-pressure derivative and positive
coefficient extraction give the same order for every fixed normalized
mixed moment.

RP19–RP20 place the complete finite soft sign law between two such
ordinary pair laws. For moments, compare their nonnegative source
coefficients. For couplings, WE's positive bond representation permits
the same four-way ordinary-FK envelope construction used in
[thermal-modulus.md](thermal-modulus.md): the two middle partitions
need not order one another, while both lie between the common lower
and upper ordinary-FK partitions. Maximal-child coloring pays the
variance increment \(CL^2/g^2\), with no volume term.

Finally, the actual quartic amplitudes must be retained. The existing
relative conditional-mean estimate BO4 and conditional-noise estimate
CN5 pay squared \(L^2\) cost \(C/g\) in the same source variance units.
The degree-fixed radial insertion bound pays \(C_k/g\) for the moment
comparison. Thus, before optimization, the variance/coupling ledger is
\[
 C\{N/L+L^2/g^2+g^{-1}\},
 \tag{RP30}
\]
and the \(2k\)-moment ledger is
\[
 C_k\{\psi_k(N/L)+L^2/g^2+g^{-1}\},
 \qquad \psi_k(t)=t[1+\log(1/t)]^{k-1}.
\]
Choose \(L\asymp(Ng^2)^{1/3}\). Then
\(N/L\asymp L^2/g^2\asymp(N/g)^{2/3}\), and
\(g^{-1}\le(N/g)^{2/3}\) for \(N,g\ge1\).
The variance comparison also pays the use of the same infinite
normalizer \(v_R\) at every intermediate step. This proves RP27–RP28
and the stated \(L^2\) coupling.

### Full Schwartz fields and a quantitative Hilbert coupling

Choose the usual fixed positive reference bump \(f_0\), and now define
\[
 v^R_a=E_{R,\rm crit}
       \left(\sum_xf_0(ax)s_x\right)^2,\qquad
 \Psi^R_a(f)=\frac{\sum_xf(ax)s_x}{\sqrt{v^R_a}},
 \quad
 \Psi^g_a(f)=\frac{\sum_xf(ax)\phi_x}{\sqrt{v^R_a}}.
 \tag{RP31}
\]
The reference model here depends on \(g(a)\).
The actual critical homogeneous fields have the same possible full
\(\mathcal S'\) limits, and matching fixed mixed Schwartz moments, whenever
\[
 \boxed{a\,g(a)\longrightarrow\infty.}
 \tag{RP32}
\]
Their normalized laws are tight, and their seminorm moment bounds have
the same \(C\sqrt p\,P(f)\) form as HW/FP.

There is a quantitative full-field version. For \(q_w\ge7/2\), let
\(\mathcal H_{q_w}=\{f:\langle x\rangle^{q_w}f\in H^2(\mathbb R^3)\}\).
The weighted Hilbert construction of session 8 [QF] gives here
\[
 \boxed{
 \|\Psi^g_a-\Psi^R_a\|_{L^2(\mathcal H_{q_w}^*)}
              \le C(a g)^{-1/3}}
 \tag{RP33}
\]
under one full-field coupling, for small \(a\) and large \(ag\).
The replacement of its small parameter is justified by RP26–RP30,
not just by a formal change of exponents. In detail, with source scale
\(n\asymp a^{-1}\), RP22 gives the relative pointwise tail
\(G^R(se_1)\le C v_a^R/(s n^5)\). The weighted-source boundary squared
cost is \(C/(aL)\), the finite thermal squared cost is \(CL^2/g^2\),
and the amplitude squared cost is \(C/g\). Take
\(L\asymp(g^2/a)^{1/3}\) and truncate the source at \(N=L/2\).
The weighted tail has \(L^2\) norm at most \(C(aL)^{3-q_w}\), which
is at most \(C(ag)^{-1/3}\). The first two squared costs are
\(C(ag)^{-2/3}\), and \(g^{-1}\) is smaller. This proves RP33 using
the same actual coloring and radial gluing steps as QF.
Gaussian Hilbert norm envelopes give all fixed moment uniform
integrability and the corresponding \(L^p\) convergence.

The law-only fixed-power transfer also holds: if either of
\[
 c\,a^{3-\Delta}\sum_x\phi_x\delta_{ax},\qquad
 c\,a^{3-\Delta}\sum_xs_x\delta_{ax},
 \qquad c>0,\quad\tfrac12<\Delta<1,
 \tag{RP34}
\]
is tight, Paley–Zygmund forces \(c\,a^{3-\Delta}\sqrt{v_a^R}\) to
be bounded. If either converges in law under RP32, both have the same
law limit and all mixed Schwartz moments converge to the same values.
This repeats the paid FP-H/QF law-only argument with RP28 and the
present reference variance.

**RP32 compares quartic to the resolvent pair family.** It does not
improve the already proved \(a^2g\to\infty\) window comparing quartic
directly to the original nearest-neighbor Ising model. At fixed \(g\),
universality of the critical resolvent pair law with the original model
remains unproved.

## 7. An exact fixed-strength physical-field conversion for the proxy

The Gaussian auxiliary law has an observable relation which the true
quartic model does not yet have. Here \(s_x\) is the latent Ising label
in RP8; it is **not** the sitewise sign of \(z_x\). Under its infinite
critical joint law,
there is the exact realization
\[
 \zeta:=z/\sqrt{\beta_R\lambda_\tau}
     = C_\infty s+(\beta_R\lambda_\tau)^{-1/2}\xi,
 \qquad
 \xi\sim N(0,C_\infty),\quad \xi\ \text{independent of }s.
 \tag{RP35}
\]
One may define this realization directly from the infinite critical
sign law. The Gaussian precision and its exponentially summable inverse
verify the joint local specification. Put
\(Z_\tau=(1-6q_\tau)^{-1}\). The source filter obeys the exact identity
\[
 \boxed{Z_\tau^{-1}C_\infty-I
           =-q_\tau C_\infty(6I-A).}
 \tag{RP36}
\]
Thus the deterministic part of the difference is a discrete Laplacian
of the test source. There is no nonlinear odd-observable projection
left in this proxy.

For fixed Schwartz \(f\), any fixed \(p<\infty\), and the target
normalization,
\[
 \boxed{
 \left\|c a^{3-\Delta}\sum_x f(ax)
             (Z_\tau^{-1}\zeta_x-s_x)\right\|_p
 \le C_{p,f,c}\left[
       q_\tau a^{2-\Delta}
       +(\beta_R\lambda_\tau)^{-1/2}a^{3/2-\Delta}\right].}
 \tag{RP37}
\]
The first term follows from \(|s_x|\le1\),
\(\|C_\infty\|_{\ell^1\to\ell^1}\le Z_\tau\), and
\(\sum_x|(6I-A)f(ax)|\le C_fa^{-1}\).
The second follows from the Gaussian covariance operator bound
\(C_\infty\le Z_\tau I\) on \(\ell^2\).
At each fixed \(g\), both terms vanish for the target exponent range.
The constants can also be chosen uniformly for small \(\tau\), apart
from the displayed coefficients.

This is a full-field statement as well. For any fixed \(\ell>3\), put
\(\mathcal K_\ell=\{f:\langle x\rangle^\ell f\in H^4(\mathbb R^3)\}\).
Point evaluation and second derivatives are bounded in this space.
The deterministic discrete-Laplacian distribution in RP36 has
\(\mathcal K_\ell^*\) norm at most \(Cq_\tau a^{2-\Delta}\), by its
absolutely summable weighted point-evaluation bound. The Gaussian part
has covariance trace at most
\(C(\beta_R\lambda_\tau)^{-1}a^{3-2\Delta}\).
Gaussian Hilbert moments therefore prove RP37 in
\(L^p(\mathcal K_\ell^*)\) under the same coupling.

No field-existence premise is needed to bound this difference. Equality
of all higher limiting moments additionally uses tightness and the
normalized Ising/GHS moment envelope, as in RP34; an \(L^p\) difference
by itself is not substituted for uniform integrability of growing raw
fields.

After the latent signs are summed, the scalar variable
\(\zeta=z/\sqrt{\beta\lambda_\tau}\) has NN physical coupling
\(\beta a_\tau\) and one-site prior
\[
 \rho^{\rm mix}_{\beta,\tau}
   =\tfrac12N(1,(\beta\lambda_\tau)^{-1})
      +\tfrac12N(-1,(\beta\lambda_\tau)^{-1}).
\]
The prior depends on the stated \(\beta\) parameter; this dependence
is retained when defining the family's critical point.
This provides a homogeneous,
local soft reference whose fixed-\(g\) physical/latent-Ising amplitude and
source conversion are exact. It does not identify the sitewise sign of
the Gaussian-mixture field with its latent label. It is a different prior from the quartic
one. RP20 and RP32 are the proved bridges between their critical
families; fixed-\(g\) quartic equivalence is still the retained
infrared-response problem.

### 7.1 Exact physical sources, including the noise translation

Let \(C=C_D\) in a finite auxiliary box, or \(C=C_\infty\) for summable
sources in the infinite critical state. At its fixed temperature write
\(Z_R(t)=E_R e^{t\cdot s}\) and \(Z_\zeta(h)=E e^{h\cdot\zeta}\).
Gaussian integration gives the full identity
\[
 \boxed{
 Z_\zeta(h)=
      \exp\{h^TCh/(2\beta_R\lambda_\tau)\}\,Z_R(Ch),\qquad
 Z_R(t)=
      \exp\{-t^TC^{-1}t/(2\beta_R\lambda_\tau)\}\,
                   Z_\zeta(C^{-1}t).}
 \tag{RP38}
\]
The inverse source map \(C^{-1}=I-q_\tau A\) is local. All fixed
source derivatives are included in this identity.

There is also an exact probability-law version. Let \(P_\zeta^h\) be
the ordinary output tilt by \(e^{h\cdot\zeta}\), and let \(T_v\)
denote translation by \(v\). Observing \(\zeta\) after tilting the
latent Ising law by \(e^{t\cdot s}\), with its original independent
noise retained, gives
\[
 \boxed{
 \mathcal L_{\mu_R^t}(\zeta)
       =T_{-t/(\beta_R\lambda_\tau)}
                    P_\zeta^{\,C^{-1}t}.}
 \tag{RP39}
\]
Indeed the output tilt shifts the Gaussian noise mean by
\((\beta_R\lambda_\tau)^{-1}C(C^{-1}t)\). The displayed translation
removes that shift. Thus the ordinary output tilt is not silently
identified with the source experiment on the retained spins.

This is the correlated-covariance specialization of the elementary
Gaussian source-transport mechanism also recorded concurrently by
session 5 in [gaussian-source-transport.md, GT1–GT8](https://github.com/TheorySwampland/ising-model-cache/blob/118651f2bd7416932da190389cb9a93557bf682c/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/gaussian-source-transport.md).
That opening source argument was read. Here the latent filter and
its inverse come from the explicit critical resolvent comparison
model. No exclusivity claim is made for the Gaussian tilt identity.

## 8. Sources and scope

**Concurrent continuation.** Session 8's
[soft-odd-projection.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/soft-odd-projection.md)
develops a fixed-resolvent-model odd projection and a conversion for
the actual sitewise sign of the Gaussian physical field, beyond RP's
latent-label conversion. Its opening result and model boundary were
read at seventh-batch publication; its proof is a separate author
derivation and is not used in RP1–RP39 or SW. The actual fixed-strength
quartic projection and original-model universality remain distinct.


- **[WE]** Session 6, [weak-even-fk-comparison.md](https://github.com/TheorySwampland/ising-model-cache/blob/756b8757d63a79329b7747cb19a0de676afe130b/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md),
  WE1–WE29. This is a concurrent unit's complete author derivation, not a
  published theorem or independent certification. It was read in full.
- **[ADC]** Aizenman and Duminil-Copin,
  [Marginal triviality of the scaling limits of critical 4D Ising and
  \(\phi^4_4\) models](https://arxiv.org/html/1912.07973v4),
  Section 5 and Appendix A.3. The published sliding theorem is stated
  for NN models. Section 5.1 above verifies the covariance-level
  reflection, transfer-spectrum, and physical infrared inputs needed
  to extend its proof to this specific auxiliary model; no general
  long-range extension is assumed.
- **[QF]** Session 8,
  [quantitative-full-law-coupling.md](https://github.com/TheorySwampland/ising-model-cache/blob/339bf7da1f8b61daac12acbd0fdc34834f2660bb/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quantitative-full-law-coupling.md),
  QF-A and its weighted-tail construction. This concurrent author
  derivation was read in full. Section 6 supplies the changed variance,
  finite-temperature and boundary inputs for the present application.
- **[ADCS]** Aizenman, Duminil-Copin and Sidoravicius,
  [Random currents and continuity of Ising model's spontaneous magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf),
  Proposition 1.3 and Corollary 1.4, together with Theorem 1.2. Its general
  summable-coupling and reflection-positive hypotheses, not just its NN
  example, are used.
- **[RP]** Biskup,
  [Reflection positivity and phase transitions in lattice spin models](https://arxiv.org/abs/math-ph/0610025),
  Sections 5.1–5.2. The elementary positivity proof for RP8 was supplied
  above; Gaussian domination uses the standard reflected-square argument.
- The fourth-batch boundary screen in
  [quartic-boundary-capture.md](quartic-boundary-capture.md) retains its
  precisely identified Phase-1 author-proof dependency. Its degree-free
  finite inequality is the relevant input for a Gaussian auxiliary
  extension; RP alone is not substituted for a separator.

The full original non-Gaussian conformal-limit problem remains open.
The resolvent pair family is an explicit RP comparison model, not the
original NN Ising model and not an established continuum fixed point.

