# Quenched space-time concentration of the marked ordinary pin response

Date: 2026-10-30. Direction 3 continuation. The unit ENTRY was reread in full. This is an author derivation with explicit inherited inputs, not an independent review. The positive Binder amplitude and original conformal-limit problem remain unproved.

## 1. Result

A single ordinary pin history carries a positive covariance-drop measure on response time and the two observed source positions. The scalar version was controlled in [nonlinear-formation-clock.md][NF] and identified with the physical magnetic clock in the recovered [pin-formation-profile.md][PFp]. This note retains spatial labels and the entire unselected ordinary history.

For a deterministic partition of the ordered source-pair space into q cells, the whole log-time covariance-drop law satisfies

\[
 E\mathcal W_{\log,\mathcal P}
   (\nu^v_{R,\omega},\mathsf F_R)
 \le C_f\left[\sqrt{qM_R\log(e/M_R)}+\sqrt{\eta_R}\right]
 \tag{QC1}
\]

whenever q M_R log(e/M_R) tends to zero. Here mathsf F_R is the actual magnetic response law at the **same scale**, including its observed source pair. The distance preserves the partition label exactly and charges the absolute difference of logarithmic times. There is no assumption B_R->0 or convergence of the original covariance shape.

After dividing source positions by R, a spatial partition gives the full pair-position/log-time estimate

\[
 E W_{d_R}(\nu^v_{R,\omega},\mathsf F_R)
 \le C_f\left[(M_R\log(e/M_R))^{1/8}+\sqrt{\eta_R}\right],
 \tag{QC2}
\]

where d_R is the sum of the rescaled distances of both endpoints and the absolute log-time difference. The same rate holds for the **genuinely path-normalized pure nonlinear response**, with log-time cost capped at one. Unbounded log-time transport for that randomly normalized pure measure is not asserted.

These conclusions strengthen scalar clock concentration. They do not determine where the magnetic response sits on the original time axis, and hence do not supply a fixed-time response floor.

## 2. The marked path measure and a deterministic endpoint marginal

Use the finite original graph, source, ordinary Poisson input, and EC1--EC12 in [marked-response-clock.md][EC]. In particular v=mu X^2, K=-kappa_4(X), W=sum w_i, c_i=mu(X sigma_i), M=max c_i, and the source is unchanged under all conditioning.

For each ordered pair e=(a,b), nu^v_{omega,e} is the normalized total covariance loss at the actual pin arrivals. It is the sum of a pure nonlinear measure N_{omega,e} and a regression measure R_{omega,e}. Covariance telescoping gives

\[
 \nu^v_{\omega,e}(1)=p_e=w_aw_bG_{ab}/v
 \quad\text{on every complete ordinary history}.
 \tag{QC3}
\]

Thus the total marked measure is a probability and its pair marginal is deterministic. This exact elementary fact is inherited from binary pin calculus; it is not a new independence assertion about Ising spins or currents.

Let P=(E_1,...,E_q) be any deterministic partition of S^2, fixed before observing the history. Put

\[
 p_l=\sum_{e\in E_l}p_e,\qquad
 C_l(A)=\frac1v\sum_{(a,b)\in E_l}w_aw_bC_{ab}(A,0).
 \tag{QC4}
\]

The l-th pathwise time CDF is p_l-C_l(A_t). Every path and its annealed law have the same label mass p_l. Empty cells contribute zero and require no division by p_l. All labels with p_l>0 are retained, however small their masses.

Define the label-preserving log-time transport functional by

\[
\begin{aligned}
 \mathcal W_{\log,\mathcal P}(\nu_\omega^v,\bar\nu^v)
 &=\sum_l\int_0^\infty
     |C_l(A_t)-E C_l(A_t)|\,\frac{dt}{t},\\
 \bar\nu^v&=E\nu_\omega^v.
\end{aligned}
\tag{QC5}
\]

It is the sum of one-dimensional Wasserstein costs of equal-mass submeasures in each cell, with log time as coordinate. Quantile coupling cell by cell realizes it. No cell is individually normalized to a probability.

## 3. A dimension-free variance trace

For an extra pin i, set

\[
 \ell_{i,l}(A)=C_l(A)-C_l(A+i),\qquad
 \ell_i(A)=\operatorname{Var}_{\mu_A}X-
                         \operatorname{Var}_{\mu_{A+i}}X.
\]

The entrywise positive update EC3 gives

\[
 \ell_{i,l}\ge0,\qquad \sum_l\ell_{i,l}=\ell_i/v.
 \tag{QC6}
\]

The finite residual-current ellipse, NF3--NF4, supplies the uniform scalar jump bound

\[
 0\le\ell_i(A)\le\Omega,
 \qquad\Omega=\min\{v,2M\sqrt v\}.
 \tag{QC7}
\]

The new use of positivity is

\[
 \sum_l\ell_{i,l}(A)^2
 \le(\ell_i(A)/v)^2\le\Omega\ell_i(A)/v^2.
 \tag{QC8}
\]

At fixed t the visited set is a product Bernoulli law with probabilities u_i=1-exp(-tw_i). Tensorization of variance, followed by QC8, gives

\[
 \sum_l\operatorname{Var}(C_l(A_t))
 \le\frac\Omega{v^2}\sum_i u_i(1-u_i)
                 E_{A_t\setminus i}\ell_i(A_t\setminus i).
\]

The exact birth derivative of V_0(t)=E Var_{mu_{A_t}}X is

\[
 -V_0'(t)=\sum_iw_i(1-u_i)
                 E_{A_t\setminus i}\ell_i(A_t\setminus i).
\]

Since u_i<=tw_i, this proves

\[
\boxed{
 \sum_l\operatorname{Var}(C_l(A_t))
 \le\frac{\Omega t}{v^2}[-V_0'(t)],\qquad
 \int_0^\infty\sum_l\operatorname{Var}(C_l(A_t))\,\frac{dt}{t}
 \le\frac\Omega v.}
\tag{QC9}
\]

The last step uses V_0(0)=v and V_0(infinity)=0. In particular the trace bound contains **no q factor**. Applying the scalar NF variance bound separately to q masks would lose this improvement. Only positivity and the fact that the masks partition the complete pair mass are needed; no spatial regularity or positive-semidefinite property of a mask is assumed.

## 4. The finite all-time bound

Let alpha=sum_i w_i c_i^2<=Mv. The scalar positive triangle gives the all-time cumulative pure bound script I(t)<=K t^2/2. Regression rate is at most alpha. Hence

\[
 1-V_0(t)/v\le[\alpha t+Kt^2/2]/v.
 \tag{QC10}
\]

The ordinary conditional mean m_A=mu_A X has generator
sum_i w_i d_i/(1+m_i), between Var_{mu_A}X/2 and Var_{mu_A}X. Its total increase is W. Consequently

\[
 \int_0^\infty V_0(t)\,dt\le2W.
 \tag{QC11}
\]

These are inherited scalar pin facts, stated to expose both tails of the transport estimate.

For any 0<u<L, the cellwise cost QC5 satisfies

\[
\boxed{
 E\mathcal W_{\log,\mathcal P}(\nu_\omega^v,\bar\nu^v)
 \le\frac{2\alpha u}{v}+\frac{Ku^2}{2v}
       +\sqrt{\frac{q\Omega}{v}\log(L/u)}
       +\frac{4W}{vL}.}
\tag{QC12}
\]

Proof: at early times the sum of mean absolute deviations is at most twice the total expected covariance loss, because p_l-C_l(A_t)>=0. Integrating QC10 with dt/t gives the first two terms. At late times it is at most 2V_0(t)/v; QC11 and 1/t<=1/L give the last term. On [u,L], Cauchy--Schwarz first over the q cells and then over log time, together with QC9, gives the middle term. Applying the argument first on finite log intervals and passing by monotone convergence also proves the required logarithmic integrability.

Thus this is a finite theorem for arbitrary deterministic pair partitions. The only q loss is the passage from the variance trace to the sum of absolute deviations. It is unrelated to the number of pins, current components, or outer-box vertices.

## 5. Critical partition estimate

Use the original fixed compact positive profile, with Var X_R=1, and the inherited inputs

\[
 M_R\to0,\quad1\le M_RW_R\le A_f,\quad
 0<B_R\le2,\quad M_R/\sqrt{B_R}\to0,
 \quad\eta_R=m_c(W_R\|w_R\|_\infty)\to0.
 \tag{QC13}
\]

Let q_R>=1 be the number of partition cells, with
q_R M_R log(e/M_R)->0. Put

\[
 x_R=M_R\log(e/M_R),\quad
 \epsilon_R=\sqrt{q_Rx_R},\quad
 u_R=\epsilon_R/\sqrt{B_R},\quad
 L_R=W_R/\epsilon_R.
 \tag{QC14}
\]

Here L_R is a time cutoff, not an outer-volume radius. Eventually u_R<L_R: indeed W_R sqrt(B_R)>=sqrt(B_R)/M_R tends to infinity, whereas epsilon_R^2 tends to zero. Also

\[
 \log(L_R/u_R)
 =\log\frac{W_R\sqrt{B_R}}{q_RM_R\log(e/M_R)}
 \le C_f+2\log(1/M_R).
\]

Use Omega_R<=2M_R in QC12. The first term is o(epsilon_R), the second is epsilon_R^2/2, and the other two are O_f(epsilon_R). This proves

\[
 E\mathcal W_{\log,\mathcal P_R}(\nu^v_{R,\omega},\bar\nu_R^v)
 \le C_f\sqrt{q_Rx_R}.
 \tag{QC15}
\]

The companion EC24 compares bar nu_R^v with the magnetic law mathsf F_R **while preserving the exact microscopic pair**, at cost H_R=O_f(sqrt(eta_R)). Passing to any partition cannot increase that cost. Both measures in each cell have mass p_l, so the triangle inequality applies cell by cell. This proves QC1.

The comparison is genuinely quenched: for each fixed history one may quantile-couple its marked time measure to the same deterministic magnetic reference, separately in each cell. The second marginal of this conditional coupling is mathsf F_R^P for every history. Consequently the whole original history can be retained unchanged, while the comparison law has that history independent of the magnetic label-time pair. This is a transport assertion, not total variation on the joint history space. An observable testing whether the comparison time is exactly an observed arrival is not continuous in this metric.

## 6. Genuine pure response and the cost of normalization

Write r_omega=R_omega(1), S_omega=N_omega(1)=1-r_omega, and a_R=E r_omega<=C_f eta_R. Define a label-resolved completion by moving only the regression time:

\[
 \widetilde N_{\omega,e}
 =N_{\omega,e}+R_{\omega,e}(1)\delta_{W_R}.
 \tag{QC16}
\]

Its endpoint marginal remains exactly p_e on every path. The explicit coupling which leaves nonlinear atoms fixed and moves each regression atom to W_R costs

\[
 \sum_e\int|\log(t/W_R)|\,R_{\omega,e}(dt).
\]

For completeness this expectation is paid directly, rather than from total variation. The averaged regression measure has mass a=a_R and tails

\[
 \bar R((0,t])\le M_Rt,\qquad
 \bar R((t,\infty))\le V_{0,R}(t)\le2W_R/t.
\]

At t=W_R exp(+-z), its two log tails are bounded by
min(a,A_f exp(-z)) and min(a,2exp(-z)). Their integrals give

\[
 E\int|\log(t/W_R)|\,R_\omega(dt)
 \le a[2+\log(2A_f/a^2)]
 \le C_fa\log(e/a).
 \tag{QC17}
\]

The value is zero when a=0. No assumption eta_R log W_R->0 appears. Combining QC1 and QC17 proves

\[
 E\mathcal W_{\log,\mathcal P_R}(\widetilde N_{R,\omega},\mathsf F_R)
 \le C_f[\sqrt{q_Rx_R}+\sqrt{\eta_R}
                       +\eta_R\log(e/\eta_R)].
 \tag{QC18}
\]

Now use the actual path-normalized pure law
hat N_omega=N_omega/S_omega when S_omega>0, and choose any probability on the event S_omega=0. The latter event has probability at most a_R. Since N_omega is a common submeasure of hat N_omega and tilde N_omega, their total variation is at most r_omega, including this exceptional definition.

On label times positive time put

\[
 d_{\mathcal P}((l,t),(l',s))
 =\mathbf1_{\{l\ne l'\}}+\min\{1,|\log(t/s)|\}.
 \tag{QC19}
\]

Its diameter is at most two. Therefore

\[
\boxed{
 E W_{d_{\mathcal P_R}}(\widehat N_{R,\omega},\mathsf F_R^{\mathcal P_R})
 \le C_f[\sqrt{q_Rx_R}+\sqrt{\eta_R}].}
\tag{QC20}
\]

The term eta log(e/eta) and 2a_R have been absorbed into sqrt(eta). This is a comparison of the genuinely normalized pure law, not the completed law mislabeled as pure. Its log-time cost is bounded; neither QC17 nor small missing mass alone would justify the corresponding unbounded-log assertion after random normalization.

There is also a useful endpoint-only observation. The pair marginal of hat N_omega is (p_e-R_{omega,e}(1))/(1-r_omega), and hence is within r_omega of p in TV. Its joint law with the whole ordinary history is within a_R of the product history/pair law. This does not contradict the fine-label singularity for a **current deletion history** in [history-source-incidence.md][SI]; the histories and selection mechanisms are different.

## 7. A joint spatial and logarithmic-time rate

All rescaled source positions lie in a fixed compact cube depending only on f. Partition the ordered pair space in R^6 into cubes of side h, with q<=C_f h^{-6}. For the total covariance-drop probability and magnetic reference, condition the label-preserving QC1 coupling further on the fine pair in each law. Both fine pairs remain in the same spatial cell, so their combined rescaled spatial distance is at most C h. Thus, with

\[
 d_R((a,b,t),(a',b',s))
 =\frac{|a-a'|+|b-b'|}{R}+|\log(t/s)|,
 \tag{QC21}
\]

one obtains

\[
 E W_{d_R}(\nu^v_{R,\omega},\mathsf F_R)
 \le C_f[h+\sqrt{x_R}\,h^{-3}+\sqrt{\eta_R}].
 \tag{QC22}
\]

For h=x_R^{1/8}, the partition premise is paid because q x_R<=C_f x_R^{1/4}->0. This proves QC2. The lifting is a coupling of the original marked measures, not an assertion that microscopic positions are uniform inside a cell.

Replace the last summand in QC21 by min(1,|log(t/s)|) and denote the bounded-log metric by d_R^b. The spatial support has bounded rescaled diameter. Applying the same spatial lifting to QC18 and then paying random normalization by that bounded diameter times r_omega yields

\[
\boxed{
 E W_{d_R^b}(\widehat N_{R,\omega},\mathsf F_R)
 \le C_f[x_R^{1/8}+\sqrt{\eta_R}].}
\tag{QC23}
\]

Markov's inequality gives convergence in probability of both displayed distances. These couplings may retain the entire unselected ordinary history. In particular they transfer bounded tests with arbitrary history dependence, provided their Lipschitz constant in the rescaled source positions and log time is uniformly controlled. No conclusion for discontinuous tests of an exact current connection or an exact arrival index follows.

## 8. Scope and continuation

At fixed R, first take finite free outer exhaustion with the original infinite-state source coefficients. The support is finite, the pair covariances and conditioned moments converge, and QC10--QC12 give aggregate log-time control uniformly in sufficiently large outer boxes. The original physical law therefore supplies the reference before the scale limit. There is no need for a limiting covariance shape or an infinite-domain complete-current construction.

The substantive new estimate is the cellwise variance trace QC9 and its all-time marked consequence, combined with EC24. The q=1 scalar concentration, the residual-current single-jump bound, and the regression log-tail payment are credited prior inputs or their explicitly repeated elementary consequences. This manuscript does not relabel them as newly proved scalar mechanisms.

The magnetic reference can still escape to increasing normalized times. Neither a positive response fraction by O(W_R) ordinary visits nor a fixed positive Binder floor has been deduced. The joint marked concentration removes a time-position fluctuation and transfer issue; a positive original-model geometric or magnetic amplitude is still needed. Full-power normalization, full-sequence uniqueness and conformal covariance remain unproved.

## 9. Source

- [EC], EC3--EC12 and EC24: the entrywise pin calculus, endpoint mass, and exact-pair annealed magnetic-clock transport. The finite uncontracted proof is supplied in that companion note.
- [NF], NF3--NF4: the residual-current ellipse and Omega bound. NF7--NF16 proves the already-known q=1 clock concentration. The new partition trace keeps all nonnegative pair increments before summing their squares.
- [PFp], PFp12 and PFp17--PFp18: the scalar positive magnetic-response balance and characteristic payment. Its original eleventh-batch blob is f9afe65440cb4281b5ef9127ca8c09f920bf7860. Recovery of its publication is recorded separately; recovery is not independent verification.
- [IP] and [PE]: the ordinary input convention, full-path regression payment, M_R W_R bound, and M_R^2/B_R->0. The exact total-pair telescope follows directly from their same binary-conditioning calculus.

No numerical example was used to infer these asymptotic assertions. Product variance tensorization and the one-dimensional quantile identity are applied explicitly in QC9--QC12; the decisive new positivity is entrywise covariance loss under actual plus pins.

[EC]: marked-response-clock.md
[NF]: nonlinear-formation-clock.md
[PFp]: pin-formation-profile.md
[IP]: independent-pin-flow.md
[PE]: pin-evolution.md
[SI]: history-source-incidence.md
