# Positive angular windows and exact transport of relative dispersion

Date: 2026-10-27 (America/Los_Angeles).

The complete root AGENTS and unit ENTRY were reread for this continuation. This note keeps the original critical homogeneous nearest-neighbor Ising free law, the prescribed constant amplitude, the candidate exponent, and every real mesh. It writes only this new manuscript.

There are two new actual-model mechanisms. First, the scale identities imply positive angular budgets on every sufficiently long fixed logarithmic-scale window. The center-averaged fourth-defect angle has mean at least \(13/600\) on every window of length \(8\) in \(\log R\). An all-strength Mellin version transfers to the two leaves of the actual conditional pin response for \(16/5<p<4\). The original infrared estimate also gives a positive full-tail mean of the centered pin energy. No defect floor is used.

Second, the actual fourth-tensor Stieltjes posterior from symmetry-08 has an exact nonlinear probability flow. It can be coupled by bounded-rate jumps to larger absolute relative dispersion, with deterministic contraction between jumps. The coupling lifts to the complete center-averaged four-mark law. The inherited record separation implies infinitely many accepted jumps almost surely.

The fixed points of the rescaled dispersion flow are exactly a beta family. This gives a self-contained characterization of regular variation and a consequence of actual angular saturation. The flow does not force amplitude convergence. Explicit positive Stieltjes measures delimit that inference; they are transform-class counterexamples, not asserted to be Ising fourth tensors.

## 1. Sources, different angles, and the actual infrared input

Keep
\[
 \frac12<\Delta<1,\qquad s=3-\Delta,\qquad
 \lambda=s\Delta,\qquad c>0,
\]
and the original fixed-power Poisson source
\[
 w_{R,\zeta}(i)=c\,2^s R^{-s}
        (1+|(i-\zeta)/R|^2)^{-s},\qquad \ell=\log R.
\tag{TR1}
\]
The physical marked positions are \((i-\zeta)/R\), with source-sphere directions \(U_i\) as in symmetry-07. Let \(K(R,\zeta)=-\kappa_4(X_{R,\zeta})>0\), and use the existing \(F_p,N_p=F_p^{1/p}\).

Center averages integrate \(\zeta\in[0,1)^3\). Their weights matter:

| Quantity | Actual positive marked law | Center weight |
| --- | --- | --- |
| \(\overline\eta_0\) | zero-strength full four-defect pair | \(K\) |
| \(\overline\eta_p^{\,F}\) | all-strength symmetric Mellin pair, (AB7) | \(F_p\) |
| \(\overline e_p^{\,N}\) | centered Mellin pair energy, (AB9) | \(N_p\) |
| \(\overline\eta_p^{\,Q,F}\), \(\overline e_p^{\,Q,N}\) | the two leaves of the actual all-strength pin law | respectively \(F_p,N_p\) |

The last row is used for \(16/5<p<4\). Equations (AB15)--(AB18) give the uniform fractional-center comparison
\[
 \varepsilon_{p,R}\le C_{p,s}R^{-(5p/16-1)}
                       [\log(2+R)]^{p/4},
 \qquad \int^\infty\varepsilon_{p,R}\frac{dR}{R}<\infty.
\]
Changing the symmetric pair angle to the actual pin-leaf angle costs at most \(2\varepsilon_{p,R}\); changing the centered energy costs at most \(6\varepsilon_{p,R}\). The pin leaf matrix is itself positive semidefinite. No root--leaf matrix sign is asserted.

The original critical infrared estimate, already paid for Poisson sources in symmetry-04, gives
\[
 \boxed{
 V(R,\zeta)\le C R^{2\Delta-1},\qquad
 K(R,\zeta)\le C R^{4\Delta-2},\qquad
 N_p(R,\zeta)\le C_pR^{\Delta-1/2}.
 }
\tag{TR2}
\]
This is not a critical power asymptotic. For the height-one profile \(p_R\), the positive Gaussian mixture and inherited Gaussian infrared bound give
\(\sup_i(G*p_R)(i)\le CR^2\), uniformly after the paid fractional-center comparison. Also \(\sum_i p_R(i)\le CR^3\), so \(V(p_R)\le CR^5\). Multiplying by \((c2^sR^{-s})^2\) proves the first bound. The other two follow from \(K\le2V^2\) and \(N_p\le\sqrt{V/2}\).

The exact center-averaged identities are
\[
 \begin{split}
 \overline K''-3\overline K'+4\lambda\overline K
      &=12s^2\overline K\,\overline\eta_0,\\
 \overline F_p''-3\overline F_p'+p\lambda\overline F_p
      &=s^2p(p-1)\overline F_p\,\overline\eta_p^{\,F},\\
 \overline N_p''-3\overline N_p'+\lambda\overline N_p
      &=\Lambda_p\overline N_p\,\overline e_p^{\,N},
      \qquad \Lambda_p=s^2(p-1).
 \end{split}
\tag{TR3}
\]
These are (S24), the fractional identity in Section 4 of symmetry-08, and (AB21). The center average removes the horizontal Laplacian exactly. The angles and energies on the right belong to \([0,1]\).

## 2. A positive fourth angle on every fixed scale window

Set \(k=\log\overline K\), \(q=k'\), and \(\theta=\Delta/(3s)\). The first line of (TR3) gives
\[
 q'+q^2-3q=12s^2(\overline\eta_0-\theta).
\tag{TR4}
\]
Two paid structures give complementary derivative bounds. The Stieltjes formula (AB35)--(AB36), with \(\beta=4s-3/2\), gives
\(q=4s-2\beta EZ_R\ge3-4s\).
Positive Poisson mixing, applied to convex degree-four \(K\), gives
\(\overline K(LR)\le L^{4\Delta}\overline K(R)\), \(L\ge1\). Hence
\[
 \boxed{3-4s\le q(\ell)\le4\Delta.}
\tag{TR5}
\]
This derivative interval has width exactly \(9\).

Complete the square in (TR4) and integrate over \([\ell,\ell+H]\):
\[
 \begin{split}
 12s^2\int_\ell^{\ell+H}\overline\eta_0(v)\,dv
 ={}&(4\lambda-9/4)H\\
 &+\int_\ell^{\ell+H}(q(v)-3/2)^2\,dv
   +q(\ell+H)-q(\ell).
 \end{split}
\tag{TR6}
\]
Consequently
\[
 \boxed{
 \frac1H\int_\ell^{\ell+H}\overline\eta_0(v)\,dv
 \ge\frac{4\lambda-9/4-9/H}{12s^2}.
 }
\tag{TR7}
\]
This sliding-window estimate uses neither (TR2), a bump-variance hypothesis, nor a non-Gaussian floor.

Take \(H=8\). Throughout \(1/2<\Delta<1\), \(4\lambda>5\) and \(12s^2<75\). Thus
\[
 \boxed{
 \frac18\int_\ell^{\ell+8}\overline\eta_0(v)\,dv
 \ge\frac{13}{600}>0.
 }
\tag{TR8}
\]
This does not put the angle above its stationary target, or above a positive constant at every radius. It excludes a long interval of almost vanishing angle, uniformly in the starting scale.

The paid relative center alias restores the same limiting lower bound at the original center. Its error on a fixed-length window is \(O(e^{-\gamma e^\ell})\). Center averaging remains a controlled intermediate operation.

## 3. The same mechanism for actual all-strength pin leaves

Let \(a_p=\log\overline F_p\). Positive source differentiation gives \(a_p'\ge-ps\); positive Poisson mixing gives \(a_p'\le p\Delta\). This interval has width \(3p\). The second line of (TR3) yields
\[
 \boxed{
 \frac1H\int_\ell^{\ell+H}\overline\eta_p^{\,F}(v)\,dv
 \ge
 \frac{p\lambda-9/4-3p/H}{s^2p(p-1)}.
 }
\tag{TR9}
\]
For each \(2<p<4\), a sufficiently large fixed \(H\) makes the bound positive. In the actual-pin range \(16/5<p<4\), \(H=8\) works uniformly in the candidate exponent:
\[
 \frac{p\lambda-9/4-3p/8}{s^2p(p-1)}
 \ge\frac{7p-18}{50p(p-1)}>\frac1{80}.
\]
The uniform total-variation comparison gives
\[
 \boxed{
 \liminf_{\ell\to\infty}
 \frac18\int_\ell^{\ell+8}
       \overline\eta_p^{\,Q,F}(v)\,dv
 \ge\frac1{80},
 \qquad 16/5<p<4.
 }
\tag{TR10}
\]
The angle on the left belongs to the two leaves of the true conditional covariance contrast integrated over all strengths with the Mellin weight. Its center weight is \(F_p\). The original-center version has the same limiting bound, by the symmetric-law alias and the uniform pin comparison.

Since these pin-leaf angles lie in \([0,1]\), a positive fraction of scales in every sufficiently late window carries nontrivial angular correlation. The responsible strength need not stay in a bounded interval: dimensionless strength can escape to infinity when the Binder ratio vanishes.

## 4. Infrared control gives a directional centered-energy average

For the centered energy of the positive future budget, put
\(h_p=\log\overline N_p\), \(u=h_p'\). Equation (TR3) gives
\[
 \Lambda_p\overline e_p^{\,N}
       =u'+u^2-3u+\lambda.
\tag{TR11}
\]
Here \(-s\le u\le\Delta\), so endpoint differences are uniformly bounded. Fix \(L\) and set
\[
 m_U=\frac{h_p(U)-h_p(L)}{U-L}.
\]
By (TR2), \(m_U\le g+o(1)\), \(g=\Delta-1/2\in(0,1/2)\). Jensen gives
\(\operatorname{avg}_{[L,U]}u^2\ge m_U^2\).
The minimum of \(m^2-3m\) under \(m\le g+o(1)\) is at \(g+o(1)\). Therefore
\[
 \boxed{
 \liminf_{U\to\infty}\frac1{U-L}
       \int_L^U\overline e_p^{\,N}(\ell)\,d\ell
 \ge c_{s,p}:=\frac{7/4-\Delta}{s^2(p-1)}>0.
 }
\tag{TR12}
\]
The numerator follows from
\(\lambda-3(\Delta-1/2)+(\Delta-1/2)^2=7/4-\Delta\).
This is unconditional for the original model; the only additional growth input is its infrared estimate.

For \(p>16/5\), the integrable error in (AB15)--(AB18) gives the same lower bound for \(\overline e_p^{\,Q,N}\), the actual pin-leaf centered energy. For any \(0<b<c_{s,p}\), its energy-carrying scales have lower logarithmic density
\[
 \boxed{
 \underline d_{\log}
   \{R:\overline e_p^{\,Q,N}(\log R)\ge b\}
       \ge\frac{c_{s,p}-b}{1-b}>0.
 }
\tag{TR13}
\]
Indeed, if that fraction is \(d\), an \([0,1]\)-valued energy has average at most \(b+(1-b)d\). These scales are not identified with the earlier Gaussian record sets; their intersection has not been paid.

### 4.1 If only an upper bump bound is supplied

Under the existing hypothesis (P17), \(\overline N_p\) is bounded above. Then \(m_U\le o(1)\), so
\[
 \boxed{
 \liminf_{U\to\infty}\frac1{U-L}
       \int_L^U\overline e_p^{\,Q,N}\,d\ell
       \ge\frac{\lambda}{\Lambda_p}
       =\frac{\Delta}{s(p-1)}.
 }
\tag{TR14}
\]
No positive lower bound on \(N_p,F_p\), or \(K\) is needed.

If this average converges to the displayed target, the integrated identity also implies
\[
 \frac1{U-L}\int_L^U(h_p')^2\,d\ell\longrightarrow0,\qquad
 \frac{h_p(U)-h_p(L)}{U-L}\longrightarrow0.
\tag{TR15}
\]
The two terms \(\operatorname{avg}(u^2)\) and \(-3m_U\) are asymptotically nonnegative; saturation forces both to vanish. The pin comparison is integrable and does not change this argument. This averaged rigidity is not an \(L^1\) bound or an amplitude limit.

### 4.2 A full-tail fourth-angle lower bound

Apply the same argument to (TR4), using
\(\overline K\le Ce^{(4\Delta-2)\ell}\). It gives
\[
 \boxed{
 \liminf_{U\to\infty}\frac1{U-L}
       \int_L^U\overline\eta_0\,d\ell
 \ge
 \frac{\Delta}{3s}
       +\frac{h_4^2-3h_4}{12s^2},
 \quad h_4=\min\{4\Delta-2,3/2\}.
 }
\tag{TR16}
\]
For \(\Delta\le7/8\) this is
\[
 \frac{12\Delta^2-16\Delta+10}{12(3-\Delta)^2};
\]
for \(\Delta\ge7/8\) it is
\(\Delta/(3s)-3/(16s^2)\).
Both pieces increase with \(\Delta\), and their lower-end infimum is \(1/15\). Thus the actual full-tail mean angle is strictly larger than \(1/15\) at each fixed \(\Delta>1/2\), without P17.

Under P17, merely bounding \(\overline K\) above permits \(g_4=0\) and gives the stronger average bound \(\Delta/(3s)\). The additional non-Gaussian band discussed around (S35) is unnecessary for this one-sided conclusion. It does not remove the remaining amplitude-convergence obligation.

## 5. The exact positive posterior and its finite scale map

Let
\[
 D_4(i_1,\ldots,i_4)=-\kappa_0(\sigma_{i_1},\ldots,\sigma_{i_4})\ge0,
 \qquad v_1=0,
\]
and let \(\theta\) have the Dirichlet \((s,s,s,s)\) law. Define
\[
 d(v,\theta)=\sum_j\theta_j|v_j|^2
              -\left|\sum_j\theta_jv_j\right|^2,
\]
\[
 \mu_s(A)=\sum_{v_2,v_3,v_4}
       D_4(0,v_2,v_3,v_4)
       \Pr_\theta\{d(v,\theta)\in A\}.
\tag{TR17}
\]
This is an actual positive measure from the original fourth tensor. It is locally finite, may have infinite total mass, and has atom \(2\) at zero.

Set
\[
 \beta=4s-\frac32,\qquad
 A_s=(c2^s)^4\frac{\pi^{3/2}\Gamma(\beta)}{\Gamma(4s)}.
\]
The pure-power formula of symmetry-08 is
\[
 \overline K(R)=A_sR^{4s}
       \int_0^\infty(R^2+x)^{-\beta}\mu_s(dx).
\tag{TR18}
\]
The height-one profile would have prefactor \(R^{8s}\); (TR18) includes the original source amplitude.

Normalize the integrand to a law \(\widehat\nu_R\) of the absolute dispersion \(x\), and let \(\nu_R\) be the law of
\(Z_R=R^2/(R^2+x)\).
For \(L>0\), put
\[
 B_L(z)=1+(L^2-1)z,\qquad
 T_L(z)=\frac{L^2z}{B_L(z)}.
\]
Direct division of the two integrands gives
\[
 \boxed{
 \frac{\overline K(LR)}{\overline K(R)}
       =L^{4s}E_{\nu_R}B_L(Z)^{-\beta},
 }
\]
\[
 \boxed{
 \nu_{LR}
       =(T_L)_*
       \left[\frac{B_L(Z)^{-\beta}\nu_R(dZ)}
                        {E_{\nu_R}B_L(Z)^{-\beta}}\right].
 }
\tag{TR19}
\]
The update is a positive reweighting followed by a deterministic Möbius map. Updating by \(L_1\), then \(L_2\), gives the update by \(L_1L_2\). The current posterior determines every fixed-ratio future and past fourth-amplitude comparison.

In absolute coordinates,
\[
 \frac{d\widehat\nu_{LR}}{d\widehat\nu_R}(x)
 \propto\left(\frac{R^2+x}{L^2R^2+x}\right)^\beta
\]
is increasing in \(x\) for \(L>1\). Thus absolute dispersion increases in monotone likelihood-ratio order. This does not assert monotonicity of \(x/R^2\).

For every \(C^1\) test on \([0,1]\), differentiation gives
\[
 \boxed{
 \partial_\ell E_{\nu_R}\phi(Z)
   =2E[Z(1-Z)\phi'(Z)]
       -2\beta\operatorname{Cov}(\phi(Z),Z).
 }
\tag{TR20}
\]
Its moment hierarchy is
\[
 M_n'=2(n+\beta M_1)M_n-2(n+\beta)M_{n+1},
 \qquad M_n=EZ^n.
\tag{TR21}
\]
The scale drift and angle are
\[
 (\log\overline K)'=4s-2\beta M_1,\qquad
 \overline\eta_0
       =1-\frac{\beta(\beta+1)}{3s^2}(M_1-M_2).
\tag{TR22}
\]
This is a closed probability flow, not a closed equation for its first moment alone.

## 6. Bounded-rate transport of the actual marked laws

Write \(h_R(x)=x/(R^2+x)\). Start with
\(X_{\ell_0}\sim\widehat\nu_{e^{\ell_0}}\), and use a Poisson proposal clock of rate \(2\beta\). At time \(\ell\), draw \(Y\sim\widehat\nu_R\), independently of the current state, and accept replacement by \(Y\) with probability
\[
 [h_R(Y)-h_R(X_{\ell-})]_+.
\]
Every accepted move strictly increases absolute dispersion. The generator is
\[
 {\cal L}_\ell f(x)
 =2\beta\int[h_R(y)-h_R(x)]_+
                [f(y)-f(x)]\,\widehat\nu_R(dy).
\tag{TR23}
\]
When the current law is \(\widehat\nu_R\), symmetry of two independent draws gives
\[
 E{\cal L}_\ell f
       =2\beta\operatorname{Cov}_{\widehat\nu_R}(f,h_R),
\]
which is exactly the derivative of (TR18)'s posterior. Bounded rates give uniqueness of the forward evolution, so the process has the required actual posterior marginal at every scale. This is a coupling of normalized dispersion laws, not a microscopic spin renormalization dynamics.

In \(Z\) coordinates, the motion between jumps is \(Z'=2Z(1-Z)\), and accepted jumps move downward. Equivalently,
\[
 {\cal G}_\ell\phi(z)
 =2z(1-z)\phi'(z)
   +2\beta\int(z-z')_+[\phi(z')-\phi(z)]\,\nu_R(dz').
\tag{TR24}
\]
The two terms separate deterministic dilation from positive selection of larger absolute configurations.

### 6.1 Lifting to all four physical marks

Retain the full relative state \((v,\theta)\), draw candidates from its actual posterior, and accept using the same dispersion rule. Independently take one vector \(W\in\mathbb R^3\), kept throughout, with density
\[
 \frac{\Gamma(4s)}{\pi^{3/2}\Gamma(\beta)}
       (1+|W|^2)^{-4s}.
\]
With \(\bar v_\theta=\sum_j\theta_jv_j\), set
\[
 \boxed{
 x_j(R)=\frac{v_j-\bar v_\theta}{R}
                 +\sqrt{1+\frac{d(v,\theta)}{R^2}}\,W.
 }
\tag{TR25}
\]
The Feynman--Student disintegration in symmetry-06 proves that these positions have exactly the original center-averaged normalized fourth-defect law at each \(R\). The proposal process never uses \(W\), so independence is preserved.

Between accepted jumps the relative state is fixed:
\[
 x_j'=-x_j+\sqrt{Z_R}\,W,\qquad
 (x_i-x_j)'=-(x_i-x_j).
\tag{TR26}
\]
Relative positions contract until a positive selection jump replaces the configuration. The coupling need not be permutation symmetric pathwise; every marginal law retains its original symmetry.

### 6.2 The original record geometry forces continuing transport

This coupling makes infinitely many accepted jumps almost surely. If there were only finitely many, the relative state would eventually be fixed, and every relative physical distance in (TR25) would tend to zero.

Choose a deterministic sequence tending to infinity inside an inherited record set. For fixed \(\varepsilon>0\), the event of finitely many jumps is contained in the eventual event that all relative physical positions lie within \(\varepsilon\). Fatou and the old full-collision bound give
\[
 \Pr\{\text{finitely many accepted jumps}\}
       \le C\varepsilon^\gamma.
\]
Letting \(\varepsilon\downarrow0\) proves
\[
 \boxed{\Pr\{\text{infinitely many accepted jumps}\}=1.}
\tag{TR27}
\]
This uses the record restriction exactly where needed and does not promote record separation to every scale.

The same geometry forces \(\mu_s([0,\infty))=\infty\). If its total mass were finite, the posterior on the full relative state, with weight \((1+d/R^2)^{-\beta}\), would converge in total variation to its normalized base measure. Relative positions divided by \(R\) would collapse in probability, contradicting the record bound. Therefore
\[
 \int(1+x/R^2)^{-\beta}\mu_s(dx)\longrightarrow\infty.
\]
For each fixed \(M\), \(\widehat\nu_R([0,M])\to0\). Since the coupled absolute dispersion increases, \(X_\ell\to\infty\) almost surely. No limit for \(X_\ell/e^{2\ell}\) is inferred.

The mean accepted-jump rate is \(J_R=\beta E|Z-Z'|\), for independent posterior draws. With \(I_R=4\beta^2\operatorname{Var}Z\) from (AB39),
\[
 \frac{I_R}{2\beta}\le J_R\le\sqrt{I_R/2}.
\tag{TR28}
\]
These follow from \(|Z-Z'|\ge(Z-Z')^2\) and Cauchy--Schwarz. The positive logarithmic-scale mean of \(I_R\) paid by the record gap in (AB40) gives positive mean accepted-jump activity. Thus the nonvanishing Fisher quantity describes continuing transport, not finite Lyapunov dissipation.

## 7. Fixed points, regular variation, and actual angle saturation

### 7.1 Every fixed point is beta

If a probability law is fixed by all updates, let \(m=M_1\). Equation (TR21) implies
\[
 M_{n+1}=\frac{n+\beta m}{n+\beta}M_n,\qquad
 M_n=\frac{(\beta m)_n}{(\beta)_n}.
\]
Moments determine a probability on \([0,1]\). These are precisely the laws
\[
 \boxed{\operatorname{Beta}(a,\beta-a),\quad a=\beta m\in(0,\beta),}
\tag{TR29}
\]
with endpoint laws \(\delta_0,\delta_1\). Conversely a beta-integral change of variables verifies every such fixed point in (TR19). Positivity leaves a one-parameter family; it does not select one member.

### 7.2 A self-contained regular-variation characterization

For an actual source orbit the following are equivalent:

1. \(\overline K(LR)/\overline K(R)\to L^\kappa\) for every fixed \(L>0\).
2. \(\nu_R\) converges to (TR29), with
   \[
   a=2s-\kappa/2,\qquad
   \beta-a=2s-3/2+\kappa/2.
   \]
3. \((\log\overline K)'(\log R)\to\kappa\).

Endpoint beta laws are interpreted as above. The ratio bounds in (TR19) force \(3-4s\le\kappa\le4s\), so the listed beta parameters are nonnegative. More generally, any full weak posterior limit is fixed by every update, by continuity of (TR19), and hence is one of (TR29). To prove \(1\Rightarrow2\), take any weakly convergent posterior subsequence on the compact interval. The forecast identity forces its limit to satisfy
\[
 E(1+uZ)^{-\beta}=(1+u)^{-a},\qquad u\ge0.
\]
Differentiation at zero gives all moments \((a)_n/(\beta)_n\). Thus every subsequential limit is the same beta law. Implication \(2\Rightarrow3\) is (TR22), and \(3\Rightarrow1\) follows by integrating the logarithmic derivative over a fixed interval. No external Tauberian theorem is needed.

All angular moments then converge, and
\[
 \boxed{
 \overline\eta_0(R)\longrightarrow
 \frac{\Delta}{3s}+\frac{\kappa^2-3\kappa}{12s^2}.
 }
\tag{TR30}
\]
The actual infrared bound forces \(\kappa\le4\Delta-2\) whenever the index exists.

### 7.3 Target angle saturation implies slow variation

For this actual model,
\[
 \boxed{
 \overline\eta_0(R)\to\frac{\Delta}{3s}
 \quad\Longleftrightarrow\quad
 \overline K\text{ is slowly varying}
 \quad\Longleftrightarrow\quad
 \nu_R\Rightarrow\operatorname{Beta}(2s,\,2s-3/2).
 }
\tag{TR31}
\]
The reverse implications follow above. For the forward implication, (TR4) becomes
\(q'=q(3-q)+o(1)\), with bounded \(q\). Such a bounded solution tends to either \(0\) or \(3\). Indeed, for each small \(\delta>0\), its derivative is eventually strictly positive on \([\delta,3-\delta]\), strictly negative for \(q\le-\delta\), and strictly negative for \(q\ge3+\delta\). Boundedness excludes a late visit to the lower outer region. The upper outer region can only be exited downward. The middle interval can be crossed upward at most once after these signs hold. Sending \(\delta\downarrow0\) leaves the two limits.

The alternative \(q\to3\) contradicts
\(\overline K(R)\le CR^{4\Delta-2}\), whose exponent is below \(2\). Hence \(q\to0\), proving (TR31).

No bump-variance bound or non-Gaussian band is used. Slow variation still does not imply a nonzero amplitude limit.

## 8. A relative-tensor amplitude criterion and a nonselection boundary

Let \(M_s(x)=\mu_s([0,x])\). In the interior beta regime, write
\[
 a=2s-\kappa/2,\qquad b=\beta-a.
\]
The physical variable \(Y=x/R^2=(1-Z)/Z\) converges to the beta-prime density
\[
 \frac{y^{b-1}(1+y)^{-\beta}}{B(b,a)}\,dy.
\]
On a compact interval in \(y\), the relation between posterior and base measure therefore gives
\[
 \boxed{
 \frac{A_s R^{3-4s}M_s(R^2y)}{\overline K(R)}
       \longrightarrow\frac{y^b}{bB(b,a)},\qquad y>0.
 }
\tag{TR32}
\]
No tail interchange is required: multiplication by \((1+y)^\beta\) is bounded on this interval, and the limiting beta law has no boundary atoms.

For the stationary exponent, \(a_0=2s\), \(b_0=2s-3/2\), this yields the one-source amplitude criterion
\[
 \boxed{
 \overline K(R)\to K_*\in(0,\infty)
 \quad\Longleftrightarrow\quad
 M_s(x)\sim
 \frac{K_*}{A_s b_0B(b_0,a_0)}\,x^{b_0}.
 }
\tag{TR33}
\]
The forward implication is (TR32). Conversely, integrate the positive Stieltjes measure by parts:
\[
 \int_0^\infty(R^2+x)^{-\beta}\mu_s(dx)
   =\beta\int_0^\infty M_s(x)(R^2+x)^{-\beta-1}\,dx.
\]
Insert the stated asymptotic and put \(x=R^2y\). The finite initial part is negligible; the tail is dominated by a constant times
\(y^{b_0}(1+y)^{-\beta-1}\), since \(0<b_0<\beta\). The beta integral gives (TR33), including its constant.

The cumulative quantity is an explicit count of the original relative fourth tensor with the Dirichlet dispersion weight in (TR17). Its required asymptotic is not proved. It concerns one original source, not full field-law convergence.

### 8.1 Positive transport admits persistent oscillation

The following examples delimit closure from the transform. They are positive Stieltjes measures; they are not asserted to arise from an Ising fourth tensor with its entire matrix hierarchy.

Choose \(0<\varepsilon<1\), and let
\[
 \mu(dx)=2\delta_0(dx)+
       x^{b_0-1}\{1+\varepsilon\cos(\omega\log x)\}\,dx.
\tag{TR34}
\]
It is positive, locally finite, has the same microscopic atom, and has a finite transform for every \(R>0\). Its pure-power quantity is
\[
 K_\mu(R)=2A_sR^{3-4s}
 +A_s\left[B(b_0,a_0)+
 \varepsilon\Re\left\{
 R^{2i\omega}\int_0^\infty
 y^{b_0-1+i\omega}(1+y)^{-\beta}\,dy
 \right\}\right].
\]
The oscillating coefficient is nonzero for all sufficiently small positive \(\omega\), by dominated convergence to the positive beta integral at \(\omega=0\). Hence \(K_\mu\) stays in a positive finite band but does not converge. Its rescaled posterior approaches a nonconstant periodic orbit of the exact flow.

For sufficiently small \(\varepsilon\), the scalar angle in (TR22) remains strictly between \(0\) and \(1\) at every sufficiently large scale. Thus positivity, that scalar angular range, an amplitude band, and the exact transport identities alone do not force a unique asymptotic orbit. Compatibility with every actual Ising four-tensor constraint is not claimed.

### 8.2 Complete beta selection does not fix the amplitude

Instead use the positive bounded slowly varying factor
\[
 L(x)=1+\varepsilon\sin(\log\log(e+x))
\]
in place of the oscillating factor in (TR34). Dominated convergence after \(x=R^2y\) gives
\[
 K_\mu(R)=A_sB(b_0,a_0)L(R^2)+o(1).
\tag{TR35}
\]
This amplitude stays in a positive band and has no limit. Nevertheless it is slowly varying, its posterior converges to
\(\operatorname{Beta}(a_0,b_0)\), and its angle tends to \(\Delta/(3s)\).

The choice \(L(x)=1/\log(e+x)\) gives the same posterior and angular limit with amplitude tending to zero. The relative asymptotic is paid directly: on \(y\ge R^{-1}\), \(L(R^2y)/L(R^2)\) is bounded by a fixed constant and converges to one at each fixed \(y>0\); the omitted interval has beta-weighted mass \(O(R^{-b_0}\log R)\). The microscopic atom is negligible in the same comparison.

These examples do not refute (TR33) or the critical Ising goal. An additional property of the actual measure (TR17) could exclude them. They separate posterior selection, slowly varying amplitude, and fixed nonzero amplitude.

## 9. Scope and next actual-model obligation

The new lower bounds concern actual angles and actual conditional pin energies, without an assumed limiting field or a defect floor:

* a positive fourth-angle budget is present in every fixed window from \(R\) to \(e^8R\);
* the all-strength actual pin-leaf budget has the same type of fixed-window lower bound for \(p>16/5\);
* the original infrared estimate forces positive full-tail mean centered pin energy, with an explicit density of energy-carrying scales;
* the actual center-averaged fourth law admits a bounded-rate coupling in which relative configurations must keep changing.

These normalized budgets can stay positive while total fourth mass tends to zero. The all-strength pin measure can also send its magnetic mass to unbounded dimensionless strength. Neither possibility is removed by spatial or angular normalization.

The probability flow reduces a possible all-scale dispersion limit to a rigid beta family and turns target-angle saturation into slow variation. The remaining actual-model obligation is to control the cumulative relative-tensor growth beyond its present bounds, sufficiently to select both its index and its slowly varying amplitude. Full rotational invariance, special conformal covariance, and regular variation were not assumed.

## 10. Source and derivation record

* [symmetry-08.md](symmetry-08.md): the complete actual-source proofs of the Mellin three-mark law, all-strength pin capture for \(p>16/5\), positive future budget, Stieltjes representation, and Fisher identity. The present note develops their scale consequences and transport, without relabeling their positivity inputs.
* [scale-pressure-02.md](scale-pressure-02.md), (S24)--(S35): the original fourth scale equation and logarithmic identity. The fixed-window bound and upper-bound-only average conclusions are new deductions, with the derivative range and actual infrared growth paid above.
* [symmetry-04.md](symmetry-04.md), Sections 2--4, 6--7, and 9: exact positive radius mixing, full Mellin center alias, and actual Poisson influence/infrared calculations. The variance estimate in (TR2) is explicitly derived from the paid convolution bound and source mass.
* Frozen Phase 1, [pinned-root-source-flux-and-whole-defect-boundary.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/pinned-root-source-flux-and-whole-defect-boundary.md), blob a5688d03ef921ff7eda9e95cd98717e75394dd36, previously read in full for this route: the Gaussian infrared input in the Poisson mixture. No new two-point critical exponent is claimed.
* [normalization-03.md](normalization-03.md), the complete source-functional and hyperbolic derivations adopted in symmetry-08: the fractional norm, source monotonicity, Hessian and Schur inequalities remain inherited.
* [symmetry-06.md](symmetry-06.md), Sections 4--5 and (J35)--(J44): exact common-center Feynman--Student representation and the transferred Poisson record separation. The Student lift uses that representation; continuing jumps use its original record restriction.
* Frozen Phase 1, [fourth-block-collision-separation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fourth-block-collision-separation.md), blob 69b2d6aa2cc34ae6d0581ffad514faed5881eb8b, previously read in full: the inherited record theorem and growth provenance. Its exponents and density are not newly claimed.

All probability-flow, coupling, fixed-point, regular-variation, amplitude-criterion, and counterexample calculations are given explicitly above. No independent audit of unchanged inputs or numerical test is used.



