# Relative early nonlinear response on the original marked current

Date: 2026-10-28 (America/Los_Angeles). Baseline:
main@532eb5b89ce67638035da987d61f69cd41e5f202. The unit ENTRY was
reread in full. The concurrent session-3 inputs MC, RP and FP were
read in full at e04d90de706a4a82e89c797d242ee8eb73fbcca2.
These are author derivations, not independent review or a priority claim.

### Continuation — 2026-10-29 (UTC), baseline 0c4af499

[Response-weighted profile](response-weighted-profile.md) develops
a different retained-record comparison on bounded normalized
windows: it controls absolute nonlinear-response-weighted variation
between ordinary independent and actual magnetic count histories,
with the same terminal three-mark kernel. The sufficient criterion
\(M_R b_{s,R}/B_R\to0\) is paid on each fixed-threshold MD good set,
and does not itself require \(B_R\to0\). This is not a claim that
the unweighted histories become product laws after response selection.
The concurrent session-6
[ordinary scalar profile](https://github.com/TheorySwampland/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/ordinary-pin-asymptotics.md)
already settles the Poisson/iid scalar comparison on all scales.
Neither addition changes the original-current lift and
terminal-feedback interpretation proved below.

### Concurrent results — 2026-10-28 (America/Los_Angeles)

Session 3 concurrently published [marked-pin-lift.md][ML48] at
48c9ff93dc64f880e7aa12d64d5528021dff930c (blob
c783ce932a5127c2b0561ad950a8408a801c7132). Its full hypotheses and
proof were read. ML3--ML23 give the same pairwise residual identity,
direct-hit-only thinning, full marked terminal-feedback restriction
and fourth-deficit pair marginal as EM4--EM13 and EM43. ML24--ML27,
using [pin-production-measure.md][PM48], also give the full marked
relative TV comparison through the nearest-zero window. PM1--PM16
and their proofs were read for this attribution: the finite
regression-rate estimate pays the sharper relative error
\(O(TM+M^2/B)\), without spatial isolation, and proves the
\((1/2+o(1))BT^2\) pure-response upper bound whenever \(TM\to0\).
The iid Poissonization there uses a multiplicative tail denominator.
These shared lift, TV and upper-bound statements are therefore
concurrent results; EM's spatial proof is a separate, weaker-error
route. Its conditional time comparison is also a corollary of the
shared upper and lower bounds. The finite occupation and renewal
identities, retained deficit-clock estimate and smaller-root-window
current-law domination are derived explicitly below; this paragraph
makes no novelty claim relative to other unread companion results.
No discrepancy was found in the shared laws or conventions:
ML's measures omit the factor \(v\) included in EM's measures.

### Further concurrent results — 2026-10-28 (America/Los_Angeles)

At 1561a78047895d1c7b1fb505cf9f956014ef1dc8, session 3 published
[nonlinear-formation-clock.md][NF1561] and
[source-occupation-concentration.md][SO1561]; both were read in
full, including their hypotheses and proofs. NF3--NF4 strengthen
the single-pin estimate used in EM19 to
\(\ell_i(A)\le2c_i\sqrt{v_A}\), removing its logarithmic loss.
NF15--NF23 additionally give whole-time quenched log-Wasserstein
and Lévy comparisons for ordinary-pin formation times and a
Binder-scale lower trigger. Those give temporal concentration
on individual full histories; their errors
are not asserted to be \(o(B_RT_R^2)\), so they do not replace
EM's relative early-window bounds. They also do not identify
EM40's retained-current deficit clock or prove the missing upper
capture scale. SO studies a
different history: successive complete-current deletions, with
source-pair labels sampled by variance loss. Its coarse-label
decoupling, which does not retain the selected index, and spatial
concentration refer to the original two-point source law. They do
not replace EM's early single-component
occupation \(s_C\) or fourth-deficit-biased current law.
These concurrent scopes are credited without importing SO's
deletion-history statements into the pin experiment. EM's existing
estimates remain valid; its logarithmic modulus is now a weaker
available bound, not a claimed sharp obstruction.

## 1. Result and scope

The concurrent [RP/FP][RP] theorem already captures a fixed multiple
of the original Binder deficit \(B_R\) in the actual pure nonlinear
response by ordinary Poisson time one, and by \(\lceil W_R\rceil\)
ordinary iid visits. It also gives the lower bound at the longer
nearest-zero clock. Those lower bounds are adopted here.

This note gives a relative description of the response being captured.
The scalar residual-current visit identity in [FP10][FP] extends to
each observed spin pair. It therefore permits an exact nonlinear
current lift which rejects regression only at direct-hit stops and
retains the actual three-mark nonlinear kernel. In that lift, early
accepted direct hits have vanishing mass relative to the early response,
even if \(B_R\) tends to zero. Subsequent hits before the terminal
time can also be removed at a paid relative cost.

The resulting early nonlinear measure is close in probability total
variation to terminal-avoiding complement feedback on the full
retained space: original marked current, complete iid visit history,
arrival times when present, selected index, exponential threshold and
all three spin positions. This is a comparison of selected measures.
The early selection does not preserve independence of the current
and visit history.

The comparison is uniform for horizons
\[
 t_0\le T_R,\qquad b_RT_R^2\le c^2,\qquad
 0<c\le\tfrac12,\quad t_0>0,
 \tag{EM1}
\]
where \(b_R\) is the largest inverse squared Lee--Yang zero of the
original bounded source. It includes \(T_R=c/\sqrt{b_R}\), with
any smaller fixed positive lower bound \(t_0\).
On this window the pure nonlinear response has order \(B_RT_R^2\),
its selected original component has source occupation tight at scale
\(M_R\), and its conditional time distribution has quadratic upper
and lower bounds. No positive lower bound on \(B_R\), bounded-time
capture of a fixed positive fraction uniformly in \(R\), or conformal
scaling limit is proved.

## 2. Finite laws and the pairwise residual visit identity

First let \(H\) be a finite free zero-field ferromagnetic pair Ising
graph, with finite nonnegative couplings. Fix a nonnegative source
with zero weights omitted:
\[
 X=\sum_{i\in S}w_i\sigma_i,\qquad
 0<v=\mu_HX^2\le1,\qquad
 W=\sum_iw_i,\qquad
 c_i=\mu_H(X\sigma_i),\qquad M=\max_{i\in S}c_i .
 \tag{EM2}
\]
The bound \(v\le1\) is convenient for the later single-pin modulus;
the current identities below do not require it.

The original law \(\mathbb Q\) chooses an ordered pair \((x,y)\)
with probability \(w_xw_yG_{xy}/v\), then the original independent
currents with boundaries \(x\triangle y\) and \(\varnothing\).
Retain their complete marked record and the complete union component
\(C\) of \(x\); put \(D=H\setminus C\). Repeated marks are retained.
Write \(\mathbb Q^{xy}\) for the law with this pair fixed.

For a plus-pin background \(A\), let
\[
 C_{xy}(A)=\operatorname{Cov}_{\mu_{H,A}}(\sigma_x,\sigma_y),
 \quad m_i=\mu_{H,A}\sigma_i,\quad r_i=1+m_i,\quad
 D_{xyi}=-\kappa_{3,\mu_{H,A}}(\sigma_x,\sigma_y,\sigma_i).
\]
As in [CS3--CS6][CS], define
\[
 Z_C(A)=\mathbf1_{\{A\cap C=\varnothing\}}
       \left(\frac{a_D(A)}{a_H(A)}\right)^2,\qquad
 \Lambda_A^{xy}(d\mathcal n)=G_{xy}Z_C(A)\mathbb Q^{xy}(d\mathcal n).
 \tag{EM3}
\]
Thus \(\Lambda_A^{xy}(1)=C_{xy}(A)\). The notation \(\mathcal n\)
retains the entire original current record, not only \(C\).
Pairs with \(G_{xy}=0\) carry no original source-pair mass.

On the support of \(\Lambda_A^{xy}\), set
\[
 Y_i(\mathcal n)=\mathbf1_{\{i\in D\}}\mu_{D,A}\sigma_i .
\]
The original couplings and common nonnegative pin fields give
\(0\le Y_i\le m_i\), including \(Y_i=0\) on \(i\in C\).
The following pairwise identities refine the scalar FP identity:
\[
 \boxed{\begin{aligned}
 D_{xyi}
   &=2\int(m_i-Y_i)\,d\Lambda_A^{xy},\\
 \Lambda_A^{xy}(i\in C)
   &=C_{xi}(A)C_{yi}(A)
       +\int(m_i-Y_i)^2\,d\Lambda_A^{xy}.
 \end{aligned}}
 \tag{EM4}
\]
In particular the second term is nonnegative for every observed
pair; this is not only a statement after contraction with \(X\).

### Proof

Add a soft field \(h\sigma_i\) to the actual conditional law and put
\(z=\tanh h\). Exact binary tilting gives
\[
 C_{xy}(A;h)
 =C_{xy}(A)-\frac{D_{xyi}z}{1+m_i z}
       -\frac{C_{xi}(A)C_{yi}(A)z^2}{(1+m_i z)^2}.
 \tag{EM5}
\]
The pairwise finite-field component identity, with the same original
currents, gives instead
\[
 C_{xy}(A;h)=
 \frac{C_{xy}(A)+2z\int Y_i\,d\Lambda_A^{xy}
       +z^2\{\int Y_i^2\,d\Lambda_A^{xy}
                         -\Lambda_A^{xy}(i\in C)\}}
      {(1+m_i z)^2}.
 \tag{EM6}
\]
For a removed \(i\), there is no exterior field factor; division by
\(\cosh^2h\) produces \(1-z^2\), exactly as in FP8. Comparing the
two coefficients proves EM4. This is the same proof as FP8--FP10
before contracting the two observed source slots. It permits
\(x=y\), \(i=x\), \(i=y\), and already pinned sites. It does not use
a positive-field fourth-cumulant sign.

Contracting EM4 with \(w_xw_y\) defines
\[
 \Lambda_A=vZ_C(A)\mathbb Q,\qquad
 d_i=\operatorname{Cov}_{\mu_{H,A}}(X,\sigma_i),\qquad
 k_i=-\kappa_{3,\mu_{H,A}}(X,X,\sigma_i),
\]
and yields
\[
 \Lambda_A(i\in C)=d_i^2+\mathcal V_i(A),\qquad
 0\le\mathcal V_i(A)
   :=\int(m_i-Y_i)^2\,d\Lambda_A
   \le\frac{m_i k_i}{2}.
 \tag{EM7}
\]
The final bound follows pointwise from
\((m_i-Y_i)^2\le m_i(m_i-Y_i)\). The equality in EM7 is FP10;
the pairwise version and the displayed upper estimate are the
uses needed below.

## 3. An exact marked thinning which rejects only direct hits

Use the original product experiment of CS:
\[
 P_*=\mathbb Q\otimes(w/W)^{\otimes\mathbb N}
                  \otimes\operatorname{Exp}(1),
 \qquad A_n=\{I_1,\ldots,I_n\},
 \qquad
 J=\inf\{n:Z_C(A_n)\le e^{-E}\}.
 \tag{EM8}
\]
Let \(\tau_C=\inf\{n:I_n\in C\}\), so \(J\le\tau_C\).
Independently append the rate-\(W\) arrival times \(S_n\) when a
Poisson-time version is desired. All laws are finite-graph laws.

At a selected stop with background \(A=A_{J-1}\), observed pair
\((x,y)\), and arriving site \(i=I_J\), retain every non-hit stop.
At a direct hit retain the stop with probability
\[
 1-\frac{C_{xi}(A)C_{yi}(A)}
           {r_i^2\Lambda_A^{xy}(i\in C)} .
 \tag{EM9}
\]
Use ratio zero when its denominator is zero. EM4 makes the rejection
ratio lie in \([0,1]\), with zero numerator in the zero-denominator
case. The acceptance is causal and needs no resampling of the
original current. It can be implemented with one independent
uniform coin or as a finite-measure density.

Call the resulting measure, with the original variance factor
included, \(\mathsf I^\sharp\le vP_*\). Its projection to the full
iid history, selected index and three positions is exactly the
ordinary compensated nonlinear response:
\[
 d\mathsf I^\sharp(d\omega,n,x,y)
 =dQ_{\rm iid}(\omega)\,w_xw_y
       \frac{D_{xy,I_n}(A_{n-1})}{1+m_{I_n}(A_{n-1})}.
 \tag{EM10}
\]
Indeed the rejected mass for fixed \(A,x,y,i\), after averaging the
direct-hit current, is precisely
\(C_{xi}C_{yi}/r_i^2\). Subtract this from the exact total covariance
drop. The remaining kernel is EM10 by binary conditioning.

This lift has the same projected nonlinear response as CS11.
Its conditional distribution of the retained current differs from
the earlier thinning which applied the same nonlinear fraction to
every kind of stop. No identification of those two current
disintegrations is claimed.

For a deterministic count \(N\), or a physical time \(T\), use
\(\mathcal T\) for the corresponding cutoff, and define three
finite measures on the same full retained space:
\[
 \begin{aligned}
 \mathsf I^\sharp_{\mathcal T}
   &=\mathsf I^\sharp|_{\{J\le N\}}
        \quad\hbox{or}\quad
        \mathsf I^\sharp|_{\{S_J\le T\}},\\
 \mathsf B_{\mathcal T}
   &=vP_*|_{\{\text{stop by }\mathcal T,\ J<\tau_C\}},\\
 \mathsf F_{\mathcal T}
   &=vP_*|_{\{\text{stop by }\mathcal T,\
                    \text{no component hit by }\mathcal T\}}.
 \end{aligned}
 \tag{EM11}
\]
There are exact inclusions
\[
 0\le\mathsf F_{\mathcal T}\le\mathsf B_{\mathcal T}
                      \le\mathsf I^\sharp_{\mathcal T}\le vP_*.
 \tag{EM12}
\]
Write \(I_{\mathcal T}=\mathsf I^\sharp_{\mathcal T}(1)\).
These masses are exactly \(\mathscr I_H(N)\) and
\(\mathscr I_H^0(T)\) of FP16. The current marginal of
\(\mathsf F_{\mathcal T}\) has density
\[
 v\,E_{\rm pins}\!
 \left[\mathbf1_{\{A_{\mathcal T}\cap C=\varnothing\}}
                    (1-R_C(A_{\mathcal T})^2)\right]
 \tag{EM13}
\]
relative to \(\mathbb Q\). Thus its mass is the genuine terminal
feedback \(v\mathcal F\) in RP, with the selected index and marks
now retained through EM8--EM11.

## 4. Source occupation under an arbitrary covariance loss

The residual identity also gives a finite nonlinear extension of
the loss-weighted source budget in [MC][MC].
Put \(s_C=\sum_{i\in C}w_i\). For any deterministic nonnegative
field vector, possibly including hard plus pins, let \(Z_{\mathbf h}\)
be its original current survival weight and let \(v_{\mathbf h}\)
and \(d_i^{\mathbf h}\) be the corresponding variance and source-spin
covariances. The same single-site proof works with that background.
Using the original visit law \(v\mathbb Q(i\in C)=c_i^2\), it gives
\[
 \begin{aligned}
 vE_{\mathbb Q}[s_C(1-Z_{\mathbf h})]
  =\sum_iw_i\{c_i^2-(d_i^{\mathbf h})^2
                            -\mathcal V_i(\mathbf h)\}
  \le 2M(v-v_{\mathbf h}).
 \end{aligned}
 \tag{EM14}
\]
Here \(0\le d_i^{\mathbf h}\le c_i\), and
\(\sum_iw_i d_i^{\mathbf h}=v_{\mathbf h}\).
Equivalently, whenever the loss is nonzero, the original current
selected by that covariance loss satisfies
\[
 E_{\mathbb Q_{\,1-Z_{\mathbf h}}}s_C\le2M .
 \tag{EM15}
\]
There is no small-field or small-Binder restriction in this statement.
The argument uses nonnegative fields and the original free graph;
it does not compare arbitrary positive-field covariances across
different graphs.

The exact nonnegative remainder behind EM14 is
\[
 \begin{split}
 vE[s_C(1-Z_{\mathbf h})]
 &+\sum_iw_i(c_i-d_i^{\mathbf h})^2
   +\sum_iw_i\mathcal V_i(\mathbf h)\\
 &=2\sum_iw_ic_i(c_i-d_i^{\mathbf h}).
 \end{split}
 \tag{EM16}
\]
This concerns the finite-field covariance-loss selection.
MC3--MC4 concern the zero-field deletion-loss selection; they are
credited separately and are still used through RP.

## 5. Finite early direct-hit and isolation estimates

The algebraic estimates EM17--EM18 hold on general finite pair
graphs. For the spatial estimate and its ensuing finite bounds,
\(H\) is an original finite free outer subgraph of the critical
nearest-neighbor cubic model, containing the stated neighborhoods.

Let \(\zeta_i=k_i/(1+m_i)\). The accepted direct-hit mass at a
background \(A\), after source contraction, is
\[
 \begin{split}
 \Lambda_A(i\in C)-\frac{d_i^2}{(1+m_i)^2}
 &=\left(1-\frac1{(1+m_i)^2}\right)d_i^2+\mathcal V_i(A)\\
 &\le2m_ic_i^2+\frac{m_i k_i}{2}.
 \end{split}
 \tag{EM17}
\]
This is the contribution
\(\mathsf I^\sharp_{\mathcal T}-\mathsf B_{\mathcal T}\).
It is a positive identity, not the subtraction of two approximate
response formulas.

Under ordinary rate-\(w_i\) Poisson visits,
\[
 E_{\nu_t}m_i^A\le t c_i .
 \tag{EM18}
\]
For \(j\) ordinary iid visits the corresponding bound is
\(E m_i^{A_j}\le j c_i/W\).
To prove either inequality, add pins one at a time. Their mean
increments are \(C_{i\ell}(A)/(1+m_\ell^A)\le G_{i\ell}\).
Consequently \(m_i^A\le\sum_{\ell\in A}G_{i\ell}\), and ordinary
occupancy or a union bound proves EM18.

Retain the already proved [RI13--RI18][RI] single-pin modulus.
For \(v\le1\) it gives
\[
 \zeta_i(A)\le\omega_i,\qquad
 \omega_i=\min\{1,10c_i\sqrt{\log(e/c_i)}\},\qquad
 \Omega=\sum_iw_i\omega_i .
 \tag{EM19}
\]
In the variance-one critical source, \(\Omega\le10\sqrt{\log(eW)}\).
For finite \(v\), the bound
\(\Omega\le10v\sqrt{\log(eW/v)}\) follows by the same weighted
Cauchy--Schwarz and Jensen calculation.

Let \(\gamma_r=\mu_{B_r,+}\sigma_0\), and say the arriving site
\(i\) is bad when the previous pin set meets \(B_r(i)\).
On the complement, actual DLR domination gives \(m_i^A\le\gamma_r\).
The unnormalized bad nonlinear mass obeys
\[
 \operatorname{Bad}_{\mathcal T}(r)\le
 \frac{\tau_{\mathcal T}^2}{2}
       \|w\|_\infty |B_r|\,\Omega,\qquad
 \tau_{\mathcal T}=
 \begin{cases}T,&\mathcal T=T,\\N/W,&\mathcal T=N.\end{cases}
 \tag{EM20}
\]
For Poisson time this is RI18. For iid counts, sum
\(P(A_j\cap B_r(i)\ne\varnothing)
 \le j\|w\|_\infty|B_r|/W\)
over \(j<N\); the sharper count factor is \(N(N-1)/W^2\).

Integrating EM17, using EM18 and \(k_i/2\le\zeta_i\), now yields
the finite bound
\[
 \boxed{
 \|\mathsf I^\sharp_{\mathcal T}-\mathsf B_{\mathcal T}\|_1
 \le vM^2\tau_{\mathcal T}^2
          +\gamma_r I_{\mathcal T}
          +\operatorname{Bad}_{\mathcal T}(r).}
 \tag{EM21}
\]
The first term uses \(\sum_iw_ic_i^3\le M^2v\).
The other two terms are response-weighted local magnetization,
not a uniform bound on the entire pin history.

## 6. An exact renewal identity removes later hits

Fix the original current, including its pair. Let
\[
 f_N(C)=P_*(J\le N,\tau_C>N\mid C),\qquad
 b_N(C)=P_*(J\le N,J<\tau_C\mid C).
\]
Future iid visits are independent of the stopped past, with
one-visit hit probability \(s_C/W\). Therefore
\[
 f_N(C)=\sum_{n=1}^N
   P_*(J=n<\tau_C\mid C)(1-s_C/W)^{N-n},
\]
and telescoping gives
\[
 \boxed{b_N(C)=f_N(C)+\frac{s_C}{W}\sum_{j=0}^{N-1}f_j(C).}
 \tag{EM22}
\]
The Poisson analogue follows from the same independent future and
the rate-\(s_C\) hit clock:
\[
 \boxed{b_T(C)=f_T(C)+s_C\int_0^T f_t(C)\,dt.}
 \tag{EM23}
\]
These equalities are after conditioning on the original current,
not on a current resampled at the stop.

Let \(D_{\mathcal T}\) denote the total variance loss by the cutoff.
The sequential regression budget satisfies
\[
 D_{\mathcal T}=I_{\mathcal T}+A_{\mathcal T},\qquad
 0\le A_{\mathcal T}\le Mv\,\tau_{\mathcal T}.
 \tag{EM24}
\]
Apply EM14 to each terminal pin set, and average. Since terminal
feedback is contained in total covariance loss,
\[
 vE_{\mathbb Q}[s_C f_{\mathcal T}(C)]
          \le2M D_{\mathcal T}.
 \tag{EM25}
\]
Using monotonicity of the cumulative nonlinear mass, EM22--EM25 give
\[
 \boxed{
 \|\mathsf B_{\mathcal T}-\mathsf F_{\mathcal T}\|_1
 \le2M\tau_{\mathcal T} I_{\mathcal T}
                       +vM^2\tau_{\mathcal T}^2.}
 \tag{EM26}
\]
For example the Poisson proof integrates
\(2M[I_T+tMv]\) from \(0\) to \(T\). The count proof sums the same
bound at \(j/W\); it gives a no larger constant.

Combining the two positive errors proves the main finite estimate:
\[
 \boxed{\begin{aligned}
 0&\le\mathsf I^\sharp_{\mathcal T}-\mathsf F_{\mathcal T},\\
 \|\mathsf I^\sharp_{\mathcal T}-\mathsf F_{\mathcal T}\|_1
 &\le(\gamma_r+2M\tau_{\mathcal T})I_{\mathcal T}
       +2vM^2\tau_{\mathcal T}^2
       +\operatorname{Bad}_{\mathcal T}(r).
 \end{aligned}}
 \tag{EM27}
\]
This is on the full retained space of EM11. When \(I_{\mathcal T}>0\)
and the displayed relative error is below one, terminal feedback has
positive mass and normalizing gives
\[
 d_{\rm TV}\!\left(
 \frac{\mathsf I^\sharp_{\mathcal T}}{I_{\mathcal T}},
 \frac{\mathsf F_{\mathcal T}}{\mathsf F_{\mathcal T}(1)}
 \right)
 \le
 \frac{\|\mathsf I^\sharp_{\mathcal T}-\mathsf F_{\mathcal T}\|_1}
      {I_{\mathcal T}}.
 \tag{EM28}
\]
Probability TV is half the finite-measure \(L^1\) norm. The
submeasure relation gives the stated rejection-coupling bound.

## 7. The paid original-model nearest-zero window

Use the prescribed compact nonnegative smooth critical source,
normalized by its original infinite free variance:
\[
 \mu X_R^2=1,\quad B_R=-\kappa_4(X_R),\quad
 \eta_R=m_c(W_R\|w_R\|_\infty).
 \]
The adopted source and pressure estimates are
\[
 M_RW_R\le A_f,\qquad
 B_RW_R^2\eta_R^2\ge3/8,\qquad \eta_R\to0,\qquad
 W_R^2\|w_R\|_\infty
      \sqrt{\log(eW_R)}\le C_fR^{-1/2}\sqrt{\log(R+2)}.
 \tag{EM29}
\]
The last inequality uses the actual \(\chi_R\ge cR^{4/3}\) input in
RI, not an assumed critical exponent. In particular
\[
 \frac{M_R^2}{B_R}\to0,\qquad
 \frac{\|w_R\|_\infty |B_{r_R}|
                 \sqrt{\log(eW_R)}}{B_R}\to0
 \quad\text{for }r_R=\lfloor R^\alpha\rfloor,\quad0<\alpha<1/6.
 \tag{EM30}
\]
Indeed the second ratio is at most
\(C_f\eta_R^2R^{3\alpha-1/2}\sqrt{\log(R+2)}\).
Also \(\gamma_{r_R}\to0\) by critical continuity.

The zero product gives \(B_R\le6b_R\).
For the horizons EM1,
\[
 T_RM_R\le\sqrt6\,c\,M_R/\sqrt{B_R}\longrightarrow0.
 \tag{EM31}
\]
RP19, RP23 and FP17, with the ordinary iid comparison clock
\(T_R/2\), give uniformly on EM1
\[
 \begin{aligned}
 \liminf_R
 \frac{\mathscr I_R^0(T_R)}{B_RT_R^2}
 &\ge \frac{1-c^2}{16},\\
 \liminf_R
 \frac{\mathscr I_R(\lceil W_RT_R\rceil)}{B_RT_R^2}
 &\ge \frac{1-c^2/4}{64}.
 \end{aligned}
 \tag{EM32}
\]
The stated constants are the already proved RP31/FP consequences.
For a smaller \(T_R\) satisfying EM1 the same proof uses
\(b_RT_R^2\le c^2\). The iid Poisson tail divided by \(B_RT_R^2\)
vanishes: it is bounded by a constant times
\[
 \frac{W_R^2\eta_R^2}{T_R^2}e^{-aW_RT_R}\to0 .
 \tag{EM33}
\]
Thus neither the denominator nor the count tail is an additional
assumption here.

Apply EM27 with \(r=r_R\). For either cutoff, its relative error is
bounded by
\[
 \boxed{
 \varepsilon_R\le\gamma_{r_R}
  +C_{c,t_0,f}\left[
      T_RM_R+\frac{M_R^2}{B_R}
       +\frac{\|w_R\|_\infty |B_{r_R}|
                        \sqrt{\log(eW_R)}}{B_R}\right]\to0.}
 \tag{EM34}
\]
The \(T_R^2\) factors cancel against the actual captured mass in
EM32. There is no entropy-window assumption
\(T_R^3M_R+T_R^2\mathfrak b_R\to0\).

Consequently the normalized early nonlinear lift and terminal
feedback in EM28 have TV distance tending to zero, including at
\(T_R=c/\sqrt{b_R}\). All original current and record labels remain
available. This does not identify their selected record marginal
with ordinary unweighted records, or with the actual magnetic
record law \(\pi_t\).

The conclusion also holds for every fixed \(T>0\), including time
one and exactly \(\lceil W_R\rceil\) visits, whether or not that
particular fixed horizon satisfies EM1. Apply EM32 first at
\(\min\{T,1/2\}\), then use monotonicity of the cumulative nonlinear
mass. This pays \(I_T\ge c_TB_R\); all finite-horizon errors in
EM27 divided by that mass still tend to zero.

### A matching upper bound and a conditional time comparison

RP20 gives the actual terminal Poisson feedback upper bound
\(v\mathcal F_{\rm P}(T)\le KT^2/2\). EM27--EM34 therefore give
\[
 \boxed{\limsup_R
       \frac{\mathscr I_R^0(T_R)}{B_RT_R^2}\le\frac12.}
 \tag{EM35}
\]
The same upper bound holds for
\(\mathscr I_R(\lceil W_RT_R\rceil)\).
To see this, append independent arrival times to the same iid
history and compare the count prefix with Poisson time
\((1+\delta_R)T_R\), where \(\delta_R=W_R^{-1/4}\).
Its missing-count probability is at most
\(e^{-a\delta_R^2W_RT_R}\), negligible relative to \(B_RT_R^2\)
by EM29 and \(T_R\ge t_0\). Cumulative nonlinear mass is
nondecreasing and at most one on every history. EM35 at the
slightly longer time follows from EM27 and the already paid lower
bound at \(T_R\); no new nearest-zero premise is needed.

Thus the actual independent pure nonlinear cumulative response is
comparable to \(B_RT_R^2\) throughout EM1. In particular, if
\(T_R\to\infty\) and \(a\in(0,1)\) is fixed, the response selected
by the terminal cutoff obeys
\[
 c_{c}\,a^2
 \ \le\ \liminf_R
 P_{\widehat{\mathsf I^\sharp}_{T_R}}
                  (S_J\le aT_R)
 \ \le\ \limsup_R
 P_{\widehat{\mathsf I^\sharp}_{T_R}}
                  (S_J\le aT_R)
 \ \le\ C_{c}\,a^2.
 \tag{EM36}
\]
The count analogue uses \(J\le\lfloor aW_RT_R\rfloor\).
For Poisson time one can take
\(c_c=(1-c^2)/8\) and \(C_c=8/(1-c^2)\);
the count constants \((1-c^2/4)/32\) and
\(32/(1-c^2/4)\) suffice. The inequalities are understood with
probabilities at most one. These are conditional scale comparisons,
not convergence to an exactly quadratic distribution.

## 8. Source occupation and the retained deficit clock

For the Poisson terminal feedback, RP12 gives the pointwise
upper bound by the original soft covariance-loss density:
\[
 f_T(C)\le1-e^{-2\Delta_C(T)},\qquad
 \Delta_C(T)=F_H(T)-F_D(T).
 \]
Apply EM14 to the field \(Tw\) and then the zero-product loss bound:
\[
 vE_{\mathbb Q}[s_C f_T(C)]
 \le2M\{v-F_H''(T)\}\le MKT^2 .
 \tag{EM37}
\]
This is an exact finite bound, with no normalization by a possibly
small response mass. EM32 and EM34 now imply
\[
 \boxed{\limsup_R
 P_{\widehat{\mathsf I^\sharp}_{T_R}}(s_C>L M_R)
       \le C_c/L,\qquad L>0.}
 \tag{EM38}
\]
The same statement holds at \(\lceil W_RT_R\rceil\) iid visits.
For that assertion, dominate the prefix by Poisson time \(2T_R\)
with exponentially small missing-count probability. EM27 at
\(2T_R\) still has relative error tending to zero: its denominator
is at least the paid mass at \(T_R\), while its two quadratic errors
increase by only a factor four. Use EM37 at \(2T_R\).

This proves tightness of \(s_C/M_R\) under the early selected
current law. It is not an assertion of a uniform first-moment
bound for that nonlinear law: the comparison from terminal feedback
to the larger nonlinear measure is in TV. For terminal Poisson
feedback itself, EM37 does give its conditional first-moment bound.
Small weighted source occupation does not imply a small spatial
diameter for the complete current component.

For example, choose a sufficiently small fixed \(a>0\) and a
sufficiently large fixed \(L\). EM36, EM38 and the positive
comparison EM27 leave a fixed positive fraction of the early
nonlinear mass at times in \([aT_R,T_R]\), on original components
with \(s_C\le LM_R\), and with no direct component hit through the
terminal time. Its unnormalized mass has order \(B_RT_R^2\).
This is a positive event in the actual marked nonlinear lift;
the factor \(B_R\) has not been removed.

There is also a relative version of the true complement clock in
[CS17--CS24][CS]. Before the first direct hit put
\[
 d_j=m_{I_j}^{H}(A_{j-1})-m_{I_j}^{D}(A_{j-1}),\quad
 g_j=2\log\frac{1+m_{I_j}^{H}(A_{j-1})}
                     {1+m_{I_j}^{D}(A_{j-1})},
 \quad h_j=1-e^{-g_j},
 \]
and define \(\mathcal L_J=2\sum_{j\le J,\ j<\tau_C}d_j\) and
\(\mathcal H_J=\sum_{j\le J,\ j<\tau_C}g_j\).
For \(0\le b\le a\le1\), the elementary CS estimates give
\[
 0\le2(a-b)-2\log\frac{1+a}{1+b}
       \le4a\left[1-\left(\frac{1+b}{1+a}\right)^2\right].
 \tag{EM39}
\]
Survival weighting, not a uniform prehistory estimate, pays the sum
of this error up to the terminal cutoff by
\(4(\gamma_r I_{\mathcal T}+\operatorname{Bad}_{\mathcal T})\).
The overshoot at a non-hit stop costs at most another
\(2(\gamma_r I_{\mathcal T}+\operatorname{Bad}_{\mathcal T})\).
At an accepted direct hit, exponential memorylessness makes the
expected residual \(E-\mathcal H_J\) equal to that accepted
direct-hit mass; the acceptance EM9 is independent of the residual
exponential coordinate. Therefore
\[
 \begin{split}
 \int|\mathcal L_J-E|\,d\mathsf I^\sharp_{\mathcal T}
 \le6(\gamma_r I_{\mathcal T}+\operatorname{Bad}_{\mathcal T})
       +\|\mathsf I^\sharp_{\mathcal T}-\mathsf B_{\mathcal T}\|_1 .
 \end{split}
 \tag{EM40}
\]
Dividing by \(I_{\mathcal T}\) proves an \(L^1\) error tending to
zero uniformly on EM1. The retained threshold \(E\) is biased by
the early selection. EM40 does not claim a fresh independent
standard exponential under the normalized early law.

## 9. A relative original-current law in the smaller root window

Suppose in addition that \(b_RT_R^2\to0\), still with \(T_R\ge t_0\).
Define the original deletion-loss law
\[
 \delta_C=v-\mu_DX_D^2,\qquad
 \bar\delta=K/(2v),\qquad
 \mathbb Q_\delta=\delta_C\mathbb Q/\bar\delta .
 \tag{EM41}
\]
RP15 and RP17 respectively control the upper and lower density
errors of terminal Poisson feedback relative to
\(T_R^2\delta_C\) and \(T_R^2\delta_C/8\).
Their relative errors tend to zero here:
\(q(b_RT_R^2)\to0\), \(T_RM_R\to0\), and \(M_R^2/B_R\to0\).
EM34 transfers those bounds to the exact marked nonlinear lift.

Consequently, uniformly over every original-current event
\(\mathcal E_R\), including arbitrary current and observed-pair labels,
\[
 \boxed{
 \frac18\,\mathbb Q_\delta(\mathcal E_R)-o(1)
 \le
 P_{\widehat{\mathsf I^\sharp}_{T_R}}(\mathcal E_R)
 \le
 8\,\mathbb Q_\delta(\mathcal E_R)+o(1).}
 \tag{EM42}
\]
The errors are uniform in the event. This is mutual bounded
domination up to vanishing measure errors, not TV convergence of
the two probability laws. In particular it transfers events whose
probability vanishes in either law to the other law.

The same statement holds for the iid prefix. For the lower bound,
the RP count proof may use retained-domain Poisson time
\((1-\delta_R)T_R\) instead of \(T_R/2\); its tail is paid using
\(\delta_R=W_R^{-1/4}\). The coefficient tends to \(T_R^2/8\).
For the upper bound, use the common-history monotone nonlinear
prefix comparison at \((1+\delta_R)T_R\). These two count
comparisons retain any original-current label. They do not compare
the full selected record law to a product record law.

For clarity, the observed-pair marginal of \(\mathbb Q_\delta\)
is the original fourth-deficit pair law
\[
 \rho_4(x,y)
 =\frac{w_xw_y[-\kappa_{4,H}(X,X,\sigma_x,\sigma_y)]}{K}.
 \tag{EM43}
\]
This follows by taking the \(t^2\) coefficient in the fixed-pair
soft-field current identity:
\(G_{xy}E_{\mathbb Q^{xy}}\delta_C
 =-\kappa_4(X,X,\sigma_x,\sigma_y)/2\).
Thus EM42 retains an actual marked interpretation of the early
response. It does not replace \(\rho_4\) by the original two-point
pair law or prove a macroscopic geometry estimate for \(\rho_4\).

## 10. Exhaustion, provenance and limits

For each prescribed lattice scale \(R\), keep the infinite-free-state
source coefficients fixed and first exhaust finite free outer graphs
\(H\). Then \(v_H\to1\), \(K_H\to B_R\), and all finite pin
conditional moments converge. Source rows are bounded by the original
ones. For the growing-radius DLR estimate, the outer graph is taken
large enough to contain the source and its radius-\(r_R\) neighborhoods.
At fixed \(R\), \(T_R\), \(r_R\), and the count prefix are fixed
throughout this exhaustion.

The nearest-zero convergence used in RP31 keeps \(T_R\) fixed during
outer exhaustion; it is not a simultaneous field/volume limit.
Deterministic count spin marginals converge directly. Poisson
marginals are handled by restricting counts and then using their
common finite-source tail and the pathwise response bound \(v_H\).

The statements retaining complete current components, including
EM28, EM38 and EM42, may be read as
\(\lim_{R\to\infty}\limsup_{H\uparrow\mathbb Z^3}\) bounds on the
displayed finite experiments. No almost-sure finite complete
infinite-volume component, or unique limiting current coupling,
is assumed. EM43 uses only finite spin moments and the ordered
exhaustion.

The adopted inputs and additions are:

* [CS][CS], at the baseline 532eb5b8: the original survival law,
  complete-history/current/threshold experiment, binary covariance
  drop, and elementary logarithmic clock estimates. The stopping
  construction is not new here.
* [FP][FP], fully read at e04d90de: the finite nonuniform-field
  component formula, scalar residual visit identity and first-hit
  regression payment, and the actual nonlinear lower bridge.
  EM4 keeps the observed pair in that coefficient calculation;
  EM9 therefore pays its exact pairwise regression.
* [MC][MC], fully read at the same commit: the two-field mixed
  deletion-loss budget and its relative source-avoidance payment.
  They are used in the adopted RP lower bound. EM14--EM16 are
  finite-field/hard-pin loss-selection consequences of the residual
  visit identity, with their proof given here.
* [RP][RP], fully read at the same commit: the deterministic
  monotone-record sandwich, relative labelled lower bound, actual
  feedback upper bound, paid iid tail, and nearest-zero horizons.
  RP15 imports the relative soft-response estimate of its cited RR
  source; no relative hard-pin L1 conclusion is imported from RR.
* [RI][RI]: the DSS single-pin modulus, source-weighted logarithmic
  bound, actual DLR isolation and original susceptibility input.
  EM30 divides its finite-horizon bad mass by the now-paid Binder
  response. It does not divide RI's whole-time tail bound by \(B_R\).

The new combined statements are the pair-retaining direct-hit lift,
the finite source-occupation and renewal bounds, and the full
relative comparison EM27--EM34. Their consequences are the matching
pure nonlinear upper bound, conditional time comparison, early
source-occupation tightness, retained deficit-clock approximation,
and EM42's original-current domination statement.

The prescribed Binder deficit can still vanish. Neither the
nearest-zero parameter nor the positive-field or pin construction
has been replaced by a free parameter. In particular the proof
does not pay \(b_R\asymp B_R\), a fixed positive Binder floor, a
physical boundary capture bound, or the fixed-power/full-sequence
requirements of the original conformal-limit problem.

[CS]: current-survival-clock.md
[RI]: response-site-isolation.md
[MC]: https://github.com/TheorySwampland/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/mixed-current-budget.md
[RP]: https://github.com/TheorySwampland/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-pin-transport.md
[FP]: https://github.com/TheorySwampland/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-forcing-persistence.md
[ML48]: https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/marked-pin-lift.md
[PM48]: https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-production-measure.md
[NF1561]: https://github.com/TheorySwampland/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/nonlinear-formation-clock.md
[SO1561]: https://github.com/TheorySwampland/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/source-occupation-concentration.md
