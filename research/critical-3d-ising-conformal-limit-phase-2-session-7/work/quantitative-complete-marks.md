# Explicit rates for complete exponentially localized bond marks

**Fourteenth-batch continuation.** [Whole cluster-environment transport](cluster-environment-transport.md) uses QCM37 in a collision-trace estimate to compare the entire empirical environment measure on growing windows, with a simultaneous complete-locality-class bound. It permits a bond-dependent mark choice once per cluster, retains each chosen function's random IIC mean, and pays the corresponding complete fields and magnetic source experiments. It does not replace GCR's response-weighted merger law by the static cluster bias.

Date: 2026-10-29, America/Los_Angeles. Thirteenth exploration batch.
Starting main: 2b532354e5aa6f78bc9cc850e06634421e28062e.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations using the inherited current splitting
and critical bounds identified below; not independent review,
formal certification or a claim of priority.

The previous [IM](cluster-iic-scalar-identification.md), IM38,
keeps a local approximation error and a fixed-window endpoint
constant. It does not control the latter as the window grows.
This note pays that dependence explicitly. In particular it
gives a nonzero observation-scale rate for the **complete**
exponentially localized marks in CC/BD and GF, at each fixed
hardness in their stated construction range.

The rate is slow. Define
\[
 {\cal L}_3(x)=\log\log\log(e^{e^e}+x),\qquad
 \mathfrak r_c(x)=\exp[-c\,{\cal L}_3(x)^{1/3}].
 \tag{QCM1}
\]
The constants are mathematical bounds, not numerically certified
critical parameters. The spatial approximation radius is now an
explicit function of the source scale, with its count-window cost
included. Section 8 uses the late concurrent UQR and the companion
CIP input packages to make the rate uniform through both endpoints
of the normalized hardness family.

During integration, main advanced to
1b06ccbc400418ef9e568767ae95ea48c3e18d9f. Session 8's [GWR]
sharpens the total-degree polynomial count and retains the endpoint
laws convolved until their final recovery. Those improvements are
adopted below. The positive-real-cube deconvolution supplies the
additional improvement in the admissible count-window dimension.

## 1. Model, mark class, and statement

Fix \(g>0\), the actual nearest-neighbor quartic critical free
state, its physical current, and the exact own-sign FK lift
used in IM. Write
\[
 H(y)=E[s_0s_y],\qquad
 \nu_g=\hbox{the rooted own-sign FK IIC law}.
\]
For \(L\ge1\), a bond cylinder in \(B_L\) may depend on all
nearest-neighbor bonds with endpoints in that box. Enlarging
the box by one includes the incident count stars needed for
its radial/FK lift.

Assume a real bond mark \(f\) has approximants \(f^{[L]}\) with
\[
 \|f\|_\infty,\ \|f^{[L]}\|_\infty\le K,\qquad
 \|f-f^{[L]}\|_\infty\le K e^{-\kappa L},
 \qquad \kappa>0 .
 \tag{QCM2}
\]
The support is a full finite bond window, not a record of a
globally selected cluster's membership. Uniform rooted
exponential bond norms in CC/BD/GF imply QCM2 after decreasing
\(\kappa\) and increasing \(K\). For a complex mark use its
real and imaginary parts.

For a nonzero nonnegative summable source \(w\), use IM's
definitions
\[
 V_w=E\Big(\sum_xw_xs_x\Big)^2,\quad
 \chi_w=V_w/\|w\|_2^2,\quad W_C=\sum_{x\in C}w_x,
\]
\[
 \mathbb Q_w(d\omega,C)=V_w^{-1}W_C^2\mathbb P(d\omega),
 \qquad
 \eta_{C,w}(f)=W_C^{-1}\sum_{x\in C}w_x f_x .
 \tag{QCM3}
\]
The coefficient is the already identified number
\(a_g(f)=\nu_g(f)\).

**Complete-mark rate.** There are positive fixed-model
constants \(C,c\), depending also on \(K,\kappa\), such that
\[
 \sup_{|y|_\infty\ge D}
 \left|E\big[(f_0-a_g(f))(f_y-a_g(f))
                              \mid0\leftrightarrow y\big]\right|
                 \le C\mathfrak r_c(D).
 \tag{QCM4}
\]
Consequently, for every fixed \(1\le p<\infty\),
\[
 \boxed{\quad
 \|\eta_{C,w}(f)-a_g(f)\|_{L^p(\mathbb Q_w)}
                   \le C_p\mathfrak r_{c_p}(\chi_w).
 \quad}
 \tag{QCM5}
\]
All sources in QCM3 are included with the same constants.
The bounds are meaningful when the displayed susceptibility
or separation grows. Enlarging constants covers the remaining
bounded range.

Section 6 also proves, through all real radii, a complete-field
\(L^p(H_{-5})\) rate and an entire-source rate of this form.
These compare the marked field with its own model's sign
field at the same observation scale. They do not construct
a same-model scaling limit or compare different priors.

## 2. Count budgets linear in the number of observed edges

The following improvement over the Hölder step in QMC6 is
useful before any coefficient extraction. Let \(F\) contain
\(m\ge1\) edges in a graph of maximum degree six, and put
\(N_F=\sum_{e\in F}n_e\). Allow a source packet of fixed total
mass at most \(2k\), and couplings \(0\le J_e\le\beta_c(g)\).

Given amplitudes and a complete parity configuration, the
counts are independent parity-restricted Poisson variables.
The inequalities used in QMC6, multiplied over \(F\), give
\[
 E[e^{tN_F}\mid r,\eta]
 \le\exp\left(mt+(e^t-1)\beta
                         \sum_{ab\in F}r_ar_b\right).
 \tag{QCM6}
\]
Here at most \(m\) edges have odd parity. If \(V(F)\) is the
incident vertex set, bounded degree gives
\[
 \sum_{ab\in F}r_ar_b
 \le\frac12\sum_{v\in V(F)}\deg_F(v)r_v^2
 \le3\sum_{v\in V(F)}r_v^2,\qquad |V(F)|\le2m .
\]
Set \(c_t=3\beta(e^t-1)\). Apply the joint amplitude estimate
QMC5 directly, instead of replacing \(t\) by \(mt\) through
Hölder. This proves
\[
 \boxed{\quad
 E^A e^{tN_F}
 \le\exp\left\{mt+2m\left(S_kc_t+\frac{c_t^2}{4g}\right)\right\}
 \le \exp\{A_{g,k}m(1+t+e^{2t})\},\qquad t\ge0 .
 \quad}
 \tag{QCM7}
\]
The explicit \(S_k\) is QMC4. Constants are uniform in the
finite graph, source positions, locations of \(F\), and
allowed couplings. The estimate passes to fixed-source
infinite currents and local IIC limits by the established
local convergence and Fatou.

Mixtures retain the same budget. Products of current laws
on disjoint coordinate blocks retain it by adding their
edge counts and their logarithmic moment bounds. A fixed
number of convolutions merely multiplies \(A_{g,k}\).
Only \(k=1\), vacuum laws and a fixed number of such products
are needed below.

This moment lemma is also uniform in any parameter family
for which the amplitude bound used above has common
constants. It does not make the subsequent critical splitting
estimate uniform in that family.

## 3. Total-degree PGF extraction and real-cube deconvolution

### 3.1 A polynomial coefficient bound with explicit dimension cost

Let \(P\) be a polynomial of **total** degree at most \(N\)
in \(m\) variables. The sharper count in concurrent GWR2 gives
\[
 \sum_\alpha|[z^\alpha]P|
       \le4^m14^N\,\|P\|_{[0,1]^m}.
 \tag{QCM8}
\]
Here is its short proof. Expand
\(P((1+t_1)/2,\ldots,(1+t_m)/2)\)
in tensor Chebyshev polynomials. Only multiindices
\(|j|_1\le N\) occur: the one-variable change between powers
and Chebyshev polynomials is triangular, and tensoring it
cannot increase total degree.

The cosine integral formula bounds each tensor coefficient
by \(2^m\|P\|_\infty\). The recurrence for \(T_j(2z-1)\)
gives its coefficient \(\ell^1\) norm at most \(7^j\),
as in QSI14. There are
\(\binom{m+N}{N}\le2^{m+N}\) allowed multiindices.
Multiplying proves QCM8, including \(N=0\).
This separates the dimension cost from the total-degree cost.

Now let \(p,q\) be laws on \(\mathbb N_0^m\) obeying
\[
 E_p e^{t|n|_1},\ E_qe^{t|n|_1}
           \le B_t:=\exp\{A m(1+t+e^{2t})\}.
 \tag{QCM9}
\]
Assume their PGFs differ by at most \(0\le\delta\le1\)
on \([0,1]^m\). Truncate their difference at total count
\(|n|_1\le N\). Both the discarded coefficient mass and
the supremum error on the real cube are at most
\(T_N=2B_t e^{-t(N+1)}\). QCM8 gives
\[
 2\|p-q\|_{\rm TV}
       \le4^m14^N(\delta+T_N)+T_N .
 \tag{QCM10}
\]

Choose the **fixed** \(t=2\log14\), and
\(N=\lfloor t^{-1}\log(1/\delta)\rfloor\) when \(N\ge1\).
Then \(14^N\delta\le\delta^{1/2}\) and
\(T_N\le2B_t\delta\). The remaining range follows from
\(1\le14\delta^{1/2}\). At \(\delta=0\), let
\(N\to\infty\) in QCM10. Since
\(\log B_t\le C_A m\), this proves
\[
 \boxed{\quad
 \|p-q\|_{\rm TV}
       \le \exp\{C_A(m+1)\}\,\delta^{1/2}.
 \quad}
 \tag{QCM11}
\]
The right side may be replaced by its minimum with one.
This is GWR3 with a specified exponent and a common fixed
exponential moment budget.

### 3.2 Additive deconvolution on the positive real cube

Let \(P,Q,R\) be count laws, with \(P,Q\) satisfying QCM9
and \(R(0)\ge e^{-Bm}\).
For \(z\in[0,1]^m\), positivity of the coefficients gives
\(r(z)\ge R(0)\). If
\(\epsilon=\|P*R-Q*R\|_{\rm TV}\), their PGFs therefore
satisfy
\[
 |p(z)-q(z)|\le2e^{Bm}\epsilon .
 \tag{QCM12}
\]
Apply QCM11 when the right side is below one; otherwise
use the trivial TV bound. Thus
\[
 \boxed{\quad
 \|P-Q\|_{\rm TV}
       \le \exp\{C_{A,B}(m+1)\}\,\epsilon^{1/2}.
 \quad}
 \tag{QCM13}
\]
This division is only on the positive real cube. No
nonvanishing assertion is made on a complex unit polydisc.
The moment budget at \(t=2\log14\) is paid by QCM7;
the conclusion does not follow from only a first fixed
exponential moment if that larger budget is unavailable.

The vacuum current noise has the needed atom bound.
CI9 and the one-site second-moment bound give
\[
 \mathsf P^0(n_F=0)
 \ge\exp\left[-\beta\sum_{ab\in F}G(a,b)\right]
 \ge e^{-B_gm}.
 \tag{QCM14}
\]
The same statement holds for two windows at arbitrary
separation and for the relevant independent product noises.
QCM7 supplies \(A\) for all deconvolved signal laws.

The two lemmas QCM11 and QCM13 are uniform whenever \(A,B\)
are common. Unlike the small-complex-polydisc recovery
bound, QCM13 has no exponent inversely proportional to
the number of coordinates. The critical splitting
estimate, used next, has its own model constants.

## 4. Tracking the endpoint theorem with growing windows

We first use the finite-support splitting experiment in
QE11, supplied by QC30–QC35. For each sufficiently large
endpoint cutoff \(D\), it has
\[
 U_D\subset B_{2D^{1/8}}\setminus B_{c_g(\log D)^{1/4}},
 \qquad \epsilon_D\le C_g(\log\log D)^{-1/2},
\]
\[
 \sup_{|y|_\infty\ge D}
       \|\alpha_{D,y}-\alpha_{D,\infty}\|_1
                   \le C_gD^{-1/8}\log D .
 \tag{QCM15}
\]
Its comparison is in complete total-current TV. It has no
observation-window dimension in its error. The late UQR13
makes these constants common on every \([g_0,\infty]\);
the normalized global extension is specified in Section 8.
The unchanged splitting proof is adopted, not independently
re-audited.

Let \(F,J\) be current edge windows contained in \(B_L\)
about their respective endpoints, with
\(m=|F|+|J|\). Enlarge \(m\) if a root star must be included.
For constants depending initially on the fixed model, impose
\[
 D\ge D_g,\qquad L+1\le c'_g(\log D)^{1/4}.
 \tag{QCM16}
\]
The constant \(c'_g>0\) is small enough that both windows
stay clear of every intermediate endpoint in QCM15.

All window constants in the following implementation
are bounded by
\[
 {\cal A}_{g,m}:=\exp\{C_g(m+1)\},
 \tag{QCM17}
\]
after increasing \(C_g\) a fixed number of times. Products,
fixed positive powers, and polynomial factors in \(m\) are
absorbed by this class.

First, apply UD's two-remote-source estimate to each
observed edge separately, after translating that edge to
the origin. The only local offsets in this use are zero
and one nearest-neighbor vector. With the fixed UD
exponent \(1/4<1/3\), this gives
\[
 {\cal D}_K(x,y)
       \le C_g|K|\,d(K,\{x,y\})^{-1/4}
 \tag{QCM18}
\]
when the distance is large. Here \({\cal D}_K(x,y)\)
is QE1 for the two-source packet at \(x,y\).
There is no unspecified constant depending on the
diameter of \(K\). The vacuum two-window PGF error is
at most \(C_g|F||K|\,d(F,K)^{-2}\), directly from QE2–QE3.

Apply QCM11 to QE8. A source-free window at distance
\(r\) from the two sources costs at most
\({\cal A}_{g,m}r^{-1/8}\), in addition to its explicitly
bounded vacuum cross-window contribution.
Inside QCM15, all such replacement costs are at most
\[
 q_{D,m}:={\cal A}_{g,m}(\log D)^{-1/32}.
 \tag{QCM19}
\]
The first split current's remote window has a smaller
power error in \(D\). The same bound pays the one-window
source-free replacement by a vacuum current.

We adopt the convolved-endpoint ordering of GWR7.
Let \(V_F=\mathsf P^0|_F\) and
\(Q_{D,\infty,F}=\sum_u\alpha_{D,\infty}(u)
                                  \mathsf P^{0u}|_F\).
Project QCM15 to \(F\), replace the source-free split
current by \(V_F\), and keep that vacuum convolved.
Taking the remote endpoint to infinity with fixed \(D,F\)
uses the already identified IIC and gives
\[
 \begin{split}
 \|Q_{D,\infty,F}*V_F-\mathsf I_g|_F*V_F\|_{\rm TV}
                              &\le\epsilon_D+q_{D,m},\\
 \sup_{|y|\ge D}
 \|\mathsf P^{0y}|_F*V_F-\mathsf I_g|_F*V_F\|_{\rm TV}
  &\le C_g\epsilon_D+C_gq_{D,m}
                          +C_gD^{-1/8}\log D .
 \end{split}
 \tag{QCM20}
\]
The first statement has no weight error in this limit.
The second retains the finite-endpoint weight error.
No additive inversion has yet been applied.

For two windows, apply the finite QE factorization within
each of the two independent split currents, then add
their two-window counts. The mixture has factors
\[
 [\mathsf P^{0u}|_F*V_F]\otimes
             [\tau_y\mathsf P^{uy}|_{J+y}*V_J].
\]
The remote factor is paid by the second convolved
estimate QCM20 at cutoff \(D/2\), because
\(|y-u|\ge D/2\). The first-end mixture is paid by
its first line, with the finite weight error retained.
Hence the two-window sum-current law is within
\(C_g(\epsilon_D+q_{D,m}+D^{-1/8}\log D)\)
of the product of the two IIC-plus-vacuum windows.

The actual two-window vacuum law differs from
\(V_F\otimes V_J\) by at most \({\cal A}_{g,m}D^{-1}\),
using its PGF cross-window estimate and QCM11.
Replace the product vacuum by this actual vacuum.
Only then apply QCM13, once. It follows that
\[
 \boxed{\quad
 \sup_{|y|_\infty\ge D}
 \|\mathsf P^{0y}|_{F,J+y}
             -\mathsf I_g|_F\otimes\mathsf I_g|_J\|_{\rm TV}
 \le {\cal A}_{g,m}(\log\log D)^{-1/4}
 \quad}
 \tag{QCM21}
\]
under QCM16. Indeed the remaining contributions after
the square root are powers of \(\log D\) or \(D\),
with prefactors already in \({\cal A}_{g,m}\), and are
smaller than the displayed double-logarithmic term.
No threshold depending on an untracked window constant
has been introduced.

In particular \(m\le c_g\log\log\log D\), with a small
enough fixed coefficient, gives TV error at most
\(C_g\exp[-c'_g\log\log\log D]\).
Two full boxes of radius
\(c_g(\log\log\log D)^{1/3}\) are therefore admissible.
The new information step is the positive-real-cube
deconvolution QCM13, combined with GWR's sharper
polynomial coefficient count and convolved mixture.
No limit against an unbounded complete exterior record
is claimed.

## 5. Complete FK marks and an explicit localization radius

### 5.1 The own-sign normalization and the exact FK kernel

As in IM2, multiply the physical current by the two
own-sign endpoint tilts
\[
 t_s(n)=M_{d_0(n)}/M_{d_0(n)+1}.
\]
Log-convexity of the radial moments gives
\(0<t_s\le M_1^{-1}\). Their joint normalizer has a
positive lower bound uniform in the remote endpoint:
QCM7 puts both root degrees below one fixed finite
cutoff with probability at least one half; on that
event both \(t_s\)'s have a fixed positive lower bound.
The IIC normalizer is likewise positive.

Bounded tilting and normalization therefore multiply
QCM21 by only a fixed \(g\)-dependent constant.
Adjoin the complete incident count stars, and apply
the exact own-sign radial kernels and independent
zero-count FK sprinkles. The kernels are products on
the two disjoint windows, so total variation contracts.
For every bounded finite-window mark with norm at most
\(K\), this yields
\[
 e_{f,g}(D)
 \le C_g K^2\exp\{C_g(m+1)\}
                         (\log\log D)^{-1/4}.
 \tag{QCM22}
\]
Here \(e_{f,g}\) is the centered conditional product
modulus in IM9. Centering is at the same IIC law.
No physical-root radial kernel is substituted for
the changed own-sign root kernel.

### 5.2 Exponential locality spends the dimension budget

For the approximants in QCM2, the two completed count
windows have \(m\le C(L+1)^3\). Changing both marks
and their IIC means costs at most \(C K^2e^{-\kappa L}\).
Thus QCM22 gives
\[
 e_{f,g}(D)
 \le C_gK^2\left[
       e^{-\kappa L}
       +\exp\{C_g(L+1)^3\}(\log\log D)^{-1/4}
                  \right]
 \tag{QCM23}
\]
whenever QCM16 holds.

Choose a sufficiently small fixed \(a_g>0\) and
\[
 L=\max\{1,\lfloor a_g{\cal L}_3(D)^{1/3}\rfloor\}.
 \tag{QCM24}
\]
For all sufficiently large \(D\), QCM16 is automatic.
The choice of \(a_g\) makes the logarithm of the
exponential prefactor at most
\(\frac1{32}\log\log\log D\).
The second term in QCM23 is then at most a fixed
inverse power of \(\log\log D\), while the first is
bounded by \(C\mathfrak r_c(D)\).
That proves QCM4. Bounded \(D\) is absorbed by increasing
the constant, so no unquantified growing-support threshold
is left in the statement.

### 5.3 Empirical means and all fixed biased moments

IM12, the physical infrared upper bound and the bounded
own-sign tilt give
\[
 E_{\mathbb Q_w}|\eta_{C,w}(f)-a_g(f)|^2
 \le C_{g,K}(1+D)^2/\chi_w+C e^{-c{\cal L}_3(D)^{1/3}}.
 \tag{QCM25}
\]
Indeed \(H(y)\le M_1^{-2}G(y)\), and hence
\(\sum_{|y|\le D}H(y)\le C_g(1+D)^2\).
Choose \(D=\chi_w^{1/4}\) when \(\chi_w\) is large.
The first term is \(O(\chi_w^{-1/2})\); the triple logarithm
of \(D\) is asymptotic to that of \(\chi_w\), so a decrease
of \(c\) gives QCM5 at \(p=2\).

The variable in QCM25 is bounded by \(2K\). For \(p>2\),
use \(E|X|^p\le(2K)^{p-2}E|X|^2\); for \(1\le p<2\)
use monotonicity of probability \(L^p\) norms. This proves
QCM5 for every fixed \(p\). In particular the complete
empirical variance and the source-dependent mean error
have explicit moduli.

## 6. Complete fields, every fixed moment, and entire sources

Fix the same positive reference bump as IM16 and set
\[
 V_R^s=E\left(\sum_x f_0(x/R)s_x\right)^2,\qquad
 \Phi_R^f(u)=(V_R^s)^{-1/2}\sum_xu(x/R)s_xf_x,
 \quad
 \mathcal R_R^f=\Phi_R^f-a_g(f)\Phi_R^1 .
 \tag{QCM26}
\]
All real \(R\ge1\) are allowed. The inherited critical
bound is \(V_R^s\ge c_gR^{13/3}\).
Let
\[
 S_4(u)=\sup_x(1+|x|)^4|u(x)|,\qquad
 P(u)=\sum_{z\in\mathbb Z^3}
                     \sup_{x\in z+[0,1]^3}|u(x)|.
\]
The conditional-color comparison and physical Gaussian
source bound used in IM18/GF9 give, for every bounded
bond mark \(h\),
\[
 \|\Phi_R^h(u)\|_p
       \le C_g\|h\|_\infty\sqrt p\,P(u)
       \le C_g\|h\|_\infty\sqrt p\,S_4(u),\qquad p\ge2 .
 \tag{QCM27}
\]
This controls absolute sampled coefficients by the cube
argument; no smoothness of \(|u|\) is assumed.

Use IM19 and split the residual covariance at distance
\(D\). Cauchy–Schwarz for the translated sampled source,
\(\sum_x|u(x/R)|^2\le C R^3S_4(u)^2\), pays the near
part. The absolute-source Gaussian variance bound pays
the far part. QCM4 therefore gives
\[
 E|\mathcal R_R^f(u)|^2
 \le C_{g,K}S_4(u)^2
       \left[R^{-4/3}(1+D)^2+\mathfrak r_c(D)\right].
 \tag{QCM28}
\]
Choose \(D=R^{1/3}\). The polynomial term is
\(O(R^{-2/3})\), and the other term has the same
triple-logarithmic modulus after changing constants.
Thus
\[
 \|\mathcal R_R^f(u)\|_2
       \le C S_4(u)\mathfrak r_c(R).
 \tag{QCM29}
\]
Constants \(c\) in this note may decrease between
successive displayed conclusions. This convention
absorbs square roots and fixed interpolation powers.

For \(p>2\), interpolate QCM29 with the \(L^{2p}\)
bound in QCM27. Its interpolation weight on \(L^2\)
is \(1/(p-1)>0\). The case \(p\le2\) is immediate.
Consequently
\[
 \boxed{\quad
 \|\mathcal R_R^f(u)\|_p
          \le C_p S_4(u)\mathfrak r_{c_p}(R),
                \qquad 1\le p<\infty .
 \quad}
 \tag{QCM30}
\]
The estimate is uniform over the mark ball QCM2 and
bounded Schwartz source sets. No convergence of the
residual's Gaussian exponential norm is inferred.

For the Hermite convention
\[
 \|T\|_{-5}^2=\sum_{\gamma\in\mathbb N_0^3}
               (1+|\gamma|)^{-10}|T(e_\gamma)|^2,
\]
GT19 gives \(S_4(e_\gamma)\le C(1+|\gamma|)^3\).
There are \(O((m+1)^2)\) indices of order \(m\), so
\(\sum_\gamma(1+|\gamma|)^{-10}S_4(e_\gamma)^2<\infty\).
Apply Minkowski in \(L^{p/2}\) for \(p\ge2\), or first
use \(p=2\) for smaller \(p\). QCM30 proves
\[
 \boxed{\quad
 \|\Phi_R^f-a_g(f)\Phi_R^1\|_{L^p(H_{-5})}
                 \le C_p\mathfrak r_{c_p}(R),
                  \qquad 1\le p<\infty .
 \quad}
 \tag{QCM31}
\]
The same underlying configuration and coloring couples
every mark and every Schwartz test.

For finitely many marks \(f_j\), tests \(u_j\), and
complex parameters \(z_j\), write
\[
 A_R(z)=\sum_j z_j\Phi_R^{f_j}(u_j),\qquad
 B_R(z)=\sum_j z_j a_g(f_j)\Phi_R^1(u_j).
\]
Uniform Gaussian source envelopes hold on every compact
parameter set. Applying
\(|e^A-e^B|\le|A-B|(e^{\operatorname{Re}A}
+e^{\operatorname{Re}B})\) and Cauchy–Schwarz gives
\[
 \sup_{z\in K}|E e^{A_R(z)}-E e^{B_R(z)}|
                  \le C_K\mathfrak r_c(R).
 \tag{QCM32}
\]
Apply the same bound on a slightly larger polydisc and
Cauchy's formula to obtain the rate for every fixed
source derivative. All fixed mixed moment comparisons
are included. The generating functions themselves,
rather than a zero-free logarithm, are used.

For real source parameters, Jensen bounds the magnetic
tilt denominators below by one, since the odd sources
are centered by fair coloring. The same estimate also
pays the full configuration likelihood comparison
\[
 \|\mathbb P^{A_R}-\mathbb P^{B_R}\|_{\rm TV}
       +|\log E e^{A_R}-\log E e^{B_R}|
                 \le C_K\mathfrak r_c(R).
 \tag{QCM33}
\]
Both tilts are of the actual common spin/bond law.
Projection to a physical marginal or to the whole
unmarked field contracts total variation. This is an
actual source-experiment statement, with no inference
about an untilted infrared limit.

## 7. Application and the remaining changing-parameter gap

For sufficiently large fixed \(g\), CC's full conditional
radius \(\rho\), its corrected representative \(q\), and
BD's \(q^{[2]}\) have the norm property QCM2. Their IIC
coefficients equal \(c_g=\ell_s^{-1}\) by IM25.
QCM5 now gives an explicit modulus for their complete
squared-source-mass empirical laws. It retains every
hardening order.

At any fixed \(\tau>0\) where \(b'(\tau)\) exists, GF2
also supplies QCM2 for
\[
 a_\tau-\lambda(\tau)\rho
 =\partial_\tau\rho+b'(\tau)\partial_\beta\rho
                      -\lambda(\tau)\rho .
 \tag{QCM34}
\]
Its IIC mean is zero, by the exact definition of
\(\lambda\). The theorem thus pays a fixed-parameter
radius modulus for GF's complete source-drift residual.
There is no differentiated asymptotic identity and no
derivative of the IIC functional.

There is also a fixed-model array version. Let every
\(f_{R,x}\) satisfy the same QCM2 bounds, with arbitrary
deterministic dependence on the site and scale. Put
\[
 \mathcal R_R(u)=(V_R^s)^{-1/2}\sum_xu(x/R)s_x
       [f_{R,x}(\theta_x\omega)-\nu_g(f_{R,x})].
\]
The two-window TV bound controls every bounded pair of
tests on those windows, not only two translates of the
same test. Its centered product estimate is therefore
uniform in both chosen marks. The near/far argument and
the conditional-color envelope are otherwise unchanged.
Consequently
\[
 \sup_{(f_{R,x})}\|\mathcal R_R\|_{L^p(H_{-5})}
                     \le C_p\mathfrak r_{c_p}(R).
 \tag{QCM35}
\]
No spatial or scale regularity of the array is required.
The comparison field has deterministic site coefficients
\(\nu_g(f_{R,x})\), which need not be a common scalar.
The entire-source and real-tilt conclusions likewise hold
with those coefficients kept inside the comparison source.
This uniformity changes the marks inside one fixed model;
it does not change the critical prior with the array.

The preceding derivation was written with fixed-model
constants so that its dependence on the input package is
visible. The late uniform extension below pays those
constants rather than silently integrating a pointwise
bound along a changing prior.

The covariance with the complete extensive bond action,
different-prior macroscopic matching, an effective
own-critical alphabet rate, same-model scale convergence,
and the original fixed-power non-Gaussian conformal limit
remain outside the result.

## 8. Uniform rates on the normalized compactification

### 8.1 The independent quantitative input package

On each physical half-line \(g\in[g_0,\infty]\), the new
session-8 UQR1–UQR13 supplies common count moments,
vacuum floors, spatial response bounds and the full
splitting estimate QCM15. Its reflected-current argument
retains both inverse-temperature factors before choosing
the common critical spatial constant. Those sections
were read directly; a pointwise bubble theorem alone
would not supply this conclusion.

The companion [CIP](compactified-current-projection.md)
extends that input accounting to
\[
 {\cal K}=[0,\infty],\qquad
 z=\alpha(g)\phi,\quad \alpha(g)=\min(g^{1/4},1),\quad
 \lambda_g=\beta_c(g)/\alpha(g)^2 .
 \tag{QCM36}
\]
At zero the normalized prior is \(e^{-z^4}\); at infinity
it is the symmetric Ising prior. The model at \(g=0\)
is an interacting pure-quartic critical model.
CIP1–CIP17 gives the positive bounded coupling corridor,
uniform normalized local moments, the exact invariance
of the current under rescaling, and common own-sign
tilt bounds.

We use **CIP35–CIP37 as the quantitative package**:
the direct linear-volume count bound, the common strong
spatial lower bound with its retained \(\lambda^2\)
factors, and the common complete-current splitting law
and weight estimate. The single-edge UD response also
has common constants by CIP's normalized spatial
estimates. Those three package estimates are derived
before, and independently of, the present complete-mark
conclusions. We do not use CIP38 or any complete-mark
consequence to prove them.

Consequently QCM9, QCM14–QCM19 have common constants on
\({\cal K}\). Repeating their finite-window argument
gives
\[
 \boxed{
 \sup_{\substack{g\in{\cal K}\\ |y|_\infty\ge D}}
 \|\mathsf P_g^{0y}|_{F,J+y}
                 -I_g|_F\otimes I_g|_J\|_{\rm TV}
 \le e^{C(m+1)}(\log\log D)^{-1/4},
 \quad L+1\le c(\log D)^{1/4},\ D\ge D_0 .}
 \tag{QCM37}
\]
The constants no longer depend on hardness. A small
common multiple of \({\cal L}_3(D)\) tested edges,
or box radius \(c{\cal L}_3(D)^{1/3}\), is admitted.

### 8.2 Complete empirical and field laws

Let \(f_g\), or \(f_{g,R,x}\), range over a common
QCM2 ball. No regularity in \(g,R,x\) is required.
Use each parameter's own \(\nu_g\) mean.

For the FK lift, the normalized own-sign tilt is
\(\widehat M_d(g)/\widehat M_{d+1}(g)\).
Its common upper bound follows from
\(\inf_g\widehat M_1(g)>0\). A fixed degree cutoff
has common positive probability by CIP35, and the
finitely many moment ratios on that cutoff have a
common positive minimum. Thus the two-endpoint
normalizers also have a common positive lower bound.
The exact same-parameter radial/FK kernels contract TV.
The hard endpoint is included with unit radii; no
cross-parameter radial TV convergence is needed.

The proof of QCM23–QCM25 is now uniform, and yields
\[
 \boxed{\begin{split}
 &\sup_{g\in{\cal K}}e_{f_g,g}(D)
                               \le C\mathfrak r_c(D),\\
 &\|\eta_{C,w}(f_g)-\nu_g(f_g)\|_{L^p(\mathbb Q_{g,w})}
                     \le C_p\mathfrak r_{c_p}(\chi_{g,w})
             \quad(g\in{\cal K},\ p<\infty).
 \end{split}}
 \tag{QCM38}
\]
Every nonnegative source in QCM3 is allowed. Its own
susceptibility remains the argument of the modulus.

For fields, only a coarse common near-diagonal bound
is required. The same positive tilt normalizers give
\(c\widehat G_g(y)\le H_g(y)\le C\widehat G_g(y)\).
CIP's coarse axial lower estimate and MMS imply
\(V_{R,g}^s\ge cR^4\); the infrared upper bound gives
\(\sum_{|y|\le D}H_g(y)\le CD^2\).
The normalized current-ratio/GHS comparison used in
IM18 has common constants, so the Gaussian envelope
QCM27 is uniform as well.

Therefore the global version of the bracket in QCM28
is \(R^{-1}(1+D)^2+\mathfrak r_c(D)\).
Choose \(D=R^{1/4}\), giving polynomial cost
\(O(R^{-1/2})\). The same interpolation and Hermite
summation prove
\[
 \boxed{
 \sup_{\substack{g\in{\cal K}\\(f_{g,R,x})\ {\rm in\ QCM2}}}
 \|\mathcal R_{R,g}\|_{L^p(H_{-5})}
                     \le C_p\mathfrak r_{c_p}(R).
 }
 \tag{QCM39}
\]
Here the residual array is defined as in QCM35, using
the parameter's own sign reference variance and its own
IIC coefficients. Entire bounded complex source sets,
all fixed source derivatives, and the real magnetic
tilt TV/log-normalizer conclusions QCM32–QCM33 have
the same common moduli.

For finite positive \(g\), changing to normalized
coordinates leaves signs, current laws and FK bonds
unchanged. QCM39 is therefore precisely the original
same-model sign-field assertion, with the normalized
units used only to prove its uniform constants.
The complete CC/BD radius marks meet QCM2 in their
sufficiently large-hardness range; no such construction
is automatically assigned to unbounded marks at the
weak endpoint.

### 8.3 A quantitative complete source drift on the critical path

On GF's fixed sufficiently small hardening interval,
the family QCM34 has common \(K,\kappa\) by GF2 and
\(\|b'\|_\infty<\infty\). Its IIC mean is exactly zero.
The reference retained and sign variances are uniformly
comparable there. Consequently QCM39 gives
\[
 \boxed{
 \operatorname*{ess\,sup}_{0<\tau\le T}
                    \epsilon_R(\tau)
           \le C\mathfrak r_c(R),\qquad
 \int_0^T\epsilon_R(\tau)\,d\tau
           \le CT\mathfrak r_c(R).
 }
 \tag{QCM40}
\]
The same estimate applies to each fixed finite source
family on compact complex source sets. This quantifies
GF36's complete coefficient-drift remainder.

The finite-graph integration and thermodynamic limit
retain GF's order. No quantitative finite-volume
derivative limit is inferred, and no derivative of the
IIC functional is taken. The extensive bond-geometry
covariance in GF35 is still an additional, unpaid
quantity.

## 9. Sources and read scope

- Session 8 [QMC], QMC2–QMC8, was read for the complete-parity
  radial law, explicit joint amplitude exponential bound,
  conditional count kernels and fixed-source passage.
  QCM6–QCM7 replaces its last Hölder step by a bounded-degree
  sum. The same direct estimate was obtained concurrently
  in GWR1/UQR3 and is credited there; it is not a new
  quartic integrability premise.
- Session 8 [QSI], Section 3, was read for the PGF extraction
  proof. The sharper total-degree coefficient count GWR2
  is adopted in QCM8, and GWR3 supplies the PGF extraction
  scope with its explicit exponential-volume cost.
- Session 8 [CI], Sections 3–4 and 6.4, was read for the
  vacuum atom, common finite mixture and local-IIC passage.
  QCM12–QCM13 uses real-cube positivity to track the
  deconvolution constant.
- Session 8 [QE], Sections 1–4, was read for the precise
  source-correct two-window PGF identity and the ordered
  mixture/deconvolution proof. Its QE11 supplies the
  inherited QC30–QC35 splitting experiment exactly as
  quoted in QCM15. That unchanged splitting proof is
  not independently re-audited here.
- Session 8 [GWR], Sections 1–5 through GWR8, and [UQR],
  Sections 1–4 through UQR13, were read directly at the
  late commit 1b06ccbc. GWR2–GWR3 supplies the sharper
  coefficient count; GWR7 supplies the convolved-endpoint
  ordering. QCM12–QCM13 is the positive-real-cube
  deconvolution used after those steps.
- [CIP](compactified-current-projection.md), CIP1–CIP17
  and its late Section 9, was read for the normalized
  family and the independent CIP35–CIP37 package. The
  global argument uses those input estimates rather
  than the downstream complete-mark statements.
- Session 8 [UD], Sections 1–4, was read for the unrestricted
  two-source response. It is used only with a single
  nearest-neighbor observation edge before summation,
  which makes its spatial constant independent of the
  growing window.
- [IM](cluster-iic-scalar-identification.md), IM12 and
  IM16–IM39, supplies the exact empirical identity,
  fixed coefficient, source envelopes and common law.
  [CC](cluster-coefficient-response.md),
  [BD](bond-observable-response.md), and
  [GF](critical-geometric-flow.md) supply the complete
  rooted mark constructions at their stated hardness range.
  [GT](global-completion-transport.md), GT19, supplies the
  explicit Hermite seminorm bound.

The new uniform endpoint rates are credited to the
UQR/CIP input accounting and the explicit inversion above.
They are not attributed to Panis's qualitative Ising
endpoint theorem alone. The normalized weak endpoint,
the hard endpoint and the source units are retained
throughout the global continuation.

[QMC]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-multisource-comparison.md
[QSI]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-source-cluster-intrusion.md
[CI]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-current-limit-identification.md
[QE]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-endpoint-mixing.md
[UD]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/unrestricted-source-decoupling.md


[GWR]: https://github.com/TheorySwampland/ising-model-cache/blob/1b06ccbc400418ef9e568767ae95ea48c3e18d9f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/growing-window-current-projection.md
[UQR]: https://github.com/TheorySwampland/ising-model-cache/blob/1b06ccbc400418ef9e568767ae95ea48c3e18d9f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/uniform-quartic-rates.md

