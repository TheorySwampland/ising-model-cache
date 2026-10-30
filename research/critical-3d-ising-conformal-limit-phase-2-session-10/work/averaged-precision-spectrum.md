# Translation averaging, axis spectra, and the nonlocal precision target

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@e476d31912218c7b6f626411a95fdb46ad755a39`.
The complete unit ENTRY, root guide and fixed problem were read.
This is a new author derivation using the fixed-pair PSD input at the
explicitly inherited scope in [NG](nonlinear-surface-gluing.md).
No unchanged checker or physical spin partition sum is rerun.

## 1. Outcome

[CM](critical-mode-gluing.md) shows why a fixed number of modes cannot
repair the basic two-cube precision approximation on large boxes.
Here all eight translates of that approximation are averaged in the
**same physical periodic law**. The result is a scalar Fourier symbol,
and the remaining correction commutes with it. There is consequently
no unestimated soft-to-hard cross block in this particular geometry.

The saved exact eight-spin data, used in three new polynomial
certificates, give the uniform bound

\[
 \widehat H(q)>-\frac3{16}
       +\frac25\sum_{j=1}^3(1-\cos q_j),
 \qquad \frac{2043}{10000}\le\tanh\beta\le\frac14.
 \tag{APS1}
\]

Thus every mode with `sum_j(1-cos q_j)>=1` has true inverse
covariance greater than `17/80`, at every even periodic side at
least four. The missing correction is needed at long wavelengths;
an ambient trace payment alone does not determine its variation there.

A separate original-graph comparison reduces the six-face Perron
target for a free side-M cube to a **one-dimensional axis sum** in
the side-M torus:

\[
 c_M\le \frac{6\beta^2}{M^2}
      \sum_{r=0}^{M-1}\widehat G_{T_M}(2\pi r e_1/M).
 \tag{APS2}
\]

The high-frequency part is now explicitly `O(1/M)`. The unproved
part is the low-frequency axis sum, including the physical torus
susceptibility. An exact identity below identifies the needed
quantity as a **difference of correction symbols**, not their
separate positivity or total trace.

Finally, an exact critical precision with an absolutely summable
second spatial moment would force Gaussian-order source variance
at least `const L^5`. Such a closure cannot realize the problem's
two-point normalization with `Delta_sigma>1/2`. This conditional
obstruction concerns an exact precision closure (or the specified
upper precision control), not finite-range lower bounds or an
iterated sequence of growing patches.

No low-frequency estimate, all-scale surface decay, Binder floor,
or conformal limit is proved.

## 2. Average valid lower matrices, keeping one common law

Let `T_M=(Z/MZ)^3`, M even and M>=4, with the original homogeneous
nearest-neighbor Ising interaction and zero field. Let G_T and
P_T=G_T^{-1} be its covariance and precision. The periodic model is
used as a finite comparison graph; it does not replace the specified
infinite free critical state.

For each `a in {0,1}^3`, partition the torus into translates of
`{0,1}^3` beginning at sites congruent to a modulo two. Start from
independent exact free eight-spin children and add all omitted
original nearest-neighbor bonds. NG16 proves

\[
 P_T\succeq H_a,
 \qquad
 H_a=G_{0,a}^{-1}
   +\sum_{xy\text{ across children}}
       \{a_t(e_xe_x^T+e_ye_y^T)
                     -b_t(e_xe_y^T+e_ye_x^T)\},
 \tag{APS3}
\]

where the scalar `a_t=t^2/(1-t^2)` is not the partition shift a,
`b_t=t/(1-t^2)` and `t=tanh beta`. The comparison remains valid
when H_a is indefinite. All eight comparisons end in the identical
physical G_T. Therefore

\[
 \overline H=\frac18\sum_aH_a,\qquad
 W_T=P_T-\overline H\succeq0.
 \tag{APS4}
\]

Translations permute the eight partitions; hence H-bar, P_T and
W_T all commute with translations and with each other. Each is
diagonal in the same normalized Fourier basis. This is why the
Schur factor in CM26 is unnecessary here. It would be incorrect
to average matrices obtained from different final physical laws.

W_T contains both the improvement in actual edge correlations and
the pinned remainder. It is not the Omega of NG13 alone. The
periodic Fourier argument also does not remove cross-block costs
from the free-boundary CM construction without this averaging and
comparison step.

## 3. The complete symbol from four exact child sectors

Write the saved child covariance as
`(G_2)_{xy}=g_|x-y|(t)` for `x,y in {0,1}^3`, with Hamming distance
and g_0=1. Its four Boolean Fourier eigenvalues are

\[
 \begin{aligned}
 \lambda_0&=1+3g_1+3g_2+g_3,\\
 \lambda_1&=1+g_1-g_2-g_3,\\
 \lambda_2&=1-g_1-g_2+g_3,\\
 \lambda_3&=1-3g_1+3g_2-g_3.
 \end{aligned}
 \tag{APS5}
\]

The multiplicity of lambda_s is `binom(3,s)`. They are strictly
positive because the finite physical covariance is positive
definite. Let Q_d be the inverse child covariance at distance d.
For

\[
 K_d(s)=\sum_j(-1)^j{d\choose j}{3-d\choose s-j},
 \qquad Q_d=\frac18\sum_{s=0}^3K_d(s)\lambda_s^{-1},
 \tag{APS6}
\]

the admissible range of j is understood. A pair of lattice sites
whose displacement has d nonzero coordinates, all equal to +/-1,
lies in one child in fraction `2^{-d}` of the translated partitions.
All other distinct pairs never lie in one child. Each site has
three cut bonds in each partition; a particular nearest-neighbor
bond is a cut bond in half the partitions. With `c_j=cos q_j`,

\[
 \boxed{\quad
 h(q):=\widehat{\overline H}(q)
 =Q_0+3a_t+(Q_1-b_t)(c_1+c_2+c_3)
     +Q_2(c_1c_2+c_1c_3+c_2c_3)+Q_3c_1c_2c_3.
 \quad}
 \tag{APS7}
\]

This is a finite-range lower precision symbol, obtained from physical
eight-spin data. It is not asserted to equal the physical precision.

Its value at the constant mode is exactly the mass in CM7,

\[
 m(t)=h(0)=\lambda_0^{-1}-\frac{3t}{1+t}.
 \tag{APS8}
\]

At a corner `c in {-1,1}^3` with s negative coordinates,

\[
 h_s=\lambda_s^{-1}+3a_t-b_t(3-2s),\qquad
 \frac{h_s-h_0}{2s}
   =b_t+\frac{\lambda_s^{-1}-\lambda_0^{-1}}{2s}
       \quad(s=1,2,3).
 \tag{APS9}
\]

Both sides of a proposed comparison with
`m+d sum_j(1-c_j)` are multiaffine in the c_j. Nonnegativity at
all eight corners is therefore necessary and sufficient for the
comparison throughout `[-1,1]^3`: the interior values are convex
combinations of corner values. It suffices to bound the three
quantities on the right of APS9.

### Exact whole-interval acceptance

The new checker reads the already saved PG disagreement counts.
It transforms them algebraically into polynomials Z and N_s with
`lambda_s=N_s/Z`; no configurations are enumerated. For each
s=1,2,3 it certifies positivity on the entire current interval of

\[
 (1-t^2)Z(N_0-N_s)+2stN_sN_0
                -\frac{4s}{5}(1-t^2)N_sN_0.
 \tag{APS10}
\]

This is the numerator of
`2s(1-t^2)N_sN_0 [b_t+(lambda_s^{-1}-lambda_0^{-1})/(2s)-2/5]`.
All its Bernstein coefficients are strictly positive. The four
N_s also have positive Bernstein coefficients on the interval.

For the mass, GKS gives `lambda_0(t)<=lambda_0(1/4)`, and
`t/(1+t)<=1/5`. The saved rational endpoint value gives

\[
 m(t)\ge\lambda_0(1/4)^{-1}-\frac35> -\frac3{16}.
 \tag{APS11}
\]

Equations APS9--APS11 prove APS1. For orientation only, the three
corner dispersion values lie near `0.4282` at t=0.2043 and near
`0.5390` at t=1/4; none of these decimals is an acceptance test.
The basic mass is negative throughout this interval, as CM already
proved. Translation averaging makes its momentum structure explicit;
it does not create a positive critical mass.

From APS4 and APS1,

\[
 \sum_j(1-\cos q_j)\ge1
 \quad\Longrightarrow\quad
 \widehat P_T(q)>\frac{17}{80},\qquad
 0<\widehat G_T(q)<\frac{80}{17}.
 \tag{APS12}
\]

The checker also constructs the eight approximation matrices on
T_4 at both interval endpoints and compares all 8,192 matrix
entries with APS7's kernel. It does not calculate the covariance
or partition function of the 64-spin torus.

## 4. The critical remainder is a difference, not a trace

Let `w_M(q)=W_T^(q)>=0` be the actual correction symbol. Along
a coordinate axis, APS7 simplifies exactly to

\[
 h(qe_1)=m+d_1(1-\cos q),\qquad
 d_1=b_t+\tfrac12(\lambda_1^{-1}-\lambda_0^{-1})>\frac25.
 \tag{APS13}
\]

Let `chi_M=G_T^(0)=sum_y G_T(0,y)`, the actual finite periodic
susceptibility. Since `P_T^(0)=chi_M^{-1}`, APS4 gives

\[
 \boxed{\quad
 \widehat P_T(qe_1)
  =\chi_M^{-1}+d_1(1-\cos q)
                         +w_M(qe_1)-w_M(0).
 \quad}
 \tag{APS14}
\]

The constant correction is already forced:
`w_M(0)=chi_M^{-1}-m`. In particular CM's `m<-1/100`
forces `w_M(0)>1/100`. Positivity of w_M at every mode, a lower
bound on its total trace, or a determinant payment does not bound
the signed difference in APS14. This is the precise missing input
for this translation-averaged interface.

At exact criticality, chi_M tends to infinity along even M.
Indeed periodic edge addition dominates the susceptibility per site
of the free side-M cube, which diverges by the inherited critical
susceptibility theorem and positivity. Consequently
`w_M(0)->-m(t_c)`. This cancellation is a property of the actual
critical law, not a prescription for tuning an arbitrary candidate
matrix. It gives no rate or control of neighboring modes.

Loop-improved same-path bounds from PG can also be averaged. If
K is a certified upper bound for the even loss and the baseline
odd gain `l=t/(1-t)` is retained, the edge coefficients become
`a=(l-K)/2`, `b=(l+K)/2`. APS7--APS14 keep their form with these
coefficients and `m=lambda_0^{-1}-3K`. The present execution uses
the basic coefficients so that the proof and scope remain directly
comparable with CM; it makes no stronger critical enclosure claim.

## 5. Free cube surfaces require only an axis sum in the comparison torus

Identify the free side-M cube B_M with the vertices of T_M. The
torus contains all its original edges and adds wraparound edges.
GKS gives entrywise

\[
                       G_{B_M}(x,y)\le G_{T_M}(x,y).
 \tag{APS15}
\]

Let P_boundary list the six face occurrences, keeping repetitions
at edges and corners. There are `6M^2` occurrences. The matrices
`Gamma_B=P_boundary G_B P_boundary^T` and the analogous Gamma_T
are entrywise nonnegative, so Perron comparison gives
`lambda_max Gamma_B<=lambda_max Gamma_T`.

Use the Fourier convention
`Ghat(q)=sum_z G_T(0,z) exp(-iq.z)`. The eigenvalues Ghat are
positive because G_T is positive definite. The sum from a fixed
site x to a full face `y_j=a` is

\[
 \sum_{y:y_j=a}G_T(x,y)
 =\frac1M\sum_{r=0}^{M-1}
      e^{2\pi i r(x_j-a)/M}\widehat G_T(2\pi r e_j/M)
 \le\frac1M\sum_{r=0}^{M-1}\widehat G_T(2\pi r e_j/M).
 \tag{APS16}
\]

The inequality follows by taking real parts and `cos<=1`, with
positive Fourier eigenvalues. Cubic symmetry makes the three
right sides equal. Summing the six face contributions and using
the maximum row sum proves

\[
 \lambda_{\max}\Gamma_B
    \le\frac6M\sum_{r=0}^{M-1}\widehat G_T(2\pi r e_1/M),
 \qquad
 c_M:=\frac{\beta^2}{M}\lambda_{\max}\Gamma_B.
 \tag{APS17}
\]

This proves APS2. It is a comparison for the original free cube,
not an assertion that its boundary covariance is circulant. FR's
separate spectral-envelope theorem can then transfer c_M to the
specified original conditional field class, at exactly its recorded
scope. No arbitrary-field Loewner comparison is used. The result
controls this operator norm; FR's noncommuting weighted fourth-trace
target still requires its own estimate.

Represent q in `[-pi,pi)`, and let
`L_M={q=2pi r/M: |q|<pi/2}`. APS12 bounds every omitted axis mode.
Even the crude count of at most M such modes gives

\[
 \boxed{\quad
 c_M\le\frac{6\beta^2}{M^2}
            \sum_{q\in L_M}\widehat G_T(qe_1)
                  +\frac{480\beta^2}{17M}.
 \quad}
 \tag{APS18}
\]

All unknown Fourier dependence has thus been restricted to one
low-frequency line. A sufficient condition for the desired vanishing
surface norm is

\[
                  \sum_{q\in L_M}\widehat G_{T_M}(qe_1)=o(M^2)
                  \quad\hbox{at }t=t_c.
 \tag{APS19}
\]

Since q=0 belongs to L_M, this particular sufficient criterion
requires `chi_M=o(M^2)`. The upper comparison does not prove that
this condition is necessary for the free-cube surface target itself.
Nor is APS19 obtained by evaluating the finite local certificate at
the upper endpoint of the critical coupling enclosure.

### A quantitative target for the correction symbol

For example, fix `1<alpha<2`. Suppose at exact criticality one could
prove, uniformly in even M,

\[
 \begin{gathered}
 \chi_M\le A M^\alpha,\\
 w_M(qe_1)-w_M(0)
       \ge c|q|^\alpha-d_1(1-\cos q),
       \qquad 0<|q|<\pi/2,
 \end{gathered}
 \tag{APS20}
\]

with A,c positive and independent of M. Then APS14 and a convergent
one-dimensional series give

\[
 \begin{split}
 \sum_{q\in L_M}\widehat G_T(qe_1)
 &\le M^\alpha
   \left[A+\frac{2}{c(2\pi)^\alpha}
                          \left(1+\frac1{\alpha-1}\right)\right],\\
 c_M&\le C_{A,c,\alpha,\beta_c}M^{\alpha-2}+O(M^{-1}).
 \end{split}
 \tag{APS21}
\]

Both premises in APS20 are open here. They are a concrete sufficient
target, not a consequence of the positive correction or of a finite
child contraction. The natural exponent relation would be
`alpha=3-2Delta_sigma`; this observation does not import a finite
torus scaling theorem from the requested infinite-state limit.

## 6. An exact finite-range precision closure would miss the target

The distinction between the original short-range **interaction**
and its generally nonlocal **inverse covariance** matters. Consider
the following conditional closure claim for the exact infinite
critical covariance: it has an even translation-invariant precision
kernel p(z), acting as its inverse quadratic form, with

\[
 \sum_z(1+|z|^2)|p(z)|<\infty,
 \qquad \widehat p(0)=\sum_zp(z)=0.
 \tag{APS22}
\]

The zero at the origin is the critical massless condition. Under a
continuous summable inverse representation it is required by the
diverging susceptibility. The argument here explicitly assumes this
exact inverse representation; it does not claim it from finite-energy
bounds or from entrywise correlations.

For any finitely supported real f,

\[
 \begin{split}
 \langle f,Pf\rangle
 &=-\frac12\sum_zp(z)\sum_x(f(x+z)-f(x))^2\\
 &\le\frac12\left(\sum_z|z|^2|p(z)|\right)
                    \sum_{j=1}^3\|\nabla_j f\|_2^2.
 \end{split}
 \tag{APS23}
\]

The last inequality follows by telescoping each lattice translation
and Cauchy--Schwarz, or from
`|exp(iq.z)-1|^2<=|z|^2 sum_j |exp(iq_j)-1|^2`.
Choose a nonzero smooth compactly supported profile phi and
`f_L(x)=phi(x/L)`. Its squared norm is of order L^3 and its
gradient energy is O(L). The inverse-form Cauchy--Schwarz inequality
then gives

\[
 \operatorname{Var}\left(\sum_x\phi(x/L)\sigma_x\right)
 =\langle f_L,Gf_L\rangle
 \ge\frac{\|f_L\|_2^4}{\langle f_L,Pf_L\rangle}
 \ge c_\phi L^5.
 \tag{APS24}
\]

If the denominator vanishes, the inverse-form statement instead
forces an infinite variance, which is already incompatible with
the proposed finite-moment closure. No assumption about an Ising
spectral gap is involved.

The problem's field normalization at `a=1/L` would make this lower
bound proportional to `L^(2Delta_sigma-1)`, diverging for every
`Delta_sigma>1/2`. Hence APS22 cannot hold together with the full
requested second-moment convergence. In particular an exact
finite-range critical precision cannot be the intended closure.

This does not rule out the finite-range lower precision APS7, nor
successive larger patches whose precision corrections develop an
unbounded second spatial moment. It explains why a growing bootstrap
must permit nonlocal precision structure, even though the original
physical action has only nearest-neighbor bonds. A volume-order
local damping budget can coexist with the still-unpaid long-wavelength
requirement APS14--APS20.

## 7. Records, provenance, and next step

The new [checker](averaged-precision-certificate.py) and
[record](averaged-precision-certificate.json) certify three positive
dispersion polynomials, the four sector numerator signs, the endpoint
mass slack, and both finite translation identities. The saved PG
record is identified by a SHA-256 digest. All acceptance arithmetic
is integer/rational; the report's decimals are diagnostic only.

```sh
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/averaged-precision-certificate.py
```

Inherited inputs are NG12--NG16 (the actual-law Loewner comparison
using the recorded fixed-pair PSD theorem), PG's saved child counts,
CM's critical mass obstruction, FR's separately stated conditional
spectral envelope, and the critical susceptibility divergence already
used in SG/LR/CM. The present translation averaging, axis reduction,
polynomial dispersion acceptance, and conditional precision-closure
obstruction are author derivations. They have not received an
independent review.

The next useful quantity is the scale-dependent correction difference
`w_M(qe_1)-w_M(0)` in the original periodic comparison law, together
with its susceptibility. Positive diagonal, determinant or trace
payments need an additional spatial or momentum argument before
they can establish that difference. All-scale capture, the Binder
floor and the full original conformal-limit proposition remain open.
