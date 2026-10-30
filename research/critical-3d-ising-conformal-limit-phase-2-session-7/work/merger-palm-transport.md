# The merger law as a density on static source-biased clusters

**Seventeenth-batch continuation.** [TMM](thermal-merger-moments.md) supplies an unconditional finite-Ising Gaussian thermal-merger source bound for every positive pair direction and every representing positive flow. The head density itself remains uncontrolled; the new source argument removes its moment hypothesis from endpoint decorated-source transport, while retaining the predecessor information budget and the amplified response conditions.

**Sixteenth-batch continuation.** [TMT](two-sided-merger-transport.md) adds the exact mass-weighted predecessor density, which pays the two component errors under a tail information budget. A head density moment separately transfers ordinary Gaussian envelopes to the two-uniform-color response source, allowing conditional entire-source transport of marks on both clusters. Actual density budgets, velocity decorrelation and thermal amplification remain unpaid.

Date: 2026-10-30 UTC. Fifteenth exploration batch.
Pinned main: 63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations from the stated GCR and CET inputs;
not independent review or a claim to solve the conformal-limit problem.

[GCR](geometric-cluster-response.md) represents the complete
response by a positive law of cluster-merging arrows.
[CET](cluster-environment-transport.md) controls empirical
environments under a different, static squared-mass bias.
This note identifies their exact finite Radon--Nikodym
density after opening the selected arrow.

The density gives a concrete finite convex information cost.
A sub-triple-logarithmic relative-entropy budget would transfer
CET's growing-window concentration to this response bias.
A modest fixed-order density moment retains CET's faster
product-space transport rate. Neither budget is presently
proved for the actual critical merger flow.

A separate deterministic estimate pays the change of one
bond, averaged over roots in the merged cluster. Consequently
the same conditional theorem controls the source-weighted
mixture of the two pre-merger environments. It does not
separate those two environments or control the thermal
amplification in the geometric response.

## 1. The exact head-cluster density

Fix one of GCR's finite connected free graphs and a
nonnegative nonzero source \(w\). Work at an actual
parameter point in the small-softness interval where
GCR1--GCR6 supplies a common feasible pair \((J_A,J_B)\):
\[
 \operatorname{div}J_B=\pi(B-E_\pi B),\qquad
 \operatorname{div}J_A=\pi(A-E_\pi A),\qquad
 J_B\ge0,\qquad |J_A|\le\Lambda J_B .
 \tag{MPT1}
\]
Here \(\pi\) is the complete annealed FK law. It has full
support. No conditional lattice condition for a soft FK
measure is assumed.

For a bond configuration \(\eta\), let \(C\) range over its
clusters and put \(M_C=\sum_{x\in C}w_x\),
\(W=E_\pi\sum_C M_C^2\). The static probability law is
\(\mathbb Q(d\eta,C)=M_C^2\pi(d\eta)/W\), omitting zero-mass
clusters.

A bridge \(e\) of \(C\) is an open edge whose deletion
splits \(C\) into two components \(C_e^-,C_e^+\).
Write \(a_e=\sum_{C_e^-}w\), \(d_e=\sum_{C_e^+}w\);
their order is immaterial. Let \(\eta^{e,0}\) be the
closed-edge predecessor. Define
\[
 j_B^\uparrow(\eta,e)
   =\frac{J_B(\eta^{e,0},e)}{\pi(\eta)},\qquad
 \ell_C(\eta)
   =\sum_{e\in\operatorname{Br}(C)}
        \frac{2a_ed_e}{M_C^2}\,j_B^\uparrow(\eta,e).
 \tag{MPT2}
\]
A term with \(a_ed_e=0\) contributes zero. The sum is finite.
This formula uses the actual chosen positive flow, including
all orders of the soft action.

Let \(\Theta=\operatorname{Cov}_\pi(\sum_C M_C^2,B)>0\)
and \(\Gamma=\Theta/W\), as in GCR9. The head map sends
a merger arrow \(\xi=(\omega,e)\) to its open configuration
\(\eta=\omega^{e,1}\) and merged cluster \(C\).
It is a bijection between merger arrows and triples
\((\eta,C,e)\) with \(e\) a source-bearing bridge. Then
\[
 E_{\mathbb Q}\ell_C
   =\frac1W\sum_\xi 2a_\xi d_\xi J_B(\xi)=\Gamma,
 \qquad
 \boxed{\frac{d\mathbb M^\uparrow}{d\mathbb Q}
                =D:=\frac{\ell_C}{\Gamma}.}
 \tag{MPT3}
\]
Here \(\mathbb M^\uparrow\) is the head-cluster marginal
of GCR's actual merger law \(\mathbb M\).
This is an identity, not an assertion that \(D\) is small,
bounded uniformly in the graph, or close to one.

For \(\ell_C>0\), the conditional selected-bridge kernel is
\[
 K(e\mid\eta,C)
   =\frac{2a_ed_e\,j_B^\uparrow(\eta,e)}
                  {M_C^2\ell_C(\eta)} .
 \tag{MPT4}
\]
Choose any probability kernel on a dummy extra symbol
where \(\ell_C=0\). That region has zero merger probability.
Under \(\widehat{\mathbb Q}=\mathbb Q K\), the full
head-and-bridge experiment has density \(D\):
\[
 E_{\mathbb M}F(\omega,e)
  =E_{\mathbb Q}\left[
     D\sum_eK(e\mid\eta,C)F(\eta^{e,0},e)\right].
 \tag{MPT5}
\]
In particular the extra bridge selection costs no further
relative entropy when the same kernel is used on both sides.
The reference kernel can depend on the whole graph and flow.

### An explicit information cost and its optimization

Define
\[
 h(J_B)=E_{\mathbb Q}[D\log D],\qquad
 A_q(J_B)=\|D\|_{L^q(\mathbb Q)},\quad 1<q<\infty ,
 \tag{MPT6}
\]
using \(0\log0=0\). The source, law, \(W\), \(\Theta\)
and \(\Gamma\) are fixed in this definition.

On GCR24's common-flow polytope, \(D\) is linear in
\(J_B\). Thus \(h\), \(A_q\), and \(A_q^q\) are convex
functions of the flow. They are continuous on that finite
compact polytope, including points with zero density.
Consequently
\[
 \min_{(J_A,J_B)\in\mathcal F_{A,B}}h(J_B),
 \qquad
 \min_{(J_A,J_B)\in\mathcal F_{A,B}}A_q(J_B)
 \tag{MPT7}
\]
are attained finite convex certificates. Optimizing keeps
the same \(J_A,J_B\) feasible for every source observable;
it does not discard the bounded-velocity constraint.
The flow may be selected for the chosen reference source.
No asymptotically small certificate value is established.

### The canonical Ising interpretation

At the Ising endpoint use GCR28--GCR32's ordinary FK
heatbath flow. Write \(p=1-e^{-2\beta}\) and
\(q_\beta=p/(2-p)\). For an open bridge, the conditional
open probability given the other bonds is \(q_\beta\).
With \(u_B=\mathcal H^{-1}(B-EB)\), the finite identity is
\[
 j_B^\uparrow(\eta,e)
   =(1-q_\beta)\Delta_eu_B(\eta^{e,0}),\qquad
 \ell_C
   =(1-q_\beta)\sum_{e\in\operatorname{Br}(C)}
        \frac{2a_ed_e}{M_C^2}\Delta_eu_B .
 \tag{MPT8}
\]
Indeed GCR30 gives
\(J_B=\pi_{-e}p_e(1-p_e)\Delta_eu_B\), while
\(\pi(\eta)=\pi_{-e}p_e\). The gradient in MPT8 is
nonnegative. By GCR31 it equals the thermal coefficient
times the integrated expected disagreement count
started across this arrow.

Thus the new density is a weighted bridge activity
multiplied by a disagreement-time cost. The formula
pinpoints the dynamical quantity absent from static IIC
estimates. It does not bound that time cost.

## 2. A self-contained change-of-bias estimate

The following elementary estimate is useful because a
second-moment concentration bound alone permits large
changes under an uncontrolled bias.

Let \(P\ll Q\) have density \(D\) and finite entropy
\(h=E_QD\log D\). For \(0\le Z\le1\) with \(E_QZ\le\epsilon\),
define
\[
 \mathcal U(h,\epsilon)
  =\min\left\{1,\inf_{t>0}
       \frac{h+\log[1+(e^t-1)\epsilon]}{t}\right\}.
 \tag{MPT9}
\]
Set \(\mathcal U(h,0)=0\); absolute continuity then gives
\(Z=0\) also under \(P\).
The exponential tilt \(dQ_t=e^{tZ}dQ/E_Qe^{tZ}\)
has nonnegative relative entropy from \(P\).
Also convexity on \([0,1]\) gives
\(e^{tZ}\le1+(e^t-1)Z\).
These two facts prove
\[
 E_PZ\le\mathcal U(h,\epsilon),\qquad
 \mathcal U(h,\epsilon)
 \le\min\left\{1,\frac{2h+2\sqrt\epsilon}{\log(1/\epsilon)}\right\}
          \quad(0<\epsilon<1).
 \tag{MPT10}
\]
The second bound uses \(t=\frac12\log(1/\epsilon)\).
The full infimum remains useful when \(\epsilon\) is not small.

Apply this with \(Z=X^2\), where \(0\le X\le1\)
and \(E_QX^2\le\epsilon\). For \(1\le p<\infty\),
\[
 \boxed{\|X\|_{L^p(P)}
       \le\mathcal U(h,\epsilon)^{1/\max\{p,2\}}.}
 \tag{MPT11}
\]
For \(p\le2\), use monotonicity of probability norms;
for \(p\ge2\), use \(X^p\le X^2\).

If \(A_q=\|D\|_q\), Holder gives the alternative
\[
 \boxed{\|X\|_{L^p(P)}
       \le A_q^{1/p}
           \epsilon^{\,\min\{1/2,\,1/(pq')\}},
      \qquad q'=\frac q{q-1}.}
 \tag{MPT12}
\]
When \(pq'\ge2\), use \(E_QX^{pq'}\le E_QX^2\);
when \(pq'\le2\), use
\(E_QX^{pq'}\le(E_QX^2)^{pq'/2}\).
These arguments work on arbitrary probability spaces
and require no independence of the density and error.

## 3. Transfer of the growing-window empirical theorem

First work directly with CET's infinite-volume critical
static law \(\mathbb Q_{g,w}\), for any member of its
actual normalized family and any nonnegative summable
source. Let \(P\ll\mathbb Q_{g,w}\) be an arbitrary biased
selected-cluster law. Put
\[
 \chi=\frac{V_{g,w}}{\|w\|_2^2},\quad
 T=T(\chi)=\log\log\log(e^{e^e}+\chi),\quad
 L=\lfloor a_0T^{1/3}\rfloor,\quad
 X=\|\eta_{C,w,L}-\nu_{g,L}\|_{\rm TV}.
 \tag{MPT13}
\]
Use CET's sufficiently small common \(a_0>0\).
Its collision estimate proves
\[
 E_{\mathbb Q_{g,w}}X^2\le e_\chi,\qquad
 e_\chi:=\min\{1,Ce^{-T/8}\}.
 \tag{MPT14}
\]
Here and below asymptotic inequalities concern sufficiently
large \(\chi\); bounded scales are covered by the trivial
distance bound.

With \(h=D(P\|\mathbb Q_{g,w})\), MPT11 gives
\[
 \|X\|_{L^p(P)}
       \le\mathcal U(h,e_\chi)^{1/\max\{p,2\}}
       \le C_p
         \left[\frac{h+e^{-cT}}{T}\right]^{1/\max\{p,2\}},
 \tag{MPT15}
\]
with the right side capped harmlessly by one.
No uniform norm bound on the density has been assumed.
In particular \(h=o(T)\) is sufficient for every fixed
finite-\(p\) growing-window TV conclusion.

The product-space metric \(d_\kappa\) and transport
distance \(\mathcal W_\kappa\) are those of CET12.
Its deterministic finite-window coupling gives
\[
 \boxed{
 \|\mathcal W_\kappa(\eta_{C,w},\nu_g)\|_{L^p(P)}
   \le\mathcal U(h,e_\chi)^{1/\max\{p,2\}}
             +e^{-\kappa(L+1)} .}
 \tag{MPT16}
\]
A fixed entropy budget typically yields only a power
of \(1/T\) by this argument. It should not be reported
as retaining CET's stretched-exponential rate.

A fixed-order density-moment budget is stronger here.
If, for one fixed \(q>1\),
\[
 A_q\le \exp(aT),\qquad 0\le a<\frac1{8q'},
 \tag{MPT17}
\]
then MPT12 at \(p=2\) gives
\(\|X\|_{L^2(P)}\le C e^{-cT}\).
Boundedness upgrades this to every fixed finite \(p\),
with a \(p\)-dependent exponent. Consequently MPT16
retains the original form
\(C_{p,\kappa}e^{-c_{p,\kappa}T^{1/3}}\).
This allows density moments growing as a small power
of \(\log\log\chi\); it does not require \(D\to1\).

## 4. Deleting the selected bond costs only a root-local error

The head-cluster empirical measure uses the opened
configuration \(\eta\). To compare with its predecessor,
keep the same vertex set \(C\), delete its selected
bridge \(e\), and put
\[
 \eta_{C,w}^{\,e,0}
      =\frac1{M_C}\sum_{x\in C}w_x\delta_{\tau_x\eta^{e,0}},
 \qquad
 Y_C=\min\left\{1,\frac{C_\kappa\|w\|_\infty}{M_C}\right\}.
 \tag{MPT18}
\]
Couple the two empirical measures using the same root.
The two translated environments differ at one edge.
Their distance is at most
\(e^{-\kappa\,\operatorname{dist}_\infty(x,e)}\).
The sum of this kernel over all lattice roots is a
finite constant depending only on \(\kappa\). Therefore,
pathwise and uniformly over any adaptive choice of \(e\),
\[
 \mathcal W_\kappa(\eta_{C,w},\eta_{C,w}^{\,e,0})
        \le Y_C,\qquad
 E_{\mathbb Q}Y_C
        \le \rho_w:=
          \min\left\{1,
             \frac{C_\kappa\|w\|_\infty\|w\|_1}{W}\right\}.
 \tag{MPT19}
\]
The second estimate uses only
\(\sum_C M_C=\|w\|_1\):
\(M_C^2Y_C\le C_\kappa\|w\|_\infty M_C\).
It holds on every finite graph and under the infinite
static law. No typical cluster-size estimate is used.

There is also a finite-window version: replace
\(C_\kappa\) by \(C(L+1)^3\), since only roots within
distance \(L\) of \(e\) can see its deletion.
More generally \(k\) adaptively chosen deleted edges
cost at most \(kC_\kappa\|w\|_\infty/M_C\), capped by one,
while keeping the original root set and weights.

Let \(C_e^-,C_e^+\) be the predecessor clusters. The
combined empirical measure has the exact decomposition
\[
 \eta_{C,w}^{\,e,0}
    =\frac{a_e}{M_C}\eta_{C_e^-,w}^{\,e,0}
      +\frac{d_e}{M_C}\eta_{C_e^+,w}^{\,e,0}.
 \tag{MPT20}
\]
Thus this transport estimate controls a weighted mixture,
not the two summands individually.

Under the full biased law \(P K\), apply MPT10 directly
to \(Y_C\), using its first moment. With the same entropy
\(h\), the triangle inequality yields
\[
 \boxed{
 \|\mathcal W_\kappa(\eta_{C,w}^{\,e,0},\nu_g)\|_{L^p(PK)}
 \le
  \mathcal U(h,e_\chi)^{1/\max\{p,2\}}
  +e^{-\kappa(L+1)}
  +\mathcal U(h,\rho_w)^{1/p}.}
 \tag{MPT21}
\]
A fixed-order density bound instead gives
\(\|Y_C\|_{L^p(PK)}
 \le A_q^{1/p}\rho_w^{1/(pq')}\).
The arbitrary bridge kernel does not enter these costs.

For the fixed reference bump \(w_{R,x}=f_0(x/R)\),
take \(f_0\in C_c^\infty\), nonnegative and nonzero.
CIP's uniform actual-critical estimates give
\[
 \|w_R\|_\infty\le C,\quad \|w_R\|_1\le CR^3,\quad
 W_R\ge cR^4,\quad \chi_R\ge cR,
 \qquad \rho_{w_R}\le C_\kappa/R.
 \tag{MPT22}
\]
Hence the entropy scale for paying one deleted bond is
\(\log R\), much larger than the triple logarithm needed
for the growing-window empirical theorem. A budget
\(h_R=o(T(R))\) pays both costs. Under MPT17 the deletion
cost is smaller than the retained CET transport rate.

## 5. Applying the estimate without inventing an infinite flow

MPT3--MPT8 are finite identities. To use MPT21 for
GCR's actual flow, keep the graph exhaustion explicit.

Fix an actual critical parameter \(g\) in GCR's
small-softness range, including the Ising endpoint,
a source radius \(R\), and the compactly supported reference bump.
For a finite free box \(G\), extend missing bonds by
closed bonds when recording local patterns. Use
\(\mathbb Q_{G,R}\), \(D_{G,R}\) and \(h_{G,R}\) as above.
No thermodynamic limit of \(D_{G,R}\), \(\Gamma_{G,R}\),
the flow, or the merger law is assumed.

For each fixed observation window, the finite collision
trace in CET6 has the same exact expansion in the graph.
A term involving a local bond function \(F\) satisfies
\[
 E_{\pi_G}[\mathbf1_{\{x\leftrightarrow y\}}F]
      =E_{\text{spin--bond},G}[s_xs_yF].
 \tag{MPT23}
\]
This follows by conditional fair coloring.
For compactly supported \(w_R\), its pair sum is finite,
and the right side is a bounded local spin--bond observable.
The canonical free-state convergence therefore passes
that collision trace to the infinite-volume value.
Cauchy--Schwarz in the finite pattern coordinates then
gives the same limiting upper bound as CET8.
There is no need to assert convergence of the nonlinear
empirical TV variable itself.

In particular, for the growing window selected after
fixing \(R\), its finite second-moment error obeys
\[
 \limsup_{G\uparrow\mathbb Z^3}
       E_{\mathbb Q_{G,R}}X_{G,R}^2
       \le C e^{-cT(R)},\qquad
 \limsup_G\rho_{G,R}\le C_\kappa/R.
 \tag{MPT24}
\]
The constants are uniform in the actual normalized family
at the infinite-volume stage, by CET and CIP.
This does not assert a uniform finite-box convergence rate.

For any feasible sequence of common flows, define
\(h_R=\limsup_G h_{G,R}\).
If \(h_R=o(T(R))\), MPT21 and MPT24 imply
\[
 \lim_{R\to\infty}\limsup_{G\uparrow\mathbb Z^3}
 \|\mathcal W_\kappa(
       \eta_{C,w_R}^{\,e,0},\nu_g)\|_{L^p(\mathbb M_{G,R})}
       =0 .
 \tag{MPT25}
\]
The analogous fixed-order density condition gives the
faster rate described after MPT17, with the constants
from MPT24. At a fixed parameter, one may use the entropy
minimizers MPT7 whenever their limsup pays this condition.

**The actual entropy/density hypothesis in MPT25 is not
proved.** It is a specific estimate on the complete finite
merger flow. The formula neither presumes an infinite
Poisson inverse nor promotes a static estimate into a
response estimate without accounting for the density.

For a critical-path integral, all statements remain
available as finite pointwise inequalities. A separate
integrable, sufficiently small budget after multiplication
by the actual response factor is needed before applying
GF's ordered integral limit. Pointwise convergence in
MPT25 alone does not supply that budget.

## 6. What is transferred, and what remains outside the result

The transport bounds are simultaneous over the bounded
Lipschitz class. After observing the full head-and-bridge
record, one may choose a measurable function \(f\) with a
common \(d_\kappa\)-Lipschitz constant \(K\). The same
selected function is used at every root in the mixture.
Its possibly random fresh-IIC expectation is retained:
\[
 \left|\eta_{C,w}^{\,e,0}(f)-\nu_g(f)\right|
       \le K\mathcal W_\kappa(\eta_{C,w}^{\,e,0},\nu_g).
 \tag{MPT26}
\]
No selection independence is required. Multiplication by
the bounded GCR velocity \(r\) costs at most \(\Lambda\);
multiplication by \(r-E_{\mathbb M}r\) costs at most
\(2\Lambda\). This pays response-biased local-mark
replacement when the corresponding density budget is paid.

For a deterministic Lipschitz functional \(F\) of the
empirical probability measure,
\[
 |\operatorname{Cov}_{\mathbb M}
          (r,F(\eta_{C,w}^{\,e,0}))|
 \le2\Lambda\,\operatorname{Lip}(F)\,
       E_{\mathbb M}\mathcal W_\kappa(
                       \eta_{C,w}^{\,e,0},\nu_g).
 \tag{MPT27}
\]
Subtract \(F(\nu_g)\) inside the covariance to prove it.
If \(F\) is selected adaptively, its value at \(\nu_g\)
can be random; the covariance with that random value
must remain, exactly as CET retains adaptive IIC means.

Conditional on the full record, independent weighted
roots from the merged cluster have environment law
\((\eta_{C,w}^{\,e,0})^{\otimes k}\).
The product coupling gives distance at most \(k\) times
the one-root transport cost, for the sum product metric.
The finite-window TV version uses its corresponding
one-root cost. This remains an experiment under a
specified response bias, not a multisource-current theorem.

### The two-sided gap is real

Convergence of a weighted mixture to \(\nu_g\) does not
force either constituent to converge to \(\nu_g\).
For any two probability measures \(\nu_1,\nu_2\), with
\(\nu=(\nu_1+\nu_2)/2\), their half-and-half mixture
equals \(\nu\) exactly while both constituents can stay
a fixed positive distance from it.
For a real test \(f\), the exact splitting identity is
\[
 \alpha(u-m)^2+(1-\alpha)(v-m)^2
   =[\alpha u+(1-\alpha)v-m]^2
       +\alpha(1-\alpha)(u-v)^2 .
 \tag{MPT28}
\]
The first term is the controlled mixture error; the
nonnegative between-component term is an additional
quantity. In the merger setting \(\alpha=a_e/M_C\).
The identity shows why even a well-controlled density
does not erase the distinction between two source-bearing
clusters.

Moreover GCR's \(\widehat{\mathsf D}\) and entire
two-uniform-color experiment depend on cluster masses
and on the rest of the cluster partition. They have not
been represented as bounded Lipschitz functionals of
the single empirical environment measure. MPT27 is
therefore not a proof of their required covariance bound.
The actual thermal multiplier \(\Gamma\) and the
critical/calibration slope mismatch also remain.

### Why some control of the density is necessary

The entropy scale cannot be improved using the static
second moment alone. Let \(Q_n\{Z=1\}=\epsilon_n\),
\(Q_n\{Z=0\}=1-\epsilon_n\), with \(\epsilon_n\downarrow0\).
Bias completely onto the rare event: \(P_n\{Z=1\}=1\).
Then
\[
 E_{Q_n}Z^2=\epsilon_n,\qquad
 E_{P_n}Z=1,\qquad
 D(P_n\|Q_n)=\log(1/\epsilon_n),\qquad
 \left\|\frac{dP_n}{dQ_n}\right\|_q
                      =\epsilon_n^{-1/q'} .
 \tag{MPT29}
\]
This is an information-theoretic obstruction to a
deduction from CET alone, not an Ising counterexample.
For CET's window error \(\epsilon_n\asymp e^{-cT}\),
entropy of order \(T\) can destroy all concentration.
The order in MPT15 and the density-moment exponent in
MPT17 are consequently meaningful, even though neither
budget has been verified for the physical merger flow.

### A finite actual-flow illustration

Use GCR's free path on three vertices with source
\((1,2,1)\), at the Ising endpoint and
\(q_\beta=\tanh\beta=1/2\). This is a finite illustration,
not the critical three-dimensional scaling regime.
Its two edges are independent Bernoulli variables and
the canonical thermal flow has \(\Delta_eu_B=c_\beta\).
Here \(W=21/2\) and \(\Gamma=5c_\beta/21\).
Grouping the static selected clusters by their size gives:

| Selected head cluster | \(\mathbb Q\) probability | \(\ell_C/c_\beta\) | \(D=\ell_C/\Gamma\) |
| --- | ---: | ---: | ---: |
| Singleton | \(4/21\) | \(0\) | \(0\) |
| Adjacent pair | \(3/7\) | \(2/9\) | \(14/15\) |
| Whole three-vertex path | \(8/21\) | \(3/8\) | \(63/40\) |

Each entry follows by summing the four bond configurations:
the squared cluster masses in the disconnected, single-edge
and two-edge states are \(6,10,16\), respectively.
Multiplication by \(D\) gives merger head probabilities
\(0,2/5,3/5\), agreeing with GCR36. Thus
\[
 h=\frac25\log\frac{14}{15}
                 +\frac35\log\frac{63}{40},\qquad
 E_{\mathbb Q}D=1 .
 \tag{MPT30}
\]
The density is bounded, while GCR37's calibrated fourth
response is strictly positive. This is a concrete reminder
that a controlled density and the mass-geometry covariance
are distinct questions.

## 7. Next use and provenance

The next response question can now be stated without
identifying two different biases: bound the convex
head-density cost MPT7 for an actual common positive
flow, and separately control the two-component/mass
geometry and its thermal amplification. At the Ising
endpoint MPT8 exhibits the bridge-weighted disagreement
time to be estimated. A crude finite-volume inverse-gap
bound is not such an estimate.

The conditional transfer itself is proved for the full
empirical measure, adaptive common marks, selected bond
deletion and finite products of sampled roots. It preserves
the original finite-graph-first order; it claims no
infinite-volume response process.

Inputs read for this derivation:

- [GCR](geometric-cluster-response.md), GCR1--GCR39:
  the entire finite-flow note was read. Its complete score
  cone, common-flow polytope, intrinsic thermal multiplier,
  and ordinary Ising heatbath representation are used.
- [CET](cluster-environment-transport.md), CET1--CET15,
  together with its recorded adaptive and finite-sampling
  scope: the collision trace, growing-window rate and
  product metric supply the static input.
- [CIP](compactified-current-projection.md): the common
  actual-critical source normalization and lower reference
  variance are the same inherited inputs already used
  in CET; their unchanged proofs are not re-audited.

MPT2--MPT12 and MPT18--MPT30 are derived here by finite
change of variables, convexity, coloring, deterministic
root coupling and entropy inequalities. No new published
mixing, boundary-power or spectral-gap theorem is imported.

