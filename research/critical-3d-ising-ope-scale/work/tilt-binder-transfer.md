# A finite remote response forces an original Binder deficit

Status: a new quantitative implication for the same native Green response. A positive finite-tilt response now transfers to the original variance-normalized fourth cumulant without subtracting a fixed Taylor budget. The proof retains the fourth cumulants of both the near and far sources. It also localizes any resulting Binder floor to fixed, separated macroscopic source regions of positive physical weight. No positive critical lower bound for the finite response is established here.

The target state is always the unperturbed zero-field infinite-volume free nearest-neighbor model at the exact critical coupling. The quadratic tilt is an auxiliary measurement of its response. All coefficients and native exit laws are frozen at the unperturbed state.

## 1. The obstruction to an origin-only comparison

In [quadratic-tilt-response](quadratic-tilt-response.md), write
\[
\langle f\rangle_s=
\frac{\langle f e^{sM^2/2}\rangle_0}{\langle e^{sM^2/2}\rangle_0},
\quad v=\langle M^2\rangle_0,\quad \lambda=sv,
\]
\[
E_s(X,Y)=\langle XY\rangle_0+
\frac{sF_XF_Y}{1-sv}-\langle XY\rangle_s,
\qquad F_X=\langle XM\rangle_0.
\tag{BT1}
\]
For nonnegative linear sources, \(E_s(X,Y)\ge0\) whenever \(sv<1\). The full matrix of \(E_s\) is also positive semidefinite.

It would be useful to bound \(E_s(X,Y)/s\) by a multiple of the single initial mixed defect \(-\kappa_4(X,Y,M,M)\). The exact path calculation in [relative-tilt-obstruction](relative-tilt-obstruction.md) disproves that graph-uniform assertion. The far source can already have a fourth defect that creates a finite mixed response even as the initial particular mixed entry tends to zero. The repair below retains a positive envelope of both sources. Its fourth defect is subsequently compared with the original physical field, rather than being assumed small or discarded.

## 2. A quantitative scalar moment bound

Work first in a finite zero-field ferromagnetic Ising model. For a nonzero nonnegative linear source \(S\), set
\[
V=\langle S^2\rangle_0,\qquad
q(S)=-\kappa_4(S)=3V^2-\langle S^4\rangle_0\ge0.
\]
Then for every integer \(k\ge2\),
\[
\boxed{
0\le (2k-1)!!V^k-\langle S^{2k}\rangle_0
\le \frac{k(k-1)}6(2k-1)!!\,q(S)V^{k-2}.
}
\tag{BT2}
\]
The upper bound may exceed the Gaussian moment; this causes no problem in its later absolutely convergent summation.

### Proof, including the source of the scalar input

The classical Lee–Yang property for nonnegative weighted spin sources and its canonical product are stated in [Newman, *Communications in Mathematical Physics* 41 (1975), Theorem 1 and Proposition 2](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf), [DOI](https://doi.org/10.1007/BF01608542). These are finite-model facts; no limiting CFT or critical exponent enters.

Because \(S\) is bounded, its even moment generating function has exponential order at most one. The nonnegative Gaussian factor allowed in the general canonical product must vanish: on the real axis a positive quadratic exponential would violate \(\langle e^{zS}\rangle\le e^{|z|\|S\|_\infty}\), while every product factor is at least one. Thus
\[
\langle e^{zS}\rangle_0=\prod_j(1+a_jz^2),
\qquad a_j>0,\qquad A:=\sum_j a_j<\infty.
\tag{BT3}
\]
Zeros are counted with multiplicity. Expanding the product and its logarithm gives
\[
V=2A,\qquad q(S)=12\sum_j a_j^2,\qquad
\langle S^{2k}\rangle_0=(2k)!e_k(a_1,a_2,\ldots),
\tag{BT4}
\]
where \(e_k\) is the elementary symmetric sum.

Draw \(k\) independent indices with probabilities \(p_j=a_j/A\). Their probability of being all distinct is
\[
\frac{k!e_k(a)}{A^k}
=\frac{\langle S^{2k}\rangle_0}{(2k-1)!!V^k}.
\]
A union bound over colliding index pairs yields
\[
0\le1-\frac{k!e_k(a)}{A^k}
\le\binom{k}{2}\sum_jp_j^2
=\frac{k(k-1)q(S)}{6V^2}.
\tag{BT5}
\]
This proves (BT2). This auxiliary sampling only proves a coefficient estimate for a scalar entire function; it is not a replacement sampling law for the Ising model.

All formulas used later are moment inequalities with finite-support sources. They pass through free thermodynamic limits directly. There is no need to take a scaling limit of the individual Lee–Yang zeros, or to assert that a bounded-source canonical product describes the eventual continuum field.

## 3. Extract the mixed coefficient before summing the tilt

Let \(X,M\) be nonnegative linear sources, with \(M\not\equiv0\), and fix \(a>0\). Put
\[
S=aX+M,\qquad V=\langle S^2\rangle_0,\qquad q=q(S).
\]
Use a centered Gaussian vector with the same spin covariance matrix only to evaluate the Wick polynomial \(W\). Define
\[
\Delta_n=W(X,X,\underbrace{M,\ldots,M}_{2n})
-\langle X^2M^{2n}\rangle_0,\qquad n\ge1.
\]
Newman's recursive positive-polynomial inequality, stated and sourced in [common-green-response, (C2)](common-green-response.md), implies
\[
W(X_1,\ldots,X_{2k})-\langle X_1\cdots X_{2k}\rangle_0\ge0
\tag{BT6}
\]
for every list of nonnegative linear sources, including overlaps and repetitions. To see the implication, single out \(X_1\), apply the recursion to the product of the other sources, and induct on \(k\). Its sum over choices of the partner of \(X_1\) is exactly the Wick pairing recursion.

It follows that every coefficient in the polynomial
\[
(2n+1)!!\langle(aX+M)^2\rangle_0^{n+1}
-\langle(aX+M)^{2n+2}\rangle_0
\]
is nonnegative. Its \(a^2\) coefficient is
\(\binom{2n+2}{2}\Delta_n\). Comparing this one contribution with the whole scalar polynomial and applying (BT2) gives
\[
\boxed{
0\le\Delta_n
\le\frac{n(2n-1)!!}{6a^2}\,q\,V^{n-1}.
}
\tag{BT7}
\]
The coefficient extraction is essential. Bounding the mixed moment by the entire scalar moment without its binomial factor loses the useful summation constant and power.

## 4. The finite-tilt comparison without an additive error

**Lemma.** With the preceding positive sources and \(S=aX+M\), if \(0<sV<1\), then
\[
\boxed{
0\le\frac{E_s(X,X)}s
\le\frac{q(S)\sqrt{1-sv}}
{12a^2(1-sV)^{3/2}}.
}
\tag{BT8}
\]
Here \(v=\langle M^2\rangle_0\le V\). The source \(S\) is evaluated in the original, untilted law. No fourth-cumulant monotonicity in the coupling is assumed.

### Proof

Write the actual and Gaussian normalizers and numerators as
\[
Z=\langle e^{sM^2/2}\rangle_0,\quad
Z_G=(1-sv)^{-1/2},\quad
N=\langle X^2e^{sM^2/2}\rangle_0,
\]
\[
N_G=Z_G\left[\langle X^2\rangle_0+
\frac{sF_X^2}{1-sv}\right].
\tag{BT9}
\]
Gaussian moment domination gives \(1\le Z\le Z_G\), while \(N\ge0\). The Gaussian expression follows either by completing the square in the joint Gaussian pair \((X,M)\), or by the Wick expansion. Consequently
\[
E_s(X,X)=\frac{N_G-N}{Z_G}
-\frac{N(Z_G-Z)}{ZZ_G}
\le\frac{N_G-N}{Z_G}.
\tag{BT10}
\]
The discarded normalizer correction has the displayed negative sign. It cannot be replaced by a positive error involving the initial covariance.

Termwise use of (BT7), justified for \(sV<1\), yields
\[
\begin{aligned}
0\le N_G-N
&=\sum_{n\ge1}\frac{(s/2)^n}{n!}\Delta_n\\
&\le\frac{q}{6a^2V}
\sum_{n\ge1}\frac{n(2n-1)!!}{2^nn!}(sV)^n\\
&=\frac{sq}{12a^2(1-sV)^{3/2}}.
\end{aligned}
\tag{BT11}
\]
The last step differentiates \((1-x)^{-1/2}=\sum_{n\ge0}(2n-1)!!x^n/(2^nn!)\). Combine (BT10)–(BT11) and the nonnegative diagonal deficit in (BT1). This proves (BT8).

The finite-volume proof has constants independent of volume. At fixed source support and fixed \(s\), bounded tilting and convergence of finite spin moments give the infinite-volume free-state version whenever \(sV<1\). All subsequent source rescalings are made after this thermodynamic limit.

## 5. Apply the lemma to the prescribed native exit response

For each near cell \(\tau\), keep exactly the sources \(U_\tau,U_{{\rm out},\tau}\) of (Q12), with the same \(M=M_R\). Both have initial gain one. Let
\[
\mathcal T_{\lambda,\tau}
=-\frac1s\left[
\langle(U_\tau-U_{{\rm out},\tau})U_\tau\rangle_s
-\langle(U_\tau-U_{{\rm out},\tau})U_\tau\rangle_0
\right],\qquad s=\lambda/v.
\tag{BT12}
\]
The zero initial gain of their difference gives
\[
s\mathcal T_{\lambda,\tau}
=E_s(U_\tau,U_\tau)-E_s(U_{{\rm out},\tau},U_\tau)
\le E_s(U_\tau,U_\tau).
\tag{BT13}
\]
The last step uses entrywise nonnegativity of \(E_s\) for the two positive sources. This step is why no coefficientwise domination of the surface-supported exit source by a volume envelope is needed.

The same positive-source bounds in (Q4) put each of these two deficits in \([0,s/(1-\lambda)]\). Hence \(|\mathcal T_{\lambda,\tau}|\le(1-\lambda)^{-1}\). A positive averaged floor cannot be produced by unbounded values on a vanishing proportion of starting cells.

For dimensional clarity set
\[
A_\tau=\sqrt v\,U_\tau,\qquad
B=M/\sqrt v,\qquad
S_\tau=\alpha A_\tau+B,\qquad\alpha>0.
\]
Then \(\operatorname{Var}B=\langle A_\tau B\rangle=1\). Apply (BT8) with \(X=U_\tau\) and \(a=\alpha v\), so its dimensional envelope is \(\sqrt vS_\tau\). If \(\lambda\operatorname{Var}S_\tau<1\), the exact consequence is
\[
\boxed{
(\mathcal T_{\lambda,\tau})_+
\le
\frac{\sqrt{1-\lambda}}
{12\alpha^2(1-\lambda\operatorname{Var}S_\tau)^{3/2}}
\bigl[-\kappa_4(S_\tau)\bigr].
}
\tag{BT14}
\]
The right side is nonnegative, so taking the positive part on the left is legitimate. A negative response is not turned into evidence for a gap.

## 6. Pay the original physical normalization

Use the inherited critical SQ geometry of [critical-scale-weight](critical-scale-weight.md). Write \(r=\rho R\), absorbing the fixed comparability of the near parent side and \(R\) into constants. The fixed smooth outer envelope \(g\ge0\) has a positive plateau on the entire near parent and far support. Define
\[
X_R(g)=\sum_xR^{-3}g(x/R)\sigma_x,\quad
V_g=\langle X_R(g)^2\rangle,\quad
Z_R(g)=X_R(g)/\sqrt{V_g},\quad
B_R(g)=-\kappa_4(Z_R(g)).
\]
The already adopted SQ bounds give, uniformly across cells,
\[
F_x\asymp h_R,\quad v\asymp h_R,\quad V_g\asymp h_R,
\quad\chi(CR)\le C'R^3h_R
\tag{BT15}
\]
for the fixed windows inside the record margins. The last estimate is the same susceptibility budget used for the broad-source variance; if necessary shrink the fixed geometric scale inside its SQ record so the required cutoff lies within that record. No extra past-scale exponent is used.

Since \(U_\tau=r^{-3}\sum_{x\in\tau}\sigma_x/F_x\),
\[
\operatorname{Var}A_\tau
\le\frac{C}{r^6h_R}\sum_{x,y\in\tau}G(x-y)
\le\frac{C\chi(Cr)}{r^3h_R}
\le C_0\rho^{-3}.
\tag{BT16}
\]
Enlarge \(C_0\) to be at least one. Choose once and for all
\[
\alpha=c_0\rho^{9/4},\qquad
0<c_0\le\min\{1/2,1/(2\sqrt{C_0})\}.
\tag{BT17}
\]
Then, for \(0<\rho\le1\),
\[
\operatorname{Var}S_\tau
=1+2\alpha+\alpha^2\operatorname{Var}A_\tau\le9/4.
\tag{BT18}
\]
Thus any fixed \(0<\lambda\le1/4\) leaves \(1-\lambda\operatorname{Var}S_\tau\ge7/16\), uniformly in \(R,\rho,\tau\).

It remains to compare \(-\kappa_4(S_\tau)\), not its variance, with the physical fourth cumulant. For \(k=0,1,2,3,4\), let
\[
Q_{k,\tau}=-\kappa_4(
\underbrace{A_\tau,\ldots,A_\tau}_{k},
\underbrace{B,\ldots,B}_{4-k})\ge0.
\]
The sign is the entrywise Lebowitz inequality extended by positive multilinearity. Let the bar denote the uniform average over all cells in the near parent. The coefficient comparison gives
\[
\overline Q_0\le C B_R(g),\qquad
\overline Q_k\le C\rho^{-3(k-1)}B_R(g)
\quad(1\le k\le4).
\tag{BT19}
\]
To verify its power, before multiplying the gain factors the averaged array of \(k\) near labels is
\[
\frac1m\sum_\tau r^{-3k}
\prod_{j=1}^k{\bf1}_{\{x_j\in\tau\}}
=\frac{{\bf1}_{\{x_1,\ldots,x_k\text{ in one cell}\}}}
{|A_R|r^{3(k-1)}}
\le C\rho^{-3(k-1)}R^{-3k}.
\tag{BT20}
\]
Each near normalized factor \(\sqrt v/F_x\) and each far normalization \(v^{-1/2}\) contributes at most \(Ch_R^{-1/2}\). The far coefficients are at most \(CR^{-3}\). Hence every fourfold coefficient is bounded by \(C\rho^{-3(k-1)}R^{-12}h_R^{-2}\). The positive plateau and \(V_g\asymp h_R\) give the corresponding lower coefficient in \(-\kappa_4(Z_R(g))\). Multiplying by the nonnegative pointwise fourth defect proves (BT19), including repeated labels. The \(k=0\) case has no near-cell factor.

Expand the fourth cumulant of \(S_\tau\), retain all five nonnegative terms, and use (BT19):
\[
\begin{aligned}
\alpha^{-2}\overline{[-\kappa_4(S_\tau)]}
&\le C B_R(g)
\left[\alpha^{-2}+4\alpha^{-1}+6\rho^{-3}
+4\alpha\rho^{-6}+\alpha^2\rho^{-9}\right]\\
&\le C_*\rho^{-9/2}B_R(g).
\end{aligned}
\tag{BT21}
\]
The choice (BT17) balances the far-only and four-near terms. There is no assertion that the resulting power is optimal.

Combining (BT14), (BT18), and (BT21) proves the main estimate:
\[
\boxed{
B_R(g)\ge c_*\rho^{9/2}
\overline{(\mathcal T_{\lambda,\tau}(\rho R,R))_+},
\qquad 0<\lambda\le1/4.
}
\tag{BT22}
\]
The constant is independent of \(R\), \(\rho\) in the admitted dyadic range, and \(\lambda\) in this interval; it may depend on the fixed shapes and inherited SQ comparison constants. The estimate holds at all sufficiently large admitted lattice scales. The source variance \(v\) only chooses the tilt parameter. The left side uses the original fixed smooth outer-envelope variance.

Unlike the previous Taylor transfer, (BT22) contains no additive \(O(\lambda)\) threshold. It is a one-sided comparison with a physical fourth cumulant that includes the remote contribution. It is not a relative comparison with the initial single \(2+2\) mixed entry, and it does not establish (C20).

## 7. A Binder floor localizes to fixed separated configurations

This step explains why the physical conclusion in (BT22) cannot hide in a vanishing near-pair window. It also avoids assuming any regularity of an eventual continuum four-point function.

Suppose \(B_R(g)\ge b_*>0\) on an unbounded subsequence of the same records. Let \(g_R(x)=R^{-3}g(x/R)\) and
\[
Q(x,y,a,b)=-\kappa_4(\sigma_x,\sigma_y,\sigma_a,\sigma_b)\ge0.
\]
GKS and the identity-subtracted decomposition imply
\[
Q(x,y,a,b)\le G(x-a)G(y-b)+G(x-b)G(y-a).
\tag{BT23}
\]
For every \(x\) in the envelope support, the broad coefficient and susceptibility bound in (BT15) give
\[
F_g(x):=\sum_a g_R(a)G(x-a)\le C h_R.
\]
Thus the contribution with one specified pair satisfying \(|x-y|_\infty<dR\) obeys
\[
\begin{aligned}
\frac1{V_g^2}
\sum_{|x-y|_\infty<dR}\sum_{a,b}
 g_R(x)g_R(y)g_R(a)g_R(b)Q(x,y,a,b)
&\le \frac2{V_g^2}
\sum_{|x-y|_\infty<dR}g_R(x)g_R(y)F_g(x)F_g(y)\\
&\le C(d^3+R^{-3}).
\end{aligned}
\tag{BT24}
\]
The same bound applies to all six label pairs by symmetry. Choose one fixed small \(d>0\), then let \(R\) grow. Fully separated quadruples retain at least \(b_*/2\) of the normalized deficit.

Choose a finite nonnegative smooth partition of the outer profile, \(g=\sum_jg_j\), with each support diameter less than \(d/8\). Call a tuple bad if some two supports have distance less than \(d/2\). Any two labels in those supports then have distance less than \(3dR/4\), so the bad tuple contributes only to a window already bounded in (BT24). The same fixed choice of \(d\) therefore leaves a positive part of the deficit in tuples of four mutually separated supports. Positive multilinearity and a finite pigeonhole argument choose one fixed tuple \((g_1,g_2,g_3,g_4)\) and an unbounded subsequence with
\[
-\kappa_4(X_R(g_1),X_R(g_2),X_R(g_3),X_R(g_4))
\ge c_*'V_g^2.
\tag{BT25}
\]
All supports are now fixed in rescaled coordinates. SQ comparison gives a lower bound for the crossed Wick quantity
\[
W_R=\langle X_R(g_1)X_R(g_3)\rangle
      \langle X_R(g_2)X_R(g_4)\rangle
+\langle X_R(g_1)X_R(g_4)\rangle
      \langle X_R(g_2)X_R(g_3)\rangle
\ge c V_g^2.
\]
For its upper bound, \(0\le g_i\le g\) and \(G\ge0\) imply each crossed covariance is at most \(V_g\), hence \(W_R\le2V_g^2\). No additional short-distance two-point estimate is needed.
Consequently there is one fixed \(\epsilon>0\) such that
\[
\boxed{
\operatorname{Cov}(X_R(g_1)X_R(g_2),X_R(g_3)X_R(g_4))
\le(1-\epsilon)W_R,
\qquad W_R/V_g^2\ge c>0.
}
\tag{BT26}
\]
The same-pair identity contribution has been subtracted in this covariance. The configuration has fixed positive separation ratios, and the inequality holds along infinitely many scales. Its ratio is selected once by the finite localization; it is not a claim about every prescribed arbitrarily small fusion ratio or about the original particular \(2+2\) window.

The averaged statement also gives a pointwise subset of positive physical weight. On these four fixed supports, weight each ordered quadruple by its source coefficient product times its crossed Wick value. Since \(0\le Q\le W\) pointwise and its weighted mean deficit is at least \(\epsilon\), the set \(Q/W\ge\epsilon/2\) carries at least \(\epsilon W_R/2\) of Wick weight. After division by \(V_g^2\), this is bounded below by a positive constant. Thus a small pointwise denominator or a set of disappearing normalized weight cannot account for (BT26).

By the inherited tightness and fourth-moment convergence, already the Binder floor in (BT22) gives a non-Gaussian subsequential limit of the original variance-normalized magnetization field. Equations (BT24)–(BT26) additionally exhibit the required physical, fixed-configuration interpretation of that conditional conclusion.

## 8. The exact remaining estimate and the temperature boundary

The selected sufficient lower bound after this advance is
\[
\boxed{
\overline{(\mathcal T_{\lambda,\tau}(\rho R,R))_+}\ge\epsilon_0>0
\quad\text{on infinitely many critical SQ radii},
}
\tag{BT27}
\]
for one fixed admitted \(\rho>0\) and one fixed \(0<\lambda\le1/4\). This is a lower bound in the original native exit geometry and the same frozen remote readout. It has not been proved. A positive average without the positive part is a stronger sufficient condition. The earlier derivative estimate (C20) also remains unproved; (BT27) is a new finite-step sufficient test for the final goal, not an asserted equivalence with (C20).

The exact positive transport and the ordinary-field mixture are tested in [tilt-transport](tilt-transport.md) and [field-mixture-response](field-mixture-response.md). Their positive square terms do not supply a sign for the native mixed response. The relative path obstruction explains why the far defect had to be kept in (BT21).

All algebraic inequalities through (BT14) hold at other temperatures. Exact criticality enters in (BT15)–(BT21): unbounded SQ windows make the near gains, far variance, and physical outer variance comparable at every selected scale. At fixed \(\beta<\beta_c\) and \(R\gg\xi_\beta\), the inverse-gain coefficients in \(U\) can grow exponentially, and these uniform coefficient and variance budgets fail. The already proved physical Wick weight is exponentially small. The finite-path obstruction displays this failure explicitly. Near-critical behavior at \(r,R\ll\xi_\beta\) is allowed; no ordered state is used.

The order of limits is unchanged: first a free thermodynamic limit at fixed lattice parameters and finite sources; then fix \(\rho\) and \(\lambda\); then take unbounded critical SQ radii. The radius used in (BT24) is chosen after a proposed uniform Binder floor and before taking its subsequence. No \(\rho\downarrow0\), \(\lambda\uparrow1\), numerical conformal input, or preexisting limiting CFT is used.

The near fusion comparison keeps \(M_R\) fixed. Dilating both lengths changes that readout. Neither (BT22) nor (BT27) compares these two readouts or proves an arbitrarily long strict iteration. The inherited finite dilation-chain weight statement remains the only such replication input.

## Verification

[verify_tilt_binder.py](../script/verify_tilt_binder.py) independently sums the actual twelve-spin Ising law. It checks the scalar moment bound through order twelve, every mixed Gaussian-deficit coefficient at the tested orders, the coefficient extraction, and the finite-tilt bound with certified rational endpoints for the nonrational tilt parameter. It also checks the original native exit coefficients and the one-sided reduction (BT13). The all-order summation, critical coefficient comparison, and fixed-configuration extraction are proved above; finite enumeration does not replace them.
