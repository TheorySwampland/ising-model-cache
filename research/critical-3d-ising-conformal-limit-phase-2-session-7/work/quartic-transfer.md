# Uniform source and fourth-defect transfer to the actual soft-spin signs

Date: 2026-10-28 (America/Los_Angeles). Status: author exploration with
complete derivations below; not independently reviewed or a novelty claim.
This note extends [source-matching.md](source-matching.md). It compares a
soft field with **its own sign marginal**. It does not replace that marginal
by the nearest-neighbor critical Ising law and does not prove a positive
macroscopic fourth-defect lower bound.

## 1. Results and scope

**Third-batch continuation.** [boundary-observable-transfer.md](boundary-observable-transfer.md) extends the relative source and fourth-defect bounds to arbitrary finite free graphs of bounded degree whose present edge couplings lie in a fixed interval \(0<j\le J_e\le B\). FK insertion tolerance replaces translation invariance, and the note includes mixed covariance and fourth-cumulant estimates. The translation-invariant results below, which allow \(\beta=0\), retain their original scope.

Fix \(B<\infty\), \(0\le\beta\le B\), and the zero-field double-well model

\[
 d\mu_{\beta,g}(\phi)\ \propto\
 \exp\left\{\beta\sum_{\langle xy\rangle}\phi_x\phi_y
                 -g\sum_x(\phi_x^2-1)^2\right\}d\phi .
 \tag{QT1}
\]

Use either a cubic periodic torus, with side length at least three, or the
translation-invariant infinite-volume free state on \(\mathbb Z^3\).
The estimates also pass to translation-invariant limits of zero-field
periodic measures. The translation-invariance hypothesis is used explicitly
below; these particular relative estimates are not asserted for arbitrary
finite free boxes.

Put \(s_x=\operatorname{sign}\phi_x\). For finitely supported real \(w\), set

\[
 X_w=\sum_xw_x\phi_x,\quad S_w=\sum_xw_xs_x,\quad
 M_w=\mathbb E[X_w\mid s],\quad N_w=X_w-M_w,
\]

\[
 \widetilde w_y=
 \left(1-\frac3{16g}\right)w_y
 +\frac{\beta}{8g}\sum_{x\sim y}w_x,\qquad
 Y_w=S_{\widetilde w}.
 \tag{QT2}
\]

In infinite volume the conclusions extend to \(w\in\ell^1(\mathbb Z^3)\)
by truncation. The sign sums converge uniformly, and the soft sums
converge in every fixed \(L^p\) by the volume-independent single-site
moment bound in [critical-window.md](critical-window.md), Lemma 3.1.
The summable conditional kernels and their uniform moment bounds pass
the other terms through the same limit.

Constants below depend only on \(B\), the dimension, and, when indicated,
the moment order. There is \(g_*<\infty\), independent of volume, source
support, and \(\beta\in[0,B]\), such that for \(g\ge g_*\) and \(p\ge1\),

\[
 \boxed{
 \begin{aligned}
 \|M_w-Y_w\|_p&\le \frac C{g^2}\|S_{|w|}\|_p,\\
 \|M_w-S_w\|_p&\le \frac Cg\|S_{|w|}\|_p .
 \end{aligned}}
 \tag{QT3}
\]

This removes the \(\|w\|_1\) loss in SM5 by using symmetry, association, and
translation invariance. It is a relative bound against the actual sign
observable, not a deterministic pointwise bound.

For every nonzero \(w\ge0\), write \(V=\operatorname{Var}(S_w)\). Then

\[
 \|w\|_2^2\le V,\qquad
 \|S_w\|_p\le C_p\sqrt V,\qquad
 \left|\frac{\operatorname{Var}(X_w)}V-1\right|\le\frac Cg.
 \tag{QT4}
\]

The moment estimate uses the published GHS inequality, transferred to the
quartic model by the Griffiths--Simon construction, in addition to QT3.
There is no assertion here that \(V\) has the target pure-power growth.

Define, for a centered nonconstant random variable,

\[
 {\cal B}(Z)=-\frac{\kappa_4(Z)}{\operatorname{Var}(Z)^2}
       =3-\frac{\mathbb EZ^4}{(\mathbb EZ^2)^2}.
 \tag{QT5}
\]

Uniformly over the same \(w,\beta,g\), volumes, and observation scales,

\[
 \boxed{|{\cal B}(X_w)-{\cal B}(S_w)|\le C/g.}
 \tag{QT6}
\]

The first-order matched source admits the more precise contact ledger

\[
 \begin{aligned}
 \operatorname{Var}(X_w)
   &=\operatorname{Var}(Y_w)+\frac{\|w\|_2^2}{8g}
                                      +O(g^{-2}V),\\
 \kappa_4(X_w)&=\kappa_4(Y_w)+O(g^{-2}V^2).
 \end{aligned}
 \tag{QT7}
\]

In particular the denominator on the left of the following display is
positive for \(g\ge g_*\), after increasing \(g_*\) if needed, and

\[
 \boxed{
 \left|-\frac{\kappa_4(X_w)}
 {(\operatorname{Var}(X_w)-\|w\|_2^2/(8g))^2}
       -{\cal B}(Y_w)\right|\le C/g^2 .}
 \tag{QT8}
\]

Subtracting the explicit covariance contact term in QT8 is a correction
of a statistic. It is not an assertion that an independent Gaussian field
has been subtracted from the original probability space.

## 2. A convex comparison from association and spin-flip symmetry

The following elementary lemma is useful independently of this model.
Let \(\nu\) be a probability law on finitely many signs, invariant under
global sign flip, and associated: increasing real functions have
nonnegative covariance. Let \(F(-s)=-F(s)\). Suppose \(c_i\ge0\) and

\[
 \frac12\sup_{s_{j},\,j\ne i}
       |F(s_i=+1)-F(s_i=-1)|\le c_i .
 \tag{QT9}
\]

Set \(L(s)=\sum_i c_i s_i\). Then, for every convex real function \(\psi\),

\[
 \mathbb E_\nu\psi(F)\le\mathbb E_\nu\psi(L).
 \tag{QT10}
\]

Consequently \(\|F\|_p\le\|L\|_p\) for every \(p\ge1\).

**Proof.** Both \(L+F\) and \(L-F\) are increasing by QT9. Thus
\(A=(L+F)/2\) and \(C=(L-F)/2\) are increasing, odd functions of the signs.
Their joint distribution is associated; each marginal is symmetric.
For bounded \(A,C\), define

\[
 D(u,v)=\mathbb P(A>u,C>v)
                    -\mathbb P(A>u)\mathbb P(C>v)\ge0.
\]

Take an independent pair \(A',C'\) with the same respective marginal
distributions. For a twice differentiable \(f\) on a rectangle containing
their ranges, expand \(f(a,c)\) from its lower-left corner and integrate:

\[
 \mathbb E f(A,C)-\mathbb E f(A',C')
                 =\iint \partial_u\partial_v f(u,v)D(u,v)\,du\,dv.
 \tag{QT11}
\]

The terms depending on only one coordinate cancel. Apply QT11 to
\(f(u,v)=\psi(u+v)\) and \(f(u,v)=\psi(u-v)\). Convexity makes the first
mixed derivative nonnegative and the second nonpositive. Since \(C'\)
is symmetric and independent of \(A'\),

\[
 \mathbb E\psi(A-C)
 \le\mathbb E\psi(A'-C')
 =\mathbb E\psi(A'+C')
 \le\mathbb E\psi(A+C).
\]

Here \(A-C=F\) and \(A+C=L\). Smooth convex approximation proves the
statement for every convex \(\psi\), including \(|\cdot|^p\). This proof
does not require \(F\) itself to be increasing. It also proves the version
for quasilocal functions of countably many signs with summable oscillation
bounds, by uniform approximation; all the functions just constructed are
bounded and continuous in that case.

For QT1, the soft measure satisfies the FKG inequality. This is stated
for the quartic model in [GPPS], Proposition B.1. Alternatively its lattice
condition follows directly because mixed second derivatives of its
log-density are \(J_{xy}\ge0\); the one-site potential cancels from the
lattice condition. The increasing map \(\phi\mapsto\operatorname{sign}\phi\)
preserves association. Zero field and free or periodic boundary conditions
give global sign-flip symmetry. Both properties pass to the stated
infinite-volume limits.

## 3. The local remainder has a summable sign-oscillation kernel

SM8--SM11 give the exact conditional mean expansion

\[
 m_x(s)=s_x+\frac{-3s_x+2\beta\sum_{y\sim x}s_y}{16g}+r_x(s),
 \qquad r_x(s)=\sum_{S\ni x}\partial_{h_x}{\cal R}_{g,S}(s;0).
 \tag{QT12}
\]

The support-assigned terms are holomorphic in the source polydisc of
SM8. Cauchy's formula bounds
\(\|\partial_{h_x}{\cal R}_{g,S}\|_\infty\le
C\sup_{|h|\le2}\|{\cal R}_{g,S}(h)\|_\infty\).
Changing sign \(s_y\) has no effect when \(y\notin S\). Therefore the
coordinate half-oscillation of the complete remainder obeys

\[
 \delta_y r_x:=
 \tfrac12\sup_{s_{\ne y}}|r_x(s_y=+1)-r_x(s_y=-1)|
 \le C\sum_{S\ni x,y}\sup_{|h|\le2}\|{\cal R}_{g,S}(h)\|_\infty,
\]

\[
 \sup_x\sum_y\delta_y r_x\le C/g^2.
 \tag{QT13}
\]

The last step absorbs \(|S|\) in the exponential support weight of SM8.
Connected supports also give an exponentially summable spatial tail.
The cluster construction can be assigned supports equivariantly under
translations, as can its finite-torus version. Equivalently the exact
conditional mean is translation covariant. Hence

\[
 k(z):=\delta_z r_0,\qquad \delta_y r_x=k(y-x),
              \qquad \|k\|_1\le C/g^2 .
 \tag{QT14}
\]

The whole \(r_x\) is odd: the conditional amplitude law at \(-s\) is the
global reflection of the law at \(s\), and the explicit linear terms in
QT12 are odd.

For \(R_w=\sum_xw_xr_x(s)\), QT9 holds with
\(c_y=\sum_x|w_x|k(y-x)\). QT10 and translation invariance imply

\[
 \|R_w\|_p
 \le\left\|\sum_y c_ys_y\right\|_p
 \le\sum_z k(z)\left\|\sum_x|w_x|s_{x+z}\right\|_p
 =\|k\|_1\|S_{|w|}\|_p.
 \tag{QT15}
\]

This proves the first line of QT3. The same convex comparison gives
\(\|S_w\|_p\le\|S_{|w|}\|_p\). Applying this fact, translation invariance,
and the triangle inequality to the explicit linear correction in QT12
proves the second line, for example with coefficient
\((3+12B)/(16g)+C/g^2\) in dimension three.

This argument needs no summability of the sign two-point function and is
therefore compatible with criticality. It pays for the observable
remainder, not the perturbation of the sign law itself.

## 4. Uniform moments relative to the sign variance

Let \(w\ge0\). Association and symmetry give
\(\mathbb E s_xs_y\ge0\), whence
\(V=\mathbb ES_w^2\ge\sum_xw_x^2\).

The GHS inequality for finite ferromagnetic Ising systems is [L],
equation (1.8) and the theorem in Section 2. The Griffiths--Simon moment
convergence in [GPPS], Proposition 3.24, transfers it to the quartic model
at every nonnegative source \(tw\), \(t\ge0\). Indeed the approximating
Ising block spins have positive coefficients, so their directional third
cumulants are nonpositive. The moment convergence passes the finite
cumulant expression to the limit.

If \(W(t)=\log\mathbb E e^{tX_w}\), this gives
\(W'''(t)\le0\) for \(t\ge0\). Since \(W(0)=W'(0)=0\), integration gives

\[
 W(t)\le \tfrac12 t^2\operatorname{Var}(X_w)
                   \quad(t\in\mathbb R).
 \tag{QT16}
\]

Negative \(t\) follows by symmetry. Chernoff's bound and tail integration
therefore imply

\[
 \|X_w\|_p\le C_p\sqrt{\operatorname{Var}(X_w)}.
 \tag{QT17}
\]

For \(p=4\) the sharper
\(\mathbb EX_w^4\le3\operatorname{Var}(X_w)^2\) follows by differentiating
the inequality \(W'''(t)\le0\) from the right at zero, where \(W'''(0)=0\).
All derivatives exist for finite volume. These conclusions pass to the
free state: for a fixed local source, volume-independent single-site
moments bound its variances, and QT16 at \(2t\) gives uniform integrability
when passing its moment-generating function to the limit.

By SM2, with \(Q_w(s)=\mathbb E[N_w^2\mid s]\),

\[
 0\le \mathbb E Q_w
 \le Cg^{-1}\|w\|_2^2\le Cg^{-1}V.
 \tag{QT18}
\]

Let \(\eta_g=C/g\), the coefficient in the second line of QT3. Then
\((1-\eta_g)\sqrt V\le\|M_w\|_2\le(1+\eta_g)\sqrt V\), and the orthogonal
conditional-mean decomposition gives

\[
 (1-\eta_g)^2V
 \le\operatorname{Var}(X_w)
 =\operatorname{Var}(M_w)+\mathbb E Q_w
 \le(1+\eta_g)^2V+Cg^{-1}V.
 \tag{QT19}
\]

Increase \(g_*\) until \(\eta_g\le1/2\). Conditional Jensen and QT3 imply

\[
 (1-\eta_g)\|S_w\|_p
 \le\|M_w\|_p\le\|X_w\|_p.
 \tag{QT20}
\]

Combining QT17, QT19, and QT20 proves every assertion in QT4.
This obtains the required variance-normalized higher-moment bound rather
than adding it as an extra hypothesis. The variance itself remains an
uncontrolled function of the macroscopic scale.

## 5. Conditional cumulants and the contact cancellation

This section initially works on every finite bounded-degree graph and
every real \(w\); it needs no translation invariance or association.
Let

\[
 a_w=\|w\|_2^2,\qquad b_w=\|w\|_\infty,\qquad q_0=a_w/(8g).
\]

For \(k\ge3\), let \(K_{k,w}(s)\) be the \(k\)-th conditional cumulant of
\(N_w\). The explicit source part of SM9 is quadratic, so all such
cumulants come from \(R_s(h)=\sum_S{\cal R}_{g,S}(s;h)\). Cauchy's formula,
the support of each summand, and SM8 imply

\[
 |Q_w(s)-q_0|\le Cg^{-2}a_w,\qquad
 |K_{k,w}(s)|\le C_k g^{-2}a_w b_w^{\,k-2}.
 \tag{QT21}
\]

For completeness, an individual \(k\)-th directional derivative is
bounded by \(C_k\|{\cal R}_{g,S}\|(\sum_{x\in S}|w_x|)^k\). Use

\[
 \left(\sum_{x\in S}|w_x|\right)^k
 \le |S|^{k-1}b_w^{\,k-2}\sum_{x\in S}w_x^2
\]

and absorb \(|S|^{k-1}\) in the exponential weight before summing over the
anchored coordinate \(x\). This is why QT21 has no volume factor.
For \(k=2\), the same argument applied to the remainder and the explicit
quadratic term gives the first assertion. Centering affects no cumulant
of order two or greater.

One immediate improvement over the bounded-tilt estimate SM4 at fourth
order is

\[
 \mathbb E[N_w^4\mid s]
       =3Q_w(s)^2+K_{4,w}(s)
       \le Cg^{-2}a_w^2,\qquad
 \|N_w\|_4\le Cg^{-1/2}\|w\|_2.
 \tag{QT22}
\]

Here \(b_w^2\le a_w\). In particular no source-size term independent of
\(g\) is needed for this fixed fourth moment. More generally, for any even
\(q\ge4\), the moment--cumulant partition formula and QT21 give
\(\|N_w\|_q\le C_q g^{-2/q}\|w\|_2\): each partition has no singleton,
a two-element block costs \(g^{-1}\), a larger block costs \(g^{-2}\),
and the product has at least \(g^{-2}\) overall. This coarse all-order
bound suffices for convergence as \(g\to\infty\); no optimal high-order
power is asserted.

All fields here are centered at zero source. Conditional expansion of
\((M_w+N_w)^4\), followed by subtraction of three squared variances, gives
the exact identity

\[
 \begin{aligned}
 \kappa_4(X_w)-\kappa_4(M_w)
 ={}&6\operatorname{Cov}(M_w^2,Q_w)
       +4\mathbb E[M_wK_{3,w}]\\
    &+\mathbb E K_{4,w}
       +3\operatorname{Var}(Q_w).
 \end{aligned}
 \tag{QT23}
\]

Let \(V_M=\mathbb EM_w^2\), \(\delta=Cg^{-2}a_w\). Since the constant
part \(q_0\) cancels in the covariance and variance,

\[
 \begin{aligned}
 |\kappa_4(X_w)-\kappa_4(M_w)|
 \le{}&12\delta V_M
  + Cg^{-2}a_w b_w\sqrt{V_M}\\
 &+Cg^{-2}a_w b_w^2+3\delta^2.
 \end{aligned}
 \tag{QT24}
\]

The first term uses \(|Q_w-\mathbb EQ_w|\le2\delta\); the second uses
Cauchy--Schwarz. The last uses
\(\operatorname{Var}(Q_w)\le\delta^2\).
The order \(g^{-1}\) conditional Gaussian variance therefore makes no
order \(g^{-1}\) contribution to the *unnormalized* fourth cumulant.

The conditional identities extend to the infinite-volume setting through
the same quasilocal conditional-mean construction and uniform conditional
moment bounds as SM8--SM14. One may first fix finite support \(w\), pass
finite-box joint expectations against local sign functions, and then
approximate the quasilocal conditional functions uniformly.

## 6. Proof of the Binder estimates

Return to \(w\ge0\) and the translation-invariant setting. By QT4 and
QT19, \(a_w\le V\), \(b_w\le\sqrt V\), and \(V_M\le CV\). Thus QT24 gives

\[
 |\kappa_4(X_w)-\kappa_4(M_w)|\le Cg^{-2}V^2.
 \tag{QT25}
\]

By QT3 and QT4, \(\|M_w-Y_w\|_p\le C_p g^{-2}\sqrt V\), while
\(\|M_w\|_p+\|Y_w\|_p\le C_p\sqrt V\). Telescoping the second and fourth
powers and applying Hölder therefore gives

\[
 |\mathbb EM_w^2-\mathbb EY_w^2|\le Cg^{-2}V,\qquad
 |\mathbb EM_w^4-\mathbb EY_w^4|\le Cg^{-2}V^2.
 \tag{QT26}
\]

Combining QT18, QT21, QT25, and QT26 proves QT7. Moreover
\(\operatorname{Var}(Y_w)\asymp V\) uniformly: its difference from \(S_w\)
has \(L^2\) norm at most \(C g^{-1}\sqrt V\), by the explicit source map.
Its normalized fourth moment is bounded by QT4 and the same triangle
inequality. Division in QT7 is therefore stable, proving QT8.

Using the second rather than the first line of QT3 in QT26 gives
errors \(O(g^{-1}V)\), \(O(g^{-1}V^2)\) relative to \(S_w\). Combining
these with QT25 and QT19 proves QT6.

For reference, QT7 can also be written

\[
 {\cal B}(X_w)=
 {\cal B}(Y_w)
 \left(\frac{\operatorname{Var}(Y_w)}
 {\operatorname{Var}(Y_w)+a_w/(8g)}\right)^2+O(g^{-2}).
 \tag{QT27}
\]

This displays the leading dilution of a fourth defect by the amplitude
contact variance. It remains valid when the defect is zero; no division
by \(\kappa_4\) has been performed.

## 7. Improved joint windows for physical sources

For every real \(w\), QT3 and SM4 give

\[
 \begin{aligned}
 \|X_w-S_w\|_p
 &\le \frac Cg\|S_{|w|}\|_p
       +C_p\left(\frac{\|w\|_2}{\sqrt g}+\|w\|_\infty\right),\\
 \|X_w-Y_w\|_p
 &\le \frac C{g^2}\|S_{|w|}\|_p
       +C_p\left(\frac{\|w\|_2}{\sqrt g}+\|w\|_\infty\right).
 \end{aligned}
 \tag{QT28}
\]

Let \(w_{a,x}=c\,a^{3-\Delta}f(ax)\), \(\Delta\in(1/2,1)\), with \(f\)
Schwartz. Choose a nonnegative Schwartz envelope \(F\ge|f|\), and let
\(W_{a,x}=c\,a^{3-\Delta}F(ax)\). Such an envelope exists: cover successive
unit annuli by smooth nonnegative cutoffs with bounded derivatives and
choose positive rapidly decreasing coefficients dominating the suprema
of \(|f|\) on the adjoining annuli. This construction preserves all
Schwartz seminorms.

Assume, for this envelope and the family under consideration, that either
\(\operatorname{Var}(S_{W_a})\) or
\(\operatorname{Var}(X_{W_a})\) is uniformly bounded. These two alternatives
are equivalent up to a uniform constant by QT19. QT4 then gives all fixed
moments of \(S_{W_a}\) uniformly bounded. Association, QT10, and
nonnegativity of the sign covariance imply the same control needed for
\(S_{|w_a|}\).

Since \(\|w_a\|_2=O(a^{3/2-\Delta})\) and
\(\|w_a\|_\infty=O(a^{3-\Delta})\), QT28 proves

\[
 \boxed{\|X_{w_a}-S_{w_a}\|_p\longrightarrow0,\qquad
        \|X_{w_a}-Y_{w_a}\|_p\longrightarrow0}
 \tag{QT29}
\]

for **every** joint choice \(g(a)\to\infty\), with no lower growth rate
relative to \(a^{-1}\), provided the stated variance bound holds.
The same statement applies to any fixed list of real test functions,
using one common nonnegative Schwartz envelope. Hölder and telescoping
then transfer every fixed mixed moment, because the just-derived moment
bounds give uniform integrability.

For the raw Binder statistic, QT6 is stronger in a different respect:
it needs no field-scale variance bound and no chosen anomalous exponent.
Along arbitrary nonnegative sources and arbitrary \(g\to\infty\),
the soft and own-sign Binder statistics differ by \(o(1)\), even when
the support and variance diverge.

These improvements supersede the *sufficient source windows* SM16--SM17
in the symmetric translation-invariant setting with the stated variance
control. They do not invalidate SM16--SM17 on general finite graphs,
where neither symmetry-based moment comparison plus translations nor a
field-scale variance bound was used.

## 8. What remains and why this does not close universality

The sign law in every formula is the exact pushforward of
\(\mu_{\beta,g}\). It contains the complete action correction LE23 and
the higher interactions in LE4. QT6 is therefore a uniform transfer
between two observables of the *same* soft model. It cannot be applied
as a comparison with the Ising law at \(\beta_c^{\rm Ising}\).

No positive macroscopic lower bound on \({\cal B}(X_w)\) or
\({\cal B}(S_w)\) is produced. If a lower bound \(b>0\) is supplied for
either one uniformly on a common infrared family, QT6 transfers at least
\(b-C/g\) to the other. Establishing that input, controlling the response
of the sign law to its complete local perturbation, and proving the
correct variance normalization remain separate problems.

For fixed \(g\), the leading amplitude noise vanishes under the target
smearing because its \(\ell^2\) source norm tends to zero. The nonlinear
conditional mean still differs from the linear matched sign observable
by a relative \(O(g^{-2})\), which this note does not force to disappear
as the observation scale grows at fixed \(g\). Consequently no
fixed-\(g\) infrared identification or full conformal limit is inferred.

## Sources

- [GPPS] T. Gunaratnam, C. Panagiotis, R. Panis, F. Severo, *Random tangled
  currents for \(\varphi^4\): translation invariant Gibbs measures and
  continuity of the phase transition*,
  [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2),
  Proposition B.1 (FKG) and Proposition 3.24 (Griffiths--Simon convergence
  of all finite-volume moments at nonnegative sources). Only these
  statements are used here.
- [L] J. L. Lebowitz, *GHS and other inequalities*, Communications in
  Mathematical Physics **35** (1974), 87--92,
  [author-hosted PDF](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf).
  Equation (1.8) and the theorem in Section 2 give the finite Ising GHS
  inequality. Its transfer and the integrations needed here are
  spelled out in Section 4.
- [source-matching.md](source-matching.md), SM8--SM14: author derivations
  of the holomorphic amplitude interaction, conditional means and
  covariance, and bounded-tilt conditional noise.
- [local-effective-action.md](local-effective-action.md), LE3--LE4 and
  LE13--LE22: the complete local amplitude expansion, including its
  translation-covariant connected-cluster construction.

The convex comparison QT10, the summable oscillation application, and the
conditional-cumulant transfer ledger are derived in this note rather than
imported as unverified external assertions.
