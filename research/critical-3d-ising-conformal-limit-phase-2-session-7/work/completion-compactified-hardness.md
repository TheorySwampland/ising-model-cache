# Relative critical convergence and the two hardness endpoints

**Thirteenth-batch continuation.** [UCH](uniform-completion-hardening.md) converts the all-order hard endpoint into an all-critical-state field bridge using one qualitative hardness cutoff; its local DLR bound separates an explicit finite Ising heatbath cost from the original critical Ising plus-boundary magnetization modulus. [Compactified current projection](compactified-current-projection.md) extends the normalized actual-current and IIC family through the pure-quartic endpoint, with its stated within-model source scope.

Date: 2026-10-29, America/Los_Angeles. Twelfth exploration batch.
Starting main: 40a552f42f1e9cab3f39244c310d57bcc18f3796.
The complete [ENTRY.md](../ENTRY.md) was reread.
Status: author derivations with the inherited and published inputs
identified below; not independent review, formal certification or
a literature-priority claim.

The previous BP39 gives uniform **absolute** convergence of the
positive-completion critical inverse temperatures over \(g>0\).
Its weak-hardness bound tends to zero and therefore does not itself
control relative error. The missing endpoint can be resolved by an
exact change of field units.

The main results here are:

- \(\beta_c(g)/\sqrt g\) has a finite positive limit as \(g\downarrow0\):
  the critical coupling of the nearest-neighbor model with one-site
  density proportional to \(e^{-z^4}\).
- The completion thresholds converge uniformly in **relative** error
  over every positive hardness.
- After a specified scalar change of field units, the actual critical
  laws form a locally continuous family on the compactified interval
  \([0,\infty]\), with pure-quartic and ordinary Ising endpoint laws.
  The completion critical laws converge locally, with a quadratic
  exponential transport cost, uniformly over this entire family and
  over every completion critical Gibbs state.

The last assertion pays the local hypotheses for a global version
of ET's qualitative field diagonal. It does not give an effective
alphabet cutoff or arbitrary simultaneous field convergence without
such a cutoff. The original conformal-limit proposition stays open.

## 1. An exact normalization of the whole family

Use precisely the continuous radial prior and positive Gaussian
quadrature of CS:
\[
 \rho_g(dr)=Z_g^{-1}e^{-g(r^2-1)^2}\mathbf1_{r>0}\,dr,\qquad
 Q_{g,N}=\sum_{j=1}^Np_{j,N}\delta_{r_{j,N}}.
 \tag{CH1}
\]
Their physical priors are the symmetrizations with independent
equiprobable signs. Edges are nearest-neighbor unoriented edges of
\(\mathbb Z^3\), counted once, and the interaction is
\(\beta\sum_{\{x,y\}} \phi_x\phi_y\).
The parameters \(\beta_c(g)\) and \(\beta_c^{[N]}(g)\) are the
infinite free-state physical susceptibility thresholds used in CT,
CS and BP. They are not finite-source calibrations.

Put
\[
 \alpha(g)=\min\{g^{1/4},1\},\qquad
 w(g)=\alpha(g)^2=\min\{\sqrt g,1\},\qquad
 z_x=\alpha(g)\phi_x,
 \tag{CH2}
\]
and write
\[
 \lambda(g)=\frac{\beta_c(g)}{w(g)},\qquad
 \lambda_N(g)=\frac{\beta_c^{[N]}(g)}{w(g)}.
 \tag{CH3}
\]
The interaction in the new coordinates is exactly
\(\lambda\sum_{\{x,y\}}z_xz_y\); no interaction has been generated
or truncated. Multiplication of every field by a nonzero scalar
does not change whether its susceptibility is finite.

For \(0<g\le1\), set \(t=2\sqrt g\). The transformed radial prior is
\[
 \nu_t(dr)=\mathcal Z_t^{-1}e^{-r^4+t r^2}
                              \mathbf1_{r>0}\,dr,\qquad 0<t\le2.
 \tag{CH4}
\]
This formula has a nondegenerate endpoint at \(t=0\).
Write \(Q_{t,N}^{\rm m}\) for its \(N\)-node positive Gaussian
quadrature, and \(\kappa(t),\kappa_N(t)\) for the continuous and
completion susceptibility thresholds in these coordinates.
Positive Gaussian quadrature commutes with positive scalar
rescaling: the transformed nodes and weights still integrate
every polynomial of degree at most \(2N-1\), so they are the
Gaussian rule for the transformed prior. Consequently,
\[
 \lambda(g)=\kappa(2\sqrt g),\qquad
 \lambda_N(g)=\kappa_N(2\sqrt g),\qquad 0<g\le1.
 \tag{CH5}
\]
Here and below the superscript \({\rm m}\) labels the mass-parameter
family CH4 and is not an extra approximation.

At \(g=\infty\) define the normalized prior to be
\(\tfrac12(\delta_{-1}+\delta_1)\), and set
\(\lambda(\infty)=\beta_c^I\). At \(g=0\) it is the
symmetrization of \(\nu_0\), and \(\lambda(0)=\kappa(0)\).
The topology on \([0,\infty]\) may be fixed by the coordinate
\(g/(1+g)\). No \(N\)-distinct-node quadrature is asserted for
the degenerate prior at \(g=\infty\); its endpoint comparison
law is simply ordinary Ising.

## 2. CS and CT extend to the compact mass family, including zero

The change in CH4 leaves the quartic coefficient equal to one.
Every estimate needed by CS's finite-block argument is uniform
for \(t\) in a fixed compact real interval. We state the details
because an application of CS's existing compact-\(g>0\) theorem
alone would not include this endpoint.

### 2.1 Uniform one-site and fixed-block inputs

For \(t\in[0,2]\), the normalized radial densities have a common
strictly positive lower bound on \([0,1]\), a common upper tail
\(C e^{-r^4/2}\), and for every fixed \(0<c<1\),
\[
 \sup_{t\in[0,2],\,N\ge1}
       Q_{t,N}^{\rm m}e^{c r^4}
 \le \sup_{t\in[0,2]}\nu_t e^{c r^4}<\infty.
 \tag{CH6}
\]
The first inequality is exactly CT26's positive Hermite-remainder
argument, now for the function \(e^{c r^4}\) and the prior CH4.
Its even-order derivatives are nonnegative on \(r\ge0\).

The Legendre/Chebyshev proof CS9--CS14 therefore gives
\[
 \max\operatorname{supp} Q_{t,N}^{\rm m}
                \le C[N\log(N+1)]^{1/4},
                    \qquad t\in[0,2],
 \tag{CH7}
\]
with one constant. In particular there is no loss as \(t\downarrow0\).
CS18--CS21 then give the same complete finite-block covariance
comparison, uniformly in \(t\), bounded couplings, and the entire
boundary-field range allowed by CH7:
\[
 \delta_N\le C_{m,B}e^{C_{m,B}N}N^{-N/2+1/2}\longrightarrow0.
 \tag{CH8}
\]
The fixed-block size \(m\) remains in the constants. This estimate
is not uniform as a near-critical certificate block grows.

The reference mixed-field covariance inequality is still the
actual continuous DSS inequality. Indeed write its finite-graph
law with
\[
 A=aI-\kappa\,{\rm Adj},\qquad
 V_t(z)=z^4-(t+a/2)z^2,\qquad a>6B,
 \tag{CH9}
\]
for \(0\le\kappa\le B\). The diagonal terms cancel exactly,
\(A\) is a positive definite ferromagnetic matrix, and
\(V_t'''(z)=24z\ge0\) for \(z\ge0\), including \(t=0\).
The directly opened ABBD Theorem 1.1 applies with arbitrary
mixed-sign fields. Thus the reference covariance is bounded
by its zero-field free two-point function exactly as in CS6.
No DSS or GHS property is assigned to the quadrature prior.

Let \(K_\ell(t,\kappa)\) be CS7's maximal covariance column sum
in a free cube of side \(\ell\), now for CH4. The same overlapping
block coupling and counting calculation CS23--CS30 gives the
finite certificate
\[
 6\kappa\,[K_\ell(t,\kappa)+\ell^3\delta_N]<\ell
 \quad\Longrightarrow\quad
 \chi_N(t,\kappa)
 \le
 \frac{K_\ell(t,\kappa)+\ell^3\delta_N}
 {1-6\kappa[K_\ell(t,\kappa)+\ell^3\delta_N]/\ell}.
 \tag{CH10}
\]
This transfers the actual reference estimate over every permitted
completion boundary record. The block kernels, metric and erasure
count are unchanged by the choice of quadratic coefficient.

### 2.2 Nontrivial thresholds and the two finite certificates

The continuous susceptibility threshold is positive in this
compact mass family. One can see this without assuming it in
the block argument. Let
\[
 M_2=\sup_{0\le t\le2}\nu_t r^2<\infty.
\]
For \(\ell=1\), \(K_1(t,\kappa)=\nu_t r^2\le M_2\), independently
of \(\kappa\). Choose \(0<\kappa<1/(12M_2)\).
For all sufficiently large \(N\), CH10 bounds every finite
completion susceptibility uniformly in its ambient volume and
in \(t\). At a fixed ambient graph send \(N\to\infty\) using
CH6 and quadrature moment convergence, and then increase the
free graph. This proves finite continuous susceptibility at
that \(\kappa\), so
\[
                  \inf_{0\le t\le2}\kappa(t)>0 .
 \tag{CH11}
\]

CT's one-site infrared witness, which holds for every compact
even scalar prior, also gives a common upper bound:
\[
 \kappa_N(t)
 \le\frac{G_{\mathcal L}(0)}{Q_{t,N}^{\rm m}r^2}
 \le\frac{G_{\mathcal L}(0)}{(\nu_t r)^2}
 \le\frac{G_{\mathcal L}(0)}{m_0^2}
        =:B_0,\qquad
 m_0=\frac{\Gamma(1/2)}{\Gamma(1/4)}.
 \tag{CH12}
\]
The second inequality uses positivity and exactness of the first
moment, valid even for \(N=1\). The last uses
\(\partial_t\nu_t r=\operatorname{Cov}_{\nu_t}(r,r^2)\ge0\).

If \(\kappa(t)>B_0\), choose a strictly subcritical reference
coupling between \(B_0\) and \(\kappa(t)\). Its finite
susceptibility permits a strict block certificate CH10 for
all large \(N\), contradicting CH12. Thus the continuous
threshold is finite as well.

For every fixed \(t\in[0,2]\), CS31--CS36 now prove the
subcritical susceptibility and summable two-point convergence
and the lower threshold bound. The argument only uses a
strict subcritical reference coupling and CH10.

For the opposite bound, GPPS Proposition C.1 applies to
quartic coefficient one and quadratic coefficient \(-t\),
including zero. Every \(\kappa>\kappa(t)\) has a positive
ordinary free long-range-order lower bound. CT21--CT24
therefore provide a fixed finite ambient graph and nonnegative
source with a strict variance excess above the compact-prior
infrared bound. Fixed-graph quadrature convergence, justified
by CH6, transfers that witness for all large \(N\).
CT15 then gives \(\kappa_N(t)<\kappa\). Hence
\[
                    \kappa_N(t)\longrightarrow\kappa(t),
                      \qquad 0\le t\le2.
 \tag{CH13}
\]
This is the completion's own susceptibility threshold. An
assumption about its transition continuity is unnecessary.

### 2.3 Continuity and the uniform endpoint theorem

The finite quantities \(K_\ell(t,\kappa)\) and the finite
variance witnesses are continuous in \((t,\kappa)\), by
uniform quartic domination. A strict lower block certificate
and a strict upper variance witness therefore persist in a
neighborhood of each \(t_*\), with common margins and common
order cutoffs by CH7--CH8.

First apply CH13 pointwise in that neighborhood, exactly as
in the lower- and upper-semicontinuity argument CS37--CS39.
This proves continuity of \(\kappa(t)\) on \([0,2]\), with
one-sided continuity at its endpoints. Next choose the two
certificates within an arbitrary prescribed distance of
\(\kappa(t_*)\), shrink the neighborhood using this continuity,
and take a finite subcover. The result is
\[
 \boxed{\quad
 \sup_{0\le t\le2}|\kappa_N(t)-\kappa(t)|
                     \longrightarrow0,\qquad
 \kappa\in C([0,2];(0,\infty)).
 \quad}
 \tag{CH14}
\]
The proof includes the pure-quartic endpoint, not just a
sequence of positive mass parameters.
It gives no order rate and asserts no continuity of
\(t\mapsto\kappa_N(t)\) for a fixed finite \(N\).

## 3. Relative convergence over every positive hardness

The weak endpoint is now identified:
\[
 \boxed{\quad
 \lim_{g\downarrow0}\frac{\beta_c(g)}{\sqrt g}
       =\kappa(0)\in(0,\infty).
 \quad}
 \tag{CH15}
\]
Thus the coefficient of \(\sqrt g\) is a definite critical
coupling of the pure-quartic prior, rather than the one-site
upper bound in BP38. It is not computed in closed form.
CH5 and CH14 also give
\[
 \sup_{0<g\le1}
   \frac{|\beta_c^{[N]}(g)-\beta_c(g)|}{\sqrt g}
                        \longrightarrow0 .
 \tag{CH16}
\]

At the other end BP32--BP33 already prove, uniformly in
every \(N\ge1\),
\[
 |\beta_c^{[N]}(g)-\beta_c(g)|\le C/g,\qquad
 \beta_c(g)\longrightarrow\beta_c^I>0.
 \tag{CH17}
\]
On each remaining compact positive hardness interval use
CS38. Splitting the range into the weak compact family,
a finite middle interval, and the hard tail proves
\[
 \boxed{\quad
 \varepsilon_N:=
 \sup_{g>0}\frac{|\beta_c^{[N]}(g)-\beta_c(g)|}{w(g)}
                       \longrightarrow0 .
 \quad}
 \tag{CH18}
\]
In particular the actual normalized coupling \(\lambda(g)\)
extends continuously to \([0,\infty]\), with endpoint values
\(\kappa(0)\) and \(\beta_c^I\). It is strictly positive at
every point. Compactness gives constants \(0<c_*<C_*<\infty\)
such that
\[
 c_*\le\lambda(g)\le C_*,
 \quad\hbox{or equivalently}\quad
 c_* w(g)\le\beta_c(g)\le C_*w(g).
 \tag{CH19}
\]
Consequently
\[
 \boxed{\quad
 \sup_{g>0}
       \left|\frac{\beta_c^{[N]}(g)}{\beta_c(g)}-1\right|
        \le\varepsilon_N/c_*\longrightarrow0.
 \quad}
 \tag{CH20}
\]
For any \(g_j\downarrow0\) and \(N_j\to\infty\),
\(\beta_c^{[N_j]}(g_j)/\sqrt{g_j}\to\kappa(0)\).
For \(g_j\to\infty\), BP's stronger conclusion allows
arbitrary \(N_j\ge1\), even a fixed order.
These two statements have deliberately different order
requirements.

## 4. A global normalized quartic envelope

Write \(\widehat\pi_g\) for the physical prior in the \(z\)
coordinates CH2, and \(\widehat\pi_{g,N}\) for its quadrature
completion. There are absolute constants \(c,C>0\) such that
\[
 \boxed{\quad
 \sup_{g>0,\,N\ge1}
       \int e^{c z^4}\widehat\pi_{g,N}(dz)
       \le C,\qquad
 \sup_{g>0}\int e^{c z^4}\widehat\pi_g(dz)\le C.
 \quad}
 \tag{CH21}
\]
For \(g\le1\), this is CH6 on \(t\in[0,2]\).
For \(g\ge1\), \(z=\phi\), and
\[
 r^4\le2(r^2-1)^2+2
 \quad\Longrightarrow\quad
 \rho_g e^{c r^4}
       \le e^{2c}\frac{Z_{g-2c}}{Z_g}
       \le e^{2c}\frac{Z_{g/2}}{Z_g}
 \tag{CH22}
\]
when \(c\le1/4\). Uniformly for \(g\ge1/2\),
\(Z_g\asymp g^{-1/2}\): an interval of length \(g^{-1/2}\)
at \(r=1\) gives the lower bound, and
\((r^2-1)^2\ge(r-1)^2\) gives the upper bound.
Thus the last ratio in CH22 is bounded.
CT's positive Hermite remainder for \(e^{c r^4}\) gives
the same estimate for every quadrature order.

The critical normalized couplings have a common upper bound
already for all \(N\ge1\). CH12 covers \(g\le1\).
For \(g\ge1\), the one-site infrared witness gives
\[
 \lambda_N(g)=\beta_c^{[N]}(g)
       \le G_{\mathcal L}(0)/(\rho_g r)^2 .
\]
The prior mean \(\rho_g r\) is continuous and positive on
finite positive intervals and tends to one at infinity
by BP31. Its infimum on \(g\ge1\) is therefore positive.
Thus, with one \(B<\infty\),
\[
                \sup_{g>0,\,N\ge1}\lambda_N(g)\le B.
 \tag{CH23}
\]
The actual couplings obey the same type of bound by CH19.

Apply ET8--ET17 to the normalized family, using CH21 and
any fixed coupling and external-field bounds \(B,H\).
The only inputs in that checkerboard argument are an even
prior, its uniform quartic exponential moment, bounded
nearest-neighbor couplings, and finiteness of the alphabet
before dividing by the weighted exponential expectation.
Those inputs hold uniformly here. It follows that
\[
 \boxed{\quad
 E_\nu\exp\left(b\sum_{x\in\Lambda}z_x^4\right)
          \le e^{C|\Lambda|}
 \quad}
 \tag{CH24}
\]
for every finite \(\Lambda\), every \(g>0,N\ge1\), and
every Gibbs state of the normalized completion at
\(0\le\lambda\le B\), \(\|h^0\|_\infty\le H\).
The constants do not depend on the state or its location.
The same estimate holds for finite free continuous systems
and their infinite free limits.

For completeness, the closure does not presume a uniform
moment bound. The conditional estimate
\[
 E[e^{s z_x^4}\mid z_{x^c}]
       \le \exp(C_\epsilon+\epsilon\sum_{y\sim x}z_y^4)
\]
follows from CH21 and two scalar Young inequalities.
With weights \(a_x=e^{-d_1(x,\Lambda)}\), neighboring
weight sum at most \(6e\,a_x\), and sufficiently small \(b\),
two checkerboard conditionings give
\[
 F:=E e^{b\sum_xa_xz_x^4}
          \le e^{C\sum_xa_x}F^{1/2}.
\]
For each fixed finite alphabet \(F<\infty\) before this
inequality. Division and \(\sum_xa_x\le C|\Lambda|\)
prove CH24. Finite continuous systems are integrable
before the argument; Fatou gives their free limits.

In particular, uniformly in the same parameters,
\[
 \|z_x\|_p\le C p^{1/4},\qquad p\ge1,
 \tag{CH25}
\]
and the joint estimate gives summable exponential tails
for empirical quartic averages on increasing cubes.
Every local limit therefore has almost surely bounded
empirical square averages, even if the approximating
completion states are not translation invariant.
This is the tempered-growth condition needed in the
continuous endpoint uniqueness input.

## 5. The hard endpoint for every completion critical state

This passage is stronger than a statement about infinite
free states. It handles arbitrary Gibbs states at the
completion's own critical coupling, uniformly in its order.

For \(g\) sufficiently large, BP31 gives
\[
 Q_{g,N}|r-1|^{2p}\le C_p g^{-p},\qquad N\ge1.
 \tag{CH26}
\]
At a fixed one-site field \(h\), the even physical prior
has normalizer \(Q_{g,N}\cosh(hr)\ge1\). Hence
\[
 \begin{split}
 E_h\bigl||\phi|-1\bigr|^p
 &\le Q_{g,N}\bigl[|r-1|^p e^{|h|r}\bigr]\\
 &\le (Q_{g,N}|r-1|^{2p})^{1/2}
                 (Q_{g,N}e^{2|h|r})^{1/2}\\
 &\le C_p g^{-p/2} e^{C|h|^{4/3}} .
 \end{split}
 \tag{CH27}
\]
CH21 and Young's inequality give the last exponential
factor. In an infinite Gibbs state at bounded \(\beta\),
\(h=\beta\sum_{y\sim x}\phi_y\). Since \(\alpha=1\) in
this regime, CH24 on these six neighbors gives a uniform
bound for \(E e^{C|h|^{4/3}}\); absorb its \(4/3\) powers
into any positive fraction of the available quartic weight.
Therefore
\[
 \boxed{\quad
 \sup_{N\ge1,\,\nu\in\mathcal G_{g,N}^{\rm c},\,x}
       E_\nu\bigl||\phi_x|-1\bigr|^p
                 \le C_p g^{-p/2}.
 \quad}
 \tag{CH28}
\]
Here \(\mathcal G_{g,N}^{\rm c}\) denotes all completion
critical Gibbs states, with no invariance or symmetry
restriction. Their couplings are bounded by BP32 or CH23.
The continuous critical free state obeys the same estimate.

Now let \(g_j\to\infty\), take arbitrary \(N_j\ge1\), and
choose \(\nu_j\in\mathcal G_{g_j,N_j}^{\rm c}\).
CH24 gives local tightness. Every subsequential limit is
supported on \(\{\pm1\}^{\mathbb Z^3}\) by CH28.
BP32 gives \(\beta_c^{[N_j]}(g_j)\to\beta_c^I\).

On each fixed finite graph, the one-site priors converge
to the symmetric two-point prior, uniformly in \(N_j\):
this follows already from BP31 and independent fair signs.
CH21 pays the interaction and boundary-field weights.
Finite specifications consequently converge to the Ising
specifications uniformly on every bounded set of boundary
records. Their partition functions are at least one by
Jensen, and a finite parameter net pays uniformity just
as in CS45. CH24 controls the complement of the bounded
boundary set. Passing the DLR equation therefore makes
every limit an ordinary nearest-neighbor critical Ising
Gibbs state.

ADS Corollary 1.4 and Proposition B.1 give uniqueness of
that Gibbs state in dimension three; their scope includes
arbitrary Gibbs states. Thus
\[
 \boxed{\quad
 \sup_{N\ge1,\,\nu\in\mathcal G_{g,N}^{\rm c}}
     |E_\nu F-E_{\mu_I^{\rm c}}F|
          \longrightarrow0\quad(g\to\infty)
 \quad}
 \tag{CH29}
\]
for every bounded continuous local \(F\).
CH24 extends this to every fixed continuous local function
of quadratic exponential growth and every local polynomial.
The continuous critical free laws have the same limit.
No transition continuity or uniqueness of the individual
finite-alphabet model was assumed.

## 6. Uniform local critical convergence on the compactified family

Let \(\widehat\mu_g^{\rm c}\) be the actual critical law
in the \(z\) coordinates CH2, with the two endpoint laws
specified in Section 1. Let
\(\widehat{\mathcal G}_{g,N}^{\rm c}\) be the pushforwards
of all completion critical Gibbs states.
At \(g=0\) the latter means all critical states of
the quadrature \(Q_{0,N}^{\rm m}\).

For finite \(g_*>0\), CS37, ET20--ET21 and the scalar
coordinate change give the already established local
continuity of the actual family and local convergence
of arbitrary completion states.

At \(g_*=0\), CH14 supplies
\(\kappa_N(t)\to\kappa(t)\) uniformly down to \(t=0\).
The fixed-graph quadrature kernel convergence follows
from CH6--CH8, including bounded continuous test functions,
as in CS45--CS46. CH24 pays boundary tails. Hence any
local limit along \(t_j\to0,N_j\to\infty\) obeys the
pure-quartic DLR specification at \(\kappa(0)\).
Its finite marginals are absolutely continuous by DLR,
and CH24--CH25 pay temperedness without using invariance.

GPPS Theorem 1.3 and Proposition C.2 apply to quartic
coefficient one and quadratic coefficient zero, and give
uniqueness among all tempered critical Gibbs states.
They identify the limit with \(\widehat\mu_0^{\rm c}\).
The same DLR and uniqueness argument applied directly to
continuous critical states gives local continuity as
\(g\downarrow0\).

At \(g_*=\infty\), CH29 applies. Consequently
\[
 \boxed{\quad
 g\longmapsto\widehat\mu_g^{\rm c}
    \text{ is locally weakly continuous on }[0,\infty].
 \quad}
 \tag{CH30}
\]
Uniform quartic integrability makes its local moments
continuous as well.

Finally, if uniform completion convergence over \(g>0\)
failed, one could choose \(N_j\to\infty\), \(g_j>0\)
and arbitrary critical completion states witnessing a
fixed discrepancy. Compactification supplies a subsequence
with \(g_j\to g_*\in[0,\infty]\). The three cases just
proved identify both the completion and actual limits
with \(\widehat\mu_{g_*}^{\rm c}\), a contradiction.
Thus
\[
 \boxed{\quad
 \sup_{g>0,\,\nu\in\widehat{\mathcal G}_{g,N}^{\rm c}}
       |E_\nu F-E_{\widehat\mu_g^{\rm c}}F|
                   \longrightarrow0
 \quad}
 \tag{CH31}
\]
for every bounded continuous local \(F\).
The statement also holds with \(g=0\) included and with
the identical Ising comparison law assigned at \(g=\infty\).

## 7. Local quadratic-exponential transport and the field interface

For finite \(\Lambda\) and every fixed \(A<\infty\), CH24 gives
\[
 \sup_{g,N,\nu}
       E_\nu e^{A\|z_\Lambda\|_1^2}<\infty,
 \qquad
 \sup_g E_{\widehat\mu_g^{\rm c}}
       e^{A\|z_\Lambda\|_1^2}<\infty.
 \tag{CH32}
\]
The supremum includes all completion critical states and
both endpoint references. This follows by absorbing the
quadratic exponent into \(b\sum_\Lambda z_x^4/2\) plus
a fixed \(A,\Lambda\)-dependent constant.
Using twice that quadratic exponent pays uniform integrability.

Therefore CH31 extends to local continuous functions
bounded by \(C e^{A\|z_\Lambda\|_1^2}\), and to compact
families of their source coefficients.
ET23--ET26's coupling argument gives the stronger assertion
\[
 \boxed{\quad
 \sup_{g>0,\,\nu\in\widehat{\mathcal G}_{g,N}^{\rm c}}
 \inf_{\gamma}
       \bigl\|\|Z-Z'\|_1\bigr\|_{\psi_2;\gamma}
                       \longrightarrow0
 \quad(\Lambda\text{ fixed}).
 \quad}
 \tag{CH33}
\]
Here \(\gamma\) couples the restrictions of \(\nu\) and
\(\widehat\mu_g^{\rm c}\), and
\(\|X\|_{\psi_2}=\inf\{s:Ee^{|X|^2/s^2}\le2\}\).
For clarity, local weak convergence supplies a coupling
whose distance tends to zero in probability. Under any
such coupling,
\[
 E_\gamma e^{2A\|Z-Z'\|_1^2}
 \le
 \bigl(Ee^{8A\|Z\|_1^2}\bigr)^{1/2}
 \bigl(Ee^{8A\|Z'\|_1^2}\bigr)^{1/2}
 \le C_{A,\Lambda}.
\]
Uniform integrability then makes
\(Ee^{A\|Z-Z'\|_1^2}\to1\), for every fixed \(A\).
Taking \(A=\varepsilon^{-2}\) proves CH33.
The same reasoning strengthens CH30 to local
\(\psi_2\)-transport continuity of the actual family.

The other finite-scale ingredient for ET's diagonal is also
uniform on this compactified family. For any fixed nonempty
cube \(\Lambda_n\), define
\[
 \widehat V_{g,n}
      =E_{\widehat\mu_g^{\rm c}}
                       \left(\sum_{\Lambda_n}z_x\right)^2 .
 \tag{CH34}
\]
It is continuous in \(g\in[0,\infty]\), finite by CH24,
and strictly positive. More explicitly, GKS and free-volume
monotonicity give a lower bound by the sum of prior second
moments; those normalized prior moments have a common
positive lower bound on the same compactified family.
Thus
\[
       \inf_{g\in[0,\infty]}\widehat V_{g,n}>0.
 \tag{CH35}
\]
The actual continuous references, including the pure-quartic
endpoint, retain their physical GKS/GHS source bounds.
The Ising endpoint does as well. A uniform Gaussian envelope
for the actual normalized cube sources therefore has the
same constants as in ET; completion envelopes can be
selected from CH31--CH33, without attributing GHS to them.

For finite \(g>0\), division by the common physical bump
standard deviation is invariant under the scalar change
\(\phi\mapsto z=\alpha(g)\phi\). CH33--CH35 thus provide
the local and normalization premises for extending ET's
qualitative own-critical entire-field diagonal to arbitrary
moving hardnesses. The choice of an alphabet cutoff as a
function of the observation scale remains indispensable.
Neither CH20 nor CH33 supplies its effective growth rate.
The global field construction is recorded separately in
[global-completion-transport.md](global-completion-transport.md).

## 8. Sources and limits

The newly paid points are the compact mass family including
zero, the weak critical asymptotic CH15, uniform relative
critical convergence CH20, global normalized quartic
integrability, the arbitrary-order/all-state Ising endpoint,
and the resulting compactified local exponential transport.
The unchanged finite-block and checkerboard arguments are
reused in precisely the scopes specified above.

- [CS](completion-subcritical-stability.md), CS9--CS39:
  node control, complete bounded-graph covariance comparison,
  and finite lower/upper threshold certificates. Section 2
  verifies their uniform hypotheses for \(e^{-r^4+t r^2}\)
  including \(t=0\).
- [CT](completion-critical-threshold.md), CT6, CT15 and
  CT26--CT29: compact-prior infrared witnesses, positive
  quadrature exponential domination, and fixed-graph convergence.
- [BP](bond-parameter-comparison.md), BP29--BP39:
  all-order hardening bounds, radial concentration, and the
  preceding global absolute threshold result.
- [ET](completion-entire-transport.md), ET7--ET26:
  the joint checkerboard exponential estimate, temperedness,
  all-state DLR passage and local quadratic-exponential transport.
  Their dependence on uniform hypotheses is made explicit here.
- **ABBD:** Abdelghani, Bauerschmidt, Bodineau and Dagallier,
  [The Ding-Song-Sun inequality for a class of even ferromagnets,
  Theorem 1.1](https://arxiv.org/html/2609.08980v1).
  The primary potential and matrix assumptions were opened
  directly; CH9 verifies them at quadratic coefficient zero.
- **GPPS:** Gunaratnam, Panagiotis, Panis and Severo,
  [Random tangled currents for \(\varphi^4\)](https://arxiv.org/html/2211.00319v2),
  the arbitrary real quadratic coefficient in the model,
  Theorem 1.3 and Propositions C.1--C.2.
  These primary statements were opened directly for the
  pure-quartic threshold and all-tempered-state uniqueness scope.
- **ADS:** Aizenman, Duminil-Copin and Sidoravicius,
  [Random Currents and Continuity of Ising Model's Spontaneous
  Magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf),
  Corollary 1.4 and Proposition B.1 in the author-hosted paper.
  They were opened directly for uniqueness of all Gibbs states
  at the nearest-neighbor three-dimensional critical Ising point.

There is no identified homogeneous critical infrared law,
fixed-alphabet universality result, effective near-critical
comparison rate, common fixed pure-power amplitude, or proof
of conformal covariance here.
