# A positive collective readout can overstate the physical deficit

Twenty-fifth exploration batch for phase-2-session-1. Date: 2026-10-29 (UTC). Starting remote main: 0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12; preceding own batch: 0b0279a3e709174b94e363dde490f7096df736fb. The repository guide, complete entry and direction were read. This is author exploration, without an independent audit or a literature-priority claim.

## Outcome

One positive linear readout of the original coordinate Gaussian output preserves its entire linear odd-signal certificate. However, the upper comparison of its observed odd-minus-even contrast with the physical fourth deficit does not survive that compression automatically.

The obstruction already occurs in the original homogeneous four-cycle, with the original positive source equal to the sum of all four spins. Its diagonal allocation is optimal, its scalar input has variance exactly one, and every compression coefficient is positive. At a finite Gaussian time the compressed contrast strictly exceeds the original physical deficit. The proof works at every fixed original coupling \(J>0\), without a scan.

This differs from the existing CM counterexample: CM's signed difference channel preserves posterior FKG and can have negative gain. Here the positive sum loses the upper physical comparison itself. A separately proved small-time comparison on a particular family is not ruled out.

## 1. Exact compression identity

Let \(\sigma,\tau\) be independent original replicas of a finite free zero-field ferromagnetic pair-Ising model, and retain
\[
X=\sum_iw_i\sigma_i,\quad X'=\sum_iw_i\tau_i,\quad
w_i\ge0,\quad C=EX^2>0,\quad q_i=\sigma_i\tau_i,
\quad \delta_X=\frac{3C^2-EX^4}{2C^2}.
\tag{PX1}
\]
For \(D_\pm(q)=\{i:q_i=\pm1\}\), define the genuine free doubled-coupling phase moments
\[
P(q)=E_{D_+,2J}\left(\sum_{i\in D_+}w_i\sigma_i\right)^2,
\qquad
M(q)=E_{D_-,2J}\left(\sum_{i\in D_-}w_i\sigma_i\right)^2.
\tag{PX2}
\]
Conditional on the complete overlap, the first replica's two sign domains are independent. Thus the inherited AV formulas are
\[
m(q)=E[X^2/C\mid q]=(P+M)/C,\qquad
r(q)=E[XX'/C\mid q]=(P-M)/C,
\quad Em=1,\quad Er=0,\quad EP=EM=C/2.
\tag{PX3}
\]
The complete-record equality is
\[
\boxed{\quad Er^2-\operatorname{Var}m=\delta_X.\quad}
\tag{PX4}
\]
Indeed \(X+X'=2X_{D_+}\), \(X-X'=2X_{D_-}\), and conditional independence give
\(16E[PM]=E[(X+X')^2(X-X')^2]=2EX^4-2C^2\).
Substitution in \(Er^2-\operatorname{Var}m=1-4E[PM]/C^2\) proves PX4.

Let \(T\) be any randomized record of \(q\), with independent auxiliary randomness, and put
\(m_T=E[m\mid T]\), \(r_T=E[r\mid T]\),
\(\Delta_T=Er_T^2-\operatorname{Var}m_T\).
Total covariance and conditional orthogonality give
\[
\boxed{\quad
\Delta_T-\delta_X
=\frac4{C^2}E[\operatorname{Cov}(P,M\mid T)]
=E\operatorname{Var}(m\mid T)-E\operatorname{Var}(r\mid T).
\quad}
\tag{PX5}
\]
For coordinate Gaussian observations, the actual posterior is FKG, \(P\) is increasing and \(M\) decreasing, so the conditional covariance is nonpositive. This is the paid sign behind \(\Delta_T\le\delta_X\). Arbitrary postprocessing need not preserve it.

In particular, if a noiseless record determines \(r\) but not \(m\), then
\[
\boxed{\quad
\Delta_T-\delta_X=E\operatorname{Var}(m\mid T)>0.
\quad}
\tag{PX6}
\]
The positive sum below realizes this situation.

## 2. One positive scalar keeps the original odd credit

On a finite observed set \(I\), let
\[
K=G_I\circ G_I,\quad U=\operatorname{diag}(u_i),\quad UKU\preceq I,
\quad h_i=(EX\sigma_i)^2/C,\quad A=\sum_i u_i^2h_i^2>0.
\]
For the original coordinate output \(Y_t=\sqrt t\,Uq_I+Z\), define
\[
\ell=Uh/\sqrt A,\qquad
S_t=\ell^{\mathsf T}Y_t=Z_0+\sqrt t\,V,\qquad
V=\sum_i\frac{u_i^2h_i}{\sqrt A}q_i.
\tag{PX7}
\]
Here \(\|\ell\|_2=1\), \(Z_0\) is standard Gaussian independent of the replicas, and all coefficients are nonnegative. Original covariance identities give
\(EV=0\), \(EV^2=\ell^{\mathsf T}UKU\ell\le1\), and \(E[rV]=\sqrt A\).
Scalar projection consequently proves
\[
\boxed{\quad
E[E(r\mid S_t)^2]\ge\frac{tA}{1+tEV^2}\ge\frac{tA}{1+t}.
\quad}
\tag{PX8}
\]
This is exactly the linear odd credit of the full coordinate experiment, without any physical comparison.

For \(d_i=u_i^2h_i/\sqrt A\), the actual scalar posterior is
\[
d\nu(q\mid S_t=s)\ \propto\
\exp\!\left(\sqrt t\,s\,d\cdot q-\frac t2(d\cdot q)^2\right)d\nu(q).
\tag{PX9}
\]
The quadratic likelihood is not constant. It adds \(-td_i d_jq_iq_j\) for distinct active coordinates. CM's classification therefore does not put this channel in the universally FKG-preserving class. Sections 3–5 go beyond that missing sufficient condition and prove an actual failure of the physical upper comparison.

## 3. Original homogeneous four-cycle

Use the cycle \(1-2-3-4-1\), all edges of coupling \(J>0\), and \(X=\sigma_1+\sigma_2+\sigma_3+\sigma_4\). Write
\[
\theta=\tanh J,\quad
g=\frac{\theta+\theta^3}{1+\theta^4},\quad
h=\frac{2\theta^2}{1+\theta^4},\quad
C=4+8g+4h,\quad \lambda=1+2g^2+h^2.
\tag{PX10}
\]
Here \(g,h\) are the adjacent and opposite original spin correlations. The high-temperature expansion has empty/full-cycle denominator \(1+\theta^4\); its two source-connecting paths have lengths one and three for adjacent vertices and two and two for opposite vertices, giving PX10. The source factors are all \(C/16\). The overlap covariance has row sum \(\lambda\), so
\[
u_i=\lambda^{-1/2},\quad
A=\frac{C^2}{64\lambda},\quad
\ell_i=\frac12,\quad
Q=q_1+q_2+q_3+q_4,\quad V=\frac{Q}{2\sqrt\lambda}.
\tag{PX11}
\]
This uniform diagonal allocation is optimal: SG's cone optimizer \(K^{-1}h^{\rm source}=h^{\rm source}/\lambda\) is positive and constant. Also \(EQ^2=4\lambda\), so \(EV^2=1\). Thus PX11 is precisely the normalized positive compression of an optimal original coordinate experiment.

For the phase calculation set
\[
c=\cosh(2J),\quad \kappa=\tanh(2J),\quad
\mathcal Z=2c^4(1+\kappa^4)+12c^2+2.
\tag{PX12}
\]
The actual overlap probability is the doubled-domain partition weight divided by the square of the original partition function. Canceling a common factor sixteen gives:

| Overlap pattern | Number | Weight per pattern |
| --- | ---: | ---: |
| All equal, \(Q=\pm4\) | 2 | \(c^4(1+\kappa^4)\) |
| One sign at a single vertex, \(Q=\pm2\) | 8 | \(c^2\) |
| Two adjacent plus sites, \(Q=0\) | 4 | \(c^2\) |
| Two opposite plus sites, \(Q=0\) | 2 | \(1\) |

A three-vertex sign domain is a two-edge path. Adjacent plus/minus pairs form two disjoint edges, whereas opposite pairs have no internal edges. An all-equal pattern gives the free cycle factor \(1+\kappa^4\). These exhaust the sixteen patterns and sum to \(\mathcal Z\).

The moments \(P,M\) are deterministic given \(Q\), except at zero:
\[
(P,M)=
\begin{cases}
(2+2\kappa,\,2+2\kappa),&\text{adjacent pairs},\\
(2,\,2),&\text{opposite pairs}.
\end{cases}
\tag{PX13}
\]
Both cases have \(r=0\), while their values of \(m\) differ. At \(Q=\pm2\), homogeneity makes the path/singleton moments independent of the singleton's location. At \(Q=\pm4\), one domain is the entire cycle and the other is empty. Therefore \(r\) is a function of \(Q\) on every pattern, while \(m\) is not.

## 4. Exact positive excess

The relevant probabilities are
\[
\Pr(Q=0)=\frac{4c^2+2}{\mathcal Z},\qquad
p=\Pr(\text{adjacent}\mid Q=0)=\frac{2c^2}{2c^2+1}.
\]
At zero, the difference of the two possible \(m\) values is \(4\kappa/C\). Hence
\(\operatorname{Var}(m\mid Q=0)=16\kappa^2p(1-p)/C^2\).
All other conditional variances vanish, and PX6 gives
\[
\boxed{\quad
\Delta_Q-\delta_X=:\gamma_J
=\frac{64\kappa^2c^2}{C^2\mathcal Z(2c^2+1)}>0
\qquad(J>0).
\quad}
\tag{PX14}
\]
Thus this compression preserves the entire noiseless odd predictor and removes a nonzero even component that distinguishes sign-domain geometry. Removing that component increases the contrast beyond its physical value.

## 5. A finite Gaussian-time certificate

Observe the same scalar
\(S_t=Z_0+\sqrt t\,Q/(2\sqrt\lambda)\).
Its five conditional means have adjacent spacing \(\sqrt{t/\lambda}\). Nearest-mean decoding gives
\[
\Pr(\widehat Q\ne Q)\le2e^{-t/(8\lambda)}.
\tag{PX15}
\]
Since \(|XX'|\le16\), \(|r_Q|\le16/C\). The posterior minimizes squared prediction error, so
\[
E\operatorname{Var}(r_Q\mid S_t)
\le E(r_Q-r_{\widehat Q})^2
\le\frac{2048}{C^2}e^{-t/(8\lambda)}.
\tag{PX16}
\]
Both noisy predictors are conditional means of their corresponding \(Q\)-predictors. Therefore
\[
\Delta_{S_t}
=\Delta_Q-E\operatorname{Var}(r_Q\mid S_t)
+E\operatorname{Var}(m_Q\mid S_t),
\]
and
\[
\boxed{\quad
\Delta_{S_t}\ge\delta_X+\gamma_J
-\frac{2048}{C^2}e^{-t/(8\lambda)}.
\quad}
\tag{PX17}
\]
The explicit finite time
\(t_J=8\lambda\log(1+4096/(C^2\gamma_J))\)
consequently satisfies
\[
\boxed{\quad \Delta_{S_t}>\delta_X+\gamma_J/2
\qquad(t\ge t_J).\quad}
\tag{PX18}
\]
All original couplings, weights, normalization and allocation remain fixed. No infinite observation strength is needed.

The full coordinate output still satisfies the inherited \(\Delta_{Y_t}\le\delta_X\). Hence this same construction also proves \(\Delta_{S_t}>\Delta_{Y_t}\): deterministic positive linear postprocessing can increase the contrast. It does not increase either individual explained variance.

## 6. Corrected interface and scope

For any compression \(S=S(Y)\) of an actual coordinate output, orthogonality gives
\[
\Delta_S-\Delta_Y
=E\operatorname{Var}(m_Y\mid S)-E\operatorname{Var}(r_Y\mid S).
\tag{PX19}
\]
A valid, possibly crude physical transfer is thus
\[
\boxed{\quad \delta_X\ge\Delta_S-E\operatorname{Var}(m_Y\mid S).\quad}
\tag{PX20}
\]
A scalar even-response bound and the retained odd credit PX8 do not pay this discarded-even term. A positive scalar contrast remains a statement about its actual information experiment until that cost, or an alternative conditional sign, has been proved.

[retained-response-24.md](retained-response-24.md), CA7–CA22, develops the full nonlinear scalar response under this actual law. [overlap-signal-24.md](overlap-signal-24.md), MP9–MP11, also detects a collective scalar mode on the original critical mesh that stays separated from independent inputs. Neither conclusion changes PX5 or repairs the counterexample by reinterpreting the output distribution.

PX14–PX18 reject a universal all-time physical comparison after positive collective compression. They do not exclude a uniform small-time comparison with additional structure, a quantitatively paid approximate compression, or the original full-coordinate program. They do not refute the fixed critical cubic target.

## Provenance

The complete-overlap phase law and identity PX4 are the inherited AV/GA mechanism, also recorded in [overlap-moment-21.md](overlap-moment-21.md). The odd signal projection is GA19. The universally FKG-preserving Gaussian Gram classification, rank obstruction and signed-difference negative-gain example are CM3–CM19 and NC1–NC8 in [overlap-signal-14.md](overlap-signal-14.md); their relevant scope was read for this extension.

The new result is the unchanged-credit positive compression paired with an exact original-source failure of its upper physical comparison, including its optimal normalized allocation and explicit finite-time certificate. PX5 and PX19–PX20 give the conditional-covariance bookkeeping required for a corrected use. No independent audit or numerical scan was performed.

