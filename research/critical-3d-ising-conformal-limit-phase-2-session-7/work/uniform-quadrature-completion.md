# Uniform positive quadrature and physical-field approximation

**Twelfth-batch continuation.** [CH](completion-compactified-hardness.md) uses exact rescaling of Gaussian quadrature to compactify the hardness family, prove relative critical-threshold convergence, and obtain global normalized quartic exponential bounds. [GT](global-completion-transport.md) transports arbitrary completion critical Gibbs states with a single qualitative alphabet cutoff across all hardnesses. This is distinct from the explicit finite-box alphabet windows retained here and in CK.

**Eleventh-batch continuation.** [bond-parameter-comparison.md](bond-parameter-comparison.md), BP29–BP39, uses the uniform centered-radial bounds below to extend the actual FK/Ising comparison to every alphabet order, including \(N=1\), and proves global uniform absolute critical-threshold convergence when combined with CS. [completion-entire-transport.md](completion-entire-transport.md) supplies a qualitative own-critical entire-field diagonal over all critical Gibbs states. Its order cutoff is not the explicit logarithmic finite-box choice below.

**Ninth-batch continuation.** [conditional-completion-transport.md](conditional-completion-transport.md), CK13–CK29, transports the exact conditional amplitude kernels through the sign entropy comparison. The physical full-field window improves to \(n^{5/2}(A/g)^N\to0\), including fixed \(g\), with no scalar projection of the nonlinear mean. CK32–CK37 also construct vanishing-source finite pressure calibrations with alphabet coefficient \(5/2+\zeta\). [completion-critical-threshold.md](completion-critical-threshold.md) separately proves \(\limsup_N\beta_c^{[N]}(g)\le\beta_c(g)\) for every fixed \(g>0\), via a finite supercritical witness. Reverse threshold convergence and an exponential threshold rate remain open.

Date: 2026-10-28, America/Los_Angeles. Eighth exploration batch.
Starting revision: `9d328408537c028a3687382f527a8eb20de97dbd`.
Status: author derivations, not independently reviewed or formally
certified. No literature-priority claim is made.

## 1. What changes in the completion theorem

The exact positive quadrature model in
[reflection-positive-completion.md](reflection-positive-completion.md)
(RC) was controlled at each fixed number of amplitudes. Its proof used
the largest quadrature node to bound exponential moments, so the stated
constants and hardening threshold could depend on that number.

That dependence can be removed. Gaussian quadrature underestimates
every even power of the centered radial fluctuation, and consequently
its positive quadratic exponential. The same amplitude cluster disk
therefore works for **all quadrature orders at once**. With constants
independent of the positive integer \(N\), the complete action error is

\[
 \boxed{\quad
 \|\Delta_{g,N}\|_\kappa\le C(A/g)^N,
 \qquad g\ge g_0>A .\quad}
 \tag{UQ1}
\]

This includes the full bounded complex physical-source action and its
fixed source and coupling derivatives. It is not a finite Taylor
truncation of the model.
It permits \(N\) to grow while \(g\) stays fixed.

A direct analytic partition-function comparison then approximates the
**physical quartic field by the physical finite-amplitude field**.
At any fixed sufficiently large \(g\), an alphabet of size
\(O_g(\log(1/a))\), in an explicitly growing fresh free box at
\(\beta_c(g)\), has the same possible variance-normalized full-field
limits and all mixed Schwartz moments. No projection of the nonlinear
conditional mean onto the sign is needed for this statement.

The completion is still evaluated at the actual quartic critical
coupling. Its own infinite-volume critical point, a fixed-alphabet
universality theorem, and the original Ising conformal limit remain
separate questions.

## 2. A quadrature domination lemma with no node bound

Let \(\nu\) be a probability measure on an interval of the real line,
with all moments finite and positive polynomial Gram matrices. Let
\(Q_N\) be its positive \(N\)-node Gaussian quadrature. If
\(f\in C^{2N}\) on the interval and \(f^{(2N)}\ge0\), then, whenever
the integrals exist,

\[
 Q_N f\le\nu f.
 \tag{UQ2}
\]

Here is the pointwise argument, including the unbounded-interval case.
Let \(H\) be the polynomial of degree at most \(2N-1\) matching
\(f\) and \(f'\) at every quadrature node \(z_j\). For each fixed
real \(x\) in the interval, the ordinary Hermite remainder on the
finite interval containing \(x\) and these nodes gives

\[
 f(x)-H(x)=\frac{f^{(2N)}(\xi_x)}{(2N)!}
                  \prod_{j=1}^N(x-z_j)^2\ge0.
 \tag{UQ3}
\]

No common upper bound on \(\xi_x\) or on the nodes is used. Polynomial
exactness gives \(\nu H=Q_NH=Q_Nf\); integrate the pointwise
inequality. This is the standard Gauss/Hermite remainder mechanism
[DLMF, §3.5(v), equations 3.5.19–3.5.20]. The argument above specifies
the version actually needed here.

For every integer \(m\ge0\), the \(2N\)-th derivative of
\(x^{2m}\) is zero if \(m<N\), and a positive constant times
\(x^{2m-2N}\) otherwise. Thus

\[
 Q_N(x^{2m})\le\nu(x^{2m}),\qquad
 Q_N(e^{b x^2})\le\nu(e^{b x^2})\quad(b\ge0).
 \tag{UQ4}
\]

The exponential assertion also follows by summing the nonnegative even
power series, so it does not require a bounded global derivative of the
exponential. Affine changes of variable commute with the quadrature
construction.

### Applying the lemma to the quartic radial prior

Keep the exact RC1–RC3 model:

\[
 \rho_g(dr)=z_g^{-1}e^{-g(r^2-1)^2}\mathbf1_{r>0}\,dr,
 \qquad t=(8g)^{-1/2},\qquad v=(r-1)/t.
 \tag{UQ5}
\]

Write \(\nu_g\) for the law of \(v\), and \(\widehat Q_{g,N}\)
for its quadrature. The latter is the affine image of the radial
quadrature \(Q_{g,N}\). Its density before normalization is

\[
 \exp\{-v^2/2-tv^3/2-t^2v^4/8\}\mathbf1_{v>-1/t}.
 \tag{UQ6}
\]

For \(t\le1\), its normalizing integral is at least
\(e^{-9/8}\), by restricting to \(0\le v\le1\). On its entire
support,

\[
 v^2/2+tv^3/2+t^2v^4/8
       =(v^2/2)(1+tv/2)^2\ge v^2/8.
 \tag{UQ7}
\]

Consequently there is an absolute finite \(C_*\) such that

\[
 \boxed{\quad
 \sup_{g\ge1/8,\ N\ge1}
    \widehat Q_{g,N}(e^{v^2/16})
 \le\sup_{g\ge1/8}\nu_g(e^{v^2/16})\le C_* .\quad}
 \tag{UQ8}
\]

All fixed polynomial moments with a slightly smaller quadratic
exponential weight are uniformly bounded as well. In particular,
\(\|v\|_p\le C\sqrt p\) for either one-site measure, simultaneously
in \(g,N,p\). This is a statement about the weighted distribution of
the nodes. The smallest node may approach zero and the largest may
diverge as \(N\) grows; neither is replaced by a uniform support bound.

The first moment matches for every \(N\ge1\), including \(N=1\):

\[
 \widehat Q_{g,N}v=\nu_g v=O(t).
 \tag{UQ9}
\]

The last estimate is the one-site Laplace estimate already used in RC.

## 3. One common connected-action disk for every order

Fix maximum graph degree \(D\), complex coupling bound \(B\),
complex physical-source bound \(H\), and support exponent \(\kappa\).
All constants in this section may depend on these fixed quantities,
but not on \(g,N\), the graph size, or the sign record.

For fixed signs set

\[
 K_{xy}=J_{xy}s_xs_y,\qquad
 b_x=s_xh_x+\sum_{y\sim x}K_{xy},\qquad u_x=tv_x.
\]

The complete amplitude correction is the analytic function

\[
 \mathcal A^\rho(\lambda;s,h)
 =\log E_{\rho^{\otimes V}}
   \exp\left\{\lambda\sum_xb_xu_x
              +\lambda^2\sum_{xy}K_{xy}u_xu_y\right\}.
 \tag{UQ10}
\]

For \(\eta=\lambda t\), choose a sufficiently small fixed
\(c>0\). UQ8 gives, for either continuous or quadrature prior,

\[
 |E e^{\eta bv}-1|
 \le |\eta b|E[|v|e^{|\eta b||v|}]\le C|\eta b|<1/2,
 \qquad |\eta|\le c,\quad |b|\le H+DB.
 \tag{UQ11}
\]

The complex one-site tilted measures therefore have uniformly bounded
total variation. For the fixed \(L\) and integers \(0\le k\le D\)
needed in the edge expansion, decreasing \(c\) gives

\[
 \int |v|^k e^{Lc^2v^2}|d\rho_{\eta b}(v)|\le C_k,
 \tag{UQ12}
\]

uniformly in \(N\). Indeed the numerator is bounded by UQ8 after
absorbing the polynomial and the linear exponential into a slightly
larger quadratic exponential; UQ11 bounds the denominator away from
zero. This replaces precisely the node-bound step in RC13.

Expand \(e^{\eta^2K_{xy}v_xv_y}-1\) on the original edge set. The
inequalities

\[
 |e^z-1|\le |z|e^{|z|},\qquad
 |v_xv_y|\le(v_x^2+v_y^2)/2
\]

and UQ12 bound a connected set of \(m\) distinct edges by
\((Bc^2M^2)^m\). The degree bound ensures that each vertex is marked
at most \(D\) times at this stage. The connected-edge count and rooted
cluster bound from RC14–RC16 now apply with exactly the same constants
for every \(N\). Assign supports by the same closed-neighborhood rule
in the two models. They yield

\[
 \sup_{|\lambda|\le c/t}\|\mathcal A^\rho(\lambda)\|_\kappa
                  \le C_0,
 \tag{UQ13}
\]

for both priors, with \(C_0,c\) independent of \(N\). This reuses
the already proved rooted expansion, not a new expansion of the
critical retained-sign partition function.

Every coefficient of \(\lambda^k\) uses one-site moments of total
degree at most \(k\). The two priors match those moments for
\(k<2N\). The assigned coefficients therefore match support by
support, as in RC17. With \(g\) large enough that \(c/t\ge2\),

\[
 \begin{split}
 \|\Delta_{g,N}\|_\kappa
 &\le2C_0\sum_{k\ge2N}(t/c)^k\\
 &\le4C_0(t/c)^{2N}
       =4C_0\left(\frac{1}{8c^2g}\right)^N.
 \end{split}
 \tag{UQ14}
\]

This proves UQ1 with \(A=(8c^2)^{-1}\), after enlarging the common
threshold. The separate correction to the leading Ising action is
still \(O(g^{-1})\), uniformly in \(N\): UQ9 pays its first
coefficient, and the Cauchy tail from degree two pays the rest.

### Complete derivatives and spatial oscillations

Start with slightly enlarged source/coupling domains and support
exponent. Cauchy's formula then bounds every fixed physical-source
jet and every fixed derivative in a bounded homogeneous coupling
parameter by \(C_k(A/g)^N\), with no \(N\)-dependent prefactor.
These are derivatives of the analytic construction, not derivatives
of an unspecified real remainder. One may enlarge \(A,g_0\) once
for any prescribed finite collection of parameter domains and jets.

For example, for the exact conditional physical means, put
\(d_x(s)=m_x^{Q}(s)-m_x^{g}(s)\). Differentiating the support
expansion and then taking a sign oscillation gives

\[
 \sup_x\sum_y e^{\lambda d_G(x,y)}\delta_y d_x
          \le C_\lambda(A/g)^N.
 \tag{UQ15}
\]

This includes every generated interaction and the complete observable
remainder. It does not identify either conditional mean with a scalar
multiple of the sign.

All of RC's exact reflection-positivity assertions survive for every
\(N\). The microscopic model remains a nearest-neighbor scalar
ferromagnet with a positive symmetric one-site measure.

## 4. Consequences for signs, pressure, and one-site noise

Write

\[
 \epsilon_{g,N}=(A/g)^N.
 \tag{UQ16}
\]

The derivations in
[positive-completion-comparison.md](positive-completion-comparison.md)
(PC) use the completion order only through the action/source error.
They consequently give, with constants independent of \(N\),

\[
 D(\mu_Q\Vert\nu_g^{\rm sign})+D(\nu_g^{\rm sign}\Vert\mu_Q)
 \le C\epsilon_{g,N}^2V_{g,D}(\mathbf1_D),
 \qquad
 \|\mu_Q-\nu_g^{\rm sign}\|_{\rm TV}
 \le C\epsilon_{g,N}\sqrt{V_{g,D}(\mathbf1_D)}.
 \tag{UQ17}
\]

Here \(\nu_g^{\rm sign}\) is the quartic sign law; it is different
from the scaled one-site law \(\nu_g\) of section 2. These are
sign-law statements. At the actual quartic critical
coupling in a free box \(D_L\),

\[
 \|\mu_Q-\nu_g^{\rm sign}\|_{\rm TV}\le C\epsilon_{g,N}L^{5/2}.
 \tag{UQ18}
\]

The same replacement in PC22–PC28 gives the normalized physical
pressure comparison

\[
 \left|\frac{\mathcal P_Q(h)}{\mathcal P_g(h)}-1\right|
       \le C\epsilon_{g,N}/h,
 \qquad C\epsilon_{g,N}\le h\le h_0.
 \tag{UQ19}
\]

No smallest-node or largest-node bound enters that argument: its
positive physical-field response lower bound is in the continuous
quartic reference, and its completion mean error is UQ15. Both
statements concern the same physical coupling, not the completion's
own critical point.

At fixed \(g\), the one-site quadratures converge weakly to
\(\rho_g\) and in every fixed moment as \(N\to\infty\).
Indeed UQ8 gives tightness and moment uniform integrability, while
eventual exactness identifies every limiting moment; the quadratic
exponential bound determines the measure. More particularly,

\[
 g\to\infty,\quad N(g)\to\infty
 \quad\Longrightarrow\quad
 \mathcal L_{Q_{g,N(g)}}\bigl(\sqrt{8g}(r-1)\bigr)
                 \Longrightarrow N(0,1),
 \tag{UQ20}
\]

with all fixed moments. There is no rate condition between the two
limits. For each fixed moment the quadrature eventually matches the
continuous one exactly, and UQ8 supplies uniform integrability.
This removes the one-site finite-alphabet noise obstruction of RC's
fixed-\(N\) example when \(N\) is allowed to diverge. It is not a
statement about convergence of an interacting critical field.

## 5. Direct comparison of physical source experiments

Here a somewhat larger volume cost buys a direct physical-field
comparison, without replacing either physical variable by its sign.
Let \(Z_g(h),Z_Q(h)\) be finite-graph partition functions with
normalized symmetric one-site priors. Set

\[
 d=C|V|\epsilon_{g,N}.
 \tag{UQ21}
\]

For every fixed sign record, the complete conditional amplitude action
satisfies \(|\log W_g(s,h)-\log W_Q(s,h)|\le d\) on the fixed
complex source polydisc. Thus

\[
 |Z_Q(h)-Z_g(h)|\le(e^d-1)Z_g(\operatorname{Re}h).
 \tag{UQ22}
\]

To justify the absolute value, use
\(|W_g(s,h)|\le W_g(s,\operatorname{Re}h)\), sum over signs,
and retain the analytic logarithms supplied by the amplitude
expansion. At zero source,
\(e^{-d}\le Z_Q(0)/Z_g(0)\le e^d\). For the normalized entire
source functions \(M_X(h)=Z_X(h)/Z_X(0)\), it follows that

\[
 \boxed{\quad
 |M_Q(h)-M_g(h)|
 \le 2e^d(e^d-1)M_g(\operatorname{Re}h).
 \quad}
 \tag{UQ23}
\]

For real couplings and fields there is also the useful unnormalized
inequality \(W_Q(s,h)\le W_g(s,h)\), for every sign record.
Indeed, with all other radii fixed, the integrand is a positive
constant times \(e^{br_x}\), where \(b\) is real. Its
\(2N\)-th derivative is \(b^{2N}e^{br_x}\ge0\), including
negative \(b\). UQ2 applies to each one-site integral. Replacing
the measures one site at a time proves the inequality on the whole
graph. This orders unnormalized weights; subtracting two logarithms
does not give an ordering of normalized magnetic pressures.

For finitely many physical sources \(u_i\), take
\(h_x(z)=v^{-1/2}\sum_i z_i u_i(x)\), where \(v\) is a chosen
positive reference variance. Suppose the continuous model has

\[
 V_g\left(\sum_i |z_i|\,|u_i|\right)\le C_Tv
 \quad\text{for }|z_i|\le T.
 \tag{UQ24}
\]

Its GHS Gaussian bound controls the right side of UQ23 by a constant
depending on \(T\) and the source envelopes. Whenever the source
polydisc stays inside \(|h_x|\le H\), UQ23 proves uniform complex
source convergence at rate \(O(d)\), for \(d\le1\). Cauchy's
formula gives, for every fixed list of sources,

\[
 \left|E_Q\prod_{i=1}^k\frac{X_{u_i}}{\sqrt v}
       -E_g\prod_{i=1}^k\frac{X_{u_i}}{\sqrt v}\right|
                \le C_k d.
 \tag{UQ25}
\]

Repeated sources, signed sources, and arbitrary fixed mixed derivatives
are included. The characteristic functions converge as well, directly
from UQ23 at imaginary arguments. No GHS inequality for the completion
and no physical total-variation comparison is asserted. Its physical
finite-volume law is discrete and the quartic law is continuous.

## 6. Full critical physical fields, including fixed hardness

Let \(g(a)\ge g_0\) be any function of all sufficiently small real
meshes; it may be constant. Let \(N(a)\ge1\) be integer-valued and
put

\[
 n=\lceil a^{-1}\rceil,\qquad
 e_a=n^3\epsilon_{g(a),N(a)}.
 \tag{UQ26}
\]

Assume \(e_a\to0\), and choose a fresh free box with

\[
 L(a)=\left\lceil n e_a^{-1/6}\right\rceil.
 \tag{UQ27}
\]

At each mesh the completion is the exact RC3 model in \(D_{L(a)}\)
at the **actual** \(\beta_c(g(a))\). Its physical alphabet contains
\(2N(a)\) values. Use a fixed smooth nonnegative bump \(f_0\),
at least one on \([-2,2]^3\), and the infinite critical quartic
variance

\[
 v_a=E_{g(a),\beta_c(g(a))}^{\infty}
       \left(\sum_x f_0(ax)\phi_x\right)^2.
 \tag{UQ28}
\]

The compared fields are

\[
 \Psi_{g,a}=v_a^{-1/2}\sum_{x\in\mathbb Z^3}\phi_x\delta_{ax},
 \qquad
 \Psi_{Q,a}=v_a^{-1/2}\sum_{x\in D_{L(a)}}\phi_x^{Q}\delta_{ax}.
 \tag{UQ29}
\]

**Theorem UQ-F.** Under UQ26–UQ27, both families are tight in
\(\mathcal S'(\mathbb R^3)\); every fixed mixed Schwartz-moment
difference tends to zero; and on any real-mesh sequence on which either
field converges in law, the other converges to the same law. Every
such common limit has variance one at \(f_0\). These conclusions
hold at a fixed sufficiently large \(g\), with growing \(N(a)\).

### Proof: finite sources and the actual critical boundary

The uniform critical quartic bounds used in QB and PC imply that
\(v_a\ge c n^3\). Any fixed compact source is supported in
\(\Lambda_{Kn}\) for fixed \(K\). Positivity, translation
invariance and a finite cover by translates of the reference bump
give UQ24 uniformly at every fixed complex source radius. The physical
source polydisc lies in \(|h_x|\le H\) for all sufficiently small
\(a\).

The finite volume cost is

\[
 d_a\le C\epsilon_{g,N}L^3=O(e_a^{1/2})\to0,
 \qquad n/L=O(e_a^{1/6})\to0.
 \tag{UQ30}
\]

UQ23–UQ25 compare the two finite physical models. QB3, QB5 and
QB23 compare the fresh free quartic box with its own infinite critical
state at the common reference normalization. In particular, for a
fixed finite source vector \(t\), the characteristic-function
difference is bounded by

\[
 C_t\sqrt{n/(L-Kn)}+C_t d_a
                 =O_t(e_a^{1/12}+e_a^{1/2}).
 \tag{UQ31}
\]

The first term is the actual physical Hilbert coupling from QB23,
not an inference from a variance bound alone. Fixed mixed moments
use QB5 for that boundary step and UQ25 for the completion step.
This proves the compact-source conclusions.

### Proof: Schwartz tails and a common tight Hilbert space

Put

\[
 P(f)=\sum_{z\in\mathbb Z^3}
                \sup_{u\in z+[0,1]^3}|f(u)|.
 \tag{UQ32}
\]

As in PC37, each physical unit cube has infinite quartic source
variance at most \(C v_a\), and its intersection with the free
box has no larger variance by GKS. Minkowski and physical GHS give

\[
 \left\|v_a^{-1/2}\sum_{x\in D_L}f(ax)\phi_x\right\|_p
                       \le C\sqrt p\,P(f)
 \tag{UQ33}
\]

for the finite quartic field, as well as the infinite one.
Apply UQ23 with the complex source
\(h_x=z f(ax)/(\sqrt{v_a}P(f))\), \(|z|\le1\), omitting
the vacuous case \(P(f)=0\). Its coordinate modulus is at most
\(1/\sqrt{v_a}\), uniformly in the Schwartz function. UQ33
bounds the continuous normalized source function on this circle by
an absolute constant. Cauchy's formula and UQ30 give, for every fixed
\(p<\infty\),

\[
 \boxed{\quad
 \|\Psi_{X,a}(f)\|_p\le C_p P(f),
 \qquad X\in\{g,Q\},\quad a\text{ sufficiently small}.
 \quad}
 \tag{UQ34}
\]

Using an even integer above \(p\) proves the noninteger cases.
This argument does not require a completion GHS inequality or a
largest-node estimate. It applies to sources meeting the free boundary.
Schwartz cutoffs have \(P((1-\zeta_M)f)\to0\), so UQ34 pays
all spatial tails and all fixed mixed-product tail errors.

For the normalized Hermite functions \(e_\alpha\), the existing
bound \(P(e_\alpha)\le C(1+|\alpha|)^3\) therefore gives

\[
 \sup_{a,X}E\sum_{\alpha\in\mathbb N^3}
       (1+|\alpha|)^{-10}|\Psi_{X,a}(e_\alpha)|^2<\infty.
 \tag{UQ35}
\]

The shell multiplicity is \(O((1+|\alpha|)^2)\), leaving a
summable \(\sum_k(1+k)^{-2}\). The compact embedding
\(\mathscr H_{-5}\hookrightarrow\mathscr H_{-6}\) proves
tightness in a common separable Hilbert space. Compact-source
characteristic functions, the Schwartz tails and uniform higher
moments then identify all possible limits and their mixed moments.
The variance at \(f_0\) tends to one by UQ25 and QB3. This proves
the theorem.

### Explicit alphabet sizes on every real mesh

For any fixed \(\zeta>0\), a valid choice is

\[
 \boxed{\quad
 N(a)=\max\left\{1,
     \left\lceil\frac{(3+\zeta)\log n}
                       {\log(g(a)/A)}\right\rceil\right\}.
 \quad}
 \tag{UQ36}
\]

Then \(e_a\le n^{-\zeta}\). Alternatively choose
\(L=\lceil n^{1+\zeta/6}\rceil\), giving
\(d_a\le Cn^{-\zeta/2}\) and \(n/L\le Cn^{-\zeta/6}\)
without computing the potentially very small \(e_a\).
At fixed \(g\), UQ36 is \(O_g(\log n)\). All definitions are
valid on every small real mesh; no subsequence selects the parameters.

For the previously compared **sign** completion with \(g(a)\to
\infty\), UQ18 also removes the fixed-order restriction in PC-F:
its sufficient condition becomes
\(n^{5/2}(A/g)^{N(a)}\to0\). The physical theorem above pays
\(n^3\) instead, while allowing fixed hardness and retaining the
physical observable exactly.

### Proposed fixed-power normalization

For any deterministic positive normalization \(b(a)\), multiply
UQ29 by \(d_a^{\rm amp}=b(a)\sqrt{v_a}\). If a reference-bump
variable of either resulting family is tight, its normalized variance
bounded below and fourth moment bounded above give a Paley–Zygmund
lower tail. Consequently \(d_a^{\rm amp}\) is bounded. UQ-F
then transfers convergence in law and all mixed moments between the
two physical families at that normalization, whenever either converges.
In particular this applies to a proposed \(ca^{3-\Delta}\).
It does not supply an exponent, a normalization amplitude, uniqueness,
or non-Gaussianity.

## 7. What this does and does not remove

The all-order local approximation no longer has an unspecified
order-dependent threshold. There is now a quantitative family of
finite positive alphabets approximating the actual quartic infrared
field at fixed sufficiently large hardness, with complete source
experiments and exact microscopic reflection positivity retained.

The alphabet and outer volume change with mesh. No fixed finite
model has thereby been placed in the same universality class, and
the completion's own critical-temperature shift is not improved by
taking a finite-volume comparison after the fact. The original
nearest-neighbor Ising bridge still requires its separate SW/HW
window or a genuine fixed-strength universality mechanism.

There is a modest uniformity improvement to the existing threshold
statement. For every \(N\ge2\), UQ1 bounds the difference between
the completion and the entire first-order pair action by
\(Cg^{-2}+C(A/g)^N\le C'g^{-2}\), with the same constants for
all \(N\). Apply the already used WE pair envelopes exactly as in
RC32–RC33. For each fixed finite alphabet the smallest amplitude is
positive and the largest finite, which suffices to identify its sign
and physical susceptibility thresholds; no uniform amplitude bounds
are needed for that identification. Hence

\[
 \boxed{\quad
 \sup_{N\ge2}|\beta_c^{[N]}(g)-\beta_c(g)|\le Cg^{-2},
 \qquad g\ge g_0 .\quad}
 \tag{UQ37}
\]

This removes the order dependence of the old constant and threshold.
It does not replace \(g^{-2}\) by \((A/g)^N\), prove a rate of
critical-temperature convergence as \(N\to\infty\) at fixed \(g\),
or identify either model's scaling law.

The full non-Gaussian conformal-limit target remains open.

## Sources and provenance

- [RC](reflection-positive-completion.md), sections 2–4, supplies the
  exact positive model and the previously proved connected amplitude
  expansion. UQ8 is the new input removing its dependence on the
  quadrature order; the unchanged expansion is reused with that input.
- [PC](positive-completion-comparison.md) supplies the magnetic
  entropy and physical-pressure arguments and the common field
  tightness framework. UQ-F compares physical variables directly,
  instead of using PC's physical-to-sign step.
- [QB](quartic-boundary-capture.md) supplies the actual infinite
  critical quartic boundary estimates and coupling, with its frozen
  Phase-1 reflected-current dependency unchanged in status.
- [DLMF]: NIST Digital Library of Mathematical Functions,
  [§3.5(v), Gauss quadrature](https://dlmf.nist.gov/3.5.v),
  especially equations 3.5.19–3.5.20. Read for the standard
  interpolation remainder. The needed one-sided inequality on the
  unbounded interval is proved explicitly in UQ2–UQ4.

