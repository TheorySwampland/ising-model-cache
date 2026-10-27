# A scalar overlap and wired-mass criterion for pressure noncollapse

Date: 2026-10-26 (America/Los_Angeles). Forward exploration from published main `669f471ef4ad4ad8e336b5ae7449b3077b67608b`. The full unit `ENTRY.md` was read before this work. This note derives a weaker sufficient condition than bounded hard scalar boundary entropy. It does not prove the new uniform condition for the critical three-dimensional model. No independent audit, formal verification or novelty claim is made.

## 1. Outcome and actual-model input

The earlier entropy hypothesis controls more information than the pressure argument uses. Adding a precisely specified Gaussian observation noise removes this unnecessary shape cost: the resulting scalar entropy is quantitatively equivalent to the squared boundary-induced mean in units of the bulk standard deviation. Positive overlap of the noisy scalar laws is equivalent to the same condition. An ordinary outer-wired FK lower-quantile condition also characterizes it, without fixing an inner shell to plus.

All quantities use the original critical nearest-neighbor free infinite-volume state `mu`. For integer R>=1 put

\[
A_R=B_R,
\quad \Lambda_R=B_{2R},
\quad S_R=\sum_{x\in B_R}\sigma_x,
\quad N_R=|B_R|,
\quad V_R=\operatorname{Var}_{\mu}(S_R)>0.
\tag{SB1}
\]

Write `nu_R` for the plus-boundary Ising law on Lambda_R, restricted to A_R, and set

\[
m_R^{\rm blk}=\nu_R(S_R),
\qquad u_R=\frac{m_R^{\rm blk}}{\sqrt{V_R}}\ge0.
\tag{SB2}
\]

The scalar laws of S_R under mu and nu_R will be denoted P_R and Q_R. The entropy in BP3 is d_R=D(Q_R||P_R).

The following are established actual-model facts already used in [boundary-pressure.md](boundary-pressure.md):

\[
\begin{split}
&\mu(S_R)=0,
\qquad \log\mu(e^{tS_R})\le\tfrac12V_Rt^2
\quad(t\in\mathbb R),\\
&\operatorname{Var}_{\nu_R}(S_R)\le V_R,
\qquad V_R\le N_R\chi_{2R},\\
&m_R^{\rm blk}\ge N_Rm_{3R}^+.
\end{split}
\tag{SB3}
\]

The first estimate follows by directional GHS in finite free volume and spin flip, followed by free exhaustion. For the second, GHS decreases each covariance when the nonnegative plus-boundary fields are added in B_(2R); the finite free covariance is bounded by its infinite free counterpart. The third line is plus-domain comparison, since B_(2R) is contained in x+B_(3R) for every x in B_R. These statements do not invoke a boundary or pressure exponent.

Only the mean in (SB2), together with (SB3), is needed for the pressure bridge. The new observation is that this mean can be certified using an overlap or wired-mass event, instead of an upper bound for the complete hard scalar entropy.

## 2. Direct pressure bridge and noncollapse

For an arbitrary b>0, let

\[
Q_L(b)=L^3b^2\chi_L,
\qquad r=\lfloor L/3\rfloor,
\qquad L\ge6.
\]

The center-spin pressure comparison BP2 gives

\[
P(b)\le b m_L^++\tfrac12b^2\chi_L.
\]

By (SB3), plus-domain monotonicity and 2r<=L,

\[
m_L^+\le m_{3r}^+
\le u_r\sqrt{\frac{\chi_{2r}}{N_r}}
\le C u_r\sqrt{\frac{\chi_L}{L^3}}.
\]

Consequently the actual inequality is

\[
\boxed{
L^3P(b)\le C u_r\sqrt{Q_L(b)}+\tfrac12Q_L(b).
}
\tag{SB4}
\]

No entropy occurs in (SB4). The previous entropy inequality is recovered from u_r^2<=2d_r, proved by the entropy variational argument and the first line of (SB3).

Assume the new, explicitly unpaid condition

\[
U:=\sup_R u_R<\infty.
\tag{SB5}
\]

At the exact pressure normalization b_a=P^(-1)(a^3), take L=floor(1/a). For a<=1/2, L^3P(b_a)=(aL)^3>=1/8. Equation (SB4) implies

\[
Q_L(b_a)\ge
\left(\sqrt{C^2U^2+\tfrac14}-CU\right)^2>0.
\tag{SB6}
\]

The same fixed-bump lower comparison PE2 then gives a positive variance lower bound throughout the pressure family. Thus every pressure tangent is nonzero under (SB5). The record-scale construction of [pressure-record-selection.md](pressure-record-selection.md), using the actual lower bound P(h)>=c h^(4/3), now yields a selected nonzero non-Gaussian tangent with strictly negative fourth cumulant under (SB5) alone. Its source envelope, contact conclusion and adopted symmetry/regularity scope are exactly those of that note.

The two-sided pressure-power package PE-B also remains valid with (SB5) substituted for bounded d_R. Replace C sqrt(D) by CU in its lower-variance calculation. No pure-power asymptotic, uniqueness or special conformal conclusion is gained merely by this substitution.

Uniformity at all R is convenient, not logically necessary: the lower bound only uses u_(floor(floor(1/a)/3)) at the meshes to which it is applied. An existence statement along the record-selected sequence therefore only needs (SB5) along those particular radii. No bounded subsequence intersecting the record-selected sequence is currently proved.

## 3. Gaussian observation removes the uncontrolled scalar shape cost

Let Z be an independent standard normal, with independent copies understood when constructing the two observed laws. Define

\[
\widetilde P_R=\mathcal L(X+\sqrt{V_R}Z),\quad X\sim P_R,
\qquad
\widetilde Q_R=\mathcal L(Y+\sqrt{V_R}Z),\quad Y\sim Q_R,
\]

\[
\widetilde d_R=D(\widetilde Q_R\|\widetilde P_R),
\qquad
\widetilde o_R=1-\|\widetilde Q_R-\widetilde P_R\|_{\rm TV}.
\tag{SB7}
\]

The noise variance is exactly the original bulk V_R. It is not a normalization fitted to the plus law. This is an auxiliary diagnostic; no noise is added to the lattice fields whose scaling limit is sought.

### Quantitative entropy bound

\[
\boxed{
\frac{u_R^2}{4}\le\widetilde d_R
\le1+\frac{u_R^2}{2},
\qquad \widetilde d_R\le d_R.
}
\tag{SB8}
\]

For the lower bound, the bulk noisy law has mean zero and

\[
\log\mathbb E e^{t(X+\sqrt{V_R}Z)}\le V_Rt^2.
\]

The entropy variational inequality and optimization in t give m_blk^2/(4V_R). Data processing under the common Gaussian channel gives the last inequality.

For the upper bound, couple X and Y independently, and use their joint law pi as the common mixing measure. Joint convexity of relative entropy, or the chain rule followed by deletion of the latent pair (X,Y), gives

\[
\begin{aligned}
D\!\left(\int N(y,V_R)\,\pi(dx,dy)
          \,\middle\|\,
          \int N(x,V_R)\,\pi(dx,dy)\right)
&\le\int D(N(y,V_R)\|N(x,V_R))\,\pi(dx,dy)\\
&=\frac{\mathbb E(Y-X)^2}{2V_R}\\
&=\frac{\operatorname{Var}Y+V_R+(m_R^{\rm blk})^2}{2V_R}\\
&\le1+\frac{u_R^2}{2}.
\end{aligned}
\tag{SB9}
\]

The relative entropy formula for the two Gaussians follows immediately by integrating their log density ratio. Thus this upper bound does not assume log-concavity of an Ising magnetization distribution or comparability of its individual atom probabilities.

### Quantitative overlap bound

Write Phi_G for the standard normal distribution function. Then

\[
\boxed{
2\Phi_G\!\left(-\frac{\sqrt{u_R^2+2}}2\right)
\le\widetilde o_R
\le\min\!\left\{1,\frac{16}{u_R^2+8}\right\}.
}
\tag{SB10}
\]

For the lower bound, convexity of total variation under common mixing gives

\[
\|\widetilde Q_R-\widetilde P_R\|_{\rm TV}
\le\mathbb E\left[2\Phi_G\!\left(\frac{|Y-X|}{2\sqrt{V_R}}\right)-1\right].
\]

The function s -> 2 Phi_G(s/2)-1 is increasing and concave for s>=0. Jensen and Cauchy--Schwarz, followed by (SB3), bound this by
`2 Phi_G(sqrt(u_R^2+2)/2)-1`, proving the first inequality.

For the upper bound, put m=m_R^blk. Both noisy laws have variance at most 2V_R, with means zero and m. At the threshold m/2, Cantelli's inequality bounds the sum of the two testing error probabilities by

\[
\frac{2V_R}{2V_R+m^2/4}
+\frac{2V_R}{2V_R+m^2/4}
=\frac{16}{u_R^2+8}.
\]

Overlap is the minimum sum of testing errors, so the displayed test proves the result. At m=0 the trivial upper bound 1 suffices. Cantelli follows, for a centered variable W with variance v, by applying Markov to (W+s)^2 on W>=t and minimizing (v+s^2)/(t+s)^2 over s>=0; its bound is v/(v+t^2).

It follows that the following three statements are equivalent, with explicit constants:

1. `sup_R u_R < infinity`;
2. `sup_R tilde d_R < infinity`;
3. `inf_R tilde o_R > 0`.

For example, tilde o_R>=epsilon implies u_R^2<=16/epsilon-8, while tilde d_R<=D implies u_R<=2 sqrt(D).

### An unsmoothed overlap condition is already sufficient

Let o_R=1-||Q_R-P_R||_TV for the original discrete block laws. The same threshold proof, now with variance bound V_R on each side, gives

\[
o_R\le\min\left\{1,\frac8{u_R^2+4}\right\}.
\tag{SB11}
\]

Thus inf_R o_R>=epsilon>0 implies (SB5), with U^2<=8/epsilon-4, and hence pressure noncollapse. A bound on the full hard relative entropy is not needed.

Bounded hard entropy does imply positive hard overlap, so this is a weakening of that sufficient premise. Indeed the Hellinger affinity A_R=int sqrt(dP_R dQ_R) satisfies A_R>=exp(-d_R/2) by Jensen under Q_R, and Cauchy--Schwarz gives ||P_R-Q_R||_TV<=sqrt(1-A_R^2). Thus d_R<=D implies o_R>=1-sqrt(1-exp(-D))>0.

No converse for unsmoothed overlap is inferred merely from the variance estimates. For example, the abstract laws P=(delta_-1+delta_1)/2 and Q=(delta_0+delta_2)/2 have u=1 and equal variances but disjoint support. P satisfies the same scalar sub-Gaussian bound. This example is only a demonstration of what the scalar variance data do not imply; it is not claimed to be a pair of boundary laws of the original Ising model. The Gaussian channel removes this support/shape obstruction explicitly.

## 4. A weaker geometric condition in the ordinary plus-box FK law

Use the finite Edwards--Sokal representation of the plus Ising measure on B_(2R), retaining every original edge from B_(2R) to its exterior neighbor layer T_R, whose spins are fixed plus. Equivalently, FK clusters meeting T_R have coloring weight one, and every other FK cluster has coloring weight two. The physical edge parameter is 1-exp(-2 beta_c). There is no fixed-plus inner shell.

Let

\[
W_R=\#\{x\in B_R:x\text{ has a physical FK connection to }T_R\}.
\tag{SB12}
\]

Conditional on the FK configuration omega,

\[
S_R=W_R+\sum_{C:C\cap T_R=\varnothing}\xi_C|C\cap B_R|,
\tag{SB13}
\]

where the xi_C are independent fair signs. Therefore the exact identity is

\[
\boxed{
\mathbb E_{\rm FK}W_R=m_R^{\rm blk},
\qquad
\operatorname{Var}_{\rm FK}(W_R)
+\mathbb E_{\rm FK}\sum_{C:C\cap T_R=\varnothing}|C\cap B_R|^2
=\operatorname{Var}_{\nu_R}(S_R)\le V_R.
}
\tag{SB14}
\]

The identity includes the randomness of the wired cluster mass, which is lost if only the free cluster colors are considered.

Suppose there are constants K<infinity and epsilon>0 such that

\[
\boxed{
\Pr_{\rm FK}\{W_R\le K\sqrt{V_R}\}\ge\epsilon
\quad\text{for every }R.
}
\tag{SB15}
\]

If u_R>K, Cantelli applied to the lower tail of W_R, using (SB14), yields

\[
\epsilon\le\frac1{1+(u_R-K)^2}.
\]

Thus, in all cases,

\[
\boxed{u_R\le K+\sqrt{\frac{1-\epsilon}{\epsilon}}.}
\tag{SB16}
\]

This pays (SB5), and therefore the pressure/non-Gaussian existence conclusions, directly. Conversely (SB5) implies (SB15) with K=U+1 and epsilon=1/2, again by Cantelli and (SB14). Hence the wired-mass lower-quantile criterion is another exact characterization of the mean condition in this actual model.

The special case K=0 asks only for

\[
\inf_R\Pr_{\rm FK}
\{\text{no boundary cluster reaches }B_R\}>0.
\tag{SB17}
\]

It does not require the whole boundary cluster to be absent from the annulus. It is imposed in the ordinary outer-plus measure on the full box, not in the measure with an additional fixed-plus inner terminal used in ER28. The latter annular nonconnection condition implies this sufficient condition by FK boundary monotonicity: conditional inner connections induce a boundary partition on the inner annulus, and fully wiring and fixing that terminal together with the outer plus terminal is the maximal boundary condition. No comparison in the reverse direction is asserted.

Allowing K>0 is materially weaker than requiring complete nonconnection. A boundary cluster may enter the observation block, provided its mass has a uniformly positive chance to stay within a fixed multiple of the bulk fluctuation scale. This is the specific geometric event the mean-only pressure bridge needs.

Neither (SB15) nor (SB17) has been proved uniformly here. GHS pays the fluctuation identity (SB14); it does not itself locate the mean of W_R.

## 5. Exact separation of orientation and even scalar deformation

Let Q_R^- be the spin flip of Q_R and Q_R^sym=(Q_R+Q_R^-)/2. Since P_R is symmetric, the following identity is exact:

\[
\boxed{
D(Q_R\|P_R)
=D(Q_R^{\rm sym}\|P_R)+D(Q_R\|Q_R^{\rm sym}),
\qquad 0\le D(Q_R\|Q_R^{\rm sym})\le\log2.
}
\tag{SB18}
\]

Indeed log(dQ_R^sym/dP_R) is even, so its expectation under Q_R equals its expectation under Q_R^sym. The remaining log likelihood integrates to D(Q_R||Q_R^sym). The upper bound follows from Q_R<=2Q_R^sym.

Furthermore both Q_R^sym and P_R assign fair conditional signs at each nonzero absolute value. The entropy chain rule for S -> |S| gives

\[
D(Q_R^{\rm sym}\|P_R)
=D\!\left(\mathcal L_{\nu_R}(|S_R|)
            \,\middle\|\,
            \mathcal L_{\mu}(|S_R|)\right).
\tag{SB19}
\]

Thus the hard scalar entropy can diverge only through the distribution of the absolute magnetization; selecting a sign costs at most log 2. The same decomposition applies after Gaussian observation, since that channel commutes with spin flip.

This explains the distinction between the previous and the new criterion. Hard scalar entropy controls both the magnitude distribution at its individual lattice values and its displacement in fluctuation units. The Gaussian observation estimate (SB8) uniformly bounds the residual shape cost by one nat plus the explicit mean cost. No bound on hard d_R follows from (SB5) by this argument.

## 6. A projected source-response route to the weaker criterion

The weaker condition also admits a response formulation which keeps only information visible in the observed scalar. Work in the original infinite free state and let T_R be the finite exterior layer of B_(2R). For t>=0 define the finite-source tilt

\[
\mu_t(d\sigma)=
\frac{e^{tS_{T_R}}}{\mu(e^{tS_{T_R}})}\,\mu(d\sigma),
\qquad Y=S_R+\sqrt{V_R}Z.
\tag{SB20}
\]

As t tends to infinity the finite source conditions T_R to all plus. The nearest-neighbor Markov property then gives the desired plus law inside B_(2R). All hard endpoints therefore concern a finite positive-probability event.

Let q_t(y) be the positive smooth density of Y. Differentiation of the finite-source tilt gives the exact projected score

\[
b_t(y)=\partial_t\log q_t(y)
=\mathbb E_t[S_{T_R}\mid Y=y]-\mathbb E_t S_{T_R},
\qquad
I_R(t)=\mathbb E_t[b_t(Y)^2].
\tag{SB21}
\]

Conditional variance immediately gives I_R(t)<=Var_t(S_(T_R)). For every t>=0, directional GHS in the nonnegative source gives Var_t(S_R)<=V_R, hence Var_t(Y)<=2V_R. If m(t)=E_t S_R, then

\[
m'(t)=\operatorname{Cov}_t(S_R,S_{T_R})
=\operatorname{Cov}_t(Y,b_t(Y))
\le\sqrt{2V_RI_R(t)}.
\tag{SB22}
\]

Integrating from zero to the hard plus endpoint yields

\[
\boxed{
u_R\le\sqrt2\int_0^\infty\sqrt{I_R(t)}\,dt.
}
\tag{SB23}
\]

Consequently a uniform bound L on the projected Fisher length on the right implies u_R<=sqrt(2)L and tilde d_R<=1+L^2. This is a sufficient route; no uniform length bound is proved.

Each fixed-R integral is finite, with an explicit hard-source tail. Set n=|T_R| and let K count the minus spins on T_R. GKS comparison with isolated positively biased spins gives E_t K<=n e^(-2t). Since K^2<=nK,

\[
I_R(t)\le\operatorname{Var}_t(S_{T_R})
=4\operatorname{Var}_tK
\le4n^2e^{-2t},
\qquad
\int_H^\infty\sqrt{I_R(t)}\,dt\le2ne^{-H}.
\tag{SB24}
\]

The remaining finite interval has bounded score. These estimates justify the endpoint integral but are not scale-uniform. Replacing I_R(t) by the full boundary variance discards exactly the scalar projection that could help at large R.

No FKG or GHS property is asserted for the posterior conditioned on Y=y. Such conditioning includes a quadratic function of S_R and need not preserve ferromagnetic interaction signs. Only GHS in the original nonnegative-source measures mu_t is used in (SB22).

## 7. A conditional strict improvement over canonical infrared scaling

There is a further payoff of (SB5) beyond replacing the entropy hypothesis. Adopt the explicitly listed frozen inputs and standard OS II/massless rigidity theorem used in [pressure-endpoint.md](pressure-endpoint.md). Also use the actual lattice infrared susceptibility bound chi_R<=C R^2, already used in boundary-pressure. Under (SB5), these inputs give

\[
\boxed{
\chi_R=o(R^2),\qquad
m_R^+=o(R^{-1/2}),\qquad
P(h)=o(h^{6/5}),\qquad
M(h)=o(h^{1/5}).
}
\tag{SB25}
\]

These are conditional conclusions, with bounded u_R still unpaid. They give no quantitative positive anomalous exponent.

First (SB3), bounded u_R and the infrared bound give m_R^+<=C R^(-1/2), after a fixed change of radius. The actual pressure inequality BP2, with R=ceil(h^(-2/5)), then gives

\[
P(h)\le h m_R^++\tfrac12h^2\chi_R
\le C h^{6/5}
\quad(h\downarrow0).
\tag{SB26}
\]

The zero-limit corollary of pressure-endpoint now applies at the canonical normalization b_a=a^(5/2): along all real meshes, every fixed mixed Schwartz moment tends to zero. To recover the lattice susceptibility from this statement without a pointwise covariance limit, use the fixed Gaussian g(x)=exp(-|x|^2), at a=1/R. On B_(2R), g(x/R)>=exp(-12). Correlation positivity gives

\[
\begin{aligned}
\operatorname{Var}_{\mu}
 \left(R^{-5/2}\sum_x\sigma_x g(x/R)\right)
&\ge e^{-24}R^{-5}\operatorname{Var}_{\mu}(S_{B_{2R}})\\
&\ge e^{-24}R^{-5}|B_R|\chi_R\\
&\ge c\,\frac{\chi_R}{R^2}.
\end{aligned}
\tag{SB27}
\]

The left side tends to zero by the canonical zero-limit theorem. Hence chi_R=o(R^2). Substituting this improvement in (SB3) proves m_R^+=o(R^(-1/2)). Substituting both improved estimates in BP2, at the same R=ceil(h^(-2/5)), proves P(h)=o(h^(6/5)). Finally convexity and the positive-field identity P'(h)=M(h) give

\[
0\le M(h)\le\frac{P(2h)-P(h)}h
\le\frac{P(2h)}h=o(h^{1/5}).
\tag{SB28}
\]

Equivalently, for the pressure-inverse normalization,

\[
\boxed{
\frac{P^{-1}(a^3)}{a^{5/2}}\longrightarrow\infty.
}
\tag{SB29}
\]

Indeed with b=P^(-1)(a^3), the ratio equals (b^(6/5)/P(b))^(5/6). This forces a divergent correction to the canonical normalization while leaving open whether the correction is a positive power, a slowly varying function or a more complicated behavior. The adopted endpoint argument is essential: GHS and the infrared upper bound alone only give (SB26), without the little-o improvement.

## 8. Scope and next estimate

The established advance is an exact weakening of the sufficient input for pressure noncollapse, with four equivalent formulations: bounded standardized boundary mean, bounded Gaussian-observed scalar entropy, positive Gaussian-observed overlap, and a positive lower quantile for the ordinary wired cluster mass. The hard scalar entropy condition remains sufficient but is stronger than what this argument needs.

The concrete unpaid geometric estimate is (SB15). Its K=0 version is already weaker than controlling a worst-case inner-shell likelihood. A proof may allow typical wired clusters entering the observation region; it only needs a positive probability that their aggregate interior mass remains at the bulk standard-deviation scale. The projected response length (SB23) is a second explicit route, preserving only the boundary information transmitted to the scalar observation.

No bounded-overlap, bounded-entropy or boundary-magnetization exponent theorem for critical Z^3 is claimed. The original fixed-power, full-sequence conformal-limit problem remains open. The direct pressure consequence can be combined with the separately derived dilation/normalization result, but that result is not an input to any calculation here.

## Source ledger

* [boundary-pressure.md](boundary-pressure.md), BP2--BP7 and BP29: the actual field convention, pressure comparison, free-law GHS bound, plus-domain comparison and plus centered-variance estimate.
* [pressure-entropy-criterion.md](pressure-entropy-criterion.md), PE2--PE6 and PE9--PE13: the fixed-bump variance comparison and the consequences of a same-normalization positive lower variance.
* [pressure-record-selection.md](pressure-record-selection.md): actual record-scale selection and its subquadratic source envelope; its additional noncollapse premise can be replaced by (SB5).
* [boundary-entropy-response.md](boundary-entropy-response.md), ER26--ER29: the stronger plus/plus annular criterion used only for comparison of scope.
* [pressure-endpoint.md](pressure-endpoint.md), Sections 1--7: used only in Section 7 for the canonical zero-limit corollary, with its named frozen actual-tangent covariance/mass/rotation inputs and standard OS II/massless Jost--Schroer theorem. Those imports are not required for the finite-model equivalences (SB8)--(SB24). The lattice infrared bound chi_R<=C R^2 is the same actual-model input recorded in boundary-pressure.
* Gaussian-channel entropy/overlap bounds, the exact sign/magnitude decomposition, the Edwards--Sokal conditional-variance calculation and projected-score identities are derived explicitly above. The ordinary Edwards--Sokal coupling, GHS/GKS and ferromagnetic FK boundary monotonicity are the same standard finite-model inputs used in the preceding unit notes.

Only this new note was written by this branch; root status and README, other units and frozen inputs were not modified.
