# Complete native overlap in a thick window

Exploration, 2026-11-23. Continuation from b542d5b1fcac24de4fea9dd25bd2a67721431a41. JT5 thermal compensation remains paused.

**The unpaid statement is an original-law estimate \(E N^2\le C(E N)^2\), or another bound giving \(P(N>0)\ge c>0\), for the complete two-color native overlap in one fixed source-free thick window.**

This round uses all common vertices, including every return of the two complete odd source components. The supplied finite-box observations motivate thickening the window but enter no inequality. No simulation was used.

The new lower-bound tool is an exact comparison with fixed positive source subweights under reflections through all layers of a small macroscopic thickness. It keeps the original four-source measure and pays its source-normalization fraction. It gives \(E N\ge c/R\), rather than a constant. The full second-moment calculation retains the cross-layer terms. At bounded SQ height it gives \(E N^2\le C\log R\); the logarithm is really present in the positive, source-weighted two-visit comparison diagram. It is not proved to be present in the actual second moment. Even granting a constant first moment would leave only \(c/\log R\) from this diagram. The requested uniform intersection probability remains unproved.

## The same experiment and the quantity being counted

Keep exactly the four smooth profiles, the fixed positive near/far ratio, the outer envelope \(\varphi\), and the original pair priors from [WC2–WC3](native-window-connection.md#the-unchanged-physical-source-measure). In particular
\[
 f_2=f_1\circ\vartheta,\quad f_4=f_3\circ\vartheta,\qquad
 \vartheta(x_1,x_2,x_3)=(-x_1,x_2,x_3),
\]
and the two currents have independent sources \(ac\) and \(bd\), with
\[
 d\mathbf P_R=
 \frac{f_1(a/R)f_2(b/R)f_3(c/R)f_4(d/R)
       G_c(a,c)G_c(b,d)}
      {C_{13,R}C_{24,R}}\,
 dQ_c^{ac}(n_1)dQ_c^{bd}(n_2).
 \tag{TH1}
\]
All present lattice edges retain the exact critical coupling. The full infinite free exterior is present. There is no conditioning on collision and no pointwise pairing of reflected endpoints.

Let \(S_1,S_2\) be the complete native odd source components. Choose fixed constants \(M\) and \(0<\epsilon<\rho/16\) as paid below. For \(0\le H\le\epsilon R\), set
\[
\begin{split}
 W_H&=\{(s,u)\in\mathbb Z\times\mathbb Z^2:
                  |s|\le H,\ |u|_\infty\le MR\},\qquad D=2H+1,\\
 N_s&=\sum_{|u|_\infty\le MR}
            \mathbf1_{\{(s,u)\in S_1\cap S_2\}},\\
 N_H&=|S_1\cap S_2\cap W_H|=\sum_{s=-H}^{H}N_s,\qquad
 \mu_H=\mathbf E_R N_H.
\end{split}
\tag{TH2}
\]
The actual fixed-proportion test is \(H=\lfloor\epsilon R\rfloor\). The dependence on \(H\) is retained only to compute what stacking layers costs. Every window stays a fixed positive normal distance from all four source supports. The window restricts the counted vertices, not the sampling domain.

Write
\[
 q_i(x)=P(x\in S_i),\qquad q_i(x,y)=P(x,y\in S_i).
\]
Independence of the two original colors gives
\[
 \mu_H=\sum_{x\in W_H}q_1(x)q_2(x),\qquad
 \mathbf E_R N_H^2=\sum_{x,y\in W_H}q_1(x,y)q_2(x,y).
 \tag{TH3}
\]
This gives no independence between layers. Although \(q_2(x)=q_1(\vartheta x)\), the two factors at a point off the central plane are not automatically equal. A crossing on every layer therefore cannot simply be multiplied into the old central-plane matching bound.

## A source comparison that works throughout the thickness

The positive interiors of the fixed \(f_1,f_3\) allow fixed nonzero smooth lower profiles \(g_1,g_3\) and a fixed sufficiently small \(\epsilon>0\) with
\[
 g_i(u+ve_1)\le f_i(u)
 \quad(u\in\mathbb R^3,\ |v|\le2\epsilon,\ i=1,3).
 \tag{TH4}
\]
To construct them, take compact balls inside the positive interiors, enlarge the balls slightly while staying in those interiors, and take the amplitudes of \(g_i\) below the minima of \(f_i\) on the enlarged balls. Choose \(2\epsilon\) below the enlargement margin and also \(\epsilon<\rho/16\). None of the original profiles is changed.

Let \(Q_{g,R}\) be the one-current native law with auxiliary endpoint coefficients \(g_1(a/R)g_3(c/R)\), and define
\[
 C_{g,R}=\sum_{a,c}g_1(a/R)g_3(c/R)G_c(a,c),\qquad
 \alpha_R=\frac{C_{g,R}}{C_{13,R}}.
 \tag{TH5}
\]
On the same unbounded SQ sequence as [WC4–WC6](native-window-connection.md#paying-localization-before-collision), all these source separations have \(G_c\asymp h_R\). Thus
\[
 0<\alpha_0\le\alpha_R\le1.
 \tag{TH6}
\]
The lower constant depends on the fixed profiles and is independent of \(R\).

For any integer \(|k|\le\epsilon R\), reflection through layer \(k\) is the exact lattice isometry
\[
 \vartheta_k(x_1,x_2,x_3)=(2k-x_1,x_2,x_3).
\]
Its reflected auxiliary coefficients obey
\[
 g_1(\vartheta_k x/R)\le f_2(x/R),\qquad
 g_3(\vartheta_k x/R)\le f_4(x/R)
\]
by (TH4), and its source normalizer equals \(C_{g,R}\). Pointwise comparison of the endpoint coefficients, followed by the unchanged current law given those endpoints, proves the following inequalities of nonnegative measures on complete records:
\[
 Q_{13,R}\ge\alpha_R Q_{g,R},\qquad
 Q_{24,R}\ge\alpha_R(\vartheta_k)_*Q_{g,R}.
 \tag{TH7}
\]
Both \(G_c(a,c)\) and the pair denominators remain in this comparison. The factor \(\alpha_R\) is paid explicitly; it is not removed by conditioning on the lower-profile sector.

Put \(q_g(x)=Q_{g,R}(x\in S)\). If \(x_1=k\), then \(\vartheta_kx=x\), so
\[
 q_1(x)\ge\alpha_Rq_g(x),\qquad
 q_2(x)\ge\alpha_Rq_g(x)
 \quad(|x_1|\le\epsilon R).
 \tag{TH8}
\]
Different reflected auxiliary measures prove the second inequality on different layers, but the function \(q_g\) and the original measure in (TH3) are fixed. No simultaneous coupling with all these auxiliary records is asserted. In particular (TH8) does not replace the original two-visit law in the second-moment calculation.

Define the auxiliary complete native mass actually lying in this window by
\[
 m_H=E_{Q_{g,R}}|S\cap W_H|=\sum_{x\in W_H}q_g(x).
\]
Equations (TH3) and (TH8) now give a full-occupation lower bound:
\[
 \boxed{\quad
 \mu_H\ge\alpha_0^2\sum_{x\in W_H}q_g(x)^2
       \ge\alpha_0^2\frac{m_H^2}
             {D(2\lfloor MR\rfloor+1)^2}.
 \quad}
 \tag{TH9}
\]
This is the actual use of the new source comparison. It removes the off-central-layer mismatch and does not select or optimize one crossing point.

## The window mass that has actually been paid

The Gaussian native containment theorem [NMT4](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md) transfers to \(Q_{g,R}\) exactly as in WC7–WC9. The Gaussian source variance and \(C_{g,R}\) are comparable to \(R^6h_R\), and the compact coefficient ratio is bounded. Choose \(M\), once, sufficiently large that
\[
 Q_{g,R}(S\subset Q_{MR})\ge3/4.
 \tag{TH10}
\]
If this enlarges the previous tangential window by a fixed factor, it changes neither the original four profiles nor the variance normalization.

The sources of \(Q_{g,R}\) remain on opposite sides of every layer \(-H,\ldots,H\). Every complete native source component contains a path between them. On the containment event, its visits to all these layers lie in \(W_H\). Hence
\[
 m_H\ge\tfrac34D,\qquad
 \boxed{\ \mu_H\ge cD/R^2.\ }
 \tag{TH11}
\]
At a fixed positive thickness \(H/R\), this gives \(\mu_H\ge c/R\). This bound does not say that the actual mean decays. It is the mass level supplied in this particular source-excluding window by the available argument.

The global NMT mass lower tail cannot be inserted in place of \(m_H\): localization in a large containing box does not localize that mass in the central thick window. No such additional localization has been proved here.

## The actual two-visit upper bound with source factors retained

For \(i=1,\ldots,4\), put
\[
 F_i(x)=\sum_a f_i(a/R)G_c(a,x).
\]
The legitimate one-/two-visit comparison, by adding an independent vacuum only for an upper bound, gives
\[
\begin{split}
 q_1(x)&\le\frac{F_1(x)F_3(x)}{C_{13,R}},\\
 q_1(x,y)&\le
 \frac{G_c(x-y)}{C_{13,R}}
       [F_1(x)F_3(y)+F_1(y)F_3(x)].
\end{split}
\tag{TH12}
\]
The second color uses \(F_2,F_4,C_{24,R}\). These are the inherited visit inequalities in [the endpoint-sensitive current calculation](ope-current.md#low-sq-height-transfer-of-the-gaussian-native-lower-tail-to-a-separated-window). In the smoothed formula, the original prior factor \(G_c(a,c)\) cancels the fixed-source visit denominator exactly before summing endpoints. No unweighted endpoint average or two-augmented lower estimate is used.

The window-to-source distance is at least \(c_\rho R\). SQ, MMS, and axial monotonicity beyond the SQ margin imply
\[
 F_i(x)\le CR^3h_R,\qquad C_{13,R}=C_{24,R}\asymp R^6h_R.
\]
Thus, throughout \(W_H\),
\[
 q_i(x)\le Ch_R,\qquad q_i(x,y)\le Ch_RG_c(x-y).
 \tag{TH13}
\]
The potentially large fixed \(M\) changes constants only.

Before applying these envelopes, the complete source-weighted upper diagram is
\[
\begin{split}
 \mathcal U_H={1\over C_{13,R}C_{24,R}}
 \sum_{x,y\in W_H}G_c(x-y)^2
 &[F_1(x)F_3(y)+F_1(y)F_3(x)]\\
 {}\times &[F_2(x)F_4(y)+F_2(y)F_4(x)].
\end{split}
\]
Equation (TH3) gives
\[
 \boxed{\quad
 \mathbf E_R N_H^2\le\mathcal U_H
       \le Ch_R^2\sum_{x,y\in W_H}G_c(x-y)^2,\qquad
 \mu_H\le Ch_R^2DR^2.
 \quad}
 \tag{TH14}
\]
All terms are nonnegative. The on-site diagonal of the actual moment is \(\mu_H\), not \(h_R^2|W_H|\); it can be left exact without changing the off-layer estimate below.

## Computing the cross-layer term

Let
\[
 A_R=R^{3/2}h_R,\qquad b_R=1+A_R^2.
\]
The SQ lower and infrared upper give \(A_R\ge c>0\), \(b_R\asymp A_R^2\), and \(b_R\le CR\). For a layer separation \(d\), define
\[
 K_R(d)=\sum_{\substack{u\in\mathbb Z^2\\|u|_\infty\le2MR}}
                         G_c(d,u)^2.
\]
Combining the infrared and SQ past envelopes yields
\[
 \boxed{\quad
 K_R(d)\le C_M\log\left(1+\frac{b_R}{1+d}\right)
 \quad(0\le d\le2H).
 \quad}
 \tag{TH15}
\]
Indeed, inside the SQ record,
\[
 G_c(z)^2\le C\min\{(1+|z|_\infty)^{-2},
                         b_R(1+|z|_\infty)^{-3}\}.
\]
The tangential ball \(|u|_\infty\le d\) costs at most
\(C\min\{1,b_R/(1+d)\}\). The other two-dimensional shells cost
\[
 C\sum_{r>d}\min\{(1+r)^{-1},b_R(1+r)^{-2}\}.
\]
Splitting at \(r=b_R\) gives the logarithm in (TH15). Past the SQ record, axial monotonicity bounds the remaining contribution by \(C_Mh_R^2R^2=C_MA_R^2/R\), absorbed in that same logarithm since \(d\le2\epsilon R\) and \(b_R\le CR\).

For every two layers, there are \(O_M(R^2)\) choices of the first tangential vertex. Therefore (TH13) gives
\[
 \boxed{\quad
 \mathbf E_R[N_sN_t]\le
 C_M\frac{A_R^2}{R}
       \log\left(1+\frac{b_R}{1+|s-t|}\right).
 \quad}
 \tag{TH16}
\]
This estimates the actual product of layer occupations, without restarting either current.

For \(D,b\ge1\), let
\[
 \mathcal F(D,b)=D\log(1+b/D)+b\log(1+D/b)
               =\int_0^D\log(1+b/u)\,du.
\]
Integral comparison and summation by \(d=|s-t|\) give
\[
 \boxed{\quad
 \mathcal U_H\le C_M\frac{A_R^2D}{R}\,
                      \mathcal F(D,b_R).
 \quad}
 \tag{TH17}
\]
The integral is comparable to \(D[1+\log(b/D)]\) when \(D\le b\), and to \(b[1+\log(D/b)]\) when \(D\ge b\).

In particular, for the fixed positive thickness \(H=\lfloor\epsilon R\rfloor\), set
\[
 \mathcal L_R=1+\log_+(R/A_R^2).
\]
Then the all-SQ-height result is
\[
 \boxed{\quad
 \mu_H\le CA_R^2,\qquad
 \mathbf E_R N_H^2\le\mathcal U_H\le CA_R^4\mathcal L_R.
 \quad}
 \tag{TH18}
\]
It does not assume the bounded-height branch occurs. Large SQ height reduces the displayed logarithm, but does not supply a lower native overlap mean.

## Where the logarithm sits

On a bounded-height SQ subsequence, \(A_R\asymp1\). Equations (TH15)–(TH17) specialize to
\[
 K_R(d)\le {C\over1+d},\qquad
 \mathbf E_R[N_sN_t]\le {C\over R(1+|s-t|)},\qquad
 \mathcal U_H\le C{D\over R}[1+\log D].
 \tag{TH19}
\]
The same-layer contribution is at most \(CD/R\). The off-layer budget is
\[
 {C\over R}\sum_{d=1}^{D-1}{D-d\over1+d}
 \asymp {D\over R}\log D.
 \tag{TH20}
\]
At \(D\asymp R\), the former is \(O(1)\), the latter \(O(\log R)\). Independent-layer multiplication would omit exactly this term.

The logarithm cannot be removed merely by evaluating the same positive diagram more carefully. The inherited critical Hardy bubble bound, recorded as [SQ5](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md), gives
\[
 \sum_{|z|_\infty\le L}G_c(z)^2\ge c\log(2+L).
\]
Choose \(x\) in an interior subwindow and \(|y-x|_\infty\le cH\). For \(H\asymp R\), this proves
\[
 \sum_{x,y\in W_H}G_c(x-y)^2\ge c|W_H|\log R.
\]
Together with (TH19), the positive kernel sum is comparable to \(|W_H|\log R\) at bounded SQ height; its same-layer part is only \(O(|W_H|)\).

The same lower order also holds for \(\mathcal U_H\) with its actual source factors. Restrict \(x,y\) further to a fixed central subwindow with tangential coordinates at most \(R\), still of volume comparable to \(R^3\). All endpoint-to-vertex displacements now fit the SQ margins, so \(F_i(x),F_i(y)\ge cR^3h_R\), while \(C_{13,R}C_{24,R}\le CR^{12}h_R^2\). The coefficient multiplying \(G_c(x-y)^2\) in \(\mathcal U_H\) is consequently at least \(ch_R^2\). The Hardy lower bound then gives
\[
 \boxed{\quad
 \mathcal U_H\asymp\log R,\qquad
 \mathcal U_H^{\mathrm{off\ layer}}\asymp\log R
 \quad(H\asymp R,\ A_R\asymp1).
 \quad}
 \tag{TH21}
\]
This is a lower bound on the source-weighted comparison diagram, **not on the actual second moment**. Improving the actual native two-visit estimate can still improve \(E N_H^2\). Reordering its present positive diagram, or retaining its source envelopes more precisely, cannot eliminate (TH21).

Skipping layers does not repair this budget either. In this bounded-height branch, keep one layer out of every \(s\), and write \(Z_s\) for the sum of their occupations. Even if one additionally granted the unproved lower \(E N_k\ge c/R\) on each kept layer, (TH19) gives
\[
 E Z_s\ge c/s,\qquad
 E Z_s^2\le C/s+
              {C[1+\log(R/s)]\over s^2}.
\]
The resulting second-moment certificate is
\(c/[s+1+\log(R/s)]\), maximized only at order \(1/\log R\). Increasing the spacing trades the harmonic off-layer cost for the same-layer cost. This calculation concerns what those stated estimates guarantee; it is not an upper bound on the actual hit probability.

## Direct substitution into the second-moment test

For the complete count, Cauchy–Schwarz on \(\{N_H>0\}\) gives
\[
 \mathbf P_R(N_H>0)
 \ge{\mu_H^2\over\mathbf E_R N_H^2}
 \ge{cR\mu_H^2\over A_R^2D\,\mathcal F(D,b_R)}.
 \tag{TH22}
\]
Substituting the actually paid first moment (TH11) yields
\[
 \mathbf P_R(N_H>0)\ge
 {cD\over A_R^2R^3\,\mathcal F(D,b_R)}.
 \]
At fixed positive thickness this becomes
\[
 \boxed{\quad
 \mathbf P_R(N_H>0)\ge
 {c\over R^2A_R^4\mathcal L_R}.
 \quad}
 \tag{TH23}
\]
At bounded height it is \(c/(R^2\log R)\), weaker than the previous \(cR^{-2}\) direct true-intersection certificate. The current thick-window moment method has not improved the known collision lower bound.

Keeping the actual first moment visible, (TH18) gives
\[
 \mathbf P_R(N_H>0)\ge
 {c\,(\mu_H/A_R^2)^2\over\mathcal L_R}.
 \tag{TH24}
\]
The available information is only \(c/R\le\mu_H\le CA_R^2\). At bounded height, even an extra grant \(\mu_H\ge c>0\) leaves \(c/\log R\) from this particular second-moment upper. The requested bound \(E N_H^2\le C\mu_H^2\) has not been proved or disproved.

There are two distinct missing amounts. First, (TH13) also implies the necessary native-window mass condition
\[
\begin{split}
 \mu_H&\le Ch_R E_{Q_{13,R}}|S_1\cap W_H|,\\
 \mu_H&\le Ch_R E_{Q_{24,R}}|S_2\cap W_H|.
\end{split}
\tag{TH25}
\]
Thus a constant \(\mathbf P_R(N_H>0)\) requires each original window mean mass to be at least \(c/h_R\). At bounded SQ height this is \(R^{3/2}\), whereas the paid traversal lower is only \(R\). These are different levels of proved lower input, not a claim that the actual mass is linear.

Second, even granting the auxiliary window mass \(m_H\gtrsim R^{3/2}\), which would make (TH9) a constant mean lower in that branch, the diagram (TH21) leaves \(1/\log R\) in the hit certificate. Granting only \(m_H\gtrsim R^{3/2}/\log R\) would give \(\mu_H\gtrsim(\log R)^{-2}\) and the still weaker certificate \(c/(\log R)^5\). Neither window-mass grant is supplied by the global NMT theorem. The first-moment deficit and the off-layer diagram cost are therefore separate obstacles.

It would be unjustified to replace (TH13) by an event-sensitive bound with coefficient \(q_i(x)\), and hence to write \(E N_H^2\le C\mu_H\sum_zG_c(z)^2\). The available coefficient is the augmented source envelope \(h_R\); the native conditional law after a hit has not been shown to admit that replacement. Conditioning on previous layers having no common point similarly does not refresh independent original currents.

## Switching, normalization, and the stopping point

The event \(N_H>0\) is a true common vertex of the two complete native odd source components. It forces physical joining without any even-edge gluing premise. The original switching identity and the unchanged positive Wick weight from [WC20–WC21](native-window-connection.md#switching-with-the-full-normalized-wick-weight) therefore give
\[
\begin{split}
 D_R(f_1,f_2,f_3,f_4)
 &=2C_{13,R}C_{24,R}\,\mathbf P_R(a\leftrightarrow b),\\
 B_R(\varphi)&\ge w_*\,\mathbf P_R(N_H>0)
 \ge {c\over R^2A_R^4\mathcal L_R},
 \qquad w_*>0.
\end{split}
\tag{TH26}
\]
No source dilution occurs. The subweight fraction \(\alpha_R^2\) was already paid in (TH9), and the original variance normalization has not changed. The stronger older bounds remain available; (TH26) reports only the outcome of the requested thick-window test.

For the source-reflection comparison, at each fixed \(R\) one may reflect finite free graphs as well as their records and then exhaust them; the infinite free law is invariant under every \(\vartheta_k\). No finite box is asserted to be simultaneously invariant under all shifted reflections. The visit upper bounds originate in finite free graphs. Complete-native-record convergence passes the fixed finite-window moments, and finite spin moments pass switching. Only afterward is \(R\) taken along the unbounded SQ sequence. The ambient exterior is never replaced by \(W_H\).

This round has paid a full-occupation first-moment bound across the thickness and computed the cross-layer loss, including the actual source factors. It has not shown that a positive fraction of zero-overlap samples disappears at unbounded critical scales. Nor has it proved that the actual layer correlations saturate the comparison diagram or that the desired second-moment inequality fails.

The remaining quantitative gaps are native mass in this particular source-free window and a stronger original-native cross-layer estimate when \(\mathcal L_R\) diverges. No collision-conditioned logarithmic geometry, independent-layer restart, numerical scaling law, or JT5 thermal compensation is used to fill either gap. SP17 and the fixed-positive-ratio nonvanishing exact-critical Wick deficit remain open. The round stops at this explicit loss calculation.
