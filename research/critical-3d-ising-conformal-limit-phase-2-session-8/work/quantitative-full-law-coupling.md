# A quantitative coupling of the actual full critical fields

Date: 2026-10-28 (America/Los_Angeles). Fourth direction-8 exploration batch, from
main `25ae21286e9a5065ea943f6226ae63ccbe300daf`. The complete unit
ENTRY.md and current status were reread. This is an author derivation,
not an independent review, formal certificate, or literature-priority claim.

## 1. Result and relation to the existing hardening bridge

Session 7 has already proved an actual homogeneous critical comparison
in the window \(a^2g\to\infty\), including all variance-normalized
Schwartz moments and agreement of possible field laws [HW, HW-A--HW-C].
Its full Hilbert-norm coupling without a target-variance premise used a
faster superalgebraic band [HW, HW-D]. The bridge and its reflected
boundary mechanism are inherited results, not new claims of this note.

Here the same free-box couplings give a **quantitative, source-independent
coupling in one fixed Hilbert space throughout the original window**.
The improvement comes from measuring the boundary error against one
fixed physical unit-scale variance before truncating the weighted field.
The total mass of the weighted source is bounded independently of the
truncation radius. Consequently the boundary cost need not acquire that
radius as a factor.

Let \(\mu_I\) be the specified infinite-volume critical nearest-neighbor
Ising free state, and let \(\mu_g\) be the homogeneous quartic free state
at its own critical coupling \(\beta_g=\beta_c(g)\), with potential
\(g(\phi^2-1)^2\). Choose once and for all a nonnegative
\(f_0\in C_c^\infty(\mathbb R^3)\) with \(f_0\ge1\) on
\([-2,2]^3\). Write
\[
 v_a=E_{\mu_I}\left(\sum_x f_0(ax)\sigma_x\right)^2,
 \qquad d_a=c_a\sqrt{v_a},\qquad \tau=a^2g,
 \tag{QF1}
\]
where \(c_a>0\) is any deterministic common normalization. Define
\[
 \Phi_{a,I}=c_a\sum_x\sigma_x\delta_{ax},\qquad
 \Phi_{a,g}=c_a\sum_x\phi_x\delta_{ax},\qquad
 \Phi_{a,g}^{\rm s}=c_a\sum_x\operatorname{sign}(\phi_x)\delta_{ax}.
 \tag{QF2}
\]
The last field is the exact own-sign pushforward of the second.

For fixed \(q\ge7/2\), put
\[
 \mathcal H_q=
 \{f:\langle z\rangle^qf\in H^2(\mathbb R^3)\},\qquad
 \|f\|_{\mathcal H_q}=\|\langle z\rangle^qf\|_{H^2},
 \qquad \omega_q(z)=\langle z\rangle^{-q}.
 \tag{QF3}
\]
Its dual norm is \(\|T\|_{\mathcal H_q^*}=\|\omega_qT\|_{H^{-2}}\).
In particular \(q=4\) is exactly the source space \(\mathcal H_0\)
of [NF, NF15].

**Theorem QF-A.** There are fixed \(a_0,g_0,\tau_0>0\) and constants
depending only on \(q,f_0\) and the adopted model bounds such that, for
\(0<a\le a_0\), \(g\ge g_0\), and \(\tau\ge\tau_0\), the two actual
infinite-volume configurations admit a coupling, chosen before any
test function, for which
\[
 \boxed{
 \max_{Y\in\{\Phi_{a,g},\Phi_{a,g}^{\rm s}\}}
 \|Y-\Phi_{a,I}\|_{L^2(\mathcal H_q^*)}
 \le C_q d_a\tau^{-1/6}.}
 \tag{QF4}
\]
The same coupling works for every test in \(\mathcal H_q\), every fixed
moment order, and every common scalar normalization \(c_a\). Moreover
all three marginal fields have a uniform Hilbert-valued Gaussian
envelope at scale \(d_a\):
\[
 \max_{Y\in\{\Phi_{a,I},\Phi_{a,g},\Phi_{a,g}^{\rm s}\}}
 E\exp\!\left(c_q\|Y\|_{\mathcal H_q^*}^2/d_a^2\right)
 \le C_q.
 \tag{QF5}
\]
The physical-to-own-sign term itself satisfies
\[
 \|\Phi_{a,g}-\Phi_{a,g}^{\rm s}\|_{L^2(\mathcal H_q^*)}
 \le C_q d_a g^{-1/2}.
 \tag{QF6}
\]

At pressure normalization \(c_a=b_a=P_I^{-1}(a^3)\), the established
original pressure bound makes \(d_a\le C\). Thus QF4 is an unconditional
\(O((a^2g)^{-1/6})\) full-law coupling in that normalization. At original
variance normalization \(c_a=v_a^{-1/2}\), it has the same rate with
\(d_a=1\). No power law for \(v_a\) or non-Gaussian limit is assumed.

## 2. Exact inherited inputs and their scope

All session-7 inputs below are read at the snapshot named above.

1. **Critical free-box capture.** [QB, QB13--QB16, QB23] gives, for
   \(u\ge0\) supported in \(\Lambda_N\), \(L\ge2N\), and
   Hilbert vectors \(\|h_x\|\le u_x\), a coupling of the full critical
   quartic law with its fresh free-box law on \(D_L\) such that
   \[
    E\left\|\sum_xh_x(\phi_x-\phi_x^{(L)})\right\|^2
    \le V_g(u)-V_{g,L}(u)
    \le12\left(\sum_xu_x\right)^2
           G_g\bigl(2(L-N)e_1\bigr).
    \tag{QF7}
   \]
   The same holds for the critical Ising law. The constants in the
   accompanying sliding-scale bound
   \(\chi_s(g)\le K(s/r)^2\chi_r(g)\) and MMS bound are uniform for
   large \(g\). These results use the finite reflected current
   inequality inherited from the Phase-1 record, its degree-independent
   Griffiths--Simon passage, critical uniqueness, and the real-spin
   sliding infrared input, all explicitly identified in [QB]. They
   are adopted with those dependencies. No wired one-arm estimate is
   inserted.

2. **Finite-box middle coupling.** [HW, HW24--HW25], using the exact
   FK sandwich and the \(O(g^{-1})\) critical shift from [BC], gives
   a coupling of the finite soft signs and the finite critical Ising
   spins for which
   \[
    E\left\|\sum_xh_x(s_x^{(L)}-\sigma_x^{(L)})\right\|^2
       \le C(L^2/g)V_{I,L}(u),
    \tag{QF8}
   \]
   provided \(CL^2/g\) is sufficiently small. The coloring uses one
   fixed nonnegative envelope \(u\); it is independent of the eventual
   real test function. It does not assume that the soft FK marginal
   is attractive or that the two middle partitions are ordered.

3. **Physical/own-sign radial comparison on free graphs.** [BO, BO4,
   BO5, BO28] supplies a relative conditional-mean bound, an
   \(O(g^{-1})\) conditional covariance operator, and variance
   comparability. The present edges must lie in a compact positive
   coupling interval. Fresh nearest-neighbor free boxes at \(\beta_g\)
   meet this condition for large \(g\). The complete local-action
   and source-derivative construction of [SM]/[LE] is a dependency of
   this input. Section 4 below proves the needed dimension-independent
   Hilbert extension, rather than assuming a scalar estimate controls
   a whole field norm.

4. **Moment envelopes and the unit-scale variance ratio.** [TM, TM15]
   proves the Hilbert moment bound from nonnegative monomial
   correlations and the positive-source GHS estimate. [HW, HW3]
   applied to \(f_0(a\cdot)\) gives
   \[
    V_g(f_0(a\cdot))/v_a=1+O(\tau^{-1/3}),
    \tag{QF9}
   \]
   after changing constants for the fixed support of \(f_0\).
   Only order two is needed here, so its lower threshold on \(g\)
   is fixed and does not grow with a moment order.

Every infinite-volume law in these statements is the specified
homogeneous critical law. A restricted sample from an infinite FK
graph is never substituted for a fresh free-box distribution.

## 3. Uniform weighted field norms and tails

For \(s>3/2\), Fourier inversion gives the finite, location-independent
norm \(C_s=\|\delta_0\|_{H^{-s}}\). Consequently
\[
 \|\delta_z\|_{\mathcal H_q^*}=C_2\omega_q(z).
 \tag{QF10}
\]
More generally use \(H^s\) in QF3 when needed below.

Let \(Q_z=z+[0,1]^3\), and set
\(P(F)=\sum_z\sup_{Q_z}|F|\). At small real mesh \(a\), the lattice
points in each physical unit cube fit inside a translate of the region
where \(f_0(a\cdot)\ge1\). Positivity, stationarity, and QF9 give
\[
 \left\|c_a\sum_xF(ax)\sigma_x\right\|_2
 +\left\|c_a\sum_xF(ax)\phi_x\right\|_2
 \le C d_aP(F),\qquad F\ge0.
 \tag{QF11}
\]
This is Minkowski over physical unit cubes. It does not use a pointwise
upper estimate on the physical field or a pure-power normalization.
The same upper bound applies to fresh free-box physical variances by
domain monotonicity.

For finitely many Hilbert vectors \(h_x\) with \(\|h_x\|\le u_x\),
expand the \(m\)-th power of the squared norm. Bounding each Gram factor
by \(u_xu_y\), and using the nonnegativity of every even monomial,
gives the inherited estimate
\[
 E\left\|\sum_xh_x\phi_x\right\|^{2m}
 \le E\left(\sum_xu_x\phi_x\right)^{2m}
 \le2^{m+1}m!\,V_g(u)^m.
 \tag{QF12}
\]
The Ising analogue is identical. In particular QF11 with
\(u_x=C_2c_a\omega_q(ax)\), followed by QF12, proves QF5 for the
two physical models whenever \(q>3\).

The omitted tail of either field obeys, for every fixed \(p\ge1\),
\[
 \left\|c_a\sum_{|ax|_\infty>R}
             \phi_x\delta_{ax}\right\|_{L^p(\mathcal H_q^*)}
 \le C_{p,q}d_aR^{3-q},\qquad R\ge2,
 \tag{QF13}
\]
and likewise for Ising. Indeed the positive envelope is
\(C_2c_a\omega_q(ax)1_{\{|ax|_\infty>R\}}\); its physical cube
suprema sum to \(O_q(R^{3-q})\). Apply QF11 and QF12. This is the
field-tail bound that replaces [HW, HW30]'s one-site \(\ell^1\)
estimate with its growing normalization factor.

At each fixed \(a\), absolute summability of the atomic norms and the
uniform one-site moments first define all these countable sums in
\(L^p\). Finite-source truncation then justifies the estimates and
the moment expansions. No formal infinite sum of Gram terms is needed.

## 4. A Hilbert extension of the inherited radial comparison

This small extension is useful because the elementary radial
\(\ell^1\) estimate alone need not be small at variance normalization
throughout \(a^2g\to\infty\).

On a finite free graph write \(s_x=\operatorname{sign}\phi_x\),
\(m_x(s)=E[\phi_x\mid s]\), and split
\[
 A=\sum_xh_x(m_x-s_x),\qquad
 Z=\sum_xh_x(\phi_x-m_x).
 \tag{QF14}
\]
Let \(e_j\) be an orthonormal basis of the finite-dimensional span of
the \(h_x\), and put \(h_{xj}=\langle h_x,e_j\rangle\).
Applying [BO, BO4] at order two to each coordinate gives
\[
 E\|A\|^2
 \le Cg^{-2}\sum_j
       E\left(\sum_x|h_{xj}|s_x\right)^2
 \le Cg^{-2}V_g^{\rm s}(u).
 \tag{QF15}
\]
The final step uses \(E s_xs_y\ge0\) and
\(\sum_j|h_{xj}h_{yj}|\le\|h_x\|\|h_y\|\le u_xu_y\).
Thus there is no factor for the dimension of the Hilbert space.

The conditional covariance operator bound in [BO, BO28]/[SM, SM2]
similarly gives
\[
 E\|Z\|^2\le Cg^{-1}\sum_x\|h_x\|^2
              \le Cg^{-1}\sum_xu_x^2.
 \tag{QF16}
\]
Because \(E[Z\mid s]=0\), the two terms in QF14 are orthogonal in
\(L^2\). Association gives \(V_g^{\rm s}(u)\ge\sum_xu_x^2\), and
[BO, BO5] compares that sign variance with the physical one. Therefore
\[
 \boxed{
 E\left\|\sum_xh_x(\phi_x-s_x)\right\|^2
 \le C\left[g^{-2}V_g^{\rm s}(u)+g^{-1}\sum_xu_x^2\right]
 \le Cg^{-1}V_g(u).}
 \tag{QF17}
\]
This compares two observables of the same soft sample. In particular
it can be imposed after sampling a soft configuration in any other
coupling, without changing that configuration's law.

The full infinite critical version follows by taking the free-volume
limit for finite sources, then truncating the countable source.
The one-site quartic marginal has no atom at zero; hence adjoining its
sign commutes with the finite-dimensional limit. Uniform higher local
moments give the needed uniform integrability. Applying QF17 with the
full atomic envelope and QF11 proves QF6.

For completeness the sign fields have the Gaussian envelope needed in
QF5 too. [BO, BO4] has the same constant at every even order, so its
conditional Jensen argument yields
\[
 (1-C/g)\left\|\sum_xu_xs_x\right\|_{2m}
 \le\left\|\sum_xu_x\phi_x\right\|_{2m}.
 \tag{QF18}
\]
All even sign monomials are nonnegative by the exact cluster-color
representation [BO, BO12]. The Hilbert Gram expansion and QF12 now give
\(\|\sum h_xs_x\|_{2m}\le C\sqrt m\sqrt{V_g(u)}\), with one lower
threshold on \(g\). Expanding the exponential proves QF5 for the sign
field. No GHS inequality for its multispin sign marginal is assumed.

### An elementary radial alternative at pressure normalization

The pressure-normalized part of QF4 does not require QF17's complete
source-expansion dependencies. [CW, Lemma 4.1 and after (4.7)] gives
\[
 E\exp\{g(|\phi_x|-1)^2/16\}\le C
 \tag{QF19}
\]
uniformly in finite free graphs, sites, and the critical free limit.
Let \(u_x=C_2b_a\omega_q(ax)\), \(U=\sum_xu_x\). The radial Hilbert
error is at most \(\sum_xu_x||\phi_x|-1|\). Two applications of
Jensen, first to the square and then to the exponential, give
\[
 E\exp\left\{
  \frac{g\|\Phi_{a,g}-\Phi_{a,g}^{\rm s}\|_{\mathcal H_q^*}^2}
       {16U^2}\right\}\le C.
 \tag{QF20}
\]
This uses no independence of amplitudes. Since
\(U\le C_qb_aa^{-3}\), the radial Gaussian scale is
\[
 r_{a,g}=b_aa^{-3}g^{-1/2}
       \le C a^{1/4}\tau^{-1/2},
 \tag{QF21}
\]
using the inherited \(b_a\le Ca^{9/4}\). It is smaller than the
main \(\tau^{-1/6}\) error throughout the stated window. The same
argument applies in the middle free box. Physical-field QF5 and QF20
also supply the sign-field Gaussian envelope at pressure normalization.

## 5. The sharper boundary estimate for a weighted full field

The following use of the absolute form of QF7 is what improves the
rate over a cutoff-dependent relative variance bound.

Set \(n=\lfloor a^{-1}\rfloor\), so \(n\asymp a^{-1}\). In either
critical model, positivity and \(f_0\ge1\) on \([-2,2]^3\) imply
\[
 V_g(f_0(a\cdot))
 \ge\sum_{x\in\Lambda_n}\sum_{y\in x+\Lambda_n}G_g(x-y)
 =|\Lambda_n|\chi_n(g).
 \tag{QF22}
\]
Here both \(x\) and \(y\) lie in \(\Lambda_{2n}\), where the
two \(f_0\) coefficients are at least one. [QB, QB16] applied with
reference scale \(n\), rather than the source's truncation radius,
therefore gives for \(s\ge n\)
\[
 G_g(se_1)\le C\frac{\chi_n(g)}{s n^2}
            \le C\frac{V_g(f_0(a\cdot))}{s n^5}.
 \tag{QF23}
\]
The same estimate holds for Ising.

Use Hilbert coefficients and their scalar envelope
\[
 h_x=c_a\delta_{ax}1_{\Lambda_N}(x),\qquad
 u_x=C_2c_a\omega_q(ax)1_{\Lambda_N}(x).
 \tag{QF24}
\]
For \(q>3\),
\(\sum_xu_x\le C_qc_aa^{-3}\le C_qc_an^3\), independently of
\(N\). Inserting QF23 into QF7, and using QF9, yields
\[
 \boxed{
 E\left\|c_a\sum_{x\in\Lambda_N}
       (\phi_x-\phi_x^{(L)})\delta_{ax}\right\|_{\mathcal H_q^*}^2
 \le\frac{C_qd_a^2}{a(L-N)},}
 \tag{QF25}
\]
whenever \(L\ge2N\) and \(2(L-N)\ge n\). The Ising analogue has
the same bound. This is a weighted-source consequence of the inherited
boundary inequality, not a stronger reflected screening theorem.

In particular, using \(N/L\) from the relative source bound would
discard useful information here: the reference variance in QF22 stays
at the unit physical scale while the summable source is truncated
farther out.

## 6. Gluing fresh finite boxes to the two actual infinite laws

Choose, with harmless integer rounding,
\[
 L=\left\lceil(g/a)^{1/3}\right\rceil,
 \qquad N=\lfloor L/2\rfloor.
 \tag{QF26}
\]
For \(\tau\) sufficiently large,
\[
 aL\asymp aN\asymp\tau^{1/3},\qquad
 \frac1{a(L-N)}\le C\tau^{-1/3},\qquad
 \frac{L^2}{g}\le C\tau^{-1/3}.
 \tag{QF27}
\]
Thus the finite comparison is inside its required small-response
regime. All constants are uniform over real meshes.

Couple the infinite soft field to a fresh soft field in \(D_L\)
by QF25. Couple that finite soft field to the critical Ising field in
\(D_L\) as follows: use QF8 for the exact finite soft signs and Ising
spins, then sample soft amplitudes with their exact conditional law
given those signs. QF17, free-domain monotonicity, and QF11 bound this
middle comparison by
\[
 \left\|c_a\sum_{x\in\Lambda_N}
    (\phi_x^{(L)}-\sigma_x^{(L)})\delta_{ax}
            \right\|_{L^2(\mathcal H_q^*)}
 \le C_qd_a\left[(L^2/g)^{1/2}+g^{-1/2}\right].
 \tag{QF28}
\]
Finally couple the finite critical Ising field to the infinite critical
Ising field by its version of QF25.

These are couplings of full configurations on their declared domains.
Disintegrating over the shared finite configuration in each adjacent
pair glues them into one joint law, preserving both prescribed infinite
marginals. The resulting configuration coupling is independent of a
source \(f\). The envelope in QF24 and all maximal-child coloring
decisions are unchanged by multiplying \(c_a\) by a positive scalar.

Minkowski, QF25--QF28, and the two tails in QF13 give
\[
 \begin{split}
 \|\Phi_{a,g}-\Phi_{a,I}\|_{L^2(\mathcal H_q^*)}
 &\le C_qd_a\left[
      \tau^{-1/6}+g^{-1/2}+\tau^{-(q-3)/3}\right]\\
 &\le C_qd_a\tau^{-1/6},\qquad q\ge7/2.
 \end{split}
 \tag{QF29}
\]
For the last inequality \(g^{-1/2}=a\tau^{-1/2}\) is smaller than
\(\tau^{-1/6}\). Adjoin the own-sign field deterministically to the
full soft sample and use QF6. This proves the triple-coupling form QF4.
At pressure normalization QF21 can replace each use of QF17 in this
construction, as explained above.

## 7. Higher moments, tightness, and simultaneous observable comparison

Let \(Y\) be either soft field in QF4 and set
\(Z=\|Y-\Phi_{a,I}\|_{\mathcal H_q^*}/d_a\). Under the same coupling,
QF4 and QF5 give
\(EZ^2\le C\tau^{-1/3}\) and
\(P(Z>t)\le C\exp(-ct^2)\). Splitting the tail integral at a
constant times \(\sqrt{1+\log\tau}\), using the second-moment
Markov bound below that point and the Gaussian tail above it, gives
\[
 \boxed{
 \|Y-\Phi_{a,I}\|_{L^p(\mathcal H_q^*)}
 \le C_{p,q}d_a
 \begin{cases}
   \tau^{-1/6},&1\le p\le2,\\
   \tau^{-1/(3p)}(1+\log\tau)^{1/2-1/p},&p>2.
 \end{cases}}
 \tag{QF30}
\]
No new coupling or hardening threshold is selected for different
moment orders.

For fixed \(m\) and \(f_1,\ldots,f_m\in\mathcal H_q\), telescope
the product under that coupling. Cauchy--Schwarz uses QF4 for the one
difference and QF5 for the remaining factors. Consequently
\[
 \left|E\prod_{j=1}^m Y(f_j)
            -E\prod_{j=1}^m\Phi_{a,I}(f_j)\right|
 \le C_{m,q}d_a^m\tau^{-1/6}
                  \prod_{j=1}^m\|f_j\|_{\mathcal H_q}.
 \tag{QF31}
\]
This is a simultaneous bound on whole weighted source balls. It is
not asserted sharper than [HW, HW2]'s compact-source scalar moment rate.

If \(d_a\) is bounded, all three families are tight even in the fixed
space \(\mathcal H_q^*\). Here a bounded second moment in that space
alone would be insufficient. To supply compact containment, choose
\(3<q'<q\) and \(3/2<s<2\). The proof of QF10--QF12 gives a uniform
second moment in
\[
 \mathcal E_{q',s}=\{T:\omega_{q'}T\in H^{-s}\}.
 \tag{QF32}
\]
The inclusion \(\mathcal E_{q',s}\hookrightarrow\mathcal H_q^*\)
is compact. Indeed it is multiplication by
\(\langle z\rangle^{-(q-q')}\) from \(H^{-s}\) to \(H^{-2}\).
Cut it off in space. The cutoff maps are compact by local Rellich
compactness with derivative gain \(2-s>0\), and the omitted multiplier
and its required derivatives tend uniformly to zero. Thus the full
map is an operator-norm limit of compact maps. Markov's inequality
now gives compact containment.

In particular, at bounded \(d_a\), the Hilbert Wasserstein distance
of order two is at most the right side of QF4. Any existing full or
subsequential field-law limit is common to the two models, and QF31
gives all mixed \(\mathcal H_q\), hence Schwartz, moment agreement.
This quantifies a comparison between two models; it supplies no
Cauchy estimate between two observation meshes of one model.

## 8. Pressure, variance, and fixed-power consequences

### 8.1 The original pressure normalization

For \(c_a=b_a=P_I^{-1}(a^3)\), [NF, NF9--NF13] proves
\(b_a^2v_a\le C_{f_0}\), so QF4 becomes
\[
 \max_{Y\in\{\Phi_{a,g},\Phi_{a,g}^{\rm s}\}}
 \|Y-\Phi_{a,I}\|_{L^2(\mathcal H_4^*)}
 \le C\,(a^2g)^{-1/6}.
 \tag{QF33}
\]
This is a comparison of the actual homogeneous laws. It is not the
same-retained-marginal hybrid from [NF]. In particular its squared
field cost is \(O((a^2g)^{-1/3})\), with uniform Gaussian source
envelopes; these are the quantitative inputs for the companion
two-law source-experiment calculation.

### 8.2 Original variance normalization

For \(c_a=v_a^{-1/2}\), QF4 and QF30 hold with \(d_a=1\), without
any extra assumption on \(v_a\). The limiting variance at \(f_0\)
is one whenever a field-law subsequence is taken. The new conclusion
relative to [HW, HW-B] is a rate for an actual full-field coupling in
the same hardening window; existence of a unique or non-Gaussian
limit is not inferred.

### 8.3 Tightness alone supplies the fixed-power variance premise

At \(c_a=c\,a^{3-\Delta}\), \(1/2<\Delta<1\), suppose either
physical field family is tight in \(\mathcal S'\) along the meshes
under consideration, and \(\tau\to\infty\). Its scalar evaluations
at the nonnegative \(f_0\) are tight. For that centered scalar \(X\),
the GHS fourth-moment inequality and Paley--Zygmund give
\[
 EX^4\le3(EX^2)^2,\qquad
 P\bigl(|X|\ge\sqrt{EX^2/2}\bigr)\ge1/12.
 \tag{QF34}
\]
Tightness therefore forces its variances to stay bounded. QF9 makes
this equivalent to boundedness of \(d_a\), regardless of which of
the two models was initially assumed tight. Equations QF5 and QF31
then give uniform moments and moment agreement for every fixed
Schwartz list.

Thus **convergence in law alone on either fixed-power family transfers
to the other with all mixed Schwartz moments** in the same window
\(a^2g\to\infty\). The uniform moment premise in [HW, HW-C] can be
deduced from tightness here. This is still conditional on the
existence of that fixed-power field limit; neither \(c\), \(\Delta\),
nondegeneracy, nor uniqueness is constructed.

### 8.4 A polynomial-band norm coupling with no variance premise

The sliding infrared bound at reference scale one gives
\(\chi_N(I)\le CN^2\). Since \(f_0\) has fixed compact support,
\[
 v_a\le C a^{-5},\qquad
 d_a\le C_c a^{1/2-\Delta}
       \quad(c_a=c\,a^{3-\Delta}).
 \tag{QF35}
\]
Hence the same actual-law coupling satisfies
\[
 \boxed{
 \max_{Y\in\{\Phi_{a,g},\Phi_{a,g}^{\rm s}\}}
 \|Y-\Phi_{a,I}\|_{L^2(\mathcal H_4^*)}
 \le C_c\,[g a^{6\Delta-1}]^{-1/6}.}
 \tag{QF36}
\]
In particular \(g(a)a^{6\Delta-1}\to\infty\) is a sufficient
polynomial hardening window for an unconditional full-field
\(L^2\) coupling at the trial fixed power. For example \(g(a)=a^{-5}\)
works for every fixed \(1/2<\Delta<1\), with error
\(O_c(a^{1-\Delta})\). This statement does not require bounded
target variance.

QF36 transfers any existing field-law limit, since its norm error
tends to zero in probability and the inclusion into \(\mathcal S'\)
is continuous. It does not by itself make all differences of
possibly diverging mixed moments small on that polynomial band.
That stronger unconditional conclusion in [HW, HW-D] uses its faster
superalgebraic band. If a field-law limit is actually present,
Section 8.3 supplies the bounded-variance and moment conclusions
instead.

## 9. What remains open

The estimates compare the true Ising law and the true homogeneous
quartic law at their own critical parameters in an explicit joint
window. The conditional-kernel result [CT]/[NF] remains a different
mechanism: it works for any \(g\to\infty\), but keeps the original
retained marginal. QF33 can pay its actual-law contrast in the
stronger window considered here; it does not prove that contrast
vanishes uniformly at every observation scale for arbitrary slow
\(g(a)\to\infty\).

Nothing above constructs a thermally calibrated invariant class for
repeated exact rescaling, identifies the critical density-tangent
projection, or proves the strict transverse contraction O1. Equality
of possible limits of two models also does not establish uniqueness
of the original critical field limit, a pure-power normalization,
a positive non-Gaussian defect, or the full OS/conformal conclusion.

The substantial new output is the full-field rate QF4/QF33 under
the already proved \(g\gg a^{-2}\) window, together with its
source-independent triple coupling, fixed-space moment controls,
and the quantitative fixed-power consequences. Its boundary,
critical-shift, and finite FK ingredients keep their original
exploratory status and ownership.

## Sources and dependency map

- [HW]: [session 7, homogeneous-hardening-window.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/homogeneous-hardening-window.md),
  HW3, HW24--HW26, and the existing HW-A--HW-D conclusions.
- [QB]: [session 7, quartic-boundary-capture.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-boundary-capture.md),
  QB13--QB16 and QB23. Its exact Phase-1 reflected-screen source,
  Griffiths--Simon approximation, critical quartic uniqueness, and
  MMS/sliding-infrared inputs are adopted as documented there.
- [TM]: [session 7, thermal-modulus.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/thermal-modulus.md),
  TM-C, TM-GS, TM15 and TM16a. The positive-source Hilbert coloring
  and the small-second-moment/Gaussian-tail interpolation are inherited.
- [BC]: [session 7, critical-boundary-comparison.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-boundary-comparison.md),
  as used explicitly in HW24--HW25: FK sandwich, critical shift,
  and finite pair response.
- [BO]: [session 7, boundary-observable-transfer.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/boundary-observable-transfer.md),
  BO4--BO5, BO12, and BO28. QF14--QF18 give the Hilbert extension
  required here, retaining its finite-free-graph scope.
- [SM]: [session 7, source-matching.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/source-matching.md),
  and [LE]: [local-effective-action.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/local-effective-action.md),
  the complete conditional-source dependencies of BO. The pressure
  case alternatively uses the elementary radial input below.
- [CW]: [session 7, critical-window.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-window.md),
  Lemma 4.1, (4.7), and its displayed radial exponential moment.
- [NF]: [nonlinear-fiber-comparison.md](nonlinear-fiber-comparison.md),
  NF9--NF15 for original pressure envelopes and the canonical source
  space, NF32 for the separate true retained-law contrast.
  [CT]: [compensated-thermal-score.md](compensated-thermal-score.md).

No independent audit, numerical experiment, or forum announcement is
part of this note.
