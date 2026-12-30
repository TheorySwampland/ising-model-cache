# Centered production pays the original ordinary pin clock

Date: 2026-10-29, America/Los_Angeles. Sixteenth exploration batch.
Starting main: be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
The complete unit entry was read. Other units remain read-only.
These are author derivations adopting the unchanged finite balances
specified below; this is not an independent certification or a
literature-priority claim.

## 1. Result on the original source

Keep the original critical free nearest-neighbor Ising state, a
fixed nonzero nonnegative compact smooth source, and its actual
variance-one normalization. Retain the notation of OA, NP and OD:
\[
 X_R=\sum_iw_{R,i}\sigma_i,\quad F_R(t)=\log\mu e^{tX_R},
 \quad K_R=-\kappa_4(X_R)>0,\quad
 M_R=\sup_i\mu(X_R\sigma_i),\quad
 \varepsilon_R=M_R^2/K_R\longrightarrow0.
 \tag{OC1}
\]
The maximum includes all vertices. Ordinary independent Poisson
visits have rates \(w_{R,i}\), ordinary iid visits have probabilities
\(w_{R,i}/W_R\), and \(W_R=\sum_iw_{R,i}\). Repeated visits remain
in the input. Write \(\mathscr I_R^0(t)\) for the exact cumulative
nonlinear pin response, with each denominator \(1+m_i\) retained.

The new finite estimate, specialized to variance one, is
\[
 \boxed{\quad
 \sup_{0<t\le T}
 \frac{1-F_R''(t)-\mathscr I_R^0(t)}{K_Rt^2}
       \le\sqrt{M_RT+2\varepsilon_R}.
 \quad}
 \tag{OC2}
\]
It holds for every finite \(T>0\). Consequently the original
cumulative comparison holds on every window
\(M_RT_R\to0\). This removes OD3's additional
\(\varepsilon_RT_R^2\to0\) requirement.

Let \(b_R\) be the largest inverse squared Lee--Yang zero
parameter. Since \(K_R\le6b_R\), the paid \(\varepsilon_R\to0\)
already implies \(M_R/\sqrt{b_R}\to0\). Thus, for every fixed
\(0<c<\sqrt3\), without a new original-model premise,
\[
 \boxed{\quad
 \sup_{0<t\le c/\sqrt{b_R}}
 \left|\frac{\mathscr I_R^0(t)}{1-F_R''(t)}-1\right|
                    \longrightarrow0.
 \quad}
 \tag{OC3}
\]
There is also an every-count cumulative version, and an additive
comparison at the original physical capture clock; see Sections 7
and 8. The result does not identify the unaveraged production rate,
prove a positive Binder amplitude, or resolve the full conformal
limit.

The mechanism is a classical centered two-replica correlation
inequality, applied before a compensating mean term is introduced,
and a Poisson insertion identity for the actual nonlinear response.
The resulting budget has the independent-block scaling required
by TB. No retained periodic pin record is substituted for ordinary
input.

## 2. A centered fourth-cumulant upper at every nonnegative field

Fix any finite ferromagnetic pair Ising model with nonnegative
fields. Let \(C_{ij}\) be its centered covariances. For two
independent replicas \(\sigma,\sigma'\), put
\[
 q_i=\tfrac12(\sigma_i-\sigma_i'),\qquad
 t_i=\tfrac12(\sigma_i+\sigma_i'),\qquad
 D=\{i:q_i\ne0\}.
 \tag{OC4}
\]
The inequality needed here is Lebowitz's two-replica inequality
[(2.5b), printed p. 89][L74]:
\[
                 \operatorname{Cov}(q_aq_b,q_iq_j)\ge0.
 \tag{OC5}
\]
The following argument states its hypotheses and covers repeated
indices explicitly.

Conditional on \(D\), the \(q\)-spins are a zero-field Ising
model on \(D\) with couplings \(2J\); the \(t\)-spins on
\(D^c\) have couplings \(2J\) and fields \(2h\). The set law is
\[
 P(D)=\frac{Z_D(0,2J)Z_{D^c}(2h,2J)}{Z_\Lambda(h,J)^2}.
 \tag{OC6}
\]
For nonnegative couplings and fields, the finite-set partition
function is log supermodular:
\[
 Z_U Z_V\le Z_{U\cup V}Z_{U\cap V}.
 \tag{OC7}
\]
One direct proof suffices here. Write the intersection and the two
exclusive pieces as \(A,B,C\). Start with \(C\) decoupled from
\(A\cup B\); then
\(\log Z_{ABC}+\log Z_A-\log Z_{AB}-\log Z_{AC}=0\).
Turn on the \(A\)--\(C\) edges. Each derivative is the corresponding
pair expectation on \(A\cup B\cup C\) minus that on
\(A\cup C\), and is nonnegative by GKS monotonicity under adding
the extra vertices and their nonnegative interactions. Finally
turn on \(B\)--\(C\) edges, which occur only in \(Z_{ABC}\);
their derivatives are nonnegative by GKS. This proves (OC7).
Complementation preserves its inequality, so (OC6) is an FKG set
law.

For all labels, including \(a=b\), define
\[
 f_{ab}(D)=E[q_aq_b\mid D]
 =\begin{cases}
   \langle\sigma_a\sigma_b\rangle_{D,0,2J},&a,b\in D,\\
   0,&\text{otherwise}.
  \end{cases}
 \tag{OC8}
\]
This is nonnegative and increasing in \(D\) by GKS. When
\(a=b\), it is \(\mathbf1_{\{a\in D\}}\), not the constant
one. Conditional GKS gives
\(E[q_aq_bq_iq_j\mid D]\ge f_{ab}(D)f_{ij}(D)\), with
all overlaps between the two pairs retained. FKG for (OC6) then
gives (OC5). This also proves the version with a repeated label
inside either pair; conditional spin squares reduce to one only
after membership in \(D\) has been checked.

Let \(\kappa_4(a,b,i,j)\) denote the centered fourth cumulant
in the original one-replica state. Direct expansion of the two
independent replicas gives
\[
 \operatorname{Cov}(q_aq_b,q_iq_j)
  =\frac18\kappa_4(a,b,i,j)
     +\frac14(C_{ai}C_{bj}+C_{aj}C_{bi}).
 \tag{OC9}
\]
For example, the fourth moment of the \(q\)'s is one eighth
of the one-replica centered fourth moment plus its three centered
covariance pairings. Subtracting
\(E q_aq_b E q_iq_j=C_{ab}C_{ij}/4\) yields (OC9).
Thus (OC5) proves
\[
 -\kappa_4(a,b,i,j)
        \le2(C_{ai}C_{bj}+C_{aj}C_{bi}).
 \tag{OC10}
\]
For the same actual nonnegative source \(X=\sum_aw_a\sigma_a\),
contract only with its original nonnegative weights. With
\(d_i=\operatorname{Cov}(X,\sigma_i)\),
\[
 \boxed{\qquad
   -\kappa_4(X,X,\sigma_i,\sigma_j)\le4d_id_j.
 \qquad}
 \tag{OC11}
\]
This is an upper bound on the negative fourth cumulant, not an
assertion that the fourth cumulant has a prescribed sign.
Nonnegative residual fields and plus pins satisfy its hypotheses.
One may either remove the pinned vertices, retaining the induced
nonnegative fields, or take their fields to infinity. The constant
part of \(X\) disappears from all cumulants and covariances.

## 3. Actual production and the pin denominator

Start now from the finite zero-field graph and nonnegative source
of OA/NP. Retain
\[
 \begin{gathered}
 v=\mu X^2>0,\quad K=-\kappa_4(X)>0,\quad
 G_{ij}=\mu(\sigma_i\sigma_j),\quad c_i=\mu(X\sigma_i),\\
 M=\max_i c_i,\quad
 \beta=\sum_{ij}w_iw_jG_{ij}c_ic_j\le vM^2.
 \end{gathered}
 \tag{OC12}
\]
In a conditional state with plus pins \(A\) and residual field
\(\theta w\), use
\[
 \begin{gathered}
 m_i=E_{A,\theta}\sigma_i,\quad a_i=1+m_i,\quad
 C_{ij}=\operatorname{Cov}_{A,\theta}(\sigma_i,\sigma_j),\\
 d_i=\operatorname{Cov}_{A,\theta}(X,\sigma_i),\quad
 k_i=-\kappa_{3,A,\theta}(X,X,\sigma_i),\quad
 H_{ij}=-\kappa_{3,A,\theta}(X,\sigma_i,\sigma_j),\\
 q_{ij}=\kappa_{4,A,\theta}(X,X,\sigma_i,\sigma_j),\quad
 \delta_i=d_i/a_i,\quad \zeta_i=k_i/a_i,\\
 \mathcal K=\sum_iw_i\zeta_i,\qquad
 \mathfrak f=\sum_iw_i m_i\zeta_i.
 \end{gathered}
 \tag{OC13}
\]
FKG/GHS gives \(C,d,k,H,m_i\ge0\), \(a_i\ge1\),
\(C_{ij}\le G_{ij}\), and \(d_i\le c_i\).
The quantity \(\mathfrak f\) is the exact denominator part
\(\mathfrak k-\mathcal K\) of the positive variance balance.

The exact hard-pin update OA14, divided by the updated
\(a_i\), gives, with \(\mathsf D_{ij}=a_ia_j+C_{ij}\),
\[
 \Delta_j\zeta_i
 =\frac{-q_{ij}
       -C_{ij}(\zeta_i+\zeta_j+2\delta_j^2)
       -2H_{ij}\delta_j}{\mathsf D_{ij}}.
 \tag{OC14}
\]
Indeed \(a_i(A+j)=\mathsf D_{ij}/a_j\); substituting
OA14's formula for \(k_i(A+j)\) and subtracting \(k_i/a_i\)
gives exactly (OC14). This includes already pinned sites and
repeated labels.

Use PM17's actual symmetric production, now also allowing the
fixed nonnegative residual field:
\[
 \Gamma_{ij}=\tfrac12(\Delta_j\zeta_i+\Delta_i\zeta_j),\quad
 p_{ij}=[\Gamma_{ij}]_+,\qquad
 P_G(A,\theta)=\sum_{ij}w_iw_jG_{ij}p_{ij}(A,\theta).
 \tag{OC15}
\]
Every term after \(-q_{ij}\) in (OC14) is nonpositive.
Consequently (OC11) proves the centered, mean-free bound
\[
 \boxed{\quad
 0\le p_{ij}\le\frac{4d_id_j}{\mathsf D_{ij}}\le4d_id_j,
 \qquad
 P_G(A,\theta)\le4\sum_{ij}w_iw_jG_{ij}d_id_j\le4\beta.
 \quad}
 \tag{OC16}
\]
The positive diagonal is absent: \(\Gamma_{ii}=-\zeta_i\).
An already pinned location has zero increments in either slot.
The bound concerns actual production rather than the larger
compensated tensor \(\Pi\). It therefore never creates the
global \(m^2\) term of OD18.

## 4. Poisson insertion gives a direct response bound

Let \(N_j(s)\) be the independent Poisson visit counts of means
\(sw_j\), and \(A_s=\{j:N_j(s)>0\}\). For fixed
\(s,\theta\ge0\), write
\(r_\theta(s)=E\mathcal K(A_s,\theta)\). GHS, followed by
the exact single-pin influence, gives pathwise
\[
 m_i(A_s,\theta)\le\theta c_i+\sum_jN_j(s)G_{ij}.
 \tag{OC17}
\]
The field part follows by integrating its covariance from zero.
Each subsequent pin adds \(C_{ij}/a_j\le G_{ij}\).
Including repeated visits only increases the upper bound.

The elementary Poisson insertion identity is
\[
 E[N_j(s)\zeta_i(A_s,\theta)]
          =sw_j E\zeta_i(A_s+j,\theta).
 \tag{OC18}
\]
Multiply (OC17) by the nonnegative \(w_i\zeta_i\), sum,
and use (OC18). The part without a jump sums to
\(s\sum_iw_ic_i E\zeta_i\le sM r_\theta(s)\).
Symmetry of the original kernel \(G_{ij}\) converts the
remaining weighted jumps exactly to \(\Gamma_{ij}\). Hence
\[
 \boxed{\begin{aligned}
 E\mathfrak f(A_s,\theta)
 &\le M(s+\theta)r_\theta(s)
       +sE\sum_{ij}w_iw_jG_{ij}\Gamma_{ij}(A_s,\theta)\\
 &\le M(s+\theta)r_\theta(s)+sE P_G(A_s,\theta)\\
 &\le M(s+\theta)r_\theta(s)+4s\beta.
 \end{aligned}}
 \tag{OC19}
\]
There is no absence probability, absorption factor, discarded
history, or change of the input law in this calculation.

## 5. Finite horizon bound with the physical response retained

Adopt only the exact positive balance OA11 and the integrated
regression estimate NP10:
\[
 \begin{gathered}
 A(t):=v-F''(t)-\mathscr I^0(t)=D(t)+E(t)\ge0,\\
 D(t)=\int_0^t E\mathfrak f(A_s,t-s)\,ds,\qquad
 E(t)\le2M J(t)+vM^2t^2,\\
 J(t)=F'(t)-tF''(t)=\int_0^t u[-F'''(u)]\,du,\qquad
 H(T)=\int_0^T J(u)\,du.
 \end{gathered}
 \tag{OC20}
\]
The shifted cumulative balance, OA/NP's unchanged finite
inequality, is
\[
 I_\theta(s):=\int_0^s r_\theta(u)\,du
                  \le F''(\theta)-F''(\theta+s).
 \tag{OC21}
\]
In particular its integral over \(s+\theta\le T\) is at most
\(J(T)\), exactly as in OD23.

Integrate (OC19) over that triangle and then use (OC20):
\[
 \boxed{\begin{aligned}
 L_D(T):=\int_0^T D(t)\,dt
       &\le MTJ(T)+\frac23\beta T^3,\\
 L_A(T):=\int_0^T A(t)\,dt
       &\le MTJ(T)+2MH(T)
                  +\left(\frac23\beta+\frac13vM^2\right)T^3.
 \end{aligned}}
 \tag{OC22}
\]
The constant \(2/3\) is \(4\int_{s+\theta\le T}s\,ds\,d\theta/T^3\).
The physical quantities \(F',J,H\) remain explicit. In
particular the previous \(M^2\int u^2F'(u)^2\,du\) cost is
absent because (OC16) bounds the actual centered production.

The original physical bound \(0\le-F'''(t)\le Kt\) gives
\(J(T)\le KT^3/3\) and \(H(T)\le KT^4/12\). Therefore
\[
 \frac{L_A(T)}{KT^3}
       \le\frac{MT}{2}+\frac{2\beta}{3K}+\frac{vM^2}{3K}.
 \tag{OC23}
\]
Both \(C(t)=v-F''(t)\) and \(\mathscr I^0(t)\) are
nondecreasing, with \(A=C-\mathscr I^0\ge0\) and
\(0\le C'(t)\le Kt\). OD29--OD30's elementary triangle
recovery consequently gives
\[
 \frac{A(t)}{Kt^2}\le\sqrt{\frac{2L_A(t)}{Kt^3}}.
\]
Combining it with (OC23), for every \(T>0\), proves
\[
 \boxed{\quad
 d(T):=\sup_{0<t\le T}\frac{A(t)}{Kt^2}
  \le\sqrt{MT+\frac{4\beta}{3K}+\frac{2vM^2}{3K}}
  \le\sqrt{MT+\frac{2vM^2}{K}}.
 \quad}
 \tag{OC24}
\]
This recovers a cumulative curve; it does not differentiate its
error to infer a production-rate comparison.

## 6. Original-model passage and the first Lee--Yang clock

Fix \(R\), retain the infinite-state source coefficients, and
exhaust by finite free outer boxes. The finite source support
makes each conditional moment, ordinary pin expectation and
fixed finite time integral converge as in OA/NP. The finite
parameters satisfy \(v_H\to1\), \(K_H\to K_R\),
\(M_H\to M_R\), and \(\beta_H\to\beta_R\); the last sum
has only original source coordinates. For \(M_H\), monotonicity
and approximation of any fixed vertex give convergence to the
global supremum. All bounds precede this limit. Only afterwards
may the horizon depend on \(R\). This proves (OC2).

The adopted original-source facts are
\(M_R\to0\), \(W_R\to\infty\),
\(1\le M_RW_R\le A_f\), and
\(\varepsilon_R\to0\). No new spatial or magnetization
exponent is used. Every \(M_RT_R\to0\) therefore gives
\(d_R(T_R)\to0\).

For completeness, the Lee--Yang product coefficients obey
\[
 2\sum_\ell\lambda_{R,\ell}=1,\qquad
 K_R=12\sum_\ell\lambda_{R,\ell}^2\le6b_R,
 \qquad b_R=\max_\ell\lambda_{R,\ell}.
 \tag{OC25}
\]
It follows that
\[
 \frac{M_R}{\sqrt{b_R}}\le\sqrt{6\varepsilon_R},\qquad
 d_R(c/\sqrt{b_R})
      \le\sqrt{c\sqrt{6\varepsilon_R}+2\varepsilon_R}.
 \tag{OC26}
\]
For \(0<c<\sqrt3\), NP29 gives, on this whole interval,
\[
 1-F_R''(t)\ge\tfrac12\gamma_cK_Rt^2,
 \qquad \gamma_c=\frac{1-c^2/3}{(1+c^2)^3}>0.
 \tag{OC27}
\]
Equations (OC26)--(OC27) prove (OC3), with relative error at
most \(2d_R(c/\sqrt{b_R})/\gamma_c\). This is a same-clock
identification of the physical cumulative response with ordinary
pin response. The already established session-3 lower bounds
and \(M_R/\sqrt{b_R}\to0\) are credited; the new conclusion
is the uniform relative identification without OD39's extra
root budget. The mass \(K_R/b_R\) may still tend to zero.

## 7. Every iid cumulative count on the enlarged window

Retain OD5's exact sequences
\[
 S_{R,n}=\frac1{W_R}\sum_{j=0}^{n-1}k_{R,j},\qquad
 J_{R,n}=\frac1{W_R}\sum_{j=0}^{n-1}g_R(j/W_R),
 \qquad g_R=-F_R'''.
 \tag{OC28}
\]
Both vanish at \(n=0,1\). The unchanged response-weighted
Poisson comparison OD33--OD38 uses only cumulative monotonicity,
\(\mathscr I_R^0\le C_R\), \(C_R'(t)\le K_Rt\), and
\(d_R(2T)\). Thus (OC24) may be substituted directly into
that argument. Taking its \(\delta_R=W_R^{-1/4}\), the
range \(W_R\le n\le T_RW_R\) has relative error bounded by
\[
 C\left[d_R(2T_R)+W_R^{-1/4}
                    +e^{-c\sqrt{W_R}}+W_R^{-1}\right].
\]
For \(2\le n\le W_R\), use OA4's unchanged fixed-window
every-count rate result and sum its errors. Hence, whenever
\(M_RT_R\to0\),
\[
 \boxed{\quad
 \sup_{2\le n\le\lfloor T_RW_R\rfloor}
 \frac{|S_{R,n}-J_{R,n}|}{K_Rn(n-1)/W_R^2}
                       \longrightarrow0.
 \quad}
 \tag{OC29}
\]
For bounded or smaller \(T_R\), the same assertion follows
from the fixed-window result; the displayed argument covers the
growing case. At \(T_R=c/\sqrt{b_R}\), (OC27)'s rate version
gives \(J_{R,n}\ge\gamma_cK_Rn(n-1)/(2W_R^2)\), so
\(S_{R,n}/J_{R,n}\to1\) uniformly on the corresponding
every-count interval. There is no assertion about unaveraged
\(k_{R,n}\) on that root interval.

## 8. The actual physical capture clock is paid additively

Relative normalization by \(Kt^2\) alone does not pay an
order-one capture comparison when \(Kt^2\) is large. The
retained response in (OC22) gives a separate absolute estimate:
\[
 \frac{L_A(t)}t
       \le3MF'(t)+vM^2t^2=:\mathcal B(t),
 \tag{OC30}
\]
using \(J(u)\le F'(u)\le F'(t)\) for \(u\le t\) and
\(\beta\le vM^2\).

The same original Lee--Yang product used in OA30 gives
\[
 g(t)=-F'''(t)
  =4\sum_\ell\lambda_\ell^2t
                      \frac{3-\lambda_\ell t^2}
                           {(1+\lambda_\ell t^2)^3},
 \qquad 0\le tg(t)\le\frac32v.
 \tag{OC31}
\]
Indeed \(|3-y|\le3(1+y)\) and
\(y/(1+y)^2\le1/4\) bound the absolute contribution to
\(tg(t)\) by \(3\lambda_\ell\); summing uses
\(2\sum\lambda_\ell=v\). Thus for \(0<\delta\le1/2\),
\(C(t)-C((1-\delta)t)\le3v\delta\).
Monotonicity of \(\mathscr I^0\), averaged over that terminal
interval, proves
\[
 \boxed{\quad
 A(t)\le3v\delta+\frac{L_A(t)}{\delta t}
                \le3v\delta+\frac{\mathcal B(t)}\delta.
 \quad}
 \tag{OC32}
\]
In particular \(A(t)\le2\sqrt{3v\mathcal B(t)}\) whenever
\(\mathcal B(t)\le3v/4\), by choosing
\(\delta=\sqrt{\mathcal B(t)/(3v)}\); the case \(\mathcal B(t)=0\)
follows by letting \(\delta\downarrow0\).
Since \(F'(t)\le vt\), this also yields uniform additive
comparison on every \(MT\to0\) window, without division by
the Binder mass.

For the original critical source, use the already paid parameter
\(\eta_R=m_c(W_R\|w_R\|_\infty)\to0\) from GP30/PM13.
Ferromagnetic field comparison gives
\(F_R'(t)\le W_Rm_c(t\|w_R\|_\infty)\).
Set \(T_R=4W_R\eta_R\). Eventually
\(T_R\|w_R\|_\infty\le W_R\|w_R\|_\infty\), so
\[
 \begin{gathered}
 F_R'(T_R)\le W_R\eta_R,\quad
 F_R''(T_R)\le F_R'(T_R)/T_R\le\tfrac14,\\
 \mathcal B_R(T_R)\le3A_f\eta_R+16A_f^2\eta_R^2,
 \qquad
 0\le1-F_R''(T_R)-\mathscr I_R^0(T_R)
                          =O_f(\sqrt{\eta_R}).
 \end{gathered}
 \tag{OC33}
\]
Here \(\mathcal B_R(t)\) denotes (OC30), not the Binder cumulant.
Consequently ordinary cumulative response agrees with the actual
physical response at this clock, whose mass is at least \(3/4\);
its ratio to that response tends to one. This is the new
same-clock comparison. The previous session-3 factor-two clock
comparison and near-full capture at \(2W_R\sqrt{\eta_R}\)
remain credited results, not new claims of this note.

## 9. Block scaling, scope and sources

For \(N\) independent copies with source
\(\widetilde X=N^{-1/2}\sum_aX^{(a)}\), TB gives
\(\widetilde K=K/N\), \(\widetilde M=M/\sqrt N\) and
\(\widetilde T=\sqrt N T\). The original zero-field
\(G_{ij}\) vanishes between different blocks, so
\[
 \widetilde\beta=\beta/N,\quad
 \widetilde M\widetilde T=MT,\quad
 \widetilde\beta/\widetilde K=\beta/K,\quad
 \widetilde M^2/\widetilde K=M^2/K.
 \tag{OC34}
\]
Thus every term of (OC24) is unchanged under exactly the
transformation that preserves the root response profiles. Unlike
OD39's old sufficient condition, the new criterion is consistent
with TB's independently replicated Curie--Weiss construction.

The new proof uses the centered replica inequality before
introducing the \(\Pi\) compensation. Merely retaining PM25's
negative mixed tensor term would not have given this proof:
its bracket \(d_im_j+d_jm_i-H_{ij}\) is
\(\operatorname{Cov}(X,\sigma_i\sigma_j)\ge0\), so the
global mean would still remain. The actual pin increment (OC14)
and the centered bound (OC11) remove that source of loss.

The following sources were adopted at their stated scopes:

* [Lebowitz 1974][L74], printed pp. 89--91, (2.5b) and its
  disagreement-set proof. The archived primary PDF was read;
  (OC6)--(OC9) state the necessary argument, including repeated
  labels, in the present notation. No novelty is claimed for
  this classical correlation inequality.
* [Ordinary pin asymptotics](ordinary-pin-asymptotics.md),
  OA11, OA14 and OA30: exact positive balance, mixed hard-pin
  update, and original Lee--Yang product/derivative bounds.
* [Natural pin time comparison](natural-pin-time-comparison.md),
  NP8--NP11 and NP29: shifted cumulative balance, integrated
  regression estimate with its variance factor, and the physical
  small-root lower bound.
* [Ordinary pin denominator](ordinary-pin-denominator.md),
  OD29--OD38: elementary cumulative recovery and response-weighted
  every-count transfer. Its old denominator upper is replaced,
  while these unchanged consequences are adopted.
* [Session-3 production measure][PM], blob
  6e145e66db52c39fab45df2c9d81a34486cec904, PM13 and PM17--PM18:
  paid original-source parameters and actual symmetric production.
  GP30 and [TB](pin-root-clock-budget.md), Section 5, retain the
  source record for the previously paid IP/RP capture conclusions.
* [Session-8 spatial locality][QSL], blob
  c821180cc8b4438230a83ccd39b113504366a5f3, was inspected for
  applicability. Its deterministic periodic retained kernel and
  inherited RT/HF premises do not supply a bound for the ordinary
  independent pin law here, and none of its conclusions is used.

Small finite-spin explorations helped identify the centered
inequality; no numerical observation enters the proof. The
unaveraged pointwise root-clock rate, positive Binder floor,
fixed pure-power amplitude and full conformal-limit target
remain open.

[L74]: https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf
[PM]: https://github.com/TheorySwampland/ising-model-cache/blob/be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-production-measure.md
[QSL]: https://github.com/TheorySwampland/ising-model-cache/blob/be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quadratic-spatial-locality.md
