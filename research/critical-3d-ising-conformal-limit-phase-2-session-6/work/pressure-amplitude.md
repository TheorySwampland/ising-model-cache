# Fixed pressure amplitude: a susceptibility criterion and a Lee–Yang/GHS obstruction

Date: 2026-10-28, America/Los_Angeles. Forward exploration for direction 6.
The target is the critical, zero-field, nearest-neighbor, unit-coupling Ising
model specified in [the problem](../input/problem.md). This note proves an
exact criterion for that model's magnetic pressure and constructs a separate
pressure example showing that a substantial collection of scalar magnetic
properties cannot establish the criterion. It does **not** establish the
criterion for the target model, and the example is **not** a counterexample to
the target model or to its conjectured scaling limit.

## 1. Status and contribution

The existing [pressure-scaling note](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-scaling.md),
Section 4, identifies the logarithmic primitive of the pressure elasticity
as the fixed-amplitude obstruction. The contribution here is twofold:

1. Rewrite fixed amplitude as an exact condition on the *positive-field
   susceptibility-to-magnetization ratio*. This gives a spatially interpretable
   input for other units, with no assumed power-pressure asymptotic in the
   sufficient direction.
2. Give an explicit normalized mixture of locked ferromagnetic clusters whose
   pressure has convexity, GHS concavity, vanishing spontaneous magnetization,
   divergent zero-field susceptibility, saturated magnetization, finite-volume
   Lee–Yang approximants, and a positive Stieltjes representation in squared
   field. Its pressure exponent and susceptibility exponent both converge,
   and it satisfies two-sided power bounds, while its pure-power amplitude is
   bounded away from zero and infinity and does not converge.

Consequently, positivity of the Lee–Yang zero measure, all the associated
derivative signs, and the usual scalar GHS bounds still leave a real amplitude
selection problem. A proof for the original model must use additional
information about that model. No field nondegeneracy, V3, high-order uniqueness,
or conformal statement is supplied here.

## 2. An exact criterion using susceptibility

For the actual critical pressure increment write

\[
 P(0)=0,\qquad M(h)=P'(h)>0,\qquad \chi(h)=M'(h),\qquad h>0.
 \tag{PA1}
\]

Positive-field differentiability and convexity are the same inputs used in
the existing pressure notes. Fix a candidate exponent \(p>1\), and set

\[
 K_p(h)=\frac{h\chi(h)}{M(h)}-(p-1).
 \tag{PA2}
\]

### Proposition 2.1: necessary and sufficient primitive

Assume \(P\) is differentiable and convex on \((0,h_0]\), \(M>0\) is
continuously differentiable there, and \(P(h)=\int_0^h M(s)\,ds\).
Positive-field analyticity supplies this regularity for the actual model.
Local absolute continuity of \(M\), with derivatives and integrals
interpreted almost everywhere, would also suffice. The following are
equivalent:

\[
\begin{split}
 &\text{(i)}\quad P(h)/h^p\longrightarrow A\in(0,\infty),\\
 &\text{(ii)}\quad M(h)/h^{p-1}\longrightarrow B\in(0,\infty),\\
 &\text{(iii)}\quad
  \int_0^{h_0}K_p(h)\,\frac{dh}{h}
  \text{ exists as a finite improper signed integral}.
\end{split}
\tag{PA3}
\]

When these conditions hold,

\[
 B=pA,\qquad
 B=\frac{M(h_0)}{h_0^{p-1}}
       \exp\!\left[-\int_0^{h_0}K_p(h)\frac{dh}{h}\right].
 \tag{PA4}
\]

**Proof.** Direct differentiation gives the exact identity

\[
 \frac{d}{d\log h}\log\frac{M(h)}{h^{p-1}}=K_p(h).
 \tag{PA5}
\]

Integrating from \(h\) to \(h_0\) proves (ii) if and only if (iii), including
the value of \(B\). If (ii) holds, integrating \(M\) from zero gives
\(P(h)\sim Bh^p/p\). For the converse use convexity. For every fixed
\(\lambda>1\),

\[
 \frac{P(h)-P(h/\lambda)}{h(1-1/\lambda)}
 \le M(h)\le
 \frac{P(\lambda h)-P(h)}{h(\lambda-1)}.
 \tag{PA6}
\]

Under (i), division by \(h^{p-1}\), followed by \(h\downarrow0\), bounds
the lower and upper limits by
\(A(1-\lambda^{-p})/(1-\lambda^{-1})\) and
\(A(\lambda^p-1)/(\lambda-1)\). Letting \(\lambda\downarrow1\) proves
\(M(h)/h^{p-1}\to pA\). This proves all equivalences. \(\square\)

For \(b(a)=P^{-1}(a^3)\), Proposition 2.1 gives

\[
 \frac{b(a)}{a^{3/p}}\longrightarrow A^{-1/p}=(p/B)^{1/p}.
 \tag{PA7}
\]

Indeed put \(h=b(a)\): the left side is
\([P(h)/h^p]^{-1/p}\). This argument is exact and does not require a
separate inversion theorem for regular variation.

### A usable sufficient estimate

A concrete stronger input is

\[
 \int_0^{h_0}
 \left|\frac{h\chi(h)}{M(h)}-(p-1)\right|\frac{dh}{h}<\infty.
 \tag{PA8}
\]

It supplies the quantitative error bound

\[
 \left|\log\frac{M(h)}{B h^{p-1}}\right|
 \le \int_0^h|K_p(s)|\frac{ds}{s}.
 \tag{PA9}
\]

For example, a bound \(|K_p(h)|\le C h^\omega\), \(\omega>0\), proves
\(M(h)=B h^{p-1}\exp(O(h^\omega))\), and integration gives
\(P(h)=Bh^p/p\,[1+O(h^\omega)]\). A bound tending to zero without a
summable logarithmic integral does not suffice.

In the usual homogeneous positive-field state, the quantity being estimated
is

\[
 K_p(h)=\frac{h}{\langle\sigma_0\rangle_h}
   \sum_{x\in\mathbb Z^3}
   \bigl(\langle\sigma_0\sigma_x\rangle_h
          -\langle\sigma_0\rangle_h^2\bigr)-(p-1),
 \tag{PA10}
\]

whenever the standard positive-field susceptibility identity is used. Thus
the missing estimate can be posed directly as a cancellation between
magnetization and integrated truncated two-point response. It cannot be
replaced by an estimate for a differently normalized zero-field tangent.

### Why the elementary differential inequalities do not close it

Let \(r(h)=h\chi(h)/M(h)\) and \(E(h)=hM(h)/P(h)\). GHS and convexity
give \(0\le r\le1\) and \(1\le E\le2\), as in the existing pressure
notes. Direct differentiation yields

\[
 \frac{dr}{d\log h}
   =r(1-r)+\frac{h^2 M''(h)}{M(h)},\qquad
 \frac{dE}{d\log h}=E(1+r-E).
 \tag{PA11}
\]

GHS supplies \(M''\le0\), hence only \(dr/d\log h\le r(1-r)\).
Neither expression fixes the sign or the logarithmic integral of
\(r-(p-1)\). The example below shows that this is not merely a weakness
of this rearrangement.

## 3. A bounded oscillating amplitude with exact scalar magnetic structure

Fix \(1<p<2\), and for integers \(n\ge1\) define

\[
 \ell(n)=2+\sin\!\bigl(\log\log(n+e)\bigr),\qquad
 Z_p=\sum_{n=1}^{\infty}n^{-p}\ell(n),\qquad
 w_n=Z_p^{-1}n^{-p-1}\ell(n).
 \tag{PA12}
\]

Thus \(1\le\ell\le3\), \(0<Z_p<\infty\), and
\(\sum_n n w_n=1\). Put

\[
 \mathcal P(h)=\sum_{n=1}^{\infty}w_n\log\cosh(nh).
 \tag{PA13}
\]

The calligraphic symbol distinguishes this constructed pressure from the
actual nearest-neighbor pressure \(P\).

### Theorem 3.1

The function \(\mathcal P\) has all the following properties:

* It is even, continuous, convex, and real analytic away from zero, with
  \(\mathcal P(0)=0\), \(0<\mathcal P(h)\le h\) for \(h>0\).
* Its magnetization \(\mathcal M=\mathcal P'\) satisfies
  \(\mathcal M(0+)=0\), \(\mathcal M'>0\), \(\mathcal M''<0\) on
  \((0,\infty)\), \(0<\mathcal M(h)<1\), and
  \(\mathcal M(h)\to1\) as \(h\to\infty\).
* Its zero-field susceptibility is infinite.
* It is the thermodynamic pressure limit of systems of independent locked
  ferromagnetic spin clusters. Every finite approximant has all its
  partition-function zeros on the imaginary field axis.
* With \(H(s)=\mathcal P(\sqrt s)\), \(H'\) has a positive Stieltjes
  representation. In particular every derivative sign
  \((-1)^k H^{(k+1)}(s)>0\), \(k\ge0\), holds for \(s>0\).
* It is regularly varying at zero with exponent \(p\), with
  \(c h^p\le\mathcal P(h)\le C h^p\) for all sufficiently small \(h\).
  Both response exponents converge:
  \(h\mathcal M(h)/\mathcal P(h)\to p\) and
  \(h\mathcal M'(h)/\mathcal M(h)\to p-1\).
* Nevertheless \(\mathcal P(h)/h^p\) has no limit, and neither does
  \(\mathcal P^{-1}(a^3)/a^{3/p}\). Both ratios remain bounded above and
  below by strictly positive constants near zero.

The exponent can be chosen in \((6/5,4/3)\). For such a choice, the
constructed pressure additionally satisfies a lower bound
\(\mathcal P(h)\ge c h^{4/3}\) near zero and has
\(3-3/p\in(1/2,3/4)\). Thus the obstruction is not removed by simply
adding that scalar lower bound or the admissible exponent range.

### 3.1 Convexity, GHS, bounded spins, and susceptibility

The inequality \(\log\cosh(nh)\le n|h|\), together with
\(\sum n w_n=1\), proves absolute convergence, continuity, and the
linear upper bound. For \(h>0\), differentiation gives

\[
\begin{split}
 \mathcal M(h)&=\sum_n n w_n\tanh(nh),\\
 \mathcal M'(h)&=\sum_n n^2w_n\operatorname{sech}^2(nh)>0,\\
 \mathcal M''(h)&=-2\sum_n n^3w_n
        \operatorname{sech}^2(nh)\tanh(nh)<0.
\end{split}
\tag{PA14}
\]

The differentiated sums converge locally uniformly for positive \(h\),
because the hyperbolic secant gives an exponential tail. The original sum
is locally holomorphic in each open half-plane after choosing the
zero-free logarithm, which also gives the stated real analyticity.
Dominated convergence using \(\sum n w_n=1\) proves the limits of
\(\mathcal M\) at zero and infinity. Monotone convergence in the
susceptibility sum gives

\[
 \mathcal M'(0+)=\sum_n n^2 w_n=\infty,
 \tag{PA15}
\]

because \(p<2\) and \(\ell\ge1\). Concavity of \(\mathcal M\) and
\(\mathcal M(0+)=0\) in particular imply the full elementary pressure
bounds
\(s\le\mathcal P(sh)/\mathcal P(h)\le s^2\) for \(s\ge1\).

### 3.2 Explicit finite-volume ferromagnetic approximants

A locked cluster of \(n\) spins takes only the two configurations with
all spins equal. At zero field these have equal probabilities, and its
normalized partition function at homogeneous field \(h\) is
\(\cosh(nh)\). This is a ferromagnetic infinite-coupling limit on a
finite connected cluster.

For fixed cutoff \(K\) and large \(N\), take
\(m_n=\lfloor Nw_n\rfloor\) independent clusters of size \(n\),
\(1\le n\le K\), and use single spins to fill the remaining sites so
that the total number of spins is exactly \(N\). As \(N\to\infty\),
the pressure per spin tends to

\[
 \mathcal P_K(h)=\sum_{n\le K}w_n\log\cosh(nh)
    +\left(1-\sum_{n\le K}nw_n\right)\log\cosh h.
 \tag{PA16}
\]

As \(K\to\infty\), this tends to \(\mathcal P(h)\), locally uniformly
on the real line. The tail error is at most
\(2|h|\sum_{n>K}nw_n\). A diagonal sequence of finite systems therefore
realizes (PA13). Every finite normalized partition function is a finite
product of integer powers of \(\cosh(nh)\); its zeros are explicitly

\[
 h=\frac{i\pi(k+1/2)}{n},\qquad k\in\mathbb Z.
 \tag{PA17}
\]

No abstract use of the Lee–Yang theorem is needed to verify this property
for these approximants. If finite couplings are desired for the
approximants, each fixed finite cluster system can first be approximated
by sufficiently strong finite ferromagnetic bonds; the additional limit
does not change its normalized partition function on compact real field
sets. This construction is neither homogeneous nearest-neighbor Ising on
\(\mathbb Z^3\) nor a claimed critical-temperature construction for that
model.

### 3.3 Positive logarithmic and Stieltjes representations

Let \(r_k=\pi(k+1/2)\), \(k\ge0\). The paired-zero product for cosh is

\[
 \cosh z=\prod_{k=0}^{\infty}(1+z^2/r_k^2).
 \tag{PA18}
\]

Its convergence follows from \(\sum r_k^{-2}<\infty\); it is also the
usual elementary cosh product. Define the positive measure

\[
 \nu=\sum_{n\ge1}w_n\sum_{k\ge0}\delta_{(r_k/n)^2}.
 \tag{PA19}
\]

For \(s>0\), nonnegative summation and (PA18) give

\[
 H(s)=\int_0^\infty\log(1+s/t)\,\nu(dt),\qquad
 H'(s)=\int_0^\infty\frac{\nu(dt)}{s+t}
      =\frac{\mathcal M(\sqrt s)}{2\sqrt s}.
 \tag{PA20}
\]

The last quantity is finite. In particular
\(\int(1+t)^{-1}\nu(dt)<\infty\), so the derivative formulae can be
iterated on every compact positive \(s\)-interval:

\[
 (-1)^kH^{(k+1)}(s)
   =k!\int_0^\infty(s+t)^{-k-1}\nu(dt)>0.
 \tag{PA21}
\]

Thus the example obeys an entire positive-measure hierarchy, not only
the first convexity and concavity inequalities.

### 3.4 Small-field asymptotics, with proof

Extend \(\ell(x)=2+\sin(\log\log(x+e))\) to positive real \(x\).
For every fixed \(u>0\),
\(\ell(u/h)/\ell(1/h)\to1\) as \(h\downarrow0\), uniformly when
\(u\) ranges in a compact subset of \((0,\infty)\). Define

\[
 I_p=\int_0^\infty u^{-p-1}\log\cosh u\,du\in(0,\infty).
 \tag{PA22}
\]

Then

\[
\begin{split}
 \mathcal P(h)&\sim Z_p^{-1}I_p h^p\ell(1/h),\\
 \mathcal M(h)&\sim Z_p^{-1}pI_p h^{p-1}\ell(1/h),\\
 \mathcal M'(h)&\sim Z_p^{-1}p(p-1)I_p h^{p-2}\ell(1/h).
\end{split}
\tag{PA23}
\]

Here is a direct proof, rather than an invocation of a Tauberian theorem.
After division by \(Z_p^{-1}h^p\ell(1/h)\), the pressure sum is the
Riemann sum

\[
 h\sum_{n\ge1}(nh)^{-p-1}\log\cosh(nh)
                    \frac{\ell(n)}{\ell(1/h)}.
 \tag{PA24}
\]

On each fixed interval \(\varepsilon\le nh\le R\), the last ratio
converges uniformly to one, giving the corresponding truncated integral.
For the lower tail use \(\log\cosh u\le u^2/2\) and
\(1/3\le\ell(n)/\ell(1/h)\le3\): its contribution is at most
\(C\varepsilon^{2-p}\), uniformly for small \(h\). For the upper tail
use \(\log\cosh u\le u\), giving \(CR^{1-p}\). Let
\(\varepsilon\downarrow0\) and \(R\to\infty\).

The same proof applies to the magnetization kernel
\(u^{-p}\tanh u\) and susceptibility kernel
\(u^{1-p}\operatorname{sech}^2u\). At zero they are bounded by a
multiple of \(u^{1-p}\); at infinity the former is \(O(u^{-p})\),
and the latter decays exponentially. Integration by parts, with vanishing
endpoint terms, gives

\[
 \int_0^\infty u^{-p}\tanh u\,du=pI_p,\qquad
 \int_0^\infty u^{1-p}\operatorname{sech}^2u\,du=p(p-1)I_p.
 \tag{PA25}
\]

This proves (PA23), hence both convergent response exponents in the
theorem. The boundedness and slow variation of \(\ell\) give regular
variation and two-sided power comparison for \(\mathcal P\).

### 3.5 Nonconvergence of pressure and inverse amplitudes

Take

\[
 h_j^+=\exp[-\exp(2\pi j+\pi/2)],\qquad
 h_j^-=\exp[-\exp(2\pi j+3\pi/2)].
 \tag{PA26}
\]

Then \(\ell(1/h_j^+)\to3\), whereas \(\ell(1/h_j^-)\to1\).
Consequently (PA23) yields two distinct pressure-amplitude limits:

\[
 \frac{\mathcal P(h_j^+)}{(h_j^+)^p}\to\frac{3I_p}{Z_p},\qquad
 \frac{\mathcal P(h_j^-)}{(h_j^-)^p}\to\frac{I_p}{Z_p}.
 \tag{PA27}
\]

Set \(a_j^\pm=\mathcal P(h_j^\pm)^{1/3}\). For
\(\mathfrak b(a)=\mathcal P^{-1}(a^3)\), the exact relation

\[
 \frac{\mathfrak b(a_j^\pm)}{(a_j^\pm)^{3/p}}
 =\left[\frac{\mathcal P(h_j^\pm)}{(h_j^\pm)^p}\right]^{-1/p}
 \tag{PA28}
\]

gives two different, finite positive inverse-amplitude limits. Nevertheless
\(\mathfrak b\) is regularly varying of index \(3/p\), and its effective
dimension tends to \(3-3/p\). Finally, if \(p<4/3\), its two-sided
\(h^p\) comparison implies \(\mathcal P(h)\ge c h^{4/3}\) near zero.
This completes Theorem 3.1. \(\square\)

## 4. Consequence for the current research interface

For the constructed example, \(K_p(h)\to0\), but Proposition 2.1 and
(PA27) imply that its signed logarithmic primitive has no finite limit.
Thus proving the limit of the susceptibility exponent is still
insufficient. Adding positive Lee–Yang zero transport and all the signs
(PA21) does not fix this defect.

For the *actual* pressure the useful unresolved input is now precise:
establish convergence of the primitive in (PA3), for an identified
\(p\in(6/5,3/2)\), or prove a quantitative sufficient bound such as
(PA8). One possible interface is a finite-field spatial estimate for the
actual expression (PA10), with a summable error across logarithmic field
scales. A generic scalar consequence of GHS or Lee–Yang alone cannot
complete that step, because Theorem 3.1 satisfies those scalar constraints.

This statement does not exclude a sharper theorem that uses translation
invariance, the fixed finite-range interaction, criticality, or a spatial
renormalization mechanism. None of those identifying features of the
target model has been replaced by the cluster example. The example is a
test of what can follow from the listed scalar hypotheses.

There is an especially concrete boundary to this test: the deterministic
locked-cluster approximants do not have the actual model's homogeneous
arbitrary-source comparison
\(\log\mathbb E e^{\sum_x h_x\sigma_x}\le\sum_x P(|h_x|)\)
with \(P\) replaced by \(\mathcal P\). On a locked cluster of size
\(n\), set \(h_x=1/n\) and set all other fields to zero. The left side
is \(\log\cosh1>0\); the putative right side is
\(n\mathcal P(1/n)=O(n^{1-p})\to0\). Therefore the example does not
test the sufficiency of that stronger spatial inequality together with
all the other actual-model information. This leaves a specific useful
direction: exploit the interaction between uniform arbitrary-source
domination and scale dependence, beyond their separate scalar consequences.

## 5. Provenance

* [Direction 6](../input/direction.md), Sections 4–5, separates regular
  variation from a finite nonzero pure-power amplitude.
* [Pressure scaling](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-scaling.md),
  Section 4, supplies the existing pressure-elasticity primitive formulation
  and the convexity/GHS inputs for the target model.
* [Pressure dilation](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-dilation.md),
  Sections 1–3, supplies the conditional V3 route to regular variation.
* C. M. Newman and W. Wu, *Lee–Yang Property and Gaussian Multiplicative
  Chaos*, [arXiv:1708.08820v3](https://arxiv.org/abs/1708.08820v3),
  [doi:10.1007/s00220-019-03453-0](https://doi.org/10.1007/s00220-019-03453-0),
  provides primary background for the Lee–Yang property and its relation
  to imaginary zeros. The cluster zero formula (PA17) and positive-measure
  identities (PA18)–(PA21) are verified explicitly here.

All implications, estimates, and the cluster construction in this note are
derived above. No novelty claim or independent re-certification of the
unchanged source notes is made.
