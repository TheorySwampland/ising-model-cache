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
The identity passes in the actual free exhaustion at fixed labels; its right side is a bounded function of a fixed finite parity record. The [original fixed-window pair-current IIC estimate](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-window-pair-source-iic.md), at a translated root \(a_0\), gives a limit in (32) with error \(O_A((\log T)^{-1/2})\). Fixed-root two-point ratios tend to one with \(O_R(T^{-\kappa})\), for any fixed admissible \(0<\kappa<1/3\), by the [original two-point ratio estimate](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-odd-source-factorization.md#2-input-and-absence-of-a-circular-dependence), GO6. Repeated spin occurrences are reduced modulo two to get the odd support. Expanding \(Q(a,b,x,z_T)\) into its four-spin expectation and its three Wick terms now proves that \(Q(a,b,x,z_T)/g_T\) has a limit with error \(O_R((\log T)^{-1/2})\); this concerns the actual complete anchor profile, not just the window-restricted joining event.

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

## Guarded test and the canonical thermal target

This note tests the missing thermal denominator from the adjacent axial contrast above in the original nearest-neighbor critical three-dimensional model. The split identity and the local reduction below are finite- and infinite-state comparisons. Interpreting them as the desired avoidance threshold uses \(A_c>0\); the threshold itself is not proved.

### 1. The actual two-current split identity

Fix distinct near marks \(a,b\) and remote adjacent anchors \(z_T,z_{T+1}\) before taking the infinite-volume limit. In a finite free graph \(H\), draw the independent **two original** integer currents with sources \(\{a,z_T\}\) and \(\{b,z_{T+1}\}\). Let \(C_a,C_b\) be the full connected components of the union support rooted at \(a,b\). Their disjointness is the native avoidance event. No one-colored support or independent comparison component can substitute for these components without changing the event.

Partition the vertices of \(H\) into disjoint \(D_+,D_-\) with the first source pair inside \(D_+\) and the second inside \(D_-\); let \(E_\partial\) be the edges crossing this partition, and \(H_{\rm cut}\) the same graph with those edges removed. Define the guarded event
\[
 \mathscr G=\{C_a\subset D_+,\ C_b\subset D_-\}.
\]
In this event \(C_a,C_b\) are automatically disjoint. Write \(Z_H\) for the normalized sourceless partition function \(2^{-|V|}\sum_\sigma \exp(\sum_{uv}J_{uv}\sigma_u\sigma_v)\). For disjoint \(S\subset D_+\), \(U\subset D_-\) containing the respective labels, the exact unnormalized guarded weight is
\[
 G_H(a,z_T)G_H(b,z_{T+1})\,
 \mathbb P_H(C_a=S,C_b=U)
 =W_S^{az_T,0}\,W_U^{0,bz_{T+1}}
           \left(\frac{Z_{H\setminus(S\cup U)}}{Z_H}\right)^2 .
\tag{1}
\]
Here each \(W\) sums the two internal current weights subject to complete union connection on its marked vertex set. The superscripts are the actual source sets of the two colors restricted to that component. Every incident edge leaving either component has zero occupation in **both** currents; on the exterior both actual colors have no sources. This accounts for the square without an exterior-law replacement. The one-component predecessor and ratio direction are in [single-contact halfspace bound, SH2–SH6](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/single-contact-halfspace-bound.md#2-avoidance-compared-with-a-deleted-graph).

Do the same expansion in \(H_{\rm cut}\): the two guarded components are now always contained in their assigned sides, their internal weights are unchanged, and their respective side laws are independent **under that modified graph only**. If a side correlation is zero, the guarded event has zero probability and no modified source law is needed. Otherwise, write \(E_{\rm cut}\) for this modified law of \(S,U\), \(F=S\cup U\), and
\[
 L_H(F)=
   \log\frac{Z_H}{Z_{H_{\rm cut}}}-
   \log\frac{Z_{H\setminus F}}{Z_{H_{\rm cut}\setminus F}} .
\]
Then (1) gives
\[
 \boxed{
 \mathbb P_H(\mathscr G)=
 \frac{G_{D_+}^{\rm f}(a,z_T)G_{D_-}^{\rm f}(b,z_{T+1})}
      {G_H(a,z_T)G_H(b,z_{T+1})}
 \ E_{\rm cut}\!\left[e^{-2L_H(S\cup U)}\right].
 }
\tag{2}
\]
Under this split **reference law**, only within each disconnected side does one source color accompany the other color's vacuum; it is not an independent source-plus-vacuum replacement of the physical pair. Equation (2) expresses a native probability in terms of that reference law with an **exact exterior Radon–Nikodym penalty**. In particular it is not legitimate to count the two independent side connections as a lower bound for \(\mathscr G\).

In the uniform nearest-neighbor model, switch all cut bonds on together with dimensionless coupling \(t\in[0,\beta_c]\), and denote by \(H(t)\) the resulting actual interpolation. Then
\[
 L_H(F)=\int_0^{\beta_c}\sum_{\{u,v\}\in E_\partial}
   \left[
    G_{H(t)}(u,v)
      -{\bf1}_{\{u,v\}\cap F=\varnothing}G_{H(t)\setminus F}(u,v)
   \right]dt\ \ge0 .
\tag{3}
\]
The sign is domain GKS for the surviving two-point functions. For each cut bond incident to \(F\), the integrand is at least \(\tanh t\), by comparison to that isolated bond. Thus
\[
 L_H(F)\ge \log(\cosh\beta_c)\,
         \#\{e\in E_\partial:e\cap F\ne\varnothing\}.
\tag{4}
\]
If a proposed shield keeps the original source union components along \(\Omega(T)\) distinct cut contacts, (4) makes its restoration weight exponentially small. Conversely this argument does not show that typical split components have that many contacts or that few contacts make \(L_H(F)\) bounded: the other cut-edge terms in (3) are still present. For example, the crude termwise estimate obtained by removing the incident edges of \(F\) and applying the Lebowitz bound to each differentiated two-bond covariance leads on a two-dimensional cut face to sums of a squared Coulomb majorant. That majorant has a logarithmically divergent row sum; it is not an upper estimate with summable infinite-plane loss.

There is a simpler failed guard: require *all* cut bonds to carry zero counts in both original currents. Its exact probability is the split two-point ratio in (2) times \((Z_{H_{\rm cut}}/Z_H)^2\); it is at most \((\cosh\beta_c)^{-2|E_\partial|}\), since adding each missing bond contributes at least its \(\cosh\beta_c\) factor. For a full separating plane this certificate vanishes when the outer box is exhausted at fixed \(T\). Even for a finite corridor \(D_+\subset\mathbb Z^3\) around an axial \(a\)-to-\(z_T\) route, a positive side correlation requires its source path to span \(T-O_{a}(1)\) axial layers. Each nonempty finite transverse slice has at least four boundary edges in that layer, so any such full corridor cut costs \(e^{-cT}\) once the outside volume contains its incident edges. A concentration argument about unused microscopic vacuum bonds is therefore not optional in converting this certificate into a power law.

### 2. Why the available image bound does not pay even the unweighted ratio

A fixed planar cut with two open sides cannot even separate adjacent axial anchors while keeping their two fixed partners on opposite sides for all large \(T\). If its normal has a nonzero component along \(e_0\), both anchors eventually lie on the same side. If its normal is perpendicular to \(e_0\), the anchors have identical signed normal coordinate. One may test a more permissive partition with exceptional boundary sites: place \(a,b\) symmetrically across a transverse coordinate plane, with \(z_T,z_{T+1}\) both on the plane. For an illustrative free split, keep the strict positive half-space plus the single anchor \(z_T\) for the first leg, and the strict negative half-space plus the single anchor \(z_{T+1}\) for the second; assign the remaining plane sites to a third set not used by either guarded leg (or cut them all off for this particular comparison). The same proof as (1)–(3) works with a third side, which has no sources and is included in both partition ratios. In the cut graph the anchors are leaves of their half-spaces, and the numerator side correlation is \(\tanh\beta_c\) times the original free half-space correlation to the adjacent interior site. The positive-branch full-space denominators are \(\asymp T^{-1}\). At fixed near and far boundary depths, the adopted [actual image inequality](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/white-tangent-domain-transfer.md#a-pointwise-image-inequality) has only the lower direction
\[
 G_{H_+}^{\rm f}(x,y)\ge G(x-y)-G(x-\theta y).
\]
The two leading \(A_c/T\) terms cancel. The locally uniform bulk Coulomb asymptotic does not identify the residual for these collapsing normal depths. The favorable parallel-leg split (allowing each anchor a fixed positive depth in its own side) tests a distinct, less constrained source arrangement, not the axial \(z_T,z_{T+1}\) pair itself. It also exposes how weak the input is: even substituting the **exact continuum kernel into the image lower certificate**, not claiming this as a lattice asymptotic, the difference of reciprocal distances is of order \(T^{-3}\) at fixed depths. Two such lower certificates, after division by the bulk denominators, are then only of order \(T^{-4}\), not the \(T^{-2}\) avoidance target. This calculation is not an upper bound on either original half-space side correlation. Even a stronger half-space lower of order \(T^{-2}\) for each leg would still leave the expectation in (2) to be paid.

All identities above hold first at fixed finite labels in genuine finite free volumes. Taking an increasing outer volume afterwards preserves the stated exponential obstructions to their respective full-cut certificates. No limiting split comparison measure with a zero infinite-plane density is interpreted as the original infinite-volume law. A guard with a finite or averaged restoration cost could still work, but both that cost and the necessary original half-space source-sensitive lower estimate are missing.

### 3. A canonical actual thermal target after fixed-local surgery

The geometry of the fixed pair \(a,b\) is not the main obstruction if the labels are held fixed before \(T\to\infty\). Let \(e_{\parallel}=\{0,e_0\}\) be an actual longitudinal nearest-neighbor bond and \(e_T=\{Te_0,(T+1)e_0\}\). For any fixed distinct \(a,b\),
\[
 \operatorname{Cov}_\mu(\sigma_a\sigma_b,\sigma_{e_T})
   \asymp_{a,b}
 \operatorname{Cov}_\mu(\sigma_{e_{\parallel}},\sigma_{e_T})
 \quad\text{for all sufficiently large }T.
\tag{5}
\]
The direction onto a bond is the [existing two-region finite-energy completion](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/crossover-negative-response.md#two-region-local-even-covariance-comparison), equations (5)–(9). For the reverse with a two-point product, use exactly its actual doubled-spin Edwards–Sokal measure and keep the disjoint crossing segments of opposite overlap colors outside the fixed near and far boxes. The target near terminal set may be **any two distinct vertices**, not necessarily an edge: 2-vertex-connectedness of the padded near box gives two disjoint paths from the two entry marks to the unordered two target marks (overlaps allow length zero). Use the exact same routing at the far box to retain \(e_T\). The admissible modified configuration still has one open crossing of each color and the same event parity. Bound the probability of that finite completion by the original factor for the fixed number of incident edges, including the \(2^{k}\) exterior component weight. This proves the reverse with no loss depending on \(T\). Free exhaustion at fixed geometry then yields (5). Constants may deteriorate with the original near diameter, as allowed by the iterated remote limit.

The canonical axial covariance has a genuine *one-vector* native spectrum. In the positive OS Hilbert space use the full centered bond \(Q_{\rm b}=\sigma_{e_0}\sigma_{2e_0}-\mu(\sigma_{e_0}\sigma_{2e_0})\) at positive normal coordinates, with subscript \(e_0\) in this expression denoting the site at the unit coordinate. Normal transfer \(\mathcal T\) is the same positive contraction used in the signed adjacent contrast above. Site reflection and translation give
\[
 H(n):=\operatorname{Cov}_\mu(\sigma_{e_\parallel},\sigma_{e_{n+3}})
       =\langle Q_{\rm b},\mathcal T^n Q_{\rm b}\rangle_\theta
       =\int e^{-n\lambda}\,d\mu_{\rm b}(\lambda),\qquad n\ge1 .
\tag{6}
\]
Both endpoints of each bond are on its indicated strict side before reflection; the offset three comes from translating the reflected bond at \((-2,-1)\) back to \((0,1)\). The possible zero-transfer atom has no contribution at \(n\ge1\). This is the local normal spectrum, not the tangentially averaged energy spectrum. The actual local pointwise thermal upper estimate in [native critical rate, E11/E15](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-critical-rate.md#pointwise-native-energy-covariance) yields \(\mu_{\rm b}([0,s])=o(s^2)\) by the same positive Laplace cutoff.

An actual lower spectral mass \(\mu_{\rm b}([0,s])\gtrsim s^4\) at all sufficiently small \(s\) would pay \(H(n)\gtrsim n^{-4}\) immediately, hence the sought denominator by (5). Conversely \(H(n)\gtrsim n^{-4}\), with the inherited \(H(n)\lesssim n^{-2}\), forces at least \(\mu_{\rm b}([0,s])\gtrsim s^4/(\log(1/s))^4\). Indeed take \(n\asymp A s^{-1}\log(1/s)\) for a sufficiently large constant \(A\), and bound the portion \(\lambda>s\) by \(e^{-ns/2}H(\lfloor n/2\rfloor)=o(n^{-4})\). The remaining part is at most \(\mu_{\rm b}([0,s])\). Neither this lower spectral mass nor a smaller lower that would jointly suffice with the signed numerator in (33) follows from the known upper estimate. Thus the two-current guarded route has not paid the \(T^{-4}\) thermal floor. It leaves a canonical fixed-bond spectral lower target and the explicit, nonnegligible exterior price for any direct half-space certificate, rather than a lower bound for general ferromagnets.

## 4. Same-site transfer sum rule: the magnetic soft spectrum does not pass through the bond insertion

There is an exact relation between the total mass of the canonical longitudinal bond measure and the odd spin measure. It does not intertwine their spectral projections. This can be checked in the actual infinite critical state without a finite transverse-cylinder approximation.

Use the site-reflection OS space with cylinders supported at normal coordinate \(t\ge0\), including the reflection plane itself. The unit shift \(\mathcal T\) is a positive contraction. Indeed it is symmetric by stationarity; for a cylinder \(F\), Cauchy–Schwarz gives \(\|\tau_nF\|_\theta^2=\langle F,\tau_{2n}F\rangle_\theta\le\|F\|_\theta\|\tau_{2n}F\|_\theta\), and iteration together with the uniform bounded-cylinder norm estimate gives \(\|\tau_nF\|_\theta\le\|F\|_\theta\). This also preserves null vectors. Positivity follows by applying bond reflection at \(t=1/2\) to \(\tau_1F\). Let \(\Omega=[1]\). Multiplication by the single plane spin \(\sigma_0\) acts as a self-adjoint unitary \(B\), since reflection fixes this spin and its square is one; no multiplication by a general off-plane spin is asserted to be a bounded OS operation. Set
\[
 \psi=B\Omega,\qquad m_b=G(e_0),\qquad
 W=(B\mathcal T B-m_b)\Omega=B(\mathcal T-m_b)\psi .
\]
Thus \(W\) is the canonical centered longitudinal bond at \((0,1)\), and \(Q_{\rm b}=\mathcal T W\) is the strictly positive bond in (6). Spin reversal makes \(\psi\) odd and \(W\) even; both are orthogonal to \(\Omega\). Their moment identities include
\[
 \langle\psi,\mathcal T^n\psi\rangle_\theta=G(ne_0),\qquad
 \|W\|_\theta^2=G(2e_0)-G(e_0)^2,\qquad
 \mu_{\rm b}(d\lambda)=e^{-2\lambda}\mu_W(d\lambda).
\tag{7}
\]
The second formula uses \(B^2=1\) and stationarity, and is exactly the covariance of two adjacent longitudinal bonds sharing one site. It is a **total** mass relation, not a low-energy one. In particular the required lower bound in §3 is equivalent to the same lower for \(\mu_W([0,s])\).

Put \(P_s=\mathbf 1_{\{\mathcal T\ge e^{-s}\}}\). On \(A_c>0\), the actual spin Coulomb asymptotic gives \(\|P_s\psi\|_\theta^2\asymp s\). For the upper bound use \(G(\lfloor1/s\rfloor)\) and the positive Laplace cutoff. For the lower take \(n=\lfloor A/s\rfloor\) for a fixed sufficiently large \(A\); the portion \(\lambda>s\) of \(G(ne_0)\) is at most \(e^{-ns/2}G(\lfloor n/2\rfloor e_0)\le C e^{-A/3}/n\), smaller than half its positive Coulomb lower \(c/n\). On the other hand, the actual local thermal upper estimate following (6) gives \(\|P_s W\|_\theta=o(s)\), unconditionally. As \(m_b<1\) by finite energy,
\[
 \|B P_s(\mathcal T-m_b)\psi\|_\theta\asymp\sqrt{s},
 \qquad
 \boxed{\ \|[P_s,B](\mathcal T-m_b)\psi\|_\theta\ge c\sqrt{s}\quad(A_c>0).\ }
\tag{8}
\]
Indeed \(P_sB(\mathcal T-m_b)\psi=P_sW=o(s)\), whereas the first displayed vector has the stated norm by the odd spectral lower mass and the unitary \(B\). This is a failure of the very substitution on this **actual** vector, not a generic example showing that a field operator can mix frequencies. The same-scale spin soft mass cannot simply be moved through the plane spin insertion; it would falsely predict bond spectral mass of order \(s\).

The constant part of the putative odd continuation cancels even before estimating mixed soft modes. With \(P_s^{\rm ex}=P_s-|\Omega\rangle\langle\Omega|\),
\[
 P_s^{\rm ex}W=P_s^{\rm ex}B(\mathcal T-1)\psi,\qquad
 \|P_s^{\rm ex}B(\mathcal T-1)P_s\psi\|_\theta
       \le (1-e^{-s})\|P_s\psi\|_\theta=O(s^{3/2})\quad(A_c>0).
\tag{9}
\]
The equality is \(B\psi=\Omega\), not an approximation of high transfer energies. The other summand involving \(1-P_s\) remains; even a nonzero lower on the norm of the soft spin part before \(B\) need not survive the even projection or cancellation with that other summand. Thus neither (7) nor (9) gives a lower for the full soft bond norm.

There is a corresponding exact thermal-response distinction. Let \(\mathcal A=B\mathcal T B-m_b\mathcal T\). It preserves spin parity, and \(\mathcal A\Omega=W\). If a longitudinal bond \(e_j=\{je_0,(j+1)e_0\}\) lies **between** two same-axis spin insertions at \(0,ne_0\), \(0\le j<n\), then its single-coupling derivative is
\[
 \left.\partial_{J_{e_j}}\mu(\sigma_0\sigma_{ne_0})\right|_{\beta_c}
 =\operatorname{Cov}(\sigma_0\sigma_{ne_0},\sigma_{e_j})
 =\langle \psi,\mathcal T^j\mathcal A\mathcal T^{\,n-j-1}\psi\rangle_\theta .
\tag{10}
\]
In the OS representation the first \(B\) on the right multiplies by the plane spin, the next transfer moves that insertion one step, and the second \(B\) introduces the other bond endpoint. Subtraction of \(m_b\mathcal T\) supplies the original centering. The same formula at fixed labels follows from a finite-volume local tilt, not differentiation through \(\beta_c\). In contrast, the desired longitudinal thermal autocovariance at separation \(n\ge1\) is \(\langle\Omega,\mathcal A\mathcal T^{n-1}\mathcal A\Omega\rangle_\theta\). Formula (10) probes the **odd** block of the insertion, not its even action on the vacuum. Responses of bonds outside the spin interval can involve even vectors, but with the entire length-\(n\) spin pair as their other vector; the fixed-local equivalence (5) then has constants depending on \(n\), and is not a macroscopic lower transfer.

Even the zero-momentum response on this one time line only gives a different spectral moment. Perturb finitely many bonds of the line at a common infinitesimal strength, then increase that finite list. The response of the bond at zero converges by the actual \(o(n^{-2})\) upper to
\[
 (1-m_b^2)+2\sum_{n\ge1}\langle W,\mathcal T^{n-1}W\rangle_\theta
 =(1-m_b^2)+2\int\frac{d\mu_W(\lambda)}{1-e^{-\lambda}}<\infty.
\tag{11}
\]
This is a convergent sum of genuine coupling derivatives, not a derivative of an infinite perturbed specification. It fixes an inverse first moment, not a lower in each \([0,s]\); positivity alone supplies no reverse inequality for the required \(s^4\) mass. The available magnetic IR response, local contact sum rule, and this integrated thermal response therefore do not yield the requested one-vector lower. The new precise obstruction is (8) on the actual Coulomb branch; no such commutator lower is claimed without the spin soft lower mass.

The subsequent [bond spectral gap test](bond-spectral-gap.md) proves directly that the actual critical longitudinal bond has mass arbitrarily close to zero, even without the Coulomb hypothesis, and gives weak exponential lower bounds on that mass. They do not reach the polynomial lower required in (35).
