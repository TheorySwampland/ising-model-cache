# Transverse visits of the critical lattice Langevin response

2026-11-30. Stopping visits of the original lattice Langevin response at the side of a width-\(w\) cylinder bounds its time-integrated response to magnetic gradients by \(C\chi_w\) in operator norm. It even suffices to stop on a retained visit to a single external parallel cylinder. On unbounded scales of the branch \(p_*=1\), a response trajectory with both endpoints in a long rod visits a proportion tending to one of a growing two-dimensional array of disjoint parallel rods. In each rod counted here, the trajectory has visits at many different sites retained using its actual local spin response. Averaging the magnetizations of these same rods gives a lower bound on the duration of the trajectory. There is also a fixed-aspect exit estimate for endpoints selected in a dyadic separation window. All statements use the full evolving environment. [Lattice Langevin equation](lattice-langevin.md) · [Positive response and physical endpoint identity](langevin-response.md)

## A path bound from a displaced spin readout

Write \(Y=a\cdot\sigma,\ W=b\cdot\sigma\) for nonnegative sources, and let \(B=\operatorname{supp} b\). In a finite free box take the stationary positive response measure \(\Theta_h^{aa}\) in a physical field \(h\), with the no-visit Gaussian term removed. Its total mass is \(\operatorname{Var}_hY\). At a visit to site \(i\) at time \(u\), retain the visit independently with probability
\[
 \alpha_r(v)=\frac{r^2v}{1-r^2+r^2v},\qquad
 v=\operatorname{sech}^2(\ell_i\cdot z_u),\quad 0<r<1.
\]
Let \(N_r(B)\) count distinct sites in \(B\) with at least one retained visit. For \(0<q\le1\),
\[
 \Theta_h^{aa}\big[(1-q)^{N_r(B)}\big]
 \le \operatorname{Var}_h(Y-W)
           +\big((qr^2)^{-1}-1\big)\sum_i b_i^2 .                 \tag{1}
\]
Choose a random subset \(J\subset B\) at site density \(q\), independently of the response. The one-form variational bound for marked visits gives, for fixed \(J\), an upper bound on the mass of paths missing all retained sites of \(J\) by the mean conditional variance of \(Y\) after observing noisy signs \(\zeta_i\) there. Each sign has conditional mean \(r\sigma_i\) and they are conditionally independent. Use the spin estimator \(\widehat W=\sum_{i\in J}b_i\zeta_i/(qr)\), shifted by the constant \(\mathbb E_h(Y-W)\). Averaging over the mask and observations at fixed spins makes the estimator unbiased for the shifted \(W\), with noise variance \(((qr^2)^{-1}-1)\sum b_i^2\). Averaging the path avoidance probability gives the left side of (1). This argument allows overlapping supports of \(a,b\). Below their supports are disjoint. [Marked one-form comparison (1)–(2)](response-intersection.md) · [Pinning and conditional variance (4)](visited-environment.md)

## Variance of a long rod and its translate

Use the infinite-volume critical free covariance \(G\). Write \(Q_w=\{0,\ldots,w-1\}^2\), \(A=\{0,\ldots,L-1\}\times Q_w\), and \(A_v=A+(0,v)\) for a transverse integer vector \(v\). Let \(X_v=\sum_{x\in A_v}\sigma_x\), \(V=\operatorname{Var}_0X_0\) and \(S_u=\chi_u/u^2\). For \(w\le D\le L\) put
\[
 H(w,D)=\sum_{0\le j\le\lfloor\log_2(D/w)\rfloor}S_{2^jw}.
\]
Uniformly in integers \(L\ge 8w\ge 8\), and in shifts \(\|v\|_\infty\le D\),
\[
 V\asymp Lw^4H(w,L),\qquad
 \operatorname{Var}_0(X_0-X_v)\le CLw^4 H(w,D).                     \tag{2}
\]

Here are the details at arbitrary scales. Put \(g(n)=G(ne_1)\). The MMS inequalities give \(g(|x|_1)\le G(x)\le g(|x|_\infty)\). A fixed-volume fraction of the cube has \(|x|_1\le n\), so \(ng(n)\le CS_n\). The sliding-scale infrared bound gives \(S_m\le CS_n\) for \(m\ge n\). Finally the positive axial transfer measure gives
\[
 0\le g(n)-g(n+k)\le C(k/n)g(\lfloor n/2\rfloor),\qquad k,n\ge1,
\]
by integrating \(\lambda^n(1-\lambda^k)\le C(k/n)\lambda^{\lfloor n/2\rfloor}\) on \([0,1]\). These are bulk two-point estimates at the physical temperature. [Aizenman–Duminil-Copin, Proposition 5.1, Proposition 5.3 and Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5)

For axial separations at most \(2w\), the pair sum of \(A\) costs at most \(CLw^2\chi_{2w}\). It is at least \(cLw^2\chi_{\lfloor w/8\rfloor}\) for large \(w\), by overlapping translated rods. These two bounds have order \(Lw^4 S_w\) by the sliding-scale inequality and monotonicity of \(\chi\). For larger axial separation \(n\) the upper bound per separation is \(CLw^4g(n)\). For \(2w\le n\le L/2\) the corresponding lower bound is \(cLw^4g(2n)\). Summing gives (2)'s first comparison. In detail, grouping \(n\ge w\) dyadically and using \(ng(n)\le CS_n\) gives the upper bound. For the reverse comparison, the count of lattice shells gives \(\chi_R\le\chi_w+C\sum_{k=w}^R k^2g(k)\) for \(R\ge w\). Sum this inequality divided by \(R^2\) over the dyadic radii in \(H\). The geometric sum yields \(H(w,L)\le C[S_w+\sum_{k=w}^L g(k)]\). The range below \(4w\) costs \(CS_w\) and the remaining sum is bounded by a constant times \(S_w+\sum_{2w\le n\le L/2}g(2n)\), by monotonicity. Bounded \(w\) can be included by enlarging constants.

For the difference use \(\operatorname{Var}(X_0-X_v)=2[\operatorname{Var}X_0-\operatorname{Cov}(X_0,X_v)]\). At axial separations at most \(8D\), keep the unshifted positive part. The previous shell upper bound costs at most \(CLw^4 H(w,D)\), including a fixed number of extra dyadic radii. For \(n>8D\), both original and shifted two-point terms are between \(g(n+4D)\) and \(g(n)\). Their difference in absolute value is at most \(CD S_D/n^2\) by the axial estimate. Summing the \(O(Lw^4)\) pairs at each separation costs \(CLw^4S_D\). This proves the second bound.

## Integrated response before the transverse stop

Put \(T_w=\mathbb Z\times Q_w\). Let \(\theta\) reflect across the lattice plane \(x_2=-1\), and set \(T_w^*=\theta T_w\). The full one-form operator is \(A_1=-\mathcal L_h\otimes I+I-\sum_i v_i\ell_i\ell_i^{\mathsf T}\). For the hard stop, delete every insertion \(v_i\ell_i\ell_i^{\mathsf T}\) outside \(T_w\). For the soft stop, multiply every insertion on \(T_w^*\) by \(1-\alpha_r(v_i)\) and keep all other insertions. Write \(A_{\rm stop}\) for the respective operator. Its scalar diffusion generator \(\mathcal L_h\) and equilibrium environment in both cases are those of the full box. For any finitely supported real magnetic source \(a\) on \(T_w\), with constant site gradient \(c_a\) of squared norm \(\tau_a=s^{-2}\|a\|_2^2\), both stops obey
\[
 \limsup_{\Lambda\uparrow\mathbb Z^3}
 \langle c_a,A_{\rm stop}^{-1}c_a\rangle_{\rho_{h,\Lambda}}
 \le \tau_a+C(\chi_w+r^{-2})\|a\|_2^2.                              \tag{2a}
\]
The hard stop permits fixed \(r=1/2\). The bound holds at zero field and at any deterministic nonnegative physical field with finite support. The site and edge lift is at fixed \(s\).

Indeed, for \(a\ge0\) the inverse on the left is \(\tau_a\) plus the mass of paths surviving the stop. Hard survival implies soft survival in the joint marking experiment. For soft survival use (1) with \(q=1\) and reflected coefficients \(b_{\theta x}=a_x\). Killing on the entire reflected cylinder can only reduce survival. The signed variance comparison at a nonnegative external field bounds the box's \(\operatorname{Var}_h[(a-\theta a)\cdot\sigma]\) by its own zero-field value. Its free-volume limit is twice the quadratic form with kernel \(D(x,y)=G(x-y)-G(x-\theta y)\). For each \(x\in T_w\), the sum of \(|D(x,y)|\) over \(y\in T_w\) is at most \(C\chi_w\). The range \(|x_1-y_1|\le8w\) costs at most \(2\chi_{Cw}\). At distance \(n>8w\), the summand is at most \(g(n)-g(n+4w+2)\le Cw S_w/n^2\). There are \(2w^2\) possible \(y\) per \(n\). The row-sum bound and symmetry give the operator estimate. Signed sources follow by taking absolute values in the entrywise positive surviving path kernel. The proof uses only finitely supported spin test functions before exhaustion, uniformly in their ultimate support length. [One-form restriction and Gaussian subtraction](visited-environment.md) · [Signed variance comparison](sparse-tilt.md)

For fixed \(r\), the spectral theorem in each box now gives
\[
 \limsup_{\Lambda\uparrow\mathbb Z^3}
 \frac{\langle c_a,\mathbf1_{[0,w^{-2}]}(A_{\rm stop})c_a\rangle}
      {\|c_a\|_2^2}\le C_{s,r} S_w \qquad(a\ne0).                    \tag{2b}
\]
In particular the unit's logarithmic improvement of the infrared bound gives \(O_{s,r}((\log w)^{-\varepsilon})\) on the right. The estimate samples the spectrum with constant magnetic gradients. An environment-dependent one-form can have a different spectral measure. [Physical logarithmic estimate](coulomb-rate.md)

## Transverse range and duration

Take \(Y=X_0/\sqrt V,\ W=X_v/\sqrt V\), and use the full finite-volume diffusion before exhausting free boxes for each \(w,L\). The external field can be zero or nonnegative, of finite support at each scale, with \(\operatorname{Var}_0(h\cdot\sigma)\le h_*^2\) in infinite volume. The physical equal-sign-field quadratic-form bound gives \(\operatorname{Var}_h(Y-W)\le\operatorname{Var}_0(Y-W)\) in each box. Positive endpoint covariances in these fields are at least \(e^{-h_*^2}\) times their zero-field value. Thus the total response mass in the box limit lies in \([e^{-h_*^2},1]\). Denote its normalized law by \(\mathbb P_h\), with all subsequent probability bounds understood as box-limit upper bounds when needed. [Signed variance comparison](sparse-tilt.md) · [Physical covariance ratio (4)](langevin-compensation.md)

Since \(\sum b_i^2=|A|/V\asymp1/[w^2 H(w,L)]\), setting \(q=(m+1)^{-1}\) in (1) gives, for integers \(m\ge1\),
\[
 \mathbb P_h\{N_r(A_v)\le m\}
 \le C_{h_*}\left[
    \frac{H(w,D)}{H(w,L)}+
    \frac{m+1}{r^2w^2H(w,L)}\right].                               \tag{3}
\]
In particular any visit in a disjoint translated rod requires the response to have left its initial infinite cylinder.

The same probability bound controls a quantity observed directly on the diffusion trajectory. Take \(r=1/\sqrt2\) and, for a set \(B\), define its local activity by
\[
 \mathcal A(B)=\sum_{i\in B}\min\left(1,
       \sum_{j:i_j=i}\operatorname{sech}^2(\ell_i\cdot z_{u_j})\right).
\]
On a fixed record the conditional expected marked count is \(\sum_{i\in B}[1-\prod_{j:i_j=i}(1+v_j)^{-1}]\le\mathcal A(B)\). Conditional Jensen therefore gives \(\mathbb E[(1-q)^{N_r(B)}\mid\text{record}]\ge(1-q)^{\mathcal A(B)}\) for \(0<q<1\). Thus (3) and (5) also hold with \(\mathcal A\) in place of \(N_r\), including the simultaneous coverage conclusion below. Repeated visits can contribute at most one unit of activity at each site.

The same scales bound the duration \(t\) in the original lattice Langevin clock. Fix \(M\) disjoint translates with shifts at most \(D\), excluding \(A\). On the site rows let \(C_v\) be the lift of \(X_v/\sqrt V\), and put \(\tau=|A|/(s^2V)\), where \(s\) is the fixed lift parameter. Their average \(\overline C\) has scalar Dirichlet energy \(\tau/M\) because the gradients have disjoint supports. Conditional on all physical spins, each lifted difference adds Gaussian variance \(2\tau\). Jensen and (2) therefore give \(\operatorname{Var}_h(C_0-\overline C)\le C H(w,D)/H(w,L)+2\tau\) in the box limit. In the seminorm of \(I-P_T\), where \(P_T\) is the true stationary scalar Langevin semigroup, use \(I-P_T\preceq I\) on centered functions and \(I-P_T\preceq T(-\mathcal L_h)\). The integrated derivative response through time \(T\) equals \(\langle C_0,(I-P_T)C_0\rangle-\tau(1-e^{-T})\). Consequently
\[
 \mathbb P_h\{t\le T\}\le C_{h_*}\left[
    \frac{H(w,D)}{H(w,L)}+\tau+\frac{T\tau}{M}\right].             \tag{4}
\]
The factor \(M\) comes from the actual independent noise coordinates of the disjoint readouts.

For an explicit application suppose \(p_*=\liminf_n[-\log g(n)]/\log n=1\). There are arbitrarily long dyadic intervals on which every \(S_{2^j}\) is within a fixed factor of its starting value. Indeed \(S_n\ge cng(n)\), and \(S_n\le C\), so along a sequence \(-\log S_{2^j}=o(j)\), passing to nearby dyadic radii by monotonicity of \(\chi\). The running minimum of the dyadic \(S\)'s is comparable to the current value by the sliding-scale bound. If every sufficiently remote interval of a given length decreased that minimum by a factor two, iteration would force a strictly positive lower logarithmic slope. Choosing successively longer intervals gives the assertion, independently of a continuum covariance limit.

Choose \(w\to\infty\) and \(L=2^Jw\) along such intervals, with \(J\to\infty\). Set \(D=\lfloor w e^{\sqrt J}\rfloor\), and place \(M\asymp(D/w)^2\) pairwise disjoint rods on a transverse grid of mesh \(2w\), each separated from \(A\) by at least \(w\) and at distance at most \(D\). Then \(H(w,D)/H(w,L)\le C/\sqrt J\). With fixed \(r\in(0,1)\) and \(m=\lfloor\sqrt{w^2H(w,L)}\rfloor\), the right side of (3) tends to zero. Here \(w^2H(w,L)\ge\chi_w\to\infty\) by criticality. Sample the independent marks once on the same response trajectory. Averaging (3) over the rods and applying Markov's inequality shows that with probability tending to one, a fraction tending to one of them each contain more than \(m\) distinct marked sites. Simultaneously (4) permits \(t>\sqrt M/\tau\), or \(t>\epsilon_J M/\tau\) for any \(\epsilon_J\downarrow0\). This includes a field supported on one or several of the external rods within the stated variance budget.

## Fixed aspect and the signed response

There is a version at a fixed mesoscopic aspect, still under \(p_*=1\). Choose a large integer \(J\), keep \(L=2^Jw\), and use a flat dyadic interval with a fixed additional number of scales at its right endpoint. On this interval \(g(n)\ge c S_w/n\) for \(w\le n\le 3L\). Indeed choose a fixed dyadic \(K\) with \(\chi_{Kn}\ge2\chi_n\) there, using comparability of all the \(S\)'s and fixed-ratio interpolation. Then \(\chi_{Kn}-\chi_n\le C(Kn)^3 g(n)\) while the difference is at least \(c(Kn)^2 S_w\). The constants are independent of \(J\).

For \(\lceil J/2\rceil\le j\le J-2\), let \(E_j\) restrict the absolute axial separation of the two endpoints to \([2^jw,2^{j+1}w)\). Counting the pairs and using the physical root identity gives \(\mathbb P_h(E_j)\ge c_{h_*}/J\). For one external rod translated by \(3w\), take \(m=\lfloor\chi_w\rfloor\) and \(r\) fixed in (3). The total probability of \(N_r\le m\) is \(O_{h_*,r}(1/J)\). Hence along a further unbounded subsequence a single fixed index \(j\) in that interval satisfies
\[
 \mathbb P_h\{N_r\le\lfloor\chi_w\rfloor\mid E_j\}
       \le C_{h_*,r}/J .                                               \tag{5}
\]
This gives a small confinement probability between separated root sections without prescribing exterior spins or freezing the Langevin environment. The axial root positions are averaged in the specified window. For a fixed \(J\), place \(A\) inside an interior region of the question's rescaled positive probe at physical scale proportional to \(L\), so its coefficients throughout \(A\) have bounded positive ratio. Conditional on both roots there and on \(E_j\), the resulting likelihood ratio relative to the uniform rod readout is bounded above and below by constants. The event of these roots in the original zero-field response has mass at least \(c_\varphi 2^{-4J}\) on the same sequence, using the root pair count, (2), and \(\operatorname{Var} M_R(\varphi)\asymp R^5 S_R\). Thus the fixed-aspect conclusion also describes a positive-mass sector of the original probe experiment.

For any event \(E\) of high probability under both zero and applied fields, including the common range and duration event above, the unnormalized signed mass obeys
\[
 \big|(\Theta_0^{aa}-\Theta_h^{aa})(E)
             -[1-\operatorname{Var}_hY]\big|
 \le \Theta_0^{aa}(E^c)+\Theta_h^{aa}(E^c)                            \tag{6}
\]
after the free-volume limit. Equations (3)–(5) control these probabilities directly in the stochastic quantization. The unresolved fourth-order step is a lower bound for the difference between the two positive path weights in that shared sector when the applied source has bounded normalized strength. The unsigned exit and duration estimates hold even when that difference is small.
