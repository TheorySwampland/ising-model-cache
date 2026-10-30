# Two-sided merger sampling and entire-source information costs

**Seventeenth-batch continuation.** [TMM](thermal-merger-moments.md) pays the actual Ising thermal auxiliary-source Gaussian envelope without a head-density moment assumption, using fourth-Ursell monotonicity along a positive quadratic tilt. It pays all head-mass moments and bounded decorated-source tails, so the predecessor entropy budget alone conditionally transfers both component marks inside entire sources at this endpoint. Actual predecessor information, velocity decorrelation, thermal amplification and the positive-softness own-sign transfer remain unpaid.

Date: 2026-10-29, America/Los_Angeles. Sixteenth exploration batch.
Pinned main: 6a41cfee1244e2ca767db896370cc0484056e14f.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations from GCR/MPT/CET and the recorded
ordinary critical source bounds; not independent certification.

[MPT](merger-palm-transport.md) controls the joined cluster
under an explicit head density. Its predecessor environments
are then controlled only as a weighted mixture.
This note introduces a second exact density, for a
source-mass-weighted choice of one of the two predecessor
clusters. Controlling that density pays the two component
errors themselves, with their actual mass weights.

A different bound is needed for unbounded source observables.
A fixed-order moment of the head density transfers the ordinary
Gaussian source envelope to GCR's two-uniform-color experiment.
This supplies the previously separate response-biased source
moment cost, conditional on a concrete density estimate.

The two results combine to transport local marks on both
merging clusters inside the entire auxiliary source.
Neither density estimate is proved for the actual growing
critical flow. The velocity covariance, thermal amplification,
and critical/calibration mismatch remain.

## 1. The exact predecessor-cluster density

Use GCR's finite free graph, complete actual FK law \(\pi\),
common feasible flows \(J_A,J_B\), and bounded velocity
\(|r|=|J_A/J_B|\le\Lambda\). Fix \(w\ge0\) with
\[
 M_C=\sum_{x\in C}w_x,\quad
 \mathsf T=\sum_C M_C^2,\quad
 W=E_\pi\mathsf T,\quad
 \Theta=\sum_{\rm mergers}2adJ_B>0,\quad
 \Gamma=\Theta/W.
 \tag{TMT1}
\]
For a merger arrow \((\omega,e)\), the two closed-record
clusters have masses \(a,d>0\).
The merger probability is \(2adJ_B(\omega,e)/\Theta\).

After selecting this arrow, select its first predecessor
cluster with probability \(\alpha=a/(a+d)\) and its second
with probability \(1-\alpha\). This is a new finite
sampling experiment under the same merger law.

For a cluster \(C\) in a closed record \(\omega\), sum over
closed edges \(e\) joining it to a different cluster \(D_e\)
of positive source mass. Put
\[
 j_B^\downarrow(\omega,e)
       =J_B(\omega,e)/\pi(\omega),\qquad
 \ell_C^-(\omega)
  =\sum_{\substack{e:C\leftrightarrow D_e\\
                   \omega_e=0,\ D_e\ne C}}
       \frac{2M_{D_e}}{M_C+M_{D_e}}\,
                       j_B^\downarrow(\omega,e).
 \tag{TMT2}
\]
Terms with zero selected-cluster mass are irrelevant.
There is no factor \(M_{D_e}/M_C\): the mass-weighted
component selection is important.

Let \(\mathbb Q(d\omega,C)=M_C^2\pi(d\omega)/W\)
be the static squared-mass law, exactly as in CET.
The selected predecessor marginal satisfies
\[
 \boxed{
 \frac{d\mathbb M^\downarrow}{d\mathbb Q}
          =D^-=\ell_C^-/\Gamma,\qquad
 E_{\mathbb Q}\ell_C^-=\Gamma.}
 \tag{TMT3}
\]
Indeed an arrow contributes
\(2adJ_B\,a/[(a+d)\Theta]\) to its first component.
Dividing by \(a^2\pi/W\) gives exactly the corresponding
summand of TMT3. Summing both component choices gives
\(2adJ_B/\Theta\), so the density integrates to one.

Consequently every nonnegative or integrable function
\(F(\omega,C)\) has the identity
\[
 E_{\mathbb M}
 \left[\alpha F(\omega,C_1)+(1-\alpha)F(\omega,C_2)\right]
          =E_{\mathbb Q}[D^-F].
 \tag{TMT4}
\]
Here \(C_1,C_2\) are the two predecessor clusters in
the actual closed configuration. No bond deletion
error is needed on the right side.

The actual conditional kernel of the remaining arrow
given \((\omega,C)\) is the normalized sum in TMT2.
Using this same kernel under the reference \(\mathbb Q\)
adds no further relative entropy. A mark selected after
observing the whole arrow is therefore allowed whenever
the empirical bound holds uniformly over its mark class.

### Two different densities and one finite optimization

Write \(D^+\) for MPT3's head density:
\[
 D^+(\eta,C)
   =\frac1\Gamma
       \sum_{e\in\operatorname{Br}(C)}
         \frac{2a_ed_e}{M_C^2}
               \frac{J_B(\eta^{e,0},e)}{\pi(\eta)}.
 \tag{TMT5}
\]
It records the joined cluster in the opened configuration.
Both \(D^+\) and \(D^-\) are densities with respect to
the same static law, evaluated on different records.

Define
\[
 h_\pm=E_{\mathbb Q}D^\pm\log D^\pm,\qquad
 A_q^\pm=\|D^\pm\|_{L^q(\mathbb Q)},\quad q>1.
 \tag{TMT6}
\]
At fixed finite law and source the two densities are
linear in the common positive flow \(J_B\).
The entropy and fixed-order density norm costs are
continuous convex functions on GCR24's compact
common-flow polytope. Thus, for example,
\[
 \min_{(J_A,J_B)\in\mathcal F_{A,B}}
                \{h_-+\lambda A_q^+\},\quad \lambda>0,
 \tag{TMT7}
\]
is attained. This is a joint certificate for the two
different uses below, keeping \(|J_A|\le\Lambda J_B\).

No bound on \(D^-\) is inferred from a bound on \(D^+\).
The inverse cut and component-selection kernel changes
the reference law; data processing alone does not
identify that image with \(\mathbb Q\).

## 2. The two predecessor errors are now separately visible

Let \(\eta_{C,w}\) be the empirical rooted environment
of the actual closed-record cluster \(C\), and let
\(\nu_g\) be the same-parameter IIC law.
For CET's growing window write
\[
 X_C=\|\eta_{C,w,L}-\nu_{g,L}\|_{\rm TV},\quad
 L=\lfloor a_0T^{1/3}\rfloor,\quad
 T=\log\log\log(e^{e^e}+\chi),\quad
 \chi=V_{g,w}/\|w\|_2^2.
 \tag{TMT8}
\]
CET's infinite critical estimate is
\(E_{\mathbb Q}X_C^2\le\epsilon_\chi\),
where \(\epsilon_\chi=\min(1,Ce^{-cT})\).
On finite graphs keep the actual collision-trace upper
bound until the graph limit, as in MPT23--MPT25.

Recall MPT9's information bound
\[
 \mathcal U(h,\epsilon)=1\wedge\inf_{t>0}
  \frac{h+\log[1+(e^t-1)\epsilon]}{t}
 \le1\wedge\frac{2h+2\sqrt\epsilon}{\log(1/\epsilon)}
       \quad(0<\epsilon<1).
 \tag{TMT9}
\]
Combining TMT4 with that bound gives
\[
 \boxed{
 E_{\mathbb M}
       [\alpha X_{C_1}^2+(1-\alpha)X_{C_2}^2]
             \le\mathcal U(h_-,\epsilon_\chi).}
 \tag{TMT10}
\]
Unlike closeness of a weighted mixture, this estimates
a nonnegative sum of the two errors themselves.
In particular it cannot hide cancellation of opposite
empirical errors.

For the product-space metric \(d_\kappa\) from CET,
put \(\delta_C=\mathcal W_\kappa(\eta_{C,w},\nu_g)\le1\).
Its finite-window coupling yields
\[
 E_{\mathbb M}
       [\alpha\delta_{C_1}^2+(1-\alpha)\delta_{C_2}^2]
 \le b_\chi:=
 2\mathcal U(h_-,\epsilon_\chi)+2e^{-2\kappa(L+1)} .
 \tag{TMT11}
\]
The right side may be capped by one.
Thus \(h_-=o(T)\) suffices for this weighted two-component
transport. A fixed-order density bound can instead use
Holder, for example
\(E_{\mathbb M^\downarrow}X_C^2
 \le A_q^-\epsilon_\chi^{1/q'}\),
\(q'=q/(q-1)\).

For every \(K\)-Lipschitz local mark \(f\),
\[
 \alpha(1-\alpha)
     |\eta_{C_1,w}(f)-\eta_{C_2,w}(f)|^2
 \le 2K^2\left[
       \alpha\delta_{C_1}^2+(1-\alpha)\delta_{C_2}^2\right].
 \tag{TMT12}
\]
This pays MPT28's between-component term under the new
tail-density budget. The mark can be selected adaptively
from a common class, but it must be the same function in
the displayed comparison. If different functions are
chosen, compare each with its own fresh-IIC expectation.

Small mass components retain small weights in TMT10--TMT12.
For a product experiment taking one root from *each*
predecessor, an unweighted conclusion requires balance.
On \(\alpha\in[\zeta,1-\zeta]\), \(0<\zeta\le1/2\),
\[
 E_{\mathbb M}\!\left[
 \mathbf1_{\{\zeta\le\alpha\le1-\zeta\}}
     (X_{C_1}+X_{C_2})\right]
 \le \sqrt{2\mathcal U(h_-,\epsilon_\chi)/\zeta}.
 \tag{TMT13}
\]
Use
\((x+y)^2\le(x^2+y^2)2
 \le2[\alpha x^2+(1-\alpha)y^2]/\zeta\).
The conditional product-window TV error is at most
\(X_{C_1}+X_{C_2}\). Conditioning further on balance
would also divide by the probability of that event.
No lower bound on this probability is inserted.

## 3. The static bias still has Gaussian source envelopes

This section is a separate unbounded-observable estimate.
Let
\[
 S=\sum_C M_C\varepsilon_C,\qquad
 F_t(\omega)=E_\varepsilon e^{tS/\sqrt W},
\]
with fair independent cluster colors.
Use the ordinary normalized-source input
\[
 E_\pi F_t\le e^{C_0t^2},\qquad t\in\mathbb R.
 \tag{TMT14}
\]
At the Ising endpoint this is the ordinary finite-graph
GHS bound, with \(C_0=1/2\).
For the complete actual soft family, keep the finite
source-envelope constant until exhaustion; the common
large-box constants in the prescribed fixed-\(R\)
ordered limit are the same as in GF/MRL.
The response-biased Gaussian claim below is derived
from this *ordinary* input rather than assumed.

Conditional Jensen gives
\[
 (\mathsf T/W)^k
    =(E_\varepsilon S^2/W)^k
       \le E_\varepsilon |S/\sqrt W|^{2k}.
 \tag{TMT15}
\]
TMT14 therefore gives
\(E_\pi(\mathsf T/W)^k\le C_0'(C_1k)^k\).
In particular all fixed moments of \(\mathsf T/W\)
are bounded and it has a fixed exponential moment.

The configuration marginal of \(\mathbb Q\) has density
\(\mathsf T/W\) against \(\pi\).
For \(p\ge1\), conditional Jensen also gives
\(F_t^p\le F_{pt}\). Thus
\[
 \begin{split}
 E_{\mathbb Q}F_t^p
 &\le E_\pi[(\mathsf T/W)F_{pt}]\\
 &\le \{E_\pi(\mathsf T/W)^2\}^{1/2}
             \{E_\pi F_{2pt}\}^{1/2}
 \le C e^{C p^2t^2}.
 \end{split}
 \tag{TMT16}
\]
The constant depends only on the ordinary source envelope.
There is no factor equal to the number of clusters or
the volume of the observation graph.

## 4. A head density moment pays the two-uniform-color experiment

For an actual merger arrow, use GCR18's auxiliary source
\[
 Y_\xi=
 \frac{aU+dV+\sum_{C'\ne C_1,C_2}M_{C'}\varepsilon_{C'}}
      {\sqrt W},
 \qquad U,V\ \text{independent uniform on }[-1,1].
 \tag{TMT17}
\]
All auxiliary variables are independent conditional on
the arrow. This is the derivative experiment, not the
original coloring law.

The combined contribution \(aU+dV\) is centered and lies
in \([-a-d,a+d]\). For any real convex function, replacing
it by \((a+d)\varepsilon\) only increases expectation:
the chord joining the two endpoint values dominates
the function throughout that interval.
This replacement turns the predecessor source into
the ordinary head-color source. Hence, conditional on
every head-and-bridge record,
\[
 E_{\rm aux}\varphi(Y_\xi)
       \le E_{\varepsilon}
              \varphi(S_{\rm head}/\sqrt W)
 \quad\text{for every convex }\varphi.
 \tag{TMT18}
\]
The same statement holds with \(K S_{\rm head}\) on
the right if each predecessor and remaining-cluster
coefficient is replaced by any bond-measurable signed
coefficient bounded in absolute value by \(K M_C\).
Replace centered bounded color contributions one at
a time. No independence of those coefficients from
the bond configuration is required.

Lift \(\mathbb Q\) using MPT's actual conditional bridge
kernel, and then the auxiliary variables. The actual
lifted merger law has density \(D^+\).
By TMT16, Holder and TMT18, for \(q>1\),
\[
 \boxed{
 E_{\mathbb M,\rm aux}e^{tY_\xi}
       \le C_q A_q^+e^{C_qt^2},\qquad
 \|\mathcal U_\xi(z)\|_{L^p(\mathbb M)}
       \le C_{p,q}(A_q^+)^{1/p}e^{C_{p,q}|z|^2},}
 \quad
 \mathcal U_\xi(z)=E_{\rm aux}e^{zY_\xi}.
 \tag{TMT19}
\]
For the second inequality use
\(|\mathcal U_\xi(z)|\le F_{|z|}(\text{head})\)
and apply Holder to its \(p\)-th power.
The same estimates apply to the bounded decorated
coefficients of TMT18, with constants also depending on
their common bound \(K\).

In particular \(A_q^+\le A_*\) gives a common Gaussian
auxiliary-source envelope, all fixed moments and all
fixed complex source derivatives. If \(A_q^+\) grows,
TMT19 retains its displayed cost.
A square-exponential version follows either from the
convex test \(\varphi(y)=e^{c y^2}\), with small \(c>0\),
or from TMT19's two-sided Gaussian tail:
\[
 \|Y_\xi\|_{\psi_2(\mathbb M\times{\rm aux})}
             \le C_q\sqrt{1+\log(C_qA_q^+)} .
 \tag{TMT20}
\]
At no point is a response-weighted moment bound inferred
from the ordinary source envelope without the density
factor.

Since \(\mathcal U_\xi(0)=1\) and
\(\mathcal U_\xi'(0)=0\) for every arrow, the same argument
and Taylor's formula give
\[
 \|\mathcal U_\xi(z)-1\|_{L^p(\mathbb M)}
       \le C_{p,q}(A_q^+)^{1/p}
                      |z|^2e^{C_{p,q}|z|^2}.
 \tag{TMT21}
\]
One can bound the remainder by
\(|z|^2E_{\rm aux}[Y_\xi^2e^{|z||Y_\xi|}]/2\);
TMT18--TMT19 control its moments.

For \(1<p<\infty\), \(p'=p/(p-1)\), GCR21 now gives
the explicit sufficient calibrated-source estimate
\[
 \boxed{
 \left|\partial_\tau E_\pi F_z
               \right|_{\rm calibrated}
 \le C_{p,q}\Gamma
       (A_q^+)^{1/p'}
       \|r-E_{\mathbb M}r\|_{L^p(\mathbb M)}
               |z|^4e^{C_{p,q}|z|^2}.}
 \tag{TMT22}
\]
The fourth-order zero is explicit.
This pays the source-moment factor in a velocity
concentration criterion. It does not pay the velocity
concentration, \(\Gamma\), or the actual critical-path
slope mismatch.

For several signed or complex source profiles, use
GCR22's positive majorant \(v=w+\sum_j|u_j|\).
Every real projection of the auxiliary vector is
convexly bounded by a constant times the \(v\)-head
source. TMT16--TMT21 then hold on each fixed source
polydisc, with the ordinary ratio \(V_v/W\) retained.
At critical Schwartz sources that ratio has the common
cube-source bound already used in GF.
The exact response remains GCR23, including its own
reference-normalizer term; this envelope estimate
does not alter that identity.

## 5. Local marks on both merger components inside an entire source

Here is a concrete use of the two budgets together.
For each full arrow record choose real functions \(f_1,f_2\)
with common supremum and \(d_\kappa\)-Lipschitz bound \(K\).
The choices may depend on all bonds and on the arrow,
but not on the auxiliary colors.
Use one chosen function at every root of its component.

Put
\[
 m_i=\eta_{C_i,w}(f_i),\quad
 \bar m_i=\nu_g(f_i),\quad
 X=\frac{aUm_1+dVm_2+\sum_{C'\ne C_1,C_2}
                         M_{C'}\varepsilon_{C'}k_{C'}}
                         {\sqrt W},
 \tag{TMT23}
\]
where the remaining coefficients are any bond-measurable
\(|k_{C'}|\le K\). Define \(X^*\) by replacing only
\(m_i\) by \(\bar m_i\).
The fresh-IIC means can be random and remain inside
this comparison.

Conditional centering of the two independent uniforms
gives
\[
 E_{\rm aux}|X-X^*|^2
   =\frac{a^2|m_1-\bar m_1|^2
                    +d^2|m_2-\bar m_2|^2}{3W}.
 \tag{TMT24}
\]
Let \(M=a+d\) and \(Z_C=M^2/W\), viewed on the head.
Since \(|m_i-\bar m_i|\le K\delta_{C_i}\),
\[
 E_{\rm aux}|X-X^*|^2
   \le\frac{K^2Z_C}{3}
       [\alpha\delta_{C_1}^2+(1-\alpha)\delta_{C_2}^2].
\]
The bracket lies in \([0,1]\).
Moreover \(Z_C\le\mathsf T_{\rm head}/W\), so TMT15
and a bounded \(A_q^+\) give a common
\(E_{\mathbb M}Z_C^2\le C_{q,A_*}\).
Cauchy--Schwarz and TMT11 therefore prove
\[
 \boxed{
 \|X-X^*\|_{L^2(\mathbb M\times{\rm aux})}
       \le C_{q,A_*,K}\,b_\chi^{1/4},
       \qquad A_q^+\le A_* .}
 \tag{TMT25}
\]
This uses the actual component errors, rather than
the error of their mixture.

Both marginals have common Gaussian envelopes by
TMT18--TMT20. Thus, for every fixed \(1\le p<\infty\),
the difference tends to zero in \(L^p\) when \(b_\chi\to0\).
An explicit sufficient bound is
\(C_p b_\chi^{1/4}\) for \(p\le2\), and
\(C_p b_\chi^{1/[4(p-1)]}\) for \(p>2\), by interpolation
between \(L^2\) and \(L^{2p}\).
For every fixed compact complex source set,
\[
 \boxed{
 \sup_{|z|\le H}
   |E_{\mathbb M,\rm aux}e^{zX}
          -E_{\mathbb M,\rm aux}e^{zX^*}|
       \le C_{H,q,A_*,K}\,b_\chi^{1/4}.}
 \tag{TMT26}
\]
Use
\(|e^u-e^v|\le|u-v|(e^{\Re u}+e^{\Re v})\)
and Cauchy--Schwarz.
Cauchy's formula on a larger disc gives every fixed
source derivative and mixed-moment version.
The construction and estimates extend to any fixed
finite family of decorated sources.

For real sources, the normalizers are at least one,
because the auxiliary coloring is conditionally
symmetric. The two exponential reweightings of the
same complete record-and-color experiment consequently
have TV and log-normalizer differences
\(O(b_\chi^{1/4})\).
This is an auxiliary response experiment, not an
assertion about a separately constructed Gibbs state.

Multiplying the difference of the conditional entire
sources by \(r-E_{\mathbb M}r\) costs at most \(2\Lambda\).
Thus local-mark substitution inside a merger covariance
has the same error before its actual \(\Gamma\) multiplier.
An integrated critical response still requires a
sufficiently small integrable amplified error.

## 6. Why entropy alone cannot pay the unbounded source factor

MPT's entropy condition concerns bounded empirical
distances. Even an arbitrarily small finite entropy
does not imply an entire source envelope.

Let \(Q\) be standard Gaussian on the real line, and let
\(P\) have density \(c(1+x^2)^{-2}\).
It has finite second moment and finite relative entropy:
\[
 D(P\|Q)
  =\int c(1+x^2)^{-2}
       \left[C+\frac{x^2}{2}-2\log(1+x^2)\right]\,dx
       <\infty.
 \tag{TMT27}
\]
For every nonzero real \(t\), however,
\(E_Pe^{tX}=\infty\).
For \(0<\delta<1\), set
\(P_\delta=(1-\delta)Q+\delta P\).
Convexity of \(u\log u\) gives
\[
 D(P_\delta\|Q)\le\delta D(P\|Q)\longrightarrow0,
 \qquad E_{P_\delta}e^{tX}=\infty\quad(t\ne0).
 \tag{TMT28}
\]
Truncating both laws to larger symmetric intervals
gives bounded-source experiments with uniformly bounded
entropy and unbounded limiting exponential moments.
The entropy remains bounded since the normalization
probabilities tend to one and the displayed integrand
is integrable under \(P\) and \(Q\).

This is a probability-interface counterexample, not
an FK or Gibbs-model counterexample. It shows why
\(h_\pm=o(T)\), even together with an ordinary Gaussian
reference envelope, cannot alone replace the head
density moment used in TMT19.
It also does not rule out proving stronger estimates
for an actual physical flow by another argument.

## 7. Limit order and the remaining physical task

All density identities, convex programs and auxiliary
source inequalities above are finite. Their constants
retain the ordinary finite source-envelope constant.
For the actual critical family use precisely the
large-box source control and static collision-trace
passage from MRL and MPT, at fixed source radius.

For example, a sufficient ordered criterion at a
fixed actual critical parameter in the small-softness
range is
\[
 \limsup_{G\uparrow\mathbb Z^3}A_{q,G,R}^+\le A_*,
 \qquad
 h_{-,R}:=\limsup_G h_{-,G,R}
          =o\!\left(\log\log\log(e^{e^e}+R)\right).
 \tag{TMT29}
\]
CET and the reference bump's \(\chi_R\ge cR\) then make
TMT10--TMT13 and TMT25--TMT26 vanish in the stated
graph-then-scale order. No separate infinite merger
law, flow or density is asserted to exist.
For path integrals one must keep the actual finite
integration first and separately bound the amplified
integrable certificate.

The new tail density makes the two-component empirical
obligation precise; it is no longer hidden inside a
convergent mixture. The head density moment pays
the auxiliary source's Gaussian factor. Neither
estimate identifies the bounded GCR velocity with
a static IIC local mark: at Ising it still averages
a local opening statistic along a disagreement
history. Nor do these estimates force that velocity
to decorrelate from the source-mass geometry.

The original non-Gaussian conformal-limit target,
actual exterior-score decay, and homogeneous infrared
construction remain open.

## Inputs and derivation scope

- [GCR](geometric-cluster-response.md), its common flow,
  merger weights and GCR17--GCR23 auxiliary source:
  these identities are retained with their exact
  finite-graph scope.
- [MPT](merger-palm-transport.md), its head density,
  information bounds and static collision-trace
  passage: the new predecessor density supplements
  that record rather than identifying its two biases.
- [CET](cluster-environment-transport.md), the growing
  window and product-space empirical bounds.
- [GF](critical-geometric-flow.md) and
  [MRL](merger-response-localization.md), the recorded
  ordinary sign-source Gaussian envelopes and their
  sufficiently-large-box order, including MRL19's
  explicit finite-envelope convention.

The predecessor sampling identity, the two-sided
error bounds, convex source domination, transfer of
the Gaussian source factor, decorated-source coupling
and entropy counterexample are derived here.
No new mixing theorem, global inverse-gap estimate
or critical exponent is imported.

