# One Gaussian source tests the complete scalar field projection

Date: 2026-10-28, America/Los_Angeles. Ninth exploration batch,
starting at main cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
The research lead reread the complete root guide and unit ENTRY.
Other units remain read-only. These are author derivations,
not independent verification or a literature-priority claim.

## 1. Outcome and the precise matching problem

Fix a sufficiently large finite \(g\), and use the actual critical
quartic free state at \(\beta=\beta_c(g)\). The physical field
\(\phi_x\) and its sign \(s_x=\operatorname{sign}\phi_x\) stay on
their original common probability space. The sign law is this
quartic model's own marginal; it is not the original Ising law.

Recent session-7 and session-8 results reduce physical/sign matching
to a cluster coefficient under squared-source-mass bias. They retain
two obligations: concentration of that coefficient and a common
limiting scalar for the source family. This note pays the passage
from one specifically chosen source to the whole Schwartz family.
It does not prove the remaining one-source limit.

The publication refresh adds a bridge to session 8's new
cluster-walk criterion: a product-sech source has both a
strictly positive Fourier transform and bounded logarithmic
gradient. Section 8 proves the same one-source reduction for
it and connects one attainable-rooted-mean condition to the
complete field. The Gaussian itself does not meet that
cluster-walk profile hypothesis.

Put
\[
 \psi_R(x)=e^{-|x|^2/(2R^2)},\quad
 S_R=\sum_x\psi_R(x)s_x,\quad
 X_R=\sum_x\psi_R(x)\phi_x,\quad R\ge1,
\]
\[
 V_R=E S_R^2,\quad A_R=E X_R^2,\quad U_R=E(X_RS_R),
 \quad c_R=U_R/V_R,
 \quad
 d_R^2=\frac{A_R}{V_R}-c_R^2.
 \tag{GS1}
\]
Thus \(c_R\) is the optimal regression coefficient for this one
Gaussian source, and \(d_R\) is its normalized residual standard
deviation. All three matrix entries are ordinary two-point
quantities in the actual coupled model.

The new conclusions are:

1. If \(d_R\to0\), the same running scalar \(c_R\) matches the
   physical and sign fields for every Schwartz source, in one
   common negative Hermite norm and at every fixed moment order.
   No source-dependent scalar is needed.
2. It suffices to establish this premise at dyadic radii. In fact,
   for every \(\lambda\ge1\),
   \[
   \boxed{
     d_{\lambda R}\le\lambda^3d_R,\qquad
     |c_{\lambda R}-c_R|\le\lambda^3d_R.}
   \tag{GS2}
   \]
   These are exact inequalities on the unchanged law.
3. The coefficients \(c_R\) are bounded above and away from zero.
   Under \(d_R\to0\) they are slowly varying. A fixed scalar
   exists precisely when their separate amplitude drift converges.
   The sufficient budget
   \[
                         \sum_{n\ge0}d_{2^n}<\infty
   \tag{GS3}
   \]
   pays both the projection and that fixed scalar, with a
   quantitative tail bound below.
4. Equivalently, the one-source projection premise is
   \(\operatorname{Corr}(X_R,S_R)\to1\). To select a fixed scalar,
   one must additionally prove convergence of \(c_R\), or of
   \(A_R/V_R\), or pay the signed drift in Section 6.

The equivalence proved here concerns strong matching under the
original physical/sign coupling. Equality of possible limiting
laws by some different mechanism need not imply this coupled
\(L^2\) criterion. No scaling limit, fixed-\(g\) universality,
or original magnetic amplitude is asserted to have been selected.

## 2. Uniform source bounds on the actual coupled law

Write \(r_x=|\phi_x|\), retain the actual FK bonds \(\omega\),
and set \(\rho_x(\omega)=E[r_x\mid\omega]\).
Session 7's CC20--CC23 give, uniformly in the complete bond record,
\[
 0<m_0\le\rho_x(\omega)\le M_0<\infty,\qquad
 \sup_{\omega,x}\sum_y
       |\operatorname{Cov}(r_x,r_y\mid\omega)|\le C_g.
 \tag{GS4}
\]
The constants can be uniform for sufficiently large \(g\);
the present scale comparisons keep \(g\) fixed. The stronger
microscopic order \(C_g=O(g^{-1})\) is not needed for the
one-source extension.

Given \(\omega\), the radii and fair cluster colors are independent.
For any nonnegative summable source \(w\), let
\[
 S(w)=\sum_xw_xs_x,\quad X(w)=\sum_xw_x\phi_x,\quad
 T(w)=E[X(w)\mid s,\omega]=\sum_xw_xs_x\rho_x(\omega).
\]
If \(W_C=\sum_{x\in C}w_x\), color orthogonality gives
\[
 m_0 E S(w)^2\le E[X(w)S(w)]\le M_0 E S(w)^2,
\]
\[
 m_0^2 E S(w)^2
 \le E X(w)^2
 \le M_0^2 E S(w)^2+C_g\|w\|_2^2.
 \tag{GS5}
\]
For the second upper bound, use total variance conditional on
\((s,\omega)\). Restricting the absolute covariance-row estimate
in GS4 to diagonal cluster blocks only decreases its bound.
Also \(E S(w)^2\ge\|w\|_2^2\), since
\(E s_xs_y=P(x\leftrightarrow y)\ge0\).
Consequently
\[
 m_0\le c_R\le M_0,\qquad
 m_0^2\le A_R/V_R\le C,\qquad d_R\le C.
 \tag{GS6}
\]

For an integer \(M>3\), use the Schwartz seminorm
\[
                 p_M(f)=\sup_z(1+|z|)^M|f(z)|.
\]
Partition the lattice into translates of a cube of side
\(\lceil R\rceil\). In one such cube, a positive constant times
the translated Gaussian \(\psi_R\) dominates the indicator.
The sign covariance is nonnegative, so the cube sum has
standard deviation at most \(C\sqrt{V_R}\), uniformly in its
translation. Minkowski's inequality, followed by summing the
supremum of \(|f(x/R)|\) on the cubes, proves
\[
 \frac{\|S(f(\cdot/R))\|_2}{\sqrt{V_R}}
 +\frac{\|X(f(\cdot/R))\|_2}{\sqrt{V_R}}
                         \le C_M p_M(f).
 \tag{GS7}
\]
For the physical field apply GS5 to the absolute source.
Physical two-point correlations are nonnegative. The estimate
does not need a critical exponent or an angular covariance.

The corresponding fixed-moment bound is
\[
 \frac{\|S(f(\cdot/R))\|_p+\|X(f(\cdot/R))\|_p}
      {\sqrt{V_R}}
                  \le C_p p_M(f),\qquad 1\le p<\infty.
 \tag{GS8}
\]
Here is a direct way to retain the actual sign law. For \(w\ge0\),
conditional color products and \(\rho_x\ge m_0\) give
\[
 E e^{tS(w)}
 \le E e^{(t/m_0)T(w)}
 \le E e^{(t/m_0)X(w)}
 \le \exp\!\left(\frac{t^2E X(w)^2}{2m_0^2}\right).
 \tag{GS9}
\]
The middle inequality is conditional Jensen, and the last is
the inherited physical quartic GHS envelope. Symmetry handles
negative \(t\). Signed sources use their absolute coefficient
envelopes before the color comparison. GS5 and the cube bound
give GS8, and a uniform sub-Gaussian envelope in units of
\(\sqrt{V_R}\). This is not an assumed GHS theorem for the
generated sign action.

These estimates hold for infinite Gaussian and Schwartz sources
by truncation. Their coefficients are absolutely summable at
each fixed \(R\), and the one-site moments are finite.

## 3. Positive spectral quadratic forms and the exact scale bound

We need only the following elementary form of the classical
positive spectral representation. Let \(Y_x\) be any centered,
stationary real field with finite second moments. If two
absolutely summable lattice coefficient sequences satisfy
\[
 |\widehat u(k)|\le L|\widehat v(k)|
                  \quad(k\in[-\pi,\pi]^3),
\]
then
\[
                         \|Y(u)\|_2\le L\|Y(v)\|_2.
 \tag{GS10}
\]

For completeness, this implication can be proved without an
assumption of summable correlations. For
\(\Lambda_N=\{0,\ldots,N-1\}^3\), set
\[
 q_N(k)=\frac1{|\Lambda_N|}
                E\left|\sum_{x\in\Lambda_N}Y_xe^{ik\cdot x}\right|^2
                         \ge0.
 \tag{GS11}
\]
The Fourier coefficient at \(z\) is
\(E(Y_0Y_z)\prod_i(1-|z_i|/N)_+\).
For any \(u\in\ell^1\), expanding the integral gives
\[
 \int_{[-\pi,\pi]^3}|\widehat u(k)|^2q_N(k)
                         \frac{dk}{(2\pi)^3}
                   \longrightarrow E|Y(u)|^2.
 \tag{GS12}
\]
Dominated convergence is justified by
\(|E(Y_0Y_z)|\le E Y_0^2\) and
\(\sum_{x,y}|u_xu_y|<\infty\).
Multiply the pointwise multiplier inequality by \(q_N\),
integrate, and pass to the limit. This proves GS10.

Poisson summation for the sampled Gaussian gives exactly
\[
 \widehat\psi_R(k)
 =(2\pi)^{3/2}R^3
       \sum_{m\in\mathbb Z^3}
          e^{-R^2|k+2\pi m|^2/2}>0.
 \tag{GS13}
\]
For \(\lambda\ge1\), comparison term by term yields
\[
             0<\widehat\psi_{\lambda R}(k)
                      \le\lambda^3\widehat\psi_R(k).
 \tag{GS14}
\]
Therefore, for every stationary field \(Y\),
\[
                  \|Y(\psi_{\lambda R})\|_2
                        \le\lambda^3\|Y(\psi_R)\|_2.
 \tag{GS15}
\]
For the sign field additionally \(V_{\lambda R}\ge V_R\),
because \(\psi_{\lambda R}\ge\psi_R\) and its correlations
are nonnegative.

Apply GS15 to the stationary field \(Y_x=\phi_x-c_Rs_x\),
where \(c_R\) is deterministic. Optimality of \(c_{\lambda R}\)
and Cauchy--Schwarz give
\[
 \begin{split}
 d_{\lambda R}
  &\le
   \frac{\|X(\psi_{\lambda R})-c_RS(\psi_{\lambda R})\|_2}
        {\sqrt{V_{\lambda R}}}
   \le\lambda^3d_R\sqrt{V_R/V_{\lambda R}},\\
 |c_{\lambda R}-c_R|
  &=\frac{|E[(X(\psi_{\lambda R})-c_RS(\psi_{\lambda R}))
                                S(\psi_{\lambda R})]|}
          {V_{\lambda R}}\\
  &\le\lambda^3d_R\sqrt{V_R/V_{\lambda R}}.
 \end{split}
 \tag{GS16}
\]
This proves GS2. No positivity of the residual's individual
covariance entries was used. Its positive quadratic form,
established by GS11--GS12, is the relevant property.

In particular, for \(2^n\le R\le2^{n+1}\),
\[
              d_R\le8d_{2^n},\qquad
              |c_R-c_{2^n}|\le8d_{2^n}.
 \tag{GS17}
\]
Vanishing error on the dyadic radii therefore controls the
complete real-mesh phase. The model parameters must be the
same on both sides; GS16 does not compare distinct calibrated
temperature or softness laws.

## 4. One Gaussian controls every Fourier band

Let \(\chi\in C_c^\infty(\mathbb R^3)\) equal one on the unit
ball and vanish outside the radius-two ball, with \(0\le\chi\le1\).
For \(K\ge1\), define the band-limited Schwartz function
\[
                  \widehat f^{\,K}(\xi)
                         =\chi(\xi/K)\widehat f(\xi).
 \tag{GS18}
\]
Use the continuous Fourier convention
\(\widehat f(\xi)=\int e^{-i\xi\cdot x}f(x)\,dx\).
If \(2K<\pi R\), no translated Fourier support contributes
inside the lattice fundamental domain, so
\[
 \widehat{f^{\,K}(\cdot/R)}(k)
       =R^3\chi(Rk/K)\widehat f(Rk).
 \tag{GS19}
\]
Its support has \(|Rk|\le2K\). The central Gaussian term in
GS13 is at least \((2\pi)^{3/2}R^3e^{-2K^2}\) there. Hence
\[
 \left|\widehat{f^{\,K}(\cdot/R)}(k)\right|
       \le C\|\widehat f\|_\infty e^{2K^2}
                                  \widehat\psi_R(k).
 \tag{GS20}
\]
Applying GS10 to \(Y=\phi-c_Rs\) gives
\[
 \frac{\|X(f^{\,K}(\cdot/R))-c_RS(f^{\,K}(\cdot/R))\|_2}
      {\sqrt{V_R}}
                     \le C\|\widehat f\|_\infty e^{2K^2}d_R.
 \tag{GS21}
\]

For every integer \(N\), the Schwartz cutoff estimate is
\[
                        p_M(f-f^{\,K})\le C_{f,M,N}K^{-N}.
 \tag{GS22}
\]
It follows directly by Fourier inversion and integration by
parts: differentiate \((1-\chi(\xi/K))\widehat f(\xi)\)
up to order \(M\), and use the rapid decay of every derivative
of \(\widehat f\) on \(|\xi|\ge K\). Derivatives of the cutoff
carry only nonpositive powers of \(K\).
Apply GS7 to this tail, using the bounded \(c_R\) in GS6.
We obtain the quantitative one-source extension
\[
 \boxed{
 \frac{\|X(f(\cdot/R))-c_RS(f(\cdot/R))\|_2}{\sqrt{V_R}}
       \le C_f e^{2K^2}d_R+C_{f,N}K^{-N},
 \qquad 1\le K<\pi R/2.}
 \tag{GS23}
\]
For each fixed \(K\), the first term tends to zero if \(d_R\to0\);
then send \(K\to\infty\). Thus no lower variance bound for the
signed source \(f\) is required. All sources use \(V_R\).

There is also an explicit slow modulus. For sufficiently small
\(0<d_R\le1\) and sufficiently large \(R\), take
\[
 K=\frac14\min\{R,\sqrt{\log(e+d_R^{-1})}\}.
\]
The large-error and small-\(R\) cases can be absorbed into the
uniform bound GS7. For every fixed \(a>0\), GS23 then implies
\[
 \boxed{
 \frac{\|X(f(\cdot/R))-c_RS(f(\cdot/R))\|_2}{\sqrt{V_R}}
 \le C_{f,a}\left[
     \{\log(e+d_R^{-1})\}^{-a}+R^{-2a}\right].}
 \tag{GS24}
\]
Indeed the low-frequency term is at most \(C_fd_R^{7/8}\),
and GS22 can be taken at order at least \(2a\).
No rate for \(d_R\) itself is proved.

The strict positivity of the Gaussian Fourier transform matters.
The argument does not replace this source by an arbitrary
positive bump whose Fourier transform may have zeros.

## 5. Whole-field and all-moment consequences

Define the two random distributions on their actual common space:
\[
 \mathcal X_R(f)=\frac{\sum_xf(x/R)\phi_x}{\sqrt{V_R}},
 \qquad
 \mathcal S_R(f)=\frac{\sum_xf(x/R)s_x}{\sqrt{V_R}}.
 \tag{GS25}
\]
Their lattice sums define tempered distributions almost surely:
weighted absolute sums have finite expectation using stationary
one-site moments. GS8 supplies a common Schwartz seminorm
for every fixed moment.

Let \(h_\nu\), \(\nu\in\mathbb N^3\), be the Hermite basis.
Its weighted supremum seminorms satisfy
\(p_M(h_\nu)\le C(1+|\nu|)^b\) for some finite \(b\).
Choose \(s>b+3/2\) and write
\[
 \|T\|_{-s}^2
       =\sum_{\nu\in\mathbb N^3}(1+|\nu|)^{-2s}|T(h_\nu)|^2.
 \tag{GS26}
\]
For each fixed basis function GS23 makes the residual's second
moment tend to zero. GS8 gives uniformly bounded higher moments,
so interpolation makes its every fixed \(L^p\) norm tend to zero.
The same GS8 bound dominates the Hermite series. Minkowski's
inequality in \(L^{p/2}\), followed by dominated summation, gives
\[
 \boxed{
 d_R\to0
 \quad\Longrightarrow\quad
 \|\mathcal X_R-c_R\mathcal S_R\|_{L^p(H_{-s})}\to0
            \quad\text{for every fixed }1\le p<\infty.}
 \tag{GS27}
\]
For \(p<2\) use the second-moment result. One sufficiently
negative Hermite norm works for all fixed \(p\), since only
the constants \(C_p\), not the source seminorm, change in GS8.

Consequently all fixed mixed Schwartz moments of
\(\mathcal X_R\) and \(c_R\mathcal S_R\) agree asymptotically.
The proof is a telescoping product expansion and Hölder,
with GS8 paying the remaining factors. The same uniform
sub-Gaussian envelope and an exponential-segment estimate
give convergence of their multivariate generating functions
on every compact complex source set. These are coupling
and moment comparisons, not a selection of either field law.

For a nonzero nonnegative smooth profile \(f\) which is positive
on a ball, its own sign variance is comparable to \(V_R\).
The upper bound is GS7. For the lower bound, tile the lattice
by translates of a cube inside the positivity ball, at scale \(R\).
Minkowski bounds the Gaussian sum by a constant times that
cube's standard deviation; positivity bounds the cube sum
by a constant times \(S(f(\cdot/R))\).
Thus the optimal regression coefficient of any such positive
profile differs from \(c_R\) by \(o(1)\) under \(d_R\to0\).
Arbitrary signed profiles retain the common \(V_R\);
their individual variance need not have a positive lower bound.

For a fixed real \(c\), regression orthogonality gives exactly
\[
 \frac{E(X_R-cS_R)^2}{V_R}
                         =d_R^2+(c_R-c)^2.
 \tag{GS28}
\]
Together with GS27 this proves the promised equivalence:
\[
 \boxed{
 \|\mathcal X_R-c\mathcal S_R\|_{L^p(H_{-s})}\to0
 \text{ for every fixed }p
 \quad\Longleftrightarrow\quad
 d_R\to0\ \text{and}\ c_R\to c.}
 \tag{GS29}
\]
Necessity uses the continuous Gaussian test in the \(L^2\)
matching statement. Sufficiency also uses the uniform
\(L^p(H_{-s})\) bound for \(\mathcal S_R\).

Writing \(r_R=U_R/\sqrt{A_RV_R}\), the identity
\[
                    d_R^2=(A_R/V_R)(1-r_R^2)
 \tag{GS30}
\]
and GS6 show \(d_R\to0\) if and only if \(r_R\to1\).
If this holds, \(c_R-\sqrt{A_R/V_R}\to0\).
Thus convergence of one additional variance ratio selects
the fixed scalar as well. Dyadic versions suffice by GS17.

## 6. The actual scalar drift and its sufficient summability budget

Assume first only \(d_R\to0\). GS2 and GS6 show, for every
fixed \(\lambda>0\),
\[
                 c_{\lambda R}/c_R\longrightarrow1.
 \tag{GS31}
\]
The Gaussian coefficient is slowly varying, but bounded slow
variation alone does not imply convergence.

A more informative exact drift uses
\[
 q_R(x)=\frac{|x|^2}{R^2}\psi_R(x)
                         =\partial_{\log R}\psi_R(x).
\]
Absolute source summability justifies differentiation. The joint
physical/sign law is translation and coordinate-reflection
invariant, so its cross-covariance is even. Therefore
\[
 \boxed{
 \gamma_R:=\frac{dc_R}{d\log R}
   =\frac{2E[(X_R-c_RS_R)S(q_R)]}{V_R}.}
 \tag{GS32}
\]
Indeed \(U_R'=2E[X_RS(q_R)]\) and
\(V_R'=2E[S_RS(q_R)]\).
The pointwise bound \(q_R\le(4/e)\psi_{\sqrt2R}\), sign
covariance positivity, and GS15 give
\[
 \boxed{|\gamma_R|\le\frac{16\sqrt2}{e}\,d_R.}
 \tag{GS33}
\]
This is an actual Gaussian cross-source observable, not a
formal derivative of an asymptotic approximation.
In particular, fixed-scalar selection has the exact signed
primitive formulation
\[
 c_R=c_1+\int_1^R\gamma_t\,\frac{dt}{t},\qquad
 c_R\to c\in(0,\infty)
 \ \Longleftrightarrow\
 \int_1^\infty\gamma_t\,\frac{dt}{t}
                  \text{ converges finitely}.
 \tag{GS34}
\]
The positive bounds in GS6 keep any limiting scalar finite
and nonzero. The integral need not converge absolutely.

The budget GS3 is a useful sufficient condition. GS17 gives
\[
 |c_{2^{n+1}}-c_{2^n}|\le8d_{2^n},
\]
so the dyadic coefficients are Cauchy. For
\(2^n\le R\le2^{n+1}\), their limit \(c\) satisfies
\[
 \boxed{
 |c_R-c|\le16\sum_{k\ge n}d_{2^k},\qquad
 d_R\le8d_{2^n}.}
 \tag{GS35}
\]
Combining GS23 or GS24 with this bound pays the whole-field
fixed-scalar error. Equivalently one may assume
\(\int_1^\infty d_R\,dR/R<\infty\). This integral and GS3
are equivalent up to harmless constants: GS2 bounds \(d_R\)
above by \(8d_{2^n}\) on the \(n\)-th block and bounds
\(d_{2^{n+1}}\) above by \(8d_R\) throughout that block.

Only \(d_R\to0\) gives \(\gamma_R\to0\), which is insufficient
for GS34. A bounded positive scalar such as
\(1+\frac14\sin(\log\log(e^e+R))\) is slowly varying and has
derivative tending to zero without a limit. This is a scalar
illustration of the logical gap, not an actual-model example.
The new bounds do not prove that such behavior occurs here.

## 7. The remaining first-color gate is now one Gaussian experiment

For completeness, connect the new criterion to the exact cluster
objects already identified by session 7. Under the probability
measure
\[
 \mathbb Q_R(dr,d\omega,C)
        =\frac{W_C(\psi_R)^2}{V_R}\mathbb P(dr,d\omega),
 \qquad
 R_{C,R}=
   \frac{\sum_{x\in C}\psi_R(x)r_x}{W_C(\psi_R)},
 \tag{GS36}
\]
its NG41/CC3 identities are precisely
\[
                 c_R=E_{\mathbb Q_R}R_{C,R},
             \qquad d_R^2=\operatorname{Var}_{\mathbb Q_R}(R_{C,R}).
 \tag{GS37}
\]
These identities are inherited. The new consequence is that
concentration for this one Gaussian-biased cluster law, plus
its mean's amplitude convergence, suffices for the entire
Schwartz field comparison. Separate selected-cluster limits
for every source shape are unnecessary for this implication.

CC24 pays the conditional radial part of GS37 by
\((v+O(v^2))/\chi_{\rm eff}(\psi_R)\), \(v=(8g)^{-1}\).
CC40--CC44 further replace the complete coefficient by
\[
 \widehat\rho_x(\omega)
     =z_{g,\beta}+O_\kappa(v^2),\qquad
                z_{g,\beta}=1+v(6\beta-\tfrac32),
 \tag{GS38}
\]
with a vanishing field error at fixed \(g\).
They consequently locate any scalar selected by GS29 within
\(Cv^2\) of \(z_{g,\beta_c(g)}\). The interval has nonzero
width at fixed \(g\). It is not a proof of concentration or
of the signed convergence in GS34.

The Fourier and phase arguments here retain every hardening
order and do not average the geometric mark under the
unbiased bond law. They require no IIC uniqueness premise.
What remains is an actual estimate forcing
\(r_R\to1\), and then the finite signed drift or a sufficient
summability bound. Neither follows from conditional radial
concentration or from a small fixed \(O(g^{-2})\) coefficient.

All scale comparisons were on one fixed critical law. They
do not remove an extensive interaction-score response,
control arbitrary finite pressure-calibration paths, or pay
a relative critical-tube estimate. Matching the quartic sign
law to the original Ising law, selecting a fixed original
magnetic amplitude, and proving the full non-Gaussian
conformal limit remain separate open obligations.

## 8. A product-sech bridge to the concurrent cluster-walk criterion

The concurrent session-8
[conditional-amplitude-mark-matching.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/conditional-amplitude-mark-matching.md),
read in full at 581647a3f1438600ed03cb349662f6169a96bf9d,
proves a growing-time smoothing estimate for the exact corrected
mark \(q_x=\widehat\rho_x\) in GS38. Its geometric argument
requires a strictly positive Schwartz profile with bounded
\(\nabla\log f\), CM7. The Gaussian fails that condition.

A source meeting both that condition and the present spectral
requirements is
\[
 \theta(z)=\prod_{j=1}^3\operatorname{sech}z_j,\qquad
 |\nabla\log\theta|\le\sqrt3,\qquad
 \widehat\theta(\xi)=
      \pi^3\prod_{j=1}^3\operatorname{sech}(\pi\xi_j/2)>0.
 \tag{GS39}
\]
Every derivative of \(\theta\) is exponentially decreasing,
so it is Schwartz. The Fourier identity can be derived directly.
Integrate \(e^{-i\xi z}/\cosh z\) around the rectangle with
vertices \(-L,L,L+i\pi,-L+i\pi\). The vertical integrals
vanish as \(L\to\infty\); the top and bottom sum to
\((1+e^{\pi\xi})\int_{\mathbb R}e^{-i\xi x}/\cosh x\,dx\).
The only pole is \(i\pi/2\), with residue
\(-i e^{\pi\xi/2}\). Thus
\[
 \int_{\mathbb R}\frac{e^{-i\xi x}}{\cosh x}\,dx
       =\frac{2\pi e^{\pi\xi/2}}{1+e^{\pi\xi}}
       =\frac{\pi}{\cosh(\pi\xi/2)}.
 \tag{GS40}
\]
Taking the product proves GS39, including positivity.

Define \(V_R^\theta,c_R^\theta,d_R^\theta\) by replacing
\(\psi_R\) with \(\theta_R(x)=\theta(x/R)\) in GS1.
Its periodized Fourier transform has positive terms:
\[
 \widehat\theta_R(k)
   =R^3\sum_{m\in\mathbb Z^3}\widehat\theta(R(k+2\pi m)).
 \tag{GS41}
\]
Since every factor \(\operatorname{sech}(\pi\xi_j/2)\)
decreases with \(|\xi_j|\), each term gives
\(\widehat\theta_{\lambda R}\le\lambda^3\widehat\theta_R\)
for \(\lambda\ge1\). Also \(\theta_{\lambda R}\ge\theta_R\)
pointwise. Consequently GS2, GS16--GS17, and the dyadic
fixed-scalar budget GS35 hold for these theta quantities.

On the band \(|Rk|\le2K\), the central term in GS41 is at least
\(\pi^3R^3e^{-\pi\sqrt3K}\), because
\(\operatorname{sech}u\ge e^{-|u|}\).
The proof of GS20--GS23 therefore gives
\[
 \frac{\|X(f(\cdot/R))-c_R^\theta S(f(\cdot/R))\|_2}
      {\sqrt{V_R^\theta}}
 \le C_f e^{\pi\sqrt3K}d_R^\theta+C_{f,N}K^{-N},
                 \qquad 1\le K<\pi R/2.
 \tag{GS42}
\]
The source-tail bound has the same justification as before.
Indeed
\[
             C^{-1}V_R\le V_R^\theta\le C V_R.
 \tag{GS43}
\]
The upper bound is GS7 applied to \(\theta\). For the lower,
\(\theta(z)\ge e^{-\sum_j|z_j|}
\ge e^{-3/2}e^{-|z|^2/2}\), and use nonnegative sign
covariance. Thus changing the reference profile introduces
no unpaid vanishing variance.

The whole-field proof in Section 5 now applies to \(\theta\).
Apply the Gaussian version to the theta test, or the theta
version to the Gaussian test, and use GS43 and optimality of
the respective regression coefficients. This proves
\[
 \boxed{
 d_R\to0\quad\Longleftrightarrow\quad d_R^\theta\to0,
 \qquad
 |c_R-c_R^\theta|\to0
       \text{ under these equivalent conditions}.}
 \tag{GS44}
\]
In particular a fixed scalar selected with either source is
the same scalar for the entire Schwartz family. There is no
assertion that the two selected-cluster empirical laws themselves
have the same limits.

Here is the precise connection to the concurrent note. For
\(w_R=\theta_R\), let \(\Lambda_R^\theta\) be its CM23 law of
the cluster's weighted empirical rooted bond measure under
squared-source-mass bias. Let \(q_0\) be its complete bounded
continuous corrected mark, CM4. Its CM38--CM41, with the
vanishing physical replacement error retained, say
\[
 d_R^\theta\to0,\quad c_R^\theta\to c
 \quad\Longleftrightarrow\quad
 \eta(q_0)=c\quad\text{almost surely under every attainable
 subsequential law }\Lambda^\theta.
 \tag{GS45}
\]
The premise concerns only limits actually obtained from this
theta-biased construction. Those limits already retain the
concurrent reversibility, infinite-root-cluster, mass-transport,
degree/intensity and radial Ward constraints. Arbitrary invariant
measures are not added to the condition.

Combining GS45, GS44 and GS29 proves that this one attainable
theta-rooted-mean condition is equivalent to strong fixed-scalar
matching of the whole physical/sign Schwartz field. This pays
the passage from one admissible profile to the common source
family in the concurrent interface. It does not prove its
common mean.

For this same profile the concurrent CM22 smoothing estimate
applies directly for every \(t_R=o(R^2)\):
\[
 \frac{\|X(\theta_R)-
       \sum_x\theta_R(x)s_xP_{t_R}q(\tau_x\omega)\|_p}
      {\sqrt{V_R^\theta}}
 \le \epsilon_{R,p}
       +C_{g,p}v^2
          \left(\frac{\sqrt{t_R}}R+\frac{t_R}{R^2}\right)
                       \longrightarrow0.
 \tag{GS46}
\]
Here \(\epsilon_{R,p}\) is its actual complete physical-mark
replacement error, tending to zero. The time window and
profile hypothesis are unchanged. No cluster mixing time,
uniqueness of a rooted limit, or ergodicity of its invariant
mean has been inferred.

## 9. Sources and distinct contribution

* Session 7,
  [cluster-coefficient-response.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/cluster-coefficient-response.md),
  blob a3cc1a5bc08c491c07ce53ce4c92ac88da5c781a:
  CC20--CC23 give the uniform complete-bond-record means,
  conditional covariance and moments; CC3 and CC24 give
  the exact mass-biased regression and its radial-noise
  component; CC40--CC44 give the complete corrected
  bond-local coefficient and its vanishing source error.
  These proofs and their actual-law scopes were read.
* Session 8,
  [full-mean-color-projection.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/full-mean-color-projection.md),
  blob 4ef80a1b987b6fba996d49a4f471bb0471f43abd:
  FC1--FC23 and FC33--FC47 identify the complete first-color
  representatives, conditional-noise budget, scalar determinant
  and full-field/moment envelopes. Those replacements are
  inherited; the present argument supplies the one-Gaussian
  passage to a common whole-source scalar.
* Session 7,
  [sign-score-response.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/sign-score-response.md),
  blob e0ac25c58b09a36874951ce3c3f744cc725fd3e2:
  SS8--SS14 retain the actual physical/sign comparison and
  physical GHS scope; SS52--SS53 keep the distinct bulk
  response and path obligations.
  [bulk-response-quotient.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/bulk-response-quotient.md),
  blob 8b9bd911e47e767cbe0ec104f6ec6c549d981bb0:
  BR29--BR34 retain the complete odd-drift projection and
  even-score covariance obligations along calibration.
* [gaussian-variance-phase.md](gaussian-variance-phase.md)
  supplies the existing Gaussian Poisson convention and
  full-real-mesh motivation. GS11--GS24 prove the positive
  spectral comparison needed here directly. No continuum
  covariance or critical exponent is imported.
* The concurrent session-8 conditional-amplitude-mark-matching.md,
  blob ecf201731dfe01c75567cc492c08fe31fb222221 at the revision
  pinned in Section 8, was read in full. CM7, CM19--CM23,
  CM25--CM36 and CM38--CM41 supply exactly the admissible-profile
  smoothing estimate, constraints on attainable empirical laws,
  and the one-profile invariant-mean criterion used there.
  The product-sech Fourier bridge and reduction to that single
  admissible source are the additional steps here.

The new parts are the single-Gaussian whole-source criterion,
its exact one-law phase bounds, the quantitative Fourier
cutoff estimate, and the actual scalar-drift budget. The
finite-volume calibration and infinite-threshold manuscripts
were consulted to avoid identifying their distinct parameter
notions with the fixed critical law used here. No independent
audit, simulation or finite-scale certificate of the missing
projection limit is claimed.

## Tenth-batch continuation

[Annular scalar matching](annular-scalar-matching.md) expresses
the complete-mark determinant as a signed connected-endpoint
covariance average plus variation of endpoint means. Nearby
pairs, Gaussian tails, mark localization and finite connection
exploration have explicit costs. Its actual FK arm obstruction
explains why ordinary remote-source local recovery cannot
be imported at the connected roots. The finite-observation
endpoint averages and the separate running scalar still need
control. The certificate also accepts session 7's newer
complete quadratic Ward representative with its full remainder.

## Twelfth-batch continuation: the fixed scalar criterion is now met

Session 8's new actual current endpoint theorem proves fixed
physical/own-sign scalar matching at every fixed \(g>0\).
[Fixed scalar amplitude transport](fixed-scalar-amplitude-transport.md)
adopts that theorem and derives the common mean for every complete
bounded quasilocal cluster mark, with no source-shape restriction
beyond divergent effective susceptibility. It identifies the
previously retained scalar as \(c_g=\ell_{s,g}^{-1}\), selects the
complete cluster contrast, and proves its first hard-endpoint
coefficient. The general regression and phase criteria above
remain valid. Session 8's concurrent compact theorem now also
pays same-model matching uniformly through the hard endpoint.
Universality with the original nearest-neighbor Ising field
at growing radii remains open.
