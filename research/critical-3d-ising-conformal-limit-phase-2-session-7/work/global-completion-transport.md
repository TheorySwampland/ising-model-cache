# Global own-critical completion transport with a prescribed field accuracy

**Fourteenth-batch continuation.** [SCH](static-completion-hardening.md) improves the all-order, all-state hardness branch by an exact static cost \(C|\Lambda_L|/g\) and a common per-site coupling, with the original Ising boundary modulus \(m_I^+(L-K-1)\) still explicit. Its stronger cutoff preserves the full-field and entire-source transport used here; its separate cheaper cutoff transfers field laws and all fixed moments without automatically transferring those entire-source or tilted-law bounds. No efficient actual-quartic hardening window is assigned to arbitrary completion states.

**Thirteenth-batch continuation.** [UCH](uniform-completion-hardening.md), UCH12–UCH29, gives a hardness-only cutoff valid for every alphabet order and every completion critical state, with an explicit local DLR budget involving the original critical Ising plus-boundary magnetization. Combined with GT, its joint approximation condition is \(N\ge N_n\) or \(g\ge G_n\); the hard branch permits bounded alphabets. The cutoff remains qualitative, and the actual-quartic \(a^2g\to\infty\) window retains its separate scope.

Date: 2026-10-29, America/Los_Angeles. Twelfth exploration batch.
Starting main: 40a552f42f1e9cab3f39244c310d57bcc18f3796.
The complete [ENTRY.md](../ENTRY.md) was reread.
Status: author derivation using the explicitly stated CH and ET
inputs; not independent review, formal certification or a novelty claim.

The compactified local theorem in
[completion-compactified-hardness.md](completion-compactified-hardness.md)
removes the compact positive-hardness restriction from ET's
own-critical field diagonal. This note performs that passage,
keeps arbitrary completion critical Gibbs states, and makes
the field-norm error explicit.

There is one qualitative alphabet cutoff that works for **every**
positive hardness at a given observation scale. The hardness can
tend to zero, tend to infinity, or vary without a limit. A chosen
source accuracy also pays a strong full-field coupling in a fixed
Hermite space, entire sources, and admissible reweighted field laws.

This is approximation of the actual critical model at the
**same** hardness. It does not compare different hardnesses at a
growing observation scale, prove a critical infrared limit, or
give an effective dependence of the alphabet on the accuracy.

## 1. Statement with the original physical normalization

Fix a nonnegative smooth compactly supported \(f_0\), with
\(f_0\ge1\) on \([-2,2]^3\). For the actual infinite critical
quartic free state at hardness \(g>0\), write
\[
 v_{g,a}=E_{\mu_g^{\rm c}}
       \left(\sum_x f_0(ax)\phi_x\right)^2,\qquad
 \Psi_{g,a}(f)=v_{g,a}^{-1/2}\sum_x f(ax)\phi_x .
 \tag{GT1}
\]
For any critical Gibbs state \(\nu\) of the order-\(N\) completion,
at its own infinite susceptibility threshold \(\beta_c^{[N]}(g)\),
define \(\Psi_{Q,a}\) with the **same** \(v_{g,a}\).
Neither translation invariance nor spin-flip symmetry of \(\nu\)
is required.

Use the normalized Hermite basis \(e_\gamma\) of \(L^2(\mathbb R^3)\)
and the convention
\[
 \|T\|_{-s}^2=\sum_{\gamma\in\mathbb N_0^3}
       (1+|\gamma|)^{-2s}|T(e_\gamma)|^2,\qquad
 \|Y\|_{\psi_2}=\inf\{r:Ee^{|Y|^2/r^2}\le2\}.
 \tag{GT2}
\]
The latter also applies to the norm of a Hilbert-valued random
variable. Put
\[
 P(f)=\sum_{z\in\mathbb Z^3}
       \sup_{x\in z+[0,1]^3}|f(x)|,\qquad
 S_4(f)=\sup_x(1+|x|)^4|f(x)|.
 \tag{GT3}
\]
Both are continuous seminorms on Schwartz space, and \(P\le CS_4\).

**Global completion theorem.** Let \(0<\eta_n\le1\) be any
sequence tending to zero. There is a nondecreasing sequence of
integers \(N_n\ge n\) such that the following holds. For every
real \(0<a\le1/2\), put \(n=\lceil a^{-1}\rceil\); choose any
\(g>0\), any \(N\ge N_n\), and any \(\nu\in\mathcal G_{g,N}^{\rm c}\).
There is one coupling of the complete configurations for which
\[
 \|\Psi_{Q,a}(f)-\Psi_{g,a}(f)\|_{\psi_2}
       \le C\eta_n S_4(f)
       \quad(f\in\mathcal S(\mathbb R^3;\mathbb C)),
 \tag{GT4}
\]
\[
 \boxed{\quad
   \bigl\|\|\Psi_{Q,a}-\Psi_{g,a}\|_{-5}\bigr\|_{\psi_2}
                       \le C\eta_n .
 \quad}
 \tag{GT5}
\]
In the same range,
\[
 \|\Psi_{Q,a}(f)\|_{\psi_2}+
 \|\Psi_{g,a}(f)\|_{\psi_2}\le CP(f),\qquad
 E e^{\|\Psi_{Q,a}\|_{-19/4}^2/A^2}
 +E e^{\|\Psi_{g,a}\|_{-19/4}^2/A^2}\le4 .
 \tag{GT6}
\]
Constants depend on the fixed conventions and \(f_0\), not on
\(g,N,a,\nu\). In particular both families are tight in \(H_{-5}\).
Their differences tend to zero there in every fixed \(L^p\) norm.

For every bounded subset \(\mathcal F\) of complex Schwartz space,
\[
 \sup_{f\in\mathcal F}
   |E_\nu e^{\Psi_{Q,a}(f)}
        -E_{\mu_g^{\rm c}}e^{\Psi_{g,a}(f)}|
                    \le C_{\mathcal F}\eta_n .
 \tag{GT7}
\]
All fixed derivatives on finite-dimensional source planes,
including all mixed Schwartz moments, have the same selected
accuracy on compact source sets. Section 5 gives actual magnetic
and admissible quadratic tilts.

The theorem includes arbitrary choices \(g=g(a)>0\) and
\(\nu=\nu_a\); no limiting behavior of \(g(a)\) is assumed.
It is a uniform statement at each mesh, not a requirement that
the choices form a measurable stochastic process in \(a\).
For the usual choice \(\eta_n=1/n\), the Hilbert error itself is
\(O(1/n)\), stronger than ET's previously recorded unspecified
vanishing Hilbert modulus. This is an accuracy selected by
\(N_n\), not a convergence rate as a function of \(N\).

## 2. The local hypotheses have genuinely uniform parameter ranges

Adopt CH's exact field units
\[
 \alpha(g)=\min(g^{1/4},1),\qquad z=\alpha(g)\phi,\qquad
 \lambda(g)=\beta_c(g)/\alpha(g)^2 .
 \tag{GT8}
\]
For \(g\downarrow0\), the normalized prior tends to \(e^{-z^4}\);
for \(g\to\infty\), it tends to the symmetric Ising prior.
Write \(\widehat\mu_g^{\rm c}\) for this actual critical family.

CH14--CH20 prove convergence of the completion thresholds in
relative error uniformly over \(g>0\). CH24 gives a joint quartic
exponential bound uniformly over normalized completion critical
states, at every order. CH29--CH33 then identify all local limits,
including both endpoints, without an invariance assumption on
the completion states. For every fixed finite \(\Lambda\),
\[
 \sup_{g>0,\ \widehat\nu\in\widehat{\mathcal G}_{g,N}^{\rm c}}
   \inf_\pi
      \bigl\|\|Z^Q-Z^g\|_{1,\Lambda}\bigr\|_{\psi_2;\pi}
                                      \longrightarrow0 .
 \tag{GT9}
\]
Local expectations of every fixed quadratic-exponential function
also converge uniformly. The actual normalized critical family
is locally continuous on the compactification \([0,\infty]\).

Define
\[
 \widehat V_{g,n}
   =E_{\widehat\mu_g^{\rm c}}
          \left(\sum_{x\in\Lambda_n}z_x\right)^2,\qquad
 \widehat v_{g,a}=\alpha(g)^2v_{g,a}.
 \tag{GT10}
\]
For each fixed \(n\), CH34--CH35 show that \(\widehat V_{g,n}\)
is continuous and strictly positive on \([0,\infty]\).
Its infimum is positive and its supremum is finite.
Moreover
\[
 \widehat v_{g,a}\ge\widehat V_{g,n}
                \quad(n=\lceil a^{-1}\rceil,\ n\ge2).
 \tag{GT11}
\]
This is GKS and the plateau of \(f_0\), since \(an\le2\).

Actual reference GKS/GHS holds throughout the normalized family,
including its pure-quartic and Ising endpoints. For every
\(u\in[-1,1]^{\Lambda_n}\), therefore,
\[
 E_{\widehat\mu_g^{\rm c}}
   \exp\left(t\frac{\sum_{\Lambda_n}u_xz_x}
                       {\sqrt{\widehat V_{g,n}}}\right)
        \le e^{t^2/2}.
 \tag{GT12}
\]
As in ET28, the zero-field moment expansion first replaces
signed coefficients by their absolute values; the positive
source variance is at most \(\widehat V_{g,n}\).
The estimate is not an assertion of GHS for a completion.

Fix \(\theta=1/8\). A scalar Gaussian integral in GT12 gives
\[
 \sup_{g,u}E_{\widehat\mu_g^{\rm c}}
    \exp\left[\theta
       \left(\frac{\sum_{\Lambda_n}u_xz_x}
                         {\sqrt{\widehat V_{g,n}}}\right)^2\right]
             \le(1-2\theta)^{-1/2}<2 .
 \tag{GT13}
\]
The strict gap below two and the uniform positive normalizers
are the two ingredients needed to select a completion envelope.

## 3. One alphabet selection pays all sources and the spatial tail

For each \(n\), let
\[
 L_n=\eta_n^{-1},\qquad
 K_n=\lceil4nL_n\rceil .
 \tag{GT14}
\]
Uniform local convergence and transport on the fixed finite
cube \(\Lambda_{K_n}\), followed by GT13 on \(\Lambda_n\),
give an eventual order cutoff with both properties:
\[
 \begin{gathered}
 \text{there is a coupling on }\Lambda_{K_n}\text{ with}\quad
 E\exp\left[
   \frac{\|Z^Q-Z^g\|_{1,\Lambda_{K_n}}^2}
        {\eta_n^2\widehat V_{g,n}}\right]\le2,\\
 \sup_{u\in[-1,1]^{\Lambda_n}}
 E_{\widehat\nu}\exp\left[\theta
      \left(\frac{\sum_{\Lambda_n}u_xz_x}
                        {\sqrt{\widehat V_{g,n}}}\right)^2\right]
                      \le2 .
 \end{gathered}
 \tag{GT15}
\]
Both statements hold for all \(g>0\), all \(N\) beyond the
cutoff, and every chosen completion critical state. For the
first choose a smaller transport target before an approximating
coupling, so no minimizer is presumed. For the second use the
compact coefficient cube and the strict gap in GT13.
Taking running maxima and increasing to at least \(n\) gives
the required nondecreasing \(N_n\).

Extend the finite-coordinate coupling to complete configurations
using the marginal regular conditional laws outside
\(\Lambda_{K_n}\). Their product configuration spaces are
standard Borel. The joint quartic bounds give almost surely
at most logarithmic-power coordinate growth and hence absolutely
convergent lattice sums against Schwartz functions.
This is one coupling for all tests.

A translated completion state is another state in the same Gibbs
class. Thus the second line of GT15 holds on all translates,
even if the selected state is not translation invariant.
Every physical unit cube fits inside a translate of \(\Lambda_n\).
GT11, weighted convexity, and Hölder over those cubes yield
\[
 E\exp\left[\theta
   \left(\frac{\Psi_{Q,a}(f)}{P(f)}\right)^2\right]\le2,\qquad
 E\exp\left[\theta
   \left(\frac{\Psi_{g,a}(f)}{P(f)}\right)^2\right]\le2
 \quad(f\text{ real}).
 \tag{GT16}
\]
Zero coefficients are omitted and the zero source is immediate.
Separate real and imaginary parts for complex tests.
This repeats only ET33--ET36's parameter-free Hölder operation;
all uniform model inputs have been established in CH and GT15.

Let \(\zeta=1\) on \([-1,1]^3\), supported in \([-2,2]^3\),
and \(0\le\zeta\le1\). The lattice support of
\(\zeta(\cdot/L_n)f\) lies in \(\Lambda_{K_n}\).
The first part of GT15 and GT11 give an error at most
\(\eta_n\|f\|_\infty\) in the exponential norm.
For the two tails, GT16 and the triangle inequality give
\[
 \|\Psi_{Q,a}(f)-\Psi_{g,a}(f)\|_{\psi_2}
 \le\eta_n\|f\|_\infty
       +C P((1-\zeta(\cdot/L_n))f)
 \le C\eta_n S_4(f).
 \tag{GT17}
\]
The final lattice-cube sum uses
\(\sum_{|z|\ge cL}(1+|z|)^{-4}\le C/L\) in dimension three.
For bounded \(L\) the same estimate follows by increasing the
constant. The exponential norm triangle inequality follows
from convexity and Hölder, exactly ET26, without independence.

All calculations were in the normalized \(z\) coordinates.
However
\[
 \frac{\sum f(ax)z_x}{\sqrt{\widehat v_{g,a}}}
        =\frac{\sum f(ax)\phi_x}{\sqrt{v_{g,a}}},
 \tag{GT18}
\]
so GT4 is precisely the original physical-field assertion.

## 4. A quantitative Hermite coupling

Here the spatial-tail estimate can be summed directly, avoiding
an unspecified dominated-convergence modulus for the field norm.

For the normalized Hermite functions,
\[
                         S_4(e_\gamma)\le C(1+|\gamma|)^3 .
 \tag{GT19}
\]
A short proof fixes the exponent used. In dimension three,
Fourier Cauchy--Schwarz gives
\(\|h\|_\infty\le C\|(1-\Delta)h\|_2\), because
\(\int(1+|\xi|^2)^{-2}d\xi<\infty\).
Apply this to \(h=x^\delta e_\gamma\), \(|\delta|\le4\).
Each multiplication or derivative is a sum of two Hermite
raising/lowering operations. At most six such operations
occur, and their coefficients are at most
\(C(1+|\gamma|)^3\). The finite sum of these monomial
bounds controls \((1+|x|)^4|e_\gamma(x)|\), proving GT19.
In particular \(P(e_\gamma)\le C(1+|\gamma|)^3\).

There are \(O((m+1)^2)\) multiindices with \(|\gamma|=m\).
Consequently
\[
 \sum_\gamma(1+|\gamma|)^{-10}S_4(e_\gamma)^2<\infty,\qquad
 \sum_\gamma(1+|\gamma|)^{-19/2}P(e_\gamma)^2<\infty .
 \tag{GT20}
\]
For any countable collection \(Y_j\) with
\(Ee^{Y_j^2/b_j^2}\le2\), and nonnegative weights \(a_j\),
weighted convexity and Hölder show
\[
 E\exp\left(\frac{\sum_j a_jY_j^2}
                       {\sum_j a_jb_j^2}\right)\le2
                 \quad\text{if }\sum_j a_jb_j^2<\infty .
 \tag{GT21}
\]
First use finite sums and then Fatou; zero terms are omitted.

Apply GT21 to GT17 and the first sum in GT20. This proves GT5.
Apply it to GT16 and the second sum to prove GT6.
The compact inclusion \(H_{-19/4}\hookrightarrow H_{-5}\)
pays tightness in \(H_{-5}\), which embeds continuously in
tempered distributions. Thus this single coupling controls the
complete distribution-valued fields, not only finite projections.
Its fixed \(L^p(H_{-5})\) error is at most \(C\sqrt p\,\eta_n\).

The same argument strengthens the old compact-hardness ET
construction itself: its cutoff radius is proportional to \(n\),
so the \(S_4\) tail bound gives \(C_f/n\); GT19--GT21 then
give \(O(1/n)\) in \(H_{-5}\). No new critical estimate is
used in that improvement.

## 5. Entire functions and actual reweighted field laws

For complex \(A,B\),
\[
             |e^A-e^B|
            \le |A-B|(e^{\operatorname{Re}A}+e^{\operatorname{Re}B}).
 \tag{GT22}
\]
GT16 bounds all linear exponential moments uniformly on bounded
Schwartz source sets. Apply Cauchy--Schwarz to GT22 in the common
coupling and use GT17. This proves GT7. Differentiation under the
integral is justified on slightly larger source polydiscs, and
Cauchy's formula gives every fixed source derivative at order
\(O(\eta_n)\). The functions are entire on finite-dimensional
complex source planes; no zero-free logarithm is asserted.

Fix real Schwartz tests \(f_1,\ldots,f_k\), set
\(Y=(\Psi(f_i))_{i=1}^k\), and write
\(P_2=\sum_iP(f_i)^2\). If \(P_2=0\) all the tilts below
are constant. Otherwise consider
\[
 U_{t,K}(Y)=t\cdot Y+\tfrac12Y^\mathsf T K Y,\qquad K=K^\mathsf T,
 \quad
 \frac12\max\{\lambda_{\max}(K),0\}<\frac{\theta}{P_2}.
 \tag{GT23}
\]
Take \(t,K\) in a compact parameter set with a uniform strict
margin in this inequality. Arbitrary fixed negative quadratic
forms are allowed. The same weighted Hölder calculation as
GT16 gives \(Ee^{\theta|Y|^2/P_2}\le2\).
The strict margin absorbs the linear term and supplies
\[
                          \sup E e^{rU_{t,K}(Y)}<\infty
                       \quad\text{for some }r>1 .
 \tag{GT24}
\]
Expectations of \(U\) have a uniform lower bound, by the
uniform first and second source moments. Jensen therefore
bounds both normalizing denominators \(Ee^U\) away from zero.
No symmetry of the completion state is needed for this bound.

Let \(X=\Psi_{Q,a}\), \(Z=\Psi_{g,a}\) in the common coupling
\(\pi\), and let
\[
 f(X)=e^{U(Y(X))}/E e^{U(Y(X))},\qquad
 h(Z)=e^{U(Y(Z))}/E e^{U(Y(Z))}.
\]
GT17 implies every finite \(L^q\) source difference is
\(O(\eta_n)\). Products with source coordinates retain that
order by Hölder, so \(U(Y(X))-U(Y(Z))=O_{L^q}(\eta_n)\)
for every fixed \(q\). Combining GT22, GT24 and the Gaussian
Hilbert envelopes yields, for every fixed \(p\ge1\),
\[
 \begin{split}
 &E_\pi |f(X)-h(Z)|
       \bigl[1+\|X\|_{-5}^p+\|Z\|_{-5}^p\bigr]\le C_p\eta_n,\\
 &E_\pi\bigl[\|X-Z\|_{-5}^p f(X)\bigr]\le C_p\eta_n^p .
 \end{split}
 \tag{GT25}
\]
To see that the first line retains its order, choose Hölder
exponents using \(r>1\) in GT24; every complementary finite
moment of the difference, the source coordinates, and the
Hilbert norms is already available. The denominator difference
is \(O(\eta_n)\) by the same estimate with unit weight.

These estimates imply more than convergence of formal tilted
moments. The measure \(\min(f(X),h(Z))\,d\pi\) is a common
subcoupling of the two actual tilted laws. Its remaining masses
are equal. Couple the remainders arbitrarily after normalizing
them. Their \(p\)-th norm moments are bounded by the first
line of GT25; the common part uses the second line. Hence
\[
 \boxed{\quad
 W_p^{H_{-5}}\bigl(\mathcal L(X)^{U},
                        \mathcal L(Z)^{U}\bigr)
       \le C_{p,U}\eta_n^{1/p},\qquad p\ge1 .
 \quad}
 \tag{GT26}
\]
In particular the \(W_1\), and therefore bounded-Lipschitz,
error is \(O(\eta_n)\). Here \(W_p\) is the usual Wasserstein
metric for the \(H_{-5}\) norm. The bound makes no optimal-rate
claim; its exponent comes from the explicitly coupled
remainder mass.

Tilted mixed Schwartz moments differ by \(O(\eta_n)\):
write their difference in the base coupling as a polynomial
difference times one density plus the second polynomial times
the density difference, and use the same Hölder argument.
The tilted families retain Gaussian Hilbert tails with a
smaller exponent, since GT24 and GT6 apply together.
They are therefore tight as full fields as well.
For \(K=0\) this includes every compact real magnetic-source
family, with all fixed complex source derivatives.
Unrestricted positive quadratic forms or quartic tilts are
not covered.

## 6. What the uniformity does and does not identify

For every moving \(g(a)>0\) and every completion order satisfying
\(N(a)\ge N_{\lceil1/a\rceil}\), the actual and completion fields
have the same possible full-field subsequential limits and the
same limiting mixed moments whenever those limits exist.
This remains true for the admissible source-tilted laws.
It is uniform over all choices of completion critical state.

The weak endpoint is genuinely part of the local input:
\(\beta_c(g)/\sqrt g\to\kappa_{\rm pure\ quartic}\), and completion
thresholds converge relatively throughout the family.
The hard endpoint locally permits even fixed quadrature order.
Neither local endpoint statement gives a field theorem at an
arbitrarily prescribed simultaneous mesh and hardness sequence
with bounded alphabet. GT15's observation-scale cutoff remains
in the field assertion.

The choice of \(N_n\) may be very large. Prescribing
\(\eta_n=1/n\), or any faster sequence, does not prove a rate in
\(N\); it only spends uniform local convergence at increasingly
large finite observation windows. The explicit logarithmic
finite-box alphabet in CK remains a different theorem.

Likewise, comparing the completion with the actual model at
\(g(a)\) does not compare that actual model with the original
Ising field at the same mesh. To make that second comparison,
one must still pay a hardening window such as HH's
\(a^2g(a)\to\infty\), or prove a stronger cross-model result.
The common anomalous exponent, fixed nonzero amplitude,
non-Gaussian full limit and complete conformal covariance
remain unresolved.

## 7. Provenance

- [CH](completion-compactified-hardness.md), CH1--CH35, supplies
  the global normalized prior estimates, relative thresholds,
  all-state endpoint DLR passage, compactified local convergence
  and positive finite-source normalizers. Its primary critical
  uniqueness and covariance inputs retain their stated scopes.
- [ET](completion-entire-transport.md), ET23--ET57, supplies the
  local exponential transport mechanism, translated-state source
  envelopes, complete-configuration coupling, entire-source
  passage and the admissible quadratic-tilt margin. The present
  argument replaces its compact parameter interval by CH's
  compactified family, states an arbitrary selected accuracy,
  and pays the explicit Hermite-space and tilted Wasserstein costs.
- GT19--GT21 give the new direct Hermite summation; no numerical
  test or unproved critical exponent enters it.
- [BP](bond-parameter-comparison.md) and
  [CS](completion-subcritical-stability.md) remain the
  underlying threshold comparisons. Their unchanged proofs
  are not independently audited here.

The task's original fixed-model conformal-limit target has not
been proved or refuted by these approximation results.

