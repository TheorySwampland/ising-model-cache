# Graphical heat-bath noise carrying the fourth cumulant

Author derivation, 2026-11-30. Consider the original rate-one single-site heat bath at \(\beta_c\). On its strict three-dimensional records, the complete graphical past up to time \(-R^{14/9}\) predicts a magnetization whose fourth cumulant is \(-(1+o(1))D_R\). The first Poisson chaos of the original update process vanishes whenever \(\inf_\ell\chi_\ell/\ell^2=0\). A separate Wiener expansion, using independent Gaussian seeds to generate the actual marked updates, locates the relative fourth-cumulant signal in degrees above \(c\log R\) on the same old history. Unit-duration seeds suffice for \(4/3<p_*<3/2\). The fixed-parameter local Langevin representation has the same old-history conclusion and the same range for its intrinsic Wiener expansion. An explicit varying auxiliary coefficient gives the stronger Wiener conclusion on every strict record for that diffusion. The estimates use the existing native-current lower bounds on \(D_R\) and allow \(D_R\to0\). [Problem and normalization](../input/problem.md) · [Earlier Brownian-noise estimate](coupled-noise.md)

## Influence of one physical update

Write \(Y=a\cdot\sigma\) for the positive probe with infinite-volume variance one, \(G(x)=\mu(\sigma_0\sigma_x)\), \(\chi_r=\sum_{|x|_\infty\le r}G(x)\), and \(D_R=3-\mu Y^4\). On a finite free box let \(P_t=e^{-tH}\) be the original heat bath, and use its actual variance \(V\le1\). The clock at \(i\) is a unit-rate Poisson process with an independent uniform mark at each update. Given the other spins \(\xi\), set the spin to plus exactly when the mark is below \(p_i(\xi)=\mu(\sigma_i=+\mid\xi)\). There is a constant \(p_0>0\) with \(p_0\le p_i\le1-p_0\). Using the same future marks preserves spin order. In finite volume an interval that refreshes every site with an oblivious plus mark has positive probability, so the equilibrium sample at time zero is a function of the marked past.

Let \(D_{-t,i,u}Y\) be the change of that sample's magnetization on inserting an update at time \(-t\). Use the full difference \(d_i f(\xi)=f(\xi,+)-f(\xi,-)\), and define
\[
 b_i(t)=\langle H\sigma_i,P_tY\rangle_\mu
       =2\mathbb E_\mu[p_i(1-p_i)d_iP_tY]\ge0 .
\]
Condition on \(\xi\), the previous value of \(\sigma_i\), and the inserted mark. The two evolutions after the insertion start ordered. Thus averaging the absolute difference in their final magnetizations gives the difference of their conditional means, with the direction of the initial flip. This proves
\[
 \int_0^1\mathbb E|D_{-t,i,u}Y|\,du=b_i(t),\qquad
 \mathbb E D_{-t,i,u}Y
    =\mathbb E_\mu[(\mathbf1_{\{u<p_i\}}-p_i)d_iP_tY].
 \tag{1}
\]
In particular, \(\int|\mathbb E D_{-t,i,u}Y|^2du\asymp_\beta b_i(t)^2\). The upper bound uses finite energy and positivity of \(d_iP_tY\). For the lower bound take \(0<u<p_0\), where the integrand inside the expectation has one sign and \(1-p_i\ge p_i(1-p_i)\). The first Poisson chaos variance is the integral of the squared add-one expectation. Consequently it is comparable in both directions to
\[
 \mathcal I_R=\int_0^\infty\sum_i b_i(t)^2\,dt .
 \tag{2}
\]
The signed and absolute kernels in (1) concern the original Bernoulli-valued heat-bath output. [Last–Penrose, Poisson Fock-space formula](https://arxiv.org/abs/0909.3205)

## Spatial estimate on the spin configuration cube

For each unoriented configuration edge \((i,\xi)\), give its squared gradient the conductance \(c_i(\xi)=\mu(\xi)p_i(\xi)(1-p_i(\xi))\), and call the resulting edge Hilbert space \(E\). The scalar heat operator is \(H=d^*d\). There is a positive edge operator \(H_1\) with \(H_1d=dH\) whose quadratic form couples different edge directions only at adjacent physical sites. Here is a construction that keeps the finite-volume constants uniform.

For distinct *nonadjacent* sites \(i,j\), fix the remaining spins \(\zeta\). The conditional probabilities at \(i,j\) factor. Give this configuration square the weight \(w_{ij}(\zeta)=\mu(\zeta)p_i(1-p_i)p_j(1-p_j)\), with both conditionals taken given \(\zeta\). Set \((d_1 v)_{ij}=d_i v_j-d_j v_i\) on these squares, counting each unordered pair once. The form is
\[
 \langle v,H_1v\rangle_E=\|d^*v\|_2^2+\|d_1v\|_w^2 .
\]
Indeed \(d_1d=0\). In \(d^*v=\sum_i h_i\) the \(i\)-th contribution at \(\sigma\) is \(h_i(\sigma)=\sigma_i c_i(\sigma_{\ne i})v_i(\sigma_{\ne i})/\mu(\sigma)\), with \(\|h_i\|_2=\|v_i\|_{E_i}\). On the fixed nonadjacent square, the contribution to \(\langle h_i,h_j\rangle\) is exactly \(w_{ij}(d_jv_i)(d_i v_j)\), by summing the four signs using conditional independence. The cross term in the curl cancels it. For adjacent sites the remaining pairing is at most \(\|v_i\|_{E_i}\|v_j\|_{E_j}\) in absolute value.

Let \(Wc=d(\sum_i c_i\sigma_i)\), so \(\|W\|\le1\), and set \(M(t)=W^*e^{-tH_1}W\). Then \(b(t)=M(t)a\) and \(a^{\mathsf T}M(t)a=\langle Y,HP_tY\rangle\). Choose a partition \(\sum_k\eta_k(i)^2=1\), supported in cubes of diameter \(C\ell\), with \(\sum_k(\eta_k(i)-\eta_k(j))^2\le C/\ell^2\) for neighboring sites, using normalized overlapping tents. Diagonal terms of the edge form add exactly under this partition. Each uncancelled cross term is multiplied in the difference by \(-\tfrac12\sum_k(\eta_k(i)-\eta_k(j))^2\). Bounded degree gives
\[
 \sum_k\langle\eta_kv,H_1\eta_kv\rangle
      \le\langle v,H_1v\rangle+C\ell^{-2}\|v\|^2.
\]
The variance of \(\sum_i\eta_k(i)c_i\sigma_i\) is at most \(C\chi_\ell|\eta_kc|^2\), by zero-field free domination, the row sum bound and fixed-factor comparison of \(\chi\). Applying \(d^*\) in \(\langle W(\eta_kc),\eta_kv\rangle\), followed by Cauchy–Schwarz over the blocks, proves
\[
 |\langle Wc,v\rangle|^2
 \le C\chi_\ell|c|^2
       \big[\langle v,H_1v\rangle+C\ell^{-2}\|v\|^2\big].
\]
Apply this to \(v=e^{-tH_1}Wc\). Spectral calculus bounds its energy by \(Ct^{-1}\langle Wc,v\rangle\) and its squared norm by \(\langle Wc,v\rangle\). Therefore
\[
 \|M(t)\|\le C\chi_\ell(t^{-1}+\ell^{-2}),\qquad
 \mathcal I_R\le C_\varphi E_R,\qquad
 E_R=\min\!\left(1,\inf_{\ell\ge1}
           \left\{\frac{\ell^2}{\chi_R}+\frac{\chi_\ell}{\ell^2}\right\}\right).
 \tag{3}
\]
For the second bound split (2) at \(t_0=\ell^2\). The early part costs at most \(t_0|a|^2\). For \(t\ge t_0\), split \(W^*e^{-tH_1}\) at \(t_0\) to get \(|M(t)a|^2\le\|M(2t_0)\|a^{\mathsf T}M(2t-2t_0)a\). The latter quadratic form integrates to \(V/2\) after the time shift. The same argument with \(t_0=0\) bounds (2) by \(V/2\). Finally \(|a|^2\asymp_\varphi1/\chi_R\). This is the discrete spin-edge counterpart of the localization for a gradient diffusion. [Compact-probe variance comparison](slow-force-response.md) · [Continuous edge estimate, equation (4)](coupled-noise.md)

At fixed \(R\) the finite-box estimates transfer to the stationary infinite free state. Couple all boxes using the same marks. At any fixed site the samples in all larger boxes are sandwiched between the stationary processes in a smaller box with fixed plus and minus boundaries, by starting from ordered extreme configurations in the past. Their expected spin difference tends to zero upon exhausting the smaller box. Critical uniqueness thus gives convergence of every fixed local sample in \(L^p\). Orthogonal noise projections pass by \(L^2\) contraction, and two fixed time marginals pass in the same coupling. Whenever \(\inf_\ell\chi_\ell/\ell^2=0\), (3) and \(\chi_R\to\infty\) imply \(\mathcal I_R\to0\). The unit's logarithmic infrared improvement implies this condition, subject to the status recorded for its proof. [Critical uniqueness](https://arxiv.org/abs/1311.1937) · [Infrared estimate (2)](coulomb-rate.md)

## Memory of the same magnetic observable

Let \(M_T^Y=\mathbb E[Y_0\mid\text{all update marks up to }-T]=P_TY(\sigma_{-T})\). Its mean-square prediction error is \(v_T=V-\langle Y,P_{2T}Y\rangle=\int_0^{2T}a^{\mathsf T}M(t)a\,dt\). On a strict record choose the envelope exponent \(p_*<p'<3/2\), with \(p'>1\). The corresponding bound \(\chi_\ell\le C\chi_R(\ell/R)^{3-p'}\) holds for \(1\le\ell\le R\). For \(1\le t\le cR^2\), take \(\ell\asymp\sqrt t\) in (3), and use \(\|M(t)\|\le1\) below time one. The envelope at unit radius covers that early part. This yields
\[
 v_T\le C_{\varphi,p'}\left(\frac{1+T}{R^2}\right)^{(3-p')/2},
 \qquad 0\le T\le cR^2 .
 \tag{4}
\]
This statement concerns prediction of the whole positive spin probe from its own physical history. [Strict-record envelope](response-intersection.md)

The same calculation sharpens (3) on these records to
\[
            \mathcal I_R\le C_{\varphi,p'}\,x_R,\qquad x_R=\chi_R/R^2 .
 \tag{4a}
\]
For \(1\le t\le R^2\), (3) gives \(\|M(t)\|\le C\chi_R R^{-(3-p')}t^{(1-p')/2}\). Integrating its **square** against \(|a|^2\le C/\chi_R\) costs \(C\chi_R R^{-2(3-p')}\int_1^{R^2}t^{1-p'}\,dt\le Cx_R\). Time below one costs \(O(1/\chi_R)=O(x_R)\) by the record envelope. The tail from \(R^2\) costs \(\|M(2R^2)\|V/2\le Cx_R\) by the split-semigroup argument following (3). Thus the normalized magnetic prediction can have a small error on a positive fraction of the diffusive time while its entire one-update noise energy tends to zero.

Both \(Y\) and its conditional mean have uniform sub-Gaussian tails, by the positive-probe zero-field bound and conditional Jensen. Subtract the conditional-mean-zero term \(4(M_T^Y)^3(Y-M_T^Y)\) in the fourth-power difference. The remainder is \((Y-M_T^Y)^2[Y^2+2YM_T^Y+3(M_T^Y)^2]\). Truncating \(|Y|+|M_T^Y|\) at \(C\sqrt{\log(e/v_T)}\) bounds its expectation by \(C v_T\log(e/v_T)\), including the tail by Cauchy–Schwarz. The difference between the squared variance terms costs \(O(v_T)\). Consequently
\[
 |\kappa_4(M_T^Y)-\kappa_4(Y)|\le C v_T\log(e/v_T),\qquad
 \kappa_4(M_{R^{14/9}}^Y)=-(1+o(1))D_R .
 \tag{5}
\]
Indeed \(D_R\ge c_\varphi R^{-1/3}[\log(2+R)]^{-2}\) on these records, whereas (4) at \(T=R^{14/9}\) has exponent \(2(3-p')/9>1/3\). All estimates use \(p'\) fixed along the records. The four-source lower bound transfers to the fixed probe by translation, the positive four-point kernel and the fixed-shape comparison. [Same-record tetrahedral floor, equation (1)](../../critical-3d-ising-lorentzian/work/tetrahedron-occupation.md) · [Fixed-probe transfer](slow-force-response.md)

An unbounded sequence is also available without the strict-branch hypothesis. On every ordinary SQ record the inner envelope holds with exponent \(p'=3/2\) and the same tetrahedral lower bound holds. Use
\[
                  T_R=R^{14/9}/[\log(2+R)]^6 .
 \tag{5a}
\]
Then (4) gives \(v_{T_R}\log(e/v_{T_R})=O(R^{-1/3}[\log(2+R)]^{-7/2})=o(D_R)\). The squared estimate (4a) also holds with \(p'=3/2\) because its time power \(1-p'\) is still greater than \(-1\). These statements apply to the ordinary SQ sequence irrespective of the actual value of \(p_*\). [Ordinary SQ envelope and susceptibility](coupled-noise.md)

## Wiener expansion of the physical update record

For a chosen \(\Delta>0\), represent the marked Poisson process at each site in each past interval of length \(\Delta\) by a separate independent standard normal seed. A measurable map produces the Poisson count, its uniform times and its uniform marks. The following bounds are uniform over such maps. Write \(P_{[1,m]}^{W}\) for projection onto Wiener degrees 1 through \(m\) in these seeds. Choose \(T\) at a cell boundary. The bounds apply to \(X=Y\) and \(X=M_T^Y\).

Let \(X^{(j)}\) denote resampling the entire \(j\)-th cell, and write \(I_j(X)=\mathbb E|X-X^{(j)}|\). For \(Y\) and \(j=(i,I)\), (1) gives
\[
 I_j(Y)\le2\int_I b_i(t)\,dt,\qquad
 \sum_j I_j(X)^2\le4\Delta\mathcal I_R .
 \tag{6}
\]
To prove the first inequality, interpolate inside the cell from its original pattern to an independent replacement. Give each point in both patterns an independent uniform priority. As the parameter runs from zero to one remove old points and insert new ones in priority order. At every parameter the remaining pattern is Poisson with the original intensity. The insertion formula for Poisson measures applied to each jump thus bounds the mean absolute endpoint change by twice the integrated mean absolute add-one difference. For \(M_T^Y\) resampling a recent cell does nothing. For an older cell, average the common future in the two copies and use conditional Jensen. Finally use Cauchy–Schwarz on each interval in (6).

For \(0<\theta<1\) put \(\delta=(1-\theta)/(1+\theta)\). For any Lipschitz \(f\),
\[
 \|P_{[1,m]}^W f(X)\|_2^2
 \le \theta^{-m}
 \big[4\operatorname{Lip}(f)^2\Delta\mathcal I_R\big]^\delta
 \operatorname{Var}(f(X))^{1-\delta}.
 \tag{7}
\]
Indeed enumerate the countable covered cells and let \(d_j\) be the Doob differences of the centered readout. The Gaussian Mehler operator \(U_\theta\) commutes with all initial-segment conditional expectations. Its pairing with the readout is the sum of its pairings with \(d_j\). Gaussian hypercontractivity and interpolation give \(\langle d_j,U_\theta d_j\rangle\le\|d_j\|_{1+\theta}^2\le(\mathbb E|d_j|)^{2\delta}\|d_j\|_2^{2(1-\delta)}\). Resampling the current seed gives \(\mathbb E|d_j|\le I_j(f(X))\). Sum by Hölder and use \(\sum_j\|d_j\|_2^2=\operatorname{Var}(f(X))\). The Mehler weights are \(\theta^q\) at degree \(q\), yielding (7). This proof uses hypercontractivity of the Gaussian seeds. The intrinsic Poisson first-chaos result is (1)–(3). [Gross, Gaussian hypercontractivity](https://doi.org/10.2307/2373688)

In particular with \(\Delta=1\), every fixed Wiener degree of the real heat-bath magnetization has vanishing variance when \(E_R\to0\), including the first and third. More quantitatively, put \(L=P_{[1,m]}^W X\), \(Z=X-L\), and \(B\ge2\). Equations (6)–(7) imply
\[
 |\kappa_4(X)-\kappa_4(Z)|
 \le C(1+B^2)(3/\theta)^m(\Delta\mathcal I_R)^\delta
         +C e^{-cB^2}
 \tag{8}
\]
whenever \((3/\theta)^m(\Delta\mathcal I_R)^\delta\le1\), with constants uniform in this range at fixed \(\theta\). To see the exponent in (8), use orthogonality to write \(\mathbb E[LX^3]=\langle L,P_{[1,m]}^W X^3\rangle\). Clip the cubic to a constant outside either end of \([-B,B]\), at a Lipschitz cost \(3B^2\) and an \(L^2\) error \(Ce^{-cB^2}\). Apply (7) to \(X\) and the clipped cubic. For the terms containing at least two factors \(L\), use \(\|L\|_4^2\le3^m\|L\|_2^2\) by Gaussian hypercontractivity, the bounded fourth moment of \(X\), and the stated range of parameters. The variance-square difference is \(O(\|L\|_2^2)\).

There are two quantitative applications to \(X=M_T^Y\). In both take \(T\) to be \(R^{14/9}\) rounded down to a cell boundary and \(B^2=C_0\log R\) with large fixed \(C_0\).

* On every strict record use \(\Delta=R^{-1/2}\), \(\theta=1/10\) and \(m=\lfloor(\log R)/100\rfloor\). Since \(\mathcal I_R\le1/2\), the first term of (8) is \(O((1+\log R)R^{-9/22+(\log30)/100})=o(D_R)\) by the same \(R^{-1/3}\) floor. The refinement changes the time partition of the independent seeds. The Gibbs law, the update rate and the prediction time are physical.
* For \(4/3<p_*<3/2\), take \(\Delta=1\) and \(m=\lfloor c_0\log R\rfloor\) for some fixed \(c_0>0\). On a strict record put \(J_R=\chi_R^2/R^3\). The Gaussian-weighted bubble is \(O(J_R)\), hence the first tetrahedral bound gives \(D_R\ge c/[J_R(1+\log(2+J_R))^2]\). Its numerator is comparable to \(J_R\), and its squared bubble denominator is \(O(J_R^2)\). For any \(4/3<p<p_*\), the axial envelope gives \(\chi_R\le C_p R^{3-p}\). By (4a), \(J_R\mathcal I_R^\delta\le C R^{3-2p+(1-p)\delta}\). At \(\delta=1\) the exponent is \(4-3p<0\). Choose \(\theta>0\) small so the exponent is still \(-c_1<0\), then take \(c_0\log(3/\theta)<c_1/2\). This proves (8) is \(o(D_R)\) with unit-time cells. More generally \(J_R x_R^\delta(3/\theta)^m(1+\log R)^3\to0\) suffices, even in the absence of an axial power improvement. [Strict-record weighted bubble](../../critical-3d-ising-lorentzian/work/intact-thermal-bound.md) · [Tetrahedral bound, first part of (1)](../../critical-3d-ising-lorentzian/work/tetrahedron-occupation.md)

Thus in either case the variable \(Z\), built entirely from noise before \(-T\) in orders above \(m\), satisfies
\[
                  \kappa_4(Z)=-(1+o(1))D_R .
 \tag{9}
\]

## Intrinsic Brownian driving and the sign of the contraction

For a direct SPDE version use the stationary local Langevin lift at any fixed \(s>1\), with the linear magnetic readout \(C_a\). Its fourth cumulant equals \(-D_R\) exactly, and its variance tends to one. Equations (4)–(5) hold for \(\mathbb E[C_a\mid W_{\le-T}]\) using the gradient-semigroup matrix in the earlier Brownian derivation, its estimate \(\|M(t)\|\le C_s\chi_\ell(t^{-1}+\ell^{-2})\), and \(|c_a|^2\asymp_s\chi_R^{-1}\). Its first Wiener variance is \(A_1=2\int_0^\infty |M(t)c_a|^2dt\), which satisfies \(A_1\le C_s x_R\) by (4a)'s proof. The \(o(D_R)\) bound in (8) and (9) therefore holds for this past readout on the fixed-parameter range \(4/3<p_*<3/2\). In detail, write the readout as \(P_TC_a(z_{-T})\). The cooperative Jacobian gives \(|\nabla P_t(f(P_TC_a))|\le\operatorname{Lip}(f)\nabla P_{t+T} C_a\) coordinatewise. The correlated Brownian martingale pairing of two copies is bounded by \(\operatorname{Lip}(f)^2\) times the tail of the positive derivative pairing for \(C_a\) on \([T,\infty)\). Its full value is at most \(C A_1^\delta\) by the Brownian estimate. This gives \(\|P_{[1,m]}^W f(X)\|_2^2\le C\theta^{-m}\operatorname{Lip}(f)^2 A_1^\delta\), sufficient for the clipped-cubic proof of (8). The Wiener degrees here refer directly to the space-time white noise of the local equation. [Exact spin readout, equations (2)–(3)](lattice-langevin.md) · [Brownian pairing and energy, equations (1)–(4)](coupled-noise.md)

Every strict record also admits (9) for this intrinsic white noise if \(s_R^2=K\log(2+R)\) with sufficiently large fixed \(K\). The previously derived activated-noise bound gives \(A_1\le CR^{-3/2}\) there. To verify the *same* old-time cutoff uniformly as \(s\) varies, retain the coefficients in the continuous localization proof. The covariance of a local row-linear probe is at most \(Cs^2\chi_\ell\) times its squared coefficient norm, since \(z=Q\sigma+\xi\) and \(\|Q\|^2\le C s^2\). The off-diagonal row sums of \(Q\operatorname{diag}(\operatorname{sech}^2)Q^\mathsf T\) are \(O(s^2)\) by bounded degree and finite incidence. Thus the localized inequality gives \(\|M(t)\|\le Cs^2\chi_\ell(t^{-1}+s^2/\ell^2)\) with an absolute constant at fixed \(\beta_c\). Take \(\ell\asymp s\sqrt t\) for \(t\ge1\), and use \(|c_a|^2\le C/(s^2\chi_R)\). Integration up to \(2T\) now gives \(v_T\le C[s^2(1+T)/R^2]^{(3-p')/2}\) whenever \(s\sqrt{2T}\le cR\), using \(\|M(t)\|\le1\) for \(t<1\). At \(T=R^{14/9}\) the extra fixed power of \(\log R\) is absorbed by the strict inequality \(2(3-p')/9>1/3\). Applying (8) with the Brownian bound above, \(\theta=1/10\), and \(m=\lfloor\log(R)/100\rfloor\) gives (9). This clock refers to the displayed, \(s_R\)-dependent stationary local diffusion. The spin equilibrium marginal remains the given critical model at every \(R\). [Activated first-chaos bound (5) and its choice of \(s_R\)](coupled-noise.md)

With the time of (5a), the same conclusion holds on every ordinary SQ record for the intrinsic diffusion with \(s_R^2=K\log(2+R)\), and for the heat bath with \(\Delta=R^{-1/2}\). For the former, the time-error bound is \(O(R^{-1/3}[\log(2+R)]^{-11/4})\) after multiplication by \(\log(e/v_{T_R})\), still \(o(D_R)\). The first-chaos bound uses only \(\chi_R\gtrsim R^{3/2}\) on these records. If \(p_*>4/3\), fixed \(s\) and unit-time heat-bath seeds suffice on the same ordinary records. In the proof of the fixed-parameter case the ordinary weighted bubble bound \(O(J_R\log(2+R))\) inserts only additional logarithms in the tetrahedral estimate, absorbed by the strictly negative power \(3-2p+(1-p)\delta\). Thus the endpoint \(p_*=3/2\) is included at time (5a). [Ordinary-record bubble estimate](../../critical-3d-ising-lorentzian/work/intact-thermal-bound.md)

With fixed \(s\), or fixed unit-time seeds for the physical heat bath, there is also a relative conclusion throughout \(1<p_*<3/2\). Write \(X\) for the prediction from time \(-R^{14/9}\), \(L=P_{[1,m]}^W X\) and \(Z=X-L\). For a suitable \(m=\lfloor c_0\log R\rfloor\) at least two of the four factors in the signed cumulant can be restricted to orders above \(m\), in the precise combination
\[
 6\kappa(L,L,Z,Z)+4\kappa(L,Z,Z,Z)+\kappa_4(Z)=-(1+o(1))D_R .
 \tag{9a}
\]
In fact the missing terms are \(\kappa_4(L)+4\mathbb E[L^3 Z]\), since \(\mathbb E LZ=0\). By hypercontractivity \(\|L\|_6\le5^{m/2}\|L\|_2\) and \(\|L\|_4\le3^{m/2}\|L\|_2\). Equations (4a), (7) and their fixed-\(s\) analogues bound these missing terms by \(C_\theta^{m+1}x_R^{3\delta/2}\) for \(x_R\le1\). The same-record native path estimate gives \(D_R\ge c x_R/\log(2+R)\). For \(1<p<p_*\) one has \(x_R\le C_pR^{1-p}\). Choose \(\delta>2/3\) and then \(c_0>0\) small, so the error is \(o(D_R)\). This argument retains mixed terms with two or three high factors. [Same-record native path bound used below equation (4)](../../critical-3d-ising-lorentzian/work/tetrahedron-occupation.md)

In every Wiener realization of (9), fourth-moment positivity on each homogeneous chaos forces a signed interaction between different retained orders. More precisely let \(Z_q\) be the \(q\)-th homogeneous component. There is a *finite* set of sign changes among degrees \(q>m\) that increases the fourth cumulant by at least \((1-o(1))D_R\), leaving the variance fixed. This identifies the effect of mixed contractions even when a randomized infinite expansion has poor integrability.

To prove it, choose \(k>m\) so that \(\sum_{q>k}\|Z_q\|_2^2=o(D_R)\), with an arbitrary deterministic vanishing relative tolerance along the records. Randomize independent fair signs on \(m<q\le k\) and keep \(H=Z-\sum_{m<q\le k}Z_q\) unchanged. The resulting variable is in \(L^4\) for every choice of these finitely many signs. Its fourth moment averaged over the signs is
\[
 \mathbb E H^4+6\sum_q\mathbb E(H^2 Z_q^2)
       +\sum_q\mathbb E Z_q^4+6\sum_{q<r}\mathbb E(Z_q^2 Z_r^2)
 \ \ge\ 3\left(\sum_q\|Z_q\|_2^2\right)^2 .
 \tag{10}
\]
All sums in (10) are over the randomized degrees. The Gaussian multiple-integral product formula gives \(\mathbb E Z_q^4\ge3\|Z_q\|_2^4\) and \(\mathbb E Z_q^2 Z_r^2\ge\|Z_q\|_2^2\|Z_r\|_2^2\) for \(q\ne r\), since the excess terms are squared kernel contractions. The right side is \(3\operatorname{Var}(Z)^2-o(D_R)\). Some choice of signs achieves this average or more. The terms deleted by sign averaging are exactly those with an odd multiplicity of at least one randomized degree. Analytically reversing their signs need not produce a spin observable. The original spin process is the source of the signed value in (9). [Wiener product and contraction formula](https://arxiv.org/abs/1112.5070)

## A signed measurement on the stationary trajectory

There is a positive sampling experiment for the *unmodified* physical dynamics. In the fixed-\(s\) local Langevin equation set \(g_t=P_t C_a\), \(V_t=\rho(g_t^2)\), \(q_i(t,z)=2(\partial_i g_t(z))^2\), and \(Q_t=\sum_i q_i(t,\cdot)\). The readout is centered at zero field. For \(T\ge0\),
\[
 -\kappa_4(g_T)=-6\int_T^\infty
                  \operatorname{Cov}_\rho(g_t^2,Q_t)\,dt,\qquad
                    \int_T^\infty \rho Q_t\,dt=V_T .
 \tag{11}
\]
Indeed \(-\partial_tV_t=\rho Q_t\), and \(-\partial_t\rho(g_t^4)=6\rho(g_t^2Q_t)\) by gradient integration by parts. Integrate and subtract at the upper endpoint where the centered prediction vanishes. Equivalently \(Q_t\) is the predictable quadratic variation rate of the magnetic prediction martingale, evaluated at age \(t\). Each \(q_i\) uses one actual site or bond Brownian motion. In infinite volume (11) also has the intrinsic martingale interpretation. The finite boxes on the common driving converge at fixed \(R\) in \(L^4\), by local convergence and the uniform Gaussian-mixture moments. Doob's inequality and the Brownian martingale inequalities then give convergence of their prediction martingales in maximum \(L^4\) and of their representing integrands in \(L^4(\Omega;L^2(dt\,di))\). These bounds pass the two integrals in (11) by Cauchy–Schwarz. The finite-box interpretation already gives the inequalities below uniformly in sufficiently large boxes.

Equation (9) can be read directly in this adapted integrand. Write \(A_t=g_t(z_{-t})\), \(u_{t,i}=\sqrt2\,\partial_i g_t(z_{-t})\), and \(P^W_{>m},P^W_{\ge m}\) for projection off the indicated lower Wiener degrees. On either of the intrinsic Brownian parameter ranges of (9),
\[
 -6\int_T^\infty
     \operatorname{Cov}\!\left((P^W_{>m}A_t)^2,\,
                        \sum_i |P^W_{\ge m}u_{t,i}|^2\right)dt
           =(1+o(1))D_R .
 \tag{11a}
\]
To see the one-degree shift, write each multiple Wiener integral as a last-time Itô integral. Its predictable integrand belongs to the preceding homogeneous degree at almost every time, and the series converges by Itô isometry. Conditional expectation on an initial time interval commutes with the homogeneous projections, by restriction of the integral kernels to that interval. Hence the older prediction martingale for the variable \(Z\) of (9) is \(P^W_{>m}A_t\), and its predictable integrands are exactly \(P^W_{\ge m}u_{t,i}\). Itô's fourth-power formula gives (11a) from (9), with the same variance-normalization calculation as in (11). In particular the signed effect is present in the high Wiener orders of the actual adapted local magnetic response.

Draw \(t\ge T\) and a row \(i\) with probability \(\rho q_i(t)\,dt/V_T\). In the first experiment draw the equilibrium state \(z\). In the second draw its \(q_i(t,z)\)-weighted law. Both report \(g_t(z)^2\). The difference of their mean reports is precisely \(-\kappa_4(g_T)/(6V_T)\). In particular the discrepancy of these two positive sampling laws has a directly testable consequence. For \(T=R^{14/9}\) on the strict records there exists a deterministic \(0\le b_R\le C\log(e^2/D_R)\) such that
\[
 {\mathbb P}_{\rm equilibrium}(g_t^2>b_R)
       -{\mathbb P}_{\rm weighted}(g_t^2>b_R)
       \ \ge\ c\,\frac{D_R}{\log(e^2/D_R)} .
 \tag{12}
\]
The equilibrium readout has a uniform exponential tail in its square by conditional Jensen. Clip both reports at \(B=C_0\log(e^2/D_R)\), increasing \(C_0\) so that the unweighted clipping error is at most one quarter of the mean discrepancy given by (5). The positive weighted tail can only increase the clipped difference relative to this lower estimate. Integrate the difference of tail probabilities over \([0,B]\) to get (12). At this same threshold a set of time-row pairs with sampling probability at least \(c'D_R/\log(e^2/D_R)\) has conditional tail loss at least \(c'D_R/\log(e^2/D_R)\), since each conditional difference is at most one. Equations (11)–(12) place a signed magnetic response in the genuine distant driving history, including cases where the first and third Brownian chaoses vanish. The analogous lower bound for the variance of the local susceptibility conditioned on the squared prediction follows by Cauchy–Schwarz. Explicitly, averaging with the displayed distribution of \((t,i)\) gives
\[
 \mathbb E_{t,i}\!\left[
   \operatorname{Var}_\rho\!\left(
      \mathbb E_\rho\!\left[\frac{q_i(t,\cdot)}{\rho q_i(t)}
                                       \,\middle|\,g_t^2\right]\right)
                      \right]\ge cD_R^2 ,
\]
using the uniform bound on \(\operatorname{Var}_\rho(g_t^2)\). An infinite conditional variance is allowed in this last inequality. Pairs of zero weight are omitted.

There is a spin version of (11)–(12) with positive weights throughout. Now \(g_t=P_tY\), \(\rho=\mu\). At fixed \(t\) and site \(i\), draw an equilibrium spin configuration \(\sigma\) and a heat-bath update \(\sigma'\) at \(i\), including self-transitions. The joint law of the two configurations is symmetric. Weight this pair by \(q_i=(g_t(\sigma')-g_t(\sigma))^2\), then report \(((1-U)g_t(\sigma)+Ug_t(\sigma'))^2\) with \(U\) independent uniform on \([0,1]\). The equilibrium experiment reports \(g_t(\sigma)^2\) without the weighting. The time-row law is again \(\mathbb E q_i\,dt/V_T\). Indeed \(-V_t'=\sum_i\mathbb E q_i\) and symmetry gives
\[
 -\partial_t\mu(g_t^4)
  =2\sum_i\mathbb E[q_i(g_t(\sigma)^2+
                       g_t(\sigma)g_t(\sigma')+g_t(\sigma')^2)]
  =6\sum_i\mathbb E[q_i((1-U)g_t(\sigma)+Ug_t(\sigma'))^2].
\]
Thus the difference of mean reports equals \(-\kappa_4(g_T)/(6V_T)\) exactly. The interpolation integrates the true finite spin jump. With this report in the weighted experiment, the same clipping proof gives (12) on the original rate-one clock. To prove the field assertion using (11), a signed mean discrepancy bounded below on unbounded records is still required. The magnitude in (12) inherits the original \(D_R\) floor and can vanish.
