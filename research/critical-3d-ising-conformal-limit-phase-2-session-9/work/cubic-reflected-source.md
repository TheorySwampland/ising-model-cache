# A logarithmic bound for the unrestricted cubic reflected source

Date: 2026-10-29 (America/Los_Angeles). Fourteenth exploration batch,
starting from main@72fac8dfd3ce22046613bbb7708529c565556f4f;
the preceding own-unit publication is 5431d0ad.
The complete unit entry and repository guide were reread. These are
author-level exploratory derivations, without independent review,
formal certification, or a literature-priority claim.

## 1. New estimate and its precise scope

The cubic Taylor coefficient of the unrestricted antisymmetric
source isolated in [FS], FS24, admits an enhanced
**\(O(\log R)\)** bound. More generally, its fixed odd
source orders \(2k+1\) admit an explicit \(O((1+\log R)^k)\)
bound, with a complete complex reflection-even exponential
retained. This improves the ordinary \(O(R)\) current envelope.
It does not by itself bound FS24's complete
\(A^3\cosh(tA)\) remainder uniformly at fixed source; the summed
estimate and its source-amplitude restriction are in Section 7.

The argument uses the original reflected FK representation,
positive-source suppression of the disagreement graph, and the
original magnetic Gaussian moment bound. It does not assume a
Gaussian rule for the disagreement field or for a tilted
disagreement covariance. The latter rule is false by FS26--FS27.

Let \(O\) be a fixed local reflection-odd spin polynomial,
\(O\circ\theta=-O\), with Walsh coefficient sum \(L_O\).
Global spin-flip oddness is not required for the estimates below.
In particular the actual \(\mathcal A_j\), for which \(L_O\le90\),
is included. Write

\[
 A_{R,u}(f)
 =\frac{\Phi_R(f)-\Phi_R(f)\circ\theta_u}{2}
 =b_R\sum_{y_j>u_j}
       \{f(y/R)-f(\theta_u y/R)\}\,m_{u,y},
 \qquad m_{u,y}=\frac{\sigma_y-\sigma_{\theta_u y}}2.
\tag{CR1}
\]

Let \(E_{R,u}(z)\) be the complete reflection-even magnetic
source of FS1, with fixed Schwartz profiles, and put

\[
 \mathscr C_{R,k}^\eta(z)
 =Rb_R\sum_u\eta_{R,u}g(u/R)\,
       \mu[O_u A_{R,u}(f)^{2k+1}e^{E_{R,u}(z)}],
 \qquad |\eta_{R,u}|\le1.
\tag{CR2}
\]

Under the inherited M0 bounds, there are constants \(C,c_*>0\)
depending on the fixed records and tests, and variance-envelope
constants \(V_f,V_E>0\), such that, for all integers \(k\ge0\),

\[
 \boxed{\quad
 |\mathscr C_{R,k}^\eta(z)|
 \le C(2k+1)!!(4V_f)^k k!
       \left(\sum_{r=0}^{k}\frac{\ell_R^r}{r!}\right)
       \exp\!\left\{\frac{V_E}{2}\|z\|_1^2\right\},
 \qquad
 \ell_R=\log\!\left(\frac{c_*R^4}{\chi(R)}\right)\ge1 .
 \quad}
\tag{CR3}
\]

All constants except the displayed factors are independent of
\(k,R,z,\eta\). One can take \(c_*\) large enough uniformly for
\(R\ge2\). The established bounds
\(cR^{4/3}\le\chi(R)\le CR^2\) imply
\(\ell_R=O(1+\log R)\). In particular

\[
 \boxed{\quad
 |\mathscr C_{R,1}^\eta(z)|
 \le 12CV_f(1+\ell_R)
       \exp\!\left\{\frac{V_E}{2}\|z\|_1^2\right\}.
 \quad}
\tag{CR4}
\]

The case \(k=0\) recovers a bound of the form FS3. The higher
orders in CR3 are unrestricted in their reflection-odd source
factors; they are not projected down to a single such factor.

## 2. A positive even source suppresses the whole minus-FK graph

Work first in a finite reflection-symmetric free box. Use the
folding of FS4--FS5: the disagreement set is \(D\), the positive
half is \(H\), and \(\pi(D)\) is its zero-field law. Conditional
on \(D\), let \(\omega\) be the free FK configuration for the
disagreement Ising model at coupling \(2\beta\). Conditional on
\((D,\omega)\), its cluster signs are independent symmetric
Rademacher variables. The agreement and plane spins have their
separate ferromagnetic law.

Order minus-FK configurations by adding disagreement vertices
and open edges. If \(F(D,\omega)\ge0\) is increasing for this
order, then

\[
 U_F(D):=\mathbb E_{\mathrm{FK},D}F(D,\omega)
 \quad\hbox{is increasing in }D.
\tag{CR5}
\]

Indeed the free FK law on an induced subgraph is stochastically
dominated by the law on an enlarged graph, restricted to the old
edges. Conditioning on the added graph gives a mixture of
boundary wirings on the old graph, each of which dominates its
free boundary law. This is the usual FK monotonicity for \(q=2\).
After coupling the old edges monotonically, the value of \(F\)
can only increase upon including the extra vertices and edges.

For a nonnegative reflection-even magnetic source \(P\), its
agreement partition ratio \(R_P(D)\) is decreasing in \(D\).
The law \(\pi\) satisfies the FKG lattice condition, as proved
with the actual plane retained in FS5--FS11. Consequently

\[
 \boxed{\quad
 \mathbb E_{\pi,\mathrm{FK}}\!
       [F(D,\omega)R_P(D)]
 \le \mathbb E_{\pi,\mathrm{FK}}F(D,\omega)\,
       \mu(e^P).
 \quad}
\tag{CR6}
\]

Thus the suppression in FS15 extends from a single connection
to every nonnegative increasing functional of the minus-FK
graph. Formula CR6 is a finite-volume statement in the original
law. No comparison with an independently postulated tilted
current law occurs.

For a complex even source, absolute values of its coefficients
give a nonnegative even source \(P^+\). After taking the absolute
value of the sign integral, the agreement expectation is bounded
by \(R_{P^+}(D)\): expand its real-field partition function and
use nonnegativity of the zero-field spin moments. This is the
same step as in FS14.

## 3. A rooted coloring estimate with one random source variance

Fix nonnegative weights \(a_y\), \(y\in H\), of finite support.
For a minus-FK cluster \(C\) put

\[
 a_C=\sum_{y\in C}a_y,\qquad
 V_\omega(a)=\sum_C a_C^2,\qquad
 W_\omega(a)=\sum_{x\in W_+}\sum_y
                    a_y\mathbf1_{\{x\leftrightarrow y\}},
\tag{CR7}
\]

where \(W_+\) is the finite positive reflected support of \(O\).
A root outside \(D\) contributes zero. Both \(W_\omega\) and
\(V_\omega\) are increasing: joining two clusters changes the
latter by \(2a_Ca_{C'}\ge0\). Their product
\(W_\omega V_\omega^k\) is therefore increasing.

Conditional on \(D\), the agreement signs, and \(\omega\), the
record \(O\) is an odd polynomial in the cluster signs
\(\varepsilon_C\), with coefficient sum at most \(L_O\).
Identification of sites in a cluster and cancellation of even
spin powers do not increase that sum. Reflection sends every
minus sign to its negative while keeping all agreement and
plane signs fixed, which proves the asserted oddness.

For every odd set \(S\) of clusters meeting the local support,
choose any \(C_0\in S\). With \(Y=\sum_Ca_C\varepsilon_C\), the
nonnegative monomial expansion gives

\[
 \begin{split}
 0\le\mathbb E_\varepsilon[\varepsilon_S Y^{2k+1}]
 &\le (2k+1)a_{C_0}\,
      \mathbb E_\varepsilon[
                \varepsilon_{S\triangle\{C_0\}}Y^{2k}]\\
 &\le(2k+1)a_{C_0}\mathbb E_\varepsilon Y^{2k}\\
 &\le(2k+1)!!\,a_{C_0}V_\omega(a)^k .
 \end{split}
\tag{CR8}
\]

For the first inequality, every surviving monomial has an odd,
positive number of factors from \(C_0\). Distinguishing one such
factor multiplies its coefficient by that number, which is at
least one. For the second inequality use
\(|\varepsilon_{S\triangle\{C_0\}}|=1\) and \(Y^{2k}\ge0\).
The last inequality is the elementary Gaussian moment bound for
an independent Rademacher sum. For \(k=0\) use \((-1)!!=1\).

Since \(a_{C_0}\le W_\omega(a)\), summing the conditional
coefficients of \(O\) proves

\[
 \left|
  \mathbb E_\varepsilon\!\left[
      O\Big(\sum_y c_y m_y\Big)^{2k+1}\right]\right|
 \le L_O(2k+1)!!\,
          W_\omega(a)V_\omega(a)^k,\qquad a_y=|c_y|.
\tag{CR9}
\]

The inequality for complex \(c_y\) follows by taking absolute
values in the same expansion before applying CR8. In particular,
no positivity of the original signed reflected source is needed.

Apply CR6 to the increasing functional on the right of CR9.
For any complex reflection-even \(P\) this gives

\[
 \boxed{\quad
 \left|\mu\!\left[
      O\Big(\sum_y c_y m_y\Big)^{2k+1}e^P\right]\right|
 \le L_O(2k+1)!!\,\mu(e^{P^+})\,
       \mathbb E_{\pi,\mathrm{FK}}
               [W_\omega(a)V_\omega(a)^k].
 \quad}
\tag{CR10}
\]

The remaining expectation in CR10 is wholly in the original
zero-field folded law.

## 4. The random FK variance has a Gaussian-square envelope

Let

\[
 Y_a=\sum_ya_y m_y,\qquad
 Q_a=\frac12\sum_ya_y(\sigma_y+\sigma_{\theta y}),
 \qquad v_a=\mu(Q_a^2).
\tag{CR11}
\]

Conditional on the minus-FK graph,
\(\mathbb E_\varepsilon Y_a^2=V_\omega(a)\). Jensen's inequality
and the original positive-spin moment bound imply, for every
integer \(p\ge1\),

\[
 \begin{split}
 \mathbb E_{\pi,\mathrm{FK}} V_\omega(a)^p
 &\le \mu(Y_a^{2p})\\
 &\le \mu(Q_a^{2p})\\
 &\le (2p-1)!!\,v_a^p .
 \end{split}
\tag{CR12}
\]

For the middle inequality, expand \(Y_a\) in the original spins
and replace the signs of its coefficients by plus signs. All
original zero-field even spin moments are nonnegative. Thus the
comparison is with the original field \(Q_a\), not with the
annealed covariance of the disagreement field.

The power series of a squared Gaussian now gives

\[
 \mathbb E_{\pi,\mathrm{FK}}e^{\lambda V_\omega(a)}
 \le (1-2\lambda v_a)^{-1/2},
 \qquad 0\le\lambda<(2v_a)^{-1}.
\tag{CR13}
\]

If \(v_a\le V_f\), choosing \(\lambda=(4V_f)^{-1}\) yields
\(\mathbb E e^{V_\omega/(4V_f)}\le\sqrt2\). This bound allows a
root-connection conditioning to cost a logarithm, rather than
the inverse of its small probability.

Here is the exact finite-probability estimate used below.
Suppose \(0\le W\le M\), \(\mathbb EW\le B\), and
\(\mathbb E e^{V/(4V_f)}\le\sqrt2\). If
\(\ell\ge\max(0,\log(\sqrt2 M/B))\), then

\[
 \boxed{\quad
 \mathbb E[WV^k]
 \le B(4V_f)^k k!
                  \sum_{r=0}^{k}\frac{\ell^r}{r!},
 \qquad k=0,1,\ldots .
 \quad}
\tag{CR14}
\]

Indeed
\(\mathbb E[W\mathbf1_{\{V>t\}}]
 \le\min(B,\sqrt2 M e^{-t/(4V_f)})\).
Integrate this tail against \(kt^{k-1}\), splitting at
\(t=4V_f\ell\). The result is the moment of
\(4V_f(\ell+\mathsf E)\), with \(\mathsf E\) an exponential
variable of mean one, multiplied by \(B\). This is exactly the
right side of CR14. The case \(k=0\) is immediate.

Only the upper bound \(B\) is needed. There is no pointwise
lower bound on the dipole kernel, and no division by its value
at an individual remote endpoint.

## 5. Smearing retains the derivative before paying the logarithm

For CR1 choose

\[
 a_{R,u}(y)
   =b_R|f(y/R)-f(\theta_u y/R)|,\qquad y_j>u_j.
\tag{CR15}
\]

Choose a nonnegative Schwartz \(q_f\ge|f|\). The positive field
\(Q_a\) in CR11 is coefficientwise dominated by
\((\Phi_R(q_f)+\Phi_R(q_f)\circ\theta_u)/2\).
The original Gaussian envelope and translation/reflection
invariance therefore give a uniform finite \(V_f\) in CR13.
Likewise, FS17--FS18 give

\[
 \mu(e^{E_{R,u}(z)^+})
 \le \exp\!\left\{\frac{V_E}{2}\|z\|_1^2\right\}.
\tag{CR16}
\]

The deterministic source mass and the expected rooted mass
satisfy

\[
 \begin{split}
 0\le W_{R,u}&\le C_f b_R R^3,\\
 \mathbb EW_{R,u}
 &=\sum_{x\in W_+}\sum_{y_j>u_j}
       a_{R,u}(y)K_u(x,y)
 \le C_{O,f}\langle u/R\rangle^N
                         \frac{b_R\chi(R)}R .
 \end{split}
\tag{CR17}
\]

The second estimate is precisely the positive reflected
kernel/test estimate DP20--DP24: keep the reflection difference
in the test before taking absolute values, and move the fixed
root difference onto its smooth majorant. It pays
\(\chi(R)/R\), rather than \(\chi(R)\). No pointwise asymptotic
formula for \(G\) or its derivative is used.

To apply CR14 to the outer sum, mix the finite-volume folded
probability spaces over \(u\), with weights
\(|g(u/R)|/(C_gR^3)\), where \(C_gR^3\) bounds their sum.
Add a dummy state with \(W=V=0\) for the missing mass. The mixed
space has the same variance envelope \(V_f\), and CR17 gives

\[
 M_R\le C_M' b_RR^3,\qquad
 B_R\le C_B'\frac{b_R\chi(R)}R.
\tag{CR18}
\]

Constants \(C_M',C_B'\) here concern the deterministic and
rooted masses; they are unrelated to the M0 normalization
constant. Enlarge the deterministic upper bound if necessary.
The tail split in CR14 can then use
\(\ell_R=\log(c_*R^4/\chi(R))\ge1\).
Multiplying by the outer \(Rb_R C_gR^3\), its leading factor
is \(C b_R^2R^3\chi(R)\), which is bounded by M0. Combining
CR10, CR14, CR16, and CR18 proves CR3.

All FK manipulations above take place in finite boxes and with
finite sources. For a fixed finite source list the needed
two-point kernels converge through the local spin expressions
defining \(K\). The variance envelopes are uniform, because
original positive-field moments in free finite boxes are
bounded by the corresponding prescribed infinite-volume
moments. One can then use the full positive kernel sum in
CR17 as an upper bound for each finite source restriction.
Finally pass to Schwartz sources and to the outer Schwartz sum
using the original magnetic envelopes. No nonlocal FK event
is passed through a merely local weak limit.

## 6. Explicit count and derivative budgets

The CR14 factor also has the simpler upper bound

\[
 k!\sum_{r=0}^k\frac{\ell^r}{r!}
   =\mathbb E(\ell+\mathsf E)^k
   \le(\ell+k)^k .
\tag{CR19}
\]

For \(k\ge1\), this follows from Minkowski's inequality and
\(\|\mathsf E\|_k=(k!)^{1/k}\le k\).
The zero-degree factor is one.
Thus, for each fixed \(k\), CR3 is \(O((1+\log R)^k)\);
the displayed formula also controls the constants when the
source count grows.

Every fixed even-source derivative is included. For one such
parameter, Cauchy's formula at radius \(\sqrt{n/V_E}\) gives,
for \(n\ge1\), the right side of CR3 without its exponential,
multiplied by

\[
 n!\left(\frac{eV_E}{n}\right)^{n/2}.
\tag{CR20}
\]

For \(n\) distinct even-source parameters with a common
envelope-variance bound \(V_E\), the multiplier is
\((enV_E)^{n/2}\), as in FS22. Derivatives on a fixed nonzero
compact source domain follow by an enlarged-domain Cauchy
bound. The estimates therefore preserve the complete even
exponential rather than controlling only the zero-background
cubic moment.

Distinct odd profiles are also covered by polarization, with
an explicit elementary budget. For example, put
\(a(y)=\sum_{i=1}^3 b_R
 |f_i(y/R)-f_i(\theta_u y/R)|\).
The same nonnegative expansion used in CR9 bounds the mixed
three-profile insertion by one sixth of the cubic bound built
with \(a\). Its deterministic and rooted masses are the sums
of the three corresponding masses, and its variance envelope
can be taken as
\((\sqrt{V_{f_1}}+\sqrt{V_{f_2}}+\sqrt{V_{f_3}})^2\).
The factor \(1/6\) is the coefficient of the mixed monomial in
the cube. This statement does not require the three tests to
have the same sign.

## 7. A much larger shrinking-source tangent window

Define, with a fixed odd profile \(f\),

\[
 \mathscr F_R^\eta(s,z)
 =Rb_R\sum_u\eta_{R,u}g(u/R)
    \mu[O_u e^{E_{R,u}(z)}
                         \sinh(sA_{R,u}(f))].
\tag{CR21}
\]

Reflection identifies this with the response to
\(e^{E_{R,u}(z)+sA_{R,u}(f)}\). Its derivative at \(s=0\)
is the already paid linear sector. Divide CR3 by
\((2k+1)!\) and sum its Taylor series. Since
\((2k+1)!!/(2k+1)!=1/(2^kk!)\), the generating function is
explicit. For
\(t=2V_f|s|^2<1\),

\[
 \boxed{\begin{split}
 |\mathscr F_R^\eta(s,z)
             -s\,\partial_s\mathscr F_R^\eta(0,z)|
 &\le C e^{V_E\|z\|_1^2/2}|s|
          \left\{\frac{e^{t\ell_R}}{1-t}-1\right\},\\
 |\mathscr F_R^\eta(s,z)|
 &\le C e^{V_E\|z\|_1^2/2}|s|\,
                         \frac{e^{t\ell_R}}{1-t}.
 \end{split}}
\tag{CR22}
\]

Here
\(\sum_{k\ge0}t^k\sum_{r=0}^k\ell^r/r!
 =(1-t)^{-1}e^{t\ell}\).
The uniform coefficient bound gives absolute convergence on
the indicated disc. The actual finite-volume source response
is entire; the disc restriction belongs to this estimate.

Consequently, for any nonzero sequence \(s_R\) with
\(|s_R|^2(1+\log R)\to0\),

\[
 \frac{\mathscr F_R^\eta(s_R,z)}{s_R}
     -\partial_s\mathscr F_R^\eta(0,z)\longrightarrow0
\tag{CR23}
\]

uniformly on fixed compact even-source domains, with every
fixed even-source derivative. This improves FS25's sufficient
window \(s_R=o(R^{-1/2})\) to
\(s_R=o((\log R)^{-1/2})\). The proof here also works for
reflection-odd \(O\) without the extra global spin-flip
restriction used for the ordinary-current envelope in FS25.

At a fixed small nonzero \(s\), CR22 only gives the power
\((c_*R^4/\chi(R))^{\,2V_f|s|^2}\).
For an unrestricted source whose odd profile is \(f\), FS24 is
the value at \(s=1\); CR22 estimates that value only when its
variance constant is small enough to satisfy \(2V_f<1\), and
even then the bound grows with \(R\). No fixed-source
boundedness or vanishing is being inferred from CR23.

## 8. What the logarithm measures, and what remains missing

The derivative scale is paid before the loss occurs:
\(\mathbb EW\) has the dipole factor \(1/R\). The logarithm is
the possible size of the global source variance under the
rare rooted-connection weighting. The argument bounds that
conditional source energy using only its unconditioned
Gaussian-square tail.

That tail information alone cannot remove the logarithm.
For an auxiliary scalar example let \(V=V_f Z^2\), with \(Z\)
standard normal, and let
\(W=M\mathbf1_{\{V\ge t\}}\). CR13 holds with equality, and
\(B/M=\mathbb P(V\ge t)\), but

\[
 \frac{\mathbb E(WV)}{\mathbb EW}\ge t,\qquad
 t=(2+o(1))V_f\log(M/B)
 \quad\hbox{as }t\to\infty .
\tag{CR24}
\]

This is a sharpness example for the probability inputs to
CR14, not an Ising counterexample and not a claim about the
actual rooted FK distribution. A uniform enhanced cubic bound
would need further information about that distribution, or a
signed cancellation that avoids its absolute rooted weight.

The new estimate controls every fixed unrestricted odd-source
coefficient by logarithmic powers, preserves the full even
source and its Gaussian count budget, and sums these bounds
in an explicit shrinking-source regime. It does not identify
a descendant coefficient, prove matching at fixed source,
settle the tensor/core Ward relation, or solve the original
conformal-limit proposition.

## Inputs and provenance

- [DP], DP3--DP24: exact original folding, positive reflected
  kernels, finite local support, and the derivative-scale
  positive kernel/test bound used in CR17.
- [FS], FS5--FS18: positive association of the actual
  disagreement-set law, monotonicity of the agreement
  partition ratio, and the original complex even-source
  envelope. CR6 extends the displayed one-connection
  comparison to increasing minus-FK functionals.
- [FS], FS24--FS28: the exact unrestricted cubic remainder,
  the previous shrinking-source window, and the finite
  counterexample to the tilted disagreement Gaussian rule.
- [CD], CD10--CD11: M0, the susceptibility bounds, and the
  original magnetic moment envelopes.
- Standard \(q=2\) FK monotonicity and independent cluster
  coloring are used only in finite graphs. CR8 and
  CR12--CR14 give the additional moment and tail arguments
  explicitly.

[DP]: rooted-dipole-response.md
[FS]: folded-source-hierarchy.md
[CD]: stress-vector-current-dipole.md

## Fifteenth-batch continuation

[The exact cluster partition estimate](root-conditioned-source-energy.md),
RSE2--RSE5, now supplies an upper bound on **every fixed compact
complex source domain**, without CR22's small-amplitude restriction:
\(\exp(O_K(\sqrt{\log R}))=R^{o(1)}\), including every fixed
mixed source derivative and bounded outer masks. It keeps
\(\prod_C\cosh(t a_C)\) before using Hölder, rather than first
bounding that product by an exponential of the random variance.
This supersedes the former absence of an arbitrary fixed-amplitude
upper bound. The present fixed-order logarithmic hierarchy and
shrinking-source tangent estimates remain valid.

RSE15--RSE23 also remove the entire reflection-odd source in
a slab of width \(L=R^\alpha\), \(0<\alpha<2/3\), from the
complete fixed-amplitude exponential, with error
\(R^{2\alpha-4/3+o(1)}\). The reflection-even source remains
in place. RSE24--RSE25 give an exact rooted partition-ratio
and integrated excess-variance criterion for an \(O(1)\)
upgrade. That criterion is still unproved; neither the
subpolynomial bound nor slab deletion establishes a matching
limit, descendant coefficient or Ward cancellation.

## Sixteenth-batch continuation

[RSG2--RSG6](reflected-source-response-geometry.md) give a uniform
all-frequency bound for the complete imaginary magnetic source
and a real-part-dependent complex tube of width O((log R)^(-1/2)).
Fixed odd-source derivatives keep explicit logarithmic costs;
the earlier cubic and tangent estimates retain their scopes.
[The cylinder transport theorem](cylinder-response-transport.md)
also gives uniform enhanced response for bounded-gradient cylinders.

RSG12--RSG18 reduce the imaginary-sector full odd-source slab
budget to (L^2/chi(R)) times O(sqrt(log R)), retaining the full
even source and stating the derivative costs separately. These
results do not prove a uniform fixed-real-source O(1) bound or
descendant matching; the rooted graph-covariance condition in
RSG22 remains unproved quantitatively.
