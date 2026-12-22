# A conditional-variance budget for every observation strength

Date: 2026-10-27. Phase 2, session 1. Author development with complete analytic derivations; separate independent review is pending. This continues [the actual finite-strength obstruction](retained-response-01.md). No numerical experiment is a premise.

**Provenance correction.** The full signed field-envelope Loewner order was already proved in [Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md, §3](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md) at frozen commit ad44e35149b82033b1705c47aabe30227b469c73. Earlier wording calling that field-envelope strengthening new in this unit was incorrect. The local DG2 argument is an alternate positive-source comparison proof. The retained-response, residual-density, and observation-strength budgets below remain this note's increment; their mathematical statements are unchanged.

## Result and provenance

The coefficient-one multiplicative comparison fails in the genuine five-spin model of the preceding note. There is nevertheless a useful replacement which keeps the actual source, actual retained marginal, and common observation density. It uses the **size of the discarded conditional variance**, and works for arbitrary attachment geometry, with the exact possibly nonlinear conditional predictor.

Let \(X\) be the original nonnegative linear spin source, \(C=EX^2>0\), and retain a spin record \(\mathscr R\). Put

\[
 P=E[X\mid\mathscr R],\qquad
 V=\operatorname{Var}(X\mid\mathscr R),\qquad
 C_*=EP^2,\quad \alpha=C_*/C,\quad \epsilon=1-\alpha.
 \tag{RB1}
\]

Suppose the deterministic conditional-variance ceiling is

\[
 0\le V\le K,\qquad \beta=K/C.
 \tag{RB2}
\]

For two independent replicas and any common Markov observation \(Y\) of their retained overlap, the normalized even responses satisfy

\[
 m_Y-1=\alpha(m_{*,Y}-1)+e_Y,
 \qquad -\epsilon\le e_Y\le\beta-\epsilon,
 \tag{RB3}
\]

and

\[
 \boxed{
 E e_Y^2\le\epsilon(\beta-\epsilon)
 \le\frac{\beta^2}{4}.}
 \tag{RB4}
\]

These estimates are uniform over observation strength, observation set, and channel. For the Brownian Gaussian channel, the complete time-integrated squared error in its first source-response kernel is at most the same right side. A pointwise matrix bound for the second source-response kernel is given in §4; it uses the actual posterior covariance, without claiming that covariance is dominated by its initial value.

For any finite zero-field ferromagnet and deterministic retained spin set, the already known Ding–Song–Sun comparison gives a choice \(K\le C\). Then (RB4) also gives

\[
 E e_Y^2\le\alpha(1-\alpha).
 \tag{RB5}
\]

For the **original critical cubic model**, the Phase 1 grid-elimination estimate supplies

\[
 \beta_{L,r}\le C_\psi\frac{\chi_r}{\chi_{\lfloor L\rfloor}}.
 \tag{RB6}
\]

Consequently the even-source error is \(O(\chi_r/\chi_{\lfloor L\rfloor})\) in \(L^2\), uniformly at every Gaussian strength including complete observation. Its integrated first-kernel squared cost is \(O((\chi_r/\chi_{\lfloor L\rfloor})^2)\). This applies to the true critical grid marginal and its nonlinear predictor. It does not turn that marginal into an ordinary pair Ising model.

The deterministic variance ceiling itself is **prior input**, not a new tail theorem. Phase 1 unit 3.3.8 explicitly records it in [CQ4](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/conditional-covariance-batch-03.md), and proves the stronger grid-dependent estimate in [amplitude-mechanism.md, §§2–4](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/amplitude-mechanism.md). The present increment is its use in the actual two-replica observation experiment, the bounded residual density, the all-strength response budget, and the composition statement. The exact two-terminal response identity is prior TP19–TP23; the proof below extends its conditional-expectation form to nonlinear predictors and pays its residual.

There is a further response improvement using the prior Phase 1 field-envelope comparison: the all-plus retained pin gives a deterministic lower bound \(L_R\le V\). The response budget then depends on the **boundary dependence** of the discarded variance:

\[
 Ee_Y^2
 \le\frac{(EV-L_R)(K_R-EV)}{C^2}
 \le\frac{(K_R-L_R)^2}{4C^2}.
 \tag{RB6a}
\]

This includes exact transfer when the discarded variance is constant even if its mean is large. Section 2a gives the proof and the corresponding improvements of the Brownian bounds.

## 1. Conditional variance in the finite original model

Take a finite free zero-field pair Ising ferromagnet on a vertex set \(W\), with finite nonnegative couplings and

\[
 X=\sum_{x\in W}w_x\sigma_x,\qquad w_x\ge0.
\]

Let \(R\subseteq W\) be deterministic, \(B=W\setminus R\), and \(\mathscr R=\sigma(\sigma_x:x\in R)\). Define

\[
 K_R=\operatorname{Var}_{B,0}^{\mathrm f}
       \left(\sum_{x\in B}w_x\sigma_x\right).
 \tag{RB7}
\]

After a retained configuration is fixed, the unobserved spins have their original internal pair couplings and the possibly signed field

\[
 h_x=\sum_{y\in R}J_{xy}\sigma_y.
\]

Ding–Song–Sun, [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/pdf/2107.09243), bounds their covariance entrywise by the zero-field free covariance on the same induced graph \(B\). Summing with the nonnegative \(w_xw_y\), then using zero-field domain monotonicity, proves

\[
 \boxed{0\le V\le K_R\le C.}
 \tag{RB8}
\]

This is an ordinary single-replica conditional law. DSS is not applied to the allocation posterior. In particular no invalid entrywise-to-Loewner step for signed sources occurs. Isolated components and \(B=\varnothing\) are included.

Total variance gives

\[
 EV=C-C_*=C\epsilon\le K_R.
 \tag{RB9}
\]

The following sections in fact need only (RB2), the exact conditional predictor, and replica independence. They do not need a two-terminal hypothesis. The useful special role of two-terminal elimination is that it keeps \(P\) a nonnegative **linear** source in an effective pair ferromagnet, as proved in the earlier TP manuscript and [non-gaussian-01.md](non-gaussian-01.md).

## 2. Exact common-law observation identity and a bounded residual density

Let \(\sigma,\tau\) be independent original replicas. Use primes for the second-replica quantities \(X',P',V'\), and let

\[
 q_R=(\sigma_i\tau_i)_{i\in R}.
\]

The observation \(Y\) is any Markov channel from \(q_R\), with its auxiliary randomness independent of the original replicas given \(q_R\). In particular, the original and retained experiments have exactly the same output law.

Assume first \(C_*>0\), and define

\[
 \begin{aligned}
 m_Y&=E[X^2/C\mid Y],&
 m_{*,Y}&=E[P^2/C_*\mid Y],\\
 d_Y&=E[XX'/C\mid Y],&
 d_{*,Y}&=E[PP'/C_*\mid Y],\\
 U_Y&=E[V/C\mid Y],&
 e_Y&=U_Y-\epsilon.
 \end{aligned}
 \tag{RB10}
\]

Conditioning on the retained spin configurations in both replicas gives

\[
 E[X^2\mid\sigma_R,\tau_R]=P^2+V,
 \qquad
 E[XX'\mid\sigma_R,\tau_R]=PP'.
\]

The second identity follows from independence of the two original replicas; no independence conditional on their product is asserted. Taking the actual channel conditional expectation proves

\[
 \boxed{
 m_Y=\alpha m_{*,Y}+U_Y,\qquad
 d_Y=\alpha d_{*,Y}.}
 \tag{RB11}
\]

Moreover

\[
 0\le U_Y\le\beta,\qquad EU_Y=\epsilon.
 \tag{RB12}
\]

The centering of (RB11) is (RB3). Since \(U_Y^2\le\beta U_Y\),

\[
 \operatorname{Var}(U_Y)
 \le\beta\epsilon-\epsilon^2
 =:\mathcal B,\qquad
 \mathcal B=\epsilon(\beta-\epsilon).
 \tag{RB13}
\]

Conditional expectation also gives the sometimes sharper bound

\[
 E e_Y^2\le\operatorname{Var}(V/C)\le\mathcal B.
 \tag{RB14}
\]

The extreme-value bound in (RB13) is a generic bounded-variable inequality; no sharpness claim within a specified Ising family is needed.

When \(\epsilon>0\), put \(r_Y=U_Y/\epsilon\). Then \(r_Y\ge0\), \(Er_Y=1\), and

\[
 \boxed{m_Y=\alpha m_{*,Y}+\epsilon r_Y.}
 \tag{RB15}
\]

Thus the original squared-source biased output is an exact mixture of the predictor squared-source biased output and a residual-variance biased output. This has several immediate uniform consequences:

\[
 \begin{aligned}
 \|m_Y\,d\mathbb P_Y-m_{*,Y}\,d\mathbb P_Y\|_{\mathrm{TV}}
   &\le\epsilon,\\
 E|e_Y|&\le\frac{2\epsilon(\beta-\epsilon)}{\beta}
       \quad(\beta>0),\\
 Ee^{\theta e_Y}
   &\le\frac{\beta-\epsilon}{\beta}e^{-\theta\epsilon}
      +\frac{\epsilon}{\beta}e^{\theta(\beta-\epsilon)}.
 \end{aligned}
 \tag{RB16}
\]

Here total variation uses one half of the \(L^1\) density difference. The latter two estimates follow by putting the convex functions \(|u-\epsilon|\) and \(e^{\theta(u-\epsilon)}\) below their secants on \([0,\beta]\), then using \(EU_Y=\epsilon\). If \(\beta=0\), all residual terms vanish. If \(\epsilon=0\), nonnegativity forces \(V=0\), again giving an exact identity without a residual.

In the finite positive-source setting (RB8), \(\alpha=0\) implies \(\epsilon=1\le\beta\le1\), hence \(V=C\) almost surely. Then \(P=0\), \(m_Y=1\), and \(d_Y=0\), without dividing by \(C_*=0\).

The result never replaces the common output density by a Gaussian reference or factors a reciprocal denominator. For a finite observed overlap vector and kernel \(k(y\mid q)\), the same density \(p(y)=\sum_q\mu_R(q)k(y\mid q)\) appears in all three conditional expectations in (RB11). The identity holds before, and therefore after, that common division.

## 2a. All-plus lower bound and the boundary-oscillation budget

In the finite model of §1, put

\[
 H_x=\sum_{y\in R}J_{xy},\qquad
 L_R=\operatorname{Var}_{B,H}
         \left(\sum_{x\in B}w_x\sigma_x\right).
 \tag{RB16a}
\]

This is the actual discarded-source variance under all-plus retained pins. Every other retained configuration induces a field \(h\) with \(|h_x|\le H_x\). The already proved full signed field-envelope order in [Phase 1 unit 3.3.2, §3](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md) applies to this source. The local DG2 proof in [non-gaussian-01.md](non-gaussian-01.md), summed with positive \(w_xw_y\), gives an alternate derivation of the same bound:

\[
 \boxed{L_R\le V\le K_R.}
 \tag{RB16b}
\]

This step permits arbitrarily many retained attachments. It compares ordinary finite conditional spin laws and does not use a sign theorem in an allocation posterior. The upper endpoint remains the credited DSS free-boundary variance. The lower endpoint need not be the free-boundary variance of another graph.

More generally, whenever deterministic \(0\le L\le V\le K\) are available, set

\[
 \ell=L/C,\qquad
 \beta_{\rm osc}=(K-L)/C=\beta-\ell,\qquad
 \epsilon_{\rm osc}=(EV-L)/C=\epsilon-\ell.
 \tag{RB16c}
\]

Then \(U_Y-\ell\in[0,\beta_{\rm osc}]\) with mean
\(\epsilon_{\rm osc}\), and its centered fluctuation remains exactly \(e_Y\). All bounded-variable arguments in §2 apply to this shifted residual. In particular,

\[
 \boxed{
 Ee_Y^2\le\mathcal B_{\rm osc}
 :=(\epsilon-\ell)(\beta-\epsilon)
 \le\frac{(\beta-\ell)^2}{4}
 \le\mathcal B.}
 \tag{RB16d}
\]

When \(\epsilon_{\rm osc}>0\), there is the exact three-component mixture

\[
 m_Y
 =\alpha m_{*,Y}+\ell+
       \epsilon_{\rm osc}\,
       \frac{U_Y-\ell}{\epsilon_{\rm osc}}.
 \tag{RB16e}
\]

The weights sum to one. The constant term is the unchanged base output law; the last term is a genuine nonnegative density. If \(\epsilon_{\rm osc}=0\), nonnegativity forces \(V=L\) almost surely, so \(e_Y=0\) for every observation.

Every centered-response budget below remains valid with
\(\mathcal B_{\rm osc}\) in place of \(\mathcal B\). The residual entropy statement (RB21) likewise applies to \(U_t-\ell\), giving
\(\epsilon_{\rm osc}\log(\beta_{\rm osc}/\epsilon_{\rm osc})\).
The matrix inequality (RB23) sharpens to

\[
 -(U_t-\ell)R_t
 \preceq H^m_t-\alpha H^{m_*}_t
 \preceq(\beta-U_t)R_t,
 \tag{RB16f}
\]

by applying the same positive-matrix argument to
\(\overline U-\ell\). Its whitened operator norm is at most
\(\beta_{\rm osc}\).

This refinement explains the one-terminal exact reduction without estimating its possibly large discarded mean variance: in that class the conditional variance is constant, hence its actual oscillation is zero. A coarse upper bound \(K_R\) need not detect that constancy; when the exact variance is known, take its common value for both \(L\) and \(K\). For a two-terminal or multi-terminal branch, the all-plus/free-boundary difference gives a directly specified sufficient oscillation bound.

## 3. All-strength Brownian response and entropy budget

Fix a finite observed set \(I\subseteq R\) and deterministic \(u_i\ge0\). In the notation of the Phase 1 [Gaussian allocation manuscript, GA4–GA13](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), observe

\[
 O_i(t)=t u_iq_i+B_i(t),\qquad
 \mathscr Y_t=\sigma(O_i(s):i\in I,0\le s\le t).
 \tag{RB17}
\]

Let

\[
 \overline U(q_R)=E[V/C\mid q_R],\qquad
 U_t=E[\overline U\mid\mathscr Y_t],\qquad e_t=U_t-\epsilon.
\]

The observable \(\overline U\) lies in \([0,\beta]\). With \(S_i=u_iq_i\), write \(\operatorname{Cov}_t\) for the actual posterior covariance. The innovations are

\[
 dW_i(t)=dO_i(t)-E[S_i\mid\mathscr Y_t]dt.
\]

The finite-dimensional Bayes/Itô formula gives

\[
 de_t=b^e(t)\cdot dW(t),\qquad
 b_i^e(t)=\operatorname{Cov}_t(\overline U,S_i).
 \tag{RB18}
\]

For completeness, the posterior density is proportional to
\(\exp(\sum_i u_iO_i(t)q_i)\), since the quadratic likelihood term is constant in \(q\). Differentiating the numerator and denominator for \(U_t\), with the Itô correction, gives (RB18). The formula needs only the finite observed signal vector and a bounded latent observable, even if the underlying Ising lattice is infinite.

Linearity of covariance and (RB11) show that \(b^e=b^m-\alpha b^{m_*}\) for the same posterior. The martingale isometry now gives, for every \(T\le\infty\),

\[
 \boxed{
 \int_0^T E\|b^m(t)-\alpha b^{m_*}(t)\|^2dt
 =Ee_T^2
 \le\mathcal B.}
 \tag{RB19}
\]

At \(T=\infty\), use \(L^2\) martingale convergence and monotone convergence for the integral. When all listed \(u_i>0\), \(O_i(t)/t\to u_iq_i\) almost surely, so the endpoint is the complete-\(q_I\) predictor. Zero strengths simply omit their coordinates.

There is also a simultaneous path bound, independent of the strength horizon:

\[
 E\sup_{t\ge0}|m_t-1-\alpha(m_{*,t}-1)|^2
 \le4\mathcal B.
 \tag{RB20}
\]

This is Doob's \(L^2\) inequality for the single residual martingale. The pointwise interval in (RB3) holds simultaneously for all \(t\) after choosing its continuous version. The same energy budget holds at stopping times by stopped martingale isometry.

A related first-power information budget is available when \(\epsilon>0\). Apply Itô to \(U_t\log(U_t/\epsilon)\), with positive regularization and a limit at zero if needed. Convexity and \(0\le U_t\le\beta\) give

\[
 \begin{aligned}
 \frac12\int_0^\infty
    E\frac{\|b^e(t)\|^2}{U_t}\,dt
 &=E\left[U_\infty\log\frac{U_\infty}{\epsilon}\right]\\
 &\le\epsilon\log\frac{\beta}{\epsilon}
 \le\frac{\beta}{e}.
 \end{aligned}
 \tag{RB21}
\]

The ratio is zero on \(U_t=0\), where the bounded nonnegative latent observable has zero conditional variance and \(b^e(t)=0\). This is the actual residual-density entropy budget; its denominator is retained. It is not an unweighted Hessian-square estimate.

## 4. A pointwise bound for the second response kernel

Set

\[
 R_t=\operatorname{Cov}_t(S,S),\qquad
 H^e_t=E_t[(\overline U-U_t)(S-E_tS)(S-E_tS)^T].
 \tag{RB22}
\]

By the same linearity, \(H^e_t=H^m_t-\alpha H^{m_*}_t\), in exactly the GA11 convention. Since \(0\le\overline U\le\beta\), the matrix

\[
 A_t=E_t[\overline U(S-E_tS)(S-E_tS)^T]
\]

satisfies \(0\preceq A_t\preceq\beta R_t\). Subtract \(U_tR_t\) to obtain

\[
 \boxed{
 -U_tR_t\preceq H^m_t-\alpha H^{m_*}_t
 \preceq(\beta-U_t)R_t.}
 \tag{RB23}
\]

Similarly, the covariance matrix of \((\overline U,S)\) is positive semidefinite. Cauchy–Schwarz, with 
\(\operatorname{Var}_t\overline U\le U_t(\beta-U_t)\), gives

\[
 b^e(t)b^e(t)^T
 \preceq U_t(\beta-U_t)R_t.
 \tag{RB24}
\]

Both bounds are in the **actual** posterior metric. On its range,

\[
 \|R_t^{\dagger/2}H^e_tR_t^{\dagger/2}\|_{\rm op}
 \le\beta,\qquad
 (b^e)^TR_t^\dagger b^e\le U_t(\beta-U_t),
 \tag{RB25}
\]

where the dagger is the Moore–Penrose inverse. The null directions cause no problem: a direction with zero posterior signal variance has zero centered signal almost surely, hence zero first and second source responses in that direction.

These identities do not assert \(R_t\preceq R_0\), \(R_t\preceq I\), or a graph-size-free bound on the ordinary Hilbert–Schmidt norm of \(H_t^{m_*}\). Those are exactly the posterior issues left by the earlier allocation work. The new small factor \(\beta\) applies to the **discarded** source term.

## 5. Transfer of observed variance and the physical signal interface

Write \(v_{*,Y}=\operatorname{Var}(m_{*,Y})\). Expanding (RB3) retains the true cross response:

\[
 \operatorname{Var}(m_Y)
 =\alpha^2v_{*,Y}
   +2\alpha\operatorname{Cov}(m_{*,Y},e_Y)+Ee_Y^2.
 \tag{RB26}
\]

Thus

\[
 \begin{aligned}
 \sqrt{\operatorname{Var}(m_Y)}
 &\le\alpha\sqrt{v_{*,Y}}+\sqrt{\mathcal B},\\
 \left|\operatorname{Var}(m_Y)-\alpha^2v_{*,Y}\right|
 &\le2\alpha\sqrt{v_{*,Y}\mathcal B}+\mathcal B.
 \end{aligned}
 \tag{RB27}
\]

The nonnegative-source Ising pairing inequality gives \(EX^4\le3C^2\). Conditional Jensen yields \(EP^4\le EX^4\), including a nonlinear \(P\). Hence

\[
 v_{*,Y}\le\frac{3}{\alpha^2}-1,
 \qquad
 \left|\operatorname{Var}(m_Y)-\alpha^2v_{*,Y}\right|
 \le2\sqrt{(3-\alpha^2)\mathcal B}+\mathcal B.
 \tag{RB28}
\]

When the two-terminal condition makes \(P\) a positive linear source in an effective pair ferromagnet, pairing there improves the first bound to \(v_{*,Y}\le2\). For a general grid predictor the weaker displayed bound is the justified one.

Define the algebraic observed contrast

\[
 \mathfrak D_Y=Ed_Y^2-\operatorname{Var}(m_Y),\qquad
 \mathfrak D_{*,Y}=Ed_{*,Y}^2-v_{*,Y}.
\]

Then

\[
 \boxed{
 \mathfrak D_Y-\alpha^2\mathfrak D_{*,Y}
 =-2\alpha\operatorname{Cov}(m_{*,Y},e_Y)-Ee_Y^2,}
 \tag{RB29}
\]

and the absolute error is bounded by (RB28). The preceding five-spin counterexample shows why dropping that cross term is invalid. For a nonlinear \(P\), no identification of \(\mathfrak D_{*,Y}\) with its fourth cumulant, no allocation monotonicity, and no positivity of that contrast is assumed.

For the original Gaussian allocation experiment, the already proved GA9 and GA19 supply the concrete physical interface. With

\[
 M=D_u(G_I\circ G_I)D_u,\quad
 a_i=(EX\sigma_i)^2/C,\quad
 A=\sum_{i\in I}u_i^2a_i^2,\quad \|M\|_{\rm op}\le1,
\]

and original normalized fourth deficit

\[
 \delta_X=\frac{3C^2-EX^4}{2C^2},
\]

one obtains at every fixed \(t>0\)

\[
 \boxed{
 \delta_X\ge\frac{tA}{1+t}
       -\left(\alpha\sqrt{v_{*,t}}+\sqrt{\mathcal B}\right)^2.}
 \tag{RB30}
\]

The signal is unchanged except for its normalization: since \(i\in R\), \(EP\sigma_i=EX\sigma_i\). Thus \(M_*=M\) and \(A=\alpha^2A_*\), even for a nonlinear predictor.

For example, a future estimate \(v_{*,t}\le L t^2A_*\) would imply

\[
 \delta_X\ge\frac{tA}{1+t}
       -\left(\sqrt L\,t\sqrt A+\frac\beta2\right)^2.
 \tag{RB31}
\]

A regime \(\beta=o(\sqrt A)\) would pay the discarded even response in that interface. A fixed positive lower bound for \(A\), together with \(\beta\to0\), is sufficient for that particular payment. Neither the required predictor estimate nor a macroscopic signal floor is proved here.

## 6. Nested exact retention: the full residual is charged once

Let \(R_0\supseteq R_1\supseteq\cdots\supseteq R_n\) be deterministic retained sets, with \(\mathscr R_k=\sigma(\sigma_i:i\in R_k)\). Put

\[
 P_k=E[X\mid\mathscr R_k],\quad C_k=EP_k^2,\quad
 V_k=\operatorname{Var}(X\mid\mathscr R_k).
\]

Take \(R_0=W\), so \(P_0=X\), \(C_0=C\), \(V_0=0\). Define the stage conditional variances

\[
 T_k=\operatorname{Var}(P_{k-1}\mid\mathscr R_k),\qquad
 ET_k=C_{k-1}-C_k.
 \tag{RB32}
\]

The conditional total-variance identity gives

\[
 V_k=E[V_{k-1}\mid\mathscr R_k]+T_k,
 \qquad
 V_n=\sum_{k=1}^nE[T_k\mid\mathscr R_n].
 \tag{RB33}
\]

For any common observation of the final retained overlap,

\[
 e_Y^{(n)}
 =\frac1C\sum_{k=1}^n
   \left(E[T_k\mid Y]-(C_{k-1}-C_k)\right).
 \tag{RB34}
\]

The centered terms in this sum need not be orthogonal. Orthogonality of the *linear predictor increments* does not imply orthogonality of their conditional squared increments or of their allocation projections. No root-sum-squares addition of stage errors is used.

Instead apply (RB2)–(RB4) directly to \(V_n\). If \(V_n\le K_n\), then with
\(\alpha_n=C_n/C\), \(\epsilon_n=1-\alpha_n\), \(\beta_n=K_n/C\),

\[
 \boxed{
 E|e_Y^{(n)}|^2\le\epsilon_n(\beta_n-\epsilon_n),
 \quad
 \int_0^\infty E\|b^{m_0}-\alpha_n b^{m_n}\|^2dt
 \le\epsilon_n(\beta_n-\epsilon_n).}
 \tag{RB35}
\]

There is no factor depending on the number of elimination stages. These statements compare the original source with the final exact predictor under one final common observation experiment. They do not compare changing observations or changing physical scales.

For perspective, if each stage stays in the positive-linear, pair-Ising class, DSS supplies \(T_k\le C_{k-1}\). The separate numerical budgets obey

\[
 \sum_k C_k(C_{k-1}-C_k)
 =\frac12\left(C^2-C_n^2-\sum_k(C_{k-1}-C_k)^2\right)
 \le\frac12(C^2-C_n^2).
 \tag{RB36}
\]

This arithmetic telescope by itself is not the variance of (RB34). Equation (RB35) is justified by the direct final conditional-variance ceiling, preserving all cross terms automatically.

## 7. Original critical cubic grid and an all-strength rate

Now use exactly \(\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\). Let the nonnegative compact smooth reference \(\psi\) and all real scales \(L\to\infty\) have the Phase 1 normalization

\[
 X_L=\Gamma_L^{-1}\sum_x\psi(x/L)\sigma_x,
 \qquad \Gamma_L^2=E\left(\sum_x\psi(x/L)\sigma_x\right)^2.
 \tag{RB37}
\]

Thus \(EX_L^2=1\). This is an actual-variance normalization for the comparison theorem; it does not replace the pure-power normalization required in the original problem.

For integer \(r\ge2\), retain the deterministic grid

\[
 \Sigma_r=\{x:\text{some }x_i\in r\mathbb Z\},\qquad
 \mathscr R_r=\sigma(\sigma_x:x\in\Sigma_r).
 \tag{RB38}
\]

Its complement consists of finite cells \(rz+\{1,\ldots,r-1\}^3\). The finite-range DLR equation makes distinct cells conditionally independent given the grid. Within each cell the original pair couplings remain, and the grid pins produce a signed boundary field. The prior DSS estimate therefore gives the deterministic ceiling

\[
 \begin{aligned}
 V_{L,r}&=\operatorname{Var}(X_L\mid\mathscr R_r)\le K_{L,r},\\
 K_{L,r}
 &=\Gamma_L^{-2}\sum_{\text{cell }D}\sum_{x,y\in D}
       \psi(x/L)\psi(y/L)
       \langle\sigma_x\sigma_y\rangle_{D,0}^{\mathrm f}\\
 &\le\Gamma_L^{-2}\chi_r\sum_x\psi(x/L)^2
 \le C_\psi\frac{\chi_r}{\chi_{\lfloor L\rfloor}}.
 \end{aligned}
 \tag{RB39}
\]

The exact cell majorant is also at most one by positivity and comparison with the full covariance. Only finitely many cells meet the compact source at fixed \(L\). Its nonlinear predictor \(P_{L,r}=E[X_L\mid\mathscr R_r]\) consequently depends on finitely many grid spins. The overlap experiment can observe any finite subset of the entire grid, including sites outside those cells. The constants below do not depend on that set or its strengths.

The same prior field-envelope comparison also gives the grid lower endpoint

\[
 L_{L,r}
 =\Gamma_L^{-2}\sum_{\text{cell }D}
   \operatorname{Var}_{D,+}
       \left(\sum_{x\in D}\psi(x/L)\sigma_x\right)
 \le V_{L,r}.
 \tag{RB39a}
\]

Here \(+\) means all original neighboring grid spins are fixed to \(+1\). Thus \(\mathcal B_{\rm osc}\) is available in the actual critical grid model as well. The displayed rates below use only the already paid upper endpoint \(K_{L,r}\); no unproved asymptotic estimate for \(K_{L,r}-L_{L,r}\) is substituted.

Put \(\beta=K_{L,r}\), \(\epsilon=EV_{L,r}\), and \(\alpha=1-\epsilon\). Equations (RB3), (RB19), and (RB20) give

\[
 \begin{aligned}
 \sup_{t\ge0}\|m_t-1-\alpha(m_{*,t}-1)\|_2
     &\le\frac{K_{L,r}}2,\\
 E\sup_{t\ge0}|m_t-1-\alpha(m_{*,t}-1)|^2
     &\le K_{L,r}^2,\\
 \int_0^\infty E\|b^m(t)-\alpha b^{m_*}(t)\|^2dt
     &\le\frac{K_{L,r}^2}{4}.
 \end{aligned}
 \tag{RB40}
\]

The deterministic interval additionally bounds the pathwise absolute difference by \(K_{L,r}\). Complete overlap observation is included by taking the strength limit or directly using (RB11). Increasing finite observed sets preserves these bounded-source estimates by martingale convergence; no claim about an infinite-dimensional Brownian stochastic integral is needed.

The observed variance and contrast errors have the uniform rate

\[
 \begin{aligned}
 |\operatorname{Var}(m_t)-\alpha^2\operatorname{Var}(m_{*,t})|
 &\le\sqrt{3-\alpha^2}\,K_{L,r}+K_{L,r}^2/4,\\
 |\mathfrak D_t-\alpha^2\mathfrak D_{*,t}|
 &\le\sqrt{3-\alpha^2}\,K_{L,r}+K_{L,r}^2/4.
 \end{aligned}
 \tag{RB41}
\]

Use the native susceptibility estimates already proved and adopted in Phase 1,

\[
 \chi_n\le Cn^2,\quad \chi_n\ge c n^{4/3},\quad
 \chi_n/n^{4/3}\longrightarrow\infty.
 \tag{RB42}
\]

For each fixed \(0<\eta<2/3\) and any integer schedule
\(2\le r(L)\le L^{2/3-\eta}\), all real sufficiently large \(L\) satisfy

\[
 K_{L,r(L)}=O(L^{-2\eta}).
 \tag{RB43}
\]

Thus (RB40)'s \(L^2\) error and (RB41)'s contrast error are \(O(L^{-2\eta})\), while the integrated squared first-kernel error is \(O(L^{-4\eta})\). At \(r(L)\le C_0L^{2/3}\), the strict susceptibility refinement gives \(K_{L,r(L)}\to0\), with no asserted rate. Floors and divisibility-compatible schedules do not restrict \(L\) to integer or dyadic values.

For a nested grid hierarchy with \(r_1\mid r_2\mid\cdots\mid r_n\), the final grid sigma-field is contained in the earlier ones. Section 6 applies, and the final \(K_{L,r_n}\) pays the entire source-response difference without a stage-count factor.

The grid ceiling, susceptibility estimates, and its original field/amplitude approximation are all credited prior results. The new statement is the uniform transfer through the **actual two-replica allocation channel**, with a bounded residual density and its full Gaussian-strength budget.

## 8. Scope, stopped routes, and next missing estimate

The first attempt bounded the generated two-terminal energy insertion directly using \(-\nu_1\ge0\). It yielded the weaker squared error \(1-\alpha^2\). The existing DSS conditional-variance ceiling improves this to \(\alpha(1-\alpha)\), and the grid-specific ceiling improves it to \(K_{L,r}^2/4\). The stronger argument is used above; no new coefficient monotonicity is inferred from it.

An attempted stagewise sum of squared budgets was also stopped. Formula (RB36) is a numerical telescope, while the actual stage responses retain cross correlations. Direct final conditioning supplies the valid bound (RB35).

The negative Gram entry and the genuine finite-strength counterexample in [retained-response-01.md](retained-response-01.md) remain valid. Equations (RB26) and (RB29) retain precisely the cross term responsible for that failure. The replacement bound is additive and quantitatively small when the original conditional-variance ceiling is small.

For the main critical task, this pays the discarded even-source contribution uniformly over the full observation-strength axis in a concrete grid regime. The surviving predictor and grid marginal still require a genuine estimate. In particular, no bound for \(v_{*,t}\) of the size needed in (RB31), no uniform positive \(A\), and no cross-physical-scale contraction is supplied. The predictor is nonlinear; general multi-terminal integration may generate higher interactions. The true grid law cannot be replaced by an ordinary Ising model when applying a source theorem that requires that hypothesis.

Consequently no fixed scaling dimension, pure-power amplitude, full-sequence law, non-Gaussian floor, or complete Möbius covariance follows from this note. The next useful target is a bound on the **retained** even response under the same observation law, with the required dependence on \(A\). Re-estimating the already small discarded conditional variance would not pay that target.

## 9. Read-only linkage to the concurrent block-record route

The following comparison uses only the stated results of session 2 at the immutable commit [b3219edd59dd20d99f217498b63801de0d3044fd](https://github.com/TheorySwampland/ising-model-cache/commit/b3219edd59dd20d99f217498b63801de0d3044fd). Its derivations were not independently re-audited, and no session-2 file was modified.

There is no entropy identification with [pressure-entropy-criterion.md, PE3](https://github.com/TheorySwampland/ising-model-cache/blob/b3219edd59dd20d99f217498b63801de0d3044fd/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-entropy-criterion.md). That premise concerns the law of a block sum under a plus boundary relative to its law under the infinite free state. Equation (RB21) concerns a residual-variance **source bias of an observation under one fixed base law**. Its small bound does not control the boundary-change likelihood ratio in PE3.

There is a direct response consequence of the already proved smooth-source residual estimate in [conditional-fluctuation.md, CF20 and CF23](https://github.com/TheorySwampland/ising-model-cache/blob/b3219edd59dd20d99f217498b63801de0d3044fd/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-fluctuation.md). The conditional-expectation proof of (RB11) works for any deterministic record \(T(\sigma)\) in each independent replica, whenever the common channel is a function of the **two retained records**. It need not be a retained spin subset.

Let \(\mathscr R=\sigma(T(\sigma))\), \(P=E[X\mid\mathscr R]\), and suppose
\(\|X-P\|_4\le h\). Conditional Jensen gives

\[
 EV^2
 =E\left(E[(X-P)^2\mid\mathscr R]\right)^2
 \le E(X-P)^4\le h^4.
 \tag{RB44}
\]

Consequently every such common observation satisfies

\[
 \boxed{
 \|m_Y-1-\alpha(m_{*,Y}-1)\|_2\le\frac{h^2}{C},
 \qquad
 \int_0^\infty E\|b^m-\alpha b^{m_*}\|^2dt
 \le\frac{h^4}{C^2}.}
 \tag{RB45}
\]

For the second inequality the observed signal may be any finite bounded function of the pair of records. Its Gaussian likelihood is
\(\exp(S\cdot O_t-t|S|^2/2)\); when the record product takes values other than \(\pm1\), the quadratic term must be retained. The ordinary bounded-signal innovation formula still proves the displayed martingale identity.

Session 2's actual critical estimate gives
\(h=O(a^{5/2-\Delta})\) for the dimer magnetization record and
\(h=O(a^{5/2-\Delta}m^2)\) for side-\(m\) block-sum records. Thus their previously paid smooth-source replacement also pays the even-response error at order
\(a^{5-2\Delta}m^4/C_a\), and its integrated squared first response at order
\(a^{10-4\Delta}m^8/C_a^2\), where \(C_a=E\Phi_a(f)^2\) is the actual original variance. Turning these into vanishing **normalized** bounds requires the corresponding control of \(C_a\), for example a positive variance floor. No such floor is inferred here from the residual estimate.

This linkage does not identify the block-record product with the microscopic site overlap. The latter generally is not determined by the two block-magnetization records. It therefore does not transfer a site-overlap observation theorem to a block-record experiment without an additional comparison.

It also does not close the spatial-tail premise CF26 or its equivalent projection-spectrum modulus [CL16 and CL20](https://github.com/TheorySwampland/ising-model-cache/blob/b3219edd59dd20d99f217498b63801de0d3044fd/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-locality.md). Those require uniform spatial or momentum control of the full conditional residual kernel. A small scalar smooth-source error and stability along the observation-strength axis leave that separate modulus unproved.

## Source record

The root guide, the assigned unit's entire `ENTRY.md`, its current status, and both previous finite-model manuscripts were read before this development. Phase 1 remains read-only at `TheorySwampland/ising-model@ad44e35149b82033b1705c47aabe30227b469c73`.

* [Unit 3.3.6, batch13-two-terminal-source.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-two-terminal-source.md), TP12 and TP19–TP25: exact energy insertion, common-law observation identity, and its finite-strength limitation.
* [Unit 3.3.6, gaussian-allocation-observation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), GA4–GA20: actual Gaussian channel, innovation formula, source response kernel, and physical-deficit/signal interface. The posterior-covariance obstruction in GA21–GA26 is respected.
* [Unit 3.3.8, amplitude-mechanism.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/amplitude-mechanism.md), §§1–4 and §7: native susceptibility inputs, original critical grid law, deterministic conditional covariance majorant, and exact nested original-field projection. These inputs are credited rather than independently re-audited.
* [Unit 3.3.8, conditional-covariance-batch-03.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/conditional-covariance-batch-03.md), CQ4 and §8: the prior deterministic variance ceiling and the remaining predictor/covariance-law gap.
* [Unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md, §3](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md): the already proved full signed field-envelope Loewner order, credited for the all-plus lower conditional-variance endpoint. The local positive-source argument supplies an alternate proof, not a new strengthening over this frozen result.
* Ding, Song and Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/pdf/2107.09243). The finite graph/field convention and exact covariance statement were read in the primary PDF. Only that cited theorem is imported; its induction proof is not re-proved here.

All new response estimates above are analytic consequences with the actual conditional laws displayed. No separate numerical calibration or independent review cycle was added.
