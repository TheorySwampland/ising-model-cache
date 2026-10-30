# Sparse infrared certificates and fixed-power hardening

**Sixteenth-batch continuation.** [IES](infrared-exponent-synchronization.md) replaces an assumed common infrared exponent by separate model-wise exponents and quantitative two-scale compatibility. Its weighted overlap tail controls both a fixed amplitude and the moving-exponent diagonal factor; the actual infrared certificates and compatibility estimates remain unproved, and the fixed-model upper restriction on the exponent retains its original scope.

**Fifteenth-batch continuation.** [ICC](infrared-certificate-compatibility.md) replaces the shared candidate and assumed amplitude limit by separate unit-bump infrared certificates with a summable overlap budget. The same Ising comparison controls candidate-law distances and logarithmic amplitude ratios, initially through the effective hardness \(c_j^2g_j\); ordered summable overlaps also imply all-real-mesh coverage. Explicit scalar and two-source examples show that merely vanishing adjacent overlap errors do not force amplitude or shape convergence.

Date: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch.
Starting main: 72fac8dfd3ce22046613bbb7708529c565556f4f.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations from the precisely scoped inputs below,
not independent review, formal certification or a priority claim.

This note advances the infrared interface in three ways.

- The reflected lower bound gives a finite running-variance
  certificate. Tightness of one positive bump at a fixed pure
  power, across all radii of one model, already forces
  \(\Delta\le3/4\). No pointwise two-point exponent or moment
  limit is assumed.
- A law-only infrared estimate can be converted quantitatively
  to entire source and moment estimates. The needed Gaussian
  envelope follows from that estimate at one positive bump.
- An infrared construction need only certify a suitable sequence
  of hardnesses. A precise coverage condition, an increasing
  stepwise hardening path, and balanced switch radii replace the
  stronger requirement of an onset bound at every hardness.

The infrared law estimate itself remains unproved for the actual
critical family. These results neither construct that law nor pay
the extensive geometric response in GF/GCR.

## 1. The spatial and moment inputs

Use the actual normalized critical family of
[CIP](compactified-current-projection.md):
\[
 \mathcal K=[0,\infty],\qquad
 z=\alpha(g)\phi,\quad \alpha(g)=\min(g^{1/4},1),
 \quad \lambda_g=\beta_c(g)/\alpha(g)^2 .
 \tag{IHS1}
\]
At \(g=0\), \(z\) has the interacting pure-quartic prior.
At \(g=\infty\), it is the original critical Ising spin.
For finite \(g>0\), normalization is just an exact change of
spin units.

Write
\[
 G_g(x)=E_g z_0z_x,\quad q_g(n)=G_g(ne_1),\quad
 \chi_g(r)=\sum_{|x|_\infty\le r}G_g(x),\quad
 H_g(r)=\sum_{0\le k\le r}(k+2)q_g(k).
\]
CIP36 supplies common \(c,n_0>0\) such that
\[
 q_g(n)\,[\chi_g(4n)+nH_g(4n)]\ge c,
       \qquad n\ge n_0,\quad g\in\mathcal K .
 \tag{IHS2}
\]
Its uniformity is the author parameter-accounting input in
CIP/UQR; the pointwise primary source is Duminil-Copin--Panis,
Theorem 1.3. Their footnote 1 records the MMS comparisons
\[
 q_g(|x|_1)\le G_g(x)\le q_g(|x|_\infty),
 \qquad q_g(n)\ \hbox{decreases in }n .
\]
In particular, a cube of radius \(n/3\) gives
\[
 q_g(n)\le C(n+1)^{-3}\chi_g(n),\qquad
 E_g M_w^4\le3(E_g M_w^2)^2\quad(w\ge0).
 \tag{IHS3}
\]
For the finitely many small \(n\), enlarge the geometric
constant. The second inequality is the actual zero-field
GHS/Gaussian moment bound. Neither assertion concerns an
arbitrary positive-quadrature critical state.

Fix \(f_0\in C_c^\infty(\mathbb R^3)\), nonnegative and at
least one on \([-2,2]^3\). Set
\[
 V_g(r)=E_g\left(\sum_x f_0(x/r)z_x\right)^2 .
\]
Counting pairs in the positive part of the bump gives
\(V_g(r)\ge c_{f_0}r^3\chi_g(r)\) for \(r\ge1\).
This lower estimate is enough for the next section.

## 2. A finite running-variance exclusion for trial exponents

Fix a trial \(1/2<\Delta<1\) and put \(s=3-2\Delta\in(1,2)\).
For \(R\ge1\), define
\[
 A_{g,s}(R)=\sup_{1\le r\le R}\frac{\chi_g(r)}{r^s},
 \qquad
 \mathcal V_{g,\Delta}(R)=
 \sup_{1\le r\le R}r^{-2(3-\Delta)}V_g(r).
 \tag{IHS4}
\]
These are running envelopes for one fixed model \(g\).
They are not susceptibilities sampled along a moving
parameter \(g(r)\).

Let \(n\ge n_0\) and \(R\ge4n\). By IHS3,
\[
 \begin{split}
 q_g(n)&\le C A_{g,s}(R)n^{s-3},\\
 \chi_g(4n)&\le C_s A_{g,s}(R)n^s,\\
 H_g(4n)&\le C_s A_{g,s}(R)n^{s-1}.
 \end{split}
 \tag{IHS5}
\]
For the last line, sum
\((k+2)q_g(k)\le C A_{g,s}(R)(k+1)^{s-2}\);
the exponent is greater than \(-1\), and the \(k=0\)
term is absorbed by \(A_{g,s}(R)\).

Substitute IHS5 into IHS2 and choose \(n=\lfloor R/4\rfloor\).
There is a common \(R_0\) such that
\[
 \boxed{
 A_{g,s}(R)\ge c_s R^{\,3/2-s}
                 =c_s R^{\,2\Delta-3/2},
 \qquad R\ge R_0,\quad g\in\mathcal K .}
 \tag{IHS6}
\]
The bump lower estimate gives the corresponding source statement
\[
 \boxed{
 \mathcal V_{g,\Delta}(R)
       \ge c_{s,f_0}R^{\,2\Delta-3/2}.}
 \tag{IHS7}
\]
No scale limit has been used. This is a finite-scale running
certificate with constants uniform in the normalized family.
It does not claim that the variance at the largest radius
alone has this lower bound.

For a fixed \(g\), suppose the one-variable family
\[
 r^{-(3-\Delta)}\sum_xf_0(x/r)z_x,\qquad r\to\infty,
\]
is tight. IHS3 and Paley--Zygmund imply, for each such
centered variable \(X\),
\[
 \mathbb P\{|X|\ge \sqrt{EX^2/2}\}\ge1/12.
\]
Tightness therefore bounds its second moment uniformly for
large \(r\). The finite remaining range also has bounded
moments, so \(\mathcal V_{g,\Delta}(R)\) stays bounded.
IHS7 proves the necessary condition
\[
 \boxed{\qquad \Delta\le3/4 .\qquad}
 \tag{IHS8}
\]
Multiplication by any fixed positive amplitude, or changing
back to the original units at fixed \(g>0\), does not alter
this conclusion. In particular it applies to the original
Ising field and to any proposed fixed-\(g\) infrared law.

Equivalently, if \(\Delta>3/4\), for each large \(R\) there
is some \(r\le R\) at which the scaled bump has variance
at least \(cR^{2\Delta-3/2}\), and hence has probability at
least \(1/12\) of magnitude at least a constant times
\(R^{\Delta-3/4}\). For a fixed model, these witnessing
radii must escape every bounded interval.

Only a geometric radius grid is needed to detect the
susceptibility envelope: monotonicity of \(\chi_g\) bounds
\(A_{g,s}(R)\) by \(2^s\) times its maximum on powers of two
up to \(2R\). The certificate can therefore be used with
finite multiscale variance bounds.

The conclusion is a smeared-law consequence of the known
reflected inequality, not a new determination of the critical
exponent. It does not rule out \(\Delta=3/4\). Tightness
merely along \(g=g(r)\) is insufficient for this argument:
it does not bound every \(\chi_{g}(u)\), \(u\le4r\), at
the same parameter.

## 3. The unproved infrared input on a certified hardness sequence

Return to original spin units and to the actual homogeneous
quartic free state at its own \(\beta_c(g)\).
Suppose an infrared construction certifies only a sequence
\[
 g_j\uparrow\infty,\qquad L_j\ge1,\qquad
 c_j>0,\qquad c_j\longrightarrow c_\infty\in(0,\infty).
 \tag{IHS9}
\]
Here \(c_j\) is the proposed infrared normalization.
It is not CIP's local physical/own-sign coefficient.

For every real radius \(R\ge L_j\), define
\[
 \widehat\Phi_{R,j}(f)
   =c_jR^{-(3-\Delta)}\sum_x\phi_xf(x/R).
\]
Assume one random tempered distribution \(\Phi_*\) and
a modulus \(\rho(u)\to0\) as \(u\downarrow0\) satisfy
\[
 \boxed{
 d_{\rm BL}\bigl(\mathcal L(\widehat\Phi_{R,j}^{\,F}),
                         \mathcal L(\Phi_*^{\,F})\bigr)
       \le C_F\rho(L_j/R),\qquad R\ge L_j,}
 \tag{IHS10}
\]
for every fixed finite real Schwartz family \(F\), with
\(C_F\) independent of \(j,R\). The BL metric uses real
functions with supremum norm and Lipschitz constant at
most one. Replacing \(\rho\) by a nondecreasing upper
envelope near zero is harmless.

This is the **unproved infrared hypothesis**. It retains
the exact critical parameter, free state, fixed exponent
and fixed amplitude for each certified model. It asks for
no statement at an uncertified hardness. Since a fixed
\(j\) has arbitrarily large radii, Section 2 implies that
an actual instance of IHS10 must have \(\Delta\le3/4\).

### 3.1 One law certificate pays the source envelopes

There is \(u_0>0\), fixed once, such that
\[
 \sup_{\substack{j\ge j_0\\L_j/R\le u_0}}
 \|\widehat\Phi_{R,j}(f)\|_{\psi_2}
       \le C P(f),\qquad
 P(f)=\sum_{z\in\mathbb Z^3}
             \sup_{x\in z+[0,1]^3}|f(x)|.
 \tag{IHS11}
\]
The same bound holds for \(\Phi_*(f)\).

Here is the order of the argument. Choose \(T\) so that the
\(\Phi_*(f_0)\) tail beyond \(T\) has probability less than
\(1/48\). A bounded 1-Lipschitz cutoff and IHS10 show that
the \(\widehat\Phi_{R,j}(f_0)\) tail beyond \(T+1\) has
probability less than \(1/24\), whenever
\(C_{f_0}\rho(L_j/R)<1/48\).
Paley--Zygmund and the actual soft GHS inequality force
\[
 E|\widehat\Phi_{R,j}(f_0)|^2\le2(T+1)^2.
\]
This conclusion precedes any hardening comparison.

The translated unit-cube source argument in HW15--HW16,
using positivity of all even monomials and the positive
source Gaussian moment inequality, now gives
\(\|\widehat\Phi_{R,j}(f)\|_p\le C\sqrt p\,P(f)\).
This is IHS11. Letting \(R\to\infty\) at one fixed
certified \(j\), IHS10 and lower semicontinuity pass the
Gaussian bound to the target. Thus no target moment or
exponential-integrability premise is being added.

For each finite family \(F\), enlarge a constant \(A_F\)
so that its source vectors \(X=\widehat\Phi_{R,j}^{\,F}\)
and \(Y=\Phi_*^{\,F}\) satisfy
\(E e^{|X|^2/A_F^2}+E e^{|Y|^2/A_F^2}\le4\).
This follows from IHS11 by Holder over the finitely many
coordinates.

## 4. A quantitative conversion from BL error to entire sources

Here is a general finite-dimensional lemma used below.
Suppose
\[
 d_{\rm BL}(\mathcal L(X),\mathcal L(Y))\le\epsilon,
 \qquad
 E e^{|X|^2/A^2}+E e^{|Y|^2/A^2}\le4,
 \quad 0<\epsilon\le1/2.
\]
For any fixed complex source radius \(H\), put
\[
 \Omega_{A,H}(\epsilon)
       =\epsilon\exp\{C_{A,H}\sqrt{\log(e/\epsilon)}\},
 \qquad \Omega_{A,H}(0)=0 .
 \tag{IHS12}
\]
Then, after adjusting a constant for the source dimension,
\[
 \boxed{
 \sup_{\|z\|_1\le H}
   |E e^{z\cdot X}-E e^{z\cdot Y}|
       \le C_{A,H}\Omega_{A,H}(\epsilon).}
 \tag{IHS13}
\]
In particular it is at most \(C_{A,H,\theta}\epsilon^\theta\)
for every fixed \(0<\theta<1\).

To prove it, multiply \(e^{z\cdot x}\) by a Lipschitz cutoff
which equals one on \(|x|\le T\) and zero on \(|x|\ge T+1\).
The supremum and Lipschitz norms of its real and imaginary
parts are at most \(C_H e^{H(T+1)}\). The BL contribution
is therefore \(C_H\epsilon e^{H(T+1)}\).
For \(T\ge A^2H/2\), the Gaussian moment assumption bounds
each omitted tail by
\(2e^{HT-T^2/A^2}\).
Take \(T=A\sqrt{\log(e/\epsilon)}+T_{A,H}\).
This proves IHS13. Cauchy's formula on a slightly larger
complex polydisc gives the same type of bound for every
fixed source derivative.

For a fixed monomial \(p(x)\) of total degree \(k\ge1\),
the analogous cutoff has BL norm at most \(C_k(1+T)^k\).
For \(T\ge A\sqrt{k/2}\), its tail is at most
\(C_kT^ke^{-T^2/A^2}\). Hence the sharper polynomial
consequence is
\[
 \boxed{
 |E p(X)-E p(Y)|
       \le C_{A,k}\epsilon
                       [\log(e/\epsilon)]^{k/2}.}
 \tag{IHS14}
\]
All bounds apply to arbitrary probability laws satisfying
the stated envelope. No density comparison is assumed.

## 5. A quantitative law-only infrared/hardening interface

For \(j\ge j_0\), the \(c_j\) are bounded above and away
from zero. Under \(L_j/R\le u_0\), the bump bound in
Section 3 and positive cube overlap give, in original units,
\[
 \chi_{g_j}(R)\le C R^s,\qquad
 s=3-2\Delta,\qquad
 \eta(R,j):=\frac{\min\{\chi_I(R),\chi_{g_j}(R)\}}{g_j}
                    \le C R^s/g_j.
 \tag{IHS15}
\]
This is the SW27--SW29 bootstrap from the soft side.
It has not assumed an Ising power law.

Let
\[
 \Phi_{R,I}(f)=c_\infty R^{-(3-\Delta)}
                              \sum_x\sigma_xf(x/R),\qquad
 \Phi_{R,j}^{\,\infty}(f)=c_\infty R^{-(3-\Delta)}
                              \sum_x\phi_xf(x/R).
\]
If \(R^s/g_j\) is sufficiently small, SW14 pays the
variance ratio, and SW21 supplies a coupling such that
\[
 \boxed{
 \|\Phi_{R,I}-\Phi_{R,j}^{\,\infty}\|
                   _{L^2(\mathcal H_q^*)}
        \le C_q (R^s/g_j)^{1/6},\qquad q\ge7/2,}
 \tag{IHS16}
\]
where
\(\mathcal H_q=\{f:\langle x\rangle^q f\in H^2(\mathbb R^3)\}\).
The bounded deterministic conversion from reference-variance
normalization to the fixed power follows from the same soft
bump bound and the paid variance ratio. Both fields have
common Gaussian source envelopes. This uses the actual
quartic/free-state theorem SW, not an all-state completion
comparison.

Write
\[
 h(R,j)=(R^s/g_j)^{1/6},\qquad
 a_j=|c_j/c_\infty-1|,\qquad
 \epsilon_F(R,j)=C_F\rho(L_j/R).
\]
The identity coupling for the amplitude change, IHS16
and IHS10 give
\[
 d_{\rm BL}\bigl(\mathcal L(\Phi_{R,I}^{\,F}),
                              \mathcal L(\Phi_*^{\,F})\bigr)
       \le C_F[h(R,j)+a_j]+\epsilon_F(R,j).
 \tag{IHS17}
\]
This is a finite-\((R,j)\) bound in its stated regime.

There is a stronger conclusion than law transfer.
For \(\|z\|_1\le H\), the elementary complex exponential
difference bound and Cauchy--Schwarz pay the coupling
term by \(C_{F,H}h(R,j)\); the common Gaussian source
envelopes pay the other factor. The amplitude change
costs \(C_{F,H}a_j\). Apply IHS13 to the law-only IR
term to get
\[
 \boxed{
 \sup_{\|z\|_1\le H}
 \left|E e^{\sum_i z_i\Phi_{R,I}(f_i)}
             -E e^{\sum_i z_i\Phi_*(f_i)}\right|
 \le C_{F,H}\left[
       h(R,j)+a_j+
            \Omega_{A_F,H}(\epsilon_F(R,j))\right].}
 \tag{IHS18}
\]
This is asserted when \(\epsilon_F(R,j)\le1/2\);
enlarging constants covers any fixed larger bounded
range for which the Gaussian envelopes hold.
Fixed source derivatives follow by using a larger
polydisc.

For a mixed moment of total degree \(k\), telescope
the coupled factors and use their Gaussian moments,
then apply IHS14 to the infrared term. The result is
\[
 \boxed{
 \left|E\prod_{\ell=1}^k\Phi_{R,I}(f_\ell)
              -E\prod_{\ell=1}^k\Phi_*(f_\ell)\right|
 \le C_{F,k}\left[
     h(R,j)+a_j+
     \epsilon_F(R,j)
          [\log(e/\epsilon_F(R,j))]^{k/2}\right].}
 \tag{IHS19}
\]
The last term is defined as zero when \(\epsilon_F=0\).
This bound makes all fixed moment costs explicit without
an infrared moment-convergence hypothesis. For compact
sources the sharper SW13 moment comparison may replace
the coupling term, but is not needed here.

## 6. Exactly which certified hardnesses cover all large radii?

Define the largest certified hardness with onset at most \(L\):
\[
 \mathcal G(L)
    =\sup\bigl(\{g_j:L_j\le L\}\cup\{0\}\bigr).
 \tag{IHS20}
\]
It may equal infinity. The following criterion is exact
for selecting the two simultaneous SW/IR windows:
\[
 \boxed{
 \frac{\mathcal G(R)}{R^s}\longrightarrow\infty
       \quad(R\to\infty).}
 \tag{IHS21}
\]

**Selection theorem.** IHS21 holds if and only if there
is a choice \(j=j(R)\), for every sufficiently large
real \(R\), such that
\[
 \boxed{
 \frac{g_{j(R)}}{R^s}\longrightarrow\infty,\qquad
 \frac{L_{j(R)}}R\longrightarrow0.}
 \tag{IHS22}
\]
This equivalence concerns these two window requirements.
It is not a necessary condition for the original Ising
conformal limit or for some different comparison method.

Necessity is immediate: eventually \(L_{j(R)}\le R\),
so \(\mathcal G(R)\ge g_{j(R)}\).
For sufficiency, fix an integer \(k\ge2\).
IHS21 at \(R/k\) implies that, for all \(R\) beyond a
threshold \(R_k\),
\[
 \mathcal G(R/k)\ge2k^sR^s.
\]
Choose \(R_k\) increasing, with \(R_k\ge k\), and let
\(k(R)=\max\{k:R\ge R_k\}\). Select the first index
satisfying
\(L_j\le R/k(R)\) and \(g_j\ge k(R)^sR^s\).
The supremum in IHS20 guarantees such an index, even
when it is not attained; the factor two leaves room
for this selection. The choice is Borel because the
family is countable. Both limits in IHS22 follow.
Moreover \(j(R)\to\infty\), so \(a_{j(R)}\to0\).

IHS17 identifies every fixed cylinder along this path.
SW's Gaussian source bounds and weighted Hilbert
tightness then give
\[
 \boxed{
 \Phi_{R,I}\ \Longrightarrow\ \Phi_*
       \text{ in }\mathcal S'(\mathbb R^3)
       \text{ on all real }R\to\infty,}
 \tag{IHS23}
\]
and IHS18--IHS19 give all mixed Schwartz moments and
entire source convergence. Any independently proved
non-Gaussianity, OS or smooth conformal properties of
\(\Phi_*\) consequently transfer.

No regularity of the original onset data \(L_j\) is
needed for this theorem. In particular, no infrared
estimate at every intervening hardness is required.

## 7. Ordered certificates give explicit increasing paths

Suppose now \(L_j\uparrow\infty\), with strict increases
after merging ties, while \(g_j\uparrow\infty\).
Then \(\mathcal G(R)=g_j\) for
\(L_j\le R<L_{j+1}\). Thus IHS21 is equivalent to
\[
 \boxed{
 \varepsilon_j:=\frac{L_{j+1}}{g_j^{1/s}}
                 \longrightarrow0.}
 \tag{IHS24}
\]
For necessity, approach \(L_{j+1}\) from below while
staying in the interval. For sufficiency, use
\(\mathcal G(R)/R^s\ge g_j/L_{j+1}^s\).
This adjacent-certificate condition retains the gaps
between favorable hardnesses.

A concrete increasing set of switch radii is
\[
 T_j=\sqrt{L_{j+1}g_j^{1/s}},
 \qquad
 g(R)=g_j\quad\text{if }T_{j-1}\le R<T_j .
 \tag{IHS25}
\]
The \(T_j\) increase to infinity. On that whole interval,
\[
 \frac{L_j}{R}\le\sqrt{\varepsilon_{j-1}},\qquad
 h(R,j)\le\varepsilon_j^{s/12}.
 \tag{IHS26}
\]
Therefore IHS17 has the explicit interval-wise bound
\[
 C_F\left[
      \varepsilon_j^{s/12}
      +a_j+\rho(\sqrt{\varepsilon_{j-1}})\right].
 \tag{IHS27}
\]
IHS18--IHS19 give its entire and moment counterparts.
This is a nondecreasing stepwise hardness path, not
a selection of a mesh subsequence.

### 7.1 Balanced switches for a power infrared modulus

If \(\rho(u)\le C u^\omega\), with \(\omega>0\), use
instead
\[
 \boxed{
 T_j=g_j^{1/(s+6\omega)}
                L_{j+1}^{6\omega/(s+6\omega)}.}
 \tag{IHS28}
\]
These radii are again increasing. They balance the
upper-end hardening cost of certificate \(j\) with
the lower-end infrared cost of certificate \(j+1\).
Put
\[
 b_j=\varepsilon_j^{s\omega/(s+6\omega)}.
\]
For \(T_{j-1}\le R<T_j\), direct substitution gives
\[
 h(R,j)\le b_j,\qquad
 \rho(L_j/R)\le Cb_{j-1},\qquad
 d_{\rm BL}(\mathcal L(\Phi_{R,I}^{\,F}),
                   \mathcal L(\Phi_*^{\,F}))
       \le C_F(b_j+b_{j-1}+a_j).
 \tag{IHS29}
\]
The entire error is bounded by
\(C_{F,H}[b_j+a_j+\Omega_{A_F,H}(C_Fb_{j-1})]\).
The degree-\(k\) moment error has the last term
\(C_{F,k}b_{j-1}[\log(e/b_{j-1})]^{k/2}\).
No polynomial rate in \(g_j\) or \(R\) is required
when the gap quantities \(\varepsilon_j\) vanish slowly.

If the certified hardnesses have bounded successive
ratios, the simpler individual condition suffices:
\[
 \sup_j g_{j+1}/g_j<\infty,\qquad
 L_j/g_j^{1/s}\longrightarrow0
       \quad\Longrightarrow\quad\text{IHS24}.
 \tag{IHS30}
\]
Thus a fixed multiplicative hardness grid is enough.
There may be no useful infrared estimate at any other
hardness. This is weaker information than IO/SW's
onset estimate throughout a whole hardness tail.

### 7.2 Individual favorable windows do not control their gaps

The adjacent condition cannot be replaced by the
individual limit on an arbitrary sparse grid. As a
purely numerical onset example, choose \(g_1>1\) and
\[
 g_{j+1}=g_j^4,\qquad L_j=g_j^{1/(2s)}.
 \tag{IHS31}
\]
Then \(L_j/g_j^{1/s}\to0\), so each certified parameter
has a widening window separately. But
\(L_{j+1}/g_j^{1/s}=g_j^{1/s}\to\infty\).
At \(R=L_{j+1}/2\), for large \(j\),
\[
 \mathcal G(R)/R^s=2^s/g_j\longrightarrow0.
\]
The simultaneous windows cannot cover those radii.
This is an obstruction to the stated selection method,
not a Gibbs-model counterexample or a refutation of
universality. An additional comparison across the gaps
could still change the conclusion.

The local finite-parameter continuity and the global
within-model physical/sign projection of CIP do not
supply that comparison. They do not give IHS10 at any
hardness, let alone an onset bound across such gaps.

## 8. What remains for the infrared program

The exact family is now subject to three concrete tests.

1. A proposed pure-power infrared law must pass the
   smeared tightness restriction \(\Delta\le3/4\).
   The finite running-envelope bound specifies what
   would fail for a larger trial exponent.
2. A law-only source estimate such as IHS10 is enough:
   the Gaussian envelope, all moment costs and entire
   source conversion are supplied by Sections 3--5.
   The normalization amplitudes \(c_j\to c_\infty>0\)
   are still part of that unproved infrared input.
3. The successful hardnesses must cover observation
   scales. IHS21 is the general criterion; IHS24 and
   IHS28 give an explicit implementation on an ordered
   certificate sequence. A favorable subsequence with
   unbounded gaps does not automatically pass it.

The analytic conversion does not provide total-variation
convergence of field laws, and no such topology is used.
The completion-state bridges UCH and the new static
comparison have different assumptions from the SW
actual-quartic theorem used here. Their hardness bands
must not be substituted without separately paying
their boundary and source costs.

The unknown homogeneous infrared estimate, the actual
cross-prior bond-geometry response, the nonzero fixed
amplitude, non-Gaussianity and full conformal structure
are not closed by this note.

## Sources and read scope

- [ENTRY.md](../ENTRY.md) was read in full, as were the current
  status, [infrared-overlap-criterion.md](infrared-overlap-criterion.md),
  [infrared-frontier.md](infrared-frontier.md) and
  [homogeneous-hardening-window.md](homogeneous-hardening-window.md).
  Their exact-model and ultraviolet/infrared distinctions are retained.
- [SW](susceptibility-adaptive-window.md), Sections 3--6,
  especially SW21, SW27--SW30 and SW32--SW37: the two-sided
  susceptibility bootstrap, full-field coupling and previous
  all-hardness overlap condition. These unchanged arguments
  are adopted rather than independently re-audited.
- [CIP](compactified-current-projection.md), Section 9:
  the normalized common reflected lower bound, its parameter
  accounting and the exact scope of within-model projection.
  IHS2 uses CIP36 as a stated author input.
- [Duminil-Copin--Panis, version 2][DCP], model (1.2),
  footnote 1 and Theorem 1.3, were opened directly. They
  provide the quartic/Ising scope, MMS axis comparisons
  and pointwise reflected-denominator estimate. The
  law-tightness consequence and the finite envelope
  computation in Section 2 are derived here; no new
  value of the critical exponent is claimed.
- The BL-to-entire lemma and the sparse selection/rate
  calculations are finite probability and real-variable
  derivations included in full above. They require no
  additional continuum construction theorem.

[DCP]: https://arxiv.org/html/2404.05700v2
