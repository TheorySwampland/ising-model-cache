# Endpoint-preserving transport of the ordinary and magnetic response clocks

Date: 2026-10-30. Direction 3 continuation. The unit ENTRY was reread in full. This is an author derivation, not an independent review or a literature-priority claim. The original positive Binder amplitude and conformal-limit proposition remain unproved.

## 1. Result and distinction from the scalar comparison

The recovered eleventh-batch [pin-formation-profile.md][PFp] proves a scalar positive balance between ordinary independent hard-plus-pin response and physical magnetic response. This note keeps the two observed spin positions **before** contracting that balance.

The new finite statement is entrywise cumulative domination for every ordered source pair, not a consequence inferred from agreement of scalar masses. It gives an all-time coupling of the two normalized pure-response experiments which, except on the already-paid regression mass, preserves the exact microscopic source pair and makes magnetic response occur no later than ordinary pin response. The expected logarithmic delay on that matching event tends to zero for the original critical source. There is no additional overlap hypothesis and no division by a possibly vanishing Binder amplitude.

A second conclusion compares the annealed **total covariance-drop** clock with the magnetic clock while preserving the exact pair everywhere. Their pairwise logarithmic transport cost is O_f(sqrt(eta_R)). The companion [quenched-marked-clock.md][QM] uses this result to retain a single entire ordinary pin history and obtain joint space-time concentration.

These are transport statements, not total variation of time densities. The third, arriving-pin position and the complete current geometry are not preserved by this clock coupling. The full-record, fixed-window theorem in session 4's [response-weighted-profile.md][WP] has a different scope and an additional sufficient overlap condition; it is not assumed here.

## 2. Finite setup and the exact pair update

Let H be a finite free zero-field ferromagnetic pair-Ising graph with finite couplings. Fix a nonzero nonnegative source w of finite support S. Put

\[
 X=\sum_{i\in S}w_i\sigma_i,\quad v=\mu_HX^2>0,\quad
 K=-\kappa_{4,H}(X),\quad W=\sum_iw_i,\quad
 c_i=\mu_H(X\sigma_i),\quad M=\max_{i\in S}c_i.
 \tag{EC1}
\]

Every subsequent pin or field uses these unchanged coefficients. Let Q_s be ordinary independent Poisson arrivals of rates w_i, with visited set A_s. Repeated visits are retained in the input history and have zero state increment. For an actual plus-pin set A and residual field h>=0, let mu_{A,h} be the original spin law conditioned on sigma_A=+ and tilted by exp(hX). Define

\[
\begin{gathered}
 C_{ab}(A,h)=\operatorname{Cov}_{A,h}(\sigma_a,\sigma_b),\quad
 m_i=\mu_{A,h}\sigma_i,\quad r_i=1+m_i,\\
 q_{abi}=-\kappa_{3,A,h}(\sigma_a,\sigma_b,\sigma_i),\quad
 d_i=\operatorname{Cov}_{A,h}(X,\sigma_i),\\
 H_{ai}=-\kappa_{3,A,h}(\sigma_a,\sigma_i,X),\\
 k_{ab}=\sum_iw_iq_{abi},\quad
 k^0_{ab}=\sum_iw_iq_{abi}/r_i,\quad
 a_{ab}=\sum_iw_i C_{ai}C_{bi}/r_i^2,\quad
 f_{ab}=k_{ab}-k^0_{ab}=\sum_iw_i m_iq_{abi}/r_i.
\end{gathered}
\tag{EC2}
\]

FKG and nonnegative-field GHS give C,q,d,H,f,a>=0. Hard plus pins are limits of nonnegative fields. All repeated labels, including a=b, are included.

Binary conditioning, or two derivatives of log(1+m_i) in the a,b source directions, gives the exact identity

\[
 C_{ab}(A,h)-C_{ab}(A+i,h)
 =q_{abi}/r_i+C_{ai}C_{bi}/r_i^2.
 \tag{EC3}
\]

Consequently, with G_0 the ordinary arrival generator,

\[
 G_0C_{ab}=-k^0_{ab}-a_{ab},\qquad
 \partial_h C_{ab}=-k_{ab}.
 \tag{EC4}
\]

An already pinned slot has zero covariance and mixed cumulants. In particular EC3 is valid at repeated arrivals, with both sides zero. It is an entrywise identity; no claim that a difference of covariance matrices is positive semidefinite is needed.

## 3. An entrywise positive triangle

For e=(a,b) in S^2 write G_ab=mu_H(sigma_a sigma_b) and define cumulative measures

\[
\begin{aligned}
 F_e(T)&=\frac{w_aw_b}{v}[G_{ab}-C_{ab}(\varnothing,T)],\\
 I_e(T)&=\frac{w_aw_b}{v}\int_0^T E_{Q_s}k^0_{ab}(A_s,0)\,ds.
\end{aligned}
\tag{EC5}
\]

F_e is the physical magnetic pair-response CDF; its density is w_aw_b k_ab(empty,t)/v. I_e is the pair projection of the actual ordinary compensated three-source response. Both are nonnegative increasing functions starting at zero.

On the ordinary path evaluate C_ab(A_s,T-s). Its generator is -partial_h+G_0, not the actual terminal-field-record generator. EC4 therefore gives

\[
 E_{Q_T}C_{ab}(A_T,0)
 =C_{ab}(\varnothing,T)+\int_0^T E_{Q_s}(f_{ab}-a_{ab})(A_s,T-s)\,ds.
\]

Combine this with the hard-pin covariance telescope from EC3. The result is

\[
\boxed{
\begin{aligned}
 \Delta_e(T):=F_e(T)-I_e(T)&=D_e(T)+E_e(T)\ge0,\\
 D_e(T)&=\frac{w_aw_b}{v}\int_0^T E_{Q_s}f_{ab}(A_s,T-s)\,ds,\\
 E_e(T)&=\frac{w_aw_b}{v}\int_0^T E_{Q_s}
 [a_{ab}(A_s,0)-a_{ab}(A_s,T-s)]\,ds.
\end{aligned}}
\tag{EC6}
\]

Here the second sign is also entrywise. Indeed direct differentiation gives

\[
 -\partial_h a_{ab}
 =\sum_iw_i\left[
 \frac{H_{ai}C_{bi}+C_{ai}H_{bi}}{r_i^2}
 +\frac{2C_{ai}C_{bi}d_i}{r_i^3}\right]\ge0.
 \tag{EC7}
\]

Thus EC6 holds for every T>=0, every pair, and every finite original graph. In particular it can be summed against any nonnegative pair mask; the mask need not be a product source or a positive semidefinite matrix.

Let F(t)=log mu_H exp(tX), and let script I(T) be the scalar ordinary pure-response budget in variance units. Summing EC6 identifies its entire error exactly:

\[
 \Delta(T):=\sum_e\Delta_e(T)
 =\frac{v-F''(T)-\mathscr I(T)}v.
 \tag{EC8}
\]

The previously proved PFp17--PFp18 now pay the **sum of nonnegative pair errors**, without a cardinality factor:

\[
\begin{aligned}
0\le\Delta(T)&\le\frac{5MK}{3v}T^3+3M^2T^2, &&MT<1,\\
0\le\Delta(T)&\le7MT, &&MT\le1/2.
\end{aligned}
\tag{EC9}
\]

For example, sup over all pair masks 0<=g<=1 of the cumulative discrepancy is exactly Delta(T). This is not an estimate for variation on time times pair: the differences of the time derivatives need not have one sign.

## 4. Exact endpoint mass and the regression remainder

For a single complete ordinary path omega, let tau_i be the first arrival at i. Define three positive measures on time times ordered pair:

\[
\begin{aligned}
 \nu^v_{\omega,e}
 &=\frac{w_aw_b}{v}\sum_i
 [C_{ab}(A_{\tau_i-},0)-C_{ab}(A_{\tau_i},0)]\,\delta_{\tau_i},\\
 N_{\omega,e}
 &=\frac{w_aw_b}{v}\sum_i\frac{q_{abi}(A_{\tau_i-},0)}{r_i(A_{\tau_i-},0)}\,\delta_{\tau_i},\\
 R_{\omega,e}
 &=\frac{w_aw_b}{v}\sum_i\frac{C_{ai}(A_{\tau_i-},0)C_{bi}(A_{\tau_i-},0)}{r_i(A_{\tau_i-},0)^2}\,\delta_{\tau_i}.
\end{aligned}
\tag{EC10}
\]

By EC3, nu^v=N+R. At the final pin every source spin is fixed, so covariance telescoping gives, **on every path**,

\[
 \nu^v_{\omega,e}(1)=p_e:=w_aw_bG_{ab}/v,\qquad \sum_ep_e=1.
 \tag{EC11}
\]

This finite telescope is an elementary consequence of the inherited pin calculus, not a new current-occupation identity. It also explains why the pair marginal of the total-response-selected record is exactly independent of the whole ordinary input history. This is a different experiment from the variance-loss-selected source labels of a current deletion chain.

Write mathsf F_e=dF_e and mathsf I_e=dI_e. Compensating ordinary arrivals yields mathsf I_e=E N_{omega,e}. Let

\[
 r_e=E R_{\omega,e}(1),\quad n_e=p_e-r_e,\quad
 a=\sum_er_e,\quad n=1-a.
 \tag{EC12}
\]

The physical source field sends all source spins to plus as t tends to infinity. Therefore mathsf F_e has mass p_e, while mathsf I_e has mass n_e. The total magnetic measure mathsf F is a probability. The ordinary pure measure has mass n, and is normalized only when n>0. In the critical application n tends to one. The finite theorem itself allows n=0.

## 5. A finite-window ordered coupling, at relative response precision

Fix T>0 with f_T=sum_e F_e(T)>0, and put i_T=sum_e I_e(T), d_T=f_T-i_T. Complete the ordinary measure separately in each endpoint fiber:

\[
 J_e^T=\mathsf I_e|_{(0,T]}+\Delta_e(T)\delta_T.
 \tag{EC13}
\]

It has exactly the same endpoint mass F_e(T) as mathsf F_e restricted to (0,T]. For t<T its CDF is I_e(t)<=F_e(t); at T the two masses agree. Quantile coupling within each endpoint fiber consequently preserves the **exact** e and gives theta<=tau<=T. Its unnormalized mean delay is exactly

\[
 \sum_e\int(\tau-\theta)\,d\Gamma_e
 =\int_0^T\Delta(t)\,dt.
 \tag{EC14}
\]

The added endpoint atoms have total probability d_T/f_T. Removing their part of the coupling and filling the missing marginals arbitrarily gives a coupling of the actual normalized finite-window magnetic and pure ordinary laws such that

\[
\begin{gathered}
 P(\text{unmatched})\le d_T/f_T,\\
 e_{\rm mag}=e_{\rm pin},\quad\theta\le\tau\le T
 \quad\text{on the matched event},\\
 E[\mathbf1_{\rm matched}(\tau-\theta)/T]
 \le\frac1{Tf_T}\int_0^T\Delta(t)\,dt.
\end{gathered}
\tag{EC15}
\]

When i_T=0 the normalized pure law is not defined and EC15 is not asserted. No small-mass division is hidden: f_T remains explicit.

In the variance-one critical family let b_R be the largest inverse squared Lee--Yang zero, distinct from the field normalization. If b_RT^2<=c<3/5, the inherited magnetic expansion gives

\[
 f_T\ge\frac{B_RT^2}{2}(1-5c/3).
\]

EC9 and EC15 then give

\[
\begin{aligned}
 P(\text{unmatched})
 &\le\frac{2[(5/3)M_RT+3M_R^2/B_R]}{1-5c/3},\\
 E[\mathbf1_{\rm matched}(\tau-\theta)/T]
 &\le\frac{2[(5/12)M_RT+M_R^2/B_R]}{1-5c/3}.
\end{aligned}
\tag{EC16}
\]

Thus the pair-and-rescaled-time comparison is relative even when its total response vanishes. It applies throughout any such root window with M_RT->0. It does not replace the magnetic pair-time law by an initial four-point tensor.

## 6. All-time pure coupling with exact microscopic endpoints

For each e, parametrize magnetic mass by q in (0,p_e). Use the inverse CDFs theta_e(q)=F_e^{-1}(q), and tau_e(q)=I_e^{-1}(q) for 0<q<n_e; put tau_e=infinity for the remaining mass. EC6 gives theta_e(q)<=tau_e(q) whenever tau_e is finite. The matched subcoupling has mass n=1-a; its second marginal is exactly mathsf I, and its first marginal is a submeasure of mathsf F.

On this subcoupling, the unnormalized logarithmic delay is

\[
\boxed{
 \mathcal C=
 \sum_e\int_0^{n_e}\log\frac{\tau_e(q)}{\theta_e(q)}\,dq
 =\int_0^\infty\sum_e[\min\{F_e(t),n_e\}-I_e(t)]\,\frac{dt}{t}.}
\tag{EC17}
\]

The formula follows first on bounded log-time intervals by the one-dimensional quantile/CDF identity and then by monotone convergence. The integrand is nonnegative and bounded by both Delta(t) and the remaining pure mass. In particular, writing V_0(t)=E_Q Var_{mu_{A_t}}X,

\[
 \sum_e[\min\{F_e(t),n_e\}-I_e(t)]
 \le\min\{\Delta(t),\,V_0(t)/v\}.
 \tag{EC18}
\]

The second bound uses the pathwise fact that all future nonlinear drops are paid by the current residual variance.

When n>0, complete this subcoupling to a probability coupling of mathsf F and mathsf I/n. The extra second marginal is a times mathsf I/n. Hence the coupling has an unmatched event of probability at most a, preserves the exact pair and theta<=tau on its complement, and retains the EC17 bound on the matched logarithmic delay. This construction does not condition the magnetic law without paying its removed mass.

## 7. Original critical estimate and an annealed total-clock comparison

Fix the prescribed critical free state and a nonzero nonnegative compact smooth f. Normalize X_R to variance one using its actual original variance. Retain the established quantities

\[
 W_R=\sum_iw_{R,i},\quad M_R=\max_i\mu(X_R\sigma_i),\quad
 \eta_R=m_c(W_R\|w_R\|_\infty),\quad M_RW_R\le A_f.
\]

The inherited IP/CR inputs are

\[
\begin{gathered}
 a_R\le(2A_f+1)\eta_R,\qquad\eta_R\to0,\\
 V_{0,R}(t)\le F_R''(t/2),\\
 F_R''(u)\le W_R\eta_R/u\quad(0<u\le W_R),\\
 F_R''(u)\le\min\{\eta_R,W_R/u\}\quad(u\ge W_R).
\end{gathered}
\tag{EC19}
\]

Take T_*=W_R sqrt(eta_R). For large R, M_RT_*<=1/2. Integrate the first EC9 bound appropriate to absolute error, namely Delta(t)<=7M_Rt, up to T_*. Above T_* use EC18 and EC19. The intervals [T_*,2W_R] and [2W_R,infinity) give respectively at most 2sqrt(eta_R) and eta_R[log(1/eta_R)+1]. Thus

\[
\boxed{
 \mathcal C_R\le(7A_f+2)\sqrt{\eta_R}
       +\eta_R[\log(1/\eta_R)+1]=O_f(\sqrt{\eta_R}).}
\tag{EC20}
\]

For every epsilon>0 the all-time coupling consequently satisfies

\[
 P(\text{unmatched or }\log(\tau/\theta)>\epsilon)
 \le a_R+\mathcal C_R/\epsilon.
 \tag{EC21}
\]

For example epsilon=eta_R^{1/4} gives a vanishing exceptional probability and a multiplicatively close time on the matching event, with the exact microscopic pair unchanged. No tightness of either unscaled clock is claimed.

There is a useful exact-pair comparison with no unmatched mass for the **total** covariance-drop probability bar nu^v=E nu_omega^v. Its pair CDF is

\[
 L_e(t)=I_e(t)+\bar R_e((0,t])
       =\frac{w_aw_b}{v}[G_{ab}-E C_{ab}(A_t,0)].
 \tag{EC22}
\]

Both L_e and F_e have endpoint mass p_e. Define the endpoint-preserving logarithmic transport cost

\[
 \mathcal W_{\log,e}(\bar\nu^v,\mathsf F)
 :=\sum_e\int_0^\infty|L_e(t)-F_e(t)|\,\frac{dt}{t}.
 \tag{EC23}
\]

It is realized by quantile coupling separately in each exact endpoint fiber. By EC6,

\[
 \sum_e|L_e(t)-F_e(t)|\le\Delta(t)+\bar R((0,t])\le8M_Rt
\]

when M_Rt<=1/2. At later times the same sum is at most V_{0,R}(t)+F_R''(t)<=2F_R''(t/2). The preceding integrals now yield

\[
\boxed{
 \mathcal W_{\log,e}(\bar\nu_R^v,\mathsf F_R)
 \le(8A_f+4)\sqrt{\eta_R}
   +2\eta_R[\log(1/\eta_R)+1]=:H_R\to0.}
\tag{EC24}
\]

This is stronger than scalar log-Wasserstein comparison: the sum is outside the absolute values and exact endpoints are retained. It is the new reference estimate used in the companion quenched result.

## 8. Usable test class and precise boundary

For any tests g_R(e,t) bounded in absolute value by one and uniformly L-Lipschitz in log(t) at each **exact microscopic pair**, EC20 gives

\[
 \left|E_{\mathsf I_R/(1-a_R)}g_R-E_{\mathsf F_R}g_R\right|
 \le2a_R+L\mathcal C_R.
 \tag{EC25}
\]

There is no spatial regularity requirement on g_R. For total covariance drop the corresponding bound is L H_R, by EC24. Pair masks and smooth log-time windows may therefore be combined without averaging away the spatial label. Sharp, pair-dependent time thresholds need an additional boundary-mass estimate and are not included automatically.

All claims are first proved on finite graphs. At each fixed R the support S is finite, pin-conditioned moments converge under free outer exhaustion, and the plus-event denominators stay positive. The aggregate early bounds and EC19 pay log-time tails. This passes the comparisons to the prescribed state before R grows, without constructing an infinite-volume current deletion chain.

The new argument is the uncontracted positive triangle and the endpoint-preserving transport constructed from it. It does not create positive fixed-time mass, prove a macroscopic current collision lower bound, identify a third arrival location under the magnetic law, or compare complete physical records in total variation. Fixed-power normalization, full-sequence uniqueness, and conformal covariance remain separate open obligations.

## 9. Source

The finite FKG/GHS scope was checked against Lebowitz, *GHS and other Inequalities*, Commun. Math. Phys. 35 (1974), 87--92, especially (1.6), (1.8), and the nonnegative-field theorem on pp. 88--89; those PDF pages were inspected. EC3--EC7 are derived above and also cover repeated labels by binary conditioning and the hard-field limit.

[PFp], original blob f9afe65440cb4281b5ef9127ca8c09f920bf7860 in d1222649, supplies the scalar characteristic budgets PFp17--PFp18. The source exhaustion, regression bound, and magnetic tails come from [IP], [CR], and [PE]. The scalar positive triangle overlaps with session 6 OA11; the new claim here is its entrywise pair version, not a new scalar theorem. [WP] was inspected through its statement and finite convention to retain its distinct full-record and fixed-window scope; none of its new estimates is used.

[PFp]: pin-formation-profile.md
[QM]: quenched-marked-clock.md
[IP]: independent-pin-flow.md
[CR]: crossover-response.md
[PE]: pin-evolution.md
[Leb]: https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf
[WP]: https://github.com/TheorySwampland/ising-model-cache/blob/7e25f32cca0c7ca3ae544f35f52f77f0015fc45a/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/response-weighted-profile.md
