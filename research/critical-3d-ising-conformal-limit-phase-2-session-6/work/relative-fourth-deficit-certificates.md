# Relative finite certificates for the Gaussian Binder defect

Tenth exploration batch, 2026-10-29 UTC (2026-10-28 in the
user/client time zone). Starting repository commit:
89a25c04e947ccdd0e4eee49ca8d233b15c1842e.
These are author derivations, with no independent review or
literature-priority claim.

The positive-source fourth-root inequality and its Gaussian
convolution/tail application are inherited Phase 1 results.
The finite free/wired fourth-defect enclosure is inherited from
session 10 and the published Camia--Jiang--Newman theorem.
The purpose here is to combine those inputs into a terminating
relative-accuracy certificate and an all-real-radius interpolation
rule. No positive macroscopic Binder floor is assumed or proved.

## 1. Result and the quantities being certified

Work throughout in the original infinite-volume critical,
zero-field, free nearest-neighbor Ising state on
\(\mathbb Z^3\), at its exact coupling \(\beta_c\). Set
\[
 \begin{split}
 w_R(x)&=\exp[-|x|^2/(2R^2)],&
 M_R&=\sum_xw_R(x)\sigma_x,\\
 V_R&=E M_R^2,&
 D_R&=3V_R^2-E M_R^4,&
 \mathfrak B_R&=D_R/V_R^2,\qquad R\ge1.
 \end{split}
 \tag{RF1}
\]
Every source sum is absolutely convergent. The Gaussian weight
is kept in physical lattice coordinates; no continuum covariance
or fitted critical exponent replaces it.

There is an explicit construction, below, of a finite free-box
Binder value \(\widehat{\mathfrak B}(R,\epsilon)\) such that
\[
 \boxed{
  \left|\log
   \frac{\widehat{\mathfrak B}(R,\epsilon)}
        {\mathfrak B_R}\right|\le2\epsilon,
  \qquad R\ge1,\quad 0<\epsilon\le\tfrac14.}
 \tag{RF2}
\]
The source cutoff is prescribed before selecting the ambient
box. The box is enlarged until a finite free/wired test passes;
termination is proved for each fixed \(R,\epsilon\). The test
can use the fourth-defect gap directly, or a sufficient variance
gap whose required accuracy is proportional to the computed
Binder value. An absolute \(L^2\)-coupling estimate, followed by
division by an unknown Binder floor, is not needed.

The same inherited positive-source estimates give uniform
logarithmic-radius bounds
\[
 \boxed{
 \left|\frac{d}{dt}\log\mathfrak B_{e^t}\right|
       \le16\log3,\qquad
 \left|\frac{d^2}{dt^2}\log\mathfrak B_{e^t}\right|
       \le3960,\qquad t\ge0.}
 \tag{RF3}
\]
The constants are convenient and deliberately unoptimized.
Combining RF2 and RF3 yields relative enclosures on entire
finite intervals of real radii. On the sparse schedule
\(R_k=e^{\sqrt k}\), a geometrically interpolated sequence
of finite-box values is relatively asymptotic to
\(\mathfrak B_R\) along every real \(R\to\infty\).

This is a certificate and interpolation result. The required
finite-box values have not been computed, their asymptotic
behavior has not been established, and no complexity bound
for the selected box sizes is asserted.

## 2. Precisely the inherited positive-cone input

For nonnegative summable sources \(f\), write
\[
 \mathcal D(f)=-\kappa_4(f\cdot\sigma),\qquad
 q(f)=\mathcal D(f)^{1/4}.
 \tag{RF4}
\]
The frozen Phase 1
[fourth-cumulant-matrix-and-field-comparison.md,
Sections 1 and 7](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)
proves positivity of the fixed-pair signed quadratic form,
convexity of \(\mathcal D\) on the nonnegative cone, and
\[
 q(f+g)\le q(f)+q(g),\qquad
 q(p*f)\le q(f)
 \tag{RF5}
\]
for a probability mass function \(p\) on integer translations.
It also gives
\[
 \mathcal D(f)\ge2\sum_x f(x)^4>0
       \quad\hbox{when }f\ne0.
 \tag{RF6}
\]
Only the nonnegative cone is used. RF5 is not a norm assertion
on arbitrary signed sources.

The coefficient tensor
\[
 T(x_1,x_2,x_3,x_4)
       =-\kappa_4(\sigma_{x_1},\sigma_{x_2},
                          \sigma_{x_3},\sigma_{x_4})
 \tag{RF7}
\]
is entrywise nonnegative, including repeated occurrences.
Consequently \(\mathcal D\) is monotone under pointwise
increases of nonnegative sources. The variance has the
corresponding monotonicity because \(G(x,y)\ge0\).

The already published
[full-list-gaussian-tail.md,
ST9--ST12](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/full-list-gaussian-tail.md)
uses the exact convolution
\[
 \begin{split}
 p_R(y)&=\frac{w_R(y)}{\sum_z w_R(z)},\\
 (p_R*w_R)(x)
 &=w_{\sqrt2R}(x)
   \frac{\sum_y e^{-|y-x/2|^2/R^2}}
        {\sum_y e^{-|y|^2/(2R^2)}}.
 \end{split}
 \tag{RF8}
\]
For \(R\ge1\), the last ratio is at least \(1/3\).
For completeness, Poisson summation in each coordinate bounds
its numerator below by
\(\pi^{3/2}R^3(1-a)^3\) and its denominator above by
\((2\pi)^{3/2}R^3(1+b)^3\), where
\[
 a=\frac{2e^{-\pi^2}}{1-e^{-3\pi^2}},\qquad
 b=\frac{2e^{-2\pi^2}}{1-e^{-6\pi^2}}.
 \tag{RF9}
\]
The elementary bounds \(\pi>3\), \(e^9>8000\) give
\(a<1/3999\), \(b<1/31999999\); hence
\(2^{3/2}[(1+b)/(1-a)]^3<3\).
The bounds are uniform in the fractional center \(x/2\).

Source monotonicity, RF5, integer stationarity, and the ordinary
\(L^2\) triangle inequality now give the inherited comparisons
with this definite constant:
\[
 \boxed{
       D_{\sqrt2R}\le81D_R,\qquad
       V_{\sqrt2R}\le9V_R,\qquad R\ge1.}
 \tag{RF10}
\]
Countable convolution is passed through finite probability
mixtures and \(\ell^1\) convergence. These arguments take place
in the actual infinite-volume state; no translation invariance
of a finite free box is being used.

## 3. Relative tails and logarithmic regularity

Define two probability measures on ordered source occurrences:
\[
 \begin{split}
 \Pi_{2,R}(x_1,x_2)
   &=\frac{G(x_1,x_2)w_R(x_1)w_R(x_2)}{V_R},\\
 \Pi_{4,R}(x_1,\ldots,x_4)
   &=\frac{T(x_1,\ldots,x_4)
                 \prod_{j=1}^4w_R(x_j)}{D_R}.
 \end{split}
 \tag{RF11}
\]
RF6 makes the second denominator positive at every fixed
scale. These are positive coefficient measures, not laws of
a mixture of Ising fields. In particular there is no
mixture-cumulant correction to suppress.

For \(j=2,4\), put
\[
 Z_{j,R}=\sum_{\ell=1}^j |x_\ell|^2/R^2.
 \tag{RF12}
\]
Multiplying every source occurrence by its exponential factor
and using RF10 gives
\[
 \boxed{
 E_{\Pi_{2,R}}e^{Z_{2,R}/4}\le9,\qquad
 E_{\Pi_{4,R}}e^{Z_{4,R}/4}\le81.}
 \tag{RF13}
\]
The second statement is also the fourth-order specialization
of the inherited complete-list tail estimate. Its independence
from a lower bound on \(\mathfrak B_R\) is inherited from the
fourth-root convolution estimate; it is not claimed as a new
tail mechanism.

### Relative truncation of the actual fourth defect

Let
\[
 w_R^L=w_R\mathbf1_{\{|x|_\infty\le LR\}},\quad
 V_R^L=E(w_R^L\cdot\sigma)^2,\quad
 D_R^L=-\kappa_4(w_R^L\cdot\sigma).
 \tag{RF14}
\]
The ratios \(V_R^L/V_R\) and \(D_R^L/D_R\) are exactly the
probabilities that all two, respectively four, occurrences
lie in the indicated cube. If any occurrence lies outside,
then \(Z_{j,R}>L^2\). Thus
\[
 \begin{split}
  0\le1-V_R^L/V_R&\le9e^{-L^2/4},\\
  0\le1-D_R^L/D_R&\le81e^{-L^2/4}.
 \end{split}
 \tag{RF15}
\]
Choose
\[
 L(R,\epsilon)=L(\epsilon)
       =2\sqrt{\log(198/\epsilon)},
       \qquad0<\epsilon\le\tfrac14.
 \tag{RF16}
\]
Both errors in RF15 are smaller than \(1/2\).
Using \(-\log(1-u)\le2u\) in that range proves
\[
 \boxed{
 \left|\log
   \frac{D_R^L/(V_R^L)^2}{D_R/V_R^2}\right|
       \le198e^{-L^2/4}=\epsilon.}
 \tag{RF17}
\]
The cutoff radius therefore grows as
\(R\sqrt{\log(1/\epsilon)}\), independently of how small the
unknown Binder parameter is. The ambient-volume accuracy,
addressed next, still has to resolve that small parameter.

### Uniform derivatives without division by a Binder floor

Let \(F_2(R)=V_R\), \(F_4(R)=D_R\), and \(t=\log R\).
Differentiating the positive sums gives exactly
\[
 \begin{split}
 \partial_t\log F_j(e^t)&=E_{\Pi_{j,e^t}}Z_{j,e^t},\\
 \partial_t^2\log F_j(e^t)
       &=\operatorname{Var}_{\Pi_{j,e^t}}Z_{j,e^t}
                         -2E_{\Pi_{j,e^t}}Z_{j,e^t}.
 \end{split}
 \tag{RF18}
\]
At each finite positive-radius interval, Gaussian source
summability justifies differentiation, including all repeated
occurrences. The tensor \(T\) is independent of the radius.

Jensen and RF13 imply
\[
 0\le\partial_t\log V_{e^t}\le8\log3,\qquad
 0\le\partial_t\log D_{e^t}\le16\log3.
 \tag{RF19}
\]
For any \(z\ge0\), the exponential series gives
\(z\le4e^{z/4}\) and \(z^2\le32e^{z/4}\).
Therefore RF18 implies
\[
 |\partial_t^2\log V_{e^t}|\le360,\qquad
 |\partial_t^2\log D_{e^t}|\le3240.
 \tag{RF20}
\]
Subtract twice the variance identities to obtain RF3. The
first bound uses the nonnegative ranges in RF19: both the
positive and negative extremes of the difference are at most
\(16\log3\). These derivative bounds are consequences of the
credited source-gauge estimate, recorded here for the relative
interpolation rule.

## 4. A finite free/wired test for relative accuracy

Fix \(R,\epsilon\), take \(L=L(\epsilon)\) from RF16, and set
\(u=w_R^L\). For a box \(\Lambda_N\) containing its support,
let \(\mu_N^{\mathrm f}\) be the zero-field free law.
For the upper law \(\mu_N^{\mathrm w}\), attach all original
boundary-crossing bonds to one additional **free** ghost spin.
This is a zero-field ferromagnetic pair model.

Its interior marginal is the equal mixture of ordinary plus
and minus boundary laws. Even moments may be calculated with
the ghost fixed plus, but the defect below is the zero-mean
defect of the symmetrized law:
\[
 \begin{split}
 v_N^{\mathrm f}&=E_{\mu_N^{\mathrm f}}(u\cdot\sigma)^2,&
 d_N^{\mathrm f}&=3(v_N^{\mathrm f})^2
                        -E_{\mu_N^{\mathrm f}}(u\cdot\sigma)^4,\\
 v_N^{\mathrm w}&=E_{\mu_N^{\mathrm w}}(u\cdot\sigma)^2,&
 d_N^{\mathrm w}&=3(v_N^{\mathrm w})^2
                        -E_{\mu_N^{\mathrm w}}(u\cdot\sigma)^4.
 \end{split}
 \tag{RF21}
\]
In particular \(d_N^{\mathrm w}\) is not the centered fourth
cumulant of the plus law.

Camia--Jiang--Newman, Theorem 1, gives coupling monotonicity
of the nonnegative fourth-defect tensor. The physical
free/ambient/free-ghost passage and its application to these
four numbers are already proved in session 10,
[physical-defect-anchors.md, PA4--PA8](../../critical-3d-ising-conformal-limit-phase-2-session-10/work/physical-defect-anchors.md).
Adopting that result gives
\[
 \begin{gathered}
 v_N^{\mathrm f}\le V_R^L\le v_N^{\mathrm w},\qquad
 d_N^{\mathrm f}\le D_R^L\le d_N^{\mathrm w},\\
 \boxed{
 \frac{d_N^{\mathrm f}}{(v_N^{\mathrm w})^2}
 \le\frac{D_R^L}{(V_R^L)^2}
 \le\frac{d_N^{\mathrm w}}{(v_N^{\mathrm f})^2}.}
 \end{gathered}
 \tag{RF22}
\]
Binder itself need not be monotone under any of these changes.
The separate numerator and denominator comparisons suffice.

Start with an integer \(N_0>2LR+2\), and test
\(N=N_0,2N_0,4N_0,\ldots\). Stop at the first \(N\) satisfying
\[
 \boxed{
 \left(\frac{v_N^{\mathrm w}}{v_N^{\mathrm f}}\right)^2
       \le e^\epsilon,\qquad
 \frac{d_N^{\mathrm w}}{d_N^{\mathrm f}}
       \le e^\epsilon.}
 \tag{RF23}
\]
All quantities in this test are finite partition sums on
declared physical graphs. The lower denominators are
strictly positive: diagonal positivity gives
\(v_N^{\mathrm f}\ge\sum u_x^2>0\), while RF6 gives
\(d_N^{\mathrm f}\ge2\sum u_x^4>0\).

At fixed \(R,L\), critical equality of the infinite plus
and free states makes both finite laws converge on this
fixed source support to the stipulated critical law.
Thus \(v_N^{\mathrm w}-v_N^{\mathrm f}\to0\) and
\(d_N^{\mathrm w}-d_N^{\mathrm f}\to0\), with positive
limits. RF23 eventually holds. No uniform rate in a growing
source radius follows from this fixed-support argument.

At the accepted radius set
\[
 \widehat{\mathfrak B}(R,\epsilon)
       =d_N^{\mathrm f}/(v_N^{\mathrm f})^2.
 \tag{RF24}
\]
Divide RF22 by RF24. The ratio of the infinite truncated
Binder parameter to RF24 lies in
\([e^{-\epsilon},e^\epsilon]\).
RF17 then proves RF2.

### A sufficient variance-only gap test

The inherited PA7 bound is
\[
 0\le d_N^{\mathrm w}-d_N^{\mathrm f}
     \le3\{(v_N^{\mathrm w})^2-(v_N^{\mathrm f})^2\}.
 \tag{RF25}
\]
Consequently the single finite condition
\[
 \boxed{
 3\{(v_N^{\mathrm w})^2-(v_N^{\mathrm f})^2\}
       \le(e^\epsilon-1)d_N^{\mathrm f}}
 \tag{RF26}
\]
implies both RF23 tests. Indeed it immediately controls
the defect ratio, while
\(d_N^{\mathrm f}/(v_N^{\mathrm f})^2\le2\)
gives
\[
 \left(v_N^{\mathrm w}/v_N^{\mathrm f}\right)^2-1
       \le\tfrac23(e^\epsilon-1)<e^\epsilon-1.
 \tag{RF27}
\]
Thus one may compute only the free fourth moment and the
two variances. The required relative variance accuracy is
of order \(\epsilon\,\widehat{\mathfrak B}\), rather than a
fixed absolute tolerance. This is an application of the
stronger fourth-order increment theorem; the corresponding
square-root coupling bound would demand unnecessarily
finer accuracy for this particular observable.

## 5. Entire real intervals from finitely many certificates

Suppose \(a=t_0<t_1<\cdots<t_m=b\), and compute certificates
\(\widehat b_i=\widehat{\mathfrak B}(e^{t_i},\epsilon_i)\).
Let \(\ell(t)\) be the piecewise affine interpolation of
\(\log\widehat b_i\), and put \(h_i=t_{i+1}-t_i\).
The elementary interpolation remainder for a \(C^2\)
function with second derivative bounded by \(C_2\) is
at most \(C_2h_i^2/8\). Applying RF2 and RF3 gives
\[
 \boxed{
 |\log\mathfrak B_{e^t}-\ell(t)|
 \le2\max(\epsilon_i,\epsilon_{i+1})
                       +495h_i^2,
 \quad t_i\le t\le t_{i+1}.}
 \tag{RF28}
\]
This is relative error even when all displayed Binder
values are very small.

In particular, with
\[
 \eta=\max_i\{2\max(\epsilon_i,\epsilon_{i+1})
                                  +495h_i^2\},
 \tag{RF29}
\]
one finite family of accepted computations certifies
\[
 e^{-\eta}\min_i\widehat b_i
 \le\mathfrak B_R
 \le e^\eta\max_i\widehat b_i
       \qquad(e^a\le R\le e^b).
 \tag{RF30}
\]
The width of this enclosure is computable from the chosen
mesh and the actual accepted finite values. RF30 does not
postulate a sign for a scale derivative.

For a definite sparse schedule take
\[
 t_k=\sqrt k,\quad R_k=e^{t_k},\quad
 \epsilon_k=\frac1{100(k+1)^2},\quad k\ge1,
 \qquad
 \widehat b_k=\widehat{\mathfrak B}(R_k,\epsilon_k).
 \tag{RF31}
\]
The source support has radius
\(O(R_k\sqrt{\log(k+2)})\). Its ambient free box is the first
one accepted by RF23 or RF26; no asymptotic bound for that
second radius is claimed. If \(\widehat b(R)\) is the
geometric interpolation of the \(\widehat b_k\), then
\[
 \boxed{
 \sup_{R_k\le R\le R_{k+1}}
 \left|\log\frac{\widehat b(R)}{\mathfrak B_R}\right|
 \le2\epsilon_k+
        \frac{495}{(\sqrt{k+1}+\sqrt k)^2}
       \longrightarrow0.}
 \tag{RF32}
\]
Consequently
\[
 \begin{split}
 \mathfrak B_R\to0
       &\quad\Longleftrightarrow\quad\widehat b_k\to0,\\
 \liminf_{R\to\infty}\mathfrak B_R>0
       &\quad\Longleftrightarrow\quad\liminf_{k\to\infty}\widehat b_k>0,\\
 \mathfrak B_R\to b>0
       &\quad\Longleftrightarrow\quad\widehat b_k\to b,\\
 \mathfrak B_R\sim cR^{-\delta}
       &\quad\Longleftrightarrow\quad
          \widehat b_k R_k^\delta\to c
          \quad(c>0,\ \delta\in\mathbb R).
 \end{split}
 \tag{RF33}
\]
For the last line, \(R/R_k\to1\) uniformly in each adjacent
interval, so multiplication by the fixed power introduces
another vanishing relative error. These are faithful transfers
of still-unproved asymptotics, not proofs of any one of them.

## 6. Computation, attribution, and remaining research

RF21--RF26 specify mathematical finite partition functions at
the exact \(\beta_c\). They have not been evaluated here.
A numerical implementation must additionally enclose the
coupling, the Gaussian weights, and arithmetic error.
Session 10's PA5--PA6 permits monotone enclosures of the
couplings and source coefficients; a fixed coarse enclosure
of \(\beta_c\) is not automatically precise enough to make
an arbitrarily small relative test pass. No effective oracle
for \(\beta_c\) or polynomial-time computation is asserted.

The exact sources used are:

* Frozen Phase 1 unit 3.3.2,
  [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md),
  blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7:
  complete source read in this continuation; Sections 1 and 7
  supply the signed fixed-pair form, cone convexity, positive
  nondegeneracy, and Minkowski/convolution inequality.
* Its
  [full-list-gaussian-tail.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/full-list-gaussian-tail.md),
  blob ccb703e10d97abc514ee7b14e985f2efc411deb7:
  complete source read; ST9--ST12 and the positive source-list
  identity already contain the width and relative-tail
  mechanism used in RF8--RF15.
* F. Camia, J. Jiang, C. M. Newman,
  [Monotonicity of Ursell functions in the Ising model,
  arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2),
  Theorem 1, equation (7), and the weighted contraction (18).
  The theorem statement and its zero-field, pair-interaction,
  repeated-occurrence scope were checked in the primary source.
  Its proof is adopted, not newly audited in this batch.
* Session 10,
  [physical-defect-anchors.md](https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-10/work/physical-defect-anchors.md),
  PA2--PA9, complete source read: the physical free/ambient/
  free-ghost construction, Binder enclosure, and linear
  fourth-defect increment are credited inputs. RF23--RF33
  specialize these to a terminating relative certificate
  for the Gaussian all-radius family.
* [finite-gaussian-correlation-certificates.md](finite-gaussian-correlation-certificates.md),
  FG17--FG28: the preceding variance/correlation certificate,
  including its use of critical plus/free equality. The
  published continuity input is Aizenman--Duminil-Copin--Sidoravicius,
  [Random currents and continuity of Ising model's spontaneous
  magnetization, arXiv:1311.1937](https://arxiv.org/abs/1311.1937).
  No new reading or stronger boundary-mixing conclusion from
  that paper is claimed here.

The present application resolves relative approximation and
interpolation costs for one concrete fourth-defect observable.
It supplies no all-scale Binder lower bound, fixed pure-power
field normalization, non-Gaussian field limit, uniqueness of a
scaling limit, or conformal Ward hierarchy. The original
research goal remains open.
