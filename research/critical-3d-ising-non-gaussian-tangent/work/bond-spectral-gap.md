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

For each fixed \(r\), [the actual two-region local completion](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-3/work/quantitative-fusion-response.md#a-deterministic-thin-region-for-a-pair-response), equation (10), compares the widely separated pair products to prescribed longitudinal nearest-neighbor bonds in their two local pads:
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
This also holds with additional positive normal shifts of individual terms, since they act by contractions commuting with the projector. A genuine lower spectral mass of order \(s^4\) for a **bounded \(\ell^1\)** smearing would therefore transfer. In contrast a square of side \(R\) with area-\(\ell^2\) normalization, \(v_z=1/R\) on \(R^2\) sites, pays \(\|v\|_1^2=R^2\). At \(R\asymp1/s\) it would need a lower of order \(s^2\) in its matching energy cutoff. The [actual transverse-zero thermal Stieltjes theorem, F9–F15](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-3/work/native-energy-spectrum.md#a-transverse-zero-energy-measure) is for an **infinite** transverse limit and a tangential bond, after the transverse area normalization. Before criticality its Stieltjes measure uses the energy change \(t=2(\cosh\lambda-1)\) and the weight \(2\sinh\lambda\); at criticality its asserted \(o(\sqrt t)\) concerns that weighted measure, not a lower in a finite patch at \(\lambda\sim s\). Both that weighting and the lack of a finite-patch lower budget matter; (5) does not allow an infinite-area zero-momentum lower to be transferred by simply choosing a finite \(R\).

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
