# Thermal response and a homogeneous confined odd component

This tests the actual single-vacuum odd-component hazard in [the clean-corner reduction (22)](native-trail-domino.md#lossless-deletion-of-edges-outside-the-occupied-record). All energies and capacities use the original infinite critical two-point function \(G\); the finite identities below also hold on a free graph with arbitrary nonnegative edge couplings.

## A single-component lower and its deletion remainder

Let \(\sigma_e=\sigma_u\sigma_v\) for \(e=uv\), \(t_e=\tanh\beta_e\), and \(c_e=t_e/(1-t_e^2)\). Write \(\eta_e\in\{0,1\}\) for the sourceless high-temperature parity and \(p_e(D)=P_D(\eta_e=1)\). The even polynomial \(Y_D\) has the \(\cosh\) factors removed. Differentiating \(\log Y_D\) in \(\log t_e\) gives \(p_e(D)\). Since \(\partial_{\beta_e}\log Y_D=G_D(u,v)-t_e\), it follows for distinct edges that
\[
 p_e(D)=c_e[G_D(u,v)-t_e],\qquad
 \operatorname{Cov}_D(\eta_e,\eta_f)
        =c_e c_f\operatorname{Cov}_D(\sigma_e,\sigma_f).
 \tag{25}
\]
The distinction \(e\ne f\) matters because the \(\cosh\) derivative and change-of-variable derivative terms do not cancel on the diagonal. The single-edge occupation and related thermal deletion response appear in [native thermal response and even remainder](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-thermal-response-and-even-remainder.md); the following use separates two marked edges in one **sourceless** component.

On \(\{\eta_e=1\}\), reveal the complete odd component \(C_e\) including its occupied edges. The complement is exactly the sourceless parity law on \(D\setminus C_e\). Let \(E_{e,f}\) mean that both edges are occupied in the same component, and abbreviate \(p_f=p_f(D)\). Then
\[
 \operatorname{Cov}_D(\eta_e,\eta_f)
 = (1-p_f)P_D(E_{e,f})-\mathcal R_{e,f},
 \tag{26}
\]
where
\[
 \mathcal R_{e,f}
 = E_D\!\left[
  \mathbf1_{\{\eta_e=1,\, f\text{ touches }C_e,\,\eta_f=0\}}p_f
  +\mathbf1_{\{\eta_e=1,\, f\subset D\setminus C_e\}}
                       (p_f-p_f(D\setminus C_e))\right]\ge0 .
\]
This follows by partitioning \(\mathbb E[\mathbf1_{\{\eta_e=1\}}(\eta_f-p_f)]\) into the two displayed cases and \(E_{e,f}\). The vacant-edge term \(p_f-p_f(D\setminus C_e)\) is nonnegative by (25) and spin-domain monotonicity. This is not a parity connectivity monotonicity assertion. For any fixed marked edges the equations pass by fixed-window free exhaustion, using the vanishing critical FK arm to localize the complete component first.

Equation (26) is an unconfined lower \(P(E_{e,f})\ge c_ec_f\operatorname{Cov}(\sigma_e,\sigma_f)/(1-p_f)\). For a deterministic guard \(W\) containing the marked edges the actual lower needed is instead
\[
 P(E_{e,f}, C_e\subseteq W)
 \ \ge\ \frac{c_ec_f}{1-p_f}\operatorname{Cov}(\sigma_e,\sigma_f)
          -P(E_{e,f}, C_e\not\subseteq W).
 \tag{27}
\]
The overshoot term still conditions on an occupied far edge in the *same* odd component. Replacing it by the inherited two-vacuum connectivity bound gives only \(G(u_e,u_f)^2\lesssim |u_e-u_f|^{-2}\), where \(u_e,u_f\) are endpoints of the two bonds. This does not preserve the thermal lower: the [actual pointwise energy theorem](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-critical-rate.md#pointwise-native-energy-covariance) gives \(\operatorname{Cov}(\sigma_e,\sigma_f)=o(|u_e-u_f|^{-2})\) uniformly in fixed bond types, not a usable relative overshoot bound. Also the corner pin in (22) is at a boundary, so the overshoot is not a second long-arm event simply because the guard has large side length. Even controlling (27) to obtain a confined diameter would not give the needed capacity of that component.

## An exact guarded series-class test

The FK cycle-space representation gives a geometric form of the two-mark constraint. For a free FK support \(\omega\), let \(N_e(\omega)\) be the indicator that \(e\) is open and lies on a cycle (equivalently is not a bridge of the open graph). Conditional parity on \(\omega\) is uniform on its even cycle space. Each edge indicator is a linear functional on this space over \(\mathbb F_2\), zero precisely when \(N_e=0\). Distinct nonzero functionals are linearly independent over \(\mathbb F_2\). Thus the law of total covariance gives the exact identity
\[
 \operatorname{Cov}(\eta_e,\eta_f)
 =\frac14 P_\phi(e,f\text{ have the same nonzero cycle-space functional})
 +\frac14\operatorname{Cov}_\phi(N_e,N_f).
 \tag{28}
\]
Both summands are nonnegative; the second uses FK positive association since lying on an open cycle is increasing. In a connected FK component with both edges nonbridges, equality of the two nonzero functionals is equivalent to deleting both edges disconnecting the component. Indeed the rank of restriction to \(\{e,f\}\) is the difference of the cycle-space dimensions before and after deletion, i.e. \(2+1-k(\omega\setminus\{e,f\})\) in that component. Nonzero individual functionals force this rank to be at least one; equality of the functionals is rank one. Neither a long FK connection nor the absence of bridges implies this two-edge cut property, as the previous ladder test illustrates.

There is a valid confined version of this condition. In the original homogeneous FK let the entire open component containing \(e\) be contained in a chosen \(W\). Suppose there is a family of edges \(F\) in this component having the same nonzero cycle-space functional as \(e\). Conditional on this FK support, with probability \(1/2\) the common bit equals one. Then all those edges are not only occupied in parity, but in the **same** odd component as \(e\): if one were in a different odd component, that odd component itself is an even graph with different evaluations of the two functionals, a contradiction. Thus if the endpoints of \(F\) support a trial charge of energy \(O(1/s)\), and \(e\) is incident to the reference root, the event produces the confined capacity test with factor \(1/2\), without transfer from a cut FK boundary. What is unpaid is a lower bound in the genuine critical FK law on this confined, capacity-bearing series class, or a different controlled multi-mark geometry. No such bound follows from the two-point spin lower bound or an unguarded FK arm. Identity (28) does not imply one: the independent FK covariance term can already supply thermal response.

## Conditional scale diagnostic for the homogeneous reference hazard

[Hansen–Kjær–Klausen, §6.2 Conjecture 6.2](https://arxiv.org/html/2306.05130v3#S6.SS2) state finite mean size for the critical full-space loop \(\mathrm O(1)\) root component in \(d\ge3\) as a conjecture, alongside a polynomial connection tail. If that finite-mean statement holds, then any homogeneous event in (22) requiring \(\operatorname{Cap}_G^+(C_0\cap W_s)\ge cs\) has probability \(o(s^{-1})\): \(\operatorname{Cap}_G^+(A)\le |A|\) by nonnegativity and \(G(0)=1\), and for an integrable nonnegative size \(M\), \(s P(M\ge cs)\le c^{-1}E[M\mathbf1_{\{M\ge cs\}}]\to0\). The \(cs\) capacity target is necessary for a fixed Coulomb-scale shell credit, and also follows as a lower size threshold from \(g_s\lesssim1/s\) in general.

On the positive Coulomb branch this conditional bound improves to \(o((s\log s)^{-1})\). For clarity the [old connected-set capacity upper](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-coulomb-geometry.md#a-necessary-mass-scale-is-still-insufficient) follows by walking twice along a spanning tree of the \(M\)-vertex connected component, using at most \(2M\) edge steps. Map each vertex to its first visit index. Vertex distance is bounded by index distance, so by the lower Coulomb kernel the energy of any vertex probability charge is at least \(c E[(1+|I-J|)^{-1}]\) for two independent indices from its pushed charge. At each dyadic \(1\le u\le M\), partition the index interval into \(O(M/u)\) intervals of length \(u\), and apply Cauchy–Schwarz to get \(P(|I-J|\le u)\ge cu/M\). The dyadic sum of \(u^{-1}\mathbf1_{\{|I-J|\le u\}}\) is bounded above by \(C/(1+|I-J|)\), so the energy is at least \(c\log(2+M)/M\). Capacity is therefore at most \(CM/\log(2+M)\), also for any shell-restricted subset by monotonicity. Capacity \(cs\) forces size at least \(c's\log s\) and gives the stated tail under integrability.

At fixed OPE ratio \(s\asymp R\), even \(O(R)\) homogeneous corner probes with this bound have total good probability \(o(1)\) by the union bound. Hence, **if** finite mean holds, the homogeneous-reference substitution (22) alone cannot pay the collective fixed-ratio hazard, before the overlap budget is charged. This is not an upper bound on \(q_i^{\rm hole}\) in the actual scan-deleted domain; a surviving complete record can be more likely there by (21). No claim is made that the size conjecture holds, that the actual many-port mechanism fails, or that a thermal or FK route cannot be improved. The targeted missing estimates are a relative conditioned overshoot/charge bound for (27), a confined series-class lower bound under the genuine FK law, or directly a larger actual deleted-domain good hazard.
