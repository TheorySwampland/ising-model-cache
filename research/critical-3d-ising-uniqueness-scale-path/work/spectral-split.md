# A narrow axial spectrum forces a pair of distinct starting scales

Write $u=R^{-2}$, $A_R=S(u)$, where the critical zero-transverse-momentum spectral function is
$$
 S(u)=d+\int_{[0,\infty)}\frac{\rho(dy)}{u+y}.
$$
Under the probability $P_R$, the Stieltjes weight $(u+y)^{-1}\rho(dy)/A_R$ is sent to $z=u/(u+y)$; the constant term contributes $d/A_R$ at zero. Set $b=\mathbb E_R z$ and $v=\operatorname{Var}_R z$ in this note. This $b$ is a spectral mean; the field always keeps its original fixed-window variance normalization. The [native momentum and field profile](https://github.com/TheorySwampland/ising-model-cache/blob/ee0d7cf92fcb44deaccc783e90ee74f14ef06259/research/critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md) gives $A_R\asymp\chi_{\lfloor R\rfloor}$ and the qualitative correspondence between a limiting normalized spectral shape and the field covariance. We use an earlier [quantitative angular estimate](https://github.com/TheorySwampland/ising-model-cache/blob/0dd18ade0ad6215cea7328773518aaeaf87253e4/research/critical-3d-ising-lorentzian/work/spectral-binder-sum.md) only in the final section.

## Actual low-mass spectral weight

For every fixed $c>0$, let $N_R(c)=\rho([0,c/R^2])$ and $p_R=P_R\{z\ge1/(1+c)\}$. Then at all large real radii
$$
 N_R(c)\sqrt{A_R}\longrightarrow\infty,\qquad
             p_R A_R^{3/2}/R^2\longrightarrow\infty.                 \tag{1}
$$
In fact $p_R\asymp_c R^2N_R(c)/A_R$. For $s\ge1$,
$$
 \frac{A_{sR}}{A_R}
 = \mathbb E_R\frac{1}{1-z+s^{-2}z}\le (1+c)/c+s^2p_R.
$$
A zero $p_R$ would make $A_{sR}$ bounded as $s\to\infty$, contradicting its actual divergence. Choose $s=p_R^{-1/2}$. The [strict all-scale critical lower bound](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) gives $A_{sR}/(sR)^{4/3}\to\infty$, while the last inequality gives $A_{sR}\le C_c A_R$. Raising the resulting inequality to the $3/2$ power yields (1).

For any fixed $\eta\in(0,1)$, choose $1/(1+c)>1-\eta/2$. If $b\le1-\eta$, then $v\ge(\eta/2)^2 p_R$. On all such radii (1) gives
$$
             v A_R^{3/2}/R^2\longrightarrow\infty,\qquad
                              R v\longrightarrow\infty.              \tag{2}
$$
The second bound uses $A_R\le C R^2$. The first bound tracks the actual susceptibility. These estimates place a floor under exceptionally narrow spectra using the two-point critical information alone.

## Transport of the actual probability

Changing $R$ to $sR$ reweights $P_R$ by $w_s=(1-z+s^{-2}z)^{-1}$ divided by its expectation, and sends each $z$ to $z_s=z/[z+s^2(1-z)]$. Suppose $\eta\le b\le1-\eta$. Then for every $s>0$ the one-mass prediction based on this central mesh satisfies
$$
 0\le \frac{A_{sR}}{A_R}\bigl(1-b+s^{-2}b\bigr)-1
             \le C_\eta v\max(s^2,s^{-2}).                            \tag{3}
$$
Indeed with $a=s^{-2}-1$, subtract the constant and linear terms in $(1+az)^{-1}$ about $b$, then integrate. The exact relative remainder is
$$
 \frac{a^2}{1+ab}\,\mathbb E_R\frac{(z-b)^2}{1+az}.
$$
For $s\ge1$, $1+ab\ge\eta$ and $(1+az)^{-1}\le s^2$. For $s\le1$, $1+ab\ge \eta s^{-2}$ and $(1+az)^{-1}\le1$. This proves (3).

Take $s_+=v^{-1/4}$, $s_-=v^{1/4}$. Since $v>0$ by (2) on the interior at large radii and $v\le1/4$, these choices are admissible. The means at the two actual radii obey
$$
 \mathbb E_{s_+R}z\le C_\eta\sqrt v,\qquad
          1-\mathbb E_{s_-R}z\le C_\eta\sqrt v.                       \tag{4}
$$
For the forward scale, on $z\le1-\eta/2$ the transformed $z_s\le C_\eta s^{-2}$. On the complement the original probability is $O_\eta(v)$, the weight at most $s^2$, and its normalizer at least one. For the backward scale use $1-z_s\le C_\eta s^2$ on $z\ge\eta/2$; the bad probability is $O_\eta(v)$, the weight at most one, and its normalizer at least $s^2$. These estimates give (4). By (2), $s_-R/R^{3/4}=(Rv)^{1/4}\to\infty$, so both radii diverge even for the narrowest permitted spectra.

More generally suppose only that $P_R([\delta,1-\delta])=1-\epsilon_R$ for a fixed $0<\delta<1/2$. Choose $c>0$ so small that $1/(1+c)>1-\delta$. Then $\epsilon_R\ge p_R(c)$, and (1) gives $\epsilon_R A_R^{3/2}/R^2\to\infty$. At $s_+=\epsilon_R^{-1/4}$ the transformed mean is $O_\delta(\sqrt{\epsilon_R})$; at $s_-=\epsilon_R^{1/4}$ its deficit from one is $O_\delta(\sqrt{\epsilon_R})$. The proof of (4) applies with the complement of the given band as its bad set, of probability exactly $\epsilon_R$. Both physical radii diverge even along $\epsilon_R\to0$. Consequently concentration on a fixed *band*, with arbitrary variation or infinitely many poles inside, already gives the two Gaussian endpoints below when $\epsilon_R\to0$. Only the narrower single-pole premise identifies the central finite masses.

If $v_{R_j}\to0$ along any sequence with $\eta\le b_{R_j}\le1-\eta$, (4) produces **two explicitly located sequences of original meshes**. At $s_+R_j$, [the relative axial/heat comparison](axial-heat-comparison.md) gives $h_{s_+R_j}\le C_\eta\sqrt{v_{R_j}}$; the [white endpoint estimate](white-endpoint.md) gives the full fixed-window white-noise field, with a characteristic-function error $O_{f,\eta}(\sqrt{v_{R_j}}+(s_+R_j)^{-3})$ on each fixed compact source. At $s_-R_j$ the probability on $z$ converges to $\delta_1$. The normalized axial covariance profile is then Coulomb, and [the Ising endpoint rigidity](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md) selects the full normalized massless Gaussian field there. Tightness and the mixed-moment interface give full convergence along each of these sequences. This conditional failure of uniqueness does not presume convergence at the central mesh. Existence of the narrow interior sequence has not been proved.

There is also a continuum of interior field laws in this case. Extract $b_{R_j}\to b_*\in[\eta,1-\eta]$, so $P_{R_j}\Rightarrow\delta_{b_*}$. For each fixed $s>0$, the exact transport has bounded continuous weight and update on $[0,1]$. At $sR_j$ it therefore tends to $\delta_{z_s(b_*)}$ without any further extraction. The covariance interface gives one Yukawa mass
$$
 m_s=s\sqrt{(1-b_*)/b_*}.
$$
The [finite-spectrum rigidity theorem for the actual Ising field](https://github.com/TheorySwampland/ising-model-cache/blob/70901b1a5d16e146a50f09702db9d2afdeb0a933/research/critical-3d-ising-stress-reconstruction/work/finite-spectrum-rigidity.md) identifies every possible field subsequential limit here as the same fixed-window Gaussian with this mass. Tightness gives convergence of the full sequence at each fixed $s$. Thus all $m>0$ occur in the tangent set whenever the stated narrow interior sequence occurs.

One fixed pair of disjoint positive compact probes distinguishes all these masses: choose nonzero $f,g\ge0$ with $\operatorname{dist}(\operatorname{supp}f,\operatorname{supp}g)>\operatorname{diam}(\operatorname{supp}\psi)$. With
$$
 I_m(q,l)=\iint q(x)l(y)e^{-m|y-x|}|y-x|^{-1}\,dx\,dy
$$
the normalized covariance is $I_m(f,g)/I_m(\psi,\psi)$. Its logarithmic derivative in $m$ is minus the weighted mean distance in the numerator plus the weighted mean distance in the denominator. The first exceeds the second by a fixed positive constant, so this covariance strictly decreases from its positive Coulomb value to the white value zero. To distinguish the positive masses using only sources inside an arbitrarily small prescribed ball, use instead the ratio of two disjoint-pair covariances with the entire distance interval of one pair strictly above that of the other. The common normalization cancels and the same derivative argument applies.

At $s=v^{-1/2}$, (3) gives $A_{sR}\asymp_\eta A_R$. Hence if the susceptibility growth exponent $\log A_R/\log R\to p>0$ exists, no interior sequence can have $v_R\le R^{-\epsilon}$ for fixed $\epsilon>0$: the two radii would have comparable susceptibilities but their logarithms would differ by a positive fraction of $\log R$. Here (2) also keeps $\log(sR)/\log R$ bounded.

## Relative width near the Coulomb end

A one-sided version of (4) matters even as $b\to1$. With $m=1-b>0$ and $s=v^{-1/4}$,
$$
             \mathbb E_{sR}z\le C\sqrt v/m.                           \tag{5}
$$
It suffices to prove this for $\sqrt v/m\le1$. On $1-z\ge m/2$ use $z_s\le 2/(s^2m)$. By Chebyshev the bad probability is at most $4v/m^2$. Jensen gives $\mathbb E_R w_s\ge1/(m+s^{-2}b)$, and $w_s\le s^2$, so its reweighted probability is at most $4v(s^2m+1)/m^2$. Substituting $s=v^{-1/4}$ proves (5). The divergence of $A_R$ and the nonconstant actual Stieltjes representation exclude a single nonzero support point or pure constant, and a pure zero-mass pole for all $R$ would have $m=0$ and is excluded from this estimate.

Consequently, absence of a white-noise tangent forces
$$
                  v_R\ge c(1-\mathbb E_R z)^2
                       \quad\text{for every sufficiently large }R.  \tag{6}
$$
Otherwise (5), axial/heat comparison and white rigidity yield white noise at later radii. Absence of white is equivalent to the [strict eventual susceptibility growth condition](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-white-noise-criterion.md). Equation (6) makes a relative dispersion statement even where $b$ approaches one and absolute $v$ may approach zero.

## Two local sources at finite meshes

For a spectral mean $b$, let $Q^{(b)}$ denote the translation-invariant covariance with Fourier density $k\mapsto[1-b+b|k|^2]^{-1}$, divided by its variance on $\psi$. For $\eta\le b\le1-\eta$ this is the normalized free massive covariance with squared mass $(1-b)/b$. On each fixed pair of real compact smooth tests $f,g$,
$$
 |Q_R(f,g)-Q^{(b)}(f,g)|\le C_{f,g,\psi,\eta}(v+R/A_R).            \tag{7}
$$
Indeed the [lattice angular bound (1)](https://github.com/TheorySwampland/ising-model-cache/blob/0dd18ade0ad6215cea7328773518aaeaf87253e4/research/critical-3d-ising-lorentzian/work/spectral-binder-sum.md) replaces $g_c(k/R)/A_R$ by $\mathbb E_R\big[(1+(|k|^2-1)z)^{-1}\big]$ at pointwise absolute cost $C R/(A_R|k|)$ on $|k|\le cR$ (the expectation here is of the reciprocal). The reciprocal's Jensen remainder from (3) at $s=1/|k|$ bounds the absolute difference from $[1+(|k|^2-1)b]^{-1}$ by $C_\eta v\max(|k|^2,|k|^{-2})$, since the comparison kernel is bounded by $\eta^{-1}$. All these functions are integrable against a rapidly decaying smooth-source Fourier product in dimension three. For the lattice fields take the interval-cell discrete Fourier transforms of the tests: Poisson summation on the central Brillouin cube replaces them by $\widehat f,\widehat g$ at arbitrary negative powers of $R$; the original spectral measure on that cube has total mass $O(R^3)$ after rescaling, and all regions beyond $|k|\le cR$ against the Schwartz tails cost $O_{f,g,N}(R^{-N})$. The comparison kernel admits the same tail estimate. Finally the comparison denominator for $\psi$ is bounded below uniformly for $b\in[0,1]$ by integrating on a fixed small annulus where $\widehat\psi\ne0$; the true denominator is bounded below by the fixed-window variance comparison and $A_R\asymp\chi_R$. Taking the ratio gives (7). This finite-mesh rate inherits the cited angular estimate; (1)–(6) only use the qualitative momentum interface and bounds above.

The same proof at a radius $L$ with $\epsilon=1-\mathbb E_L z$ compares directly to $Q^{(1)}$ at cost $C_{f,g,\psi}(\sqrt\epsilon+L/A_L)$. For $r=|k|\le1$ the absolute spectral difference from $r^{-2}$ is at most $\min(r^{-2},\epsilon r^{-4})$, by subtracting the two reciprocals. Integrating with the radial $r^2\,dr$ costs $O(\sqrt\epsilon)$. For $r\ge1$ the difference is at most $\epsilon$, since the reciprocal denominator is at least one. Thus at $s_-R$ the two-point error in the Coulomb comparison is $O_{f,g,\psi,\eta}(v^{1/4}+(s_-R)/A_{s_-R})$.

For fixed nonzero **nonnegative separated** $f,g$ there is a relative local comparison at *arbitrary* spectral means and widths. Let $\mathcal I_R(f,g)$ be the pairing with Fourier multiplier $S(|k|^2/R^2)/A_R$, in the usual inverse Fourier convention. By Stieltjes positivity it is a sum of the nonnegative contact pairing $d\int fg/A_R$ and the mass mixture
$$
           \frac{R^2}{4\pi A_R}\int I_{R\sqrt{y}}(f,g)\,\rho(dy).
$$
Thus positivity and the compact supports give $\mathcal I_R(f,g)\ge c_{f,g,c} R^2 N_R(c)/A_R$ by keeping $0\le y\le c/R^2$. This applies no matter how small the normalized separated covariance becomes. The additive angular cost proved above, $O_{f,g}(R/A_R)$, divided by this lower bound tends to zero by (1) and $\sqrt{A_R}\le CR$. For $\psi$, the reference denominator is uniformly bounded above and below: its multiplier is between $\min(1,|k|^{-2})$ and $\max(1,|k|^{-2})$, by the probability representation. Its relative error is $O(R/A_R)\le C/(R N_R(c))$. Hence on *all* sufficiently large meshes,
$$
 \frac{Q_R(f,g)}{\mathcal I_R(f,g)/\mathcal I_R(\psi,\psi)}
             =1+O_{f,g,\psi,c}\!\left(\frac1{R N_R(c)}\right)
             \longrightarrow1.                                      \tag{8}
$$
Two different such local pair readouts can therefore also be divided, with a multiplicative error tending to zero. In particular the lower bound on original normalized covariances is asymptotically larger than a constant multiple of $R^2/A_R^{3/2}$, in the sense that $Q_R(f,g)A_R^{3/2}/R^2\to\infty$. Positive local pairs and signs are essential to this relative conclusion; (7) remains an absolute estimate for signed probes.

For two central meshes $R,S$ with means in the same fixed interior interval, the right side of (7) adds across meshes together with $C_{f,g,\psi,\eta}|b_R-b_S|$. The latter follows by differentiating the explicit bounded massive covariance quotient. This estimate applies in particular in two separated, fixed boxes without analytic continuation from distant sources. Selection of a common non-Gaussian law or covariance at arbitrary late meshes is still open.

There is a fixed positive-precision test using just one doubling. Take the fixed positive pair $f,g$ separated beyond the diameter of $\operatorname{supp}\psi$ as above. For every $\eta\in(0,1/2)$ there are $c_\eta,C_\eta>0$ (also depending on these probes and $\psi$) such that at every sufficiently large mesh with $\eta\le b\le1-\eta$,
$$
        Q_R(f,g)-Q_{2R}(f,g)\ \ge\
                 c_\eta-C_\eta(v_R+R/A_R).                           \tag{9}
$$
Indeed the one-mass prediction at $R$ has $m=\sqrt{(1-b)/b}$ in a compact subinterval of $(0,\infty)$. The exact normalized dilation gives $Q_{2R}(f,g)=Q_R(f_2,g_2)/Q_R(\psi_2,\psi_2)$. Apply (7) at the *central mesh* to these fixed dilated tests too. Both denominators are uniformly positive, by the exact scale-ratio bound for the original and compactness of the model mass interval for the comparison. Under this normalized dilation the one-mass prediction changes from $m$ to $2m$. The minimum of $Q^{(m)}(f,g)-Q^{(2m)}(f,g)$, here writing the superscript as the mass, is positive on that compact mass interval by the strict distance comparison. This proves (9).

In particular an infinite sequence in that fixed interior band with $v_R\le c_\eta/(2C_\eta)$ already disproves covariance and field uniqueness; it need not have $v_R\to0$. Compactness extracts distinct field tangents from the paired meshes $R,2R$. The discrepancy cannot be averaged away by matching the remaining higher moments. Inside an arbitrarily small prescribed ball the same statement holds for the ratio of the two positive separated-pair readouts constructed above. The lower-mass denominator in that observation ratio is positive throughout the compact model mass interval. By taking $v_R+R/A_R$ sufficiently small, (7) also keeps the actual denominator uniformly positive, justifying the ratio comparison. Whether these finite-precision tests ever recur on the specified critical model remains unproved.
