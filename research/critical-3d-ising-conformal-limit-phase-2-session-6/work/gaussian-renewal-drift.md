# Absolute Gaussian-correlation error: smoothed drift, amplitude modulus, and an obstruction

Date: 2026-10-29, America/Los_Angeles. Thirteenth exploration batch, starting from
main 2b532354e5aa6f78bc9cc850e06634421e28062e.
The unit ENTRY was read in full. These are author derivations,
without an independent review or a literature-priority claim.

## 1. What is added, and what remains unpaid

The signed-integral amplitude criterion in
[Gaussian correlation rigidity](gaussian-correlation-rigidity.md)
is retained. This note answers a different quantitative question.
If the actual mixed Gaussian correlation has an absolutely
integrable logarithmic error, how much absolute normalizer drift
does that pay?

For the original critical nearest-neighbor Ising free state, the
answer proved below is:

* Every fixed Gaussian smoothing in logarithmic radius of the
  exponent drift is absolutely integrable. Its norm and tail are
  bounded by an explicit inverse kernel applied to the actual
  correlation error.
* The same construction gives an effective modulus for convergence
  of the actual, unsmoothed Gaussian-variance amplitude, conditional
  on a known tail bound for that error.
* The absolute-integrability hypothesis is equivalent to an
  absolute series of the terminating finite certificates from
  [FG](finite-gaussian-correlation-certificates.md), on a slightly
  denser schedule of radii.

Absolute integrability of the actual correlation error is not
proved here. Moreover, it cannot be promoted to absolute
integrability of the unsmoothed exponent drift using only positive
spatial and Fourier heat representations, uniform heat
analyticity, and coordinate covariance reflection positivity.
Section 6 constructs a single fixed positive lattice covariance
with all these properties, a fixed power-law amplitude, and
integrable correlation error and error derivative, but infinite
absolute exponent drift. It is a stationary Gaussian covariance
model, not an Ising model or a counterexample to an original-Ising
theorem.

## 2. The exact renewal operator and a nonvanishing inverse symbol

Use GC1--GC14:
\[
 F(R)=\sum_{z\in\mathbb Z^3}G(z)e^{-|z|^2/(4R^2)},\qquad
 g(t)=\log F(e^t),\qquad
 0\le g'(t)\le3.
 \tag{GD1}
\]
Let
\[
 \alpha=\tfrac12\log(5/2),\qquad
 \beta=\log2,\qquad
 d=\alpha-\beta/2=\tfrac12\log(5/4)>0,
\]
\[
 (\mathcal Lf)(t)=f(t+\alpha)-\tfrac12f(t)-\tfrac12f(t+\beta),
 \qquad
 (\mathcal Kf)(t)=
 \int_0^\alpha f(t+s)\,ds-\tfrac12\int_0^\beta f(t+s)\,ds.
 \tag{GD2}
\]
Thus \(\mathcal Lf=\mathcal Kf'\). The kernel of \(\mathcal K\)
has signed mass \(d\), absolute mass \(\beta/2\), and changes
sign at \(\alpha\).

For a prospective \(\rho\in[3/2,2]\), put
\[
 u(t)=g(t)-\rho t,\qquad
 e(t)=\log\frac{\mathcal R(e^t)}
                      {(4/5)^{(3-\rho)/2}},\qquad
 q(t)=e(t)-\zeta(t).
 \tag{GD3}
\]
The exact GC12 identity is
\[
 q=\mathcal Lu=\mathcal Ku'.
 \tag{GD4}
\]
Here \(\zeta\) is the exact Gaussian lattice-completion error.
For \(t\ge0\), it and each fixed derivative are bounded by a
polynomial in \(e^t\) times \(\exp(-c e^{2t})\).
This follows by differentiating the absolutely convergent theta
series used in GC8--GC12. The constants are uniform in the positive
covariance: moments arising from differentiation are bounded by
the heat posterior estimate in FG9. In particular,
\(\zeta,\zeta'\in L^1(0,\infty)\).

Take \(\widehat f(\xi)=\int_{\mathbb R}e^{-it\xi}f(t)\,dt\).
The multiplier of \(\mathcal K\) is
\[
 m(\xi)=
 \frac{e^{i\alpha\xi}-\frac12-\frac12e^{i\beta\xi}}{i\xi},
 \qquad m(0)=d.
 \tag{GD5}
\]
It has no real zero. Indeed, vanishing of the numerator at
\(\xi\ne0\) forces
\[
 \left|\tfrac12(1+e^{i\beta\xi})\right|=1,
\]
so both \(\beta\xi\) and \(\alpha\xi\) are integer multiples of
\(2\pi\). Their ratio is irrational by unique factorization of
powers of two and five.

A quantitative lower bound sufficient for Gaussian inversion is
\[
 |m(\xi)|\ge c(1+|\xi|)^{-1}e^{-C|\xi|}.
 \tag{GD6}
\]
Here and below fixed constants can be chosen effectively from
\(\alpha,\beta\); no finite irrationality exponent is assumed.
For completeness, write
\(\lambda(\xi)=i\xi m(\xi)\) and \(\eta=|\lambda(\xi)|\).
If \(\eta\) is small, the modulus of
\((1+e^{i\beta\xi})/2\) is at least \(1-\eta\).
Consequently there are integers \(k,l\) with
\[
 |\beta\xi-2\pi k|+|\alpha\xi-2\pi l|\le C\sqrt{\eta}.
 \tag{GD7}
\]
For positive sufficiently large \(\xi\), these integers are
nonnegative, \(k\ge1\), and \(k+l\le C\xi\). Their nonzero
linear form is
\[
 k\alpha-l\beta
 =\tfrac12\log\frac{5^k}{2^{k+2l}}.
 \tag{GD8}
\]
Two distinct positive integers of size at most \(e^{C\xi}\)
have logarithms separated by at least \(ce^{-C\xi}\).
Combining this with (GD7) proves (GD6) for large \(\xi\).
Conjugation handles negative \(\xi\); \(m(0)=d>0\) and
nonvanishing on the remaining compact set finish the bound.
The compact constants can also be obtained by a terminating
interval subdivision, since the function is explicit and has
no zeros there. Differentiating \(1/m\) shows that each fixed
derivative is bounded by a polynomial times \(e^{C_j|\xi|}\).

For \(\sigma>0\), let \(P_\sigma\) denote convolution with the
centered real Gaussian of variance \(\sigma^2\), and define
\[
 \widehat k_\sigma(\xi)
 =\frac{e^{-\sigma^2\xi^2/2}}{m(\xi)}.
 \tag{GD9}
\]
The symbol and every derivative are Schwartz functions by
(GD6). Hence \(k_\sigma\) is a real Schwartz function. Positivity
of \(k_\sigma\) is neither asserted nor needed. Define the
explicit finite constants
\[
 C_\sigma=\|k_\sigma\|_1,\qquad
 D_{\sigma,N}=2^N\int_{\mathbb R}(1+|x|)^N|k_\sigma(x)|\,dx.
 \tag{GD10}
\]
For \(0<\sigma\le1\), one may use the rough effective bounds
\[
 C_\sigma+D_{\sigma,N}
 \le C_N(1+\sigma^{-1})^{M_N}
                         \exp(C_N/\sigma^2).
 \tag{GD11}
\]
To justify this last estimate, bound sufficiently many derivatives
of (GD9) by a polynomial in \(\xi,\sigma^{-1}\) times
\(\exp(C_N|\xi|-\sigma^2\xi^2/2)\), complete the square,
and use weighted Plancherel and Cauchy--Schwarz to bound the
weighted \(L^1\) norms of the inverse transform. This also gives
a direct procedure for numerical upper bounds for fixed
\(\sigma,N\).

The small denominator is therefore paid at every fixed smoothing
scale. Nothing here gives an \(L^1\) inverse without smoothing.

## 3. Paid absolute drift after fixed logarithmic smoothing

Assume from now through Section 5 the additional, unproved
original-model hypothesis
\[
                    \int_0^\infty |e(t)|\,dt<\infty.
 \tag{GD12}
\]
Choose once a smooth function \(\chi\) equal to zero on
\((-\infty,0]\) and to one on \([1,\infty)\), with values in
\([0,1]\). Set
\[
 w=\chi u',\qquad Q=\mathcal Kw,\qquad
 A=1+\int_0^\infty|e(t)|\,dt,
\]
\[
 E(S)=\int_S^\infty\bigl(|e(t)|+|\zeta(t)|\bigr)\,dt
 \quad(S\ge0).
 \tag{GD13}
\]
Since \(|u'|\le3\), \(Q\) vanishes for \(t\le-\beta\), equals
\(q(t)\) for \(t\ge1\), and has bounded norm on the fixed
remaining interval. Consequently
\[
                         \|Q\|_1\le C A.
 \tag{GD14}
\]
Fourier transformation in the sense of tempered distributions,
followed by multiplication by (GD9), gives
\[
                 \boxed{P_\sigma w=k_\sigma*Q.}
 \tag{GD15}
\]
This step is legitimate even though \(w\) is initially only
bounded: multiplication by the Schwartz inverse symbol converts
\(m\widehat w=\widehat Q\) into
\(e^{-\sigma^2\xi^2/2}\widehat w
 =\widehat k_\sigma\widehat Q\).
In particular,
\[
             \boxed{\|P_\sigma w\|_1\le C C_\sigma A.}
 \tag{GD16}
\]

For \(T\ge4\), split the convolution sources into \(s\ge T/2\)
and \(s<T/2\). The first part uses \(Q=q\) and has norm on
\([T,\infty)\) at most \(C_\sigma E(T/2)\). In the second,
\(t-s\ge T/2\), so the weighted kernel tail in (GD10) applies.
For every integer \(N\ge1\),
\[
 \boxed{
 \int_T^\infty|P_\sigma w(t)|\,dt
 \le C_\sigma E(T/2)
       +C D_{\sigma,N}(1+T)^{-N}A.}
 \tag{GD17}
\]
Thus absolute summability has been propagated from a measured
mixed-correlation error to every fixed smoothed exponent drift.
The bound involves an actual absolute-error tail, not cancellation
in the already known signed amplitude criterion.

## 4. A modulus for the actual Gaussian-normalizer amplitude

The bounds on \(g'\) and \(\zeta'\) make \(e\) uniformly
Lipschitz. Thus (GD12) also forces \(e(t)\to0\): otherwise
disjoint intervals of fixed width around errors bounded away
from zero would make its absolute integral diverge.
In particular the correlation has the required candidate limit.
By GC4, (GD12) implies \(u(t)\to u_\infty\in\mathbb R\).
Define
\[
 U(t)=\int_0^t w(s)\,ds.
 \tag{GD18}
\]
For \(t\ge1\), this differs from \(u(t)\) by a fixed constant.
It is zero for \(t\le0\) and has a finite limit \(U_\infty\).
The actual posterior estimates in FG9--FG14 give a universal
bound on \(g''\), and hence on \(U''=\chi'u'+\chi u''\).
The centered Gaussian Taylor estimate therefore gives
\[
                  |P_\sigma U(T)-U(T)|\le C\sigma^2.
 \tag{GD19}
\]
Also \((P_\sigma U)'=P_\sigma w\), and dominated convergence
gives \(P_\sigma U(T)\to U_\infty\). Integrating (GD17) yields
the announced modulus:
\[
 \boxed{
 |g(T)-\rho T-u_\infty|
 \le C\sigma^2+C_\sigma E(T/2)
          +C D_{\sigma,N}(1+T)^{-N}A,
 \quad T\ge4,\quad0<\sigma\le1.}
 \tag{GD20}
\]
One may take the infimum of the right side over \(\sigma\).
For every prescribed accuracy, first fix \(\sigma\) small,
then use an upper bound on \(E\) to choose \(T\). This is an
effective convergence modulus if the error-tail bound is
effective. The exponentially worsening constants in (GD11)
are retained; no uniform power of the physical radius is inferred.

Write \(A_F=e^{u_\infty}\) and \(b_R=(\mathbb E M_R^2)^{-1/2}\).
The exact theta completion
\[
 \mathbb EM_R^2=\pi^{3/2}R^3F(R)e^{\nu(\log R)}
 \tag{GD21}
\]
has \(\nu,\nu'\) bounded by integrable superexponential errors.
If \(B(T)\) denotes any right side of (GD20), then
\[
 \left|
 \log\frac{b_{e^T}e^{(3+\rho)T/2}}
                  {\pi^{-3/4}A_F^{-1/2}}
 \right|
 \le\tfrac12B(T)+\tfrac12|\nu(T)|.
 \tag{GD22}
\]
The logarithmic derivative of this normalizer is
\(-u'/2-\nu'/2\). Equations (GD16)--(GD17), with the summable
theta term added, therefore also pay its absolute drift after
every fixed \(P_\sigma\) smoothing and the same initial cutoff.
They do not pay the absolute drift before smoothing.

## 5. Absolute finite certificates and their tail cost

The finite free/wired stopping construction FG17--FG28 works at
any prescribed finite radius; its proof does not depend on the
square-root sampling schedule. Apply it instead at
\[
 t_k=k^{1/3},\qquad d_k=t_{k+1}-t_k,\qquad
 s_k=(t_k+t_{k+1})/2,\qquad R_k=e^{s_k},\quad k\ge1,
\]
\[
 \epsilon_k=\frac1{100(k+1)^2},\qquad
 a_k=\log\frac{\widehat{\mathcal R}_k}
                       {(4/5)^{(3-\rho)/2}}.
 \tag{GD23}
\]
Each selected box is finite and the same published
critical-state uniqueness input makes its stopping rule terminate.
The resulting exact finite partition sums satisfy
\[
                         |a_k-e(s_k)|\le2\epsilon_k.
 \tag{GD24}
\]
The actual \(e\) has uniformly bounded first derivative by
(GD1), (GD3)--(GD4), and the differentiated theta bound.
Since the absolute value map is Lipschitz,
\[
 \left|\int_{t_k}^{t_{k+1}}|e(t)|\,dt-d_k|a_k|\right|
 \le C d_k^2+2d_k\epsilon_k.
 \tag{GD25}
\]
Here \(d_k\asymp k^{-2/3}\), so for every \(M\ge K\ge1\),
\[
 \boxed{
 \left|\int_{t_K}^{t_{M+1}}|e(t)|\,dt
                    -\sum_{k=K}^M d_k|a_k|\right|
 \le C K^{-1/3}.}
 \tag{GD26}
\]
Taking increasing upper endpoints proves the equivalence
\[
 \boxed{\int_0^\infty|e(t)|\,dt<\infty
             \quad\Longleftrightarrow\quad
                    \sum_{k=1}^\infty d_k|a_k|<\infty.}
 \tag{GD27}
\]
When finite, the tails differ by at most \(C K^{-1/3}\).
These tails can be substituted into (GD17) and (GD20); moving
an endpoint to the adjacent grid point adds at most \(Cd_k\).

The schedule contains \(O((\log R)^3)\) radii up to \(R\).
It is deliberately denser than FG2: the absolute value can have
corners at zeros of \(e\), and the first-derivative quadrature
cost is \(\sum d_k^2\), which diverges for \(t_k=\sqrt k\).
No new finite calculation has been performed, and no uniform
bound on the terminating box sizes, arithmetic errors, or an
independently enclosed critical coupling is supplied.

## 6. A fixed positive lattice covariance with nonsummable unsmoothed drift

### 6.1 Statement and positive mass mixture

We now leave the Ising model. Fix \(s=5/4\), so
\(\rho=3-s=7/4\). We construct one stationary centered Gaussian
field on \(\mathbb Z^3\), with covariance \(G(0)=1\), such that
\[
 G(z)\ge0,\qquad G\text{ is positive definite and coordinate
 covariance reflection positive},
\]
\[
 \frac{F(R)}{R^\rho}\longrightarrow A_F\in(0,\infty),\qquad
 e,e'\in L^1(0,\infty),\qquad
 \int_0^\infty|g'(t)-\rho|\,dt=\infty.
 \tag{GD28}
\]
Here \(F,g,\mathcal R,e\) are formed from this same fixed
covariance and the same lattice Gaussian probes as above.
Its logarithmic heat function also has a uniformly zero-free
analytic neighborhood of the real line; see Section 6.5.

Let
\[
 \omega(k)=2\sum_{j=1}^3(1-\cos k_j),\qquad
 C_m(z)=\frac1{(2\pi)^3}\int_{[-\pi,\pi]^3}
                    \frac{e^{ik\cdot z}}{\omega(k)+m^2}\,dk,
\]
\[
 G(z)=c\int_0^1 m^{s-2}
       [1+h(\log(1/m))]C_m(z)\,dm,
 \qquad \|h\|_\infty\le\tfrac14.
 \tag{GD29}
\]
The function \(h\), supported on the positive half-line, is
specified below. The positive constant \(c\) normalizes \(G(0)=1\).
The lattice Green coefficients are nonnegative, as follows by
expanding the resolvent of the adjacency operator with positive
walk weights. Their Fourier multipliers are positive. Also
\(C_m(0)\le C_0(0)<\infty\) in three dimensions and
\(\int_0^1m^{s-2}dm<\infty\), so every covariance entry is finite.
Thus (GD29) is nonnegative and positive definite and defines
a stationary Gaussian field.

Coordinate covariance reflection positivity can be checked
without an additional field-theoretic assertion. Fix transverse
frequency \(k_\perp\) and set
\[
 a=m^2+2\sum_{j=2}^3(1-\cos k_j),\qquad
 r=\frac{a+2-\sqrt{a(a+4)}}2\in(0,1).
\]
The remaining one-dimensional inverse transform is
\[
                         \frac{r^{|n|}}{\sqrt{a(a+4)}}.
 \tag{GD30}
\]
This follows by solving the second-order resolvent recurrence
and matching its value at \(n=0\). Reflection through \(x_1=0\)
makes the covariance quadratic form a positive multiple of
\[
 \left|\sum_{x_1\ge0,x_\perp}
           f_x r^{x_1}e^{ik_\perp\cdot x_\perp}\right|^2.
 \tag{GD31}
\]
Reflection through \(x_1=1/2\), using \(x_1\ge1\), inserts the
positive factor \(r^{-1}\). Integrating over \(k_\perp\) and
the positive mass measure proves the claimed covariance
reflection positivity in each coordinate direction.

### 6.2 Exact continuum comparison and the logarithmic heat kernel

Replace the lattice multiplier by
\[
 \widehat G_c(k)
 =c\int_0^1\frac{m^{s-2}[1+h(\log(1/m))]}
                         {|k|^2+m^2}\,dm,\qquad k\in\mathbb R^3.
 \tag{GD32}
\]
On the Brillouin zone, \(\omega(k)\ge c_0|k|^2\) and
\(|\omega(k)-|k|^2|\le C|k|^4\). Consequently the difference
between the lattice multiplier and (GD32) is uniformly bounded:
the difference of the two resolvents is at most a constant,
uniformly in \(m,k\), before integrating \(m^{s-2}dm\).

Poisson summation of the spatial Gaussian gives a Fourier heat
integral with prefactor \(C R^3\) and kernel \(e^{-R^2|k|^2}\).
The bounded multiplier difference therefore costs \(O(1)\).
The nonzero reciprocal-lattice terms and the extension outside
the Brillouin zone cost a polynomial times \(e^{-cR^2}\).
Differentiating any fixed number of times with
\(D=R\partial_R\) only inserts polynomials in \(Rk\); hence
\[
 D^j(F_{\rm latt}(R)-F_c(R))=O_j(1),\qquad R\ge1.
 \tag{GD33}
\]
For the alias terms one uses the finite spectral mass \(G(0)\);
for the continuum exterior one uses
\(\widehat G_c(k)\le C|k|^{-2}\) away from zero. No derivative
of \(h\) is needed in this comparison.

Set
\[
 J(v)=\int_{\mathbb R^3}\frac{e^{-|p|^2}}{|p|^2+v^2}\,dp,
 \qquad
 K(x)=Z^{-1}e^{(s-1)x}J(e^x),
 \qquad \int_{\mathbb R}K=1.
 \tag{GD34}
\]
It is a positive probability density with exponential tails:
\(K(x)=O(e^{(s-1)x})\) at negative infinity and
\(K(x)=O(e^{-\rho x})\) at positive infinity.
In particular it has finite first absolute moment.
Changing variables \(p=Rk\), \(m=e^{x-t}\) in the heat integral
gives the exact expression
\[
 F_c(e^t)=A e^{\rho t}
                 [1-r_0(t)+(K*h)(t)],\qquad
 r_0(t)=\int_t^\infty K(x)\,dx,\quad A>0.
 \tag{GD35}
\]
The term \(K*h\) uses \(h(v)=0\) for \(v<0\). Both \(r_0\)
and \(r_0'\) are integrable on the positive half-line.

Every real Fourier frequency survives this heat kernel:
\[
 \widehat K(\xi)=
 \frac{\Gamma((s-i\xi)/2)}{\Gamma(s/2)}
 \frac{\sin(\pi(s-1)/2)}
      {\sin(\pi(s-1-i\xi)/2)}\ne0.
 \tag{GD36}
\]
Indeed, for \(z=s-1-i\xi\), interchange the absolutely convergent
integrals and use
\[
 \int_0^\infty\frac{v^{z-1}}{|p|^2+v^2}\,dv
   =|p|^{z-2}\frac{\pi}{2\sin(\pi z/2)},\qquad
 \int_{\mathbb R^3}e^{-|p|^2}|p|^{z-2}\,dp
   =2\pi\Gamma((z+1)/2).
 \tag{GD37}
\]
The first identity is Euler's beta integral and the gamma
reflection identity; the second is radial integration.
The standard identities and the absence of gamma zeros are
recorded in the primary reference
[NIST DLMF, Sections 5.12](https://dlmf.nist.gov/5.12),
[5.5](https://dlmf.nist.gov/5.5), and
[5.2](https://dlmf.nist.gov/5.2).
The gamma argument has positive real part, and the sine in the
denominator cannot vanish for real \(\xi\), proving (GD36).

### 6.3 Long, small, nearly resonant packets

Irrationality of \(\alpha/\beta\) supplies an increasing sequence
\[
 \xi_n=2\pi q_n/\beta\ge2^n,\qquad
 q_n\in\mathbb N,\qquad
 |\lambda(\xi_n)|=|e^{i\alpha\xi_n}-1|\le2^{-n}.
 \tag{GD38}
\]
For example, apply the elementary irrational rotation
approximation repeatedly beyond each preceding denominator.
There are arbitrarily large such denominators: otherwise an
irrational rotation could not approach the identity to
arbitrarily small error. No rate of Diophantine approximation
is imposed.

Choose a fixed nonnegative smooth function \(\eta\), supported
in \((0,1)\), equal to one on \([1/4,3/4]\), and at most one.
For a sufficiently small fixed \(\varepsilon_0>0\), set
\[
 \varepsilon_n=\varepsilon_0\,2^{-n}(1+\xi_n)^{-2},\qquad
 a_n=\varepsilon_n|\widehat K(\xi_n)|>0,\qquad
 L_n=(a_n\xi_n)^{-1}.
 \tag{GD39}
\]
Pick \(T_n\to\infty\), with \(T_1>1\), so the intervals
\([T_n,T_n+L_n]\) are disjoint and have gaps at least one.
Define
\[
 \eta_n(t)=\eta((t-T_n)/L_n),\qquad
 h_n(t)=\varepsilon_n\eta_n(t)\cos(\xi_nt),\qquad
 h=\sum_{n\ge1}h_n,
\]
\[
 p_n(t)=\varepsilon_n\eta_n(t)
               \operatorname{Re}[\widehat K(\xi_n)e^{i\xi_nt}],
 \qquad p=\sum_{n\ge1}p_n.
 \tag{GD40}
\]
The supports are locally finite and disjoint, so \(h\) is one
fixed smooth bounded function with \(\|h\|_\infty\le1/4\).
The factors \(a_n\) can be extremely small; their reciprocal
is explicitly paid by the packet length \(L_n\).

Because \(a_n\xi_n L_n=1\), direct integration over the plateau
of \(\eta_n\) yields, with constants independent of \(n,T_n\),
\[
 \|p_n\|_1\le C/\xi_n,\qquad
 c_1\le\|p_n'\|_1\le C_1,\qquad
 \|p_n'\|_\infty\le C a_n\xi_n.
 \tag{GD41}
\]
For the lower bound, the mean of \(|\sin|\) on the plateau is
bounded below once its length contains many periods; the
envelope-derivative contribution is at most \(C a_n\).
The choice of small \(\varepsilon_0\) ensures this uniformly
from the first packet onward. Thus
\[
 p\in L^1\cap L^\infty,\quad p(t)\to0,\quad
 p'\in L^\infty,\quad \|p'\|_1=\infty.
 \tag{GD42}
\]

The heat smoothing does not destroy this conclusion. Write
\(E_n=K*h_n-p_n\). The exact expression is the real part of
\[
 \varepsilon_n e^{i\xi_nt}
 \int K(x)e^{-i\xi_nx}
                  [\eta_n(t-x)-\eta_n(t)]\,dx.
 \tag{GD43}
\]
The translation inequalities
\[
 \|\eta_n(\cdot-x)-\eta_n\|_1\le|x|\|\eta'\|_1,\qquad
 \|\eta_n'(\cdot-x)-\eta_n'\|_1
                          \le |x|L_n^{-1}\|\eta''\|_1
\]
and the finite first moment of \(K\) give
\[
 \|E_n\|_1\le C\varepsilon_n,\qquad
 \|E_n'\|_1\le C\varepsilon_n(\xi_n+L_n^{-1}).
 \tag{GD44}
\]
These estimates are summable. The series of convolutions
agrees with convolution of \(h\), by domination using its
disjoint supports and bounded amplitude. Hence
\[
                         K*h=p+E,\qquad E\in W^{1,1}(\mathbb R).
 \tag{GD45}
\]
In particular \(E\) is bounded and tends to zero at both ends.
The derivatives of \(h\) and \(p\) of order one are bounded
because \(\sum\varepsilon_n\xi_n<\infty\); thus \(E'\) is
bounded as well.

Combining (GD33) and (GD35), for sufficiently large fixed \(t_0\),
\[
 \frac{F_{\rm latt}(e^t)}{A e^{\rho t}}=1+b(t),\qquad
 b=p+E_0,\qquad
 E_0\in W^{1,1}(t_0,\infty),\qquad |b|\le\tfrac12.
 \tag{GD46}
\]
Here \(E_0\) includes \(-r_0\) and the relative lattice error,
whose derivative also decays as \(O(e^{-\rho t})\).
We have \(b\to0\), \(b\in L^1\cap L^\infty\), \(b'\) bounded,
and \(\int|b'|=\infty\), since \(p'\) has infinite absolute
integral while \(E_0'\) has finite absolute integral.
It follows immediately that the actual lattice heat has fixed
amplitude \(A_F=A\), while
\[
 \int_{t_0}^\infty
 \left|\frac{d}{dt}\log(1+b(t))\right|dt=\infty.
 \tag{GD47}
\]

### 6.4 The actual correlation error and its derivative are integrable

Near resonance is needed to pay the derivative of the
correlation error. Expanding each shifted envelope in
\(\mathcal Lp_n\), using its carrier multiplier
\(\lambda(\xi_n)\), and applying the same translation
inequalities as in (GD44), gives
\[
 \|\mathcal Lp_n\|_1
       \le C\bigl(|\lambda(\xi_n)|/\xi_n+a_n\bigr),
\]
\[
 \|(\mathcal Lp_n)'\|_1
       \le C\bigl(|\lambda(\xi_n)|
                      +a_n\xi_n+a_n/L_n\bigr).
 \tag{GD48}
\]
For clarity, the carrier term before differentiation has norm
at most \(C a_nL_n|\lambda(\xi_n)|\); after differentiation
its main norm is at most
\(C a_n\xi_nL_n|\lambda(\xi_n)|\). The shifted-envelope
remainders have norms \(Ca_n\) and
\(Ca_n(\xi_n+L_n^{-1})\), respectively. These are exactly
the terms displayed in (GD48). All their sums are finite by
(GD38)--(GD39).

Thus \(\mathcal Lb\) and its derivative belong to \(L^1\).
The logarithm causes no unpaid term. If
\(H(b)=\log(1+b)-b\), then \(|H(b)|\le Cb^2\), so
\(H(b)\in L^1\). Moreover
\[
 |H(b)'|\le C|b b'|,
\qquad
 \int|p p'|\le C\sum_n a_n<\infty.
 \tag{GD49}
\]
The other products in
\((p+E_0)(p'+E_0')\) are integrable using boundedness of
\(p,p',E_0\) and integrability of \(E_0,E_0'\).
Therefore \(H(b)\in W^{1,1}\), and
\[
 \mathcal L\log(1+b),\quad
       [\mathcal L\log(1+b)]'\in L^1(t_0,\infty).
 \tag{GD50}
\]
The GC lattice Gaussian-completion identity depends only on
the positive covariance, so it applies to (GD29). Adding its
integrable \(\zeta,\zeta'\) identifies (GD50) with the actual
correlation error \(e,e'\), up to a bounded initial interval.
This proves all integrability assertions in (GD28).
Equation (GD21) also applies, so the inverse Gaussian
normalizer has infinite unsmoothed absolute logarithmic drift.

### 6.5 Uniform heat analyticity is present, not omitted

For any nonnegative lattice covariance with positive spectral
measure, Poisson summation writes \(R^{-3}F(R)\) as a positive
mixture of \(e^{-R^2|k+2\pi n|^2}\). It is nonincreasing.
Together with the positive spatial representation this proves
\(0\le g'\le3\), also for (GD29).

Under the heat posterior \(U=|z|^2/(4e^{2t})\), the exact identity
and this scale bound give
\[
 \mathbb E_t e^{\theta U}
 =\frac{F(e^t/\sqrt{1-\theta})}{F(e^t)}
 \le(1-\theta)^{-3/2},\qquad0\le\theta<1.
 \tag{GD51}
\]
For complex \(z\) in a fixed small disk,
\[
 \frac{F(e^{t+z})}{F(e^t)}
                 =\mathbb E_t e^{U(1-e^{-2z})}.
 \tag{GD52}
\]
For example \(|z|\le1/32\) implies
\(|1-e^{-2z}|<1/8\), so
\[
 \left|\frac{F(e^{t+z})}{F(e^t)}-1\right|
 \le (1-1/8)^{-3/2}-1<\tfrac12.
 \tag{GD53}
\]
These disks give a uniform zero-free strip, with consistent
logarithm branches fixed by the real positive values.
Cauchy's estimate bounds every fixed derivative of order \(j\ge1\)
of \(g\) uniformly by \(C j!a_0^{-j}\), for a universal \(a_0>0\).
Thus the counterexample includes the actual heat analyticity
and posterior moment structure. Its long nearly resonant
packets, not a loss of local regularity, cause the infinite
absolute drift.

## 7. Consequence for the unit's next target

There is now a paid conditional route from finite absolute
correlation certificates to a quantitative fixed-amplitude
modulus and to absolutely summable drift at every fixed
logarithmic smoothing scale. The assumptions and smoothing
cost are explicit in (GD12), (GD17), (GD20), and (GD26).

The stronger original-Ising target
\(\int^\infty|g'-\rho|<\infty\) would need additional information
beyond the structural heat properties used here. Even adding
absolute summability of the first correlation-error derivative
does not suffice in the positive Gaussian covariance class.
This limits that proposed inference; it does not alter the
original-Ising signed-integral amplitude criterion, establish
its hypothesis, or settle the conformal-limit problem.

## Fourteenth-batch continuation: a band removes the smoothing loss

[Band dilation drift](band-dilation-drift.md) replaces one fixed dilation
ratio by a smooth compact band of actual Gaussian correlations.
Absolute integrability of its defect and first logarithmic-radius
derivative, averaged over that band, is equivalent to unsmoothed
absolute exponent drift. An exponentially localized inverse gives a
direct tail modulus, and a nonnegative finite positive-probe series
characterizes the same condition. The original Ising condition remains
unproved; the one-ratio Gaussian example above fails this stronger
band criterion and therefore does not contradict it.
