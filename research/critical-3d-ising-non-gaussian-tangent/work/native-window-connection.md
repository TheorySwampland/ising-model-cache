# A fixed-window test before native-current collision

Exploration, 2026-11-23. Starting current-unit commit: 0816c837d652ac8a32ef486bdaae58cc1b30a7a8. JT5 thermal compensation is paused. This is the requested single round, followed by a stopping point.

**The smallest unpaid statement in this test is a uniform positive original-law joining probability after the two native odd source supports enter the fixed window below.**

The new tool actually used is spatial reflection: it makes two independently sampled native plane-intersection locations identically distributed without identifying their endpoints. Together with the inherited, unconditioned native containment theorem, it pays macroscopic double entry at probability at least \(9/16\). A second calculation pays genuine odd intersection, rather than proximity, but only at order \(R^{-2}\). The original normalized Wick weight stays bounded below. Thus this test does not deliver a constant deficit. Its numerical lower bound is weaker than [the existing SQ bounds](ope-current.md#combined-lower-bound-without-a-bounded-height-hypothesis); the progress here is an original-law two-step calculation and a located failure, not an improved Binder estimate.

## What the defect result permits

The requested [canonical defect note](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-defect/work/residue-parity-response.md) and its [companion proof](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-defect/msg/residue-parity-response.md) were read first. At the retrieved upstream head 36e3c9e22d37d20ee714ba5ce6797b92056a3e5d, RP8 and RP14 explicitly give
\[
 P_{\mathrm{aux},R}(E_4)=\frac{D_R}{2\mathcal M_{4,R}},
 \qquad
 \nu_R\bigl(z\in K,\operatorname{dist}_\infty(z,\mathcal B_K)\ge h\bigr)
 \le C\frac{2\mathcal M_{4,R}}{D_R}(5t_c^2)^h.
 \tag{WC1}
\]
Here \(\nu_R\) is collision-conditioned, \(\mathcal B_K\) is the set of vertices incident to total-current odd edges in \(K\), and \(t_c=\tanh\beta_c\). The point estimate is uniform in \(z\); it controls spatial distance, not even-path arclength. The resulting \(O(\log R)\) distance-to-odd-graph estimate concerns that conditioned component, and may use a chain of attached vacuum odd components. It is neither a lower bound on pre-collision approach nor a direct connection between the two source-bearing odd components.

The auxiliary proof conditions on the parity of the **total** current in an \((abcd,\varnothing)\) ensemble. Its conditional FK support law is not substituted for the original two-pair law below. In particular the union of the two individual odd graphs is different from their symmetric difference. No division by \(D_R\), and no use of collision-conditioned geometry, enters the following estimates.

## The unchanged physical source measure

Fix once and for all a smooth nonnegative outer envelope \(\varphi\) that is strictly positive on a box containing the four balls specified below. Select lower profiles inside that fixed positive region; the envelope and its variance normalization are then kept unchanged. Let
\[
 \vartheta(x_1,x_2,x_3)=(-x_1,x_2,x_3),\qquad
 0<\eta<\rho/20,\quad 0<\rho<1/10.
\]
Take nonzero smooth \(f_1,f_3\ge0\), bounded above by the outer envelope, supported in balls of radius \(\eta\) about
\[
 A=(-\rho/2,0,-1/2),\qquad C=(\rho/2,0,1/2).
\]
Set \(f_2=f_1\circ\vartheta\), \(f_4=f_3\circ\vartheta\). Choose the amplitudes of \(f_1,f_3\) small enough that all four profiles are bounded above by the already fixed envelope. All these choices precede the scale limit.

All four supports are disjoint. The two near distances lie in \([(\rho-2\eta)R,(\rho+2\eta)R]\), while the crossed distances are comparable to \(R\). Thus the near/far ratio is fixed and positive. If four arbitrary disjoint profiles had instead been prescribed in advance, reflection compatibility would be an additional restriction: this argument does not silently replace such profiles. Here it selects one fixed sector of the original positive-envelope Binder measure and retains its original weight.

Write \(f_{i,R}(x)=f_i(x/R)\), and set
\[
\begin{split}
 C_{13,R}&=\sum_{a,c}f_{1,R}(a)f_{3,R}(c)G_c(a,c),\\
 \pi_{13,R}(a,c)&=\frac{f_{1,R}(a)f_{3,R}(c)G_c(a,c)}{C_{13,R}}.
\end{split}
\tag{WC2}
\]
Define \(C_{24,R},\pi_{24,R}\) in the same way. Reflection gives \(C_{24,R}=C_{13,R}\) and \(\pi_{24,R}=\vartheta_*\pi_{13,R}\).

Sample the two endpoint pairs independently with these priors, and then sample the two original independent critical currents with source sets \(ac\) and \(bd\). Let their complete native odd source components be \(S_1,S_2\). The full probability measure is
\[
 d\mathbf P_R=
 \frac{f_{1,R}(a)f_{2,R}(b)f_{3,R}(c)f_{4,R}(d)
       G_c(a,c)G_c(b,d)}
      {C_{13,R}C_{24,R}}\,
 dQ_c^{ac}(n_1)dQ_c^{bd}(n_2).
 \tag{WC3}
\]
There is **no constraint \(b=\vartheta a,\ d=\vartheta c\)** on the sampled marks. The four sources have their full smooth, positive-dimensional weight. No source weight is chosen from a sampled current, and the current law is never screened for collision.

## Paying localization before collision

Use the inherited unbounded SQ sequence, with physical scales \(R\) and axial record heights \(h_R\). The relevant input is [SQ9–SQ15](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md), already used in [the fixed-ratio path estimate](ope-current.md#a-fixed-ratio-path-payoff-on-actual-sq-scales). With \(n_R\asymp16R\), it gives
\[
 h_R=G_c(n_Re_1)\gtrsim R^{-3/2},\qquad
 G_c(z)\le C h_R\left(\frac{R}{1+|z|_\infty}\right)^{3/2}
 \quad (|z|_\infty\le n_R).
 \tag{WC4}
\]
MMS gives \(G_c(z)\ge h_R\) when \(|z|_1\le n_R\), and axial monotonicity gives \(G_c(z)\le h_R\) when \(|z|_\infty>n_R\). The four fixed source windows fit these margins. In particular \(G_c(a,c)\asymp h_R\) throughout the first source sector, without a bounded-SQ-height or positive-Coulomb-amplitude hypothesis.

At the same physical scale put
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 V_{G,R}=\sum_{a,c}w_R(a)w_R(c)G_c(a,c).
\]
Let \(Q_{G,R}\) be its original Gaussian source mixture followed by its original single sourced current and complete native record. The already established [NMT4](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md) states
\[
 Q_{G,R}(S\not\subset Q_{MR})\le C_{\mathrm{CT}}/M
 \quad(M\ge4).
 \tag{WC5}
\]
This theorem concerns the complete **unconditioned native** component in the infinite free state, not an augmented component or a collision component.

Here the transfer to the particular fixed source sector can be paid explicitly. The source lower bound and the Gaussian convolution give
\[
 C_{13,R}\ge c_fR^6h_R,\qquad V_{G,R}\le CR^6h_R.
 \tag{WC6}
\]
For the latter, \((w_R*w_R)(z)\le CR^3e^{-|z|_2^2/(4R^2)}\). Summing (WC4) over shells up to \(n_R\) costs \(Ch_RR^3\); past \(n_R\), use \(G_c(z)\le h_R\) and the Gaussian tail, again at cost \(Ch_RR^3\). Multiplication by \(CR^3\) proves the displayed variance upper bound.

On the compact supports, \(f_{1,R}(a)f_{3,R}(c)\le C_fw_R(a)w_R(c)\). The conditional native law given the endpoints is identical in the two experiments. Consequently the Radon–Nikodym derivative on the complete endpoint-and-native record is exactly
\[
 \frac{dQ_{13,R}}{dQ_{G,R}}
 =\frac{V_{G,R}}{C_{13,R}}
   \frac{f_{1,R}(a)f_{3,R}(c)}{w_R(a)w_R(c)}
 \le C_0,
 \tag{WC7}
\]
with zero derivative off this sector. The factor \(G_c(a,c)\) cancels rather than being discarded. Thus
\[
 Q_{13,R}(S_1\not\subset Q_{MR})
 \le C_0C_{\mathrm{CT}}/M.
 \tag{WC8}
\]
First fix the source profiles, then choose a fixed
\(M\ge\max\{4,4C_0C_{\mathrm{CT}}\}\). Both original source laws now satisfy
\[
 Q_{13,R}(S_1\subset Q_{MR})\ge3/4,\qquad
 Q_{24,R}(S_2\subset Q_{MR})\ge3/4.
 \tag{WC9}
\]
This is not a claim of uniform containment for every fixed endpoint pair. The potentially large box \(Q_{MR}\) is not required to fit inside the SQ margin: it is used for a location count after (WC8), not for a new correlation comparison.

## A fixed proportional window with constant double entry

Let \(\Pi=\{x_1=0\}\). Each \(S_i\) contains an odd path between its two sources, which lie on opposite sides of \(\Pi\). Select
\[
 X_i\in S_i\cap\Pi
\]
by minimizing \(\max(|x_2|,|x_3|)\), with a fixed tangential lexicographic tie-break. This uses the actual native component. The inherited complete-record law and (WC7) give its almost-sure finiteness; the selection is measurable. Reflection fixes every plane vertex, so the selection commutes with \(\vartheta\).

Under (WC3), \(X_1,X_2\) are independent and identically distributed. Write their common probability mass function as \(p_R(x)\). Fix, once and for all,
\[
\begin{split}
 T_R&=\Pi\cap Q_{MR},\\
 \mathcal W_R&=\{x\in\mathbb Z^3:
       |x_1|\le\rho R/8,\ |x_2|,|x_3|\le MR\},\\
 q_R&=\sum_{x\in T_R}p_R(x).
\end{split}
\tag{WC10}
\]
The rectangular window has fixed positive proportions and is disjoint from all four source supports. Its aspect ratio can be large, but is independent of \(R\). The native containment event implies \(X_i\in T_R\), so \(q_R\ge3/4\).

The certified double-entry event
\[
 \mathcal E_R=\{X_1\in T_R,\ X_2\in T_R\}
\]
is an event of the two unscreened original records. It implies that both odd source supports enter \(\mathcal W_R\), and
\[
 \boxed{\ \mathbf P_R(\mathcal E_R)=q_R^2\ge9/16.\ }
 \tag{WC11}
\]
Thus the macroscopic-entry step has been paid at constant probability. It has not yet identified any common vertex or occupied bridge.

## The actual joining price after entry

Let \(\mathcal C=\{a\leftrightarrow b\text{ in }\operatorname{supp}(n_1+n_2)\}\). If \(X_1=X_2\), the two native source components really intersect, hence \(\mathcal C\) occurs. Independence and reflection give the exact coincidence probability
\[
 \mathbf P_R(X_1=X_2\in T_R)=\sum_{x\in T_R}p_R(x)^2.
 \tag{WC12}
\]
Conditional on \(\mathcal E_R\), the two locations remain independent, now with probabilities \(p_R(x)/q_R\). Cauchy–Schwarz therefore pays
\[
 \boxed{\begin{split}
 \mathbf P_R(\mathcal C\mid\mathcal E_R)
 &\ge\sum_{x\in T_R}\left(\frac{p_R(x)}{q_R}\right)^2
 \ge\frac1{|T_R|},\\
 \mathbf P_R(\mathcal C)
 &\ge\frac{q_R^2}{|T_R|}
 \ge\frac{9}{16(2\lfloor MR\rfloor+1)^2}
 \ge c_MR^{-2}.
 \end{split}}
 \tag{WC13}
\]
This is an averaged original-law joining estimate, not a uniform assertion for each revealed parity background. The sufficient event is a genuine odd intersection. No local positive contribution is substituted for an unproved net connection.

The loss in (WC13) is the number of possible locations for one selected crossing on a two-dimensional plane. It is a loss in the proved certificate, not a theorem that the actual joining probability or conditional joining probability is of order \(R^{-2}\).

## Finer approach and exact even completion

There are two legitimate ways to price the second step. Their comparison prevents a logarithmic approach from being mistaken for a free connection.

Partition \(T_R\) into disjoint square lattice cells \(T_j\) of side \(\ell\) sites, with partial boundary cells allowed, where \(1\le\ell\le2\lfloor MR\rfloor+1\). There are at most \(C_M(R/\ell)^2\) cells and each has at most \(\ell^2\) vertices. Put \(q_j=\sum_{x\in T_j}p_R(x)\) and
\(\mathcal F_\ell=\{X_1,X_2\text{ lie in the same }T_j\}\). The two actual steps satisfy
\[
\begin{split}
 \mathbf P_R(\mathcal F_\ell)
 &=\sum_jq_j^2\ge c_M\ell^2/R^2,\\
 \mathbf P_R(X_1=X_2\in T_R)
 &=\sum_j\sum_{x\in T_j}p_R(x)^2
 \ge\ell^{-2}\sum_jq_j^2,\\
 \mathbf P_R(\mathcal C\mid\mathcal F_\ell)&\ge\ell^{-2}.
\end{split}
\tag{WC14}
\]
The middle event is contained in \(\mathcal F_\ell\); hence the last conditional bound follows without changing the original source weights.

For the other price, reveal the two **individual full parity graphs**
\[
 B_i=\{e:n_i(e)\text{ is odd}\},\qquad B=B_1\cup B_2.
\]
On a finite free graph, a count conditioned to be even is zero with probability \(\operatorname{sech}\beta_c\). Edge counts of both colors are independent after their parities are fixed. Therefore the exact conditional support is
\[
 \operatorname{supp}(n_1+n_2)=B\cup\omega,\qquad
 \omega\sim\operatorname{Ber}(p_c),\qquad
 p_c=1-\operatorname{sech}^2\beta_c=t_c^2,
 \tag{WC15}
\]
on the edges outside \(B\). This is the existing [TC5–TC6 original-current completion](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/trace-current-avoidance.md), rederived here to specify its conditioning. It includes all vacuum odd components and all edges of the full exterior. The completion is part of the original two currents, not another current or a change of temperature.

On \(\mathcal F_\ell\), choose a coordinate path \(\gamma\) between \(X_1,X_2\) in their common plane cell, using at most \(2(\ell-1)\) edges. Choose it before reading the even counts. Its exact sufficient-bridge probability, conditional on both parities, is
\[
 p_c^{|\gamma\setminus B|}\ge p_c^{2(\ell-1)}.
 \tag{WC16}
\]
Already odd edges are retained at no additional cost. Other odd components and all other completion paths remain present; this lower bound only asks one chosen path to be occupied.

Combining (WC14) and (WC16), the paid averaged conditional joining price is at least
\[
 \max\{\ell^{-2},p_c^{2(\ell-1)}\}.
 \tag{WC17}
\]
The first term uses the reflected original-law distribution; it is not claimed conditional on every individual parity record. The second term is a uniform sufficient bridge price on that finer parity information.

The resulting scale accounting is:

| Approach scale inside the same fixed window | Proven pre-collision approach probability | Proven true-coincidence price after approach | Product of these certificates |
|---|---:|---:|---:|
| The full plane window, side \(\asymp R\) | \(q_R^2\ge9/16\) | \(1/|T_R|\ge c_MR^{-2}\) | \(c_MR^{-2}\) |
| \(\ell\asymp\log R\) | \(c_M(\log R)^2/R^2\) | \(c(\log R)^{-2}\) | \(c_MR^{-2}\) |
| Fixed \(\ell\) | \(c_{\ell,M}R^{-2}\) | A positive constant | \(c_{\ell,M}R^{-2}\) |

The specified-bridge alternative has lower certificate
\(c_MR^{-2}\ell^2p_c^{2(\ell-1)}\), and
\[
 \sup_{\ell\ge1}\ell^2p_c^{2(\ell-1)}<\infty.
 \tag{WC18}
\]
Thus it does not improve the guaranteed scale. At \(\ell=\lceil A\log R\rceil\), this particular bridge certificate is a fixed-factor multiple of
\(R^{-2-2A|\log p_c|}(\log R)^2\), weaker than the actual averaged coincidence estimate. At macroscopic \(\ell\), the single forced bridge costs exponentially in \(R\). Reflection removes that exponential loss, but the remaining two-dimensional matching factor still vanishes.

This table is a calculation in the same pre-collision measure at each scale, not an invocation of the defect theorem. It does not assume that the two native supports come within \(O(\log R)\) with constant probability. It also does not bound the gain from additional native contacts, attached odd components, or many occupied routes.

## Switching with the full normalized Wick weight

For four distinct marks the original finite-volume switching identity is
\[
\begin{split}
 D_4(a,b,c,d)
 &:=G_c(a,b)G_c(c,d)+G_c(a,c)G_c(b,d)
   +G_c(a,d)G_c(b,c)
   -\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle_c\\
 &=2G_c(a,c)G_c(b,d)\,P_c^{ac,bd}(\mathcal C).
\end{split}
\tag{WC19}
\]
Here, as in [the crossed-channel identity](ope-current.md#crossed-channel), the infinite-state statement is obtained after fixed-scale free exhaustion. Summing the finite identity against the same four profiles and then exhausting gives
\[
 D_R(f_1,f_2,f_3,f_4)
 =2C_{13,R}C_{24,R}\,\mathbf P_R(\mathcal C).
 \tag{WC20}
\]
The full factor \(C_{13,R}C_{24,R}\) remains outside the probability. It has not been replaced by an unweighted endpoint count or by a conditional normalization.

Let \(V_R(\varphi)=\langle M_R(\varphi)^2\rangle_c\). Since the original envelope is fixed and compactly supported, \(\varphi(x/R)\le C_\varphi w_R(x)\). Nonnegative correlations, (WC6), and reflection give
\[
 V_R(\varphi)\le C_\varphi^2V_{G,R}\le C R^6h_R,\qquad
 \frac{2C_{13,R}C_{24,R}}{V_R(\varphi)^2}\ge w_*>0.
 \tag{WC21}
\]
The constant can be small, but is independent of \(R\). This proves that the chosen fixed-positive-ratio sector has positive normalized physical Wick weight. The original envelope variance has not changed.

Pointwise fourth-deficit positivity and \(f_i\le\varphi\) imply
\[
 \boxed{\quad
 B_R(\varphi)\ge
 \frac{D_R(f_1,f_2,f_3,f_4)}{V_R(\varphi)^2}
 \ge w_*\frac{9}{16(2\lfloor MR\rfloor+1)^2}
 \ge cR^{-2}.
 \quad}
 \tag{WC22}
\]
All currents in this conclusion are at the exact \(\beta_c\). Critical structure is used in SQ and in the inherited native containment and source-normalization bounds. At a fixed subcritical temperature, separated source correlations and hence this sector's normalized physical weight are cut off on scales beyond its correlation length; reflection and a conditional gluing argument alone do not remove that loss. The actual source-weight cutoff is already proved in [critical OPE cutoff](critical-ope-cutoff.md).

Every new probability bound can first be proved in reflection-symmetric finite free boxes. For each fixed \(R\), the complete Gaussian native-record convergence inherited by (WC7) passes the selected locations and their coincidence events. The even completion calculation uses finite paths in the fixed window. Finite spin moments then pass the switching lower bound. No volume threshold uniform in growing \(R\), no replacement of the infinite exterior by the window, and no unproved interchange of a general nonlocal event with a local weak limit is needed.

## Stopping point

The two paid steps are constant macroscopic entry and an \(R^{-2}\) true-intersection certificate. The normalized source weight is positive, so it contributes no scale loss. The exact quantity retained by the new certificate is \(\sum_{x\in T_R}p_R(x)^2\); the available location count only lower-bounds it by \(q_R^2/|T_R|\). Nothing here proves that this sum actually has order \(R^{-2}\), or that the two full native supports have a small collision probability.

The missing input is extra original-law overlap beyond one selected crossing per color: for example, enough effective native contacts or sufficiently concentrated crossing locations to pay a constant conditional joining probability. Neither the post-collision logarithmic geometry nor the estimates proved above supply it. No such premise is assumed and no further route is launched in this round.

This is therefore a completed failure test with retained physical weights, not a solution of SP17 and not an improvement of the older numerical collision bounds. JT5 remains paused. The exact-critical, fixed-positive-ratio nonvanishing Wick deficit remains unproved; this round stops here.
