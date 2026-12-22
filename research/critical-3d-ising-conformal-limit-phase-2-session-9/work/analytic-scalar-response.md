# Analytic scalar response and every fixed mixed-moment coefficient

Date: 2026-10-28 (America/Los_Angeles). Session 9, third exploration batch. Read baseline: `019237b81ace44cb09e2da689831736680094289`.

The complete [ENTRY.md](https://github.com/TheorySwampland/ising-model-cache/blob/019237b81ace44cb09e2da689831736680094289/research/critical-3d-ising-conformal-limit-phase-2-session-9/ENTRY.md) was reread. This is an author derivation extending the concrete scalar response, not a review of the preceding batch.

## 1. Result and inherited-method boundary

The bounded-cylinder scalar response from the second batch extends to an entire family of magnetic sources. Its error is uniform on every fixed complex source compact set, so Cauchy's formula pays every fixed source derivative and every fixed polynomial response, including overlapping tests. At the original variance normalization these errors are $O(R^{-1})$ for every fixed derivative order on all real observation scales.

The general moment input is inherited and stronger than the initially contemplated odd-Walsh spanning-tree argument. Coordinate-oscillation convex comparison already gives Gaussian exponential envelopes for signed spatial sums of fixed local odd observables. It is proved in the frozen [local odd moment comparison, Sections 1--4](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lipschitz-local-odd-moment-comparison.md), and its association-based form is also derived in session 7's [quartic-transfer.md, QT9--QT15](https://github.com/TheorySwampland/ising-model-cache/blob/019237b81ace44cb09e2da689831736680094289/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-transfer.md). Only that sign-space comparison is used from session 7; no soft-spin expansion or universality result is adopted.

The new specialization is the analytic and all-polynomial response of the explicit $P$ and temperature probes, with their correct scalar cores, half factors, and contact errors. The odd-field tightness and exponential-envelope arguments are recorded to justify the mixed-moment passages; they are not claimed as new general theorems.

## 2. Fixed normalization, probes, and concrete records

All expectations are in the prescribed critical free nearest-neighbor, zero-field, unit-coupling Ising state on $\mathbb Z^3$. On a mesh set $\mathcal A$ assume the same original one-bump bound

$$
\Phi_a(f)=b_a\sum_xf(ax)\sigma_x,\qquad
\sup_{a\in\mathcal A,\ a\le a_0}E[\Phi_a(\rho)^2]\le M<\infty,
\tag{PR1}
$$

where $\rho\in C_c^\infty(\mathbb R^3)$ is fixed, nonzero, and nonnegative. Neither $\rho$ nor $b_a$ is changed when the profiles or test lists change. All conclusions apply on the same sufficiently small meshes in $\mathcal A$.

The translated-cube argument (M0a)--(M0c) in the [retained scalar note](https://github.com/TheorySwampland/ising-model-cache/blob/019237b81ace44cb09e2da689831736680094289/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/retained-scalar-response.md) controls every fixed compact region at this normalization. Covering physical space by unit cubes and using the $L^2$ triangle inequality extends it to Schwartz weights: for some fixed $s>3$,

$$
Q_a^+(f):=b_a^2\sum_{x,y}|f(ax)||f(ay)|G(x-y)
\le C_\rho M\,p_s(f)^2,
\tag{PR2}
$$

where one can take

$$
p_s(f)=\max_{|\gamma|\le2}\sup_z
(1+|z|)^s|\partial^\gamma f(z)|.
$$

The derivative terms in this seminorm are convenient for the response estimates; the covariance bound itself needs only its zeroth-order term. The unit-cube sum is finite because $s>3$. Exact integer translations are taken at each fixed $a$, so (PR2) does not rescale $b_a$ or assume unsampled meshes.

Use the precise probes from [scalar-response-counterterms.md](https://github.com/TheorySwampland/ising-model-cache/blob/019237b81ace44cb09e2da689831736680094289/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/scalar-response-counterterms.md). For a fixed real $w\in C_c^2(\mathbb R^3)$, put $w_x=w(ax)$ and

$$
P_w=\sum_xw_xP_x,\qquad
E_w=\sum_{\{u,v\}:u\sim v}\frac{w_u+w_v}{2}\sigma_u\sigma_v,
\qquad S_{a,\kappa}=P_w+\kappa E_w.
\tag{PR3}
$$

Here $P_x=\sum_\alpha(L_\alpha\sigma(x))^2$, with the fixed traceless diagonal operators

$$
L_\alpha=\frac12\sum_iq_i^\alpha(\tau_{e_i}+\tau_{-e_i}).
$$

The scalar $\kappa$ is deterministic and may depend on $a$. Its size is kept explicitly in the error. For subsequential limit statements we assume it is bounded and select a convergent subsequence if necessary.

Set

$$
H_u=\sum_{v\sim u}\sigma_v,\qquad
m_u=\tanh(\beta_c H_u),\qquad q_u=1-m_u^2,
$$

$$
\begin{aligned}
D_w&=\sum_xw_x\left\{
\sum_\alpha(L_\alpha m(x))^2+\frac16\sum_{u\sim x}q_u\right\},\\
h_u^w&=\frac12\sum_{v\sim u}(w_u+w_v)\sigma_v,\qquad
C_{E,w}=\frac12\sum_um_uh_u^w,\\
B&=-2qm-2\sum_\alpha[L_\alpha,q]L_\alpha m,\\
\mathcal C_{a,\kappa}&=D_w+\kappa C_{E,w},\qquad
\mathcal B_\kappa=B+\frac\kappa2qH.
\end{aligned}
\tag{PR4}
$$

The factor $1/2$ in the temperature contribution is the exact average over the two parity decompositions. The $P$ core here is the fully local $D_w$, not $(P_w+D_w)/2$; its field insertion therefore has coefficient one.

For fixed real Schwartz functions $f_1,\ldots,f_n$, write

$$
X_a=(\Phi_a(f_1),\ldots,\Phi_a(f_n)),\qquad
Y_{a,j}=\Psi_a(\mathcal B_\kappa,wf_j),\qquad
\Psi_a(O,g)=b_a\sum_xg(ax)O_x.
\tag{PR5}
$$

The records $B$ and $qH$ are fixed bounded finite-range spin-odd functions. No continuum matching is used in the quantitative statements below.

## 3. Adopted exponential envelopes and their precise use

For a fixed local odd record $O$, define its total half-oscillation

$$
A_O=\sum_z\delta_zO,\qquad
\delta_zO=\frac12\sup_{\sigma_{v\ne z}}
|O(\sigma_z=+1)-O(\sigma_z=-1)|.
\tag{PR6}
$$

The sum is finite. The inherited convex comparison gives

$$
E e^{t\Psi_a(O,g)}
\le\exp\left(\frac{t^2A_O^2}2Q_a^+(g)\right)
\quad(t\in\mathbb R).
\tag{PR7}
$$

Here is the short mechanism, to fix its scope. A finite odd spin function $U$ with coordinate half-oscillation bounds $c_i\ge0$ has increasing odd functions $(L+U)/2$ and $(L-U)/2$, where $L=\sum_ic_i\sigma_i$. Association and spin-flip symmetry give $E e^{tU}\le E e^{tL}$. The original Ising pairing inequality for the nonnegative linear source bounds the latter by $\exp(t^2\operatorname{Var}(L)/2)$. For the spatial sum in (PR7), use $c_y=|b_a|\sum_x|g(ax)|\delta_{y-x}O$. Translation invariance and the $L^2$ triangle inequality bound its linear-majorant variance by $A_O^2Q_a^+(g)$. Finite truncation then gives Schwartz sources. This is the inherited result, not a new Gaussian comparison for nonlinear spin correlations.

More generally, for finitely many fixed odd records $O_j$ and Schwartz tests $g_j$,

$$
E\exp\left(\sum_jt_j\Psi_a(O_j,g_j)\right)
\le\exp\left\{
\frac{C_\rho M}{2}
\left(\sum_j|t_j|A_{O_j}p_s(g_j)\right)^2\right\}.
\tag{PR8}
$$

This proves all fixed $L^p$ bounds and exponential uniform integrability for finite lists. In particular,

$$
\|\Psi_a(O,g)\|_p
\le C\sqrt p\,A_O\sqrt{C_\rho M}\,p_s(g),
\qquad p\ge2.
\tag{PR9}
$$

The Gaussian envelope does not assert a Gaussian law. Exact coefficientwise Gaussian even-moment comparison is also available from the inherited convex-order theorem, but is not inferred here by comparing Taylor coefficients of two moment-generating functions.

The profile-freezing and derivative-removal errors from the preceding batch are finite sums of these odd fields with coefficients of size $O(a)$ and $O(a^2)$, respectively. The same comparison proves their $L^p$ bounds with $C_p a\sqrt M$ and $C_p a^2\sqrt M$. For the analytic estimate below, their $L^2$ bounds combined with (PR8) already suffice.

## 4. Entire response with a uniform complex-source error

For $z\in\mathbb C^n$, define

$$
\begin{aligned}
\mathscr R_{a,\kappa}(z)
={}&\operatorname{Cov}(S_{a,\kappa},e^{z\cdot X_a})
-\operatorname{Cov}(\mathcal C_{a,\kappa},e^{z\cdot X_a})\\
&-\sum_{j=1}^nz_jE[e^{z\cdot X_a}Y_{a,j}].
\end{aligned}
\tag{PR10}
$$

Every function in (PR10) is entire at each fixed mesh. Indeed the source sum has a deterministic finite bound at that mesh because its Schwartz weights are summable, and the scalar scores have finite support. Also $ES_{a,\kappa}=E\mathcal C_{a,\kappa}$ by the exact conditional decompositions.

**Theorem 1.** On the original meshes satisfying (PR1), for every $T\ge0$,

$$
\boxed{
\sup_{\|z\|_1\le T}|\mathscr R_{a,\kappa}(z)|
\le\mathcal E_{a,\kappa}(T),}
\tag{PR11}
$$

where, on sufficiently small meshes,

$$
\mathcal E_{a,\kappa}(T)
=C(1+|\kappa|)
e^{C(T+MT^2)}
\left(Ta\sqrt M+T^2b_a^2a^{-3}\right).
\tag{PR12}
$$

The constant is independent of $a,\kappa,T$. It may depend on the fixed number of sources, $\rho$, a common compact support and $C^2$ bound for $w$, and fixed bounds on the source seminorms $p_s(f_j)$. Thus (PR11) is uniform over bounded families of those profiles and tests. The mesh threshold may depend on the same data and $M$.

### Proof retaining the contact terms

Put

$$
t_u(z)=b_a\sum_jz_jf_j(au).
$$

For the Boolean derivative at the actual configuration,

$$
\partial_u^B e^{z\cdot X_a}
=\frac{\sigma_u}{2}(1-e^{-2\sigma_ut_u})e^{z\cdot X_a}.
\tag{PR13}
$$

Consequently

$$
\left|\partial_u^Be^{z\cdot X_a}
-t_u e^{z\cdot X_a}\right|
\le C|t_u|^2e^{2|t_u|}e^{\operatorname{Re}(z\cdot X_a)}.
\tag{PR14}
$$

The exact conditional identity $E[\xi_uF]=E[q_u\partial_u^BF]$ applies with the same coefficient of the linear innovation as before, since that coefficient is independent of $\sigma_u$. It gives the first-order field response plus the explicit remainder (PR14).

For two distinct neighbors $u,v$ of a star, the sites are nonadjacent. The identity

$$
E[\xi_u\xi_vF]=E[q_uq_v\partial_u^B\partial_v^BF]
$$

and the product form of (PR13) bound the quadratic contact by

$$
C|t_ut_v|e^{2(|t_u|+|t_v|)}
e^{\operatorname{Re}(z\cdot X_a)}.
\tag{PR15}
$$

This includes every overlap of external spin sources with the star. The local quadratic coefficients have total absolute mass at most $3\sum_x|w_x|=O(a^{-3})$; the linear temperature and anisotropy coefficients have the same support count and bounded size, with the explicit factor $1+|\kappa|$.

Since (PR1) and the diagonal covariance terms imply $|b_a|\to0$, we may restrict to $|b_a|\le1$. Thus $|t_u|\le CT$, and (PR8) gives

$$
E e^{\operatorname{Re}(z\cdot X_a)}\le e^{CMT^2}.
$$

Summing (PR14)--(PR15) pays

$$
C(1+|\kappa|)T^2e^{C(T+MT^2)}b_a^2a^{-3}.
\tag{PR16}
$$

The remaining replacement of the exact odd insertion by $\mathcal B_\kappa$ is the same profile freezing and commutator decomposition as in CT10--CT17. Its $L^2$ cost is at most $C(1+|\kappa|)a\sqrt M$, including the smaller $a^2\sqrt M$ derivative term. Cauchy--Schwarz and the bound on $E e^{2\operatorname{Re}(z\cdot X_a)}$ pay

$$
C(1+|\kappa|)Ta\sqrt M\,e^{CMT^2}.
$$

Combining this with (PR16) proves (PR11). No bounded Hessian of the exponential was assumed uniformly over all field values; its growth was paid by the inherited exponential envelope. $\square$

For a bounded real source $z$, division by $Z_a(z)=E e^{z\cdot X_a}\ge1$ also gives

$$
E_{\mu_{a,z}}[S_{a,\kappa}-\mathcal C_{a,\kappa}]
=\sum_jz_jE_{\mu_{a,z}}Y_{a,j}
+O(\mathcal E_{a,\kappa}(T)),
\quad
\frac{d\mu_{a,z}}{d\mu}=\frac{e^{z\cdot X_a}}{Z_a(z)}.
\tag{PR17}
$$

This is a finite slow magnetic-source statement in the original state. No division is made for complex sources, where the partition function may have zeros. Neither formula supplies a uniform neighborhood for a real geometric tilt $e^{tS_{a,\kappa}}$.

## 5. All source derivatives and polynomial responses

For a multiindex $\ell\in\mathbb N^n$, any $r>0$, and every fixed $T\ge0$, the polydisc Cauchy formula gives

$$
\boxed{
\sup_{\|z\|_1\le T}
|\partial_z^\ell\mathscr R_{a,\kappa}(z)|
\le \ell!\,r^{-|\ell|}
\mathcal E_{a,\kappa}(T+nr).}
\tag{PR18}
$$

This controls every fixed coefficient, and also every fixed coefficient differentiated at a nonzero magnetic source. No interchange of an unbounded polynomial with an unsupported limiting operation is used.

At $z=0$, differentiation of the explicit factor $z_j$ in (PR10) yields

$$
\boxed{\begin{aligned}
\operatorname{Cov}(S_{a,\kappa},X_a^\ell)
-\operatorname{Cov}(\mathcal C_{a,\kappa},X_a^\ell)
={}&\sum_j\ell_jE[X_a^{\ell-e_j}Y_{a,j}]
+\varepsilon_{a,\kappa,\ell},\\
|\varepsilon_{a,\kappa,\ell}|
\le{}&\ell!\,r^{-|\ell|}\mathcal E_{a,\kappa}(nr).
\end{aligned}}
\tag{PR19}
$$

Terms with $\ell_j=0$ are omitted. Arbitrary repeated source functions and overlaps of supports are permitted. For a polynomial $F(x)=\sum_\ell c_\ell x^\ell$, the response error is bounded by

$$
\left(\sum_\ell|c_\ell|\ell!r^{-|\ell|}\right)
\mathcal E_{a,\kappa}(nr).
\tag{PR20}
$$

Thus every fixed degree, with bounded coefficients, has a uniform paid response at the same normalization. For example,

$$
\begin{aligned}
\operatorname{Cov}(S_{a,\kappa},\Phi_a(f)\Phi_a(g))
-\operatorname{Cov}(\mathcal C_{a,\kappa},\Phi_a(f)\Phi_a(g))
={}&E[\Phi_a(g)\Psi_a(\mathcal B_\kappa,wf)]\\
&+E[\Phi_a(f)\Psi_a(\mathcal B_\kappa,wg)]
+O((1+|\kappa|)\delta_a),
\end{aligned}
\tag{PR21}
$$

where $\delta_a=a\sqrt M+b_a^2a^{-3}$. Fourth and higher responses have exactly the analogous sum over differentiated external legs; no Wick factorization is imposed on the remaining fields.

At the original positive-reference variance normalization $a=R^{-1}$, $b_R=V_R^{-1/2}$, the previous batch proved $M=1$ and $V_R\ge c_\rho R^4$ from the classical critical lower two-point bound. Consequently

$$
\mathcal E_{R,\kappa}(T)
\le C_T(1+|\kappa|)R^{-1},\qquad
|\varepsilon_{R,\kappa,\ell}|
\le C_\ell(1+|\kappa|)R^{-1}.
\tag{PR22}
$$

These statements hold on all sufficiently large real $R$. For a different M0 normalization, the exact displayed budget applies; convergence requires $(1+|\kappa_a|)\delta_a\to0$. Bounded $\kappa_a$ suffices in the two regimes already paid by the second batch.

## 6. Joint odd-field tangents and mixed-moment passage

Fix finitely many local odd records, for example $\sigma_0,B,qH$. The families of their normalized random tempered distributions are jointly tight under (PR1). Here is the precise standard compactness passage behind that assertion.

Equations (PR2), (PR7) give a common continuous Schwartz seminorm $p_s$ with

$$
\sup_a E|\Psi_a(O,f)|^2\le C_OMp_s(f)^2.
\tag{PR23}
$$

Choose a Hermite Hilbert norm $\|\cdot\|_r$ dominating this seminorm. If $h_k$, $k\in\mathbb N^3$, are the Hermite basis, then for any sufficiently large $t$,

$$
\sum_k(1+|k|)^{-2(r+t)}
E|\Psi_a(O,h_k)|^2
\le C_OM\sum_k(1+|k|)^{-2t}<\infty
\tag{PR24}
$$

uniformly in $a$. This realizes the fields in a common negative Hermite Hilbert space with bounded expected squared norm. Its embedding into a slightly weaker negative Hermite Hilbert space is compact. Markov's inequality on its balls gives tightness, jointly for the finite list, and hence tightness as tempered distributions. This is an application of the moment envelope and standard Hermite compactness, not an identification of the limit.

For any joint subsequence and any fixed finite list of Schwartz tests, (PR8) also gives

$$
\sup_aE\exp\left(T\sum_j|Z_{a,j}|\right)<\infty
\quad\text{for every fixed }T<\infty,
\tag{PR25}
$$

where the $Z_{a,j}$ are the selected smeared odd fields. One can obtain this directly by summing over the finitely many signs of their coordinates. Therefore every fixed mixed polynomial is uniformly integrable, and all its moments pass along the same law-convergent subsequence. The joint Laplace functions converge locally uniformly on complex compacts, together with every derivative. The limiting finite-dimensional law has a moment-generating function near zero and is moment determinate.

These are moment-determinate **subsequential** laws. No uniqueness of the full field family or Gaussianity is inferred.

In particular, take a joint subsequence of the spin and $B,qH$ fields and, if needed, $\kappa_a\to\kappa$. When $\delta_a\to0$, (PR19) implies

$$
\begin{aligned}
\lim_a\{\operatorname{Cov}(S_{a,\kappa_a},X_a^\ell)
-\operatorname{Cov}(\mathcal C_{a,\kappa_a},X_a^\ell)\}
=\sum_j\ell_jE[X^{\ell-e_j}Y_j],
\end{aligned}
\tag{PR26}
$$

where $Y_j$ is the corresponding joint limit of $\Psi_a(\mathcal B_{\kappa_a},wf_j)$. The entire response difference converges to $\sum_jz_jE[e^{z\cdot X}Y_j]$ locally uniformly, and all its derivatives converge.

Neither $S_{a,\kappa}$ nor $\mathcal C_{a,\kappa}$ is included in the tight odd-field vector. Their individual covariances or generating responses may fail to converge. Equation (PR26) is a limit of their **difference**, with that difference explicitly identified by the joint odd fields. This distinction preserves the unresolved scalar-fusion problem.

## 7. Matching and remaining scope

The companion [matched-scalar-response.md](matched-scalar-response.md) applies the separately inherited fixed-local odd projection theorem to $B$ and $qH$. When that theorem is adopted at the stated normalization, it replaces $Y_{a,j}$ by

$$
\left(\lambda_B+\frac\kappa2\lambda_{qH}\right)\Phi_a(wf_j)
$$

with a qualitative vanishing error in the required mixed responses. That matching error has no rate supplied here. The $O(R^{-1})$ theorem (PR22) is kept separate and concerns the explicit $Y$ fields; it must not be assigned to the additional odd-projection step.

The present polynomial theorem tests the scalar response against polynomials and analytic sources of the original spin fields. Its right side naturally contains mixed moments with the explicit odd records. It does **not** assert the same response formula when arbitrary additional composite fields are inserted externally: their Boolean derivatives would generate further local records that must be retained and estimated.

No bound on the retained even scalar response is obtained. No temperature coefficient is selected, no critical-surface differentiability is assumed, and no geometric Ward invariance, non-Gaussian lower amplitude, fixed pure-power normalization, or full conformal limit follows from these results.

## Sources and work record

* [Session 9 retained-scalar-response.md, same baseline](https://github.com/TheorySwampland/ising-model-cache/blob/019237b81ace44cb09e2da689831736680094289/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/retained-scalar-response.md): exact $P$ decomposition, M0 translated cubes, odd records, and variance-normalized rate. Adopted without rerunning its first- or second-batch work.
* [Session 9 scalar-response-counterterms.md, same baseline](https://github.com/TheorySwampland/ising-model-cache/blob/019237b81ace44cb09e2da689831736680094289/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/scalar-response-counterterms.md): complete temperature anchoring, $1/2$ factor, and the combined $\mathcal C,\mathcal B_\kappa$. Read in full.
* [Frozen local odd moment comparison, Sections 1--4](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lipschitz-local-odd-moment-comparison.md): convex, exponential, and all-fixed-moment control of signed local odd fields. Its existing stronger result superseded the proposed new spanning-tree moment proof.
* [Session 7 quartic transfer, Sections 2--4](https://github.com/TheorySwampland/ising-model-cache/blob/019237b81ace44cb09e2da689831736680094289/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-transfer.md): directly read association-based convex comparison and oscillation application. No soft-sign/original-Ising law identification is used.
* The fixed-local odd matching pointer was sent to root from the navigation source record; its primary/source adoption and rate boundary belong to the companion matching note, not to the proof of (PR11).

These author derivations use no numerical fit or independent-review pass. Research edits are confined to session 9.
