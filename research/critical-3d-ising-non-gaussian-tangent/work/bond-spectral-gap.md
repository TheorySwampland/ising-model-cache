# A gapless longitudinal bond and the cost of reaching it from even smears

This is a statement about the **actual fixed local bond vector** in the normal reflection Hilbert space, not about the odd spin spectrum or the infinite transverse-zero fiber. The critical spectral support reaches zero unconditionally. Quantitative but exponentially small lower bounds are also obtained; they do not pay the \(s^4\) target for [the remote-anchor contrast](remote-anchor-contrast.md#the-exact-denominator-and-the-remaining-relative-estimate).

## 1. A bilocal even family with exact clustering moments

Use the site-OS space including \(t=0\), the positive unit shift \(\mathcal T\), and the actual centered longitudinal bond \(W\) from [the plane-spin sum rule](remote-anchor-contrast.md#4-same-site-transfer-sum-rule-the-magnetic-soft-spectrum-does-not-pass-through-the-bond-insertion). Write \(\mu_W\) for its normal-energy measure, with \(\mathcal T=e^{-\lambda}\); this is equivalent near zero to the strict-half-space bond measure \(\mu_{\rm b}\), since \(d\mu_{\rm b}=e^{-2\lambda}d\mu_W\). At homogeneous \(0<\beta\le\beta_c\), let \(q_\beta(n)=\langle\sigma_0\sigma_{ne_0}\rangle_\beta\) and \(m_\beta=-\lim_{n\to\infty}n^{-1}\log q_\beta(n)\). At criticality \(m_{\beta_c}=0\) by the actual polynomial spin lower bound. Use the actual long-distance state at each fixed \(\beta\); no limit \(\beta\uparrow\beta_c\) is interchanged with a spectral limit.

Fix another coordinate \(e_\perp\) tangent to the reflection plane. With transverse distance \(r\) let
\[
 Y_r=\sigma_0\sigma_{r e_\perp}-G_\beta(r e_\perp),
 \qquad H_r(n)=\langle Y_r,\mathcal T^n Y_r\rangle_\theta .
\]
Both spin sites lie on the site mirror. Thus \(0\le H_r(0)=1-G_\beta(r e_\perp)^2\le1\), and \(H_r(n)\) is completely monotone with a positive measure \(\mu_r\). For \(n\ge1\), GKS grouping the two vertical spin legs gives the lower bound, and Lebowitz the upper:
\[
 q_\beta(n)^2-G_\beta(r e_\perp)^2
 \le H_r(n)\le
 q_\beta(n)^2+G_\beta(ne_0+r e_\perp)G_\beta(ne_0-r e_\perp).
\tag{1}
\]
These are original same-state four-point inequalities. In particular \(H_r(n)\to q_\beta(n)^2\) as \(r\to\infty\) at each **fixed** \(n\); the convergence at \(n=0\) also follows from its explicit formula. At criticality the error in (1) is \(O(r^{-2})\), uniformly in \(n\), by the full-space Coulomb upper bound. Consequently the push-forward of \(\mu_r\) to \(\mathcal T\in[0,1]\) converges weakly by compact moment determinacy to the law of the product of two independent transfer parameters from the *one-vector* spin measure. In energy coordinates the limit is the additive convolution \(\rho_\psi*\rho_\psi\), allowing the point \(\lambda=\infty\) for zero transfer. This is a limit of native even **vector measures**, not a statement that the fixed local bond has Wick-square fluctuations.

## 2. Fixed-local comparison transfers support without its growing constant

For each fixed \(r\), [the actual two-region local completion](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/quantitative-fusion-response.md#a-deterministic-thin-region-for-a-pair-response), equation (10), compares the widely separated pair products to prescribed longitudinal nearest-neighbor bonds in their two local pads:
\[
 H_r(n)\le C e^{Cr}\operatorname{Cov}_\beta(\sigma_{e_{\parallel}},\sigma_{e_n})
          =C e^{Cr}\langle W,\mathcal T^{\,n-1}W\rangle_\theta
 \quad(n\ge C_0(1+r)).
\tag{2}
\]
Here \(e_n=\{ne_0,(n+1)e_0\}\); constants at fixed \(\beta>0\) do not depend on \(r,n\) or the outer volume. The pads consist of an \(O(r)\)-size thickening of a path within each local region. Its actual duplicated-spin, opposite-overlap-color completion gives the exponential factor in \(r\); it does not require steering either long connection. Keeping \(r\) fixed before reading \(n\to\infty\), even the older fixed-region lemma suffices for the support argument.

If \(\mu_W\) has no mass in \([0,g)\), (2) forces \(\mu_r([0,g))=0\) for every fixed \(r\), since a positive Laplace measure with mass below \(g\) cannot obey an \(O_r(e^{-gn})\) upper bound as \(n\to\infty\). Only **after proving this support restriction** use its total mass \(H_r(0)\le1\) to get the uniform estimate \(H_r(n)\le e^{-gn}\) for all \(r\) and all \(n\ge1\). Now (1) at fixed \(n\) allows \(r\to\infty\), hence \(q_\beta(n)^2\le e^{-gn}\). Necessarily \(g\le2m_\beta\). In the other direction, the two vertical crossed Wick terms for the longitudinal bond satisfy
\[
 \operatorname{Cov}_\beta(\sigma_{e_\parallel},\sigma_{e_n})
 \le q_\beta(n)^2+q_\beta(n+1)q_\beta(n-1)
\]
for \(n\ge2\). Its exponential rate upper implies that \(\mu_W\) is supported in \([2m_\beta,\infty]\). Together these yield
\[
 \boxed{\ \inf\operatorname{supp}\mu_{\rm b}
             =\inf\operatorname{supp}\mu_W=2m_\beta
       \quad(0<\beta\le\beta_c).\ }
\tag{3}
\]
At \(\beta_c\) every window \([0,s]\), \(s>0\), therefore has positive mass for the canonical longitudinal bond, and it has no atom at zero by the actual local thermal decay. For \(\beta<\beta_c\) the exact threshold is already included in the stronger [Ott–Velenik even–even asymptotics, Theorem 1.2](https://www.unige.ch/~velenik/papers/OV18.pdf); their prefactor theorem is at fixed subcritical temperature. The critical conclusion here was obtained directly, not by importing a subcritical prefactor or passing its constants to criticality. It is compatible with arbitrarily weak polynomial weight at threshold based on support alone.

## 3. Actual quantitative lower mass, far below \(s^4\)

At criticality take \(q(n)\ge c n^{-2}\) and \(G(x)\le C(1+|x|)^{-1}\), the inherited original full-space spin bounds. For \(s\downarrow0\), let \(n=\lceil A s^{-1}\log(1/s)\rceil\) and \(r=\lceil K n^2\rceil\), with large fixed \(K,A\). Equation (1) gives \(H_r(n)\ge c_1n^{-4}\) and \(H_r(\lfloor n/2\rfloor)\le C_1 n^{-2}\). Its part at \(\lambda>s/2\) is at most \(e^{-ns/4} H_r(\lfloor n/2\rfloor)\) up to a harmless rounding constant. Choosing \(A\) large enough makes this \(o(n^{-4})\). In particular
\[
 a_s:=\mu_r([0,s/2])\ge c_2n^{-4}.
\]
If \(A_c>0\), improve those choices to \(n=\lceil A/s\rceil\), \(r=\lceil K n\rceil\): the actual \(q(n)\gtrsim n^{-1}\) now gives \(H_r(n)\gtrsim n^{-2}\), the same upper at half-distance, and \(a_s\gtrsim n^{-2}\) by taking \(A\) large. The lower power in this paragraph is a lower for a **moving bilocal observable**, not yet for the fixed bond.

To transfer a lower at its native cutoff, choose another time \(N\) after fixing \(s,r\). By (2),
\(\langle W,\mathcal T^{N-1}W\rangle_\theta\ge C^{-1}e^{-Cr}a_s e^{-Ns/2}\)
for \(N\ge C_0(1+r)\). The contribution from \(\lambda>s\) to this bond moment is at most \(M e^{-(N-1)s}\), \(M=\|W\|_\theta^2\). Take \(N\) to be the ceiling of a sufficiently large fixed multiple of \(s^{-1}[r+\log(1/a_s)+1]\), which both satisfies the pad separation and makes that high-energy error less than half the lower. The remainder is bounded above by \(\mu_W([0,s])\), and \(d\mu_{\rm b}=e^{-2\lambda}d\mu_W\) incurs at most the fixed factor \(e^{-2s}\). Thus for some \(C<\infty\) and all sufficiently small \(s\),
\[
 \mu_{\rm b}([0,s])\ge
 \begin{cases}
 \exp[-C s^{-2}\log^2(1/s)],&\text{unconditionally at criticality},\\
 \exp[-C/s],&\text{on the hypothetical positive Coulomb branch}.
 \end{cases}
\tag{4}
\]
This lower is weak, but it is on the actual fixed bond and at each sufficiently small cutoff. The loss \(e^{-Cr}\) in (2), not the moment cutoff alone, prevents (4) from being a power law. In particular (3) and (4) do not imply the required \(s^4\) floor or the vanishing of the normalized adjacent-anchor contrast.

## 4. A transverse thermal average does not bypass the coefficient cost

Let \(U_z\) be tangential translation in the same OS space. It is unitary and commutes with \(\mathcal T\). For a finite signed coefficient array \(v\) on the plane, \(F_v=\sum_z v_z U_z W\) obeys the exact low-energy budget
\[
 \|\mathbf1_{\{\lambda\le s\}}F_v\|_\theta^2
       \le \|v\|_1^2\,\mu_W([0,s]).
\tag{5}
\]
This also holds with additional positive normal shifts of individual terms, since they act by contractions commuting with the projector. A genuine lower spectral mass of order \(s^4\) for a **bounded \(\ell^1\)** smearing would therefore transfer. In contrast a square of side \(R\) with area-\(\ell^2\) normalization, \(v_z=1/R\) on \(R^2\) sites, pays \(\|v\|_1^2=R^2\). At \(R\asymp1/s\) it would need a lower of order \(s^2\) in its matching energy cutoff. The [actual transverse-zero thermal Stieltjes theorem, F9–F15](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-energy-spectrum.md#a-transverse-zero-energy-measure) is for an **infinite** transverse limit and a tangential bond, after the transverse area normalization. Before criticality its Stieltjes measure uses the energy change \(t=2(\cosh\lambda-1)\) and the weight \(2\sinh\lambda\); at criticality its asserted \(o(\sqrt t)\) concerns that weighted measure, not a lower in a finite patch at \(\lambda\sim s\). Both that weighting and the lack of a finite-patch lower budget matter; (5) does not allow an infinite-area zero-momentum lower to be transferred by simply choosing a finite \(R\).

There is an actual control excluding a shortcut from the patch's contact variance. For the above \(F_v\) at criticality, its total reflection norm is bounded **below** uniformly in \(R\): all bond covariances in the reflection form are nonnegative by GKS, and their diagonal is \(\|W\|_\theta^2=G(2e_0)-G(e_0)^2>0\). Strictness follows from the spin spectral identity (7): zero variance would make the spin transfer law a single atom at \(m_b<1\), inconsistent with its actual polynomial lower. But for \(n\asymp R\) the complete reflected bond supports on the two sides are separated by normal distance \(\asymp R\), regardless of lateral position. The actual uniform pointwise energy \(o(R^{-2})\) gives \(\langle F_v,\mathcal T^n F_v\rangle_\theta\le R^2 o(R^{-2})=o(1)\). Positivity yields
\[
 \|\mathbf1_{\{\lambda\le K/R\}}F_v\|_\theta^2
 \le e^{nK/R}\langle F_v,\mathcal T^n F_v\rangle_\theta=o(1)
\]
for each fixed \(K\). Thus the available contact-size variance is outside the matched low energy window in precisely this finite patch. This upper does not preclude an order-\(s^2\) lower within the window; such a lower, or a stronger local transfer than (2)/(5), remains the missing thermal input.

## 5. Bulk odd connectivity has zero axial exponential rate

Let \(P^{\rm odd}\) be the original infinite critical single sourceless parity law. For longitudinal bonds \(e=\{0,e_0\}\), \(f=\{Te_0,(T+1)e_0\}\), [the exact deletion remainder](odd-component-thermal.md#a-single-component-lower-and-its-deletion-remainder) gives, for \(T\ge2\),
\[
 P^{\rm odd}(0\leftrightarrow Te_0)
 \ge P^{\rm odd}(e,f\text{ odd in the same component})
 \ge c\,\operatorname{Cov}_{\beta_c}(\sigma_e,\sigma_f).
\]
No additional sourceless current is used on the left. By (3) there is positive mass below every \(s>0\), so (6) of the companion contrast note gives a lower \(c_s e^{-sT}\) for that covariance. In particular the axial exponential rate of the single odd connection is zero at \(\beta_c\). More explicitly, (4) and the same Laplace bound give for large \(T\)
\[
 P^{\rm odd}(0\leftrightarrow Te_0)\ge
 \begin{cases}
 \exp[-C T^{2/3}(\log T)^{2/3}],&\text{at criticality},\\
 \exp[-C\sqrt T],&\text{if }A_c>0.
 \end{cases}
\]
Use \(s=(\log T)^{2/3}T^{-1/3}\) and \(s=T^{-1/2}\), respectively, in \(e^{-Ts}\mu_{\rm b}([0,s])\); the fixed spectral offset of the bonds only changes constants. These fixed-direction, full-space lower bounds do not prove the polynomial connection conjecture of [Hansen–Kjær–Klausen, §6.2](https://arxiv.org/html/2306.05130v3#S6.SS2), do not confine the component to a corner, and imply no fixed-relative OPE amplitude.

## 6. A smaller surgery cost if the two through colors come close

The exponential \(e^{Cr}\) in (2) is not compulsory for every record. Here is a precise closer-terminal version in the actual critical law. It uses the doubled-spin Edwards–Sokal representation of [the original two-region comparison](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/crossover-negative-response.md#two-region-local-even-covariance-comparison), not two independently resampled currents. In each replica pair let \(\eta=\sigma\tau\), and, conditional on \(\eta\), open equal-\(\eta\) edges using its exact doubled-coupling Ising law. Their joint weight contains the full \(2^{k(\omega)}\) factor. A nonnegative bond-pair covariance is twice the probability of the required cluster sign event in this one measure.

First work in a genuine finite free volume \(H\). For the bilocal \(Y_r\) of (1), let \(\mathcal E\) denote that event for near sources \(0,r e_\perp\) and far sources \(n e_0,n e_0+r e_\perp\). It has two specified disjoint \(\omega\)-clusters of opposite \(\eta\)-colors, each containing one near and one far source. Thus \(2\mathbb P_H(\mathcal E)=H_{r,H}(n)\), the finite-volume version of \(H_r(n)\). In each source plane choose \(M=O(1+r/d)\) deterministic centers along the line segment connecting its two sources, at spacing at most \(d\), where \(d\ge2\) is an integer. Let their boxes be radius \(d\) in the lattice sup norm. Take \(n>4d+4\) so the near boxes are disjoint from all far boxes; within either plane their overlap is allowed. Let \(\mathscr P_d\) be the event that **some** near box and **some** far box each meet **both specified through clusters**. Ordinary sign changes of \(\eta\) in a box are not a test for \(\mathscr P_d\).

For fixed candidate boxes \(D_1,D_2\) in \(\mathscr P_d\), choose a path in each of its two specified through clusters from \(D_1\) to \(D_2\). Keep the exterior portion from the last exit of \(D_1\) before the first entry to \(D_2\), including its two actual crossing edges. Both exterior portions are disjoint because their colors differ. Union bound over the two ordered crossed edges of each box; there are \(O((1+d)^8)\) combined choices since each cubic boundary has \(O((1+d)^2)\) edges. This counts prescribed port edges only, not the lengths or shapes of the exterior portions.

For one fixed port choice, in each box connect its two internal port marks and the endpoints of the longitudinal bond rooted at the box center by a deterministic coordinate walk of length \(O(d)\). Thicken it to a 2-vertex-connected pad of size \(O(d)\) **inside that box**: for each visited vertex choose the \(3^3\) cube with center clamped into the inset-by-one box; neighboring walk vertices give cubes sharing at least two vertices, and every cube contains the visited site. Exterior retained portions are outside the original boxes except their recorded crossing edges. After conditioning on colors off the pads and bonds not incident to them, their exterior trails, if present in a completion, are still available. The local two-port Menger construction joins them to the unordered endpoints of the target bonds, maintaining both colors, and closes all unused incident edges. The exact conditional weight denominator, including the component factor \(2^{k(\omega)}\), bounds the cost by \(Ce^{Cd}\), since only \(O(d)\) vertices and incident edges change. This compares existence of such an exterior realization to the true target bond event for the same fixed conditioned outside record. It does not presume a uniform probability for randomly chosen or conditioned path interiors. A finite free volume containing both pads suffices for each comparison with the target finite-volume spin covariance. Exhaust at fixed \(r,d,n\) before using infinite-state translation or reflection transfer.

The two target longitudinal bonds have exact normal displacement \(n\), since the centers are in the original two source planes, but can have arbitrary tangential displacement. In the same site-OS space their covariance is \(\langle W,\mathcal T^{n-1}U_z W\rangle_\theta\) for that tangential translation \(U_z\). Cauchy–Schwarz after splitting the positive transfer, and unitarity of \(U_z\), bound it by the canonical axial \(H_{\rm b}(n)=\langle W,\mathcal T^{n-1}W\rangle_\theta\). Thus
\[
 \boxed{\qquad
 H_{\rm b}(n)\ \ge\
 \frac{c\,e^{-Cd}}{(1+r/d)^2(1+d)^8}\ H_r(n)\
        \limsup_{H\uparrow\mathbb Z^3}\mathbb P_H(\mathscr P_d\mid\mathcal E).
 \qquad}
\tag{6}
\]
When \(H_r(n)=0\), read the product as \(2\limsup_H\mathbb P_H(\mathcal E\cap\mathscr P_d)=0\). One can instead use \(2\mathbb P_\infty(\mathcal E\cap\mathscr P_d)\) as a lower certificate: restrict the open path witnesses to finite windows, pass their local probabilities and then increase the windows. This avoids assuming that unrestricted infinite-volume cluster events have exactly the same limit as the finite-volume covariance identity. There is also a count-weighted form: sum the same comparison over all box pairs and replace the conditional probability in (6) by the conditional expectation of the number of compatible near–far box pairs, with the same outer limsup. This uses the same prefactor: the sum of probabilities before conditioning counts each paired proximity, and the upper has at most \(O((1+r/d)^2)\) terms. In either form the role of averaging is explicit, and no factor growing with the full length of the through paths is paid.

For example, on \(A_c>0\) choose \(r=\lceil K n\rceil\) with large fixed \(K\), so (1) gives \(H_r(n)\gtrsim n^{-2}\). A uniform lower bound on \(\mathbb P(\mathscr P_d\mid\mathcal E)\) at a **fixed** \(d\) would give the desired \(H_{\rm b}(n)\gtrsim n^{-4}\). A polynomial floor on that gate with \(d=O(\log n)\) would at least give a polynomial fixed-bond bound, though not necessarily the \(n^{-4}\) power. By the same positive spectral cutoff as in §3 of the [contrast note](remote-anchor-contrast.md#3-a-canonical-actual-thermal-target-after-fixed-local-surgery), a polynomial covariance lower of power \(p>2\) gives a lower spectral mass of order at least \(s^p/\log^p(1/s)\), not a coefficient-one comparison of projectors.

No available estimate pays this gate. In fact it is not deterministic in the actual two-color event. Prescribe two straight open axial paths at transverse positions \(0\) and \(r e_\perp\), of opposite \(\eta\)-colors, with all their other incident \(\omega\)-edges closed. This finite admissible record has positive probability, by the same original finite-energy weight, and on it \(\mathcal E\) holds while the two complete through clusters stay distance \(r\) apart. A local overlap sign change forced along the segment between the sources can belong to unrelated clusters. This record is not a bound on the probability of such separation, but prevents replacing the simultaneous proximity gate by a path-color wall identity. Equation (6) lowers the price of the local completion **conditional on the two through clusters**, not the probability of that geometric input.

A separate deterministic-path shortcut also fails in conditional proofs: although \(\sigma_a\sigma_b\) is a product of neighboring bond variables along a path, those variables cannot be assumed associated after external pins. In the actual cubic Gibbs state choose a plaquette and pin its exterior neighbors so that each of its four net boundary fields is zero (two plus and two minus pins per vertex, with these exterior neighbors distinct). This finite-energy fiber is the free four-cycle at \(\beta_c\). For bond signs \(b_1,\ldots,b_4\), its law on \(\prod b_i=1\) has weights proportional to \(\exp(\beta_c\sum b_i)\) with normalizer \(Z=e^{4\beta_c}+e^{-4\beta_c}+6\). The increasing tests \(\mathbf1_{\{b_1=b_2=1\}}\) and \(\mathbf1_{\{b_3=1\ \mathrm{or}\ b_4=1\}}\) have covariance \(-4/Z^2\), by summing the eight sign configurations. Thus a conditional Lipschitz covariance comparison relying on bond-variable association is not a substitute for the through-cluster gate. This does not rule out an unconditioned inequality from an additional property of the full critical model.

## 7. A smaller deterministic terminal scale from an averaged near pair

On the hypothetical positive Coulomb branch there is an actual alternative to proving proximity for the long transverse point pair in §6. Use an averaged short *near* pair and one broad far probe as a low-energy witness. The two color transfer can then be carried out at a smaller deterministic pad width. This gives an improved stretched lower bound, in terms of the original outer fourth deficit. It does not give polynomial avoidance or the §6 proximity probability for the original point pair.

Fix nonzero nonnegative smooth compact profiles \(h,\varphi\) in a strictly positive normal half-space, with bounded rescaled depths and supports. At physical scale \(n\), let \(p_n(x)\) denote the normalized sampled center weight from \(h(x/n)\), so \(\sum p_n=1\), \(p_n\le Cn^{-3}\). Let \(a_r\) be a nonnegative translated cubic average at scale \(r\), supported in a box of radius \(Cr\) with unit mass and \(a_r\le Cr^{-3}\). Let \(M_{\varphi,n}\) be the positive far magnetic source with unit mass formed from the sampled \(\varphi(\cdot/n)\). Define the actual centered even variables in the same site-OS space:
\[
 L_{r,x}=\sum_y a_r(y-x)\sigma_y,\qquad
 E_{n,r}=\sum_x p_n(x)(L_{r,x}^2-\mu L_{r,x}^2),
 \quad V_n=M_{\varphi,n}^2-\mu M_{\varphi,n}^2 .
\]
For \(r=o(n)\), all supports before reflection are strictly positive. Reflection of the near probe and positive translation of the far probe by lag \(n\) give pair supports at crossed distances \(\asymp n\); the same fixed geometry also covers the relevant half-lag and double-lag supports. Choose one fixed smooth nonnegative outer \(g\) with a positive plateau on a neighborhood of all those rescaled supports (and their reflections), and use its original raw fourth normalization
\[
 d_n=\frac{-\kappa_4\left(\sum_x g(x/n)\sigma_x\right)}{n^{10}}.
\]
The [classical field theorem and quantitative fusion response](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/quantitative-fusion-response.md#original-observable-and-one-fixed-deficit) give \(d_n\to0\) for every such fixed profile at the actual critical state. This uses classical normalization, not an assumed nonzero anomalous scaling law.

The decisive coefficient comparison applies **before** any estimates on signs or phases: a near quadratic coefficient satisfies
\[
 \sum_x p_n(x)a_r(y-x)a_r(z-x)
 \le \|p_n\|_\infty\|a_r\|_\infty
       \sum_x a_r(y-x)
 \le C n^{-3}r^{-3}.
\]
The broad far quadratic coefficient is \(O(n^{-6})\). Relative to the original positive unit-order outer weights \(n^{-3}g(\cdot/n)\) in each slot, the *one* near quadratic costs \(C(n/r)^3\); the far quadratic costs only a constant. \(-U_4\) is entrywise nonnegative, including repeated labels. Therefore the total crossed fourth deficit of the physical mixed response is at most \(C(n/r)^3 d_n n^{-2}\), with the factor \(n^{-2}\) coming from \(n^{-12}(-\kappa_4)=d_n n^{-2}\). On \(A_c>0\) the crossed Wick sum in this same response is at least \(c n^{-2}\) by the uniformly positive Coulomb covariance at separated distances of order \(n\). Taking
\[
 r=\left\lceil K n\, d_n^{1/3}+\log n\right\rceil
\]
with a sufficiently large fixed \(K\) (allowed to depend on the actual branch amplitude and profiles) makes the deficit at most half that Wick lower. Since \(d_n\to0\), these pads have width \(o(n)\) and the required positive-half support placement holds for all large \(n\). Hence
\[
 \langle E_{n,r},\mathcal T^n V_n\rangle_\theta\ge c n^{-2}.
\tag{7}
\]

Let \(s>0\) be small and choose \(n\) to be an integer of order \(A/s\), with \(A\) a sufficiently large fixed constant. At times \(\lfloor n/2\rfloor\) and \(2n\), the two separate self-moments of \(E_{n,r}\) and \(V_n\) are bounded above by \(Cn^{-2}\) by Lebowitz: the complete reflected supports are at normal separation at least a fixed positive multiple of \(n\), and all quadratic coefficient masses are at most one. In the mixed moment (7), the part with normal energy \(\lambda>s/2\) is bounded in absolute value by \(C e^{-ns/4}n^{-2}\), splitting the transfer into two outer quarters and one middle half and using spectral Cauchy–Schwarz (rounding costs only a fixed factor). For large \(A\) this is less than half the lower in (7). The low-energy part is at most \(\|\mathbf1_{\{\lambda\le s/2\}}E_{n,r}\|_\theta\|\mathcal T^n V_n\|_\theta\), with \(\|\mathcal T^n V_n\|_\theta\le C/n\). Thus the actual moving even vector satisfies
\[
 \mu_{E_{n,r}}([0,s/2])\ge c n^{-2}.
\tag{8}
\]
This step does not infer a lower for a projector from the unsigned thermal tail, nor require a separate Wick-square limit for a single thin block.

To transfer (8) to the fixed bond, compare \(\langle E_{n,r},\mathcal T^N E_{n,r}\rangle_\theta\) termwise at a later lag \(N\) using the actual two-color thin-region repair (2). Each pair in the sum is now in a deterministic pad of diameter \(O(r)\) about its own center, not the full outer support of the averaged vector. The coefficient masses still sum to one in each quadratic. The original near center is reflected and the other positively shifted: after choosing longitudinal bonds at both centers, their normal displacement is at least \(N\), and the tangential displacement is eliminated by the same commuting-translation Cauchy–Schwarz as in §6. This gives a bound \(Ce^{Cr} H_{\rm b}(N)\) for the full tested self-moment when \(N\) is large. The local surgery uses the actual opposite-color through event, with both terminal marks in their own deterministic small patches; no independence of overlap colors or movable-port selection is being assumed. For any fixed \(s,n,r,N\), first use finite free covariance comparisons and exhaust before the transfer and spatial limits.

Use (8) to lower the same self-moment by \(c n^{-2}e^{-Ns/2}\). The high part of the bond moment \(H_{\rm b}(N)\) above \(s\) is at most \(M e^{-(N-1)s}\), so the second-time cutoff of §3 with \(N\asymp s^{-1}(r+\log n)\) and sufficiently large constant gives
\[
 \boxed{\quad
 \mu_{\rm b}([0,s])
 \ge \exp\left[-C\left(n d_n^{1/3}+\log n\right)\right],
 \qquad n\asymp A/s,\quad A_c>0 .
 \quad}
\tag{9}
\]
This is an \(\exp[-o(1/s)]\) lower with the true original \(d_n\), versus \(\exp[-C/s]\) in (4). Constants are fixed for the chosen geometry and branch. There is still a cost exponential in the **smaller** terminal width \(r\).

For completeness, the outer repeated-near-label contribution yields \(d_n\gtrsim n^{-3}\) on this branch, sharper here than the all-four-label contact \(n^{-7}\). For the unnormalized outer source \(M_g=\sum g(x/n)\sigma_x\), its two far-slot fourth Gram has diagonal \(2(\mu M_g\sigma_x)^2\); all its entries are nonnegative. Summing the diagonal against \(g(x/n)^2\) on any plateau gives \(\gtrsim n^3(n^2)^2=n^7\) because the separated Coulomb lower yields \(\mu M_g\sigma_x\gtrsim n^2\). The normalization is \(n^{10}\). Write \(D_N=\sup_{m\in\mathbb N,\ m\ge N}d_m\), so \(D_N\to0\). At remote separation \(T\), choose \(n\) of order \(\sqrt T\,D_{\lceil\sqrt T\rceil}^{-1/6}\), rounded up so that \(n\ge\lceil\sqrt T\rceil\), and take \(s=A/n\). The Laplace lower \(e^{-sT}\mu_{\rm b}([0,s])\) and (9) then give for the actual canonical bond, and via §5 for the actual single-vacuum bulk odd connection,
\[
 H_{\rm b}(T),\quad P^{\rm odd}(0\leftrightarrow Te_0)
 \ \ge\ \exp[-C\sqrt T\,D_{\lceil\sqrt T\rceil}^{1/6}]
       =\exp[-o(\sqrt T)]\quad(A_c>0).
\tag{10}
\]
The logarithms in (9) are absorbed here: the repeated-label bound gives \(D_{\lceil\sqrt T\rceil}\gtrsim T^{-3/2}\), which also ensures \(n=O(T^{3/4})\) and \(\sqrt T D_{\lceil\sqrt T\rceil}^{1/6}\gtrsim T^{1/4}\). This improves only the conditional bulk stretched rate, not the unconditional bound in §5. No fixed-ratio OPE floor, polynomial thermal lower or confined odd connection is inferred.

The [classical-deficit audit](coulomb-deficit-audit.md) obtains a companion one-scale lower \(\exp[-C\sqrt T\,d_{\lceil\sqrt T\rceil}^{1/8}]\) on the same branch, and identifies the missing finite-mesh continuation in a direct attempt to bound \(d_n\) by the magnetic amplitude drift.
