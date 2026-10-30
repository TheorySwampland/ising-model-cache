# Whole cluster-environment transport and adaptive local marks

**Fifteenth-batch continuation.** [MPT](merger-palm-transport.md) transfers this static empirical theorem to a specified bias with an explicit entropy or density-moment cost, identifies the exact finite merger head-cluster density, and pays the selected bond deletion by a root-local estimate. The merged cluster's two predecessor environments are controlled only as their source-weighted mixture; the actual merger information budget and extensive geometry response remain unproved.

Date: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch.
Starting main: 72fac8dfd3ce22046613bbb7708529c565556f4f.
The complete [ENTRY.md](../ENTRY.md) was reread.
Status: author derivation using IM, QCM and CIP in the scopes
specified below; not independent review, formal certification
or a priority claim.

[IM](cluster-iic-scalar-identification.md), IM15, identifies
the empirical rooted environment of a source-biased cluster
through a countable cylinder metric. [QCM](quantitative-complete-marks.md)
quantifies each complete mark and deterministic arrays.

This note strengthens the object being compared. A single
random empirical environment measure approaches the rooted
FK IIC law in total variation on an explicit growing window,
and in Wasserstein distance on the entire product space.
The estimates hold simultaneously over a whole bounded
locality class. Therefore a mark can be chosen after seeing
the bond configuration and the selected cluster, provided
the same chosen function is used at all roots in that cluster.

There are two useful consequences: conditional independent
samples of many roots in the same biased cluster have a
product IIC environment law on growing windows, and
cluster-adaptive color-linear fields have a small residual
after retaining each chosen function's own IIC mean.

There is also an exact obstruction. At the original Ising
endpoint the entire empirical environment law has total
variation distance one from the IIC law at every scale.
The topology and the locality restriction cannot be dropped.

## 1. Actual laws, rooted environments and the quantitative input

Use the actual critical free normalized quartic family of
[CIP](compactified-current-projection.md), with
\[
 \mathcal K=[0,\infty],\qquad
 z=\min(g^{1/4},1)\phi\quad(0<g<\infty).
\]
At zero this means the interacting pure-quartic critical
model; at infinity it is the original critical Ising model.
Write \(\mathbb P_g\) for its exact own-sign FK bond law,
\(H_g(y)=E_g[s_0s_y]\), and \(\nu_g\) for its rooted FK IIC
environment law. The spin-unit change leaves the signs
and FK bonds unchanged.

Let \(\Omega=\{0,1\}^{E(\mathbb Z^3)}\), and let \(F_L\)
be all nearest-neighbor edges incident to \(B_L\).
Write \(\pi_L\omega=\omega|_{F_L}\).
These nested finite windows exhaust the edge set, and
\[
 m_L:=|F_L|\le C(L+1)^3,\qquad
 q_L:=|\{0,1\}^{F_L}|=2^{m_L}.
 \tag{CET1}
\]
Adjoining the current stars needed for the radial/FK
kernel only changes the constant in the volume bound.

The sole long-distance input is QCM37 together with its
bounded own-sign tilt and exact same-parameter FK lift:
\[
 \left\|\mathcal L_g(\pi_L\omega,\pi_L\tau_y\omega
                       \mid 0\leftrightarrow y)
                     -\nu_{g,L}\otimes\nu_{g,L}\right\|_{\rm TV}
 \le \epsilon_L(D)
 :=\min\{1,e^{C(L+1)^3}(\log\log D)^{-1/4}\},
 \tag{CET2}
\]
uniformly in \(g\in\mathcal K\) and \(|y|_\infty\ge D\),
provided \(D\ge D_0\) and \(L+2\le c(\log D)^{1/4}\).
Here \(\nu_{g,L}=(\pi_L)_*\nu_g\).
Constants do not depend on \(g\) or the endpoint direction.
The normalized input package CIP35--CIP37 is already
paid in the preceding batch; its proof is not repeated.

For a nonzero nonnegative summable source \(w\), put
\[
 V_{g,w}=E_g\left(\sum_xw_xs_x\right)^2,\qquad
 \chi_{g,w}=V_{g,w}/\|w\|_2^2,\qquad
 W_C=\sum_{x\in C}w_x .
\]
The selected-cluster law and its empirical environment are
\[
 \mathbb Q_{g,w}(d\omega,C)
    =V_{g,w}^{-1}W_C^2\,\mathbb P_g(d\omega),\qquad
 \eta_{C,w}=\frac1{W_C}\sum_{x\in C}w_x\delta_{\tau_x\omega}.
 \tag{CET3}
\]
The notation for \(\mathbb Q\) includes summation over
clusters. Clusters of zero source mass have zero weight.
Every \(\eta_{C,w}\) is a probability measure with countable
support, even if \(w\) has infinite support. Since \(H_g(0)=1\),
\(\chi_{g,w}\ge1\).

The common infrared and own-sign estimates give
\[
 \sum_{|y|_\infty\le D}H_g(y)\le C(1+D)^2.
 \tag{CET4}
\]
These assertions concern the actual critical family, not
arbitrary completion states.

## 2. A collision trace controls every pattern at once

Let \(p_a=\nu_{g,L}(a)\), and
\(\eta_a=(\pi_L)_*\eta_{C,w}(a)\), for
\(a\in\{0,1\}^{F_L}\). Define
\[
 K_L(a,b)
   =\sum_c(\mathbf1_{\{a=c\}}-p_c)
                 (\mathbf1_{\{b=c\}}-p_c)
   =\mathbf1_{\{a=b\}}-p_a-p_b+\sum_cp_c^2 .
 \tag{CET5}
\]
This finite collision kernel has \(|K_L|\le2\) and
\(E_{p\otimes p}K_L=0\). In particular its bound does
not grow with the number of patterns.

Expanding the two empirical sums, exactly as in IM11, yields
\[
 \begin{split}
 E_{\mathbb Q_{g,w}}\sum_a(\eta_a-p_a)^2
 =\frac1{V_{g,w}}\sum_{x,y}w_xw_yH_g(y-x)
 E_g\!\left[
  K_L(\pi_L\tau_x\omega,\pi_L\tau_y\omega)
                      \,\middle|\,x\leftrightarrow y\right].
 \end{split}
 \tag{CET6}
\]
Absolute summability follows from boundedness of \(K_L\)
and \(\sum w_x<\infty\). No independence inside the selected
cluster is assumed.

For \(|x-y|\le D\), use \(|K_L|\le2\),
\(\sum_xw_xw_{x+z}\le\|w\|_2^2\), and CET4.
For the remaining pairs, CET2 gives an error at most
\(4\epsilon_L(D)\); the nonnegative normalized pair weights
sum to one. Therefore
\[
 \boxed{
 E_{\mathbb Q_{g,w}}\sum_a(\eta_a-p_a)^2
 \le C\frac{(1+D)^2}{\chi_{g,w}}+C\epsilon_L(D).}
 \tag{CET7}
\]
This trace estimate has not union-bounded over all cylinder
functions.

By finite-dimensional Cauchy--Schwarz,
\[
 \|\eta_L-\nu_{g,L}\|_{\rm TV}^2
       \le \frac{q_L}{4}\sum_a(\eta_a-p_a)^2.
\]
Consequently, after absorbing \(q_L\) and the current
window cost into one constant,
\[
 \boxed{
 E_{\mathbb Q_{g,w}}
       \|\eta_L-\nu_{g,L}\|_{\rm TV}^2
 \le
 e^{C(L+1)^3}
       \left[\frac{(1+D)^2}{\chi_{g,w}}
                       +(\log\log D)^{-1/4}\right].}
 \tag{CET8}
\]
The right side may always be capped by one.
This controls the supremum over every bounded function
on the entire observed bond window.

## 3. A growing-window empirical total-variation theorem

Set
\[
 T(x)=\log\log\log(e^{e^e}+x),\qquad
 L(x)=\max\{0,\lfloor a_0 T(x)^{1/3}\rfloor\},
 \tag{CET9}
\]
where \(a_0>0\) is one sufficiently small common constant.
For large \(\chi=\chi_{g,w}\), choose \(D=\chi^{1/4}\).
The geometric condition in CET2 is then automatic.
The two terms in CET8 are respectively bounded by
\[
 e^{C(L+1)^3}\chi^{-1/2},
 \qquad
 e^{C(L+1)^3}(\log\log(\chi^{1/4}))^{-1/4}.
\]
Choose \(a_0\) so that, for sufficiently large \(\chi\),
\(C(L+1)^3\le T(\chi)/16\). The second term is then at
most \(Ce^{-T(\chi)/8}\), after increasing the lower
threshold, and the first is smaller. Enlarging constants
handles the remaining range. Thus
\[
 E_{\mathbb Q_{g,w}}
 \|\eta_{L(\chi)}-\nu_{g,L(\chi)}\|_{\rm TV}^2
                         \le Ce^{-T(\chi)/8}.
 \tag{CET10}
\]
In particular, for every fixed \(1\le p<\infty\),
\[
 \boxed{
 \left\|\|\eta_{L(\chi)}-\nu_{g,L(\chi)}\|_{\rm TV}
                    \right\|_{L^p(\mathbb Q_{g,w})}
 \le C_p e^{-b_pT(\chi)},\qquad
 b_p=\frac1{16\max\{p,2\}} .}
 \tag{CET11}
\]
For \(p\le2\), use the second moment; for \(p>2\), use
\(0\le\mathrm{TV}\le1\). The deliberately slack exponent
absorbs bounded-scale and logarithm shifts.

The same \(L(x)\) works for all \(g\in\mathcal K\), all
nonnegative sources in CET3, and every fixed \(p\).
The observation window contains \(O(T(\chi))\) edges.
No regular source profile or selected-cluster walk
mixing hypothesis is required.

This theorem is stronger than a rate for each fixed
cylinder function: the total-variation supremum is taken
inside the random norm. The exponentially many pattern
coordinates cost \(q_L\), not the doubly exponential
number of subsets of the pattern space.

## 4. Transport of the whole environment law

Fix \(\kappa>0\). For distinct environments define
\[
 d_\kappa(\omega,\omega')
   =e^{-\kappa\,\min\{L\ge0:\pi_L\omega\ne\pi_L\omega'\}},
 \qquad d_\kappa(\omega,\omega)=0 .
 \tag{CET12}
\]
This is a bounded ultrametric inducing the usual product
topology on \(\Omega\). Agreement on \(F_L\) gives
\(d_\kappa\le e^{-\kappa(L+1)}\).

For probability measures \(\mu,\nu\) on this compact
space, let \(\mathcal W_\kappa(\mu,\nu)\) be their
one-Wasserstein distance for \(d_\kappa\). Couple their
\(F_L\) patterns maximally, and then use their conditional
outside laws. Matched patterns cost at most
\(e^{-\kappa(L+1)}\), while unmatched ones cost at most one.
Thus
\[
 \mathcal W_\kappa(\mu,\nu)
       \le \|(\pi_L)_*\mu-(\pi_L)_*\nu\|_{\rm TV}
                         +e^{-\kappa(L+1)} .
 \tag{CET13}
\]
This direct coupling inequality is all that is needed.

Combining CET11--CET13 proves
\[
 \boxed{
 \|\mathcal W_\kappa(\eta_{C,w},\nu_g)\|
                          _{L^p(\mathbb Q_{g,w})}
 \le C_{p,\kappa}
      \exp[-c_{p,\kappa}T(\chi_{g,w})^{1/3}].}
 \tag{CET14}
\]
It holds for every fixed \(p\), uniformly in the whole
normalized hardness family. This is a quantitative
transport statement for the complete empirical measure,
not just its countable list of coordinates.

If \(\operatorname{Lip}_{d_\kappa}(f)\le K\), any coupling
gives \(|\mu(f)-\nu(f)|\le K\mathcal W_\kappa(\mu,\nu)\).
Hence
\[
 \sup_{\operatorname{Lip}_{d_\kappa}(f)\le K}
            |\eta_{C,w}(f)-\nu_g(f)|
       \le K\mathcal W_\kappa(\eta_{C,w},\nu_g)
 \tag{CET15}
\]
pathwise. Additive constants in \(f\) are immaterial.

This Lipschitz class is equivalent, up to fixed constants,
to a bounded exponential-locality class. A bounded
\(d_\kappa\)-Lipschitz function is approximated by filling
all bonds outside \(F_L\) with a fixed record, at error
\(Ke^{-\kappa(L+1)}\). Conversely, if bounded cylinder
approximants satisfy
\(\|f-f^{[L]}\|_\infty\le K e^{-\kappa L}\), two records
first differing at radius \(j\ge1\) have
\[
 |f(\omega)-f(\omega')|
       \le2K e^{-\kappa(j-1)}
       =2Ke^\kappa d_\kappa(\omega,\omega').
\]
For \(j=0\), boundedness gives the same conclusion after
enlarging \(K\). Thus QCM's complete coefficients, in
their established common locality range, are included.

## 5. Adaptive selection inside one biased cluster

Let a measurable rule, after observing \((\omega,C)\),
choose a function
\[
 f_{\omega,C}\in\mathcal F_{\kappa,K}
 :=\{f:\|f\|_\infty\le K,\
                  \operatorname{Lip}_{d_\kappa}(f)\le K\}.
\]
The chosen function may also depend on the deterministic
parameter and source. Its IIC mean means the integral
of that chosen function against a fresh environment:
\[
 \nu_g(f_{\omega,C})
   =\int_\Omega f_{\omega,C}(\omega')\,\nu_g(d\omega').
 \tag{CET16}
\]
It is generally a random number. It is not a conditional
expectation of the original environment given the rule.

CET15 holds for every function in the class on every
realization. Therefore, without any independence assumption
on the selection,
\[
 \boxed{
 \|\eta_{C,w}(f_{\omega,C})-\nu_g(f_{\omega,C})\|
                                  _{L^p(\mathbb Q_{g,w})}
 \le C_{p,\kappa,K}
            e^{-c_{p,\kappa}T(\chi_{g,w})^{1/3}} .}
 \tag{CET17}
\]
The supremum over such rules is included in the bound.

For finite-window rules an even larger class is allowed:
one may choose any measurable
\(f_{\omega,C}:\{0,1\}^{F_{L(\chi)}}\to[-1,1]\).
Then the pathwise discrepancy is at most
\(2\|\eta_{L(\chi)}-\nu_{g,L(\chi)}\|_{\rm TV}\),
so CET11 gives the faster \(e^{-b_pT(\chi)}\) rate.
This includes choosing the largest discrepancy among
all functions on the observed window.

The same chosen function must be used at every sampled
root in that cluster. Choosing a separate function after
observing each individual root is not covered. For example,
choosing the indicator of that root's own pattern would
create a systematic selection bias.

The locality condition refers to the function's argument
\(\omega'\). The map \((\omega,C)\mapsto f_{\omega,C}\)
itself may depend on the complete observed bond record.
Additional globally determined cluster-membership labels
are not automatically local functions of \(\omega'\).

## 6. Many sampled roots in the same selected cluster

Given \((\omega,C)\) under \(\mathbb Q_{g,w}\), choose
\(k\) roots independently with replacement, each with
probabilities \(w_x/W_C\), \(x\in C\).
Their rooted environments have conditional law
\(\eta_{C,w}^{\otimes k}\). For any two probability laws,
independent maximal couplings imply
\[
 \|\mu^{\otimes k}-\nu^{\otimes k}\|_{\rm TV}
                    \le k\|\mu-\nu\|_{\rm TV}.
 \tag{CET18}
\]
Apply this to the \(F_{L(\chi)}\) marginals. CET11 gives
\[
 \boxed{
 \left\|\|\eta_{L(\chi)}^{\otimes k}
                   -\nu_{g,L(\chi)}^{\otimes k}\|_{\rm TV}
             \right\|_{L^p(\mathbb Q_{g,w})}
               \le C_p k e^{-b_pT(\chi)} .}
 \tag{CET19}
\]
It also bounds the TV distance of the unconditional
sampled-root law to the same product, by convexity.

Consequently the number of sampled roots may grow.
For example any \(k(\chi)\le e^{b_pT(\chi)/2}\) retains
a vanishing bound on this common growing window.
An analogous complete-environment transport bound
follows by summing \(d_\kappa\) over the \(k\) coordinates:
\[
 \mathcal W_{\sum d_\kappa}
          (\eta_{C,w}^{\otimes k},\nu_g^{\otimes k})
       \le k\mathcal W_\kappa(\eta_{C,w},\nu_g).
 \tag{CET20}
\]

The selected cluster still has the original **squared**
source-mass bias. This experiment is not a \(k\)-source
current law or a claim about environments under an
unproved \(k\)-endpoint conditioning. Its product structure
comes from conditional sampling and the empirical theorem.

## 7. Cluster-adaptive full fields

The empirical bound can be inserted before fair coloring.
For every \(g,R\), choose a bond-measurable assignment
\(C\mapsto f_{\omega,C}^{g,R}\in\mathcal F_{\kappa,K}\).
The choice is made independently of the cluster colors,
but may use the entire bond record and the identity of \(C\).
It is fixed before evaluating a Schwartz test.

For the reference nonnegative bump \(f_0\) used in QCM,
let \(V_{R,g}^s=E(\sum_xf_0(x/R)s_x)^2\).
Define the two fields and their residual by
\[
 \begin{split}
 \mathcal Z_{R,g}(u)
   &=(V_{R,g}^s)^{-1/2}
       \sum_x u(x/R)s_x f_{\omega,C(x)}^{g,R}(\tau_x\omega),\\
 \mathcal A_{R,g}(u)
   &=(V_{R,g}^s)^{-1/2}
       \sum_x u(x/R)s_x\nu_g(f_{\omega,C(x)}^{g,R}),\\
 \mathcal E_{R,g}&=\mathcal Z_{R,g}-\mathcal A_{R,g}.
 \end{split}
 \tag{CET21}
\]
The comparison field retains a possibly random coefficient
for each cluster. It is not asserted to be a deterministic
multiple of the sign field.

### 7.1 A source-normalized finite-budget estimate

First let \(w\ge0\). Conditional fair coloring gives exactly
\[
 E\left|
 (V_{R,g}^s)^{-1/2}
 \sum_C\varepsilon_C W_C
       [\eta_{C,w}(f_{\omega,C})-\nu_g(f_{\omega,C})]
       \right|^2
 =\frac{V_{g,w}}{V_{R,g}^s}
 E_{\mathbb Q_{g,w}}
       |\eta_{C,w}(f_{\omega,C})-\nu_g(f_{\omega,C})|^2 .
 \tag{CET22}
\]
Use CET13 and the nonasymptotic CET8 inside the expectation,
rather than assuming that every individual source has
large susceptibility. This bounds the right side by
\[
 C_{\kappa,K}\left\{
   e^{C(L+1)^3}
       \left[\frac{\|w\|_2^2(1+D)^2}{V_{R,g}^s}
        +(\log\log D)^{-1/4}\frac{V_{g,w}}{V_{R,g}^s}\right]
       +e^{-2\kappa(L+1)}
                       \frac{V_{g,w}}{V_{R,g}^s}
                     \right\}.
 \tag{CET23}
\]
This step is what permits uniform Schwartz source bounds.

For a signed test \(u\), apply CET23 to
\(w_x=u(x/R)^+\) and \(w_x=u(x/R)^-\), then use
Minkowski. The same chosen cluster functions occur in
both applications; no new selection independence is needed.
The common translated-cube comparison and coarse lower
bound used in QCM39 give
\[
 \|w\|_2^2\le C R^3 S_4(u)^2,\qquad
 V_{R,g}^s\ge cR^4,\qquad
 V_{g,w}\le C S_4(u)^2V_{R,g}^s,
 \quad S_4(u)=\sup_x(1+|x|)^4|u(x)|.
 \tag{CET24}
\]
Choose \(D=R^{1/4}\) and \(L=\lfloor a_1T(R)^{1/3}\rfloor\),
with \(a_1>0\) sufficiently small. Equations CET23--CET24
give, uniformly over all the assignments in CET21,
\[
 \boxed{
 \|\mathcal E_{R,g}(u)\|_2
       \le C_{\kappa,K}S_4(u)
                     e^{-c_{\kappa,K}T(R)^{1/3}} .}
 \tag{CET25}
\]
Constants are enlarged on bounded ranges of real \(R\).

### 7.2 Gaussian envelopes, complete fields and sources

Every cluster coefficient in \(\mathcal Z_{R,g}(u)\)
or \(\mathcal A_{R,g}(u)\) has absolute value at most
\(K\sum_{x\in C}|u(x/R)|/\sqrt{V_{R,g}^s}\).
Conditional products of coshes are therefore bounded
by those of the ordinary own-sign positive source with
weights \(K|u(x/R)|\). The common GHS/current-ratio
source estimate used in QCM27 gives
\[
 \|\mathcal Z_{R,g}(u)\|_{\psi_2}
       +\|\mathcal A_{R,g}(u)\|_{\psi_2}
                          \le C_K S_4(u).
 \tag{CET26}
\]
The selection remains color-zero, so this estimate is
unaffected by its bond dependence.

Interpolate CET25 with the common Gaussian envelope
for every fixed \(p\). Sum the Hermite modes using GT19,
\(S_4(e_\gamma)\le C(1+|\gamma|)^3\).
With the convention
\(\|X\|_{-s}^2=\sum_\gamma(1+|\gamma|)^{-2s}
                 |X(e_\gamma)|^2\), the multiplicity
at order \(m\) is \(O((m+1)^2)\). The envelope sums
at \(s=19/4\), and the residual sums at \(s=5\).
Thus
\[
 \boxed{\begin{split}
 &\sup_{g,\ {\rm assignments}}
      \|\mathcal E_{R,g}\|_{L^p(H_{-5})}
           \le C_{p,\kappa,K}e^{-c_{p,\kappa,K}T(R)^{1/3}},\\
 &\sup_{R,g,\ {\rm assignments}}
  \left[E e^{\|\mathcal Z_{R,g}\|_{-19/4}^2/B^2}
       +E e^{\|\mathcal A_{R,g}\|_{-19/4}^2/B^2}\right]\le4 .
 \end{split}}
 \tag{CET27}
\]
These bounds hold at every real radius, hence every real
mesh, and arbitrary moving normalized hardness.

For a fixed finite family of Schwartz sources and bounded
complex coefficients, write \(U_R\) and \(V_R\) for their
linear combinations evaluated on \(\mathcal Z\) and
\(\mathcal A\). The elementary inequality
\[
 |e^u-e^v|\le |u-v|
                 (e^{\operatorname{Re}u}+e^{\operatorname{Re}v})
\]
together with CET25--CET26 proves
\[
 |Ee^{U_R}-Ee^{V_R}|
          \le C e^{-cT(R)^{1/3}} .
 \tag{CET28}
\]
The bound is uniform on bounded Schwartz source sets
and compact complex coefficient sets. A slightly larger
polydisc and Cauchy's formula give all fixed derivatives
and mixed moments.

For real magnetic sources, fair coloring centers both
source variables, so Jensen bounds both denominators
below by one. The same calculation gives
\[
 \|\mathbb P_g^{U_R}-\mathbb P_g^{V_R}\|_{\rm TV}
       +|\log Ee^{U_R}-\log Ee^{V_R}|
                   \le C e^{-cT(R)^{1/3}} .
 \tag{CET29}
\]
These are two reweightings of the same complete bond/color
law. No field-law total-variation assertion is inferred.

This theorem allows an adaptive choice of a local response
coefficient for each cluster, but it does not identify the
resulting random IIC mean with a deterministic number.
Controlling that remaining coefficient is a different
question.

## 8. Why entire-environment TV is impossible even for Ising

The following obstruction concerns the original Ising
endpoint and needs only its exact finite-energy FK
probabilities and IM's already identified FK IIC limit.

Write \(p=1-e^{-2\beta_I}\) and \(q=p/(2-p)>0\).
In ordinary FK-Ising, an edge's conditional open
probability is \(p\) if its endpoints are connected
without it and \(q\) otherwise. After conditioning on
\(0\leftrightarrow y\), opening an edge cannot destroy
that event. Its conditional open probability is therefore
still at least \(q\), possibly one.

For distinct edges \(e_1,\ldots,e_n\), repeated conditioning
gives
\[
 \mathbb P_I(\omega_{e_1}=\cdots=\omega_{e_n}=0
                   \mid0\leftrightarrow y)\le(1-q)^n .
 \tag{CET30}
\]
The bound passes to the IIC on each fixed finite cylinder.
Any deterministic environment with infinitely many closed
edges consequently has zero \(\nu_I\)-mass.

Now fix a deterministic environment with only finitely
many closed edges. Choose arbitrarily many disjoint
unit plaquettes on which every edge is open. Pick one
distinguished edge in each. Conditional on the other
three edges being open, the distinguished edge already
has a connecting alternate path. Changing it does not
change \(0\leftrightarrow y\), and its conditional open
probability is exactly \(p\).

Condition on all nondistinguished edges. On the event
that those alternate paths are open, the distinguished
edges have product Bernoulli-\(p\) law: every one of their
single-edge conditional probabilities is the same \(p\),
independently of the other distinguished edges. Thus
\[
 \mathbb P_I(\hbox{all four edges open on each of }n
                    \hbox{ chosen plaquettes}
                    \mid0\leftrightarrow y)\le p^n .
 \tag{CET31}
\]
Again the bound passes to the IIC on finite cylinders.
The fixed environment has zero mass. The two cases
exhaust all deterministic environments, proving that
\(\nu_I\) is nonatomic.

For every actual sample \((\omega,C)\), the empirical law
\(\eta_{C,w}\) is supported on the countable set
\(\{\tau_x\omega:x\in C,\ w_x>0\}\).
That set has zero \(\nu_I\)-mass. Hence, pointwise,
\[
 \boxed{
       \|\eta_{C,w}-\nu_I\|_{\rm TV}=1 .}
 \tag{CET32}
\]
This holds for every nonzero nonnegative summable source,
including every finite observation scale.

CET32 does not contradict CET11 or CET14: the finite
window grows slowly, while the product metric discounts
arbitrarily remote disagreements. It also shows why
adaptive selection over all bounded measurable functions
is impossible. Selecting the indicator of the observed
countable support gives discrepancy one. Such a function
has no common locality modulus.

No corresponding atomlessness theorem for every soft
parameter is needed here. The Ising endpoint already
rules out a whole-family upgrade to full TV.

## 9. Scope and continuation

The new object is the random environment measure of a
cluster under the **static squared-source-mass bias**.
It gives growing-window TV, full-product-space transport,
simultaneous adaptive marks, many conditionally sampled
roots, and color-linear fields with cluster-adaptive
coefficients. All randomness and normalizers are retained.

It does not identify GCR's thermal merger-response law
with this static bias. A merger law also records an
opening arrow and a response weight, and its velocity
need not lie in a uniformly local mark class. Therefore
CET14--CET29 do not by themselves bound the
response-weighted two-cluster covariance in GCR39.

The adaptive comparison field contains the actual random
numbers \(\nu_g(f_{\omega,C}^{g,R})\). The theorem removes
the root-environment fluctuation within each chosen
function; it does not erase fluctuations of the chosen
functions' IIC means or construct a common critical law.

The original fixed-power, non-Gaussian conformal limit
and the homogeneous infrared scale construction remain
open.

### Inputs and derivation record

- [IM](cluster-iic-scalar-identification.md), IM5--IM15:
  the exact squared-source-mass empirical identities and
  the previous countable-cylinder environment law.
  These sections were read for the new trace calculation.
- [QCM](quantitative-complete-marks.md), QCM37--QCM40:
  the common growing-window current/FK product estimate,
  sign-kernel normalization, coarse \(R^4\) variance
  lower bound and source envelopes. Its preceding
  finite-window proof remains an inherited author input.
- [CIP](compactified-current-projection.md), CIP35--CIP39:
  the normalized whole-family quantitative input package.
  No new reflection or splitting theorem is asserted here.
- [GT](global-completion-transport.md), GT19, and QCM27--QCM33:
  the Hermite summation and complete-source mechanism,
  now applied after the adaptive pathwise estimate.
- [GCR](geometric-cluster-response.md), Section 7:
  the ordinary FK-Ising one-edge probabilities used in
  CET30--CET31. The connection conditioning and
  nonatomicity argument are written above.
- The collision trace, adaptive empirical and field
  consequences, growing root-sampling experiment and
  exact entire-TV obstruction are derived in this note.
