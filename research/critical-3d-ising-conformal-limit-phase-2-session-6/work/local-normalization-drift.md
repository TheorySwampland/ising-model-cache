# Sparse local defects and summable normalization drift

Date: 2026-10-29, America/Los_Angeles. Twelfth exploration batch.
Starting main: 40a552f42f1e9cab3f39244c310d57bcc18f3796.
The root guide and complete unit entry were read.
Other units remain read-only. These are exploratory author
derivations from the named original-model inequalities, not
independent certification or claims of literature priority.

## 1. Two different local-defect statements

Let \(\mu\) be the original critical free nearest-neighbor
Ising state on \(\mathbb Z^3\). Set
\[
 \begin{gathered}
 G(x)=\mu(\sigma_0\sigma_x),\qquad
 \chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
 g(u)=e^{-|u|^2/2},\\
 M_R(f)=\sum_xf(x/R)\sigma_x,\qquad
 V_R=\mu M_R(g)^2,\qquad
 \Phi_R=V_R^{-1/2}\sum_x\sigma_x\delta_{x/R}.
 \end{gathered}
 \tag{ND1}
\]
The variance here is the actual original Gaussian-source
variance. Neither a magnetic scaling exponent nor its
amplitude is assumed.

There are two results.

* A perturbation supported on \(N_R\) spins has a coupling
  cost at most \(C N_R\sqrt{\chi_R/R^3}\) for the whole
  normalized distribution field. The bound is uniform in
  the strength, sign pattern, locations and rarity of the
  local perturbation. In particular \(N_R=o(\sqrt R)\)
  leaves every actual magnetic scaling limit unchanged.
* For a fixed finite-spin perturbation, the centered
  Gaussian variance ratio and each of its fixed-order
  logarithmic derivatives differ from the original ones
  by \(O(R^{-1})\). The normalization drift is therefore
  absolutely integrable. Its fixed-amplitude multiplier
  is exactly one.

The second statement needs the perturbation to be fixed
as \(R\) changes. A varying bounded local prior has an
explicit speed cost. Section 7 gives an actual one-site
example whose variance ratio still tends to one, although
the absolute normalization drift is infinite.

These conclusions concern finite-spin likelihoods in the
original Ising model. An extensive interaction change, a
surface containing order \(R^2\) sites, and a change of
critical quartic prior are outside this theorem.

## 2. Original spatial and distribution-field budgets

The adopted MMS/sliding infrared and susceptibility
estimates, together with the positive Gaussian convolution,
give for \(R\ge2\)
\[
 \begin{gathered}
 cR^{4/3}\le\chi_R\le CR^2,\qquad
 \chi_{\lambda R}\le C\lambda^2\chi_R\quad(\lambda\ge1),\\
 G(z)\le C\chi_R/R^3\quad(|z|_\infty\ge R),\qquad
 cR^3\chi_R\le V_R\le CR^3\chi_R .
 \end{gathered}
 \tag{ND2}
\]
Integer roundings only alter constants. For the last
comparison, the discrete Gaussian convolution is bounded
below by \(cR^3\) on \(|z|_\infty\le R\) and above by
\(CR^3 e^{-|z|^2/(CR^2)}\). Sum successive shells and
use the displayed susceptibility comparison. These are
the original correlations throughout.

Write
\[
                       p_4(f)=\sup_u\langle u\rangle^4|f(u)|.
\]
There is a useful row estimate uniform in every lattice
site \(i\):
\[
 \boxed{\quad
  \sum_x |f(x/R)|G(x-i)\le C p_4(f)\chi_R .
 \quad}
 \tag{ND3}
\]
To prove it, split at \(|x-i|_\infty\le R\). The inner
part is at most \(p_4(f)\chi_R\). In the outer part use
the pointwise bound in (ND2) and
\(\sum_x\langle x/R\rangle^{-4}\le CR^3\).
The location \(i\) never enters the constant.
In particular
\[
 \mu|M_R(f)|^2
       \le C p_4(f)^2 R^3\chi_R
       \le C p_4(f)^2 V_R.
 \tag{ND4}
\]
The same absolute-coefficient estimate applies to a
cross covariance.

Use the fixed Hermite distribution norm
\[
 \|u\|_{-6}^2
      =\sum_{\alpha\in\mathbb N^3}
          (1+|\alpha|)^{-12}|u(h_\alpha)|^2 .
 \tag{ND5}
\]
Weighted Sobolev evaluation gives
\[
 p_4(h_\alpha)\le C(1+|\alpha|)^3,\qquad
       \|\delta_v\|_{-6}\le C\langle v\rangle^{-4}.
\]
For an elementary verification, the \(H^2(\mathbb R^3)\)
norm of \(\langle u\rangle^4h_\alpha(u)\) is bounded
by \(C(1+|\alpha|)^3\): its coordinate/derivative terms
have total ladder-operator degree at most six.
Sobolev evaluation proves the first bound. Squaring,
weighting by \((1+|\alpha|)^{-12}\), and summing the
\(O((1+n)^2)\) indices at level \(n\) proves the second.
The same convergent series will control field moments.
The normalization and norm agree with the original-Ising
specialization of the local-defect field framework [LD].

## 3. Growing sparse supports with arbitrary likelihood strength

Let \(A_R\subset\mathbb Z^3\) be any finite set, and let
\[
 L_R=L_R(\sigma_{A_R})\ge0,\qquad
 \mu L_R=1,\qquad
 \mu_R^L=L_R\mu,\qquad
 N_R=|A_R|,\qquad
 d_R=N_R\sqrt{\chi_R/R^3}.
 \tag{ND6}
\]
All finite patterns have positive probability. The
likelihood can represent any local potential, any
mixture of local constraints, or exact conditioning.
No upper bound for \(\|L_R\|_\infty\) enters this section.
Let \(\Phi_R^L\) have the same coefficients and original
normalizer as \(\Phi_R\), but spin law \(\mu_R^L\).

There is a coupling such that
\[
 \boxed{\quad
 E\|\Phi_R^L-\Phi_R\|_{-6}
       \le C d_R\le C N_R R^{-1/2}.
 \quad}
 \tag{ND7}
\]
If \(0<d_R\le1/2\), for each fixed \(p\ge1\) it also gives
\[
 \boxed{\quad
 \bigl(E\|\Phi_R^L-\Phi_R\|_{-6}^p\bigr)^{1/p}
 \le C_p d_R^{1/p}
          [\log(e/d_R)]^{(p-1)/(2p)} .
 \quad}
 \tag{ND8}
\]
Thus (ND8) bounds the corresponding Wasserstein distance.
For fixed Schwartz probes \(f_1,\ldots,f_m\),
\[
 \left|E\prod_{j=1}^m\Phi_R^L(f_j)
               -E\prod_{j=1}^m\Phi_R(f_j)\right|
 \le C_{\mathbf f,m}d_R
                [\log(e/d_R)]^{(m-1)/2}.
 \tag{ND9}
\]
For a compact set \(K\subset\mathbb C^m\), the same
coupling gives the complete finite-source comparison
\[
 \sup_{\mathbf z\in K}
 \left|E e^{\sum_jz_j\Phi_R^L(f_j)}
                  -E e^{\sum_jz_j\Phi_R(f_j)}\right|
 \le C_{K,\mathbf f}d_R
                \exp\{C_{K,\mathbf f}\sqrt{\log(e/d_R)}\}.
 \tag{ND10}
\]
These are uniform over all likelihoods and site locations
with the given \(N_R\). If \(d_R=0\), use the identical
coupling and every difference is zero.

### 3.1 The monotone coupling

For a finite set \(A\), write \(\mu_A^\pm\) for the laws
with all its spins pinned to \(\pm1\). In finite volume,
a monotone heat-bath grand coupling couples every law
\(\mu(\,\cdot\mid\sigma_A=\eta)\) between these two
extreme conditional laws. Both \(\mu\) and \(L\mu\)
are mixtures over those finite patterns, so this gives
one coupling
\[
                  \sigma^-\le\sigma,\sigma^L\le\sigma^+
\]
coordinate by coordinate. No monotonicity of \(L\) is
required. Take a free-volume exhaustion with the fixed
finite set \(A\) retained; compactness preserves the
joint inequalities and the required marginal laws.
This is done for each \(R\), not uniformly in an
unexhausted growing pin set.

Let \(m_A(x)=E_{\mu_A^+}\sigma_x\). Sequential positive
pinning obeys the exact identity
\[
 m_{B\cup\{i\}}(x)-m_B(x)
     =\frac{\operatorname{Cov}_{\mu_B^+}(\sigma_x,\sigma_i)}
                    {1+m_B(i)}
     \le G(x-i),\qquad i\notin B .
 \tag{ND11}
\]
The numerator is nonnegative by FKG and bounded by
the zero-field covariance by GHS. Hard pins are the
limit of nonnegative fields. This also covers \(x=i\)
and pins already present in the evaluated observable.
Spin-flip symmetry and summation give
\[
 0\le m_A(x)\le\sum_{i\in A}G(x-i),\qquad
 E|\sigma_x^L-\sigma_x|
       \le E(\sigma_x^+-\sigma_x^-)
       =2m_A(x).
 \tag{ND12}
\]
Apply the triangle inequality in (ND5), the evaluation
bound following it, and then (ND3). The resulting cost
is \(CN_R\chi_R/\sqrt{V_R}\), proving (ND7).
It has no inverse probability of a rare conditioning
event.

### 3.2 Moment and complete-source costs

For a nonnegative profile \(f\), put
\(Y=M_R(f)/\sqrt{V_R}\).
Under all-plus pins, GHS along an additional field
\(t f(x/R)/\sqrt{V_R}\) and (ND4) give, for \(t\ge0\),
\[
 \begin{split}
 E_+e^{t(Y-E_+Y)}&\le e^{C p_4(f)^2t^2/2},\\
 E_+e^{-tY}&\le E_\mu e^{-tY}
                        \le e^{C p_4(f)^2t^2/2},\\
 0\le E_+Y&\le C p_4(f)d_R .
 \end{split}
 \tag{ND13}
\]
The second line uses stochastic domination and the
zero-field Ising Wick bound. The last line follows
from (ND11). Positive sources may first be truncated;
the paid variance and moment bounds allow removal
of that truncation.
Consequently
\[
                    \|Y\|_{L^p(\mu_{A_R}^+)}
              \le C p_4(f)(\sqrt p+d_R),\qquad p\ge1 .
 \tag{ND14}
\]
The all-minus law follows by spin flip.

Do not apply GHS in a signed Hermite direction.
For a signed \(f\), the same grand coupling instead
gives
\[
 |\Phi_R^L(f)|
   \le|\Phi_R(f)|+\Phi_R^+(|f|)-\Phi_R^-(|f|).
\]
Apply (ND14) to \(|f|\), and the original Wick bound
to \(f\). The sampled absolute profile is enough;
smoothness of \(|f|\) is not needed for these estimates.
For \(p\ge2\), Minkowski applied to the squared
Hermite series and the bounds after (ND5) gives
\[
 \bigl\|\|\Phi_R^L\|_{-6}\bigr\|_p+
 \bigl\|\|\Phi_R\|_{-6}\bigr\|_p
                    \le C(\sqrt p+d_R).
 \tag{ND15}
\]
Smaller \(p\) follows from \(p=2\). When \(d_R\le1\),
the two field norms and their sum have uniform
sub-Gaussian tails.

Let \(Z=\|\Phi_R^L-\Phi_R\|_{-6}\). On \(Z\le B\),
\(Z^p\le B^{p-1}Z\); the complementary tail is
bounded using (ND15). Choose
\(B=C_p\sqrt{\log(e/d_R)}\), retaining (ND7)
for the first moment. This proves (ND8).
For (ND9), telescope the product under this same
coupling. Its absolute difference is at most
\(C_{\mathbf f,m}Z U^{m-1}\), where
\(U=\|\Phi_R^L\|_{-6}+\|\Phi_R\|_{-6}\).
Split at the corresponding \(U\)-cutoff and use
its sub-Gaussian tail.
For (ND10), the exponential difference is at most
\(C_{K,\mathbf f}Z e^{C_{K,\mathbf f}U}\).
The same cutoff, with a sufficiently large constant,
pays its tail and proves the displayed bound.
No Taylor series with untracked moment-order constants
is used.

In particular \(d_R\to0\) preserves all actual
subsequential field laws and Schwartz moments, with
the original normalization. The sufficient condition
\(N_R=o(\sqrt R)\) uses only the infrared upper bound.
A local block of radius \(o(R^{1/6})\) is one example.
This does not prove existence or uniqueness of any
original magnetic scaling limit.

## 4. A quadratic local-response bound

For a fixed finite \(A\), a bounded function \(F(\sigma_A)\),
and nonnegative coefficients \(a=(a_x)\), define
\[
 X_a=\sum_xa_x\sigma_x,\quad
 C_A(a)=\sum_{i\in A}\mu(X_a\sigma_i),\quad
 K_A(F)=2^{|A|}\mu(\sigma_A=+)\|F\|_\infty .
 \tag{ND16}
\]
For any summable real coefficient sequences \(a,b\),
\[
 \boxed{\quad
 |\operatorname{Cov}_\mu(F,X_aX_b)|
          \le K_A(F)C_A(|a|)C_A(|b|).
 \quad}
 \tag{ND17}
\]
This bound improves on the linear coupling cost when
the observable is a second moment.

To prove it, write the finite Walsh expansion
\[
 F=\sum_{B\subset A}\widehat F_B\sigma_B,\qquad
                  |\widehat F_B|\le\|F\|_\infty .
\]
GKS makes every
\(\operatorname{Cov}_\mu(\sigma_B,\sigma_x\sigma_y)\)
nonnegative. Thus absolute coefficients bound the
left side of (ND17) by
\[
 \begin{split}
 &\|F\|_\infty
       \sum_{B\subset A}
          \operatorname{Cov}_\mu(\sigma_B,X_{|a|}X_{|b|})\\
 &\quad=K_A(F)
       [E_{\mu_A^+}X_{|a|}X_{|b|}
                          -\mu X_{|a|}X_{|b|}].
 \end{split}
\]
The equality uses
\(\sum_{B\subset A}\sigma_B=\prod_{i\in A}(1+\sigma_i)\).
For two nonnegative sources, GKS and GHS give
\[
 0\le E_{\mu_A^+}X_aX_b-\mu X_aX_b
       \le (E_{\mu_A^+}X_a)(E_{\mu_A^+}X_b)
       \le C_A(a)C_A(b).
 \tag{ND18}
\]
Here GHS bounds the pinned connected covariance above
by the original one, while (ND11) pays the means.
This proves (ND17). Repeated source sites, including
sites in \(A\), cause no exception.
The same Walsh sum and GKS first inequality give
\[
                       |\mu(FX_a)|
                            \le K_A(F)C_A(|a|).
 \tag{ND19}
\]

For a normalized local likelihood \(L\ge0\), write
\(\mu^L=L\mu\). Since the original means vanish,
(ND17)--(ND19) imply
\[
 \boxed{\quad
 |\operatorname{Cov}_{\mu^L}(X_a,X_b)-\mu X_aX_b|
 \le [K_A(L)+K_A(L)^2]C_A(|a|)C_A(|b|).
 \quad}
 \tag{ND20}
\]
The coefficient here can grow exponentially in
\(|A|\). It is used for fixed supports, separately
from the strength-uniform growing-support theorem.

## 5. Fixed local normalizers have absolutely summable drift

Fix \(A\) and \(L\) in this section, and set
\[
                         V_R^L=\operatorname{Var}_{\mu^L}M_R(g).
\]
The uniform row bound and (ND20) give
\[
 \boxed{\quad
 |V_R^L/V_R-1|\le C_{A,L}\chi_R/R^3
                         \le C_{A,L}/R .
 \quad}
 \tag{ND21}
\]
The corresponding mean satisfies
\[
              |E_{\mu^L}M_R(g)|/\sqrt{V_R}
                           \le C_{A,L}\sqrt{\chi_R/R^3}.
 \tag{ND22}
\]
In fact, for a fixed number of spins these constants
can be made uniform over all normalized nonnegative
likelihoods and all choices of their locations.
Finite energy gives
\(\mu(\sigma_A=\eta)\ge\epsilon_\beta^{|A|}\), where
\(\epsilon_\beta=(1+e^{12\beta_c})^{-1}\).
Normalization then implies
\(\|L\|_\infty\le\epsilon_\beta^{-|A|}\).
This observation does not make the exponential
cardinality cost useful for arbitrary growing sets.

Let \(t=\log R\), \(D=R\partial_R\), and
\(\mathcal D f(u)=-u\cdot\nabla f(u)\).
Absolute convergence gives
\[
 D^jM_R(f)=M_R(\mathcal D^j f),\qquad
              |D^jV_R|\le C_j V_R .
 \tag{ND23}
\]
For the second inequality, use (ND4) with the
Schwartz profiles \(\mathcal D^i g\), then
Cauchy--Schwarz in each differentiated covariance.
It avoids differentiating the discrete susceptibility.
Every fixed profile has a finite \(p_4\) seminorm.

Apply (ND20) to each pair of differentiated profiles.
Leibniz's rule gives
\[
 |D^j(V_R^L-V_R)|\le C_{A,L,j}\chi_R^2 .
\]
Divide by \(V_R\) and use (ND23) inductively in the
quotient derivatives. For every fixed \(j\ge0\),
\[
 \boxed{\quad
 \left|D^j(V_R^L/V_R-1)\right|
  +\left|D^j\log(V_R^L/V_R)\right|
                   \le C_{A,L,j}/R
 \quad}
 \tag{ND24}
\]
for all sufficiently large \(R\).
The logarithm is legitimate because (ND21) puts the
ratio uniformly away from zero. The derivative claim
uses that \(L\) itself is independent of \(R\).

For the inverse variance normalizers
\(b_R=V_R^{-1/2}\), \(b_R^L=(V_R^L)^{-1/2}\), this proves
\[
 \boxed{\quad
 \int_{R_0}^{\infty}
       |D\log b_R^L-D\log b_R|\,\frac{dR}{R}
             \le C_{A,L}/R_0,\qquad
          b_R^L/b_R=1+O_{A,L}(R^{-1}).
 \quad}
 \tag{ND25}
\]
Thus regular variation of either normalizer is
equivalent to that of the other, with the same index.
For any candidate \(q\) and \(0<\lambda<\infty\),
\[
                 R^q b_R\longrightarrow\lambda
            \quad\Longleftrightarrow\quad
                 R^q b_R^L\longrightarrow\lambda .
 \tag{ND26}
\]
There is no new undetermined local-defect amplitude.
This does not establish either limit.

### 5.1 The Gaussian correlation criterion

Let \(c_R=\operatorname{Corr}_\mu(M_R(g),M_{2R}(g))\)
and let \(c_R^L\) be the centered correlation under
\(\mu^L\). Applying (ND20) also to the two different
source radii gives
\[
                  |D^j(c_R^L-c_R)|\le C_{A,L,j}/R
                            \quad(j\text{ fixed}).
 \tag{ND27}
\]
The denominator envelopes follow as in (ND23).
Moreover \(c_R\) is bounded below by a positive
constant: \(g(x/(2R))\ge g(x/R)\) implies its covariance
is at least \(V_R\), and (ND2) bounds \(V_{2R}/V_R\).
Hence \(c_R^L\) is also bounded below for large \(R\).
In particular
\[
       |\log c_R^L-\log c_R|\le C_{A,L}/R,\qquad
       \int_{R_0}^\infty
          |\log c_R^L-\log c_R|\,\frac{dR}{R}<\infty .
 \tag{ND28}
\]
This pays the added logarithmic-correlation error
when using the signed integral or finite weighted
correlation series in GC/FG. Those original
translation-invariant identities still apply to
\(\mu\); the modified correlations approximate their
observables with the error in (ND28). No radial-mass
identity is asserted directly for the generally
nonstationary law \(\mu^L\).

More explicitly, on FG2's grid
\(t_k=\sqrt{k}\), \(d_k=t_{k+1}-t_k\),
\(s_k=(t_k+t_{k+1})/2\), \(R_k=e^{s_k}\),
midpoint convexity gives
\[
 \sum_{k\ge K}d_k
       \left|\log\frac{c_{R_k}^L}{c_{R_k}}\right|
       \le C_{A,L}\sum_{k\ge K}d_ke^{-s_k}
       \le C_{A,L}e^{-\sqrt K}.
\]
Thus the signed convergence criterion is unchanged.
The numerical value of its integral or series is
shifted by a finite constant; that shift must be
included in GC31's numerical amplitude reconstruction.
Existing original free/wired finite certificates do
not automatically certify newly computed defect
observables. They can still be used with the explicit
replacement error just proved.

## 6. Changing a bounded local prior: the speed that must be paid

Keep a fixed finite support \(A\), but let \(L_t\) be a
differentiable path of nonnegative normalized likelihoods,
with \(\mu L_t=1\) and \(\sup_t\|L_t\|_\infty\le K\).
Put \(R=e^t\). The preceding source-derivative argument
and (ND17)--(ND19), now applied also to \(\dot L_t\),
give
\[
 \boxed{\quad
 \left|\frac d{dt}
          \log\frac{V_{e^t}^{L_t}}{V_{e^t}}\right|
             \le C_{A,K}e^{-t}(1+\|\dot L_t\|_\infty).
 \quad}
 \tag{ND29}
\]
Indeed the extra fixed-source variance derivative is
\[
 \mu[\dot L_tM_R(g)^2]
      -2\,\mu[L_tM_R(g)]\,\mu[\dot L_tM_R(g)] .
\]
Its first term is a covariance because \(\mu\dot L_t=0\);
(ND17) bounds it by \(C_A\|\dot L_t\|_\infty\chi_R^2\).
Equation (ND19) bounds the product by the same scale
with a constant depending on \(K\).
After division by \(V_R\), (ND2) gives (ND29).

A sufficient condition for absolute drift integrability is
\[
                  \int_{t_0}^\infty
                         e^{-t}\|\dot L_t\|_\infty\,dt<\infty .
 \tag{ND30}
\]
For example, if \(L_t=e^{B_t}/\mu e^{B_t}\) with a
uniformly bounded oscillation of \(B_t\), then
\[
 \dot L_t=L_t(\dot B_t-\mu^{L_t}\dot B_t),\qquad
        \|\dot L_t\|_\infty
                    \le K\,\operatorname{osc}(\dot B_t).
 \tag{ND31}
\]
Condition (ND30) is sufficient, not asserted necessary.
Even for an arbitrary measurable bounded path \(L_t\),
(ND21) is uniform and still gives
\(V_{e^t}^{L_t}/V_{e^t}\to1\).
Fixed-amplitude invariance therefore does not require
absolute convergence of this derivative integral.
The next example separates these assertions.

## 7. A one-site oscillatory defect with infinite absolute drift

Fix \(0<a<1\), and choose the actual local densities
\[
                       L_R=1+a\sin(R^2)\sigma_0 .
 \tag{ND32}
\]
They are normalized by spin-flip symmetry and are
uniformly between \(1-a\) and \(1+a\). Set
\[
 C_R=\mu[M_R(g)\sigma_0],\qquad
 \theta_R=C_R^2/V_R .
\]
The positive Gaussian shell comparison used in (ND2)
gives \(C_R\asymp\chi_R\). Applying (ND3) to
\(\mathcal Dg\), and (ND23), also gives
\[
 \theta_R\asymp\chi_R/R^3,\qquad
 cR^{-5/3}\le\theta_R\le CR^{-1},\qquad
                         |D\theta_R|\le C\theta_R .
 \tag{ND33}
\]
In particular
\(\int_{R_0}^\infty|D\theta_R|\,dR/R<\infty\).
Also \(0\le\theta_R\le1\), by Cauchy--Schwarz.

The raw second moment is unchanged, since
\(\mu[M_R(g)^2\sigma_0]=0\). The mean is
\(a\sin(R^2)C_R\). Therefore the centered variance
ratio is exactly
\[
 \boxed{\quad
             \frac{V_R^{L_R}}{V_R}
                     =1-a^2\sin^2(R^2)\theta_R .
 \quad}
 \tag{ND34}
\]
It tends to one, with error \(O(R^{-1})\).
Writing \(v_R=a^2\sin^2(R^2)\), its logarithmic
derivative is
\[
 D\log(V_R^{L_R}/V_R)
       =-\frac{(Dv_R)\theta_R+v_RD\theta_R}
                            {1-v_R\theta_R},\qquad
                    Dv_R=2a^2R^2\sin(2R^2).
 \tag{ND35}
\]
The denominator lies in \([1-a^2,1]\).
The term containing \(D\theta_R\) has finite
absolute integral. In contrast, putting \(u=R^2\),
\[
 \begin{split}
 \int_{R_0}^\infty\theta_R|Dv_R|\,\frac{dR}{R}
   &=a^2\int_{R_0^2}^\infty
                  \theta_{\sqrt u}|\sin(2u)|\,du\\
   &\ge c_a\int_{R_0^2}^\infty
                   u^{-5/6}|\sin(2u)|\,du
     =\infty .
 \end{split}
 \tag{ND36}
\]
For the last step, on a fixed positive fraction of
every period \(|\sin(2u)|\ge1/2\); the resulting
power sum diverges. The reverse triangle inequality
in (ND35) now shows that the absolute drift integral
is infinite. Multiplication by \(-1/2\) gives the
same conclusion for the inverse normalizer.

Nevertheless the signed improper integral converges:
\[
 \int_{t_0}^{T}
       \frac d{dt}\log(V_{e^t}^{L_{e^t}}/V_{e^t})\,dt
      \longrightarrow
       -\log(V_{e^{t_0}}^{L_{e^{t_0}}}/V_{e^{t_0}}).
 \tag{ND37}
\]
This follows directly from (ND34).
The example is a rapidly varying family of bounded
local perturbations of the exact original state.
It refutes the proposed inference from boundedness
of a varying local prior to absolute normalization
drift. It does not refute the original unmodified
critical scaling-limit problem.

## 8. Consequences, provenance, and remaining obstruction

The new field comparison has a cardinality cost
instead of a density or conditioning-probability
cost. It extends fixed local invisibility to
arbitrary likelihoods on sparse growing sets,
with quantitative whole-field Wasserstein,
moment and complete finite-source estimates.
The fixed-defect quadratic response then pays an
absolutely summable normalization error directly.

The inputs are:

* [Susceptibility history and records](susceptibility-history-records.md),
  SH7--SH10, and
  [radial mass normalization](radial-mass-normalization.md),
  RM6 and RM33: the actual sliding infrared,
  all-radius susceptibility and Gaussian convolution
  bounds used in (ND2).
* [Ordinary pin asymptotics](ordinary-pin-asymptotics.md),
  OA7--OA8, for the already used positive-field
  FKG/GHS and exact hard-pin framework.
  The present (ND11) is its first-moment specialization.
* [Gaussian correlation rigidity](gaussian-correlation-rigidity.md)
  and [finite Gaussian correlation certificates](finite-gaussian-correlation-certificates.md):
  the original logarithmic correlation drift criteria.
  The new result supplies a summable replacement
  error, not their missing intrinsic convergence.
* Session 8's [local-defect field decoupling][LD],
  blob 290b5e96d0737c367109ff853c1a156fcd13ba54,
  supplies the preceding fixed-local comparison and
  distribution-norm framework at its stated Ising
  and fixed-quartic scopes. Its current-decoupling
  proof is not a dependency of the direct monotone
  Ising coupling and Walsh argument here.
* The classical sign conditions for GKS, FKG and GHS
  are those of J. L. Lebowitz,
  [GHS and other inequalities](https://doi.org/10.1007/BF01646608),
  Communications in Mathematical Physics 35 (1974),
  87--92. GHS is used only with nonnegative fields
  and nonnegative source directions; signed probes
  are treated by absolute coefficients or the
  explicit coupling.

The new Walsh quadratic bound, monotone sparse-support
payment, derivative transfer and oscillatory example
are derived above. Focused author collaboration checked
the two new local steps and their denominator/norm
requirements. Unchanged spatial and correlation
inequalities were adopted at their stated scopes;
no broad independent audit or numerical experiment
was performed.

The remaining normalization obstacle is intrinsic to
the unperturbed critical model: convergence of the
actual correlation series, a fixed magnetic amplitude,
and a non-Gaussian full-sequence conformal field are
still open. The sparse theorem does not control an
order-one coherent boundary, and the fixed local
calculation does not remove an extensive critical
interaction response.

[LD]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/local-defect-field-decoupling.md

## Thirteenth-batch continuation

[Sparse bond normalization](sparse-bond-normalization.md) improves
the support cost within ferromagnetic pair interactions. A weighted
two-leg budget gives whole-field \(W_2\) error \(C\sqrt{\varepsilon_R}\)
and finite entire-source/moment error \(C\varepsilon_R\).
For arbitrary weakening of \(N_R\) bonds,
\(\varepsilon_R\le CN_R\chi_R/R^3\le CN_R/R\), so \(N_R=o(R)\)
is sufficient. Fixed infinite weighted defect sets with growth
exponent \(d<1\) have the same Gaussian amplitude and absolutely
summable drift. Enhancements need the explicit original-Green
condition in SB3. This is a pair-model theorem and does not extend
the arbitrary-likelihood statement above to the same larger size.
The original varying-prior speed requirement remains in force.
