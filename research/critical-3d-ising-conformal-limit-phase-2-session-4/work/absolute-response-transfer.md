# All-scale absolute response transfer through a monotone record shortfall

Date: 2026-10-30 UTC. Baseline:
main@dbd7f421b826bcaad5a90c724d0bde2847fcf375.
The complete unit ENTRY was reread. These are author derivations,
not an independent review or a literature-priority claim.

## 1. Result and relation to the preceding work

The ordinary scalar comparison is the adopted OA theorem.
The stronger recent OC theorem also identifies cumulative
ordinary and physical response on growing windows. Neither
scalar mass statement alone identifies the response-selected
full record.

This note removes the extra condition
\(M_R\mathfrak b_R/B_R\to0\) from the fixed-window full-record
comparison in [WP34--WP49][WP]. The original all-scale inputs
\[
 M_R\to0,\qquad \mathfrak b_R\to0,\qquad
 M_RW_R\le A_f,\qquad M_R^2/B_R\to0
\]
are sufficient. No Binder-vanishing assumption is needed.
For the same measures as WP31, the quantitative conclusion is
\[
 \boxed{
 \sup_{0<t\le T}
 \frac{\|\mathsf M_{P,R}^t-\mathsf M_{Q,R}^t\|_1}
      {B_Rt^2}
 \le C_{f,T}
       \left[\sqrt{\mathfrak b_R+M_R}
                         +\frac{M_R^2}{B_R}\right]
 \longrightarrow0
 }
 \tag{AT1}
\]
for every fixed \(T<\infty\), eventually in the original
critical source family.

The retained variables are time, every Poisson count with
its site and arrival time through that time, and all three
ordered response positions. The ordinary measure retains
its exact pin denominator. The comparison is with the
actual terminal-field record carrying the common terminal
pinned three-mark kernel. The separate, entrywise WP
posterior drift then gives the physical magnetic three-mark
projection on every scale as well.

The new cancellation uses the decreasing likelihood shortfall
\((1-L_t)_+\). A Poisson covariance identity charges only
downward jumps of the response. In the resulting insertion
calculation, unselected count pairs multiply the mean response;
the coincident-count correction is charged to the actual
positive response-production budget. This avoids dividing
the generic covariance bound
\(\sqrt{M_R\mathfrak b_RB_R}\) by \(B_R\).

The finite centered inequality in [OC4--OC16][OC], read with
its complete proof at
976572e071455ab92ea5c0dc8cb0996f9274673a, is used below.
Its scalar growing-window conclusions are credited but not
needed for AT1. The new full-record theorem remains a
fixed-normalized-window statement.

## 2. Finite setup and the unchanged laws

Start on a finite free zero-field ferromagnetic pair Ising
graph, with original nonnegative source weights:
\[
\begin{gathered}
 X=\sum_iw_i\sigma_i,\quad 0<v=\mu X^2\le1,\quad
 K=-\kappa_4(X)>0,\quad W=\sum_iw_i,\\
 G_{ij}=\mu(\sigma_i\sigma_j),\quad
 c_i=\sum_jw_jG_{ij}\quad(i\in V(H)),\qquad
 M=\max_{i\in V(H)}c_i,\\
 \alpha=\sum_iw_ic_i^2\le vM,\quad
 \mathfrak b=\sum_{ij}w_iw_jG_{ij}^2\le v,\quad
 \beta=\sum_{ij}w_iw_jG_{ij}c_ic_j\le vM^2.
\end{gathered}
\tag{AT2}
\]
The maximum \(M\) includes every spin vertex, including
zero-weight vertices, as in the adopted OA/OC bounds.
Zero-weight sites are omitted only from the pin support.
All sums over pin coordinates use the same original weights.
Replacing a source-support maximum in a preceding pin estimate
by this larger global maximum preserves that estimate.
Assume \(MW\le A_*\) when using a graph-uniform constant.

For a pin set \(A\), write
\[
\begin{gathered}
 m_i(A)=\mu_A\sigma_i,\quad m(A)=\mu_AX,\quad
 a_i(A)=1+m_i(A),\\
 d_i(A)=\operatorname{Cov}_{\mu_A}(X,\sigma_i),\quad
 k_i(A)=-\kappa_{3,\mu_A}(X,X,\sigma_i)\ge0,\\
 z(A)=-\kappa_{3,\mu_A}(X)=\sum_iw_i k_i(A),\qquad
 K_0(A)=\sum_iw_i k_i(A)/a_i(A).
\end{gathered}
\tag{AT3}
\]
Thus \(K_0\le z\le2K_0\). Already pinned slots have zero
mixed cumulants, and repeated visits have zero state increments.

Let \(Q_t\) be the full independent Poisson record of rates
\(w_i\). Its count vector is \(N\), and
\(A(N)=\{i:N_i>0\}\). Let \(P_t\) be the actual terminal-field
record of RP/UP/WP: first sample a spin from
\(\mu_t=e^{tX-F(t)}\mu\), then sample records of rates
\(2w_i\mathbf1_{\{\sigma_i=+\}}\) through time \(t\).
On the full record,
\[
 L_t(N)=\frac{dP_t}{dQ_t}
       =2^{\sum_iN_i}\mu(\sigma_{A(N)}=+)e^{-F(t)},
 \qquad E_{Q_t}L_t=1.
\tag{AT4}
\]
Arrival times conditional on the counts have the same law.
Different terminal horizons still define different posterior
bridges, not one evolving field-record process.

Use the notation
\[
\begin{gathered}
 r(t)=E_{Q_t}K_0(A_t),\qquad q(t)=E_{Q_t}z(A_t),\\
 I(t)=\int_0^t r(s)\,ds,\qquad g(t)=-F'''(t),\\
 p(t)=E_{Q_t}\sum_iw_i[\Delta_i z(A_t)]_+,\qquad
 \Delta_i f(A)=f(A+i)-f(A).
\end{gathered}
\tag{AT5}
\]
Here \(p\) is the actual positive jump rate of \(z\), not
the compensated production tensor of PM.

The response measures being compared are
\[
\begin{aligned}
 d\mathsf M_Q^t(s,\omega,x,y,i)
 &=ds\,Q_s(d\omega)\,
   \frac{w_xw_yw_iD_{xyi}(A_s)}{1+m_i(A_s)},\\
 d\mathsf M_P^t(s,\omega,x,y,i)
 &=ds\,P_s(d\omega)\,w_xw_yw_iD_{xyi}(A_s),\\
 D_{xyi}(A)&=-\kappa_{3,\mu_A}
                 (\sigma_x,\sigma_y,\sigma_i)\ge0,
 \qquad 0<s\le t .
\end{aligned}
\tag{AT6}
\]
The finite-measure variation norm has no factor \(1/2\).
Probability total variation below has the usual factor \(1/2\).

## 3. Finite inputs and the one-sided pin estimate

The following are the preceding finite-model bounds, with
their hypotheses unchanged. For \(0<t\le T\), \(v\le1\),
\(MW\le A_*\), and \(TM\le1/2\),
\[
\begin{gathered}
 q(t)\le2r(t)\le2e^{T^2/2}Kt,\\
 \int_0^t p(s)\,ds
       \le C_{A_*,T}(K+M^2)t,\qquad
 |\Delta_i z(A)|\le18v c_i,\\
 \operatorname{Var}_{Q_t}L_t
       \le C_Tt^2(\mathfrak b+Mt).
\end{gathered}
\tag{AT7}
\]
The first line is UP20. The next line is WP18 and WP23,
restricted to positive variation. The last line is WP12's
full-record replica second-moment theorem. The integrated
production bound does not assert a pointwise bound for \(p(t)\).

OA11 and OA26 additionally give the positive scalar gap and
its fixed-window estimate:
\[
 0\le \mathcal A(t):=v-F''(t)-I(t)
       \le C_T(KM+M^2)t^2.
\tag{AT8}
\]
UP17 gives \(E_{P_t}z(A_t)\le g(t)\). These are used only
at their scalar scopes.

The new relevant concurrent input is OC11:
\[
 -\kappa_{4,\mu_A}(X,X,\sigma_i,\sigma_j)
       \le4d_i(A)d_j(A).
\]
Its proof applies the classical centered two-replica
inequality
\(\operatorname{Cov}(q_aq_b,q_iq_j)\ge0\), with
\(q_i=(\sigma_i-\sigma_i')/2\), before introducing any
mean compensation. OC's disagreement-set proof covers
nonnegative fields, hard plus pins and repeated labels.
Together with the exact mixed pin update OA14, every
other term of which is nonpositive, it gives
\[
 \boxed{\qquad
       \Delta_j k_i(A)\le4c_i c_j .
 \qquad}
\tag{AT9}
\]
Only an upper bound is needed. No monotonicity of \(k_i\)
in the pin set is asserted.

For downward jumps of \(z\), the inherited PO mixed
fourth-cumulant upper and UP13 give
\[
 \boxed{
 [-\Delta_i z(A)]_+
 \le2m_i(A)z(A)+2m(A)k_i(A)
                   +3c_i k_i(A)+2c_i^3.
 }
\tag{AT10}
\]
Indeed PO9 contracted with the third source slot gives
\(\kappa_4(X,X,X,\sigma_i)
\le2m_i z+2m k_i\). Divide by \(a_i\ge1\) in UP13 and
use \(d_i\le c_i\). This does not assign a sign to that
fourth cumulant.

Finally the exact mean pin increment and \(C_{ij}^A\le G_{ij}\)
give, for every count vector,
\[
 m_i(A(N))\le B_i(N):=\sum_jG_{ij}N_j,\qquad
 m(A(N))\le C(N):=\sum_jc_jN_j.
\tag{AT11}
\]
Repetitions only enlarge the upper bounds.

## 4. The monotone likelihood shortfall

Inserting one count at \(i\) in the exact density AT4 gives
\[
 L_t(N+e_i)=(1+m_i(A(N)))L_t(N).
\tag{AT12}
\]
This also covers a repeated count: if \(i\in A(N)\), then
\(m_i=1\) and the factor is exactly two.

Set \(h_t(N)=(1-L_t(N))_+\). Nonnegative pin magnetizations
make \(h_t\) decreasing in every coordinate. More precisely,
\[
 0\le-\Delta_i h_t(N)\le m_i(A(N)).
\tag{AT13}
\]
When \(L_t(N)\le1\), the decrement is
\(\min\{1-L_t(N),L_t(N)m_i(A(N))\}\); when \(L_t(N)>1\)
it is zero. Thus the bound holds even across the cutoff.
Also
\[
 E_{Q_t}h_t=\tfrac12E_{Q_t}|L_t-1|
       \le\tfrac12\sqrt{\operatorname{Var}_{Q_t}L_t}.
\tag{AT14}
\]

For a coupling parameter \(0\le\theta\le1\), let
\[
 U_i\sim\operatorname{Pois}(\theta tw_i),\quad
 V_i,V_i'\sim\operatorname{Pois}((1-\theta)tw_i)
\]
be mutually independent, and put \(N=U+V\), \(N'=U+V'\).
Both marginals are \(Q_t\). A direct differentiation in
\(\theta\) of this shared-count construction proves the
Poisson covariance identity
\[
 \operatorname{Cov}_{Q_t}(f,h)
   =t\int_0^1\sum_iw_i
           E_\theta[\Delta_i f(N)\Delta_i h(N')]\,d\theta.
\tag{AT15}
\]
The derivative adding a shared count and removing the two
separate-count rates is exactly the product of increments.
At \(\theta=0\) the configurations are independent; at
\(\theta=1\) they coincide. This proves AT15 without a
limiting continuum or an assumption about response selection.

Apply AT15 with \(f(N)=z(A(N))\), \(h=h_t\). By AT13,
\[
 \operatorname{Cov}_{Q_t}(z,h_t)
 \le t\int_0^1\sum_iw_i
      E_\theta[[-\Delta_i z(A(N))]_+
                         m_i(A(N'))]\,d\theta.
\tag{AT16}
\]
Only downward response jumps are charged. The product
construction is an auxiliary covariance identity; it
does not replace either \(Q_t\) or \(P_t\).

## 5. Exact correlated-count insertions

All expectations in this section refer to the coupling in
AT15 at the fixed physical time \(t\). Write \(A=A(N)\).
Define deterministic row contractions
\[
\begin{gathered}
 S_i=\sum_jw_jG_{ij}c_j\le Mc_i,\qquad
 R_i=\sum_jw_jG_{ij}c_j^2\le MS_i,\\
 T_{jk}=\sum_iw_iG_{ij}G_{ik},\qquad
 H_j=T_{jj}\le c_j\le M.
\end{gathered}
\tag{AT17}
\]
Then
\(\sum_iw_ic_iS_i=\beta\),
\(\sum_{jk}w_jw_kT_{jk}=\alpha\), and
\(\sum_{jk}w_jw_kT_{jk}c_j=\beta\).

### 5.1 A local mean against a mixed response

Poisson insertion into the shared and separate counts gives
\[
\begin{split}
 E_\theta[B_i(N')k_i(A)]
 &=tc_i E_{Q_t}k_i(A)
      +\theta t\sum_jw_jG_{ij}E_{Q_t}\Delta_j k_i(A)\\
 &\le tc_i E_{Q_t}k_i(A)+4\theta t c_iS_i .
\end{split}
\tag{AT18}
\]
The last inequality is AT9. In particular,
\[
 \sum_iw_ic_i E_\theta[B_i(N')k_i(A)]
       \le tM^2q(t)+4\theta tM\beta .
\tag{AT19}
\]

One further insertion, now from \(C(N)\), gives exactly
\[
\begin{split}
 E_\theta[C(N)B_i(N')k_i(A)]
 ={}&t\sum_jw_jc_j
           E_\theta[B_i(N')k_i(A+j)]\\
 &+\theta t\sum_jw_jc_jG_{ij}E_{Q_t}k_i(A+j).
\end{split}
\]
The second term is the coincident shared-count correction.
Use AT9 on each inserted \(k_i\), then AT18, to obtain
\[
\begin{split}
 E_\theta[C(N)B_i(N')k_i(A)]
 \le{}&(t^2v c_i+\theta tS_i)E_{Q_t}k_i(A)\\
 &+4\theta t^2v c_iS_i
       +4t^2c_i^2\alpha+4\theta t c_iR_i .
\end{split}
\]
Summing with \(w_i\) therefore yields
\[
 \boxed{\begin{split}
 \sum_iw_iE_\theta[C(N)B_i(N')k_i(A)]
 \le{}&(t^2vM+\theta tM^2)q(t)\\
       &+4\theta t^2v\beta+4t^2\alpha^2
                            +4\theta tM\beta .
 \end{split}}
\tag{AT20}
\]
No factorization of the conditional response and the record
has been assumed in these insertions.

### 5.2 Two local means against the full response

Expanding the two count sums and keeping the one shared
occurrence separately gives the exact formula
\[
\begin{split}
 &E_\theta\left[z(A)\sum_iw_iB_i(N)B_i(N')\right]\\
 &=\theta t\sum_jw_jH_jE_{Q_t}z(A+j)\\
 &\quad+t^2\sum_{j,k}w_jw_kT_{jk}
       \left\{\theta E_{Q_t}z(A+j+k)
                    +(1-\theta)E_{Q_t}z(A+j)\right\}.
\end{split}
\tag{AT21}
\]
The formula includes \(j=k\): the first line on the
right is the same occurrence, whereas the double insertion
is the factorial second moment and retains repeated visits.

In the first term use
\[
 \sum_jw_jH_j E z(A+j)
 \le\mathfrak b\,q(t)
                  +M E\sum_jw_j[\Delta_j z(A)]_+
 =\mathfrak b\,q(t)+Mp(t).
\]
This is the response-weighted payment which matters.
Bounding every inserted response by \(18v c_j\) here
would instead create the unwanted \(M\mathfrak b\) cost.

For the double insertion, the no-log modulus in AT7 gives
\(z(A+j+k)-z(A)\le18v(c_j+c_k)\) and
\(z(A+j)-z(A)\le18v c_j\). The contractions in AT17 then
prove
\[
 \boxed{\begin{split}
 E_\theta\left[z(A)\sum_iw_iB_i(N)B_i(N')\right]
 \le{}&(\theta t\mathfrak b+t^2\alpha)q(t)
                +\theta tMp(t)\\
       &+18v(1+\theta)t^2\beta .
 \end{split}}
\tag{AT22}
\]
Thus unselected pairs contribute their ordinary first and
second count moments times the mean response. Their
correlation with the response is paid by \(Mp(t)\) and
\(\beta\le vM^2\).

The remaining elementary term is
\[
 \sum_iw_ic_i^3 E_\theta B_i(N')
       =t\sum_iw_ic_i^4\le tM^2\alpha.
\tag{AT23}
\]

## 6. A response-weighted covariance bound with no overlap ratio

Insert AT10 into AT16. The four resulting terms are bounded
using AT11, AT22, AT20, AT19 and AT23, respectively.
Taking \(0\le\theta\le1\), \(\alpha\le vM\), and
\(\beta\le vM^2\), gives the explicit finite inequality
\[
 \boxed{\begin{split}
 \operatorname{Cov}_{Q_t}(z,h_t)
 \le{}&
   [2t^2\mathfrak b+4vMt^3+5M^2t^2]q(t)
        +2Mt^2p(t)\\
 &\quad+88v^2M^2t^3+22vM^3t^2 .
 \end{split}}
\tag{AT24}
\]
For example the two-mean term contributes
\(2(\theta t\mathfrak b+t^2\alpha)q+2\theta tMp
+36v(1+\theta)t^2\beta\) before the outer factor \(t\).
The other product estimates contribute at most
\((2vMt^2+5M^2t)q+8vt^2\beta+8t^2\alpha^2
+20tM\beta+2tM^2\alpha\).
This accounts for the displayed constants. Optimizing
them is unnecessary.

The covariance itself may have either sign; AT24 is the
upper bound required for the likelihood shortfall.
Integrating it and using AT7 gives
\[
 \int_0^t\operatorname{Cov}_{Q_s}(z,h_s)\,ds
       \le C_{A_*,T}t^2
                     [K(\mathfrak b+M)+M^2],
       \qquad 0<t\le T .
\tag{AT25}
\]
In particular the only non-pointwise quantity is paid by
\[
 M\int_0^t s^2p(s)\,ds
       \le Mt^2 C_{A_*,T}(K+M^2)t.
\]
This is \(O_{A_*,T}(t^2(KM+M^2))\), since \(M\le1\).
There is no division by the Binder deficit in the finite
covariance calculation.

## 7. From the signed scalar balance to absolute full-record variation

Define the uncompensated absolute record cost
\[
 J_{\rm abs}(t)
       =\int_0^tE_{Q_s}[z(A_s)|L_s-1|]\,ds.
\]
The elementary identity \(|L-1|=(L-1)+2(1-L)_+\) gives
\[
\begin{split}
 E_{Q_s}[z|L_s-1|]
 &=E_{P_s}z-E_{Q_s}z
       +2q(s)E_{Q_s}h_s
       +2\operatorname{Cov}_{Q_s}(z,h_s)\\
 &\le g(s)-r(s)
       +q(s)\sqrt{\operatorname{Var}_{Q_s}L_s}
       +2\operatorname{Cov}_{Q_s}(z,h_s).
\end{split}
\tag{AT26}
\]
The first inequality uses \(E_{P_s}z\le g(s)\),
\(E_{Q_s}z\ge r(s)\), and AT14. There is no claim that
\(g(s)-r(s)\) is nonnegative at each time. Its integral
is the exact nonnegative OA gap \(\mathcal A(t)\).

Integrating AT26, the signed term is paid by AT8.
The likelihood mean term is bounded using AT7:
\[
 \int_0^t q(s)\sqrt{\operatorname{Var}_{Q_s}L_s}\,ds
       \le C_T Kt^2\sqrt{\mathfrak b+M}.
\]
Use AT25 for the remaining covariance. Since
\(\mathfrak b\le1\), \(M\le1\), the result is
\[
 \boxed{\quad
 J_{\rm abs}(t)
 \le C_{A_*,T}t^2
       [K\sqrt{\mathfrak b+M}+M^2],
       \qquad 0<t\le T,\quad TM\le\tfrac12 .
 \quad}
\tag{AT27}
\]
This is the absolute response-weighted likelihood estimate.
The scalar cancellation is retained until after the
monotone shortfall covariance has been controlled.

It remains to restore the ordinary denominator in AT6.
OC19 at residual field zero gives directly
\[
 E_{Q_s}[z-K_0]\le sMr(s)+4s\beta .
\tag{AT28}
\]
Its proof uses the same literal Poisson insertion as AT18
and the centered actual-production upper
\([\tfrac12(\Delta_j\zeta_i+\Delta_i\zeta_j)]_+
\le4d_id_j\), with \(\zeta_i=k_i/(1+m_i)\).
The full proof, including repeated and already pinned
coordinates, is OC14--OC19.
Alternatively the preceding WP28 pays the same
fixed-window order.

The common positive three-mark kernel in AT6 has total
mass \(z(A)\). Thus the triangle inequality and AT28
show
\[
\begin{split}
 \|\mathsf M_P^t-\mathsf M_Q^t\|_1
 &\le J_{\rm abs}(t)
              +\int_0^tE_{Q_s}[z-K_0]\,ds\\
 &\le C_{A_*,T}t^2
       [K\sqrt{\mathfrak b+M}+M^2].
\end{split}
\tag{AT29}
\]
This is the finite theorem behind AT1. It retains the
complete original count and time record, so it controls
all bounded measurable tests of that record and the
three response marks. It does not assert their
independence under the response-selected measure.

## 8. Original critical passage and the magnetic projection

At each fixed original source scale \(R\), first exhaust
finite free outer boxes, retaining the infinite-state
variance-one weights. The source support is finite.
All pin-conditioned spin moments converge, with plus-event
denominators bounded below by \(2^{-|A|}\).
Count expectations and the covariance interpolation converge
by Poisson exponential moments at this fixed source.
The finite likelihood second-moment bound is uniform in
the outer graph. Hence AT29 passes with
\(v_H\to1\), \(K_H\to B_R\), and
\(M_H\to M_R:=\sup_{i\in\mathbb Z^3}\mu(X_R\sigma_i)\).
For the last convergence, domain monotonicity bounds every
finite row by its infinite-state value; conversely, any
fixed vertex whose infinite row approximates the supremum
belongs to every sufficiently large outer box, and its row
converges. The already paid all-location row bound in
[SP7][SP] controls this global supremum.
Only afterwards is \(R\to\infty\).

The only current input is the already proved finite
modulus in WP18; it is passed as a spin-moment inequality.
No complete infinite current component is constructed.

The inherited critical bounds give
\[
\begin{gathered}
 M_R\to0,\quad\mathfrak b_R\to0,\quad
 M_RW_R\le A_f,\quad
 \frac{M_R^2}{B_R}\le C_f\eta_R^2\to0,\\
 \eta_R=m_c(W_R\|w_R\|_\infty).
\end{gathered}
\tag{AT30}
\]
Dividing AT29 by \(B_Rt^2\) proves AT1 on every scale.
The extra WP overlap condition is no longer required;
the dyadic density restriction in WP49 is therefore
unnecessary for this fixed-window retained-record theorem.
This is an improvement of that sufficient condition,
not a contradiction of WP's finite estimate.

For the physical magnetic measure
\[
 d\mathsf M_{\rm mag}^t(s,x,y,i)
 =ds\,w_xw_yw_i[-\kappa_{3,\mu_s}
                    (\sigma_x,\sigma_y,\sigma_i)],
\]
the entrywise WP35--WP39 theorem, with its explicit
posterior generator, gives
\[
 \operatorname{pr}_*\mathsf M_P^t\le\mathsf M_{\rm mag}^t,
 \qquad
 \|\mathsf M_{\rm mag}^t-\operatorname{pr}_*\mathsf M_P^t\|_1
       \le MKt^3+vM^2t^2.
\tag{AT31}
\]
Here \(\operatorname{pr}\) forgets the record only.
Combining AT29 and AT31 proves on all original scales
\[
 \boxed{\quad
 \sup_{0<t\le T}
 \frac{\|\mathsf M_{{\rm mag},R}^t
            -\operatorname{pr}_*\mathsf M_{Q,R}^t\|_1}
      {B_Rt^2}
 \le C_{f,T}
       \left[\sqrt{\mathfrak b_R+M_R}
                         +\frac{M_R^2}{B_R}\right]
 \longrightarrow0 .
 \quad}
\tag{AT32}
\]
Thus the marked projection is justified separately from
the scalar OA balance.

WP45's physical Lee--Yang lower bound is
\[
 \mathsf M_{{\rm mag},R}^t(1)
       =1-F_R''(t)
       \ge\frac{B_Rt^2}{2(1+T^2/2)^2},
       \qquad 0<t\le T.
\tag{AT33}
\]
Consequently the measures in AT1 and AT32 can be
normalized by their own masses, and the resulting
probability measures converge in total variation,
uniformly for \(0<t\le T\).
All denominators are paid by AT33 and the relative error.

If \(B_R\to0\), the physical derivative estimate UP31
additionally gives the rescaled time density \(2u\,du\)
on any fixed horizon \(0\le s\le t\). This scalar
linearization is already part of OA5. AT32 places it
within a three-mark comparison but does not make the
time and position marks independent.

For reference, the original source bounds
\(M_R\le C_f\sqrt{\chi_R}/R^{3/2}\),
\(\mathfrak b_R\le C_f\chi_R^{-1/2}\),
\(cR^{4/3}\le\chi_R\le CR^2\) also give the convenient
all-scale error upper
\[
 C_{f,T}\left[\sqrt{\mathfrak b_R+M_R}
                         +\frac{M_R^2}{B_R}\right]
       \le C_{f,T}[R^{-1/4}+\eta_R^2].
\tag{AT34}
\]
No rate for the critical magnetization continuity is
presumed in this display.

## 9. Sources and limitations

- [WP][WP], published at the starting baseline, supplies
  the finite full-record replica bound WP11--WP12,
  the no-log pin modulus WP18, integrated positive
  variation WP23, exact laws WP31, and the entrywise
  magnetic projection WP35--WP39. Those unchanged
  proofs are adopted, not independently re-audited.
  The new argument is the shortfall covariance
  AT15--AT27, which removes WP42's extra ratio.
- [OC][OC], blob bf8db8626edbd4d029e0f45ae10480a7215f032a
  at 976572e071455ab92ea5c0dc8cb0996f9274673a, was
  read in full. Only its classical centered
  two-replica inequality and actual pin-production
  proof OC4--OC19 are needed here. The existing
  same-clock scalar cumulative capture in OC33 is
  credited, not a result of AT29.
  At its full scalar scope, OC24 gives
  \(\sup_{t\le T}[1-F_R''(t)-I_R(t)]/(B_Rt^2)
  \le\sqrt{M_RT+2M_R^2/B_R}\);
  OC29 supplies every iid cumulative count whenever
  \(M_RT_R\to0\). OC3 therefore pays the relative
  cumulative comparison through \(c/\sqrt{b_R}\),
  \(0<c<\sqrt3\), without an extra root budget.
  OC33 pays the same-clock absolute comparison at
  \(4W_R\eta_R\), with error \(O_f(\sqrt{\eta_R})\)
  and physical response at least \(3/4\).
  For this scope adoption, the required [NP8--NP11
  and NP29][NP], shifted GP24 balance and OD29--OD38
  proofs were also read. These growing scalar
  conclusions do not assert a growing full-record
  law or unaveraged natural-clock rate.
- [OA][OA], read in full at its publication snapshot,
  supplies the positive ordinary balance OA11 and
  finite fixed-window estimate OA26. [UP][UP] gives
  the actual-record third-cumulant supermartingale
  and the ordinary pointwise upper. AT26 keeps their
  scalar scopes explicit rather than deducing
  a marked law from mass equality.
- [PO][PO] supplies the nonnegative-field mixed
  fourth-cumulant upper in AT10, as contracted
  explicitly in WP19. No sign of a higher conditional
  cumulant is added.
- [PM13][PM] and the original source estimates in
  [SS8--SS13][SS] and IC17 supply AT30 and AT34.
  The newly read session-3
  [weighted-pin-occupation-obstruction.md][WO]
  gives a deterministic minimum occupation cost.
  It is compatible with the present response-selected
  law but is not a premise of this proof.
- A publication refresh found session 3's complete
  [pin-formation-profile.md][PFp], blob
  f9afe65440cb4281b5ef9127ca8c09f920bf7860 at
  db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879.
  Its PFp4--PFp7 independently uses the same classical
  centered Lebowitz bound and one-sided mixed pin
  increment. Section 9 after PFp35 gives the uncontracted
  nonpositive posterior drift also used in WP35--WP39;
  that concurrent projection mechanism is credited.
  It explicitly concerns three-source projections,
  without a full-record lift. Its scalar and transport
  extensions, and the associated marked-response-clock
  and quenched-marked-clock notes, were read in full
  for scope and are recorded in the unit status.
  AT's additional argument is the absolute full-record
  shortfall calculation AT15--AT29, not a new claim
  for those shared pin or projection inequalities.

The constants in AT29 depend on the fixed horizon,
including the inherited fixed-window scalar and rate
bounds. The proof does not extend the absolute
full-record comparison to the growing physical
capture clock merely because OC identifies its scalar
mass. It also does not identify the initial
fourth-deficit tensor when \(W_Rt_R\) fails to vanish,
or remove response selection from the record.
No positive Binder floor, intrinsic pure-power
normalization, unique scaling field, or conformal
limit is proved.

[WP]: https://github.com/TheorySwampland/ising-model-cache/blob/dbd7f421b826bcaad5a90c724d0bde2847fcf375/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/response-weighted-profile.md
[OC]: https://github.com/TheorySwampland/ising-model-cache/blob/976572e071455ab92ea5c0dc8cb0996f9274673a/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/ordinary-pin-centered-production.md
[NP]: https://github.com/TheorySwampland/ising-model-cache/blob/976572e071455ab92ea5c0dc8cb0996f9274673a/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/natural-pin-time-comparison.md
[OA]: https://github.com/TheorySwampland/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/ordinary-pin-asymptotics.md
[UP]: https://github.com/TheorySwampland/ising-model-cache/blob/83b55f921701dceb94bec7b2797b804cd2b8f675/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/relative-pin-profile.md
[PO]: https://github.com/TheorySwampland/ising-model-cache/blob/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-driver-onset.md
[PM]: https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-production-measure.md
[SS]: https://github.com/TheorySwampland/ising-model-cache/blob/0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/source-separation.md
[SP]: https://github.com/TheorySwampland/ising-model-cache/blob/dbd7f421b826bcaad5a90c724d0bde2847fcf375/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/spatial-pressure-response.md
[WO]: https://github.com/TheorySwampland/ising-model-cache/blob/976572e071455ab92ea5c0dc8cb0996f9274673a/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/weighted-pin-occupation-obstruction.md
[PFp]: https://github.com/TheorySwampland/ising-model-cache/blob/db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-formation-profile.md
