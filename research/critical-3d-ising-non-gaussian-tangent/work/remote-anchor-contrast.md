# Adjacent axial anchors: a signed numerator gain, with a separate thermal denominator

Fix \(R\), all the finite near labels, and distinct far marks \(a,b\) **before** moving the anchor. Test the positive Coulomb branch \(A_c>0\). Take adjacent anchors \(z_T=Te_0\), \(z_{T+1}=(T+1)e_0\) in a coordinate normal direction; a fixed lattice offset would make no difference. Write \(g_T=\sqrt{G(a-z_T)G(b-z_T)}\) and \(K_T=K_{ab}(z_T,z_{T+1})\). In the fixed-slice Hilbert space the normalized common and contrast directions are
\[
 e_{\rm c}=\frac{v_{z_T}^{ab}+v_{z_{T+1}}^{ab}}{\sqrt{2(1+K_T)}},
 \qquad
 e_{\rm d}=\frac{v_{z_T}^{ab}-v_{z_{T+1}}^{ab}}{\sqrt{2(1-K_T)}}.
\]
They are orthogonal because both original anchor vectors have unit norm. If \(K_T=1\), the contrast is null and contributes nothing. The other case is the singular part of the two-anchor pseudoinverse in [the fixed-slice anchor comparison](ope-even-flow.md#10-what-the-remote-dss-anchor-controls-in-the-signed-band). The numerator of \(e_{\rm d}\)'s Fourier projection is the difference of the two actual \(\widehat H_{ab,z}\)'s of [the one-anchor Fourier estimate (28)](ope-even-flow.md#10-what-the-remote-dss-anchor-controls-in-the-signed-band).

### A paid signed gain in that numerator

For every fixed local odd spin polynomial \(J\), put \(f_J(T)=\mu(J\sigma_{z_T})\) and use \(\Delta f(T)=f(T+1)-f(T)\). The native positive coordinate transfer \(\mathcal T\) used in [the native low-energy test](ope-even-flow.md#3-the-coefficient-obstruction-applies-to-the-genuine-low-transfer-energies) gives
\[
 |\Delta^k f_J(T)|\le C_J T^{-1-k},\qquad k=0,1,2.
\tag{31}
\]
To derive this, choose a fixed site mirror past the support of \(J\), represent \(J\) reflected and one fixed axis spin as positive-half-space vectors, and express all extra distance to \(z_T\) by powers of \(\mathcal T\). Split that large transfer distance into three parts of order \(T\). On the middle part the operator bound is \(\|(\mathcal T-I)^k\mathcal T^n\|\le C_k(n+1)^{-k}\), from the spectral theorem on \([0,1]\). Each outer vector, after its power of \(\mathcal T\), has norm \(O_J(T^{-1/2})\). For the \(J\) vector, expand the finite odd polynomial into odd spin monomials. The cross-reflected products consist of odd-cardinality support on each side, so every Wick pairing has at least one two-point leg at distance comparable to \(T\), bounded by \(C/T\) by the critical infrared bound. The finite absolute Walsh coefficient sum pays arbitrary signs. No Gaussian law for \(J\) is used.

A second input gives an actual convergence rate for the normalized odd correlators before differentiating. For a fixed nonempty odd support \(A\), choose \(a_0\in A\) and a fixed finite edge set \(E_0\) with odd boundary \(A\triangle\{a_0\}\). Let \(\eta\) be the odd-edge set of the single \(\{a_0,z_T\}\)-current, and write \(t=\tanh\beta_c\). In the same finite original free graph, the parity law has weights \(t^{|\eta|}\), so swapping \(\eta\) with \(\eta\triangle E_0\) in the source sum gives the exact identity
\[
 \frac{\mu(\sigma_A\sigma_{z_T})}{G(a_0-z_T)}
       =E^{a_0z_T}\!\left[t^{|E_0|-2|\eta\cap E_0|}\right].
\tag{32}
\]
The identity passes in the actual free exhaustion at fixed labels; its right side is a bounded function of a fixed finite parity record. The [original fixed-window pair-current IIC estimate](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-window-pair-source-iic.md), at a translated root \(a_0\), gives a limit in (32) with error \(O_A((\log T)^{-1/2})\). Fixed-root two-point ratios tend to one with \(O_R(T^{-\kappa})\), for any fixed admissible \(0<\kappa<1/3\), by the [original two-point ratio estimate](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-odd-source-factorization.md#2-input-and-absence-of-a-circular-dependence), GO6. Repeated spin occurrences are reduced modulo two to get the odd support. Expanding \(Q(a,b,x,z_T)\) into its four-spin expectation and its three Wick terms now proves that \(Q(a,b,x,z_T)/g_T\) has a limit with error \(O_R((\log T)^{-1/2})\); this concerns the actual complete anchor profile, not just the window-restricted joining event.

Here is the division check needed for signed differences. On this branch \(g_T\asymp T^{-1}\). Equation (31) for \(G(a-z_T)\) and \(G(b-z_T)\), and the derivatives of the smooth positive geometric mean on the comparable range, give \(|\Delta g_T|\lesssim_R T^{-2}\) and \(|\Delta^2g_T|\lesssim_R T^{-3}\). In particular \(\Delta(1/g_T)=-\Delta g_T/(g_Tg_{T+1})=O_R(1)\), and the second difference is \(O_R(T^2|\Delta^2g_T|+T^3\max_{i=0,1}|\Delta g_{T+i}|^2)=O_R(T^{-1})\). The numerator \(Q(a,b,x,z_T)\) satisfies (31) by applying it to the fixed odd polynomial and all fixed Wick coefficients. Accordingly \(\Delta^2[Q/g_T]=O_R(T^{-2})\). If \(h(T)-h_\infty=O_R((\log T)^{-1/2})\) and \(\Delta^2h(T)=O_R(T^{-2})\), compare the first difference to \([h(T+m)-h(T)]/m\) at \(m=\lfloor T(\log T)^{-1/4}\rfloor\). The error is \(O_R(m/T^2)\), so \(\Delta h(T)=O_R(T^{-1}(\log T)^{-1/4})\). Taking the finite Fourier weighted sum over the fixed near labels yields
\[
 |\widehat H_{ab,z_{T+1}}(\xi)-\widehat H_{ab,z_T}(\xi)|
       \le \frac{C_R}{T(\log T)^{1/4}},
\tag{33}
\]
uniformly in the folded frequencies at that fixed \(R\). This supplies a signed spatial rate for the **unnormalized** contrast in addition to the Gram projection bound, without asserting that the normalized one is small. All constants can depend on the finite original masks, including the far labels \(a,b\); (32) and (33) do not allow \(R\) and \(T\) to go to infinity simultaneously.

### The exact denominator and the remaining relative estimate

For the actual remote bond \(e_T=\{z_T,z_{T+1}\}\), let \(C_T=\operatorname{Cov}(\sigma_a\sigma_b,\sigma_{z_T}\sigma_{z_{T+1}})\). It is the derivative of the original two-point function \(\mu(\sigma_a\sigma_b)\) with respect to the physical coupling on \(e_T\), unmodified elsewhere. Expanding the two crossed Wick terms yields
\[
 2g_Tg_{T+1}(1-K_T)
   = C_T -
     \left[
     \sqrt{G(a-z_T)G(b-z_{T+1})}
       -\sqrt{G(b-z_T)G(a-z_{T+1})}
     \right]^2 .
\tag{34}
\]
The square is zero on an exact symmetry bisector for \(a,b\). More generally it is \(O_R(T^{-4-\kappa})\) for fixed marks and any admissible \(0<\kappa<1/3\): the fixed-root ratio estimate above gives \(\log(G(a-z_T)/G(b-z_T))=O_R(T^{-\kappa})\), with second difference \(O_R(T^{-2})\) by the division argument. Compare its first difference to the average over \(m=\lfloor T^{1-\kappa/2}\rfloor\) steps to get \(O_R(T^{-1-\kappa/2})\). The difference of square roots in (34) is \(O_R(T^{-1})\) times that log-ratio increment. The thermal term is separate; the unconditional fixed-local-even theorem bounds \(C_T=o_R(T^{-2})\), which is an **upper**, not a lower, bound for this normalization.

The squared contrast certificate on this slice is therefore at most the Gram Cauchy–Schwarz bound, and also at most
\[
 \frac{C_R}{T^2\sqrt{\log T}\,(1-K_T)}\qquad (K_T<1).
\tag{35}
\]
In particular if \(T^4\sqrt{\log T}\,C_T\to\infty\), then (34)–(35) force the normalized adjacent axial contrast to vanish in the iterated remote limit. A bound \(C_T\gtrsim_R T^{-4}\) would suffice; \(C_T\) only of order \(T^{-4}(\log T)^{-1/2}\) is not enough for the upper estimate to force vanishing without an extra gain in (33). No such thermal lower bound is adopted here. On the exact symmetry bisector, switching with native crossed source pairs \(\{a,z_T\}\), \(\{b,z_{T+1}\}\) and equal crossed products gives \(1-K_T=1-\mathbb P(\text{join})\). Thus that sufficient \(T^{-4}\) thermal lower is equivalently an actual adjacent-remote two-current **avoidance** probability \(\gtrsim_R T^{-2}\) in this symmetric geometry. The old native–IIC capacity estimate concerns lower bounds on joining, not this avoidance. No positive Fourier-band contribution or general relative decay is established: (33) is paid, but comparing it to the vanishing even thermal normalization in (34) is the remaining concrete input.
