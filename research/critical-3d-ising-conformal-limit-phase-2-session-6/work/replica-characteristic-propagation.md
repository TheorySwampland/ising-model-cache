# Arbitrary overlap sources and quantitative finite-array factorization

Date: 2026-10-29, UTC. Eleventh exploration batch, starting at main
1561a78047895d1c7b1fb505cf9f956014ef1dc8. The research lead reread
the root guide and complete unit entry. Other units remain
read-only. These are author derivations, without independent
review or a literature-priority claim.

## 1. Result and branch

Keep the original critical Ising replicas and the normalization
of RO, RJ and QW:
\[
 G(x)=E\sigma_0\sigma_x,\quad
 \chi_R=\sum_{|x|_\infty\le R}G(x),\quad
 B_R=\sum_{|x|_\infty\le R}G(x)^2,\quad
 q=Q_R=\frac{\chi_R^2}{R^3B_R},
 \tag{CP1}
\]
\[
 \mathcal O_R^{ab}(f)=
  (R^3B_R)^{-1/2}
       \sum_x f(x/R)\sigma_x^{(a)}\sigma_x^{(b)}.
 \tag{CP2}
\]
Fix finitely many real Schwartz probes and pair labels,
allowing repeated pair labels, and form
\[
 X_R=(\mathcal O_R^{e_j}(f_j))_{j=1}^d.
 \tag{CP3}
\]
Let \(\Gamma_R\) be the centered Gaussian law with the
actual covariance matrix of \(X_R\). Let \(\Gamma_0\)
be the law of \((W^{e_j}(f_j))_j\), where the \(W^e\)
are independent unit white noises for distinct pair labels.
Thus
\[
 (\Sigma_R)_{jk}
   ={\bf1}_{e_j=e_k}C_R(f_j,f_k),\qquad
 (\Sigma_0)_{jk}
   ={\bf1}_{e_j=e_k}\int f_jf_k.
 \tag{CP4}
\]
Neither covariance matrix needs to be invertible.

For a rate convenient at every \(q>0\), define
\[
 L(q)=1+\log_+(1/q),\qquad
 \rho(q)=\min\left\{1,
       \sqrt{\frac{\log(e+L(q))}{L(q)}}\right\}.
 \tag{CP5}
\]
As \(q\downarrow0\), this is of order
\(\sqrt{\log\log(1/q)/\log(1/q)}\).
The new conclusions are:

* QW's small-source restriction can be removed. On every
  fixed frequency box, the characteristic error at the
  actual covariance is \(O(q^{1/2-\eta})\), for every
  \(0<\eta<1/2\). If the observed replica graph is
  bipartite, it is \(O(q^{1-\eta})\), for every
  \(0<\eta<1\).
* At every fixed overlap characteristic strength, the
  centered four-cycle kernel has operator norm
  \(O(q^{1/4-\varepsilon})\), for every
  \(0<\varepsilon<1/4\). The resulting magnetic
  factorization holds with arbitrary individually
  \(L^2\)-bounded one-replica observables.
* The whole finite overlap vector satisfies
  \[
        W_1(\mathcal L(X_R),\Gamma_0)
                              \le C\rho(Q_R).
   \tag{CP6}
  \]
* More strongly, for every globally Lipschitz
  \(H:\mathbb R^d\to\mathbb R\) and arbitrary
  \(F_{a,R}\in L^2(\mu)\), each depending on the full
  configuration of its own replica,
  \[
  \boxed{
  \begin{split}
  &\left|
   E\left[\prod_aF_{a,R}(\sigma^{(a)})H(X_R)\right]
        -\left(\prod_a EF_{a,R}\right)\Gamma_0(H)
       \right|\\
  &\hspace{13mm}\le
       C\,\operatorname{Lip}(H)\,\rho(Q_R)
                       \prod_a\|F_{a,R}\|_2 .
  \end{split}}
   \tag{CP7}
  \]
  This includes all bounded Lipschitz tests and does not
  require \(H\) to separate into functions of individual
  overlap labels.
* If finite magnetic vectors, one from each replica, have
  uniformly bounded second moments, their joint law with
  \(X_R\) is within \(C\rho(Q_R)\) in \(W_1\) of the product
  of their actual magnetic marginal law and \(\Gamma_0\).
  No magnetic limit has to be selected for this comparison.

The constants depend on the fixed probes, dimensions and,
where appropriate, the indicated exponent loss or moment
bound. The inequalities are finite statements for all
real \(R\ge1\). Their useful small parameter is the actual
\(Q_R\); no assertion that \(Q_R\to0\) is made. They say
nothing about decoupling on a branch where \(Q_R\) stays
bounded away from zero.

The improvement uses a finite characteristic Taylor
polynomial with a Gaussian-controlled remainder. The
factorial moment constants from QW make the order grow
with \(\log(1/q)\). No unproved continuation of an infinite
moment series outside its convergence disk is used.

## 2. Quantitative inputs from QW

Fix \(M\ge4\), and retain
\[
 a_M(f)=\sup_u(1+|u|_2^2)^M|f(u)|,\qquad
 b_M(f)=\max_{|\alpha|\le2}a_M(\partial^\alpha f).
 \tag{CP8}
\]
For a real scalar source
\[
 Y_R=\sum_e\mathcal O_R^e(h_e),\qquad
 A=\sum_ea_M(h_e),\qquad
 v_R=EY_R^2,
 \tag{CP9}
\]
let \(Z_R\sim N(0,v_R)\). QW25 and its source expansion
give, with a single constant \(c_M\) independent of the
moment order,
\[
 |EY_R^m-EZ_R^m|
       \le2m!(c_MA)^m
       \begin{cases}
          q,&m\ge4\text{ even},\\
          \sqrt q,&m\ge3\text{ odd}.
       \end{cases}
 \tag{CP10}
\]
Orders zero, one and two agree exactly. The weighted
two-cycle estimate gives
\[
                         v_R\le c_M A^2.
 \tag{CP11}
\]
If the replica graph with edges \(e\) is bipartite,
flipping every original replica in one part sends
\(Y_R\) to \(-Y_R\). All odd moments then vanish exactly.
Thus for \(0<q\le1\) every nonzero error in (CP10) is
bounded by \(2m!(c_MA)^m q^\nu\), where
\[
 \nu=\begin{cases}
       1,&\text{the source replica graph is bipartite},\\
       1/2,&\text{without that assumption}.
     \end{cases}
 \tag{CP12}
\]

The other quantitative input is QW5:
\[
 |C_R(f,g)-\textstyle\int fg|
                \le c_M b_M(f)b_M(g)\,q^{2/3}.
 \tag{CP13}
\]
It remains in the original normalization and includes its
mesh error. For every fixed probe vector, QW's variance
and fourth-moment estimates also give
\[
     \sup_{R\ge1}E|X_R|^4<\infty.
 \tag{CP14}
\]
Here and below \(|\cdot|\) denotes a Euclidean norm for
finite-dimensional vectors. These uniform bounds use the
canonical bound \(0<Q_R\le27\), not a small-\(Q_R\) limit.

## 3. A finite Taylor estimate at every real frequency

For every real \(u\) and integer \(n\ge2\), the integral
Taylor remainder satisfies
\[
 \left|e^{iu}-\sum_{m=0}^{2n-1}\frac{(iu)^m}{m!}\right|
                            \le\frac{|u|^{2n}}{(2n)!}.
 \tag{CP15}
\]
The bound follows from \(|e^{is}|=1\) along the real
integration segment. It is valid at arbitrarily large
\(u\).

Apply (CP15) to \(tY_R\) and \(tZ_R\). The error between
the expectations of their Taylor polynomials is bounded
by the moment differences in (CP10). The sum of the two
remainders is at most
\[
 \begin{split}
 \frac{|t|^{2n}}{(2n)!}
          (E|Y_R|^{2n}+E|Z_R|^{2n})
 &\le
       2\frac{(v_Rt^2/2)^n}{n!}
                  +2q(c_MA|t|)^{2n}.
 \end{split}
 \tag{CP16}
\]
This is the crucial use of the Gaussian target:
the actual even moment is bounded by the Gaussian even
moment plus its quantitative QW error. A general
exponential-moment bound would give a much weaker
remainder at large frequency.

Combining (CP10), (CP12) and (CP16), for \(0<q\le1\),
\[
 \begin{split}
 |Ee^{itY_R}-e^{-v_Rt^2/2}|
 &\le
 2q^\nu\sum_{m=3}^{2n}(c_MA|t|)^m
               +2\frac{(v_Rt^2/2)^n}{n!}\\
 &\le
 \boxed{
 2q^\nu(1+c_MA|t|)^{2n}
             +2\left(\frac{c_MA^2t^2}{n}\right)^n .}
 \end{split}
 \tag{CP17}
\]
In the last step use
\(\sum_{m=3}^{2n}x^m\le(1+x)^{2n}\),
\(n!\ge(n/e)^n\), and (CP11), enlarging \(c_M\).
There is no small-frequency assumption.

For the vector in (CP3), set
\[
 A_*=\max_j a_M(f_j),\qquad B_*=\max_j b_M(f_j).
 \tag{CP18}
\]
The source \(t\cdot X_R\), after aggregating probes with
the same label, has \(A\le A_*\|t\|_1\). Consequently
\[
 \boxed{
 |\phi_{X_R}(t)-e^{-t^\mathsf T\Sigma_Rt/2}|
 \le
 2q^\nu(1+c_MA_*\|t\|_1)^{2n}
       +2\left(\frac{c_M A_*^2\|t\|_1^2}{n}\right)^n .}
 \tag{CP19}
\]
The bipartite option in (CP12) refers to the graph of
the observed pair labels. A direction with fewer nonzero
labels may permit the better exponent even when the
whole observed graph is not bipartite.

The white-noise target is obtained by adding
\[
 |e^{-t^\mathsf T\Sigma_Rt/2}
                 -e^{-t^\mathsf T\Sigma_0t/2}|
            \le c_M B_*^2\|t\|_1^2 q^{2/3}.
 \tag{CP20}
\]
Both quadratic forms are nonnegative; the exponential
has derivative of modulus at most \(1/2\) on that
half-line. Equation (CP13) controls their difference.

## 4. Fixed frequency boxes and their exponent loss

Fix \(T<\infty\), and choose any \(0<\beta<\nu\).
Write \(L=\log(1/q)\) for small \(q\), and take
\[
 n=\left\lceil k\,\frac{L}{\log L}\right\rceil,\qquad
                    k=\frac{\nu+\beta}{2}.
 \tag{CP21}
\]
Uniformly for \(\|t\|_1\le T\), the logarithm of the
first term in (CP19), apart from its constant, is
\(-\nu L+O_T(L/\log L)\). The logarithm of the second
term is
\(-kL+O_T(L\log\log L/\log L)\).
Since both \(\nu\) and \(k\) exceed \(\beta\), each
term is at most a constant times \(q^\beta\) for small
enough \(q\). The remaining compact interval of \(q\)'s
is covered by the trivial characteristic bound.
Thus
\[
 \boxed{
 \sup_{\|t\|_1\le T}
       |\phi_{X_R}(t)-e^{-t^\mathsf T\Sigma_Rt/2}|
                          \le C_{T,\beta}q^\beta,
                  \qquad 0<\beta<\nu .}
 \tag{CP22}
\]
This gives \(q^{1/2-\eta}\) in general and \(q^{1-\eta}\)
for bipartite observed graphs. At the white covariance,
(CP20) preserves the general \(q^{1/2-\eta}\) rate.
For a fixed bipartite graph it gives the unqualified
rate \(O(q^{2/3})\), by choosing any
\(\beta\in(2/3,1)\) in (CP22).

The arbitrarily small exponent loss in the same-covariance
bound is proved here. An exact \(O(q^\nu)\) extension to
all fixed frequencies is not asserted.

## 5. A growing frequency window

The finite form (CP19) also controls frequencies that
grow as \(q\) decreases. For sufficiently large
\(L=\log(1/q)\), choose
\[
 n=\left\lfloor\frac{L}{64\log(e+L)}\right\rfloor,\qquad
                  T=\kappa\sqrt n,
 \tag{CP23}
\]
where \(\kappa>0\) is fixed and sufficiently small in
terms of the fixed profile seminorms. Restrict initially
to \(q\) small enough that \(n\ge2\) and \(T\ge1\).

Choose \(\kappa\) so that the ratio in the second term
of (CP19), for \(\|t\|_1\le T\), is at most \(1/4\).
The logarithm in the first term satisfies
\[
 2n\log(1+c_MA_*T)
           \le n\log n+O(n)\le L/4
 \tag{CP24}
\]
for all sufficiently large \(L\).
Since \(\nu\ge1/2\), (CP19) is then at most
\(2e^{-L/4}+2\,4^{-n}\). By (CP20), the covariance
replacement contributes at most \(cT^2e^{-2L/3}\).
Therefore
\[
 \sup_{\|t\|_1\le T}
       |\phi_{X_R}(t)-e^{-t^\mathsf T\Sigma_0t/2}|
                         \le C e^{-cn}.
 \tag{CP25}
\]
The constants \(c,C,\kappa\) are independent of \(R,n,T\)
once the probes are fixed. In particular,
\[
      T\asymp\sqrt{\frac{L}{\log(e+L)}},
                 \qquad T^{-1}\le C\rho(q).
 \tag{CP26}
\]
The same choice of a smaller \(\kappa\) will control
the four-copy sources needed next.

## 6. Arbitrary-strength characteristic kernels

For a finite vector of probes of one overlap, write
\[
 U_R(s,t)=(\mathcal O_R(s,t)(g_j))_{j=1}^k,
 \qquad
 k_{\xi,R}(s,t)=
 e^{i\xi\cdot U_R(s,t)}
             -e^{-\xi^\mathsf T S_R\xi/2},
 \tag{CP27}
\]
where \(S_R\) is its actual covariance matrix.
The associated integral operator \(K_{\xi,R}\) acts on
\(L^2(\mu)\). The kernel is bounded and Hilbert--Schmidt.
For four independent replicas,
\[
 \operatorname{Tr}[(K_{\xi,R}K_{\xi,R}^*)^2]
  =E[k_{\xi,R}^{12}\overline{k_{\xi,R}^{32}}\,
                    k_{\xi,R}^{34}\overline{k_{\xi,R}^{14}}].
 \tag{CP28}
\]
Expand this into its sixteen terms. Each characteristic
expectation involves a subset of a four-cycle, with
sources equal to \(\pm h_\xi\), where
\(h_\xi=\sum_j\xi_jg_j\). Every such graph is bipartite.
The product of its independent same-covariance Gaussian
means is precisely the term to subtract. The complete
Gaussian four-cycle expression is zero by centering.
All scalar centering coefficients have modulus at most
one.

Apply (CP17) with \(\nu=1\) to each subset source.
Its envelope seminorm sum is at most
\(4\sum_j|\xi_j|a_M(g_j)\). After absorbing this factor
four into constants, for all \(n\ge2\), \(0<q\le1\),
and \(\|\xi\|_1\le T\),
\[
 \boxed{
 \|K_{\xi,R}\|_{\rm op}
 \le C\left[
       q(1+cT)^{2n}
           +\left(\frac{cT^2}{n}\right)^n
                \right]^{1/4}.}
 \tag{CP29}
\]
The fourth root follows because the nonnegative trace
in (CP28) bounds \(\|K_{\xi,R}\|_{\rm op}^4\).
The constants depend on the fixed probe vector.

At every fixed \(T\), (CP22) applied to the subset
sources instead gives
\[
 \boxed{
 \sup_{\|\xi\|_1\le T}\|K_{\xi,R}\|_{\rm op}
                \le C_{T,\varepsilon}q^{1/4-\varepsilon},
                       \qquad0<\varepsilon<1/4 .}
 \tag{CP30}
\]
Take the bipartite characteristic exponent
\(\beta=1-4\varepsilon\) before taking the fourth root.
This removes QW47's small-source restriction.

For the operator centered at the unit-white-noise mean
instead, denote it by \(K_{\xi,R}^{\,0}\). Its difference
from \(K_{\xi,R}\) is a constant kernel, whose operator
norm is the absolute difference between the two Gaussian
means. Thus
\[
 \|K_{\xi,R}^{\,0}\|_{\rm op}
          \le\|K_{\xi,R}\|_{\rm op}+cT^2q^{2/3},
                    \qquad\|\xi\|_1\le T.
 \tag{CP31}
\]
The same exponent in (CP30) consequently holds for
white-noise centering.

For the growing window (CP23), shrink \(\kappa\) if
necessary to handle the factor four in the sources.
Equations (CP29)--(CP31) then give
\[
       \sup_{\|\xi\|_1\le T}
                 \|K_{\xi,R}^{\,0}\|_{\rm op}
                                      \le C e^{-cn}.
 \tag{CP32}
\]
Taking a fourth root only decreases the positive
constant \(c\).

## 7. Magnetic factorization at arbitrary frequencies

Group the vector \(X_R\) by its finitely many distinct
pair labels \(e\). For a Fourier vector \(t\in\mathbb R^d\)
let \(h_e(t)=\sum_{j:e_j=e}t_jf_j\). Then
\[
 e^{it\cdot X_R}=\prod_e e^{i\mathcal O_R^e(h_e(t))}.
 \tag{CP33}
\]
Let \(F_{a,R}\in L^2(\mu)\) depend on the full original
configuration of replica \(a\), and put
\[
                       B_F=\prod_a\|F_{a,R}\|_2.
 \tag{CP34}
\]
The replicas are independent, so
\(\|\prod_aF_{a,R}(\sigma^{(a)})\|_2=B_F\) and its
expectation is \(\prod_aEF_{a,R}\).

Telescope the bounded edge factors in (CP33), replacing
one at a time by its unit-white-noise Gaussian mean.
For a selected edge, condition on all replicas except
its two endpoints. Every other characteristic factor,
or Gaussian scalar already substituted, has modulus at
most one. The two endpoint functions therefore have
conditional \(L^2\) norms bounded by their original
norms. Apply the operator bound (CP31), and integrate
the remaining vertices using \(\|F\|_1\le\|F\|_2\).
Summing edges proves
\[
 \begin{split}
 &\left|E\left[\prod_aF_{a,R}(\sigma^{(a)})
                         e^{it\cdot X_R}\right]
       -\left(\prod_aEF_{a,R}\right)
                            e^{-t^\mathsf T\Sigma_0t/2}
            \right|\\
 &\hspace{17mm}\le
       B_F\sum_e\|K_{h_e(t),R}^{\,0}\|_{\rm op}.
 \end{split}
 \tag{CP35}
\]
This telescope uses bounded characteristic edge kernels.
It does not apply an unbounded polynomial edge estimate
to shared-variable products.

For every fixed \(T\) and \(0<\varepsilon<1/4\),
\[
 \boxed{
 \sup_{\|t\|_1\le T}
 \left|E\left[\prod_aF_{a,R}e^{it\cdot X_R}\right]
       -\left(\prod_aEF_{a,R}\right)\widehat\Gamma_0(t)
 \right|
                \le C_{T,\varepsilon}
                       q^{1/4-\varepsilon}B_F .}
 \tag{CP36}
\]
There is no small overlap-source restriction. The vertex
functions may vary with \(R\); no regularity of them as
functions of the full spin configurations is required.

For the growing window (CP23), the corresponding bound is
\[
 \boxed{
 \sup_{\|t\|_1\le T}
 \left|E\left[\prod_aF_{a,R}e^{it\cdot X_R}\right]
       -\left(\prod_aEF_{a,R}\right)\widehat\Gamma_0(t)
 \right|\le C e^{-cn}B_F .}
 \tag{CP37}
\]
The number of distinct pair labels is fixed and absorbed
in \(C\).

An immediate Fourier-test consequence is useful in its
own right. Suppose
\[
             H(x)=\int_{\|t\|_1\le T}e^{it\cdot x}\,d\lambda(t)
 \tag{CP38}
\]
for a finite complex measure \(\lambda\). Integrating
(CP36) gives the same magnetic factorization with error
\[
                  C_{T,\varepsilon}
                  \|\lambda\|_{\rm TV}
                         q^{1/4-\varepsilon}B_F.
 \tag{CP39}
\]
This includes trigonometric polynomials and general
bounded tests with a finite compactly supported Fourier
measure, even when the test couples all the observed
overlap coordinates.

## 8. A Fourier smoothing device

Here is an explicit approximation suitable for laws that
may have atoms or singular covariance matrices. Choose
a nonzero smooth Fourier bump supported in
\(\{\|t\|_1<1/2\}\), let \(\psi\) be its inverse Fourier
transform, and normalize
\[
                 K(x)=\frac{|\psi(x)|^2}{\int|\psi|^2}.
 \tag{CP40}
\]
Then \(K\) is a nonnegative Schwartz probability density,
has finite first moment, and \(\widehat K\) is supported
in \(\{\|t\|_1\le1\}\). Also \(|\widehat K|\le1\).
The support assertion follows because the Fourier
transform of \(|\psi|^2\) is a convolution of the bump
and its reflected conjugate. Put
\[
                         K_T(x)=T^dK(Tx).
 \tag{CP41}
\]

Let \(H\) be globally Lipschitz with \(H(0)=0\), and
temporarily normalize \(\operatorname{Lip}(H)\le1\).
Choose a fixed smooth cutoff \(0\le\chi\le1\), equal
to one on the unit Euclidean ball and zero outside
the ball of radius two. For \(S\ge1\), set
\[
             H_S(x)=H(x)\chi(x/S),\qquad
                        \widetilde H_{S,T}=H_S*K_T.
 \tag{CP42}
\]
Because \(|H(x)|\le|x|\),
\[
 \operatorname{Lip}(H_S)\le C_d,\qquad
 \|H_S\|_1\le C_dS^{d+1},\qquad
 \|\widetilde H_{S,T}-H_S\|_\infty\le C_d/T.
 \tag{CP43}
\]
The last estimate uses the finite first moment of \(K\).
Moreover \(\widetilde H_{S,T}\) has an integrable Fourier
transform supported in \(\{\|t\|_1\le T\}\), with
\[
 \int|\widehat{\widetilde H}_{S,T}(t)|\,dt
                         \le C_dS^{d+1}T^d.
 \tag{CP44}
\]
Indeed, \(|\widehat H_S|\le\|H_S\|_1\) and
\(|\widehat K(t/T)|\le1\). All Fourier inversion constants
are absorbed into \(C_d\).

These are deterministic approximations. No density or
nondegeneracy of the probability laws is needed.

## 9. All Lipschitz tests, weighted by full magnetic observables

We now prove (CP7). Subtract \(H(0)\); its contribution
cancels exactly because the original replicas are
independent. Normalize the remaining Lipschitz constant
to one, and use (CP42).

For the actual weighted expectation, Cauchy--Schwarz
and (CP14) give
\[
 \begin{split}
 &\left|E\left[\prod_aF_{a,R}
                         (H-H_S)(X_R)\right]\right|\\
 &\qquad\le
      B_F\left(E[|X_R|^2{\bf1}_{|X_R|>S}]\right)^{1/2}
      \le \frac{B_F}{S}(E|X_R|^4)^{1/2}
      \le C B_F/S .
 \end{split}
 \tag{CP45}
\]
For the Gaussian target, the second moment already gives
\[
       \left|\left(\prod_aEF_{a,R}\right)
                      \Gamma_0(H-H_S)\right|
                  \le C B_F/S.
 \tag{CP46}
\]
Equation (CP43) bounds the smoothing error in both
expectations by \(CB_F/T\). Applying Fourier inversion,
(CP44) and the uniform characteristic estimate (CP37)
to the smoothed test gives a further error at most
\[
                         C B_F S^{d+1}T^d e^{-cn}.
 \tag{CP47}
\]
Take \(S=T\), with the growing window (CP23). Combining
these estimates yields
\[
 \begin{split}
 &\left|E\left[\prod_aF_{a,R}H(X_R)\right]
         -\left(\prod_aEF_{a,R}\right)\Gamma_0(H)\right|\\
 &\qquad\le
       C B_F\left(T^{-1}+T^{2d+1}e^{-cn}\right)
                        \le C B_F\rho(q).
 \end{split}
 \tag{CP48}
\]
A fixed power of \(T\asymp\sqrt n\) is absorbed by the
exponential. Restore \(\operatorname{Lip}(H)\) to obtain
(CP7) for small \(q\). For the remaining bounded range
of \(q\), use Cauchy--Schwarz, the uniform second moments,
and the fact that \(\rho(q)\) is bounded away from zero
there. This proves the estimate for every \(R\ge1\).

The estimates are uniform over \(H\) with bounded
Lipschitz constant and over all allowed vertex functions.
Such tests may depend on \(R\). Only the finite set of
overlap probes and its dimension are fixed. Although the
final \(H\) may be unbounded, all graph telescoping was
performed on bounded characteristic kernels; the passage
to \(H\) used the explicit fourth-moment tail estimate
(CP45).

The theorem controls separable products of arbitrary
one-replica magnetic observables. It does not give
uniform factorization against arbitrary nonseparable
functions of all full spin configurations. Those
configurations still determine the overlaps exactly.

## 10. Finite distribution metrics and magnetic joint laws

Use the dual form of the first Wasserstein distance,
\[
 W_1(\lambda,\lambda')
  =\sup_{\operatorname{Lip}(H)\le1,\ H(0)=0}
                  \left|\lambda(H)-\lambda'(H)\right|.
 \tag{CP49}
\]
The laws here have finite first moments. Taking
\(F_{a,R}=1\) in (CP7) immediately proves (CP6) for the
entire finite overlap array. In particular its bounded
Lipschitz distance has the same upper bound.

There is also a joint statement that compares with
the actual magnetic marginals. For each replica let
\(V_{a,R}\) be any measurable finite-dimensional vector
of its full spin configuration, with fixed dimension,
and suppose
\[
                  \sup_{R\ge1}\sum_aE|V_{a,R}|^2<\infty.
 \tag{CP50}
\]
Write \(V_R=(V_{a,R})_a\). Its marginal law is already
the product of the one-replica laws, by replica
independence. Let \(Z\sim\Gamma_0\) be independent of
an independent realization of \(V_R\). Then
\[
 \boxed{
 W_1\!\left(\mathcal L(V_R,X_R),
                   \mathcal L(V_R)\otimes\Gamma_0\right)
                              \le C\rho(Q_R).}
 \tag{CP51}
\]

To prove this, in (CP37) take
\(F_{a,R}=e^{is_a\cdot V_{a,R}}\). All their \(L^2\)
norms are one. The characteristic estimate is uniform
over arbitrary \(s_a\), because only the overlap
frequencies enter the operator norm bound. Thus the
joint characteristic difference is at most \(Ce^{-cn}\)
on the full frequency ball of radius \(T\) in its
fixed total dimension.

For completeness, the unweighted form of the smoothing
argument needs only second moments. For any two laws
\(\lambda,\lambda'\) on \(\mathbb R^D\) with second
moments at most \(B\), if
\[
       \sup_{\|t\|_1\le T}
                  |\widehat\lambda(t)-\widehat\lambda'(t)|
                         \le\delta,\qquad T\ge1,
 \tag{CP52}
\]
then (CP42)--(CP44), with \(S=T\), imply
\[
           W_1(\lambda,\lambda')
          \le C_D\left(\frac{1+B}{T}
                                  +T^{2D+1}\delta\right).
 \tag{CP53}
\]
The cutoff error is now bounded by
\(E[|Y|{\bf1}_{|Y|>T}]\le E|Y|^2/T\), without a
weighted Cauchy--Schwarz step. The smoothing and Fourier
errors are unchanged. Condition (CP50) and the uniform
overlap second moments bound both joint laws' second
moments. Apply (CP53) with \(\delta=Ce^{-cn}\), then
(CP26), to prove (CP51). As before, the remaining
range of \(q\)'s is covered by uniform moments.

When \(V_{a,R}\) is a finite collection of actual
magnetic field probes, (CP51) therefore quantifies
decoupling wherever their stated uniform second-moment
bound is available. It compares to their current
magnetic laws and assumes no Gaussian magnetic limit,
magnetic uniqueness, rotation, or conformal invariance.

## 11. Provenance and limitations

The starting estimates are those proved in this unit's
[replica-quantitative-wick.md](replica-quantitative-wick.md),
proof blob 764b2544f85cb93b13b820d5edd0bbfd25842866:
QW25 supplies the all-order factorial error, QW5 the
white covariance rate, and QW43--QW49 the four-cycle
operator method and small-source predecessor.
The original-replica construction, diagram interpretation
and bounded-edge telescope come from
[replica-joint-decoupling.md](replica-joint-decoupling.md),
proof blob 065a4774ffe191279b3305a19d53e66735e0f29f.
Their original-model inputs and primary literature
sources remain those recorded in QW and RO.

The new derivation is finite: use the original even
moment to control a characteristic Taylor remainder,
then exploit its Gaussian part to increase both the
Taylor order and the frequency window. The resulting
bounded characteristic kernels are sufficient for
magnetic telescoping. Fourier smoothing and uniform
moment tails then give an actual finite-dimensional
distribution metric and the stronger weighted
Lipschitz statement.

Neither the near-power bounds nor the logarithmic
metric rate is claimed optimal. An exact
\(O(Q_R^{1/4})\) operator bound for arbitrary fixed
characteristic strengths is not established here.
The estimate (CP17), rather than an asymptotic choice
of \(n\), is available if sharper constants or a
particular source scale are needed.

All conclusions retain the actual \(Q_R\). The argument
does not prove its decay and does not turn a different
normalization branch into white noise. The finite
magnetic marginals in (CP51) may have many subsequential
limits; the estimate supplies decoupling on a
\(Q_R\to0\) branch without resolving their identities
or the full magnetic conformal-limit problem.
