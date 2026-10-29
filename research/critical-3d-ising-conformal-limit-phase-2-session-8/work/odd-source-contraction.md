# Odd source contraction, complete experiments, and uniform quasilocal projection

Date: 2026-10-29, America/Los_Angeles. Thirteenth exploration batch.
Starting main: 40a552f42f1e9cab3f39244c310d57bcc18f3796.
Status: author derivations using the inherited inputs stated below;
not independently reviewed or formally certified. No priority claim.

## 1. The additional step beyond fixed moments

The actual quartic endpoint functional and physical/own-sign scalar
are established in [CI]. The companion [AO] extends the field
projection to every fixed local odd observable with a subquartic
envelope. That envelope can have infinite real exponential moments
after inserting the observable itself. A separate source estimate
is therefore necessary for complete experiments.

This note proves that estimate for a broad class containing every
bounded local odd observable and every odd observable with uniformly
bounded coordinate derivatives. It also completes bounded quasilocal
observables in a summable coordinate-oscillation norm. Weighted
oscillation balls give uniform results even when the observable
varies with the scale and the lattice site.

The key elementary fact is a sharp conditional color estimate.
A Doob martingale over independent FK colors gives a product of
coshes. Keeping that product, rather than replacing it prematurely
by an exponential of the random cluster variance, permits an exact
comparison with linear magnetic sources.

The conclusions include:

* Gaussian moment and entire source bounds for the stated class.
* Complete finite source replacement by the calibrated physical
  linear source, with total variation of the entire tilted physical
  law and symmetric relative entropy tending to zero.
* Quantitative fixed-support source and field comparisons from the
  new two-ended rate in [QE].
* Uniform bounded-quasilocal projection and source replacement on
  weighted oscillation balls, including deterministic nonstationary
  choices of observables.
* A separate weighted condition that recovers pointwise endpoint
  ratios. Unweighted summable influence does not suffice for those
  ratios; AO gives an explicit counterexample.

Throughout the main statements fix \(g>0\) and the actual critical
nearest-neighbor quartic free state \(\mu\). Write
\(\phi_x=r_xs_x\), \(G(x,y)=\mu(\phi_x\phi_y)\), and
\(K_g=\max(1,M_1^{-1})\), where \(M_j\) are the prior radial
moments. Conditional on radii and FK bonds, the cluster colors are
independent fair signs. This actual Edwards--Sokal representation
and the physical Wick inequality are the adopted [QCP]/[QMC] inputs.
The elementary contraction also applies to the original Ising model
by setting \(r_x=K_g=1\).

## 2. A conditional color lemma

Let \(\epsilon_1,\ldots,\epsilon_m\) be independent fair signs.
Suppose \(F(\epsilon)\) has mean zero and its change when only
coordinate i is flipped has absolute value at most \(2b_i\),
where \(b_i\ge0\) is deterministic on this probability space.
The Doob differences for the ordered color filtration are
\[
 D_i=E[F\mid\epsilon_1,\ldots,\epsilon_i]
       -E[F\mid\epsilon_1,\ldots,\epsilon_{i-1}]
     =\epsilon_i a_i(\epsilon_1,\ldots,\epsilon_{i-1}),
 \qquad |a_i|\le b_i.
 \tag{OSC1}
\]
The bound follows by averaging the coordinate-flip difference
over the unrevealed colors. Since \(F=\sum_iD_i\), conditioning
the last difference and iterating gives the exact upper bound
\[
 \boxed{\quad E e^{tF}\le\prod_{i=1}^m\cosh(t b_i),
                         \qquad t\in\mathbb R.\quad}
 \tag{OSC2}
\]
This argument does not require independence of the differences.
Their predictable amplitudes can depend on all preceding colors.

If P is another centered function with coordinate bounds
\(2c_i\), martingale orthogonality and OSC1 also give
\[
 \boxed{\quad |E(FP)|\le\sum_i b_ic_i.\quad}
 \tag{OSC3}
\]
All three formulas may be conditioned on a complete environment,
with \(b_i,c_i\) depending on that environment. For an odd
function of the physical spins, simultaneous color reversal
makes its conditional color mean zero.

For a finite physical observation set, only finitely many clusters
meet that set, so the displayed proof is directly applicable.
Countable versions follow from finite conditional expectations
and Fatou once the right-hand side has an integrable limit.
The quasilocal statements below can also be obtained entirely
by finite-observable approximation.

## 3. Spin-flip influence contracts to the physical covariance

For a local odd physical observable O, suppose there are
nonnegative finitely supported arrays a,b such that flipping
only the sign of \(\phi_u\) gives
\[
 |O(\phi)-O(\phi^{[u]})|
                  \le2(a_u+b_ur_u).
 \tag{OSC4}
\]
The radii are unchanged in this operation. Examples are:

* If \(|O|\le M\) and O is supported on W, take
  \(a_u=M\mathbf1_{\{u\in W\}}\), \(b_u=0\).
* If O is odd and has coordinate Lipschitz constants \(b_u\),
  take a=0. Flipping \(\phi_u\) changes it by \(2r_u\).
* Linear combinations of these classes retain OSC4.

Flipping all coordinates in the support and using oddness also
shows \(|O|\le\sum_u(a_u+b_ur_u)\). Thus this class has a
fixed linear radial envelope and is contained in CI/AO's
subquartic domain.

Consider any finite collection \(O_j\), with bounds \(a_{j,u}\),
\(b_{j,u}\), and real coefficients \(h_j\). No translation
invariance of the collection is assumed. Flipping cluster C
changes \(F=\sum_jh_jO_j\) by at most twice
\[
 B_C=\sum_{u\in C}(A_u+B_ur_u),\qquad
 A_u=\sum_j|h_j|a_{j,u},\quad
 B_u=\sum_j|h_j|b_{j,u}.
 \tag{OSC5}
\]
Telescoping single-site sign flips pays this estimate even
though the intermediate sign configurations need not respect
the observed open bonds. The observable is defined on physical
spin configurations, so that telescoping is legitimate.

OSC2 and independent cluster coloring now give
\[
 \mu e^{\sum_jh_jO_j}
 \le E_{r,\omega}\prod_C
       \cosh\!\left(\sum_{u\in C}(A_u+B_ur_u)\right)
 =\mu\exp\!\left(\sum_u(A_u+B_ur_u)s_u\right).
 \tag{OSC6}
\]
The product has been kept intact. It is exactly a linear
mixed sign/physical source after averaging its colors.

For completeness, its current comparison retains repeated
source labels. At a vertex of current degree d, a source
multiplicity k has radial factor \(M_d[(A+Br)^k]\).
PR5's downward moment ratio bound gives
\[
 \frac{M_d[(A+Br)^k]}{M_{d+k}}
 =\sum_{j=0}^k\binom kj A^{k-j}B^j
                        \frac{M_{d+j}}{M_{d+k}}
 \le(K_gA+B)^k.
 \tag{OSC7}
\]
Every weight in the even-source current expansion is positive.
Odd total moments vanish. Summing the even exponential series,
then using the physical Wick bound, proves
\[
 \boxed{
 \mu e^{\sum_jh_jO_j}
       \le\mu e^{\sum_uJ_u\phi_u}
       \le\exp\!\left(\frac12\sum_{u,v}J_uG(u,v)J_v\right),
 \qquad J_u=K_gA_u+B_u.}
 \tag{OSC8}
\]
The first source can have arbitrary signs in its coefficients;
their absolute values occur in J. All strengths are allowed.
There is no small-source expansion or truncation of an odd
interaction. Infinite absolutely summable source arrays follow
by finite truncation and the displayed moment bounds.

There is also a spatial covariance version. For odd O,P with
influence arrays (a,b),(c,d), OSC3 conditioned on radii and bonds
has upper bound
\(\sum_C\sum_{u,v\in C}(a_u+b_ur_u)(c_v+d_vr_v)\).
The color identity for two marked sites and OSC7, including
coincident sites, therefore give
\[
 \boxed{
 |\mu(OP)|\le
 \sum_{u,v}(K_ga_u+b_u)(K_gc_v+d_v)G(u,v).}
 \tag{OSC9}
\]
In particular,
\[
 |\mu(O\phi_y)|\le\sum_u(K_ga_u+b_u)G(u,y).
 \tag{OSC10}
\]
These estimates do not require O to be increasing, or its
Walsh coefficients to have one sign.

## 4. Gaussian field bounds and the coefficient norm

Use LD's fixed positive compact reference profile \(f_0\),
\[
 V_R=\mu\left(\sum_xf_0(x/R)\phi_x\right)^2,\quad
 c_R=V_R^{-1/2},\quad
 \Phi_R^O(f)=c_R\sum_xf(x/R)O(\tau_x\phi).
 \tag{OSC11}
\]
Here \(c_R\) denotes only the variance normalization; the
fixed physical/own-sign scalar is denoted \(c_g\) in Section 9.
The inherited bounds are \(V_R\ge c_g'R^{13/3}\) and
\[
 \left\|c_R\sum_x|f(x/R)|\phi_x\right\|_2
       \le C_g\|f\|_{\mathcal H},\qquad
 \|f\|_{\mathcal H}=\|\langle z\rangle^4f\|_{H^2(\mathbb R^3)}.
\]
Set
\[
 \Lambda_g(O;a,b)=\sum_u(K_ga_u+b_u).
 \tag{OSC12}
\]
For translates of one observable, J in OSC8 is the convolution
of \(|h|\) with \(K_ga+b\). Translation invariance and the
triangle inequality in the covariance Hilbert seminorm show
\(\|\sum J_u\phi_u\|_2
\le\Lambda_g\|\sum|h_u|\phi_u\|_2\).
Consequently
\[
 \mu e^{t\Phi_R^O(f)}
       \le e^{C_g t^2\Lambda_g^2\|f\|_{\mathcal H}^2},\qquad
 \|\Phi_R^O(f)\|_p
       \le C_g\sqrt p\,\Lambda_g\|f\|_{\mathcal H},
       \quad p\ge2 .
 \tag{OSC13}
\]
The same estimates hold for deterministic site-dependent
observables if their relative-coordinate influences are
bounded by one common summable array. They also hold for
finite sums of source profiles and observables, with the
corresponding sum of source norms.

CI gives the endpoint coefficient \(\ell(O)\) and the
relative covariance limit. For the single reference profile,
the near/far displacement argument then gives
\(\|\Phi_R^O(f_0)-\ell(O)\Phi_R^\phi(f_0)\|_2\to0\).
Taking the variance in OSC13, with the sharper covariance
seminorm bound preceding it, yields
\[
                         |\ell(O)|\le\Lambda_g(O;a,b).
 \tag{OSC14}
\]
This is a useful norm bound on the actual coefficient, not
an identification with the ordinary mean of a cluster mark.

## 5. Fixed-support arrays and quantitative field projection

Fix W containing 0 and fixed influence arrays a,b supported
on W. At each scale R and each site x choose an arbitrary
deterministic odd function \(O_{R,x}\) of the translated
window, satisfying OSC4 with these same arrays. Put
\[
 \ell_{R,x}=\ell(O_{R,x}),\quad
 Z_R=\ c_R\sum_x
       [O_{R,x}(\tau_x\phi)-\ell_{R,x}\phi_x]\,\delta_{x/R}.
 \tag{OSC15}
\]
The coefficient is evaluated on the local function before
translation. The array need not be stationary, slowly
varying, or independent of R.

The fixed-support linear envelope is common to the entire
class. QE19--QE20 therefore give, for every \(0<\alpha<1/2\),
the uniform relative covariance bound for two residuals at
separation z,
\[
 |\mu[(O-\ell(O)\phi_0)
               (P-\ell(P)\phi_0)\circ\tau_z]|
 \le C_\alpha\,G(z)
       [\log\log(e^e+|z|_\infty)]^{-\alpha}.
 \tag{OSC16}
\]
The constant depends on the fixed g, W, influence arrays,
and the displayed exponent; it is uniform in O,P.
For bounded separations use a fixed moment bound instead.

Let \(\mathcal L_R=\log\log(e^e+R)\). Split the variance
sum at \(L=R^{1/4}\). The near part is at most
\[
 C c_R^2|B_L|\sum_x|f(x/R)|^2
                   \le C\|f\|_{\mathcal H}^2R^{-7/12}.
\]
The far part uses OSC16 and the absolute-coefficient physical
field bound. It follows that
\[
 \mu|Z_R(f)|^2
       \le C_a\|f\|_{\mathcal H}^2\mathcal L_R^{-a},
                         \qquad 0<a<1/2.
 \tag{OSC17}
\]
All constants are uniform in the deterministic observable array.
OSC8 also gives a uniform Gaussian moment envelope for Z_R,
since its residual influence is bounded by a,b plus the
uniformly bounded physical coefficient at the origin.

Use the same three-dimensional Hermite basis as LD/CI,
\(\|u\|_{-6}^2=\sum_\alpha(1+|\alpha|)^{-12}|u(h_\alpha)|^2\).
The bound \(\|h_\alpha\|_{\mathcal H}\le
C(1+|\alpha|)^3\) makes OSC17 summable. Interpolation with
the Gaussian higher-moment envelope proves
\[
 \boxed{
 \sup_{(O_{R,x})}\|Z_R\|_{L^p(\mu;\mathscr H_{-6})}
       \le C_{p,\gamma}\mathcal L_R^{-\gamma},\qquad
 \gamma<\min\{1/4,1/(2p)\},\quad 1\le p<\infty.}
 \tag{OSC18}
\]
The strict exponent reserves absorb the interpolation loss.
AO obtains the same fixed-support rates for its broader
subquartic class with fixed higher moments. The additional
input here is the Gaussian source envelope, needed below.

## 6. Complete finite source experiments and the tilted laws

Choose finitely many profiles \(f_j\) and observable arrays
as above. For a real parameter vector t in a compact set,
let
\[
 A_R(t)=c_R\sum_{j,x}t_jf_j(x/R)O_{j,R,x}(\tau_x\phi),
 \qquad
 B_R(t)=c_R\sum_{j,x}t_jf_j(x/R)\ell_{j,R,x}\phi_x,
 \quad D_R=A_R-B_R.
 \tag{OSC19}
\]
Additional physical linear sources can be included by taking
\(O=\phi_0\), \(\ell(O)=1\). Let
\[
 Z_A=\mu e^{A_R},\quad Z_B=\mu e^{B_R},\qquad
 d\mu_A=Z_A^{-1}e^{A_R}d\mu,\quad
 d\mu_B=Z_B^{-1}e^{B_R}d\mu .
 \tag{OSC20}
\]
Both actions are odd, so \(Z_A,Z_B\ge1\). OSC8 bounds
their exponential moments of every fixed order, uniformly
over the parameter compact and the observable arrays.

The elementary inequality
\(|e^A-e^B|\le|A-B|(e^A+e^B)\) and Cauchy--Schwarz give
\[
 |Z_A-Z_B|+|\log Z_A-\log Z_B|
       +\|\mu_A-\mu_B\|_{\rm TV}
                   \le C_T\|D_R\|_2 .
 \tag{OSC21}
\]
Here total variation compares the **entire physical
configuration laws** under the two finite magnetic
experiments. It is not merely a finite-dimensional field
comparison.

The same argument holds on compact sets of complex source
parameters: dominate by the real parts of the actions and
use OSC8. The generating functions are entire and converge
locally uniformly after the source replacement. Cauchy's
formula gives every fixed mixed source derivative. No
formal truncation in the source strength is used.

Symmetric relative entropy has an especially useful exact
representation. Interpolate \(A_t=B_R+tD_R\), \(0\le t\le1\),
and let \(\mu_t\) be its normalized exponential tilt. Then
\[
 \begin{split}
 J(\mu_A,\mu_B)
 &:=D_{\rm KL}(\mu_A\Vert\mu_B)
                 +D_{\rm KL}(\mu_B\Vert\mu_A)\\
 &=\mu_A(D_R)-\mu_B(D_R)
   =\int_0^1\operatorname{Var}_{\mu_t}(D_R)\,dt .
 \end{split}
 \tag{OSC22}
\]
Differentiation is justified by the entire source envelope.
Since \(\mu e^{A_t}\ge1\) and
\(e^{A_t}\le e^{A_R}+e^{B_R}\),
\[
 J(\mu_A,\mu_B)
       \le\mu[D_R^2(e^{A_R}+e^{B_R})]
       \le C_{\theta,T}[\mu D_R^2]^\theta,
                         \qquad0<\theta<1.
 \tag{OSC23}
\]
For the last inequality, use Hölder with an exponent just
above one on \(D_R^2\), then interpolate its norm between
L2 and an arbitrarily high fixed moment. OSC8 supplies all
the required exponential and higher-moment bounds. The
constant may grow as \(\theta\uparrow1\).

Combining OSC17, OSC21 and OSC23 gives the fixed-support rates
\[
 \boxed{\begin{split}
 \sup_t\bigl(|Z_A-Z_B|+|\log Z_A-\log Z_B|
                       +\|\mu_A-\mu_B\|_{\rm TV}\bigr)
          &\le C_\gamma\mathcal L_R^{-\gamma},
                                      &&\gamma<1/4,\\
 \sup_t J(\mu_A,\mu_B)
          &\le C_a\mathcal L_R^{-a},
                                      &&a<1/2 .
 \end{split}}
 \tag{OSC24}
\]
The corresponding qualitative statements require only
uniform residual L2 convergence and the uniform source
envelopes.

The field comparison also survives these source tilts.
Hölder transfers OSC18 to \(\mu_A,\mu_B\), retaining each
strict exponent range after a reserve. Moreover, for a
physical field U with uniform moments in \(\mathscr H_{-6}\),
a common-density coupling gives
\[
 W_p^{\mathscr H_{-6}}
       (\operatorname{Law}_{\mu_A}U,
                         \operatorname{Law}_{\mu_B}U)^p
 \le C_p\,\mu\!\left[
       \|U\|_{-6}^p
       \left|\frac{e^{A_R}}{Z_A}-\frac{e^{B_R}}{Z_B}\right|
                    \right]\longrightarrow0 .
 \tag{OSC25}
\]
To obtain it, couple the common density identically, and
couple the two residual probabilities using
\(\|u-v\|^p\le2^{p-1}(\|u\|^p+\|v\|^p)\).
Hölder and the exponential bounds pay the last integral.
Combine this with the same-space residual field under
\(\mu_A\) to compare the nonlinear observable field under
its own sources with the calibrated physical field under
the corresponding linear sources.

If all the observables have coefficient zero, \(B_R=0\).
OSC21--OSC25 then say that their complete finite source
experiments are asymptotically invisible even in full
configuration TV and symmetric relative entropy. This is
a nonlinear source consequence of the linear null space;
it does not turn that null space into a multiplicative ideal.

All these qualitative comparisons remain uniform after a
fixed local defect from PR/LD. Its density and inverse
normalizer have every needed fixed moment. Hölder transfers
the source envelopes and residual convergence to that
reference law. Jensen gives a positive lower bound for the
source normalizers using its uniformly bounded first source
moment, even when the local defect breaks spin-flip symmetry.
The interpolation proof OSC22 still applies. Strict fixed-support
rates are retained with an exponent reserve.

## 7. A genuine bounded-quasilocal completion

Let O be a bounded odd, uniformly quasilocal physical function.
Write its full coordinate oscillations and weighted norms as
\[
 \delta_u(O)=
  \sup_{\phi_v=\phi'_v\ (v\ne u)}|O(\phi)-O(\phi')|,
 \qquad
 \Omega_s(O)=\sum_u(1+|u|_\infty)^s\delta_u(O),
                         \qquad s\ge0 .
 \tag{OSC26}
\]
Uniform quasilocality means uniform approximation by finite
cylinder functions. It excludes an unspecified tail-dependent
function with zero single-coordinate oscillations.
The observations in this section may be discontinuous local
functions, including functions of the physical sitewise signs.

Freeze the exterior of \(B_L\) to a fixed configuration and
odd-symmetrize in the remaining variables; call the resulting
finite odd cylinder O_L. Telescoping coordinate replacements,
with uniform quasilocality for the infinite tail, gives
\[
 \|O-O_L\|_\infty\le
            \sum_{|u|_\infty>L}\delta_u(O),\qquad
 \delta_u(O_L)\le\delta_u(O)\mathbf1_{\{|u|\le L\}},
\]
\[
 \delta_u(O-O_L)
       \le\min\{2\delta_u(O),\,2\|O-O_L\|_\infty\}.
 \tag{OSC27}
\]
For O in the physical domain one may freeze to zero; the
odd symmetrization also gives the construction on a pure
sign domain. Values on negligible physical configurations
are fixed as part of the chosen bounded quasilocal version.

If \(\Omega_0(O)<\infty\), dominated summation gives
\(\Omega_0(O-O_L)\to0\).
OSC4 applies with \(a_u=\delta_u(O)/2,b=0\).
The Gaussian and covariance estimates therefore extend to
this completion, and OSC14 shows
\[
 |\ell(P)|\le(K_g/2)\Omega_0(P)
 \quad\hbox{for finite odd cylinders P}.
 \tag{OSC28}
\]
Thus their coefficients have a unique continuous extension:
\[
 \ell(O)=\lim_{L\to\infty}\ell(O_L),\qquad
 \|\Phi_R^O-\ell(O)\Phi_R^\phi\|_{L^p(\mathscr H_{-6})}\to0.
 \tag{OSC29}
\]
First send R to infinity for fixed L, then send L to infinity.
OSC13 controls the tail uniformly in R and in every fixed p.
The same source-envelope argument gives all the qualitative
complete-experiment conclusions of Section 6.
At this level \(\ell(O)\) is a field/continuous-extension
coefficient; a distant point-correlation ratio is not asserted.

There is useful uniformity beyond an individual observable.
For \(s>3\) and fixed M, consider the **whole** class
\[
 \mathcal B_{s,M}
   =\{O:\ O\text{ bounded, odd, uniformly quasilocal},
                              \ \Omega_s(O)\le M\}.
 \tag{OSC30}
\]
For this class OSC27 gives a common tail influence envelope
for \(O-O_L\):
\[
 \delta_u(O-O_L)\le
 \begin{cases}
 2M(1+L)^{-s},& |u|\le L,\\
 2M(1+|u|)^{-s},& |u|>L .
 \end{cases}
\]
Its sum is at most \(C_sM(1+L)^{3-s}\). In particular,
\[
 \boxed{\quad
 \sup_{O\in\mathcal B_{s,M}}\Omega_0(O-O_L)
                 \le C_sM(1+L)^{3-s}\longrightarrow0 .
 \quad}
 \tag{OSC31}
\]
The **common** envelope matters for site-dependent choices.
Its summability, not just an individual norm bound, permits
OSC8 to be applied simultaneously to arbitrary
\(O_{R,x}\in\mathcal B_{s,M}\). Finite truncations are uniformly
bounded finite-window odd functions. Their projection and source
replacement are uniform by QE/OSC18--OSC24. The common tail
envelope then gives
\[
 \boxed{
 \sup_{(O_{R,x})\subset\mathcal B_{s,M}}
 \left\|c_R\sum_x
  [O_{R,x}(\tau_x\phi)-\ell(O_{R,x})\phi_x]\delta_{x/R}
                 \right\|_{L^p(\mathscr H_{-6})}\to0 .}
 \tag{OSC32}
\]
All the complete finite source, tilted-law TV, symmetric
entropy and tilted-field comparisons of Section 6 hold
uniformly for these arrays as well. No stationarity or
regularity of the deterministic x,R dependence is needed.
Their rate is qualitative: the finite-window QE constants
have not been controlled as L grows. OSC31 and the
finite-window error give an explicit two-budget formulation.

Uniformly exponentially localized bounded functions satisfy
OSC30 for every fixed s. This includes a useful class of
nonlinear quasilocal observable families. Showing that an
actual spatial renormalization trajectory enters and stays
inside one such class is a separate strong-law problem.

## 8. Recovering endpoint ratios requires a stronger tail norm

The distinction after OSC29 is real. AO34--AO35 constructs
a bounded sum of sparse remote signs, with summable
oscillations, whose endpoint ratio diverges along the
selected sites. The field coefficient still exists. The
continuous extension must not be confused with a point
correlation limit without a tail estimate.

Here is a sufficient actual-model tail estimate. UD10 with
p=4 and the lower bound \(G(y)\ge c_g(1+|y|)^{-2}\) imply
the global shift inequality
\[
 \boxed{\qquad
 \frac{G(y-u)}{G(y)}
            \le C_g(1+|u|_\infty)^{10}
                 \quad\hbox{for all }u,y\in\mathbb Z^3 .
 \qquad}
 \tag{OSC33}
\]
To prove it, put \(L=1+|u|_\infty\). If
\(|y|_\infty\ge C_gL^5\), join y to y-u by at most 3L
nearest-neighbor steps. Every point stays at radius
comparable to |y|. The relative neighbor gradient is at
most \(C_g\log |y|\,|y|^{-1/4}\); summing logarithms along
the path is uniformly bounded since
\(L\log(C_gL^5)/(C_gL^5)^{1/4}\) is bounded.
If \(|y|<C_gL^5\), use \(G(y-u)\le G(0)\) and the lower
bound for G(y). Increasing the constant handles small L,y.
The exponent ten is convenient, not claimed optimal.

Combining OSC9--OSC10 with OSC33 gives, for bounded odd
quasilocal functions with finite displayed norms,
\[
 \frac{|\mu(O\phi_y)|}{G(y)}
                         \le C_g\Omega_{10}(O),\qquad
 \frac{|\mu(O\,P\circ\tau_y)|}{G(y)}
                         \le C_g\Omega_{10}(O)\Omega_{10}(P).
 \tag{OSC34}
\]
For the second estimate,
\(1+|u-v|\le(1+|u|)(1+|v|)\) pays the two weights.
These bounds first hold for finite cylinders, then pass
by uniform approximation and summable covariance tails.

If \(\Omega_{10}(O),\Omega_{10}(P)<\infty\), OSC27 and
dominated summation imply
\(\Omega_{10}(O-O_L)\to0\), and similarly for P.
The finite-cylinder CI endpoint limits and OSC34 then give
\[
 \boxed{
 \frac{\mu(O\phi_y)}{G(y)}\to\ell(O),\qquad
 \frac{\mu(O\,P\circ\tau_y)}{G(y)}
                          \to\ell(O)\ell(P).}
 \tag{OSC35}
\]
The coefficient is the same as in OSC29.
For the whole class \(\mathcal B_{s,M}\) with \(s>13\),
the common envelope in Section 7 gives the stronger bound
\[
 \sup_{O\in\mathcal B_{s,M}}\Omega_{10}(O-O_L)
                      \le C_sM(1+L)^{13-s}\to0 .
 \tag{OSC36}
\]
Hence the two endpoint limits are uniform over that whole
class and over its pairs. Again no explicit endpoint rate
is assigned without growing-window constants. In particular
fixed uniformly exponentially localized classes have both
the complete field/source projection and the endpoint
interpretation of the same coefficient.

## 9. Quantitative physical/sign and complete-mark consequences

Take O to be the physical sign at one site. It belongs to
OSC4 with \(a_0=1,b=0\). Write
\(\ell_s=\ell(s_0)>0\) and \(c_g=\ell_s^{-1}\).
OSC18 specializes to
\[
 \|\Phi_R^\phi-c_g\Phi_R^s\|_{L^p(\mathscr H_{-6})}
       \le C_{g,p,\gamma}\mathcal L_R^{-\gamma},
                  \qquad
 \gamma<\min\{1/4,1/(2p)\}.
 \tag{OSC37}
\]
Thus CI's qualitative fixed scalar now has a quantitative
whole-field modulus. The complete physical/sign finite
magnetic experiments obey OSC24. The variance normalization
remains actual and common; no power-law exponent is selected.

For the positive product-sech source of SC, let X_R,S_R
be the physical/sign sums, \(V_R^s=\mu S_R^2\), and let
\(m_R,\nu_{R,c}(\{0\})\) be SC's complete-mark quantities.
At the sufficiently large g where that mark is available,
QE's cross and sign two-point ratios, summed by the same
near/far argument, give
\[
 \frac{\mu X_RS_R}{\mu X_R^2}
       =\ell_s+O_g(\mathcal L_R^{-a}),\qquad
 \frac{\mu S_R^2}{\mu X_R^2}
       =\ell_s^2+O_g(\mathcal L_R^{-a}),\quad a<1/2 .
 \tag{OSC38}
\]
Consequently the physical regression coefficient is
\(c_g+O_g(\mathcal L_R^{-a})\). SC4 and SC15 have
polynomially vanishing errors, so SC12--SC15 imply
\[
 \boxed{
 \nu_{R,c_g}(\{0\})\le C_{g,a}\mathcal L_R^{-a},
 \qquad
 |m_R-c_g|\le C_{g,a}\mathcal L_R^{-a},
                         \quad a<1/2 .}
 \tag{OSC39}
\]
The atom bound follows from the residual variance and
SC's exact replacement. The stronger mean bound uses the
two separate ratios in OSC38, rather than only the square
root of that atom. No decay statement for a weak limiting
excess spectral atom or internal cluster-walk ergodicity
is inferred.

## 10. Scope and continuation

The source contraction is a direct conditional-color and
positive-current argument. It controls all finite source
strengths for its influence class. It does not apply to
an arbitrary odd observable with an exponential subquartic
envelope: AO's example has an infinite one-site real MGF
at every nonzero source. The moment and real-source domains
are therefore deliberately different.

The actual physical law is fixed throughout each comparison.
The continuum field itself need not have a unique scaling
limit. The theorem identifies observable experiments at
the same scale and their calibrated linear representatives;
it does not compare different critical priors or different
physical meshes.

All finite-g constants may depend on g. The companion [CQ]
compact-parameter result can be combined with these estimates:
the source constants use bounded prior moment ratios and
physical variance bounds, and the finite-window projection
uses CQ's uniform current limits. This yields the qualitative
compact-family versions with the same fixed influence budgets;
no common quantitative double-log rate is asserted here.

The new bounded-quasilocal norm and its uniform array theorem
give an explicit admissible observable class for further
renormalization work. They do not establish compactness or
contraction of a changing extensive retained interaction.
The thermal/calibration ledger, nonlinear coarse observable,
normalization ratio, and state selection still have to be
controlled along that evolution.

[CI]: quartic-current-limit-identification.md
[AO]: actual-local-odd-projection.md
[QE]: quartic-endpoint-mixing.md
[PR]: pinned-current-physical-response.md
[LD]: local-defect-field-decoupling.md
[UD]: unrestricted-source-decoupling.md
[QCP]: quartic-current-projection.md
[QMC]: quartic-multisource-comparison.md
[SC]: cluster-mark-spectral-constraints.md
[CQ]: compact-quartic-projection.md
