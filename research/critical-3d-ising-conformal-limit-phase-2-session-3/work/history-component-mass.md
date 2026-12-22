# First-contact comparison for the complete deletion partition

Date: 2026-10-31 (Asia/Shanghai; 2026-10-30 UTC).
Prepared from main at 7e25f32cca0c7ca3ae544f35f52f77f0015fc45a,
then reconciled with the same-unit recovery on main at
db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879.
The root guide and unit ENTRY.md were read in full.
This is an author derivation, not an independent review or a
bibliographic-priority claim. The original problem remains open.

## 1. Recovery boundary and actual increment

The recovered eleventh-batch [NI] already proves
\(E\sum_j s_j^2\le C_f\eta_R\), including the entire intermediate
and terminal deletion history. Recovered [SI] already derives the
fine-source/history TV and entropy obstruction, its resolution
requirement, and the ordinary independent pin collision coupling on
\(T_R^2\eta_R\to0\). Those are existing results; they are not new
claims of this note. Their complete relevant finite proofs were read
when the recovery became available.

The increment here is **pointwise in the two observed vertices**.
For the actual deletion partition driven by any nonnegative source,
\[
 \boxed{\quad
 \mathbb P_H^w\{x,y\text{ belong to one deleted component}\}
       \le G_H(x,y).
 \quad}
 \tag{HM1}
\]
The proof combines first-contact stopping with the exact
visit/correlation-loss-square identity CE8, adopted through NI20.
It gives an explicit nonnegative formula for the difference in HM1.
In particular, for any nonnegative comparison source \(z\), which
need not equal the driving source \(w\),
\[
 \boxed{\quad
 E_H^w\sum_j\left(\sum_{x\in C_j}z_x\right)^2
       \le \mu_H\left(\sum_xz_x\sigma_x\right)^2.
 \quad}
 \tag{HM2}
\]
Thus the universal finite bound for the driving source improves
from \(2v_H\) in NI7 to \(v_H\).

Keeping the original two-point factor in the independent source-pair
incidence event yields the separate estimate
\[
 \boxed{\quad
 r_H\le\frac{\mathfrak b_H}{v_H},\qquad
 \mathfrak b_H=\sum_{x,y}w_xw_yG_H(x,y)^2.
 \quad}
 \tag{HM3}
\]
For the prescribed critical smooth source,
\(\mathfrak b_R\le C_f\chi_R^{-1/2}\le C_fR^{-1/2}\).
This supplies a polynomial incidence error and a lower information
rate \(\frac12\log\chi_R-O_f(1)\), in addition to the recovered
\(\log(1/\eta_R)-O_f(1)\) bound. No comparison of these two rates
is assumed.

HM1 also gives a **relative** comparison for any independent
source-pair bias on separated vertices, without division by its
possibly small total mass. This is stronger than applying the
unweighted \(O(\eta_R)\) incidence estimate to a rare response law.
It still requires an independent deletion-history experiment and
does not identify an actual response component with a history step.

The main response consequence is stronger than a conditional spatial
cutoff statement. Combining HM1 with the already paid **actual
three-marker** correlation bounds in TG gives:

- At any fixed positive normalized time, all three true response
  positions lie in three different components of an independently
  sampled complete deletion history, except with probability
  \(O_{f,T}(\eta_R^2)\). The response mass itself can be only of
  order \(B_R\).
- For the entire time axis, the corresponding error is
  \(O_f(\min\{\eta_R,\chi_R^{-1/2}\})\).

The same fixed-time conclusion applies to the ordinary iid prefix
\(\lceil T W_R\rceil\). These statements retain the complete
response record and the complete independent deletion history; the
event uses its two real observed source positions and real arrival
position. Their derivation is HM26–HM31 below. They close the
independent-coupling, fixed-window co-membership cost left as
\(O(\eta_R/B_R)\) in recovered SI24, without claiming independence
from the response's own current component.

## 2. Finite experiment and exact inherited identity

Let H be a finite zero-field ferromagnetic pair-Ising graph with
finite nonnegative couplings. The driving coefficients \(w_x\ge0\)
are fixed and not all zero. In each free induced remainder D retain
these same coefficients and internal couplings, and set
\[
 X_D=\sum_{x\in D}w_x\sigma_x,\qquad
 v_D=\mu_DX_D^2,\qquad
 c_D(x)=\mathbf1_{\{x\in D\}}\mu_D(X_D\sigma_x).
 \tag{HM4}
\]
Use exactly CO1–CO2: sample the ordered source pair with probability
\(w_aw_bG_D(a,b)/v_D\), then one sourced current and one independent
sourceless current, and retain their complete marked union
component C with both internal integer currents. Remove C and
sample anew in the actual free remainder. Repeated source marks
retain their marked vertex. At source extinction append cemetery
records up to \(m=|\{x:w_x>0\}|\).

Fix distinct vertices \(x,y\in D\), with \(v_D>0\). Write
\(g=G_D(x,y)\), and zero-extend all remainder correlations at
removed vertices. If \(D'=D\setminus C\), put
\(r=g-G_{D'}(x,y)\ge0\). The exact inherited identities are
\[
 \begin{split}
 Q_D(x\in C)&=\frac{c_D(x)^2}{v_D},&
 Q_D(y\in C)&=\frac{c_D(y)^2}{v_D},\\
 Q_D(x,y\in C)+E_{Q_D}r^2
     &=\frac{2g\,c_D(x)c_D(y)}{v_D}.
 \end{split}
 \tag{HM5}
\]
The first line is TN6. The second line is session-4 CE8, with its
finite three-field coefficient proof reproduced in recovered NI20.
It is the exact positive remainder behind TN6's two-point visit
inequality. The original source-sum denominator and repeated-mark
scope are retained.

No new monotonicity of a complete current law is used.
Ordinary zero-field GKS gives \(r\ge0\) and \(G_D(x,y)\le G_H(x,y)\).
Distinct vertices have \(g<1\) in the finite graph with finite
couplings, since every spin configuration has positive probability.

## 3. The exact first-contact deficit

Before either vertex is removed, condition on the actual past. Define
\[
 \begin{gathered}
 a=Q_D(x\in C),\qquad b=Q_D(y\in C),\qquad
 d=Q_D(x,y\in C),\qquad u=a+b-d,\\
 U=\{x\in C\text{ or }y\in C\},\qquad N=U^c.
 \end{gathered}
 \tag{HM6}
\]
Here u is the probability of removing at least one endpoint in the
next draw. On U the remainder correlation is zero, so \(r=g\).
Hence HM5 becomes
\[
 d+g^2u+E(r^2\mathbf1_N)
  =\frac{2g\,c_D(x)c_D(y)}{v_D}
  =g(u+d)-\frac{g[c_D(x)-c_D(y)]^2}{v_D}.
\]
Rearranging gives the exact nonnegative gap
\[
 \boxed{\quad
 gu-d=\Lambda_D(x,y):=
 \frac{E_{Q_D}(r^2\mathbf1_N)
           +g[c_D(x)-c_D(y)]^2/v_D}{1-g}\ge0.
 \quad}
 \tag{HM7}
\]
In particular,
\[
 d\le gu.
 \tag{HM8}
\]
The contribution \(g^2u\) in the square-loss identity is essential:
using only TN6's inequality would give the weaker factor
\(\min\{1,g/(1-g)\}\). HM7 accounts both for loss of correlation
without touching either observed vertex and for inequality of the
two actual source-response rows.

Now let \(\tau\) be the first deletion index containing x or y,
and put \(\tau=\infty\) if source extinction occurs first. The
indicator \(V_j=\mathbf1_{\{\tau\ge j\}}\) is predictable. By
conditional expectation,
\[
 \begin{split}
 p_{\rm same}(x,y)
   &:=P(x,y\text{ in one }C_j)
     =E\sum_{j=1}^m V_jd_j,\\
 P(\tau\le m)&=E\sum_{j=1}^m V_ju_j.
 \end{split}
 \tag{HM9}
\]
Consequently HM8 already gives
\(p_{\rm same}(x,y)\le G_H(x,y)P(\tau\le m)\le G_H(x,y)\).

There is a more informative exact completion. Let
\(g_j=G_{D_j}(x,y)\) and \(r_j=g_{j-1}-g_j\), both zero-extended,
and let \(N_j\) be the event that draw j removes neither endpoint.
Pathwise telescoping before the first endpoint removal gives
\[
 G_H(x,y)
 =E[g_m;\tau>m]
    +E\sum_{j=1}^mV_jr_j\mathbf1_{N_j}
    +E[g_{\tau-1};\tau\le m].
 \tag{HM10}
\]
The final term equals
\(E\sum_jV_jg_{j-1}u_j\). Combining it with HM7 and HM9 yields
\[
 \boxed{
 \begin{split}
 G_H(x,y)-p_{\rm same}(x,y)
 &=E[g_m;\tau>m]\\
 &\quad+E\sum_{j=1}^m V_j
       \bigl[r_j\mathbf1_{N_j}
               +\Lambda_{D_{j-1}}(x,y)\bigr]\ge0 .
 \end{split}}
 \tag{HM11}
\]
For a cemetery step use \(\Lambda=0\). The residual term handles
zero-source vertices that can remain after source extinction. If
both observed vertices have positive driving weight, then
\(P(\tau\le m)=1\) and that residual term vanishes.

For \(x=y\), the co-membership event is simply that x is deleted,
so its probability is at most \(G_H(x,x)=1\). This proves HM1
including the diagonal. It also establishes the stopped refinement
\[
 p_{\rm same}(x,y)
 \le G_H(x,y)P(\tau\le m)
 \quad\text{for distinct }x,y.
 \tag{HM12}
\]
No bound on the number of deletion steps occurs anywhere.

## 4. A comparison source and a rare pair law

The components \(C_j\) are disjoint. For any deterministic \(z_x\ge0\),
Tonelli and HM1 give
\[
 \begin{split}
 E_H^w\sum_j\left(\sum_{x\in C_j}z_x\right)^2
 &=\sum_{x,y}z_xz_y\,p_{\rm same}(x,y)\\
 &\le\sum_{x,y}z_xz_yG_H(x,y).
 \end{split}
 \tag{HM13}
\]
This proves HM2. The comparison source may live partly outside the
driving source support; those vertices need not all be deleted.
If z is itself random but independent of the deletion history,
condition on z first. This includes a spatial mask supplied by
an independently sampled native probe.

For \(z=w\), write \(s_j=\sum_{x\in C_j}w_x\). Then
\(E\sum_js_j^2\le v_H\). The entrywise domination HM1 does not
assert positive-semidefinite order between the covariance matrices,
so arbitrary signed z is not included. Nor does HM1 give a
coupling in which the entire deletion partition refines an FK
partition.

More generally, let \(\lambda(x,y)\ge0\) be any finite measure on
ordered pairs, chosen independently of the deletion history. It
need not be the ordinary second-moment source law. Then
\[
 (\mathbb P_H^w\otimes\lambda)
      \{x,y\text{ in one }C_j\}
 \le\sum_{x,y}\lambda(x,y)G_H(x,y).
 \tag{HM14}
\]
If an event \(A\subset H^2\) is supported on pairs at distance at
least L, put \(g_H(L)=\sup_{|x-y|\ge L}G_H(x,y)\). HM14 gives
\[
 \boxed{\quad
 (\mathbb P_H^w\otimes\lambda)(A\text{ and co-membership})
       \le g_H(L)\lambda(A).
 \quad}
 \tag{HM15}
\]
Thus the error is relative to the mass of A itself. For critical
nearest-neighbor three-dimensional free boxes,
\(g_H(L)\le C/(1+L)\), uniformly in H.

If \(\lambda\) is a response-pair submeasure of mass \(m_\lambda>0\),
then the exact normalized consequence is
\[
 \boxed{\quad
 \frac{(\mathbb P_H^w\otimes\lambda)(\text{co-membership})}
      {m_\lambda}
 \le
 \frac{\lambda\{|x-y|<L\}}{m_\lambda}+\frac{C}{1+L}.
 \quad}
 \tag{HM16}
\]
There is no additional \(\eta_R/m_\lambda\) or \(B_R^{-1}\) loss.
Accordingly, once a particular response law has a proved relative
separation estimate, its independent-history incidence comparison
is paid at that same relative scale, even if its total mass tends
to zero. This statement does not supply the separation estimate
by itself. If the response construction reads this same deletion
history, the independence premise is absent and HM16 cannot simply
be applied.

## 5. A polynomial refinement of recovered incidence information

Use the original driving-source pair law and the CO variance-clock
selection:
\[
 p_H(x,y)=\frac{w_xw_yG_H(x,y)}{v_H},\qquad
 \Pi_{\mathcal H}=\sum_j\frac{\delta_j}{v_H}
                        \delta_{(a_j,b_j)},\qquad
 E\Pi_{\mathcal H}=p_H.
 \tag{HM17}
\]
Here \(\mathcal H\) is the entire retained history,
\(\delta_j=v_{j-1}-v_j\), and the selected index is discarded.
Let \(P=P_0(d\mathcal H)\Pi_{\mathcal H}(de)\) and
\(Q=P_0\otimes p_H\), exactly as in recovered SI3.

Every selected pair lies in its own deleted component, so the
co-membership event E has \(P(E)=1\). Under the independent law,
the new pointwise comparison gives
\[
 \begin{split}
 r_H:=Q(E)
 &=\frac1{v_H}\sum_{x,y}w_xw_yG_H(x,y)p_{\rm same}(x,y)\\
 &\le\frac1{v_H}\sum_{x,y}w_xw_yG_H(x,y)^2
   =\frac{\mathfrak b_H}{v_H}.
 \end{split}
 \tag{HM18}
\]
SI5 also gives \(r_H\le S_2(H)/v_H\), so both bounds may be retained.

The support-event and entropy arguments are the existing SI6–SI8,
now with the sharper available incidence parameter:
\[
 \boxed{
 d_{\rm TV}(P,Q)\ge(1-\mathfrak b_H/v_H)_+,\qquad
 I_P(\mathcal H;e)\ge
       [\log(v_H/\mathfrak b_H)]_+ .}
 \tag{HM19}
\]
Here \(d_{\rm TV}=\frac12\|P-Q\|_1\), and logarithms are natural.
For completeness, conditional support implies
\(D(\Pi_{\mathcal H}\Vert p_H)\ge
\log[1/p_H(E_{\mathcal H})]\); expectation and Jensen then give
\(I\ge\log(1/r_H)\). The two laws have exactly the same source-pair
marginal, so this is genuinely mutual information.

Similarly, for a predetermined q-cell source-pair label L, the
recovered SI12 resolution proof and SO10 imply
\[
 qB_H\ge
 3(1-\mathfrak b_H/v_H-2\varepsilon)_+^2
 \tag{HM20}
\]
whenever an event of \((\mathcal H,L)\) approximates E with error
at most \(\varepsilon\) under each of P and Q.
The entropy and resolution method is not new here; the polynomial
incidence input is. No bounded-complexity classifier is constructed,
and HM20 is not a positive Binder floor.

## 6. The critical rate and the precise recovery interface

Keep the prescribed infinite-state variance normalization
\(w_R(x)=f(x/R)/\sqrt{V_R}\), where f is fixed, nonzero,
nonnegative, smooth, and compactly supported. The existing PE4–PE5
and PC28 estimates give
\[
 V_R\asymp_f R^3\chi_R,\qquad
 \|w_R\|_2^2\le C_f/\chi_R,\qquad
 \chi_R\ge cR,\qquad G(0,z)\le C/(1+|z|).
 \tag{HM21}
\]
They require no critical exponent to exist.

The bubble contraction can be kept explicit. For \(L\ge1\),
Cauchy–Schwarz gives
\(\sum_xw_R(x)w_R(x+z)\le\|w_R\|_2^2\). Split at distance L and
use the inverse-distance two-point bound:
\[
 \begin{split}
 \mathfrak b_R
 &\le \|w_R\|_2^2\sum_{|z|\le L}G(0,z)^2
       +\frac C L\sum_{x,y}w_R(x)w_R(y)G(x,y)\\
 &\le C_f\left(\frac{L+1}{\chi_R}+\frac1L\right).
 \end{split}
 \tag{HM22}
\]
The three-dimensional inverse-square shell sum is \(O(L+1)\).
Choosing L of order \(\sqrt{\chi_R}\) proves the already used
contraction
\[
 \mathfrak b_R\le C_f\chi_R^{-1/2}\le C_fR^{-1/2}.
 \tag{HM23}
\]
The new use is HM18's co-membership kernel, not a new bubble estimate.

Fix R and exhaust free outer boxes H using these same coefficients.
Then \(v_{H,R}\to1\) and
\(\mathfrak b_{H,R}\le\mathfrak b_R\). HM19 gives
\[
 \begin{split}
 \liminf_{H\uparrow\mathbb Z^3}d_{\rm TV}(P_{H,R},Q_{H,R})
       &\ge1-\mathfrak b_R,\\
 \liminf_{H\uparrow\mathbb Z^3}I_{P_{H,R}}(\mathcal H;e)
       &\ge[\log(1/\mathfrak b_R)]_+
        \ge\tfrac12\log\chi_R-O_f(1).
 \end{split}
 \tag{HM24}
\]
Recovered NI1 and SI5 also give
\(r_{H,R}\le C_f\eta_R/v_{H,R}\). The combined incidence error is
therefore \(\min\{\mathfrak b_R,C_f\eta_R\}/v_{H,R}\);
the corresponding entropy lower bound is the larger of the two
separate logarithmic bounds. Neither rate is assumed to dominate.

The stronger pointwise comparison also improves recovered NI18's
separated-pair interface. For every original source-pair event
\(A_R\) supported on \(|x-y|\ge\varepsilon R\),
\[
 P_0\otimes p_H(A_R\text{ and different history components})
 \ge\left(1-\frac{C}{1+\varepsilon R}\right)p_H(A_R).
 \tag{HM25}
\]
This is relative even for small \(p_H(A_R)\), whereas the recovered
\(p_H(A_R)-C_f\eta_R/v_H\) estimate was absolute. The actual size
of a desired original source window is still a separate issue.

All bounds are finite experiments uniform in the outer box,
followed by exhaustion at fixed R and then \(R\to\infty\).
No unique infinite-domain full deletion chain is constructed.
HM1 concerns history co-membership and HM2 a nonnegative quadratic
source mass. Neither controls the original one-component four-source
collision from below or compresses the collective screening into
a bounded number of independent original components.

## 7. Three real response positions in different history components

### Finite record and exact correlation payment

Adopt the actual compensated pure nonlinear three-source measures
TG3–TG4, whose total masses are denoted by \(m_H^0(T)\) and
\(m_H^{\rm iid}(N)\). In the ordinary Poisson experiment,
\[
 \mathcal R_T^0(dt,dA,i,j,k)
 =\mathbf1_{\{t\le T\}}Q_t^0(dA)\,
   \frac{w_iw_jw_k q_{ijk}(A)}{1+m_k^A}\,dt,
 \quad
 q_{ijk}(A)=-\kappa_{3,\mu_A}(\sigma_i,\sigma_j,\sigma_k)\ge0.
 \tag{HM26}
\]
The positive pin background \(\mu_A\) is the original conditional
Ising measure, and \(Q_t^0\) is the ordinary original-rate pin law.
The three physical positions \((Z_1,Z_2,Z_3)=(i,j,k)\) are the two
observed source marks and the actual arriving pin. Full underlying
pin histories and the full ML current lift can be retained; HM26
is their genuine three-position projection, not a replacement law.

Generate a separate complete deletion history with law
\(\Gamma_H^w\), independently of this entire response experiment.
Let \(\mathsf{Bad}\) be the event that some pair among the three
positions is in the same historical component. Conditional on the
full response record, HM1 and the union bound give
\[
 \Gamma_H^w(\mathsf{Bad}\mid\text{response record})
       \le\sum_{1\le a<b\le3}G_H(Z_a,Z_b).
\]
The inherited TG14 estimate, applied separately to every one of
these three *real* pairs, therefore proves
\[
 \boxed{
 \begin{split}
 (\Gamma_H^w\otimes\mathcal R_T^0)(\mathsf{Bad})
       &\le3T^2 M_H^2 v_H,\\
 (\Gamma_H^w\otimes\mathcal R_N^{\rm iid})(\mathsf{Bad})
       &\le\frac{3N(N-1)}{W^2}M_H^2v_H.
 \end{split}}
 \tag{HM27}
\]
Here \(M_H=\max_{w_x>0}c_H(x)\). TG14 uses the original zero-field
kernel \(G_H\), exactly the kernel in HM1. A pinned covariance or
an independent-position surrogate is not substituted. Repeated
positions are automatically included among bad records.

Normalize by the actual positive response mass. For example,
\[
 (\Gamma_H^w\otimes\widehat{\mathcal R}_T^0)(\mathsf{Bad})
       \le\frac{3T^2M_H^2v_H}{m_H^0(T)}.
 \tag{HM28}
\]
For the prescribed critical source, TG's fixed-window mass lower
bound is \(m_R^0(T)\ge c_TB_R\), with the analogous ordinary iid
bound at \(N_R=\lceil TW_R\rceil\). TG16 gives
\(M_R^2/B_R\le C_f\eta_R^2\). Thus, after the usual outer-box
exhaustion, for each fixed \(T>0\),
\[
 \boxed{\quad
 (\Gamma_R^w\otimes\widehat{\mathcal R}_{R,T})
    \{Z_1,Z_2,Z_3\text{ lie in three different history components}\}
       \ge1-C_{f,T}\eta_R^2.
 \quad}
 \tag{HM29}
\]
The notation abbreviates the ordered finite-experiment limit and
does not construct a new infinite-volume history. HM29 holds for
both the ordinary Poisson response and the stated iid prefix.
The complete-record extension changes no estimate: the inequality
preceding HM27 already conditions on every retained response label.

The same argument works in TG's paid growing root windows whenever
the actual mass obeys \(m_R^0(T_R)\ge c_\varepsilon B_RT_R^2\);
the two factors \(T_R^2\) in HM27–HM28 cancel. The iid statement
uses its separately paid TG mass lower bound. An arbitrary growing
window without that lower bound is not included.

### Entire-time response and the actual third-slot denominator

Let \(\mathcal R_\infty\) be the entire-time version of HM26 and
let \(n_H=\mathcal R_\infty(1)>0\). IP30–IP31 give its exact
initial-pair balance
\[
 \mathcal R_\infty^{12}(x,y)+\mathcal A_H(x,y)
       =w_xw_yG_H(x,y),\qquad \mathcal A_H\ge0.
\]
The other two pair marginals need not obey this identity with
coefficient one. Instead, symmetry of \(q_{ijk}\) and the bounds
\(1\le1+m_i^A\le2\) give, pointwise in A and time,
\[
 \frac{q_{ijk}(A)}{1+m_k^A}
       \le2\frac{q_{ikj}(A)}{1+m_j^A}.
\]
Sum over j and integrate to obtain
\[
 \mathcal R_\infty^{13}(x,y)
       \le2w_xw_yG_H(x,y),\qquad
 \mathcal R_\infty^{23}(x,y)
       \le2w_xw_yG_H(x,y).
 \tag{HM30}
\]
Thus the actual arriving position is retained with the precise
factor two, rather than being silently given the initial-pair law.

Set
\(\Theta_H=\sum_{x,y}w_xw_yG_H(x,y)p_{m same}(x,y)\).
HM1 gives \(\Theta_H\le\mathfrak b_H\), and recovered SI5 gives
\(\Theta_H\le S_2(H)\). Applying the three respective pair bounds
with coefficients 1, 2 and 2 gives the full-time theorem
\[
 \boxed{\quad
 (\Gamma_H^w\otimes\widehat{\mathcal R}_\infty)
           (\mathsf{Bad})
       \le\frac{5\Theta_H}{n_H}
       \le\frac{5\min\{\mathfrak b_H,S_2(H)\}}{n_H}.
 \quad}
 \tag{HM31}
\]
All factors are finite actual-model quantities. In the critical
family, inherited IP15 gives
\(n_R\ge1-(2A_f+1)\eta_R\), recovered NI1 gives
\(S_2(H,R)\le C_f\eta_R\), and HM23 bounds \(\mathfrak b_R\).
Hence the full-time normalized bad probability is
\[
 O_f\bigl(\min\{\eta_R,\chi_R^{-1/2}\}\bigr)\longrightarrow0.
 \tag{HM32}
\]
No truncation of the time axis is needed. After forgetting times,
the entire-time ordinary iid position law agrees with this one
by the actual jump/Poisson-compensator identity in IP30; HM31 has
the same position-law consequence there.

### Exact boundary of this response gain

Recovered SI24 applied an absolute whole-history source-mass bound
to a rare fixed-time response marginal, giving a possible
\(\eta_R/B_R\) loss. HM27 instead pays the original correlation
under the actual marked response measure before normalization.
TG16 makes that cost \(O(\eta_R^2)\) relative to the true
Binder-sized mass. For the full-time law, the positive initial-pair
balance and the explicit denominator permutation pay all three
pairs directly.

The deletion history must be sampled independently of the complete
response record. In the response's own current lift, its first two
marks lie in the same response component by construction; HM29
says that an independent deletion partition separates those marks
with high probability. It does not permit replacing that response
component by a historical one. No original single-component
positive collision amplitude follows.

The full-time \(O(\eta_R)\) part of HM32 is also an immediate
combination of recovered NI/SI with the old IP31 denominator bound;
it is recorded as an interface consequence, not a new mass theorem.
The polynomial alternative and the fixed-window relative
\(O(\eta_R^2)\) estimate use the new pointwise HM1 comparison.

## 8. Source and increment ledger

- Recovered [NI], at main
  db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879:
  NI5–NI7 give the exact masked source-mass balance;
  NI8–NI12 already give the critical \(O(\eta_R)\) all-history
  mass estimate. NI20 reproduces and adopts the exact finite CE8
  correlation-square/visit identity from session 4. Its full
  displayed coefficient argument and conventions were read.
- Session-4 [CE], fixed commit
  0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12, blob
  06c0560463da5ef012a78d7ad74412eafcef79fc:
  CE8 is the inherited identity HM5, with provenance retained
  through NI20. It is not claimed as this note's discovery.
- Recovered [SI], same refreshed main:
  SI6–SI12 already prove the fine-history support, entropy and
  resolution consequences from an incidence bound; SI13–SI15
  already pay ordinary Poisson/iid full-record collision errors
  through \(S_2\). This note does not re-publish those as new.
- [TN], TN6–TN7, and [CO], CO1–CO10, at the initial baseline:
  the one-point visit law, original marked deletion kernel,
  finite extinction horizon and exact source marginal.
- [SO], SO8–SO10: coarse-label concentration used in HM20.
- [PE], PE2–PE5, and [PC], PC28: the source normalization,
  susceptibility comparison and bubble contraction in HM21–HM23.
- [TG], TG1–TG19 and TG20–TG21, at the initial baseline, blob
  defef5712e4cb060ca32be03e55226cfb68bb43e:
  the actual compensated three-marker law, all three pair
  projections, original-correlation payment, and the already paid
  fixed-window/root-window mass. The complete used definitions and
  finite proofs were read. HM27 is a new use of those estimates
  with an independent whole deletion history.
- [IP], IP8–IP17 and IP30–IP31, fetched at the refreshed main,
  blob 8aef2fcadb512e99c5bfddc6fa7a88bc93ccacc0:
  the entire-time positive nonlinear mass, covariance balance and
  actual arrival-slot convention. HM30 reproduces the precise
  factor-two denominator permutation; it is already stated after
  IP31, not newly claimed as a three-pair marginal theorem.

The genuinely new steps are the exact local first-contact defect
HM7, its whole-history completion HM11, the resulting sharp
pointwise covariance bound HM1/HM2, and its relative and polynomial
incidence applications HM15–HM25, and the relative marked-response
comparison HM27–HM32. The earlier conditional
history-source-incidence-criterion.md remains historically correct;
its source-square condition was already supplied by recovered NI,
not first solved by this continuation.

No positive Binder amplitude, fixed pure-power limit, full
sequence uniqueness, OS completion or conformal covariance is
claimed. No numerical extrapolation or additional independent audit
was used.

[NI]: native-intermediate-geometry.md
[SI]: history-source-incidence.md
[CE]: https://github.com/TheorySwampland/ising-model-cache/blob/0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/current-exposure-budget.md
[CO]: current-occupation-law.md
[SO]: source-occupation-concentration.md
[TN]: terminal-native-response.md
[PE]: pin-evolution.md
[PC]: pin-complement-scale.md
[TG]: three-source-response-geometry.md
[IP]: independent-pin-flow.md
