# Conditional Gaussian noise and full-field separation of amplitudes

Date: 2026-10-28 (America/Los_Angeles). Status: author exploration with
derivations below; not independently reviewed or a novelty claim.

This note studies the exact residual after conditioning the soft field on
all its signs. It gives a Gaussian comparison at the residual's own
covariance scale, an explicit first skewness term, and a full white-noise
limit when hardening accompanies the lattice limit. No critical
field-variance hypothesis is used for these residual statements.

The retained conditional-mean field is not constructed here. In
particular, a Gaussian microscopic residual neither makes the original
critical field Gaussian nor proves its non-Gaussian conformal limit.

**Fifth-batch continuation.** [fixed-hardening-observables.md](fixed-hardening-observables.md) removes the random covariance-mixture obstruction at fixed sufficiently large \(g\) in the actual homogeneous free state, using published even-observable mixing. It proves a deterministic-intensity white-noise field limit and exact heatbath null observables, and shows why higher odd Walsh degree alone does not remove a critical spin component. Its fixed-parameter conditional convergence is averaged over the actual signs; the uniform-over-sign-record statement for moving \(g(a)\to\infty\) below retains its distinct scope.

## 1. Conditional variables and the new expansion

Use the zero-field finite-graph soft measure of LE1, with maximum degree
\(D\), \(0\le J_{xy}\le B\), and free boundary conditions. Graph size and
shape are arbitrary. Let

\[
 s_x=\operatorname{sign}\phi_x,\quad
 m_x(s)=\mathbb E[\phi_x\mid s],\quad
 t=(8g)^{-1/2},\quad
 \xi_x=\frac{\phi_x-m_x(s)}t .
 \tag{CN1}
\]

No lower bound on positive couplings is needed. All estimates below are
uniform in the graph and every sign record. Let
\(K_s(z)=\log\mathbb E[e^{\sum_xz_x\xi_x}\mid s]\), with the analytic
branch equal to zero at \(z=0\).

**Scaled-source expansion.** For every fixed \(R,\kappa<\infty\) there
are \(g_0,C<\infty\), depending only on \(D,B,R,\kappa\), such that for
\(g\ge g_0\), \(K_s\) is holomorphic on \(|z_x|\le R\) and

\[
 \boxed{
 K_s(z)=\frac12\sum_x z_x^2
          -\frac t2\sum_xs_xz_x^3
          +\sum_{S\subseteq V}{\cal T}_{g,S}(s_S;z_S).}
 \tag{CN2}
\]

The supports can be chosen connected. Each remainder term vanishes
together with its first source derivatives at zero, and

\[
 \sup_x\sum_{S\ni x}e^{\kappa|S|}
       \sup_{s,\,|z|\le R}|{\cal T}_{g,S}(s;z)|
                    \le C t^2 .
 \tag{CN3}
\]

The source in the original conditional integral is \(h_x=z_x/t\).
Thus this is a new, growing-source extension of SM8, not differentiation
of a bound established only for fixed \(h\).

For a real coefficient field \(w\), put
\(a=\|w\|_2^2\), \(b=\|w\|_\infty\), and
\(\xi_w=\sum_xw_x\xi_x\). The expansion implies

\[
 \begin{aligned}
 \mathbb E_s\xi_w&=0,\\
 |\operatorname{Var}_s(\xi_w)-a|&\le Ct^2a,\\
 \kappa_{3,s}(\xi_w)
   &=-3t\sum_xs_xw_x^3+O(t^2ab),\\
 |\kappa_{k,s}(\xi_w)|&\le C_k t^2ab^{k-2}\qquad(k\ge4).
 \end{aligned}
 \tag{CN4}
\]

The constants for a fixed \(k\) depend on \(k,D,B\), not on \(w\), its
support, or the graph. In particular, for every fixed \(p\ge1\),

\[
 \boxed{
 \left\|\sum_xw_x(\phi_x-m_x(s))\right\|_{L^p(\mu(\cdot\mid s))}
                   \le C_p\,\frac{\|w\|_2}{\sqrt g}.}
 \tag{CN5}
\]

This removes SM4's additional \(\|w\|_\infty\) term at every fixed
moment order. It is uniform before averaging over signs.

## 2. One-site calculation on the growing source polydisc

Write \(r_x=|\phi_x|=1+t v_x\), \(v_x>-1/t\), and
\(b_x=s_x\sum_yJ_{xy}s_y\). The single-site scaled integral is

\[
 I_t(\zeta)=\int_{-1/t}^{\infty}
 \exp\left\{-\frac{v^2}{2}-\frac t2v^3-\frac{t^2}{8}v^4+\zeta v\right\}\,dv.
 \tag{CN6}
\]

For every fixed complex disk \(|\zeta|\le A\),

\[
 \log I_t(\zeta)
 =\tfrac12\log(2\pi)+\frac{\zeta^2}{2}
                   -\frac t2(\zeta^3+3\zeta)+O_A(t^2),
 \tag{CN7}
\]

uniformly and holomorphically on the disk, for sufficiently small \(t\).
In particular \(I_t(\zeta)\ne0\) there.

Here are sufficient remainder estimates. The scaled potential satisfies

\[
 \frac{v^2}{2}+\frac t2v^3+\frac{t^2}{8}v^4
      =\frac{v^2}{2}(1+tv/2)^2\ge v^2/8
                                  \quad(v>-1/t).
 \tag{CN8}
\]

On \(|tv|\le1/2\), all intermediate parameters \(\theta t\),
\(0\le\theta\le1\), give a quadratic coefficient at least \(9/32\).
The first two derivatives in \(t\) of the exponential are bounded by
a fixed polynomial in \(|v|\), times
\(\exp(-9v^2/32+A|v|)\). Taylor expansion through the first derivative
therefore has integrated error \(O_A(t^2)\). The omitted region
\(|v|>1/(2t)\), including the discrepancy between the moving half-line
and \(\mathbb R\), is exponentially small by CN8. At \(t=0\),

\[
 I_0(\zeta)=\sqrt{2\pi}e^{\zeta^2/2},\qquad
 \frac{\int v^3e^{-v^2/2+\zeta v}\,dv}{I_0(\zeta)}
                         =\zeta^3+3\zeta .
\]

The first formula is bounded away from zero on every fixed complex
disk. Dividing the Taylor expansion by \(I_0\), and taking the
logarithm near one, proves CN7 and its nonvanishing assertion.

The normalized complex measure with density
\(I_t(\zeta)^{-1}\) times the integrand of CN6 has uniformly bounded
total-variation moments:

\[
 \int |v|^k e^{L t^2v^2}\,|d\nu_{t,\zeta}(v)|
                        \le C_{k,A,L}.
 \tag{CN9}
\]

Indeed, for sufficiently small \(t\), CN8 absorbs \(L t^2v^2\), and the
remaining numerator is bounded by an integrable Gaussian times
\(e^{A|v|}|v|^k\). The denominator has the uniform lower bound just
proved. This supplies the absolute estimates needed for complex
activities; positivity is not assumed for a complex source.

## 3. Complete interaction remainder after amplitude integration

At the original source \(h_x=z_x/t\), the exact amplitude factorization
has independent one-site tilts

\[
 \zeta_x=s_xz_x+t b_x,\qquad |\zeta_x|\le R+DBt,
\]

and residual amplitude edges

\[
 \exp\{t^2J_{xy}s_xs_yv_xv_y\}.
 \tag{CN10}
\]

Choose \(t\) small enough that \(DBt\le1\). The disk in CN9 can then
be fixed at \(A=R+1\). Each connected \(m\)-edge Mayer contribution is
bounded by

\[
 (B M^2t^2)^m
 \tag{CN11}
\]

for \(M=M(D,B,R)\), using
\(|e^u-1|\le |u|e^{|u|}\), the degree bound, and CN9.
There is no need for the extra zero-source cancellation used in LE18:
the smallest edge activity here is already \(O(t^2)\).

For clarity, if \(\theta>0\) and
\(q_\theta=D^2 B M^2t^2e^\theta<1\), the connected-edge count used in
LE19 gives

\[
 \sup_x\sum_{Q\ni x}e^{\theta|Q|}
            \sup_{s,\,|z|\le R}|\zeta_Q(s;z)|
       \le e^\theta\frac{q_\theta}{1-q_\theta}
                         =O_{D,B,R,\theta}(t^2).
 \tag{CN12}
\]

Take \(\theta=\kappa(D+1)+1\), and decrease \(t\) until the right side
is at most one. This verifies the same abstract hard-core cluster
criterion as LE20. Ueltschi's Theorem 1, with complex activities,
therefore sums the logarithm of the residual gas. Assigning a cluster
to the closed neighborhood of its amplitude support, as in LE21--LE22,
gives a holomorphic connected-support interaction of norm \(O(t^2)\).
Subtracting its value at \(z=0\) preserves that bound and makes each
assigned contribution vanish at zero. This argument includes every
generated interaction and is uniform in the graph and sign record.

For the one-site part, CN7 with \(\zeta=s_xz_x+tb_x\) yields

\[
 \begin{aligned}
 \log I_t(s_xz_x+tb_x)-\log I_t(tb_x)
 ={}&\frac{z_x^2}{2}
      +t s_x(b_x-\tfrac32)z_x
      -\frac t2s_xz_x^3+O_{D,B,R}(t^2).
 \end{aligned}
 \tag{CN13}
\]

The remainder is holomorphic, depends on signs in \(N[x]\), and can
be assigned to that connected support. Its zero-source value is zero.
Adding CN12 and the physical source term \(\sum_xs_xz_x/t\) gives the
uncentered conditional logarithm

\[
 \sum_x\left[\frac{s_xz_x}{t}+\frac{z_x^2}{2}
       +t s_x(b_x-\tfrac32)z_x-\frac t2s_xz_x^3\right]
             +\sum_S{\cal R}^{(2)}_{g,S}(s;z),
 \tag{CN14}
\]

with a complete \(O(t^2)\) interaction-norm remainder.

The derivative of the exact logarithm at zero is \(m_x(s)/t\).
Subtracting that exact linear form centers the field. At the support
level replace each \({\cal R}^{(2)}_{g,S}(z)\) by
\({\cal R}^{(2)}_{g,S}(z)-D{\cal R}^{(2)}_{g,S}(0)[z]\).
Cauchy's estimate on a slightly larger source disk controls the
subtracted derivative. Its factor \(|S|\) is absorbed by using a
slightly larger support exponent in CN12. This proves CN2--CN3, with
each remainder and its first derivative zero at the origin.

No expansion of the sign partition function has occurred. The argument
only treats amplitudes conditional on an arbitrary retained sign record.

## 4. Cumulants, characteristic functions, and the explicit skewness

Let \(\Sigma_s\) be the conditional covariance matrix of the \(\xi_x\).
Cauchy estimates applied to CN3 give

\[
 \sup_x\sum_y|(\Sigma_s)_{xy}-\delta_{xy}|\le Ct^2 .
 \tag{CN15}
\]

For every fixed \(k\ge2\), a directional derivative of the remainder
has the bound

\[
 \left|D^k\sum_S{\cal T}_{g,S}(0)[w,\ldots,w]\right|
                       \le C_k t^2\|w\|_2^2\|w\|_\infty^{k-2}.
 \tag{CN16}
\]

To verify the source norm, an individual summand is bounded by
\(C_k\|{\cal T}_{g,S}\|(\sum_{x\in S}|w_x|)^k\). Use

\[
 (\sum_{x\in S}|w_x|)^k
 \le |S|^{k-1}\|w\|_\infty^{k-2}\sum_{x\in S}w_x^2
\]

and the exponentially weighted anchored sum in CN3.
The cubic derivative of the explicit term in CN2 is
\(-3t\sum_xs_xw_x^3\). This proves CN4.

Since \(\|w\|_\infty\le\|w\|_2\), every fixed conditional cumulant of
\(\xi_w\) is bounded by \(C_k\|w\|_2^k\), uniformly for \(g\ge g_0\).
The moment--cumulant partition identity, with no singleton blocks,
therefore bounds every even moment by \(C_p\|w\|_2^p\).
An even order above a given \(p\) handles non-even \(p\). Rescaling by
\(t\) proves CN5.

There is also a useful local characteristic estimate. Choose a fixed
source polydisc large enough to contain \(|z_x|\le2\). Taylor's formula
through order two for the remainder gives, for real \(v\) with
\(\|v\|_\infty\le1\),

\[
 \boxed{
 \log\mathbb E_s e^{i\sum_xv_x\xi_x}
  =-\frac12v^\mathsf T\Sigma_s v
     +\frac{it}{2}\sum_xs_xv_x^3+E_s(v),\qquad
 |E_s(v)|\le Ct^2\|v\|_2^2\|v\|_\infty .}
 \tag{CN17}
\]

The logarithm exists on this domain by the nonvanishing factors and
convergent complex polymer logarithm. The leading deviation from a
conditional Gaussian is thus an explicitly local, purely imaginary
skewness term. CN17 is a conditional statement; multiplying it by a
sign-dependent observable need not cancel that term.

## 5. Multivariate normalization without critical variance assumptions

Take deterministic source rows \(w_1,\ldots,w_m\), form the matrix \(W\),
and assume its Gram matrix \(A=WW^\mathsf T\) is positive definite.
If it is singular, restrict to its row span. Set

\[
 B=A^{-1/2}W,\qquad BB^\mathsf T=I_m,\qquad
 \eta=\max_x\|B_{\cdot x}\|_{\mathbb R^m}\le1.
 \tag{CN18}
\]

The parameter \(\eta\) measures how much of the orthonormal source family
is carried by a single lattice site. No lower bound on the eigenvalues
of \(A\) is imposed after this normalization.

Define the scaled noise vector \(Z=B\xi\), its exact conditional
covariance \(C_s=B\Sigma_sB^\mathsf T\), and

\[
 \widehat Z=C_s^{-1/2}Z .
 \tag{CN19}
\]

For sufficiently large \(g_0=g_0(D,B)\), CN15 ensures
\(\|C_s-I_m\|_{\rm op}\le Ct^2\le1/2\), uniformly in \(s\).
Thus CN19 is well defined and has conditional mean zero and covariance
exactly \(I_m\). The normalization concerns amplitude residuals; it is
not the fixed pure-power normalization required for the critical field.

For \(u\in\mathbb R^m\), put
\(v=B^\mathsf T C_s^{-1/2}u\). Then
\(\|v\|_2\le2|u|\) and \(\|v\|_\infty\le2\eta|u|\).
CN17 gives, whenever \(2\eta|u|\le1\),

\[
 \log\mathbb E_s e^{iu\cdot\widehat Z}
 =-\frac{|u|^2}{2}
      +\frac{it}{2}\sum_xs_xv_x^3+\widehat E_s(u),
 \qquad
 |\widehat E_s(u)|\le Ct^2\eta|u|^3 .
 \tag{CN20}
\]

In particular

\[
 \left|\mathbb E_s e^{iu\cdot\widehat Z}-e^{-|u|^2/2}\right|
 \le Ct\eta|u|^3
       +Ct^2\eta|u|^3e^{Ct^2\eta|u|^3}.
 \tag{CN21}
\]

For any fixed larger compact set of \(u\), the same calculation is
available by taking a larger fixed \(R\) in CN2, with its corresponding
threshold on \(g\). The explicit domain in CN21 suffices for the
moment and convergence statements below without this enlargement.

For a multi-index \(\alpha\), the conditional moment error relative to
a standard \(m\)-dimensional Gaussian \(G_m\) satisfies

\[
 \boxed{
 \left|\mathbb E_s\widehat Z^\alpha-\mathbb E G_m^\alpha\right|
 \le
 \begin{cases}
 C_\alpha\,t\eta,&|\alpha|\text{ odd},\\
 C_\alpha\,t^2\eta^2,&|\alpha|\text{ even}.
 \end{cases}}
 \tag{CN22}
\]

The moments of orders zero, one, and two agree exactly. Here is the
partition argument for the other orders. Polarize CN4 after applying
the source map in CN19. Third cumulants are \(O(t\eta)\); cumulants of
order \(k\ge4\) are \(O_k(t^2\eta^{k-2})\). Second cumulants are the
identity and first cumulants vanish. Every non-Gaussian partition of
an even number of indices has either an even block of size at least
four or at least two odd blocks of size at least three. Its product
therefore has a factor \(O(t^2\eta^2)\). An odd total degree requires
an odd block, giving \(O(t\eta)\). There are finitely many partitions
at a fixed order, proving CN22.

Consequently, along **any** sequence with \(g\ge g_0\) and
\(t\eta\to0\), the conditional laws of \(\widehat Z\) converge to
\(N(0,I_m)\), uniformly in the graph and sign record, with every fixed
mixed moment. This includes both \(g\to\infty\) with arbitrary source
localization, and fixed \(g\ge g_0\) with \(\eta\to0\).

For completeness, uniform convergence in a weak metric follows directly
from these estimates. The exact second moments give tightness.
Higher even moments give uniform integrability of every fixed
polynomial. Any putative sequence of conditional laws staying away from
the Gaussian has a weakly convergent subsequence; CN22 forces all of
its moments to be Gaussian. Uniform exponential moments in a neighborhood
of zero follow from CN2 on a small source polydisc, so those moments
identify its law. This contradicts staying away. This is a
covariance-normalized conditional Gaussian limit, not a claim that a
random conditional covariance is automatically deterministic.

The comparison is also stable with respect to the retained signs.
For any bounded sign-measurable \(H\) and any fixed \(u\) in CN21's
domain,

\[
 \left|\mathbb E[H e^{iu\cdot\widehat Z}]
                  -\mathbb E H\,e^{-|u|^2/2}\right|
 \le\|H\|_\infty\sup_s
   \left|\mathbb E_s e^{iu\cdot\widehat Z}-e^{-|u|^2/2}\right|.
 \tag{CN23}
\]

The uniform weak convergence just established extends factorization to
bounded Lipschitz tests of \(\widehat Z\). Hence, if any sign-measurable
observable family has a law limit, its joint limit with \(\widehat Z\)
is independent of the standard Gaussian. No convergence hypothesis
on that sign family is needed merely to assert CN23.

When \(g\to\infty\), \(C_s=I_m+O(g^{-1})\), so the same Gaussian limit
and independence apply to the uncorrected \(Z\).
For fixed \(g\), omitting \(C_s^{-1/2}\) may leave a Gaussian mixture
unless its conditional covariance is separately shown to self-average.

## 6. A quantitative fourth-defect obstruction for radial residuals

For a nonzero real \(w\), let \(N_w=\sum_xw_x(\phi_x-m_x(s))\).
CN4 and CN15 imply

\[
 \left|
 -\frac{\kappa_{4,s}(N_w)}{\operatorname{Var}_s(N_w)^2}
 \right|
 \le \frac Cg\,\frac{\|w\|_\infty^2}{\|w\|_2^2}.
 \tag{CN24}
\]

Thus conditional amplitude noise cannot carry a scale-uniform positive
fourth defect when hardening tends to infinity, or when its normalized
source becomes spread out at fixed sufficiently large \(g\).
This conclusion uses no variance information about \(X_w\), \(M_w\),
or the signs.

There is a related unconditional estimate that displays precisely the
remaining mixture term. Since \(\mathbb E[N_w\mid s]=0\), the total
cumulance identity reduces to

\[
 \kappa_4(N_w)=
    \mathbb E\kappa_{4,s}(N_w)
       +3\operatorname{Var}(\operatorname{Var}_s(N_w)).
 \tag{CN25}
\]

The first term is bounded by \(Ct^6\|w\|_2^2\|w\|_\infty^2\).
The conditional variance is
\(t^2\|w\|_2^2+O(t^4\|w\|_2^2)\), so its variance is at most
\(Ct^8\|w\|_2^4\). Dividing by the squared unconditional variance gives

\[
 \boxed{
 |{\cal B}(N_w)|
 \le C\left[
    \frac1g\frac{\|w\|_\infty^2}{\|w\|_2^2}
                      +\frac1{g^2}\right].}
 \tag{CN26}
\]

At fixed \(g\), source spreading alone does not eliminate the second
term by this argument. The variance of the conditional covariance is
an explicit additional quantity, not an assumed mixing estimate.
For example, in an abstract conditional-Gaussian construction, a
nonconstant random variance creates a fourth cumulant
\(3\operatorname{Var}(Q)\) even though every conditional fourth cumulant
is zero. This explains the limitation of a conditional central limit
statement; it is not a counterexample for the specified Ising model.

## 7. A full white-noise limit with simultaneous hardening

The same conditional kernels extend to the infinite-volume free state
on \(\mathbb Z^3\), as in SM8--SM14. Their connected-support tails
give the source derivatives uniformly on interior finite sets.
The centered noise sums extend from finitely supported weights to
\(\ell^2\) weights by CN5 and truncation. Unlike the physical or sign
field separately, these centered sums therefore need no summability
of the critical two-point function.

For \(0<a\le1\), define the random distribution

\[
 {\cal N}_{a,g}(f)=
 \sqrt{8g}\,a^{3/2}
       \sum_{x\in\mathbb Z^3}f(ax)(\phi_x-m_x(s)),
                       \qquad f\in{\cal S}(\mathbb R^3).
 \tag{CN27}
\]

Here \(g=g(a)\to\infty\) may tend to infinity at any rate. Couplings
may vary with \(a\), provided their degree and upper bound stay fixed.
No translation invariance of the conditioned amplitude system is used.
Then

\[
 \boxed{{\cal N}_{a,g(a)}
        \ \Longrightarrow\ {\cal W}
                 \quad(a\downarrow0),}
 \tag{CN28}
\]

where \({\cal W}\) is real spatial white noise with covariance
\(\mathbb E{\cal W}(f){\cal W}(h)=\int f(x)h(x)\,dx\).
The convergence holds conditionally, uniformly over sign records, and
after averaging over any allowed sign law. Every fixed mixed Schwartz
moment converges. The conditional uniformity also gives asymptotic
independence from sign-measurable observable families in the sense
described below.

### Finite-dimensional laws and moments

For \(w^f_{a,x}=a^{3/2}f(ax)\),

\[
 \langle w^f_a,w^h_a\rangle_{\ell^2}\longrightarrow\int fh,\quad
 \|w^f_a\|_2=O_f(1),\quad
 \|w^f_a\|_\infty=O_f(a^{3/2}).
 \tag{CN29}
\]

CN15 makes the conditional covariance differ from the first expression
by \(O_f(g^{-1})\). CN4 makes every conditional cumulant of order at
least three vanish, uniformly in \(s\). Apply this to any fixed linear
combination of test functions, or polarize, and use the moment--cumulant
formula. The resulting mixed moments are precisely Wick's moments with
the covariance in CN28. The same analytic bounds give the corresponding
joint law convergence. All these statements concern all real \(a\downarrow0\).

### A single Hilbert space pays for tightness

Here is an explicit tightness argument, so CN28 is a field statement,
not only a list of scalar limits. Let \(e_n\), \(n\in\mathbb N^3\), be the
orthonormal Hermite functions, eigenfunctions of

\[
 {\cal A}=1-\Delta+|x|^2,\qquad
 {\cal A}e_n=\lambda_ne_n,\qquad \lambda_n=4+2|n|.
\]

For a tempered distribution \(T\), define
\(\|T\|_{-p}^2=\sum_n\lambda_n^{-2p}|T(e_n)|^2\).
The resulting negative oscillator Sobolev spaces are Hilbert spaces
continuously embedded in \({\cal S}'\).

An elementary sampling bound is sufficient:

\[
 a^3\sum_x|f(ax)|^2
 \le C\sum_{\alpha\in\{0,1\}^3}
                   a^{2|\alpha|}\|\partial^\alpha f\|_2^2
 \le C\|f\|_{H^3}^2 .
 \tag{CN30}
\]

To obtain it, first apply
\(|u(0)|^2\le C\int_{-1/2}^{1/2}(|u|^2+|u'|^2)\)
in each of the three coordinates on a unit cube. That one-dimensional
inequality follows from the fundamental theorem of calculus and
Cauchy--Schwarz. Rescale to cubes of side \(a\) centered at \(ax\),
and sum the disjoint-cube integrals.

CN15 and CN30 yield, conditionally on every \(s\),

\[
 \mathbb E_s|{\cal N}_{a,g}(f)|^2
                       \le C\|f\|_{H^3}^2 .
 \tag{CN31}
\]

The Hermite derivative recursion
\(e_n'=\sqrt{n/2}\,e_{n-1}-\sqrt{(n+1)/2}\,e_{n+1}\) in each coordinate
implies \(\|e_n\|_{H^3}^2\le C\lambda_n^3\).
There are \(O(k^2)\) indices with \(|n|=k\). Therefore

\[
 \sup_{\substack{0<a\le1\\g\ge g_0\\s}}
       \mathbb E_s\|{\cal N}_{a,g}\|_{-4}^2
       \le C\sum_n\lambda_n^{-5}<\infty .
 \tag{CN32}
\]

Balls in the \(-4\) space are relatively compact in the \(-5\) space:
in Hermite coordinates
their \(-5\) tail is at most the \(-4\) bound times the reciprocal
squared first omitted eigenvalue. Markov's inequality hence proves
uniform conditional tightness in the \(-5\) Hilbert space.

The finite-dimensional limits identify every subsequential limit as
white noise. More explicitly, project to finitely many Hermite
coordinates. The mean \(-5\) distance to that projection is bounded
uniformly by the reciprocal first omitted eigenvalue, using CN32.
The same is true for white noise. Finite-dimensional convergence
between the projections, followed by this uniform tail bound, proves
CN28 in the \(-5\) space, uniformly in the sign record.

The lattice series in CN27 indeed defines a tempered distribution:
the uniform conditional first moment of each \(\xi_x\), multiplied
by any summable polynomial spatial weight at a fixed \(a\), makes
the corresponding weighted absolute sum finite almost surely.
The Hermite argument places the same distribution in the \(-4\)
space almost surely.

### Independence from the retained sign information

Let \(H_a\) be any bounded function of all signs, with
\(\sup_a\|H_a\|_\infty\le1\), and let \(F\) be bounded Lipschitz on the
\(-5\) Hilbert space. Uniform conditional convergence gives

\[
 \mathbb E[H_aF({\cal N}_{a,g(a)})]
       -\mathbb EH_a\,\mathbb EF({\cal W})\longrightarrow0 .
 \tag{CN33}
\]

Thus every existing joint limit with a tight sign-measurable observable
family factors into that family's limit and independent white noise.
This does not assert tightness or existence of a critical retained-field
limit. At fixed \(g\), CN28 is not asserted: the \(O(g^{-1})\) conditional
covariance correction has not been identified with a deterministic
continuum covariance.

## 8. Separation at the target critical normalization

Let \(\Delta<3/2\), including every \(\Delta\) allowed by the original
problem, and put

\[
 {\cal D}_{a,g}(f)=
 c\,a^{3-\Delta}\sum_xf(ax)(\phi_x-m_x(s))
       =c\,t\,a^{3/2-\Delta}{\cal N}_{a,g}(f).
 \tag{CN34}
\]

CN32 holds for every \(g\ge g_0\), even fixed \(g\). Hence

\[
 \boxed{
 \sup_s\mathbb E_s\|{\cal D}_{a,g}\|_{-4}^2
      \le \frac{C c^2}{g}\,a^{3-2\Delta}\longrightarrow0.}
 \tag{CN35}
\]

This is a full-field residual estimate in one fixed Hilbert norm.
It requires no uniform variance bound for the physical critical field,
the signs, or the conditional mean. CN5 also gives every fixed
Schwartz \(L^p\) residual estimate with the same factor
\(a^{3/2-\Delta}/\sqrt g\).

Consequently the physical field and the exact conditional-mean field
have identical possible weak scaling limits at this normalization:
if either converges, or is tight, the other has the same property and
the same limit laws. To transfer unbounded mixed moments of the full
fields, the required integrability of the retained part is still a
separate issue; CN35 alone is not a moment bound for that part.

Any non-Gaussian critical limit must therefore be carried by the
sign-measurable quasilocal conditional means \(m_x(s)\). The Gaussian
residual has neither the variance scale nor the fourth-defect size
needed to produce that limit. Replacing those means by a linear sign
source, comparing the actual sign law with the specified Ising law,
and obtaining the fixed pure-power normalization remain the substantive
universality tasks.

## 9. Explicit second-order covariance and kurtosis tangent

The same argument gives a further local coefficient, without assuming
anything about the signs' critical response. Taylor expansion in CN6
through order two, with the third derivative bounded on the same
inner region, gives an \(O_A(t^3)\) holomorphic remainder. Under the
Gaussian tilt with mean \(\zeta\),

\[
 \begin{aligned}
 \mathbb Ev^3&=\zeta^3+3\zeta,\\
 \mathbb Ev^4&=\zeta^4+6\zeta^2+3,\\
 \mathbb Ev^6&=\zeta^6+15\zeta^4+45\zeta^2+15.
 \end{aligned}
\]

The coefficient of \(t^2\) in \(\log I_t(\zeta)\) is consequently

\[
 \frac18\left[\mathbb Ev^6-\mathbb Ev^4-(\mathbb Ev^3)^2\right]
                    =\zeta^4+\frac{15}{4}\zeta^2+\frac32 .
 \tag{CN36}
\]

The outer-tail estimate is unchanged. Substituting
\(\zeta=s_xz_x+tb_x\), subtracting the zero-source value, and keeping
terms through \(t^2\) gives the terms in CN13 and the additional
one-site expression
\(t^2[z_x^4+(15/4-3b_x/2)z_x^2]\).

For an edge \(xy\), its single-edge activity is

\[
 t^2J_{xy}s_xs_y
       \mathbb E_{\nu_{t,\zeta_x}}v_x\,
       \mathbb E_{\nu_{t,\zeta_y}}v_y+O(t^4)
          =t^2J_{xy}z_xz_y+O(t^3),
\]

uniformly on a fixed source polydisc. Here
\(\mathbb E_{\nu_{t,\zeta}}v=\zeta+O(t)\) follows by differentiating
CN7, and \(\zeta_x=s_xz_x+O(t)\). Connected edge sets with at least
two edges start at \(O(t^4)\).

Clusters containing at least two polymers also have a complete
interaction-norm bound \(O(t^4)\), rather than merely \(O(t^2)\).
One way to keep track of this improvement is to multiply every
polymer activity by an auxiliary complex variable \(u\). The
criterion CN12 continues to hold on \(|u|\le c/t^2\), with a fixed
small \(c>0\); the resulting logarithmic interaction norm is bounded
there by a constant. Cauchy's formula in \(u\) then bounds the
sum of powers \(u^k\), \(k\ge2\), evaluated at \(u=1\), by \(O(t^4)\).
The linear term is the sum of individual activities, whose one-edge
contribution was just computed. This verifies the higher-order
remainder for the complete gas, not only a fixed set of edges.

After exact centering, the strengthened expansion is

\[
 \begin{aligned}
 K_s(z)={}&
 \frac12\sum_xz_x^2-\frac t2\sum_xs_xz_x^3\\
 &+t^2\left[
       \sum_xz_x^4+
       \sum_x\left(\frac{15}{4}-\frac32b_x\right)z_x^2
       +\sum_{xy\in E}J_{xy}z_xz_y
       \right]
       +\sum_S{\cal U}_{g,S}(s;z),
 \end{aligned}
 \tag{CN37}
\]

where \({\cal U}_{g,S}(0)=D{\cal U}_{g,S}(0)=0\) and

\[
 \sup_x\sum_{S\ni x}e^{\kappa|S|}
       \sup_{s,\,|z|\le R}|{\cal U}_{g,S}(s;z)|\le C t^3 .
 \tag{CN38}
\]

The source-centering operation costs only the same Cauchy and support
factors already paid in Section 3. In particular, the coefficient of
order \(t^2\) has no cubic source term.

Taking source derivatives gives a covariance matrix expansion in
absolute row norm:

\[
 (\Sigma_s)_{xy}
  =\delta_{xy}
   +t^2\left[
      \left(\frac{15}{2}-3b_x\right)\delta_{xy}
      +J_{xy}\mathbf1_{\{xy\in E\}}
          \right]+E_{xy}(s),
 \qquad \sup_{s,x}\sum_y|E_{xy}(s)|\le Ct^3.
 \tag{CN39}
\]

For the scalar direction \(w\), the corresponding refinements of CN4
are

\[
 \begin{aligned}
 \kappa_{3,s}(\xi_w)
       &=-3t\sum_xs_xw_x^3+O(t^3ab),\\
 \kappa_{4,s}(\xi_w)
       &=24t^2\sum_xw_x^4+O(t^3ab^2),\\
 |\kappa_{k,s}(\xi_w)|
       &\le C_k t^3ab^{k-2}\qquad(k\ge5).
 \end{aligned}
 \tag{CN40}
\]

Thus the conditional fourth defect of the unscaled residual has the
explicit tangent

\[
 \boxed{
 {\cal B}_s(N_w)
   =-\frac3g\,\frac{\sum_xw_x^4}{(\sum_xw_x^2)^2}
       +O\left(g^{-3/2}
                   \frac{\|w\|_\infty^2}{\|w\|_2^2}\right).}
 \tag{CN41}
\]

The denominator correction in passing from CN40 to CN41 is
\(O(t^2)\) relative and is absorbed in the displayed error.
For a flat source on \(n\) sites, this is
\(-3/(gn)+O(g^{-3/2}/n)\). It is a microscopic residual statistic,
not the Binder statistic of the full critical soft field. In
particular its negative leading sign cannot serve as the positive
macroscopic fourth-defect witness required in the main research problem.

## Dependencies

- [local-effective-action.md](local-effective-action.md), LE13--LE22:
  the exact amplitude polymer representation, connected-edge counting,
  and support assignment. CN6--CN14 provide the new growing-source
  estimates required here.
- [U] D. Ueltschi, *Cluster expansions and correlation functions*,
  Moscow Mathematical Journal **4** (2004), 511--522,
  [arXiv:math-ph/0304003](https://arxiv.org/pdf/math-ph/0304003),
  Theorem 1. Its complex-activity criterion is verified explicitly in
  CN11--CN12.
- [source-matching.md](source-matching.md): the construction of the
  infinite-volume conditional amplitude kernel from summable connected
  interactions. The strengthened moment estimate CN5 and scaled-source
  holomorphy are proved anew in this note.

The multivariate normalization, cumulant partition argument, Hermite
tightness estimate, and full-field residual separation are explicit
derivations above. No external theorem about a critical infrared
fixed point, ergodic covariance averaging, or Ising universality is
invoked.
