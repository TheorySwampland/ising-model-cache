# Actual posterior control under finite coupling deformation

Twenty-third exploration batch for phase-2-session-1. Date: 2026-10-28 (America/Los_Angeles). Starting remote main and preceding own batch: 7650dbc0ddb3a30da3bbbcfeb27668dcecea7990. The repository guide, unit ENTRY.md and direction document were read in full. These are author derivations in a continuing exploration, without an independent audit or literature-priority claim.

The previous forest contraction does not extend with constant one to every original ferromagnetic graph: an exact square already violates both the pinned normalized-correlation comparison and, at sufficiently small positive coupling, the Gaussian posterior covariance budget. Nevertheless its actual-law mechanism survives a finite total coupling deformation after an explicit change of allocation. Combined with the companion even-observable theorem, this gives a positive Gaussian observation window on a cyclic graph for every fixed deformation budget, not merely for a small perturbation.

## 1. The original model, source and deformation

Start with a finite free zero-field ferromagnetic forest on a fixed vertex set. Its couplings are bounded by \(J_*<\infty\). All vertices are available for observation. Keep one fixed nonzero nonnegative source
\[
X=\sum_xw_x\sigma_x,\qquad w_x\ge0.
\]
Increase couplings between arbitrary distinct vertex pairs by \(j_1,\ldots,j_m\ge0\), including pairs not joined by an original edge. Set
\[
S=\sum_{\ell=1}^m j_\ell,\qquad
V(\sigma)=\sum_{\ell=1}^m j_\ell\sigma_{a_\ell}\sigma_{b_\ell},
\qquad Z=E_0 e^{V(\sigma)}.
\tag{DP1}
\]
A subscript \(0\) denotes the forest and a subscript \(1\) the final original pair-Ising graph. Intermediate models are also finite free zero-field ferromagnets. GKS and the elementary upper bound give
\[
1\le Z\le e^S,\qquad
G_{1,xy}\ge G_{0,xy},\qquad
g_{1,x}:=E_1[X\sigma_x]\ge g_{0,x}.
\tag{DP2}
\]
For the partition lower bound, insert the edges sequentially: each ratio is
\(\cosh j+\sinh j\,G_{ab}\ge1\).

For two independent original replicas let \(q_x=\sigma_x\tau_x\), and define for \(i=0,1\)
\[
\begin{gathered}
C_i=E_iX^2,\quad F_i=-\tfrac12\kappa_{4,i}(X),\quad
K_i=G_i\circ G_i,\\
T_i(q)=E_i[XX'\mid q],\quad
M_i(q)=E_i[X^2\mid q],\quad N_i=E_iT_i(q)^2.
\end{gathered}
\tag{DP3}
\]
The source coefficients and the observed coordinates do not change with the deformation. The normalized diagnostic \(\delta_i=F_i/C_i^2\) is not used to replace the fixed-amplitude scaling-limit normalization.

## 2. An exact bounded tilt of the original overlap

Let \(\nu_0,\nu_1\) be the two actual full-overlap laws. The two-replica density gives
\[
\frac{d\nu_1}{d\nu_0}(q)=\frac{H(q)}{Z^2},\qquad
H(q)=E_0[e^{V(\sigma)+V(\tau)}\mid q].
\tag{DP4}
\]
The decisive bound is
\[
\boxed{\qquad 1\le H(q)\le e^{2S},\qquad E_{\nu_0}H=Z^2.\qquad}
\tag{DP5}
\]
This uses the original Ising structure. It is sharper than applying the oscillation of the two-replica energy without conditioning.

Indeed, conditioned on \(q\), the first replica is a free zero-field ferromagnet with doubled couplings within the two overlap sign domains. Every new original edge contributes \(2j_\ell\sigma_a\sigma_b\) when its endpoints have equal overlap signs, and contributes zero otherwise. The ratio of the corresponding conditional partition functions is at least one: sequential insertion gives factors
\(\cosh(2j_\ell)+B_{ab}\sinh(2j_\ell)\ge1\).
The integrand is at most \(e^{2S}\). This proves DP5, including zero couplings and disconnected domains. Equivalently it is the product of the exact EI7 factors along the insertion sequence.

For any real vector \(z\), the function \((z^{\mathsf T}q)^2\) is nonnegative. Hence DP4–DP5 imply the genuine quadratic-form comparison
\[
\boxed{\qquad K_1\preceq \frac{e^{2S}}{Z^2}K_0.\qquad}
\tag{DP6}
\]
This is a density comparison of nonnegative squares, not a conversion of entrywise correlation monotonicity into a signed matrix order.

Let \(u_0\) be the exact full-vertex forest optimizer FC24, and put
\[
u=e^{-S}u_0,\qquad
A_0=C_0^{-2}\sum_xu_{0,x}^2g_{0,x}^4,\qquad
A_1=C_1^{-2}\sum_xu_x^2g_{1,x}^4.
\tag{DP7}
\]
Then
\[
D_uK_1D_u\preceq Z^{-2}I\preceq I.
\]
Moreover, the positive original source and DP2 give
\[
A_1\ge e^{-2S}\left(\frac{C_0}{C_1}\right)^2A_0.
\]
Since \(d\mu_1/d\mu_0=e^V/Z\le e^S/Z\), applying this density bound to \(X^2\) yields \(C_1\le e^SC_0/Z\). Therefore
\[
\boxed{\qquad A_1\ge Z^2e^{-4S}A_0\ge e^{-4S}A_0.\qquad}
\tag{DP8}
\]
Thus a positive signal floor in a forest family survives every uniformly bounded total deformation. This does not assert a forest signal floor for the original critical cubic source.

## 3. The posterior spectral budget survives the same allocation

Consider arbitrary real overlap fields \(h_x\), with any subset of coordinates already pinned. The actual final posterior is the \(H\)-tilt of the forest posterior with the same fields and pins:
\[
\nu_{1,h}(dq)
=\frac{H(q)}{E_{\nu_{0,h}}H}\,\nu_{0,h}(dq).
\tag{DP9}
\]
The expectation in the denominator lies in \([1,e^{2S}]\). Pinned coordinates may be removed from covariance matrices.

The forest FC argument gives
\[
\operatorname{Cov}_{\nu_{0,h}}(D_{u_0}q)\preceq I
\]
for all such fields and pins. For a real vector \(z\), use the forest posterior mean as a trial centering constant in the final variance. Then
\[
\begin{aligned}
\operatorname{Var}_{\nu_{1,h}}(z^{\mathsf T}D_uq)
&\le
\frac{e^{2S}}{E_{\nu_{0,h}}H}\,
\operatorname{Var}_{\nu_{0,h}}(z^{\mathsf T}D_uq)\\
&\le
\frac{\|z\|_2^2}{E_{\nu_{0,h}}H}
\le\|z\|_2^2.
\end{aligned}
\]
Consequently
\[
\boxed{\quad
\operatorname{Cov}_{\nu_{1,h}}(D_uq)\preceq I
\quad\text{under every actual posterior field and pin history}.
\quad}
\tag{DP10}
\]
No pair-Ising representation of the final overlap law is asserted. Its conditional density DP9 is kept exactly.

The normalized-correlation version needed for independent masks also holds. Write \(v_{i,a}=\operatorname{Var}_{\nu_{i,h}}q_a\) on the unpinned coordinates. Density comparison gives
\[
v_{1,a}\ge\frac{v_{0,a}}{E_{\nu_{0,h}}H}.
\]
For the linear form \(\sum_a z_a u_aq_a/\sqrt{v_{1,a}}\), its final variance is at most \(e^{2S}/E_{\nu_{0,h}}H\) times its forest variance. Apply the forest normalized-correlation budget to \(u_0\); the additional factors satisfy
\[
e^{-2S}\frac{v_{0,a}}{v_{1,a}}
\le e^{-2S}E_{\nu_{0,h}}H.
\]
The factors cancel. Thus the final weighted normalized-correlation matrix is bounded by the identity as well.

The conditional Bessel and filtering arguments in FC therefore give, for every full-overlap observable \(f\),
\[
V_f^{\mathrm G}(t)
:=\operatorname{Var}_{1}E_1[f(q)\mid Y(t)]
\le(1-e^{-t})\operatorname{Var}_{1}f,
\qquad Y_a(t)=\sqrt t\,u_aq_a+Z_a.
\tag{DP11}
\]
For the independent reveal mask with probabilities \(su_a^2\), the corresponding bound is \(V_f^{\mathrm E}(s)\le s\operatorname{Var}_{1}f\). These are two separate actual experiments.

## 4. Paying the full even source variance

Put
\[
L_0=e^{2J_*},\qquad
P_S=e^{2S}\prod_{\ell=1}^m
\bigl[1+\sqrt6\,\tanh(2j_\ell)\bigr]^2.
\tag{DP12}
\]
The previous UM4 and EI12 imply, at each insertion with partition ratio \(z_\ell\),
\[
\sqrt{N_{\ell}}
\le \frac{e^{j_\ell}}{z_\ell}
\bigl[1+\sqrt6\,\tanh(2j_\ell)\bigr]\sqrt{N_{\ell-1}}.
\]
The product of these \(z_\ell\) equals \(Z\). The physical positive-current numerator comparison EI16 supplies a matching lower bound. Thus
\[
N_1\le \frac{P_S}{Z^2}N_0,\qquad
F_1\ge \frac{F_0}{Z^2}.
\tag{DP13}
\]
The physical exact identity \(N_i-F_i=\operatorname{Var}_iM_i\) and the forest FT theorem \(N_0\le L_0F_0\) give
\[
\operatorname{Var}_1 M_1
\le\frac{P_SL_0-1}{Z^2}F_0.
\]
Use the forest reverse signal comparison \(F_0/C_0^2\le A_0\), and then DP8 before its last, coarser estimate. The result is
\[
\boxed{\quad
\operatorname{Var}_1(M_1/C_1)\le B_S A_1,\qquad
B_S=\frac{e^{2S}}{Z^2}(P_SL_0-1).
\quad}
\tag{DP14}
\]
All normalizers refer to the specified original models. In particular, the factors \(C_0/C_1\) cancel before a final dimensionless constant is taken.

For a coarse constant depending only on \(S,J_*\), define \(c=2+4\sqrt6\). Since \(\tanh(2j)\le2j\),
\[
P_S\le e^{cS},\qquad
B_S\le e^{2S}(L_0e^{cS}-1)
\le L_0e^{(4+4\sqrt6)S}-1.
\tag{DP15}
\]
Any better source-specific initial certificate \(N_0\le L_XF_0\) can replace \(L_0\) in DP12–DP15. No scalar certificate has been differentiated into an unproved marked inequality.

The same calculation supplies a reverse signal comparison on the final graph, with no smallness condition:
\[
\delta_1\le
\frac{e^{2S}}{Z^2}P_SL_0 A_1
\le L_0e^{(4+4\sqrt6)S}A_1.
\tag{DP16}
\]
Here \(F_1\le N_1\) is sufficient. This is not sharp at \(S=0\), where FC gives the stronger constant one directly. Since the final optimum is at least \(A_1\), DP16 also holds with that optimum.

## 5. A positive actual Gaussian window for every finite budget

The final overlap law is centrally symmetric, and
\[
m_1(q)=M_1(q)/C_1
\]
is even under \(q\mapsto-q\): flipping the second original replica changes \(q\)'s sign and leaves \(X^2\) unchanged. DP10 is precisely the all-field covariance hypothesis of the companion even-observable theorem QP10 in [retained-response-22.md](retained-response-22.md).

Let \(c_*=e^2-e\). That theorem and DP14 give
\[
\boxed{\qquad
\operatorname{Var}_1E_1[m_1(q)\mid Y(t)]
\le c_* B_S t^2e^{-2t}A_1,
\qquad 0\le t\le1.
\qquad}
\tag{DP17}
\]
This is a source-dependent quadratic even-response bound under the actual final cyclic law.

The actual odd linear projection uses DP7 and therefore gives
\[
E_1r_{Y(t)}^2
\ge\frac{t}{1+t/Z^2}A_1
\ge\frac{t}{1+t}A_1,\qquad
r_{Y(t)}=E_1[XX'/C_1\mid Y(t)].
\]
Subtract the actual even response in DP17. Then
\[
\Delta_t^{\mathrm G}
\ge
\left[\frac{t}{1+t/Z^2}
-c_*B_St^2e^{-2t}\right]A_1.
\tag{DP18}
\]
In particular the explicit fixed window
\[
\boxed{\qquad
t_S=\frac1{1+4c_*B_S},\qquad
\delta_1\ge\Delta_t^{\mathrm G}\ge\frac t4A_1
\quad(0<t\le t_S)
\qquad}
\tag{DP19}
\]
holds for every finite \(J_*,S\). The inequality follows from \(t\le1\),
\(1/(1+t)\ge1/2\), and \(c_*B_St\le1/4\).

Unlike the preceding batch's first-order estimate, DP19 requires neither \(e^{2J_*}<2\) nor a small total deformation. The time can be small as a function of these fixed parameters, but it is independent of the number of vertices, graph diameter, number of inserted edges, source support size, and collective covariance.

For example, any of the fixed-degree growing forest families FC32–FC34 with \(A_0\ge a_0>0\) keeps \(A_1\ge e^{-4S}a_0\) under a uniform total deformation bound. This statement permits a growing number of cycles if their total added coupling remains bounded; it does not suppress the actual cyclic output.

## 6. Why the forest comparison cannot simply be reused on a cycle

The following exact calculation identifies a failed stronger route. It does not contradict DP10, whose allocation was explicitly reduced.

Take the original free four-cycle \(1,2,3,4,1\) with a common coupling \(J>0\). Write
\[
\theta=\tanh J,\qquad r=\theta^2,\qquad
c_2=\cosh(2J),\qquad \kappa=\tanh(2J).
\]
The original adjacent correlation and overlap covariance are
\[
G_{12}=\frac{\theta+\theta^3}{1+\theta^4},\qquad
k:=K_{12}=\frac{r(1+r)^2}{(1+r^2)^2}.
\tag{DP20}
\]
Condition on the actual event \(q_3=q_4=+1\). For \((q_1,q_2)=(++),(+-),(-+),(--)\), the unnormalized overlap weights are respectively
\[
c_2^4(1+\kappa^4),\qquad c_2^2,\qquad c_2^2,\qquad c_2^2.
\]
The all-plus domain is the full doubled-coupling square; each other pattern retains exactly two edges without a cycle. Thus the conditional pair weights, after a common division, are \((a,1,1,1)\), where
\[
a=c_2^2(1+\kappa^4)
=\frac{(1+r)^4+16r^2}{(1-r^2)^2}.
\tag{DP21}
\]
Direct evaluation gives
\[
\operatorname{Corr}(q_1,q_2\mid q_3=q_4=+1)
=\frac{a-1}{2(a+1)}
=\frac{r(1+6r+r^2)}
 {1+2r+10r^2+2r^3+r^4}.
\]
Subtracting DP20 yields the exact expression
\[
\boxed{\quad
\operatorname{Corr}(q_1,q_2\mid q_3=q_4=+1)-K_{12}
=
\frac{2r^2(1-6r-6r^2-6r^3+r^4)}
{(1+r^2)^2(1+2r+10r^2+2r^3+r^4)}>0
\quad(0<r\le1/9).
\quad}
\tag{DP22}
\]
For the sign, \(6r+6r^2+6r^3\le6/9+6/81+6/729<1\); the remaining term \(r^4\) is nonnegative. Thus the failure occurs throughout this explicit weak-coupling interval.

It also yields a failure of the unit weighted normalized-correlation budget for some admissible allocations and actual positive-probability reveal histories. Start from the allocation
\[
u^{(0)}=(1/\sqrt{1+k},1/\sqrt{1+k},0,0).
\]
Its original covariance operator norm is exactly one. Give the last two coordinates small positive weights and divide all four weights by the square root of the resulting original operator norm. The allocation is admissible, converges to \(u^{(0)}\), and permits the two conditioning pins with positive probability. The conditional top eigenvalue on the first two coordinates tends to
\((1+\operatorname{Corr})/(1+k)>1\).
Continuity proves the claimed violation for sufficiently small added weights.

There is a raw covariance obstruction as well. For the conditional weights \((a,1,1,1)\), the covariance eigenvalue in the symmetric direction is
\[
\lambda_+=\frac{4(3a+1)}{(a+3)^2}.
\]
Using the rational expression DP21,
\[
\lambda_+-(1+k)=r^2+O(r^3)\qquad(r\downarrow0).
\tag{DP23}
\]
The positive leading coefficient is an exact Taylor statement about the displayed rational functions, so the difference is positive on some nonempty interval of small positive \(r\). The same allocation-continuity argument gives a raw covariance operator exceeding one. Approximating the two pins by sufficiently large positive fields on \(q_3,q_4\) preserves the strict inequality. With positive Gaussian observation weights these fields, and a neighborhood of them, are actual posterior fields reached with positive output probability.

DP22–DP23 disprove a pointwise, constant-one extension of the forest posterior comparison to arbitrary original pair graphs. They do not disprove an averaged quadratic even-response theorem, a larger paid conditional spectral constant, or a physical non-Gaussian lower bound on that graph.

## 7. Provenance and remaining scope

The forest allocation and reverse signal input are FC19–FC25, and the forest arbitrary-field conditional comparison and actual filtering contraction are FC5–FC16, in [retained-response-21.md](retained-response-21.md). Their use here retains the full original source and requires all forest vertices to be available for this particular construction.

The exact conditional tilt and source update are EI7–EI12, and the positive current-numerator inequality is EI16, in [overlap-source-17.md](overlap-source-17.md). The current identity and its external primary-source citation remain those of that manuscript. The universal fourth-moment closure used in DP13 is UM4 of [overlap-moment-21.md](overlap-moment-21.md). The scalar forest bound is FT21–FT22 in [overlap-source-16.md](overlap-source-16.md). These are inherited inputs, not new re-certifications.

The new pieces are the all-posterior bounded-tilt transfer with a common allocation, the simultaneous original signal and full even-variance estimates, the resulting finite-budget cyclic Gaussian theorem, and the exact square obstruction to the unmodified posterior comparison. The quadratic conversion DP17–DP19 uses the companion QP proof developed by the forest-window contributor in the same batch. This is a shared proof development, not an independent review.

The fixed critical cubic model has an extensive total coupling outside any spanning forest. The constants in DP15 and the time DP19 therefore do not remain uniform along its growing boxes. Nor does the argument prove a source signal floor there. Removing this extensive cost requires additional structure of the actual posterior or an averaged source-dependent bound; it cannot be achieved by discarding the normalizer or by declaring cyclic overlap to be a pair tree.

The original fixed pure-power amplitude, convergence along every real lattice spacing, full Schwartz mixed-moment convergence, complete OS requirements and Möbius/SCT covariance remain unchanged and unproved.
