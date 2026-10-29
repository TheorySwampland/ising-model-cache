# Formation curvature, magnetic clocks, and the cost of early stopping

Date: 2026-10-28, America/Los_Angeles. Eighth exploration batch,
starting from main 534333a2609094e7afb9df3a50a9d7817a4a6dd9.
The unit ENTRY.md was reread in full by the research lead.
Other units remain read-only. These are author derivations,
not independent verification or a literature-priority claim.

## 1. Outcome and the exact source law

Session 4's formation-curvature theorem supplies a genuine stopping
index \(J\) on an ordinary iid pin history. Its query pair is
independent of that complete history. Its selected index, and
the original conditional Ising kernels defining it, are not
independent. This note adopts that stopping construction.

The new bridge is an exact identity between its Gamma arrival
clock \(T\), the original magnetic response clock \(\Theta\),
and a reverse path entropy:
\[
 \boxed{
 \kappa_*E(t-T)_+^2-E(t-\Theta)_+^2
 =2D(Q^{[t]}\Vert P^{[t]})-(1-\kappa_*)t^2.}
 \tag{FCB1}
\]
The path entropy is for the actual finite-source magnetic record,
relative to ordinary Poisson visits, in the displayed direction.
Its previously proved bound is of order
\(t^3M+t^2\mathfrak b\). No whole-record comparison over all
times, or replacement of a formation probability by one, is used.

Discrete curvature also pays de-Poissonization without the
square-root loss from comparing a random arrival time pointwise.
For \(t=n/W\),
\[
 \boxed{
 0\le F(t)-\Phi_n
 \le \frac12t^3M+\frac14t^2\mathfrak b
                  +\frac{\kappa_*t}{2W}.}
 \tag{FCB2}
\]
Here \(\Phi_n=E\log[2^n\mu(\sigma_{A_n}=+)]\) uses the
**count**, including repeated visits. Its exact distinction
from the set logarithm is retained in Section 3.

An immediate consequence, at variance one, is a quantitative
single-prefix criterion for the original Binder deficit
\(\mathfrak B=-\kappa_4(X)\):
\[
 \boxed{
 \frac{\mathfrak B}{18}-C\mathfrak b-\frac1W
 \le \Pr(J\le\lceil W\rceil)
 \le C\mathfrak B+C(M+\mathfrak b+W^{-1}).}
 \tag{FCB3}
\]
The error is algebraic for the actual critical source family.
The comparison does not contain the slower, qualitative
critical magnetization error \(\eta_R\).

Combined with the preceding FK entropy theorem, (FCB3) also
gives an information-cost obstruction: if ordinary FK source
entropy tends to zero, a sampling rule that forces positive
early-stop probability must spend a diverging relative-entropy
budget. Section 7 states that obstruction for genuinely adaptive
sampling, including any changes to the initial query marks.

## 2. Finite objects and adopted stopping construction

Begin with a finite zero-field ferromagnetic pair Ising law and
a nonempty finite positive source, normalized by its own variance:
\[
 X=\sum_{i\in S}w_i\sigma_i,\quad
 EX^2=1,\quad W=\sum_iw_i,\quad
 c_i=E(X\sigma_i),\quad M=\max_i c_i,\quad
 \mathfrak b=\sum_{i,j}w_iw_jG_{ij}^2 .
 \tag{FCB4}
\]
Thus \(W\ge1\), \(\sum_iw_ic_i=1\), and \(MW\ge1\).
For a plus-pin set \(A\), every expectation below uses
\(\mu_A=\mu(\,\cdot\mid\sigma_A=+)\). Write
\(m_i^A=\mu_A\sigma_i\), \(C_{ij}^A=\operatorname{Cov}_{\mu_A}
(\sigma_i,\sigma_j)\), and retain the potential
\[
 \psi_{ij}(A)=
 \log\!\left(1+\frac{C_{ij}^A}
 {(1+m_i^A)(1+m_j^A)}\right),\quad
 \kappa(A)=\sum_{ij}w_iw_j\psi_{ij}(A),\quad
 \kappa_*=\sum_{ij}w_iw_j\log(1+G_{ij}).
 \tag{FCB5}
\]
The inherited FC4--FC5 give monotonic decrease under plus pins and
\[
 \log2\le\kappa_*\le1,\qquad
                  0\le1-\kappa_*\le\mathfrak b/2.
 \tag{FCB6}
\]
This \(\kappa(A)\) is not a spin cumulant.

Let \(I_1,I_2,\ldots\) be iid with
\(\varrho(i)=w_i/W\), and \(A_n=\{I_1,\ldots,I_n\}\).
Independently draw an ordered pair with law
\[
 \nu_{\log}(i,j)=
 \frac{w_iw_j\log(1+G_{ij})}{\kappa_*}
 \tag{FCB7}
\]
and a uniform \(U\in(0,1)\). The exact session-4 stopping rule is
\[
 J=\inf\{n\ge1:
       \psi_{ij}(A_n)\le U\log(1+G_{ij})\}.
 \tag{FCB8}
\]
Zero-weight pairs may be omitted. Appending iid exponential
waiting times of rate \(W\), independently of the list, pair
and threshold, defines \(T=S_J\). Given \(J\) and those marks,
\(T\) has the Gamma law with shape \(J\) and rate \(W\).
The measures are not reweighted by an unreported formation factor.

The adopted formation identities FC7 and FC25 are
\[
 \Phi_n=E\log[2^n\mu(\sigma_{A_n}=+)],\quad
 \Phi_0=\Phi_1=0,\quad
 W^2\Delta^2\Phi_n=E\kappa(A_n),\quad
 \Pr(J>n)=\frac{E\kappa(A_n)}{\kappa_*}.
 \tag{FCB9}
\]
In particular,
\(0\le\Delta^2\Phi_n\le\kappa_*/W^2\).
All source coefficients and all denominators in (FCB5) remain
those of the original experiment.

## 3. Reverse path entropy and the count/set distinction

Under \(Q^{[t]}\), let independent Poisson counts have rates
\(w_i\), with total \(N(s)\) and visited set \(A_s\).
For each fixed terminal \(t\), the actual experiment \(P^{[t]}\)
first samples the original magnetic tilt
\(\mu_t\propto e^{tX}\mu\), then uses rates
\(2w_i\mathbf1_{\{\sigma_i=+\}}\) up to time \(t\).
Session 3's PC5 gives the exact count-path density
\[
 \frac{dP^{[t]}}{dQ^{[t]}}
 =2^{N(t)}\mu(\sigma_{A_t}=+)e^{-F(t)},
 \qquad F(t)=\log\mu e^{tX}.
 \tag{FCB10}
\]
It is a different actual experiment for each terminal time;
no assertion that these \(P^{[t]}\) form one process is needed.

Define both logarithms:
\[
 \mathcal L_c(s)=N(s)\log2+\log\mu(\sigma_{A_s}=+),
 \qquad
 \mathcal L_s(s)=|A_s|\log2+\log\mu(\sigma_{A_s}=+).
 \tag{FCB11}
\]
Their exact difference is
\[
       \mathcal L_c(s)-\mathcal L_s(s)
                =(N(s)-|A_s|)\log2 .
 \tag{FCB12}
\]
The bridge uses \(\mathcal L_c\). In particular PC16, directly
from (FCB10), is
\[
 D_t:=D(Q^{[t]}\Vert P^{[t]})
       =F(t)-E_Q\mathcal L_c(t)\ge0 .
 \tag{FCB13}
\]
The adopted reverse entropy calculation PC7--PC10 gives
\[
                 D_t\le\tfrac12t^3M+\tfrac14t^2\mathfrak b.
 \tag{FCB14}
\]
Its calculation keeps the repeated-visit jump \(\log2\)
and the actual posterior means
\(m_i(A_s,t-s)\). It is not the final set-logarithm estimate PC1.

If one instead uses \(\mathcal L_s\), the exact formula is
\[
 F(t)-E_Q\mathcal L_s(t)
 =D_t+(\log2)\sum_i[tw_i-1+e^{-tw_i}],
 \tag{FCB15}
\]
and the added collision term is between zero and
\((\log2)t^2\sum_iw_i^2/2\le(\log2)t^2\mathfrak b/2\).
Similarly
\[
 \Phi_n=
 E\log[2^{|A_n|}\mu(\sigma_{A_n}=+)]
   +(\log2)E[n-|A_n|],
 \quad
 E[n-|A_n|]\le\binom n2\sum_i\varrho(i)^2 .
 \tag{FCB16}
\]
These terms are displayed to prevent a change of convention
from silently altering either exact identity below.

## 4. Two integrations of curvature identify the magnetic-clock bridge

Let \(K_t\sim\operatorname{Poisson}(Wt)\), independently of the
entire iid list and the query marks, and put
\[
 \Psi(t)=E\Phi_{K_t}=E_Q\mathcal L_c(t).
 \tag{FCB17}
\]
Since \(0\le\Phi_n\le n\log2\), differentiating its Poisson
series is justified. Equation (FCB9) gives
\[
 \Psi''(t)=W^2E\Delta^2\Phi_{K_t}
          =E\kappa(A_{K_t})
          =\kappa_*\Pr(T>t),
 \quad \Psi(0)=\Psi'(0)=0 .
 \tag{FCB18}
\]
The last equality uses \(T>t\) if and only if \(J>K_t\)
in the common independent-clock construction.
Integrating twice therefore gives
\[
 \Psi(t)=\frac{\kappa_*}{2}
             [t^2-E(t-T)_+^2].
 \tag{FCB19}
\]

The original magnetic clock is defined by
\(\Pr(\Theta\le t)=1-F''(t)\). Positive-source GHS and the
bounded finite source make this a probability law, with
\(F(0)=F'(0)=0\) and \(F''(0)=1\). The same integration gives
\[
                  E(t-\Theta)_+^2=t^2-2F(t).
 \tag{FCB20}
\]
Substitute \(\Psi=F-D_t\) into (FCB19). This proves (FCB1).
In particular, without changing normalization,
\[
 \left|E(t-T)_+^2-E(t-\Theta)_+^2\right|
                  \le t^3M+\tfrac12t^2\mathfrak b.
 \tag{FCB21}
\]
To see the useful constant and sign, the difference equals
\[
 2D_t-(1-\kappa_*)[t^2-E(t-T)_+^2].
 \tag{FCB22}
\]
The bracket lies in \([0,t^2]\); (FCB6) and (FCB14)
bound the positive and negative parts separately.

This is a relation between clock marginals and reverse entropy.
It is not a claim of full marked-measure variation convergence
between the independent and actual magnetic records.

### 4.1 A quantitative marginal clock comparison

For each fixed \(L<\infty\), (FCB21) implies
\[
 \sup_{0\le t\le L}
 |\Pr(T\le t)-\Pr(\Theta\le t)|
 \le C_L(M+\mathfrak b)^{1/3}.
 \tag{FCB23}
\]
Here and below a bound larger than one may be replaced by one.
For completeness, write \(Q_Y(t)=E(t-Y)_+^2\), extending it
by zero to negative \(t\). A centered second difference
of \(Q_Y\), divided by \(2h^2\), averages the CDF of \(Y\)
against a triangular probability kernel supported on
\([-h,h]\). Monotonicity of the CDF bounds its value at \(t\)
between such averages centered at \(t-h\) and \(t+h\).

The magnetic CDF is uniformly locally Lipschitz. The
Lee--Yang product for the finite source is
\(F(t)=\sum_j\log(1+\alpha_jt^2)\), with
\(2\sum_j\alpha_j=1\) and
\(\mathfrak B=12\sum_j\alpha_j^2\le2\). Differentiation gives
\[
 |F'''(t)|
 \le12t\sum_j\alpha_j^2=\mathfrak B t\le2t .
 \tag{FCB24}
\]
Indeed \(|3-u|/(1+u)^3\le3\), \(u\ge0\), in the
exact derivative. Thus the averaging error for its CDF is
\(C_Lh\). The potential error from (FCB21) costs
\(C_L(M+\mathfrak b)/h^2\). Choosing
\(h=(M+\mathfrak b)^{1/3}\), and absorbing the large-error
case, proves (FCB23). No derivative of the curvature clock's
CDF or tightness of either clock was assumed.

## 5. Curvature pays de-Poissonization, then gives a Binder stopping test

Take an integer \(n\ge1\), \(t=n/W\), and
\(K\sim\operatorname{Poisson}(n)\).
Both sequences
\[
             \Phi_k,\qquad
             \frac{\kappa_*}{W^2}\binom k2-\Phi_k
 \tag{FCB25}
\]
are discretely convex, by (FCB9). Their linear interpolants
are convex on \([0,\infty)\). Jensen at the integer mean
\(EK=n\), and \(E\binom K2-\binom n2=n/2\), give
\[
          0\le E\Phi_K-\Phi_n
                    \le\frac{\kappa_*n}{2W^2}.
 \tag{FCB26}
\]
Combining this with \(F(t)-E\Phi_K=D_t\) proves (FCB2).
This estimate controls the mean formation pressure directly,
so it incurs no random-clock square-root fluctuation.

The inherited exact prefix identity FC29 is
\[
 \frac{\kappa_*}{W^2}\binom n2-\Phi_n
 =\frac{\kappa_*}{W^2}
                 E\binom{(n-J)_+}{2}.
 \tag{FCB27}
\]
The Lee--Yang product also gives, for all \(t\ge0\),
\[
 \frac{\mathfrak B t^4}{24(1+t^2/2)}
       \le\frac{t^2}{2}-F(t)
       \le\frac{\mathfrak B t^4}{24}.
 \tag{FCB28}
\]
Indeed every \(\alpha_j\le1/2\), and
\(u^2/[2(1+u)]\le u-\log(1+u)\le u^2/2\).
Sum this inequality with \(u=\alpha_jt^2\).
Thus no uncontrolled Taylor remainder enters the stopping test.

### 5.1 Lower bound at one source time

Since \(\Phi_n\le F(t)\), (FCB27) and (FCB28) give
\[
 \Pr(J\le n)\ge
 \frac{\mathfrak B t^2}{12\kappa_*(1+t^2/2)}
       -\frac{1-\kappa_*}{\kappa_*}
       -\frac1{Wt},\qquad t=n/W.
 \tag{FCB29}
\]
For the upper bound on the right side of (FCB27), use
\(\binom{(n-J)_+}{2}\le n^2\mathbf1_{\{J\le n\}}/2\).
If the resulting lower expression is negative, the assertion
still holds. At \(n=\lceil W\rceil\), one has \(t\ge1\);
(FCB6) gives
\[
 \Pr(J\le\lceil W\rceil)
       \ge\mathfrak B/18-\mathfrak b/(2\log2)-W^{-1}.
 \tag{FCB30}
\]

### 5.2 Upper bound at every finite prefix

Apply (FCB27) at \(2n\), \(n\ge2\).
On \(\{J\le n\}\), its binomial term is at least
\(\binom n2\ge n^2/4\).
Use (FCB2) and the upper half of (FCB28) at \(t=2n/W\);
the initial coefficient \(\kappa_*\le1\) can only decrease
the deficit being upper-bounded. This yields
\[
 \boxed{
 \Pr(J\le n)
 \le C\left[
       (n/W)^2\mathfrak B+(n/W)M+\mathfrak b+\frac1n
                  \right],\qquad n\ge2.}
 \tag{FCB31}
\]
Setting \(n=\lceil W\rceil\) proves the upper half of (FCB3).
The finitely small \(W\) case is absorbed in the displayed
\(W^{-1}\) error.

Thus a positive Binder floor and positive stopping probability
at this one fixed normalized count scale are equivalent along
the original critical family. The new content is the direct
finite inequality with the algebraic error, without the global
critical magnetization or compensator-removal error.

Session 10's existing nearest-zero criterion, LY17, gives
\(12/T_1^4\le\mathfrak B\le6/T_1^2\) at variance one.
Consequently a certified upper bound on that actual first zero,
including its one-copy characteristic-function sign gate, gives
an early-stop certificate through (FCB30). Conversely a positive
lower bound in (FCB3) gives a Binder and first-zero certificate.
No scale-uniform sign or zero bound is proved here.

## 6. Original critical rates and the FK entropy branch

Now take the prescribed critical free state and the fixed compact
smooth positive source of the preceding work. All finite identities
pass to it by fixing the source scale and exhausting free outer
boxes, as in the adopted FC theorem. For each fixed scale the
source support is finite and all plus events have positive
probability. The count functions grow at most linearly, which
dominates their Poisson series and required derivatives.

The original estimates already recorded in RI3--RI4 and FC22 are
\[
 W_R\asymp_f\sqrt{R^3/\chi_R},\quad M_RW_R\le A_f,\quad
 \mathfrak b_R\le C_f\chi_R^{-1/2},\quad
 cR^{4/3}\le\chi_R\le CR^2 .
 \tag{FCB32}
\]
Hence
\[
 M_R+W_R^{-1}\le C_fR^{-1/2},\qquad
 \mathfrak b_R\le C_fR^{-2/3}.
 \tag{FCB33}
\]
For example, the clock-marginal error in (FCB23) is
\(O_{f,L}(R^{-1/6})\), and the single-prefix error in (FCB3)
is \(O_f(R^{-1/2})\). These are coarse rates deduced from
the original-model estimates, not assumed critical exponents.

Let \(H_R\) be ordinary FK source entropy at one fixed positive
amplitude for the same variance-normalized source. The preceding
EN theorem and the exact FK fourth-moment identity give
\[
 \mathfrak B_R\le
 C\epsilon(H_R),\qquad
 \epsilon(h)=h^{2/35}[\log(e+h^{-1})]^{23/35}.
 \tag{FCB34}
\]
For each fixed \(C_0>0\), (FCB31) therefore gives
\[
 \Pr(J_R\le\lceil C_0W_R\rceil)
       \le C_{f,C_0}
          [\,\epsilon(H_R)+R^{-1/2}\,]
       =:p_R^{\rm up}.
 \tag{FCB35}
\]
The upper bound may be capped at one. This concerns the exact
curvature stopping law, not a response law obtained by
forgetting its selection weights. It improves the error that
would result from first using a full-measure comparison
containing \(\eta_R\).

## 7. Sharp information cost of forcing an early stop

Fix a finite scale and horizon \(n\). Let \(\mathsf Q_n\) be
the baseline joint law of the first \(n\) iid locations,
the independent pair (FCB7), and the independent uniform
threshold. The event
\[
                         E_n=\{J\le n\}
 \tag{FCB36}
\]
is determined by these variables and the actual conditional
Ising potential (FCB5). Put \(p=\mathsf Q_n(E_n)\).
Let \(\mathsf P_n\ll\mathsf Q_n\) be any alternative sampling
law. It may select successive visits adaptively, with the
initial marks known. Its total information cost is
\(\mathcal I_n=D(\mathsf P_n\Vert\mathsf Q_n)\).
Under this changed sampling law, the event is still the exact
curvature-stop event. The full marked nonlinear-response
comparison proved under ordinary iid sampling is not
automatically transferred to the changed law.
For \(q=\mathsf P_n(E_n)\), binary data processing gives
\[
 \mathcal I_n\ge
 d(q\Vert p)
 :=q\log(q/p)+(1-q)\log[(1-q)/(1-p)].
 \tag{FCB37}
\]
In particular
\[
                     \mathcal I_n\ge q\log(1/p)-\log2.
 \tag{FCB38}
\]
This charges the changed sampling law; it does not treat
a conditioning on successful early response as free.

The bound is exact as a finite variational statement. When
\(0<p,q<1\), the density
\[
 \frac{d\mathsf P_n^*}{d\mathsf Q_n}
 =\frac qp\mathbf1_{E_n}
      +\frac{1-q}{1-p}\mathbf1_{E_n^c}
 \tag{FCB39}
\]
attains cost \(d(q\Vert p)\). Its causal implementation is
the Doob change of measure with
\(h_k=E_{\mathsf Q_n}[d\mathsf P_n^*/d\mathsf Q_n\mid
\mathcal F_k]\), where \(\mathcal F_0\) contains the pair
and threshold, and \(\mathcal F_k\) additionally contains
the first \(k\) visits. The next-site probabilities are
\(\varrho(i)h_{k+1}/h_k\). The initial marks have density
\(h_0\) relative to their baseline law. This initial change
must be charged too:
\[
 \mathcal I_n=
 D(\mathsf P_{\mathcal F_0}\Vert\mathsf Q_{\mathcal F_0})
 +E_{\mathsf P}\sum_{k=0}^{n-1}
 D(\mathsf P(I_{k+1}\in\cdot\mid\mathcal F_k)
       \Vert\varrho).
 \tag{FCB40}
\]
Thus the sharpness construction does not secretly bias the
query pair or the threshold for zero cost. Computing its
conditional success probabilities still requires the actual
Ising kernels; no efficient algorithm for them is claimed.

If the initial marks are required to keep their exact prior
\(\pi(dz)\), write \(p_z=\mathsf Q(E_n\mid z)\).
For a target \(q\ge p\), the stronger exact minimum cost is
\[
 \inf_{\substack{\mathsf P_z\ll\mathsf Q_z\\
                  \int\mathsf P_z(E_n)\pi(dz)=q}}
       \int D(\mathsf P_z\Vert\mathsf Q_z)\pi(dz)
 =\sup_{\lambda\ge0}
 \left\{\lambda q-
       \int\log[1-p_z+p_ze^\lambda]\,\pi(dz)\right\}.
 \tag{FCB41}
\]
For interior targets it is attained by the conditional
exponential event tilt with
\(q_z=e^\lambda p_z/(1-p_z+e^\lambda p_z)\), choosing
\(\lambda\) so \(\int q_z\,d\pi=q\). This follows by
conditional binary data processing and elementary convex
duality; its sequential Doob implementation leaves the
initial marks unchanged. Endpoint cases use limits.
Jensen bounds this minimum below by \(d(q\Vert p)\).

Apply (FCB38) to \(n_R=\lceil C_0W_R\rceil\) and (FCB35).
If \(H_R\to0\), every scheme with fixed positive early
success probability \(q_R\ge q_0>0\) must satisfy
\[
 \boxed{
 \mathcal I_{n_R}\ge
 q_0\log\!\frac1{C_{f,C_0}
       [\epsilon(H_R)+R^{-1/2}]}-\log2
                         \longrightarrow\infty.}
 \tag{FCB42}
\]
For example, the additional hypothesis \(H_R\le R^{-\gamma}\)
gives a lower cost
\[
 q_0\min(2\gamma/35,1/2)\log R-O(\log\log R).
 \tag{FCB43}
\]
No such entropy decay is asserted. This result says what a
controlled change of the actual iid experiment would cost
on that branch. It does not prove that ordinary sampling
has a positive response, nor that a physical construction
has the bounded information cost needed to invoke it.

## 8. Source ledger and remaining gap

* Session 4,
  [iid-formation-curvature.md](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/iid-formation-curvature.md),
  blob 4d57226f7383f67d25679805f10abfea792b5dc8:
  FC4--FC14's exact pair potential, curvature and stopping
  construction; FC25--FC29's tail and finite-prefix identities.
  These were read with their proofs. The exact stopping law
  and history-pair independence are inherited results.
* Session 3,
  [pin-complement-scale.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-complement-scale.md),
  blob b97ed9c8972cbc72b98e83f78a745e52eafdd878:
  PC5, PC7--PC10, PC11--PC16's count-path density and reverse
  entropy. The count logarithm is essential here; PC1's
  final set logarithm is a different object.
* Session 4,
  [response-site-isolation.md](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/response-site-isolation.md),
  blob 6af84a5aa1253bea1dbaa53da840d4a693716579:
  RI3--RI4's stated original-source estimates, and the
  distinction between compensator removal and changing
  the actual magnetic record law. Its new whole-time
  compensator theorem is not needed for (FCB1)--(FCB3).
* [fk-entropy-lattice-net.md](fk-entropy-lattice-net.md),
  blob 33527cb59637d13d16974b6feabf9d78fc4fd5a0:
  EN3 and its bounded-variance normalization scope.
  The magnetic-clock and positive-source Lee--Yang product
  conventions are already recorded in EC27--EC29 of
  [fk-entropy-response-coercivity.md](fk-entropy-response-coercivity.md).
* Session 10,
  [lee-yang-source-gates.md](../../critical-3d-ising-conformal-limit-phase-2-session-10/work/lee-yang-source-gates.md),
  blob a270d876861ad704857afa815dc5f6e0acb84fb8:
  LY15--LY23, read directly, supplies the nearest-zero and
  one-copy characteristic-function certificate connected
  to (FCB30). Its microscopic anchors are not scale
  propagation results.

The publication refresh also read session 4's new FC35--FC36 at
532eb5b89ce67638035da987d61f69cd41e5f202. The pointwise
inequality \(\Delta\psi_{ij}\ge\Delta C_{ij}/4\) makes its
curvature stopping probability dominate one quarter of the
pure iid nonlinear-drop budget, divided by \(\kappa_*\).
It preserves the concurrent session-3 early signal even below
an absolute comparison error. This complements the additive
Binder bounds above; it still gives no scale-uniform positive
floor. The new bridge does not re-claim that direct transfer.

The main advance is the direct pressure/clock identity and
the paid discrete curvature interpolation. The fixed-time
stopping/Binder gate remains to be proved for the original
critical family. Exact large stopping moments and the
rare late tail remain compatible with its failure; none
has been used to infer fixed-time capture. Fixed amplitude,
full-law uniqueness and the conformal-limit goal remain open.

## Ninth-batch continuation

Session 3's new FP/RP results now capture a fixed fraction of
the original Binder mass by one normalized iid or Poisson time,
without an additive error. [Response-clock stability](response-clock-stability.md)
credits those results and strengthens their clock localization:
the actual expected nonlinear rate is at least
\(c_{f,T}\mathfrak B_R n/W_R\) at every count through \(TW_R\).
A response-weighted Poisson tail and multiplicative persistence
also give local formation-stop masses and a Gamma-clock density
lower bound. The scale-uniform positive Binder/stopping floor
is still open; relative capture does not supply its amplitude.
