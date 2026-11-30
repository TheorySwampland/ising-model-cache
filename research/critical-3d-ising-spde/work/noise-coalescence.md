# Coalescence at one nonlinear heat-bath update

Author derivation, 2026-11-30. Two macroscopically separated positive probes have order-one total common response at *individual nonlinear updates* of the original rate-one heat bath, even after discarding all updates more recent than \(-cR^2\). At a retained update the response to its fresh coin changes when one specified neighboring input spin is flipped. The physical trajectory identity (9) assigns a positive coefficient to the fourth power of the response at every single genuine update, including updates in strongly biased local fields. Its compensation depends only on the actual updated spins, local heat-bath probabilities and backward magnetic predictions. On ordinary SQ records the geometric estimate (10) requires only two-point input. A Gaussian-preserving comparator attains the corresponding martingale compensation exactly.

## Revealing a physical update

Work first in a finite free box at the fixed positive coupling \(\beta_c\). Write \(\mathcal C\) for the rate-one Poisson times and their sites up to a predetermined terminal time \(-T\). Conditional on these clocks the uniform marks of the updates are independent. Each specified single-site heat-bath kernel preserves \(\mu_\Lambda\). Consequently the stationary configuration at \(-T\), conditional on the entire clock schedule, has law \(\mu_\Lambda\). For completeness, in finite volume a clock interval with one oblivious update at each site in a specified order erases every initial state with positive probability. The common-mark construction from the past therefore exists. Starting any finite time in the Gibbs law independently of the schedule gives the Gibbs law at the terminal time conditional on the schedule. Taking the common-mark limit gives the stated disintegration. The signed clocks themselves supply no conditional mean or variance fluctuations of any fixed terminal readout. [Graphical construction and update support](https://arxiv.org/abs/1401.6065)

Let \(X=P_TY(\sigma_{-T})\) for the physical positive magnetic probe \(Y\), including \(T=0\). Before each real event \(e\) at \(i\) fix a neighbor \(j(i)\) in the box. Write
\[
 p=p_i(\tau)=\frac{1+\tanh(\beta_c\sum_{j\sim i}\tau_j)}2,\qquad
 p'=p_i(\tau^{j(i)}),
\]
where the superscript flips that input to the single update. Uniformly over sites in boxes of side at least two and over pre-update states,
\[
 p_0\le p\le1-p_0,\qquad |p-p'|\ge d_\beta>0 .
 \tag{1}
\]
Both constants follow from positive coupling and the finite list of degree-at-most-six local fields. Draw two independent uniform candidate marks, sort them as \(u_-<u_+\), and let an independent fair coin select the lower or upper candidate. The selected mark is uniform, so this is exactly the physical update. Equivalently augment the actually used uniform mark by an independent spare mark. Only the interval of each candidate among the finitely many heat-bath thresholds matters.

In chronological order, immediately before exposing the candidates the state \(\tau\) at the event is known. For any nonnegative magnetic probe \(F\), let \(\Delta_e^F\) be the mean terminal difference between setting site \(i\) plus or minus, using the *same* remaining marks in both continuations. This includes the as-yet-unaveraged clocks before \(-T\) as a fixed future schedule, and the fully averaged physical evolution after \(-T\) when the readout is \(P_TF\). Attractiveness gives \(\Delta_e^F\ge0\). It is a difference of conditional means, equivalently the expected positive mass of those weighted terminal spins that actually disagree in the two continuations. For the final selector at \(e\), the half-difference of the two conditional terminal means is
\[
        b_e^F=\tfrac12\Delta_e^F\mathbf1_{\{u_-<p\le u_+\}} .
\]
Retain the event \(H_e\) when the candidates straddle \(p\) and do not straddle \(p'\). Then the gate has a nonzero mixed Boolean difference in the selector and the predetermined neighboring spin. For example, if \(p'>p\), its conditional probability given the incoming state is \(2p(p'-p)\). If \(p'<p\), the probability is \(2(1-p)(p-p')\). In either case this is at least \(d_\beta\,2p(1-p)\). The neighbor flip tests the actual local gate with all other inputs fixed. It does not require changing that neighbor throughout the future evolution.

## Two separated continuations through the same gate

For two nonnegative probes \(A,B\) set \(X_A=P_TA(\sigma_{-T})\), \(X_B=P_TB(\sigma_{-T})\). Define the nonnegative mass at a single actual update by \(W_e=\mathbf1_{H_e}b_e^A b_e^B\). Summing the preceding computation gives, for almost every clock schedule,
\[
  \mathbb E\!\left[\sum_e W_e\,\middle|\,\mathcal C\right]
            \ \ge\ \frac{d_\beta}{2}\,\mu_\Lambda(X_A X_B).
 \tag{2}
\]
Indeed the conditional covariance increment when revealing the *whole* mark is \(p(1-p)\Delta_e^A\Delta_e^B\), because only the two successor states are possible. Its sum in expectation is the covariance of the centered terminal readouts by martingale orthogonality. The remote tail of the independent marks is trivial conditional on the clocks. The selector contribution with \(H_e\) retains at least \(d_\beta/2\) times this increment. The product \(\Delta_e^A\Delta_e^B\) can be sampled with two independently continued responses from the same incoming state, using common marks within each plus/minus comparison.

Choose fixed disjoint positive windows inside a positive plateau of \(\varphi\), separated by a fixed multiple of \(R\), and let \(A,B\) be their probes in the original variance normalization with coefficient sum bounded by that of \(Y\). On the usual two-point records the lower bound \(G(x,y)\ge c\chi_R/R^3\) across these windows and their coefficient masses \(\asymp(R^3/\chi_R)^{1/2}\) give \(\mu(AB)\ge c\). The old-history prediction errors for \(A,B\) tend to zero. Their covariance loss is bounded by the product of their root-mean-square prediction errors, by orthogonality of conditional means. Thus (2) has an order-one lower bound at \(T=R^{14/9}\) on strict records, or at \(T=R^{14/9}/\log^6(2+R)\) on ordinary SQ records. This uses only the two-point envelope and the prediction error bound. Each \(R,T\) is followed by free-box exhaustion. Local finite-time graphical convergence for fixed support follows by the finite-rate chronological path bound, and then gives convergence of the two-time covariances used here. [Macroscopic legs on the records](response-intersection.md) · [Prediction error, equations (4) and (5a)](noise-chaos.md)

## What enters the Binder deficit

Fix an independently chosen order and reveal each *whole original uniform mark* once. Denote the successive prediction increments by \(d_e\), and let \(v_e=\mathbb E_-d_e^2,\ l_e=\mathbb E_-d_e^4\), where \(\mathbb E_-\) conditions on the clocks, order, and preceding revelations. Define the nonnegative trajectory quantity \(Q=\frac13\sum_e(d_e^2+2v_e)\), taking one third of the realized square variation and two thirds of its predictable counterpart. Let \(\mathcal B_X=\operatorname{Var}(\mathbb E[X^2\mid Q])\). With all expectations including the clock randomness, exactly
\[
 \begin{split}
 -\kappa_4(X)
   &=\mathcal K
           +3\operatorname{Var}Q-6\operatorname{Cov}(Q,X^2),\\
 -\kappa_4(X)+3\mathcal B_X
   &=\mathcal K+3\operatorname{Var}\!\left(Q-\mathbb E[X^2\mid Q]\right),
 \qquad \mathcal K=\tfrac23\mathbb E\sum_e(l_e+2v_e^2)
                         \ge2\mathbb E\sum_e v_e^2 .
 \end{split}
 \tag{3}
\]
To prove the formula put \(k=(d^2+2v)/3\) at one step of the martingale \(M\). Then \(\mathbb E_-k=v\) and \(3\mathbb E_-(dk)=\mathbb E_-d^3\). In the conditional drift of \(M^4-6M^2Q+3Q^2\) all terms involving the old \(M,Q\) cancel by those identities. The remainder \(l-6\mathbb E_-(d^2 k)+3\mathbb E_-k^2\) equals \(-2(l+2v^2)/3\). Sum the drifts and use \(\mathbb E Q=\mathbb E X^2\), followed by conditional orthogonality. These identities extend to \(L^4\) limits. In detail, for \(S=\sum_e d_e^2\) the isometry for \(M^2-S\) gives \(\|S\|_2\le\|X\|_4^2+2\|\sup|M|\|_4\|S\|_2^{1/2}\). Doob's inequality bounds \(\|S\|_2\) by \(C\|X\|_4^2\). The martingale with increments \(d_e^2-v_e\) has terminal squared norm at most \(\sum_e\mathbb E d_e^4\le\mathbb E S^2\), so \(\|\sum_e v_e\|_2\le2\|S\|_2\). Finite truncation now passes the identities.

For the geometric two-candidate experiment the selector's conditional fourth moment is \((l_e+3v_e^2)/8\), by expanding \(\mathbb E[(g(U)-g(U'))^4]/16\) for independent uniforms and centered one-step function \(g-\mathbb E g\). Thus the physical coefficient \(2(l_e+2v_e^2)/3\) is between four and \(16/3\) times this moment. The extra spare mark represents the geometric gate test. It has already been integrated out in (3).

For the chronological order and \(X=P_TY\), the selector amplitudes obey \(b_e^Y\ge b_e^A+b_e^B\) by positivity and the choice of probes. Thus (2) and (3) give
\[
 -\kappa_4(X)+3\mathcal B_X\ \ge\ 64\mathbb E\sum_e W_e^2,\qquad
 \mathbb P\!\left(\sum_e W_e\ge c\right)\ge c'
 \tag{4}
\]
on those records in sufficiently large free boxes. For the first assertion use \((a+b)^4\ge16a^2b^2\) and the selector fourth-moment comparison. For the second use (2) and the predictable brackets \(\sum_e p_eq_e(\Delta_e^F)^2\) of the two smaller probes, \(q_e=1-p_e\). By (1), the square of \(\sum W_e\) is bounded by a fixed constant times the product of these brackets, whose \(L^2\) norms were bounded above using the sub-Gaussian magnetic moments. Hence, if on an unbounded set of these scales at most \(K_0\) actual nonlinear gates per record carry mean weight at least \(\eta\), the right side of (4) is at least \(64\eta^2/K_0\). The selected gates may be the \(K_0\) largest after inspecting the record. If \(3\mathcal B_X\) stays strictly below this last number along those scales, (4) proves a positive Binder subsequence, using \(\kappa_4(X)=-(1+o(1))D_R\) at the chosen past time. The constant in the two-leg lower bound in (2) is independent of \(D_R\). The two additional requirements concern concentration on actual updates and prediction from \(Q\). [Old-time fourth-cumulant transfer, equations (5) and (5a)](noise-chaos.md)

At constant resolution the compensation can also be measured with the terminal physical spin magnetization itself. Since \(\|Y_0-X\|_2\to0\) and both variables have uniformly bounded moments of every fixed order, \(\|Y_0^2-X^2\|_2\to0\) by interpolation and Hölder. Therefore \(\operatorname{Var}(\mathbb E[Y_0^2\mid Q])=\mathcal B_X+o(1)\). In particular if \(D_R\to0\) and any fixed number of marked updates carries mean mass \(\eta>0\), their full disclosure bracket must predict a positive fraction of the variance of the genuine terminal magnetic square.

## Intersection of independent update spectral samples

The whole-update spectral sample uses the actual uniform mark at each clock time as one product coordinate. Freeze the clock schedule. For a centered readout \(X\), write its Hoeffding decomposition \(X=\sum_{S\ne\varnothing} X_S\) into subspaces with exactly the indicated update coordinates. Draw \(S\) with weight \(\|X_S\|_2^2/V\), \(V=\mathbb E[X^2\mid\mathcal C]\). The sets are finite, even in the countable product. They describe noise dependence detected by the readout. A graphical exploration may query additional marks. [Spectral-sample construction in the Boolean setting](https://arxiv.org/abs/0803.3750)

For arbitrary independently chosen event order, let \(v_e\) be the conditional variance of revealing the full current uniform mark given the marks in preceding events. If the conditional mean as a function of that mark is \(g(u)\), then after exposing two candidates its selector half-difference is \(b_{\rm sel}=[g(u_-)-g(u_+)]/2\). Therefore \(\mathbb E[b_{\rm sel}^2\mid\text{preceding events}]=v_e/2\). Conditional on the order and clocks, \(\mathbb E v_e=\sum_{\max S=e}\|X_S\|_2^2\), by orthogonality of the product decomposition. Two independent spectral samples \(S,S'\) choose the same final event with probability \(\sum_e(\mathbb E v_e)^2/V^2\). On averaging a uniform random order this becomes \(\mathbb E[|S\cap S'|/|S\cup S'|]\), since each element of their union is equally likely to be last. It follows from (3) and Jensen that
\[
 -\kappa_4(X)+3\mathcal B_X
 \ \ge\ 2\,\mathbb E\!\left[
          V^2\,\frac{|S\cap S'|}{|S\cup S'|}\right] .
 \tag{5}
\]
Here \(\mathcal B_X\) belongs to this randomized disclosure. The intersection refers to identical physical clock events. The denominator records the price for certifying the common event by one order, even when the supports contain many old marks.

Two distinct spatial readouts can be used for the two spectral samples. For the same \(A,B\) as in (2) and \(X=X_Y\), draw \(S_A,S_B\) independently conditional on the clocks from the full-update spectra of \(X_A,X_B\), with conditional variances \(V_A,V_B\). Then
\[
 -\kappa_4(X)+3\mathcal B_X
       \ \ge\ 8\,\mathbb E\!\left[V_AV_B\,
                    \frac{|S_A\cap S_B|}{|S_A\cup S_B|}\right] .
 \tag{5a}
\]
In fact \(g_Y=g_A+g_B+g_{\rm rem}\), and each of these three summands is decreasing in this same uniform mark. Their covariances conditional on the preceding revelations are nonnegative. Thus \(\mathbb E v_{e,Y}\ge \mathbb E v_{e,A}+\mathbb E v_{e,B}\) for the fixed order and schedule. Squaring pays \(4\,\mathbb E v_{e,A}\mathbb E v_{e,B}\), whose order-average gives (5a) by the proof of (5). This permits the two independent exploratory sets in the overlap measurement to originate in macroscopically separated regions.

For a countable history implement (5) by projecting \(X\) on the last \(n\) original marks conditional on the clocks, randomly permuting those \(n\) events. The finite variables \(X_n\) converge to \(X\) in \(L^4\). On each clock realization their unnormalized spectral weights are exactly those of \(X\) restricted to \(S\) inside the last \(n\) events. The two-sample numerator therefore increases to the displayed numerator by positivity. In (5) for the infinite record one may use the lower limit of the finite \(\mathcal B_{X_n}\) on the left. Alternatively, at any fixed \(R\) and finite box use a deterministic \(n\) large enough to approximate both the numerator and the magnetic fourth moment to \(R^{-10}\). This avoids the need for a first event in a dense random priority ordering.

Even in this nonchronological order a positive fraction in the comparison can be charged to four continuations for which the *same physical gate*, at the same incoming field and the same prescribed neighbor, has nonzero mixed difference. Conditional on the preceding revealed events, let \(\Delta\) be the terminal magnetic difference under the two forced successors in a completion of all other marks. It is nonnegative. Group \(a_\ell=\mathbb E[\Delta\mathbf1_{\{(p,p')=\ell\}}\mid\text{preceding events}]\) by the possible pair of thresholds at the current event, with at most \(K_\beta\le14\) classes. These are genuine incoming configurations independent of the fresh candidate pair, even though earlier physical times may still be unrevealed. The conditional function is \(g(u)=c+\sum_\ell a_\ell\mathbf1_{\{u<p_\ell\}}\), so \(v_e\le(\sum_\ell a_\ell)^2/4\). For each class \(\ell\), use its above event \(H_\ell\). Pointwise in the pair of candidates, and then in conditional expectation, one obtains
\[
 b_{\rm sel}^4\ \ge\ Z_e:=\tfrac1{16}\sum_\ell a_\ell^4\mathbf1_{H_\ell},
 \qquad
 \mathbb E[Z_e\mid\text{preceding events}]
     \ \ge\ \frac{2p_0d_\beta}{16K_\beta^3}\left(\sum_\ell a_\ell\right)^4
     \ \ge\ c_\beta v_e^2 .
 \tag{6}
\]
The first inequality follows by expanding the fourth power of the sum of the nonnegative straddling amplitudes. In the second, (1) bounds \(\mathbb P(H_\ell)\) from below. The fourth power of \(a_\ell\) is represented by four independently completed copies with that same incoming pair of threshold values and a magnetically effective forced difference in each. The selector fourth-moment comparison after (3) identifies a genuine nonlinear part of the positive \(\mathcal K\) term at least \(c_\beta\) times the weighted intersection in (5), or in (5a) by the same conditional variance comparison. At this random reveal order the four completions for the total probe can have different remaining spin configurations. In (2) the entire incoming state is shared and the two regions are specified in advance.

## A diffusive age with the full physical deficit

For a sharper result take \(X=Y_0\) itself and fix the entire clock schedule through time zero. Write \(\mathcal O=\{e:t_e\le-T\}\) for its old events. Given the clocks and the marks in \(\mathcal O\), the conditional prediction of \(A_0\) is the composition of the *specified* subsequent heat-bath kernels applied to \(A\) at \(\sigma_{-T}\). Denote it by \(\bar A\) and define \(\bar B\) likewise. Forgetting the subsequent clock schedule gives the usual \(P_TA(\sigma_{-T})\). Monotonicity of the conditional variance as information is added therefore gives
\[
 \mu(AB)-\mathbb E[\bar A\bar B]
 =\mathbb E[(A_0-\bar A)(B_0-\bar B)]
 \le\sqrt{v_{T,A}v_{T,B}},
 \qquad v_{T,A}=\mu A^2-\mu[(P_TA)^2].
\]
Use the ordinary SQ estimate \(v_{T,A}+v_{T,B}\le C[(1+T)/R^2]^{3/4}\), which only uses the two-point record envelope. Take \(T=c_0R^2\) with \(c_0>0\) a sufficiently small *fixed* number for the chosen windows. Their known two-point lower bound then gives \(\mathbb E[\bar A\bar B]\ge c_1>0\). All these bounds hold in sufficiently large free boxes followed by exhaustion at fixed \(R,T\). [Physical prediction bound (4) and ordinary-record extension](noise-chaos.md)

In chronological order the orthogonal increments from old events alone have total expected covariance \(\mathbb E[\bar A\bar B]\). The event-by-event gate argument of (2) applies to them, and the square-function bound after (4) still controls their total second moment. Let \(Q\) be the bracket from the disclosure of the *full* terminal magnetic probe. In infinitely large boxes the following notation can be read as lower limits of the displayed inequalities on free-box approximations, with the finite-box fourth cumulant converging to the target one. Uniformly on sufficiently large ordinary SQ records,
\[
 \begin{split}
    \mathbb E\sum_{e\in\mathcal O} W_e&\ge c_2,\qquad
    \mathbb P\left(\sum_{e\in\mathcal O}W_e\ge c_3\right)\ge c_4,\\
    D_R+3\operatorname{Var}\!\left(\mathbb E[Y_0^2\mid Q]\right)
           &\ge 64\,\mathbb E\sum_{e\in\mathcal O}W_e^2 .
 \end{split}
 \tag{7}
\]
Precisely, before taking the limit the second line uses the terminal free-box value \(-\kappa_{4,\Lambda}(Y)\); the inequality is exact in every box. This restriction retains the useful sign because the fourth-power terms discarded from (3) are nonnegative. In particular the concentration criterion after (4) applies at this longer time with the full physical deficit and full physical square, without using a lower bound on \(D_R\) at any stage. If \(D_R\to0\) and the bracket prediction variance tends to zero, any fixed number of these real nonlinear updates carries vanishing expected two-leg mass despite their order-one aggregate.

There is an unconditional spatial constraint on concentration. In the infinite stationary heat bath, for every deterministic site set \(L\),
\[
    \mathbb E\sum_{\{e:i_e\in L\}}W_e
                   \le C_\varphi\min(1,|L|/R^3).
 \tag{7a}
\]
Use \(W_e\le (b_e^Y)^2\) and select a fixed nonnegative smooth envelope \(\psi\) dominating every lattice translate of the original weight by a vector \(w\) with \(|w|_\infty\le R\), in the same variance normalization. Its readout has bounded variance by a fixed covering of the support with translates of a positive plateau of \(\varphi\). For a given \(i\), the expected squared selector response on all events at \(i\) with the original weight equals that at \(i+w\) with the translated weight, by joint space translation of spins and clocks. For every such \(w\) the latter is bounded by the corresponding quantity at \(i+w\) with envelope \(\psi\), by positivity of the selector half-differences. Sum over the \(\asymp R^3\) distinct shifts. The envelope's total selector energy is at most its variance by orthogonality of the reveal increments. This gives \(C/R^3\) per deterministic site and proves (7a), also with any further age restriction.

The infinite-volume selector in this argument may be defined by conditional expectations of the local readout on the common graphical construction. At fixed \(R\) the free-box readouts converge there in \(L^4\) by critical uniqueness and monotone boundary squeeze. Conditional expectations converge in \(L^2\) under the same fixed global clock and mark filtration. In the countable event set, each finite Hoeffding component has a unique chronologically last event almost surely, which also proves the bound on total selector energy without a globally discrete ordering of all lattice clocks. Thus a fixed thin spatial screen, even monitored over the entire past, cannot capture the mass in (7). An order-one mass carried by finitely many updates would require locations selected from the realization itself.

For an independent-sample version use a different order, first revealing the old group in random priority order and then all recent events. A spectral component with a recent coordinate has an old last-event contribution of zero in this order. The proof of (5a) gives the exact terminal inequality
\[
 D_R+3\operatorname{Var}\!\left(\mathbb E[Y_0^2\mid Q]\right)
 \ \ge\ 8 V_AV_B\,\mathbb E\!\left[
  \mathbf1_{\{S_A\cup S_B\subset\mathcal O\}}\,
          \frac{|S_A\cap S_B|}{|S_A\cup S_B|}\right] .
 \tag{8}
\]
Here \(S_A,S_B\) are sampled from the actual unfiltered \(A_0,B_0\) at time zero, conditional on the same clock schedule. The variances \(V_A,V_B\) are the original spin variances in that box. The corrected square variation uses this old-first order. One can even replace \(Q\) on the left by \(\bar Q=\mathbb E[Q\mid\text{original spin trajectory and clock times}]\), integrating out other graphical information and the order. The terminal square is measurable in this conditioning, so \(\operatorname{Cov}(Q,Y_0^2)=\operatorname{Cov}(\bar Q,Y_0^2)\). Completing the square with \(\bar Q\) in (3) leaves the additional nonnegative term \(3\mathbb E\operatorname{Var}(Q\mid\text{trajectory and clocks})\). In finite projections one may instead condition on the original marks determining \(X_n\), then take the limit described following (5); for projection onto the spin trajectory itself the centered-square error tends to zero in \(L^2\) while \(Q\) is uniformly bounded in \(L^2\). Infinite histories in (8) use the indicated finite-projection approximation, first containing the recent group and then progressively older events. The fourth-power portion in (6) still realizes a fixed fraction of that geometric right side with a nonzero mixed difference of the actual gate.

The old spectra of these far probes can also be coupled to agree on their *entire* set with positive probability. Indeed the sum of inner products of their components indexed by \(S\subset\mathcal O\), averaged over the clocks, equals \(\mathbb E[\bar A\bar B]\ge c_1\). Cauchy–Schwarz on each component lower bounds the averaged overlap \(\sum_{S\subset\mathcal O}\sqrt{\pi_A(S)\pi_B(S)}\) by \(c_1/\sqrt{V_AV_B}\), where \(\pi_A,\pi_B\) are their conditional spectral laws. On this same portion the squared sum of geometric means is at most \(2\sum\min(\pi_A,\pi_B)\), by Cauchy–Schwarz on the minimum and maximum and total mass two. Averaging once more and coupling the common submeasure proves the claim. Estimating the independent intersection in (8) requires further information about how these common spectral weights spread among actual updates.

## An exact coefficient using only the physical spin trajectory

In chronological order \(Q\) has an explicit form in terms of the updated binary spins. Let \(h_e\in\{0,1\}\) indicate that the actual updated spin is plus and put \(\Delta_e=\Delta_e^Y\), \(p=p_e\), \(q=1-p\). Conditional on the actual clock schedule, the physical magnetic prediction martingale has increment \(d=\Delta_e(h_e-p)\). Its \(Q\) from (3) is the following observable of the original stationary trajectory,
\[
 K=\sum_e \eta_p(h_e)\Delta_e^2,\qquad
 \eta_p(h)=pq+\frac{1-2p}{3}(h-p)
   =\begin{cases}
       (1-p^2)/3,&h=1,\\
       (1-q^2)/3,&h=0.
     \end{cases}
\]
Every summand is nonnegative and \(\eta_p(h)\asymp_\beta pq\). The quantity \(\Delta_e\) is determined by the state before the event and the remaining specified clock schedule, integrating the real future uniform marks. For the genuine terminal probe one has
\[
 \boxed{\displaystyle
 D_R=\frac23\,\mathbb E\sum_e p_e(1-p_e)
                 [1-p_e(1-p_e)]\,\Delta_e^4
        +3\operatorname{Var}K-6\operatorname{Cov}(K,Y_0^2).}
 \tag{9}
\]
As before use \(-\kappa_{4,\Lambda}(Y)\) in a finite free box. No auxiliary ordering or random mark construction is needed for (9). The local probability, updated sign and magnetic response at every original event are sufficient.

Indeed \(v=pq\Delta_e^2\), \(l=pq(1-3pq)\Delta_e^4\) and \((d^2+2v)/3=\eta_p(h_e)\Delta_e^2\). Substitution in (3) gives (9), including its sign even in the local fields where the conditional fourth cumulant of a single Bernoulli update changes sign. The square-function bounds in (3) justify remote-time truncation. The prescribed free-box exhaustion suffices for the stated scale estimates.

For four prescribed spin readouts \(F_1,\ldots,F_4\), write \(K_{ab}=\sum_e\eta_{p_e}(h_e)\Delta_e^{F_a}\Delta_e^{F_b}\), \(w_e=\tfrac23p_eq_e(1-p_eq_e)\). Polarizing (9) gives
\[
\begin{split}
 -\kappa(F_1,F_2,F_3,F_4)
 ={}&\mathbb E\sum_e w_e\prod_{j=1}^4\Delta_e^{F_j}\\
 &+\sum_{ab|cd}\big[
     \operatorname{Cov}(K_{ab},K_{cd})
     -\operatorname{Cov}(K_{ab},F_cF_d)
     -\operatorname{Cov}(K_{cd},F_aF_b)\big],
\end{split}
\tag{9a}
\]
where the sum ranges over the three unordered pairings and the readouts are centered. In particular, at four distinct nonnegative spatial probes the contribution of four genuine magnetic continuations through the very same real update has a fixed positive sign in the deficit. Their incoming spin configuration and all continuing clock positions are shared. The four responses in the product can be realized by conditionally independent future uniform marks, with monotone plus/minus coupling inside each response. Restricting to the candidate test \(H_e\) keeps a uniform proportion of the event's straddling probability by (1).

The nonlinear gate test now has a sufficient condition expressed entirely in the original trajectory. Use the conditional expectation of the actual two-continuation gate weight,
\[
 \widetilde W_e=\tfrac14\,\mathbb P(H_e\mid p_e,p'_e)
                                \Delta_e^A\Delta_e^B .
\]
Its old total has the same expectation and an order-one probability lower bound as in (7). Indeed \(\widetilde W_e\le pq\,\Delta_e^A\Delta_e^B/2\), and the sums of the two corresponding predictable brackets have bounded \(L^2\) norms by (3). Complete the square in (9). Since \(\mathbb P(H_e\mid p,p')\le2pq\), \(pq\le1/4\), and \(\Delta_e^4\ge16(\Delta_e^A\Delta_e^B)^2\),
\[
 D_R+3\operatorname{Var}(\mathbb E[Y_0^2\mid K])
 \ \ge\ \frac23\mathbb E\sum_e p_eq_e(1-p_eq_e)\Delta_e^4
 \ \ge\ 128\,\mathbb E\sum_{e\in\mathcal O}\widetilde W_e^2 .
 \tag{10}
\]
The exact difference in the first inequality is \(3\operatorname{Var}(K-\mathbb E[Y_0^2\mid K])\). Formula (10) measures the compensation with a nonnegative, physical trajectory observable. In particular, on a Gaussianizing sequence, if \(K\) explains \(o(1)\) of the terminal square variance, any fixed number of true old updates carries vanishing expected \(\widetilde W\)-mass, while their total remains order one. Conversely, concentration of the old mass on a bounded number of updates with a sufficiently small measured square-prediction variance proves a non-Gaussian subsequence. All terms in this last criterion can be defined before knowing \(D_R\).

## Realizing both inputs by actual updates

The changed neighbor in \(H_e\) can itself be supplied by a second real clock event. At \(e=(i,s)\) put \(j=j(i)\). Require that during \((s-1,s)\) the clocks in \(\{j\}\cup N(j)\) ring just once, at \(j\) at a time \(s'\in(s-1,s-1/2)\). Call this event \(G_e\) and its unique update \(e'\). In the clock Palm law at \(e\), \(G_e\) has probability \(\tfrac12 e^{-1-\deg(j)}\ge e^{-7}/2\). At \(e'\) require one candidate below \(p_0\) and the other above \(1-p_0\), so its selector sets the spin to plus or minus irrespective of its input neighbors. Even conditional on the whole physical spin trajectory and clocks this has probability at least \(p_0^2\). Indeed the used uniform is uniform in its allowed interval given the input and output spin, and the unused candidate is an independent uniform. The appropriate outer interval of length \(p_0\) lies inside the allowed interval. The same bound holds if the candidates at \(e\) are also specified.

Keep \(H_e\) as well, and call the combined event \(L_e\). Change both actual selectors, holding all other marks fixed. Switching the selector at \(e'\) changes precisely the spin at \(j\) just before \(e\). No update reads \(j\) between \(e'\) and \(e\), by \(G_e\). In the actual \(e'\) branch, switching the selector at \(e\) creates the two ordered successors. In the opposite \(e'\) branch both choices at \(e\) give the *same full configuration*. Under common future marks their terminal readings agree. Consequently, writing \(\partial_{e'}\partial_e F\) for the four-term full difference in these two selectors with the lower candidate chosen on plus, one has on \(L_e\)
\[
        \mathbb E_{\rm future}[\partial_{e'}\partial_e F]
                         =\sigma_j(s-)\,\Delta_e^F .
 \tag{11}
\]
Here the average integrates the remaining uniforms, conditional on the state, the two local candidate pairs, their actual older branch, and the continuing clock schedule. Direct further propagation from the changed neighbor cancels in the inactive \(e'\) branch because the two \(e\) continuations start from the identical configuration. Thus (11) is a mixed difference of the *entire terminal magnetic observable* with respect to two genuine, adjacent-site noise inputs.

For a deterministic space-time window \(\mathcal W\), and two or four nonnegative magnetic probes \(F_1,\ldots,F_m\), the signed product of these full differences satisfies
\[
 \mathbb E\sum_{e\in\mathcal W}\mathbf1_{L_e}
       \prod_{a=1}^m\mathbb E_{\rm future}[\partial_{e'}\partial_e F_a]
     \ \asymp_\beta\
 \mathbb E\sum_{e\in\mathcal W}p_eq_e\prod_{a=1}^m\Delta_e^{F_a},
                       \qquad m=2,4 .
 \tag{12}
\]
To prove the lower bound use (11) and even \(m\), then the conditional \(p_0^2\) bound at \(e'\). For any fixed Palm event \(e\), the pre-update state has law \(\mu_\Lambda\) conditional on the times, and the continuation gradients depend on that state and future clock times only. Therefore after averaging that state and the fresh candidates at \(e\), the past clock requirement \(G_e\) costs precisely its Palm probability independently of the remaining expectation. Lastly \(\mathbb P(H_e\mid p,p')\ge2d_\beta pq\). For the upper bound discard the past restrictions and use \(\mathbb P(H_e\mid p,p')\le2pq\). Integrating the nonnegative quantities over the event intensity proves (12), including infinite old windows by monotone convergence. Zero-field spin reversal interchanges the two signs in (11) and preserves the products and restrictions, so one may require the plus sign for each individual mixed difference at an additional factor two in the expectation.

For \(F_1=A,F_2=B\) and \(\mathcal W=\{s\le-c_0R^2\}\), (7) and (12) give order-one mean and order-one probability for order-one total mass of the genuine mixed responses. The probability bound follows from domination by four times the total \(W_e\) and its uniform second moment in (4). For \(m=4\) the right side of (12) is comparable to the *actual positive local term* in (9a) restricted to the same window, since \(1-pq\in[3/4,1]\). The two circuits permit independent continuations across different factors in this product. Moreover each candidate earlier event \(e'\) supplies at most one later retained event, because any earlier such event would already be a forbidden ring in \(N(j)\). Each later event has just one assigned \(e'\). Independently color clock events red or blue with equal probabilities and keep red-to-blue pairs. These pairs share no updates, and one quarter of the positive total in (12) survives in expectation. This produces an actual family of disjoint nonlinear pairs at the indicated ages. Their magnetic continuations can still interact. The unresolved lower bound concerns the squared weights and physical compensation in (10).

## Two genuine marks in the canonical spectral sample

Return to the whole-update Hoeffding spectrum conditional on the actual clocks, with the original chronological order. For a nonnegative magnetic probe \(F\), write
\[
 \lambda_e(F)=\sum_{\max S=e}\|F_S\|_2^2,\qquad
 \lambda_{e',e}(F)=\sum_{\max S=e,\ e'\in S}\|F_S\|_2^2 .
\]
For almost every fixed clock configuration satisfying \(G_e\),
\[
        c_\beta\,\lambda_e(F)\ \le\ \lambda_{e',e}(F)
                                   \ \le\ \lambda_e(F).
 \tag{13}
\]
The upper bound is by inclusion. For the lower bound, average all marks later than \(e\) to obtain \(f\). Keep every other mark fixed and form the rectangle difference in two iid uniform candidates at each of \(e'\) and \(e\). Its squared mean over all marks and candidates is exactly \(4\lambda_{e',e}(F)\). Indeed each update-coordinate centering projection is orthogonal, and averaging a squared two-copy difference yields twice its squared norm at each coordinate. Sorting the two marks in each coordinate leaves the square unchanged. On \(L_e\) this rectangle is the mixed difference (11). The reset probability at \(e'\) conditional on the spin history is at least \(p_0^2\), and the \(H_e\) probability at the fresh event is at least \(2d_\beta p_eq_e\). Thus the squared mean at fixed eligible clocks is at least \(2p_0^2 d_\beta\,\mathbb E_\mu[p_eq_e(\Delta_e^F)^2]=2p_0^2d_\beta\lambda_e(F)\). This also identifies a positive part of the lower comparison using rectangles with a genuinely operative two-input gate.

For every event \(e\), \(\lambda_e(F)=\mu_\Lambda[p_eq_e(\Delta_e^F)^2]\) depends on the future clock schedule alone, since the pre-update spin has the Gibbs law conditional on all clocks. The Palm cost of \(G_e\) is therefore still a fixed factor for an arbitrary product of two such weights. As a result, for independent conditional spectral samples from \(A,B\), and any deterministic space-time window \(\mathcal W\), one has
\[
\begin{split}
 &\mathbb P\big(\max S_A=\max S_B=e\in\mathcal W,\,
                   G_e,\ e'\in S_A\cap S_B\big)\\
 &\hspace{30mm}\asymp_\beta
   \mathbb P\big(\max S_A=\max S_B\in\mathcal W\big).
\end{split}
\tag{14}
\]
Indeed the two unnormalized sides are \(\mathbb E\sum_{e\in\mathcal W}\mathbf1_{G_e}\lambda_{e',e}(A)\lambda_{e',e}(B)\) and \(\mathbb E\sum_{e\in\mathcal W}\lambda_e(A)\lambda_e(B)\), with the same \(V_AV_B\) normalization. Equation (13) and the Palm comparison prove (14). For one sample the identical argument gives
\[
 \mathbb P\big(\max S_F=e\in\mathcal O,\ G_e,\ e'\in S_F\big)
                 \ge c_\beta\,\mathbb P(S_F\subset\mathcal O)\ge c_{F,\beta}>0
\]
for either of the separated probes and \(T=c_0R^2\) as in (7). The final probability uses \(\mathbb E[\bar F^2]/V_F\) and the two-point prediction estimate. Thus a single late canonical sample contains an actual neighboring pair at its chronologically latest dependency with positive probability.

For the independent two-sample experiment, (3) and the variance comparison preceding (5a), now in chronological order, imply
\[
 D_R+3\operatorname{Var}(\mathbb E[Y_0^2\mid K])
 \ \ge\ 8V_AV_B\,
   \mathbb P\big(\max S_A=\max S_B\in\mathcal O\big).
 \tag{15}
\]
Both the square correction \(K\) in (9) and the chronological maxima in (15) use the same actual update sequence. Equation (14) shows precisely when a second, common adjoining physical event can be included at a fixed cost. A lower bound for only the separate one-sample probabilities does not supply a lower bound for the independent coincidence in (15).

There is a version at arbitrary true update order with an explicit cost. Fix \(k\ge2\) and an anchoring event \(e_0=(i,s)\). Alternate between \(j=j(i)\) and \(i\) for the earlier events \(e_1,\ldots,e_{k-1}\), placing \(e_\ell\) in \((s-\ell,s-\ell+1/4)\). In the fixed neighborhood \(\{i,j\}\cup N(i)\cup N(j)\) require precisely these events on \((s-k+1,s)\). Call the resulting clock pattern \(G_{e_0,k}\). Its Palm probability is at least \((e^{-14}/4)^{k-1}\), independently of the future schedule. Require the two candidates at the earliest event to set opposite spins obliviously. At each of the \(k-1\) subsequent gates require the selector to straddle the actual local threshold and to cease straddling after flipping the spin at the other site. Conditional on the whole actual trajectory and schedule, the earliest restriction costs at most a factor \(p_0^{-2}\) in inverse probability, and each later one has conditional probability at least \(p_0d_\beta\). For example if \(p'>p\) and the actual output is plus, the extra uniform only needs to lie in \((p,p')\). If the output is minus, the used mark must lie in that interval within its allowed range and the spare must lie below \(p\). The other sign of the threshold shift gives the reflected estimates. These costs multiply because conditional on the state trajectory the used uniforms are independent on their respective allowed intervals, and the spare uniforms are independent.

Form the full \(2^k\)-term mixed difference of the conditional terminal mean in the \(k\) selector coordinates. On the specified pattern, in the branch opposite to the actual earliest selector the next gate is independent of its selector, so that entire part of the difference cancels. In the surviving branch the earliest selector is fixed at its actual value. Repeat this argument through the gates. The only remaining difference is \(\pm\Delta_{e_0}^F\), with the same sign for all positive readouts. The quiet neighborhood ensures that the flipped input reaches the next gate as a difference at just the designated site at each such cancellation.

At fixed qualifying clocks the mean square of an unrestricted \(k\)-coordinate rectangle is \(2^k\) times the spectral mass of the sets containing all \(k\) coordinates and ending at \(e_0\). This follows by applying the one-coordinate squared-difference identity \(k\) times. The preceding calculation bounds that mass below by \(c_\beta^k\lambda_{e_0}(F)\), with an absolute-in-\(k\) constant \(0<c_\beta<1\) at fixed \(\beta_c\). Thus, after averaging the clocks and decreasing \(c_\beta\) to absorb their pattern cost and two copies, one gets
\[
\begin{split}
 \mathbb P\big(&\max S_A=\max S_B=e_0\in\mathcal O,\ G_{e_0,k},\
                \{e_0,\ldots,e_{k-1}\}\subset S_A\cap S_B\big)\\
 &\hspace{12mm}\ge c_\beta^k\,
                       \mathbb P(\max S_A=\max S_B\in\mathcal O).
\end{split}
\tag{16}
\]
The one-sample counterpart is at least \(c_\beta^k\,\mathbb P(S_F\subset\mathcal O)\), which is \(\gtrsim c_\beta^k\) on these records for the separated probes. In particular at \(k=\lfloor\eta\log R\rfloor\), \(\eta>0\) fixed, a portion of their canonical old update spectrum at least \(cR^{-C_\beta\eta}\) contains this high-order chain at its latest event. This lower bound uses neither the Binder deficit nor a Gaussian encoding of the physical marks. The exponential cost in (16) still allows most of the spectrum to lie elsewhere.

One can see the effect of spreading in an exact heat-bath control. Take \(n\) independent three-vertex ferromagnetic paths at a fixed \(\beta>0\). Sum the two endpoints in every path, with factor \(1/\sqrt{nv}\), where \(v\) is the one-path variance of their sum. Use the left and right endpoint populations as \(A,B\). In a fixed short time interval one path has positive probability of updating its center, then each endpoint once, with no other updates through the terminal time. The center's two forced successors then give each endpoint a mean difference \(2\tanh\beta\) before normalization. The local nonlinear mark test at the center retains a positive fraction by (1). Summing one such center gate per path gives order-one total two-leg mass. Every magnetic response of one path carries the factor \(n^{-1/2}\), so its squared two-leg weight is of order \(n^{-2}\), and the expectation of the full sum of squared weights is \(O(1/n)\) by the one-path fourth-moment estimate. Similarly \(K\) is a sum of independent one-path observables divided by \(nv\), with variance \(O(1/n)\). The normalized magnetization is asymptotically Gaussian and its physical fourth cumulant is the one-path fourth cumulant divided by \(nv^2\). This example concerns the unsquared local-gate test. Its paths have fixed finite diameter.

## A Gaussian-preserving comparator

Let \(G_1,G_2\) be independent standard Gaussians. An independent fair selector returns their maximum on plus and their minimum on minus. The output \(X\) is standard Gaussian since it picks a uniformly random order statistic. The gate is increasing in all three inputs and odd under simultaneous sign reversal. At each real threshold the output indicator is exactly the three-input majority rule for the selector and the two input indicators. This local Boolean gate occurs with positive probability in the actual heat bath: take four spectator neighbors with zero spin sum and the lower and upper candidates in the respective intervals \((p(-2\beta_c),1/2)\) and \((1/2,p(2\beta_c))\), where \(p(h)=(1+\tanh h)/2\). The comparison applies the same selector at every real threshold.

Write \(X=S+\varepsilon|D|\) with \(S=(G_1+G_2)/2\), \(D=(G_1-G_2)/2\) independent \(N(0,1/2)\). The selector occurs in a whole-coordinate spectral sample with probability \(\mathbb E D^2=1/2\), hence two samples contain that common nonlinear gate with probability \(1/4\). A calculation also attains equality in the compensation of (3). Reveal \(D\) first, then reveal \(S\) on a Brownian clock of length \(1/2\), and finally the selector. The formula for the combined continuous martingale and final fair jump follows from Itô's fourth-power identity on the continuous segment and the fair-bit calculation at the jump. The total bracket is \(Q=1/2+D^2\), the jump has \(\mathbb E b^4=3/4\), and \(\mathbb E[X^2\mid Q]=Q\) with \(\operatorname{Var}Q=1/2\). Thus \(2\mathbb E b^4=3\mathcal B_X=3/2\) while the fourth cumulant is zero. This example isolates the obstruction in the dynamical estimate. For the Ising heat bath the remaining unknown is whether genuine common updates have enough squared mass after accounting for prediction of the magnetic square by their full bracket.
