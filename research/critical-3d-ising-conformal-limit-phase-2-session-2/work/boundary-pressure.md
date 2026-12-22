# Boundary information, bulk fluctuations, and the pressure payment

2026-10-27. Phase 2, session 2. Exploration by `/root/ym_public_status`.

**Status.** The proposed three-dimensional estimate
\[
 m_R^+\le C\sqrt{\chi_R/R^3}
 \tag{BP0}
\]
is not proved here. This note obtains an exact sufficient criterion involving only the relative entropy of a single block sum, proves the resulting pressure implication, and derives a fixed-field screening estimate from the frozen finite-backbone comparison. It also identifies precisely why the available GHS, FK, and critical Simon–Lieb inputs do not supply BP0. No new hypothesis is presented as an established property of critical \(\mathbb Z^3\).

The scalar entropy criterion is weaker than requiring bounded relative entropy of the entire interior spin configuration. Even its logarithmic version remains an additional input. The full conformal scaling-limit problem remains **OPEN**.

## 1. Model and the exact payment being sought

Throughout, \(\mu=\mu_{\beta_c}^{\mathrm f}\) is the prescribed infinite-volume free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\). Set
\[
 B_R=[-R,R]^3\cap\mathbb Z^3,\qquad
 G(x)=\mu(\sigma_0\sigma_x),\qquad
 \chi_R=\sum_{x\in B_R}G(x),
\]
\[
 m_R^+=\langle\sigma_0\rangle_{B_R,\beta_c,0}^{+},\qquad
 M(h)=\langle\sigma_0\rangle_{\beta_c,h},\qquad
 P(h)=p(h)-p(0).
 \tag{BP1}
\]
The field \(h\) is the coefficient of \(\sum_x\sigma_x\) in the exponential. Every original nearest-neighbor edge crossing a plus-box boundary is retained as the corresponding nonnegative field on its inside endpoint.

The center-spin GHS comparison proved in [source-growth.md](source-growth.md), SG27–28, is
\[
 M(h)\le m_R^+(h)\le m_R^++h\chi_R,
 \qquad
 P(h)\le h m_R^++\frac{h^2}{2}\chi_R
 \quad(h\ge0).
 \tag{BP2}
\]
There is no assumption about a critical exponent in this comparison. A bounded normalized block variance pays the quadratic term. The first term still requires quantitative control of the actual plus-boundary mean at a comparable radius.

The primary literature check is consistent with this being a substantial obstacle. In [EGPS, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), immediately after Theorem 1.12, even a polynomial upper bound for the three-dimensional wired one-arm probability is listed as open. Edwards–Sokal identifies that wired probability with \(m_R^+\). A bound BP0, including any fixed logarithmic loss, combined with \(\chi_R\le CR^2\), would give such an upper bound. This observation is a check on the strength of the desired estimate, not a proof that it cannot be established.

## 2. A scalar relative-entropy bridge

For an integer \(R\ge1\), let
\[
 A_R=B_R,\quad \Lambda_R=B_{2R},\quad
 S_R=\sum_{x\in A_R}\sigma_x,\quad
 N_R=|A_R|,\quad V_R=\operatorname{Var}_{\mu}(S_R).
\]
Let \(\nu_R\) be the plus-boundary law on \(\Lambda_R\), restricted to \(A_R\). Define two relative entropies, with natural logarithms:
\[
 d_R=D\!\left(\mathcal L_{\nu_R}(S_R)\,
                     \middle\|\,\mathcal L_{\mu}(S_R)\right),
 \qquad
 D_R=D(\nu_R\|\mu|_{A_R}).
 \tag{BP3}
\]
All measures here are finite and have full spin support, so both entropies are finite. Data processing gives \(d_R\le D_R\).

### Theorem BP-A

For every integer \(R\ge1\),
\[
 \boxed{\quad
 (m_{3R}^{+})^2
 \le \frac{2V_Rd_R}{N_R^2}
 \le \frac{2d_R\chi_{2R}}{N_R}.
 \quad}
 \tag{BP4}
\]
In particular, a uniform upper bound on \(d_R\), rather than on \(D_R\), is sufficient for BP0 after changing geometric constants.

**Proof.** First, the zero-field free law has the Gaussian moment-generating-function upper bound
\[
 \log\mu(e^{tS_R})\le\frac{t^2V_R}{2}
 \qquad(t\in\mathbb R).
 \tag{BP5}
\]
For completeness, work first in any finite free box containing \(A_R\). If \(F(t)=\log\langle e^{tS_R}\rangle\), spin-flip symmetry gives \(F'(0)=0\), while directional GHS gives \(F'''(t)\le0\) for \(t\ge0\): the direction is nonnegative at every site. Thus \(F''(t)\le F''(0)\). Integrating twice proves the assertion for \(t\ge0\), and symmetry proves it for negative \(t\). Free exhaustion transfers both the finite block moment-generating function and its variance, proving BP5 in \(\mu\).

The entropy variational inequality, applied to the scalar variable \(S_R\), gives, for every \(t>0\),
\[
 t\nu_R(S_R)
 \le d_R+\log\mu(e^{tS_R})
 \le d_R+\frac{t^2V_R}{2}.
\]
Optimizing in \(t\), or taking a limit if the entropy is zero, gives
\[
 [\nu_R(S_R)]^2\le2V_Rd_R.
 \tag{BP6}
\]
This step needs no concentration inequality for the plus law.

For each \(x\in B_R\), the domain inclusion
\(B_{2R}\subset x+B_{3R}\) and plus-boundary domain monotonicity give
\[
 \nu_R(\sigma_x)
 =\langle\sigma_x\rangle_{B_{2R}}^+
 \ge\langle\sigma_x\rangle_{x+B_{3R}}^+
 =m_{3R}^+.
\]
Consequently, \(\nu_R(S_R)\ge N_Rm_{3R}^+\). Finally, positivity and translation invariance imply
\[
 V_R=\sum_{x,y\in B_R}G(y-x)
 \le N_R\chi_{2R}.
 \tag{BP7}
\]
Combining these statements proves BP4. \(\square\)

The argument works in any dimension with the corresponding volume. It therefore does not surreptitiously use a three-dimensional hyperscaling statement.

### A weighted version

For weights \(w_x\ge0\) supported on \(B_R\), the same proof gives
\[
 (m_{3R}^+)^2\Big(\sum_xw_x\Big)^2
 \le2D_R\sum_{x,y}w_xG(x-y)w_y.
 \tag{BP8}
\]
One can instead use the relative entropy of the scalar \(\sum_xw_x\sigma_x\) on the right. Thus optimized positive averaging weights are permitted. A bound on the unweighted scalar entropy \(d_R\) alone is not asserted to control the entropies of all weighted sums.

## 3. What can actually be proved about this entropy

The scalar entropy has an exact boundary-conditioning interpretation. Let
\[
 T_R=\partial_{\mathrm{ext}}B_{2R},\qquad
 E_R=\{\sigma_y=+1\text{ for all }y\in T_R\}.
\]
For nearest-neighbor interactions, the DLR Markov property implies
\[
 \nu_R=\mathcal L_\mu(\sigma|_{B_R}\mid E_R).
 \tag{BP9}
\]
Only the finite exterior neighbor layer is conditioned. No claim is made about conditioning the entire infinite exterior to an event of probability zero.

Write \(q_R(s)=\mu(E_R\mid S_R=s)\) and \(p_R=\mu(E_R)\). The scalar likelihood ratio and entropy are exactly
\[
 \frac{d\mathcal L_{\nu_R}(S_R)}{d\mathcal L_\mu(S_R)}(s)
       =\frac{q_R(s)}{p_R},
 \qquad
 d_R=\nu_R\!\left[\log\frac{q_R(S_R)}{p_R}\right].
 \tag{BP10}
\]
Since \(q_R\le1\), and since FKG and spin-flip symmetry give
\(p_R\ge2^{-|T_R|}\), we obtain the unconditional bound
\[
 \boxed{\quad
 0\le d_R\le D_R\le-\log p_R
       \le |T_R|\log2
       =6(4R+1)^2\log2.
 \quad}
 \tag{BP11}
\]
For the full entropy, the same calculation uses
\(\mu(E_R\mid\sigma|_{B_R})\) in place of \(q_R\). Equivalently, BP11 follows by data processing from the entropy of \(\mu(\cdot\mid E_R)\) relative to \(\mu\).

This is a surface-order bound, not the required bounded or logarithmic estimate. In BP4 it gives only
\[
 (m_{3R}^+)^2\le C\frac{\chi_{2R}}R,
 \tag{BP12}
\]
which is vacuous at large scales under the infrared upper bound \(\chi_R\le CR^2\).

The exact missing sufficient inequality can be written without reference to the entire spin law:
\[
 \boxed{\quad
 \sup_R\sum_s\mu(S_R=s)\frac{q_R(s)}{p_R}
                    \log\frac{q_R(s)}{p_R}<\infty.
 \quad}
 \tag{BP13}
\]
This bounds how much information about the rare all-plus boundary event is retained by the interior block sum. It is a sufficient condition, not an equivalence to BP0. Requiring a uniform \(L^q\) bound on the likelihood ratio, for one \(q>1\), is a stronger sufficient condition: if
\[
 \mu\!\left[\left(\frac{q_R(S_R)}{p_R}\right)^q\right]\le C_q,
\]
then Jensen under the conditioned law gives
\(d_R\le\log C_q/(q-1)\).

A usual mutual-information bound averaged over boundary configurations would not pay BP13. The boundary configuration in BP9 is the specific all-plus configuration, whose probability can be exponentially small in the surface area; an average estimate does not bound its individual conditional law.

## 4. Exact consequences for pressure and normalization

Let \(b_R>0\) be any proposed mesh normalization at mesh \(a=1/R\), and define
\[
 Q_R=R^3b_R^2\chi_R.
 \tag{BP14}
\]
Take \(r=\lfloor R/3\rfloor\), \(R\ge6\). Monotonicity gives
\(m_R^+\le m_{3r}^+\), while \(\chi_{2r}\le\chi_R\) and
\(N_r\ge cR^3\). Therefore BP2 and BP4 imply
\[
 \boxed{\quad
 R^3P(b_R)
 \le C\sqrt{d_rQ_R}+\frac12Q_R.
 \quad}
 \tag{BP15}
\]
This is a direct interface to the arbitrary-source theorem in [source-growth.md](source-growth.md). In particular,
\[
 \sup_RQ_R<\infty,\qquad \sup_Rd_R<\infty
 \quad\Longrightarrow\quad
 \sup_RR^3P(b_R)<\infty.
 \tag{BP16}
\]
The latter bound pays the uniform spatial-source estimate needed there. More generally, boundedness of both \(Q_R\) and \(d_{\lfloor R/3\rfloor}Q_R\) suffices. There is no exchange of a thermodynamic limit with a scaling limit in BP15.

A logarithmic entropy loss gives a correspondingly explicit loss. If
\(d_R\le C(\log(2+R))^\kappa\) and \(Q_R\le C\), then
\[
 R^3P(b_R)\le C\bigl[1+(\log(2+R))^{\kappa/2}\bigr].
 \tag{BP17}
\]
For \(\kappa>0\), this alone is not a uniform bound at the fixed normalization. Dividing the field normalization by the divergent logarithmic factor can destroy a nonzero variance limit; it cannot be treated as a harmless normalization change in the original pure-power problem.

There is also a useful power calculation. Suppose, as additional hypotheses,
\[
 \chi_R\le CR^\gamma,\qquad d_R\le CR^\alpha,
 \qquad 0\le\alpha<3-\gamma,
 \tag{BP18}
\]
and put \(\delta=(3-\gamma-\alpha)/2>0\). BP4 gives
\(m_R^+\le CR^{-\delta}\). Substitution in BP2 and the choice
\(R\asymp h^{-1/(\delta+\gamma)}\) give, for small \(h>0\),
\[
 P(h)\le C h^{\,1+\delta/(\delta+\gamma)}
       =C h^{(6-2\alpha)/(3+\gamma-\alpha)}.
 \tag{BP19}
\]
For the desired covariance power \(\gamma=3-2\Delta\), bounded entropy
\((\alpha=0)\) gives exactly
\[
 m_R^+\le CR^{-\Delta},\qquad
 P(h)\le C h^{3/(3-\Delta)}.
 \tag{BP20}
\]
With only the infrared value \(\gamma=2\), any entropy bound
\(d_R\le CR^\alpha\) with \(\alpha<1\) would already imply a positive power for \(m_R^+\). Bounded entropy would give the endpoint pressure upper bound \(P(h)\le Ch^{6/5}\). Neither statement proves a nonzero field at normalization \(a^{5/2}\), nor supplies an exponent strictly inside the interval required by the original problem.

## 5. A fixed-field screening estimate that is available

The frozen prior note [FWB040](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/field-driven-wired-boundary-rate.md), Sections 2–6, proves a finite comparison with the ghost-last first-hit physical backbone retained in the same finite graph. Its two inputs, in the present notation, are
\[
 m_{G,h+b}(0)-m_{G,h}(0)
 \le\Psi_{G,h}(S)\max_{y\in\partial_G^{\mathrm{ext}}S}m_{G,h+b}(y),
 \tag{BP21}
\]
\[
 \Psi_{G,h}(S)=
 \sum_{\substack{x\in S,y\notin S\\xy\in E(G)}}
       J_{xy}K_{G,h}^{S}(0,x),
 \qquad
 \sum_xK_{G,h}(0,x)\le128\frac{M(h)}h
 \quad(0<h\le1).
 \tag{BP22}
\]
Here \(b\ge0\) vanishes in \(S\), \(K^S\) restricts first-hit physical paths in the same graph to stay in \(S\), and \(K^S\le K\) merely restricts paths. No physical-volume monotonicity of the backbone kernel is assumed. FWB040 gives the complete first-exit, last-edge odd/even-current proof of BP21. Its proof of BP22 appends an immediate ghost edge to each first-hit path; its normalized weight is at least \(2^{-6}\tanh h\). The paths so extended form a disjoint subfamily of magnetization backbones, which yields the displayed mass bound. The finite derivation, rather than a higher-dimensional magnetization theorem, is what is used here.

### Theorem BP-B

There is a model-dependent \(c>0\) such that, for all integer \(R\ge1\) and \(0<h\le1\),
\[
 \boxed{\quad
 m_R^+\le2M(h)+2\exp\!\left[-cR\frac{h}{M(h)}\right].
 \quad}
 \tag{BP23}
\]
Consequently,
\[
 m_R^+\le
 \inf_{0<h\le1}
 \left\{2M(h)+2e^{-cRh/M(h)}\right\}.
 \tag{BP24}
\]
This conclusion has no unproved power-law premise. It is a consequence of the cited frozen finite lemma, and is not a claim of novelty for the underlying backbone method.

**Proof.** Set \(C_0=768\beta_c\) and
\[
 L=L(h)=\left\lceil2C_0\frac{M(h)}h\right\rceil.
\]
For \(R\ge L\), evaluate all kernels in the single original graph \(G=B_R\), at uniform field \(h\). Summing the boundary fluxes of \(B_j\), \(0\le j<L\), counts each inner endpoint at most six times. BP22 gives
\[
 \sum_{j=0}^{L-1}\Psi_{B_R,h}(B_j)
       \le6\beta_c\sum_xK_{B_R,h}(0,x)
       \le C_0\frac{M(h)}h.
\]
For some \(j<L\), therefore, \(\Psi_{B_R,h}(B_j)\le1/2\). The original plus-boundary increment vanishes on this \(B_j\). Every exit vertex lies in \(B_L\), so its translate of \(B_{R-L}\) lies in \(B_R\). Plus-domain comparison, BP21, and free-domain comparison for physical spin means give
\[
 m_R^+(h)\le M(h)+\tfrac12m_{R-L}^+(h).
 \tag{BP25}
\]
Iterating at the same field, and bounding the last mean by 1, gives
\[
 m_R^+(h)\le2M(h)+2^{-\lfloor R/L\rfloor}.
 \tag{BP26}
\]
Since \(M(h)\ge\tanh h\ge h/2\) for \(0<h\le1\),
\[
 L\le2C_0M(h)/h+1\le(2C_0+2)M(h)/h.
\]
Thus \(2^{-\lfloor R/L\rfloor}\le2e^{-cRh/M(h)}\), with
\(c=(\log2)/(2C_0+2)\). For \(R<L\) the same bound is valid by the trivial final bound in BP26. Finally \(m_R^+\le m_R^+(h)\), proving BP23. \(\square\)

BP24 makes the available field-to-boundary modulus explicit. Qualitative critical continuity \(M(h)\to0\) proves only qualitative boundary decay through this formula. A specified upper modulus for \(M\) is still needed for a specified rate.

If one assumes \(M(h)\le Ch^e\), \(0<e<1\), direct optimization of BP24 gives a logarithmic version of the rate \(R^{-e/(1-e)}\). The adaptive dyadic-field argument already proved in FWB040 removes that logarithm and gives
\[
 m_R^+\le CR^{-e/(1-e)}.
 \tag{BP27}
\]
Even inserting the desired magnetic hyperscaling exponent
\(e=\Delta/(3-\Delta)\) into BP27 yields only
\[
 \frac{e}{1-e}=\frac{\Delta}{3-2\Delta}<\Delta
 \qquad(1/2<\Delta<1).
 \tag{BP28}
\]
Thus this scalar backbone-mass route does not recover the matching boundary exponent from that magnetic exponent. The shell step in BP22–25 uses only total backbone occupation divided by a length. It discards detailed escape geometry and the suppression supplied by restricting paths to the inner domain. Another estimate on those quantities is required for a sharper boundary comparison.

## 6. Why the other elementary routes stop

### 6.1 GHS controls centered fluctuations, not the boundary-induced mean

GHS and domain comparison do imply
\[
 \operatorname{Var}_{\nu_R}(S_R)\le V_R.
 \tag{BP29}
\]
Indeed the plus law is obtained by adding nonnegative fields to the finite free law, so every two-spin covariance decreases; finite free correlations are then bounded by the infinite free correlations. But
\[
 \nu_R(S_R^2)=\operatorname{Var}_{\nu_R}(S_R)+[\nu_R(S_R)]^2.
\]
The second term is exactly the unbounded term one is trying to control. A claim that BP29 also bounds the uncentered second moment would assume the conclusion.

A concrete alternative sufficient input is
\[
 \nu_R(S_R^2)\le C\mu(S_R^2).
 \tag{BP30}
\]
Then \(N_R^2(m_{3R}^+)^2\le\nu_R(S_R^2)\le CV_R\), which proves BP0. BP30 is an unproved comparison of boundary effects, not a consequence of BP29.

### 6.2 Critical zero-field Simon–Lieb has no contracting finite set

The sharpness quantity for the zero-field Ising model is
\[
 \varphi_\beta(S)=
 \sum_{\substack{x\in S,y\notin S\\x\sim y}}
       \tanh\beta\,\langle\sigma_0\sigma_x\rangle^{\mathrm f}_{S,\beta,0}.
 \tag{BP31}
\]
The criterion \(\sup\{\beta:\varphi_\beta(S)<1\text{ for some finite }S\ni0\}=\beta_c\) is proved in [Duminil-Copin–Tassion, arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3), Section 2.1. Finite-volume continuity therefore implies
\[
 \varphi_{\beta_c}(S)\ge1\quad\text{for every finite }S\ni0.
 \tag{BP32}
\]
Indeed a strict inequality at \(\beta_c\) would persist at a slightly larger inverse temperature, contradicting that criterion. A direct critical zero-field iteration cannot obtain a strict contraction from this scalar flux. Moving to positive field produces the actual contraction in BP25, but with the scale \(M(h)/h\) paid there.

### 6.3 Wiring FK boundary clusters changes the edge law

On any finite zero-field free Ising graph with Edwards–Sokal coupling, condition a set of boundary spins to all be plus. For a fixed FK configuration, let \(k_T(\omega)\) be the number of distinct clusters meeting that set. Independent fair cluster colors give
\[
 \Pr(E_T\mid\omega)=2^{-k_T(\omega)},\qquad
 \phi^{E_T}(d\omega)=
 \frac{2^{-k_T(\omega)}}{\phi^{\mathrm f}(2^{-k_T})}
                 \phi^{\mathrm f}(d\omega).
 \tag{BP33}
\]
The clusters meeting the conditioned set are then assigned plus colors. The density in BP33 shows why one cannot just keep a free FK sample and change its boundary-cluster colors at a bounded cost. The edge law is reweighted as well. Taking a one-layer enlargement realizes the precise original plus-box boundary convention.

To recover BP0 by this route requires quantitative control of the effect of that reweighting on the deep interior, or a corresponding macroscopic cluster-gluing comparison. BP13 or BP30 are two explicit sufficient formulations. FKG by itself supplies monotonicity in the opposite direction and the surface-order bound BP11, not either uniform comparison.

### 6.4 The published cluster-entropy bound has a different scope

EGPS Theorem 4.1 compares the laws of the free FK root cluster at two temperatures and includes a triangle-diagram factor. It is not an estimate of \(d_R\) or \(D_R\) for plus versus bulk boundary conditions. Inserting it into BP4 would require another argument; there is no direct identification of these entropies. Its stated three-dimensional lower-arm results also do not provide an upper bound for \(m_R^+\).

## 7. High-dimensional consistency check

The entropy criterion is capable of detecting why a dimension-independent proof of BP0 from GHS would fail. In dimension \(d>4\), the critical nearest-neighbor wired one-arm lower bound gives \(m_{3R}^+\ge c/R\) (EGPS Theorem 1.1 suffices). The infrared bound gives
\(V_R\le C R^{d+2}\). The first inequality in BP4, valid in any dimension, now forces
\[
 d_R\ge\frac{N_R^2(m_{3R}^+)^2}{2V_R}
       \ge cR^{d-4}.
 \tag{BP34}
\]
Thus a bounded or merely logarithmic scalar entropy is rigorously impossible in dimensions strictly above four. This is not just a generic counterexample outside Ising; it occurs in the same nearest-neighbor model family. In three dimensions BP34 gives no obstruction to a bounded entropy, but neither proves it nor supplies an upper estimate.

## 8. Outcome and next mathematical target

The genuinely additional proved interface is BP4–16: a bound on the information carried by one deep block sum about an all-plus boundary event pays the pressure budget, once the same-mesh second-moment budget is controlled. Its complete proof uses only finite entropy, GHS, plus-domain monotonicity, and the actual nearest-neighbor Markov property.

The strongest unconditional entropy upper bound obtained here is still surface order. The fixed-field comparison BP23 is a separate actual inequality, derived from the frozen current lemma, but it requires an upper magnetic modulus to become a quantitative power bound. Neither route proves matching boundary hyperscaling or its logarithmic weakening in the actual critical three-dimensional model.

A focused next target is therefore BP13, or a weaker estimate on \(d_R\) that is useful in BP15. This specifies both the observable and the two laws, avoiding an unnecessary full-configuration entropy requirement. The equivalent likelihood expression BP10 may be suitable for a replica or random-current calculation. A bound on the number and interaction of macroscopic FK clusters crossing the annulus is another possible way to pay it; such a bound is not derived in this note.

### Source and work record

- Read the current unit `ENTRY.md` in full and used the frozen source repository only at commit `ad44e35149b82033b1705c47aabe30227b469c73`.
- Read the complete frozen `field-driven-wired-boundary-rate.md`, and the relevant complete `conditional-wired-boundary-rate.md` and `renormalized-wired-boundary-rate.md` objects during this branch. Their existing conditional statements and review status are retained; this note does not turn a prior candidate's status into a new independent review vote.
- Checked the precise scopes of EGPS v2 and Duminil-Copin–Tassion v3 in the primary full texts linked above. A bounded current search did not locate a later primary result paying the three-dimensional upper-arm estimate. This is not an exhaustive literature claim.
- All new deductions here are hand proofs. No simulation, formal-proof program, or mathematical test was run. No frozen source was modified, and no remote commit was made.
