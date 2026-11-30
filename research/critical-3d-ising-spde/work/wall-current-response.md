# The field mode seen by a hard wall and by conserved spin currents

Author derivation, 2026-11-30. Two coupled ordinary iid fields can have substantially different relative probabilities for the two hard wall orientations while their single-layer equilibrium exchange trajectories under either prescribed wall have vanishing total-variation distance. For a uniform field mode this remains true for arbitrarily long observation. For a smooth core mode it holds on growing multiples of the conserved magnetic clock. There is an exact, scale-uniform upper bound on the hard-wall gain weighted by the probability of seeing both orientations. A lower bound on that probability would test the original Binder question. The distinction from an upper bound on the unweighted gain is quantified below in the true nearest-neighbor model. [Hard-wall gain and original fourth cumulant (6)–(8)](endpoint-screening-test.md) · [Original exchange dynamics](conserved-current.md)

## A single Gaussian coordinate

Take the free vertices \(I\) inside a fixed-shape cubic hard wall at scale \(R\), with \(n=|I|\asymp R^3\). Removing the pinned wall gives ordinary fields \(+b,-b\) on its adjacent sites, with \(b\ge0\). The constant energy of the uniform pinned spins agrees for both signs. Let \(Z_+(h),Z_-(h)\) denote the corresponding physical partition functions in a fixed real interior field \(h\), and put \(\ell(h)=\log[Z_+(h)/Z_-(h)]\). Let \(w\ge0\) have \(\sum w_i^2=1\), write \(S_w=\sum w_i\sigma_i\), and set
\[
 K=\chi_R,\qquad A_w(h)=
       \frac{\mu_{+,h}S_w-\mu_{-,h}S_w}{\sqrt K},\qquad
 T=vK,\qquad m_w(v)=\mathbb E_g A_w(\sqrt v\,g).
\]
Two choices are the full uniform mode \(w_i=n^{-1/2}\) and a normalized smooth nonnegative bump \(w_i=f(i/R)/\|f_R\|_{\ell^2}\) in the deep core. Then \(S_w/\sqrt K\) has the physical bulk normalization up to fixed factors. The free, zero-field covariance on \(I\) has row sums at most \(C K\). In every background and both wall signs, every thermal covariance \(C_\pm(i,j)\) lies in \([0,G(i-j)]\), by ferromagnetic association, the arbitrary-field covariance comparison, and enlargement at zero field. Hence \(\|C_\pm\|_{\rm op}\le C K\). In particular \(A_w\ge0\) and
\[
 \partial_w\ell(h)=\sqrt K\,A_w(h),\qquad
 \|\nabla_h A_w(h)\|_2\le C\sqrt K,\qquad
 \Pr\{|A_w(\sqrt v g)-m_w(v)|>x\}\le2e^{-c x^2/T}.                 \tag{1}
\]
The bound for signed field changes uses the operator norm, so no componentwise sign of \((C_+-C_-)w\) is needed. [Ding–Song–Sun, arbitrary real fields](https://arxiv.org/abs/2107.09243) · [Physical variance and row-sum comparison](spatial-field-screen.md)

Decompose \(g=g_\perp+u w\) with \(g_\perp\) a standard Gaussian on \(w^\perp\) and \(u\) an independent standard normal. Define \(p(u)=Z_+(h)/(Z_+(h)+Z_-(h))\) at \(h=\sqrt v(g_\perp+u w)\). This is the equilibrium probability of the positive wall if the two hard orientations have equal prior weights. It gives an exact budget for each fixed transverse field,
\[
 p'(u)=\sqrt T\,p(u)(1-p(u))A_w(h),\qquad
 \int_{\mathbb R}p(1-p)A_w\,du\le T^{-1/2}.                         \tag{2}
\]
For the full uniform mode the integral equals \(T^{-1/2}\tanh(\sum_i b_i)\). As \(u\to\pm\infty\) all free spins saturate, so \(\ell\to\pm2\sum_i b_i\). A fixed transverse-field-dependent offset may be subtracted from \(\ell\) to adjust the prior odds before varying \(u\); the inequality in (2) still holds. In particular
\[
 \mathbb E_u[p(1-p)A_w\mid g_\perp]\le (2\pi T)^{-1/2}.
\]
If Gaussianization forces \(A_w\to\infty\) in ordinary-field probability on the records at fixed \(T>0\), every fixed coexistence interval \([\epsilon,1-\epsilon]\) for the wall probability has vanishing probability, also for the offset version. The physical gain, the bounded product in (2), and the loss of simultaneous weight of the two walls are different measurable quantities. Surface disorder can shift \(\ell\) by a large constant. The following experiment cancels this offset.

## Opposite assignments of two actual fields

Take independent scalar standard Gaussians \(U,V\) independent of \(g_\perp\), and any \(0<\delta\le1\). Set
\[
 h_0=\sqrt v(g_\perp+\sqrt{1-\delta^2}\,Vw),\qquad
 h_1=h_0+\delta\sqrt v\,Uw,\qquad h_2=h_0-\delta\sqrt v\,Uw .
\]
Each of \(h_1,h_2\) is exactly an ordinary iid \(N(0,v)\) field at all interior sites. The two fields share every transverse coordinate. The log odds for assigning \((+,-)\) instead of \((-,+)\) to the two fields with equal prior is
\[
 L=\log\frac{Z_+(h_1)Z_-(h_2)}{Z_-(h_1)Z_+(h_2)}
   =\ell(h_1)-\ell(h_2).
\]
There is no zero-field free energy or common transverse-field contribution in this difference. Put \(d=\delta\sqrt T\), \(m=m_w(v)\). For any fixed finite \(q\ge1\),
\[
 |L-2d\,U A_w(h_0)|\le C d^2 U^2,\qquad
 \|L-2d\,m U\|_{L^q}\le C_q d\sqrt T.                              \tag{3}
\]
The first inequality is the integral of (1) along the segment. For the second, \(A_w(h_0)\) is \(C\sqrt T\)-Lipschitz in its Gaussian inputs and its mean differs from \(m\) by at most \(Cd\), by adding the missing component \(\delta\sqrt v\,Uw\). It is independent of \(U\). In particular for bounded \(T\), \(m\to\infty\) and \(dm\to\infty\), one has \(L/(2dm)-U\to0\) in every fixed \(L^q\). This observation identifies the actual component of the disorder responsible for selecting the label.

The average probability of the less likely assignment measures the magnetic gain on its own scale,
\[
 e_R=\mathbb E\frac{1}{1+e^{|L|}}
         =\frac{\log 2+o(1)}{\sqrt{2\pi}\,d\,m}
       \quad\text{if }T\le C,\ m\to\infty,\ dm\to\infty .            \tag{4}
\]
For a proof, condition on \(h_0\). Except on a set of probability \(O(e^{-c m^2/T})\), \(A_w(h_0)\ge m/2\); also \(A_w(h_0)/m\to1\) in probability. For \(0\le |u|\le c_1m/d\), (3) on the former event gives \(|L(u)|\ge c_2dm|u|\). The Gaussian tail beyond this interval and the exceptional set are \(o((dm)^{-1})\). Change variables \(x=2dm|u|\) in the remaining integral. At fixed \(x\) the error term in the first bound in (3) is \(O(x^2/m^2)\), and the preceding lower bound gives an integrable exponential majorant. The remaining integral is \(\phi(0)\int_0^\infty(1+e^x)^{-1}dx=\log(2)/\sqrt{2\pi}\) after multiplication by \(dm\).

A fixed positive lower bound on \(e_R\) along an endpoint record sequence at fixed \(T,\delta>0\) would therefore imply a non-Gaussian magnetic subsequence. Indeed the established endpoint wall test forces \(A_w\to\infty\) in probability there whenever \(D_R\to0\), for the prescribed deep core test. It does so also for the full uniform interior mode by monotonicity and domination of the core weights. The two-field normalization allows estimating \(e_R\) by comparing opposite assignments of the same two disorder samples; it removes any wall preference from all the shared coordinates at \(U=0\). The first-passage or point-to-point quenched length exponent alone gives no estimate of this odds statistic at \(v=T/\chi_R\). [Endpoint single-wall response following (3)](endpoint-screening-test.md) · [Quenched mass at the endpoint](quenched-screening-mass.md)

## The pure hard-wall amplitude survives a true weak iid field

For this part take the full uniform mode. Write \(A_0=A_w(0)\), \(B=\sum_{|x|_\infty\le C R}G(x)^2\) at a fixed diameter constant, and \(b_R=\sqrt{nB}/K\). There is a finite-graph comparison in the original field,
\[
                  |m_w(v)-A_0|\le C T A_0+C T^{3/2}b_R.              \tag{5}
\]
To see it, let \(M=\sum_{i\in I}\sigma_i\) and \(m_i^\pm(h)=\mu_{\pm,h}\sigma_i\). The Gaussian heat equation and \(\sigma_i^2=1\) give
\[
 \frac{d}{ds}\mathbb E\mu_{\pm,\sqrt s g}M
       =-\sum_i\mathbb E[m_i^\pm(h)\,C_{\pm,h}(M,\sigma_i)] .
\]
Here \(0\le C_{\pm,h}(M,\sigma_i)\le CK\). Put \(d_i=(m_i^+-m_i^-)/2\), \(a_i=(m_i^++m_i^-)/2\). The arbitrary-field boundary-influence comparison gives \(0\le d_i(h)\le m_i^+(0)\), with the wall represented by the nonnegative vector \(b\) on the free vertices. The field midpoint \(a_i\) is odd in \(h\) and has squared Gaussian Lipschitz bound \(s\sum_{j\in I} G(i-j)^2\le sB\). Thus \(\mathbb E|m_i^\pm(h)|\le m_i^+(0)+\sqrt{sB}\). Sum in \(i\), integrate \(s\) from zero to \(v\), use \(\sum_i m_i^+(0)=\sqrt{nK}\,A_0/2\), and divide the two-wall difference by \(\sqrt{nK}\) to obtain (5). The wall signs are fixed throughout each differentiation. [Two-wall field derivatives and midpoint estimate (10)–(11)](endpoint-screening-test.md)

In the geometries with a separated deep-core probe of pure gain at least \(cD_R^{-1/2}\), the uniform mode has \(A_0\ge c'D_R^{-1/2}\). This follows from the original positive-weight source comparison since \(w_i/\sqrt K=1/\sqrt{nK}\) throughout the box. On strict records \(b_R\) is bounded by the square-kernel estimate. Therefore for any fixed sufficiently small \(T>0\), \(m_w(T/K)\ge cD_R^{-1/2}-C\). Equations (1) and (4) now give an upper bound of order \(\sqrt{D_R/T}\) for the mean less likely assignment at \(\delta=1\) as \(D_R\to0\). This quantitative consequence uses the actual pure and random fields, with no hard-pinning approximation to the latter.

More generally, if \(D_R\to0\) and \(D_R^2 b_R\to0\), choose \(\omega_R\uparrow\infty\) so slowly that \(T_R=D_R\omega_R\to0\) and \(\omega_R^{3/2}D_R^2 b_R\to0\). Then (5) gives \(m_w(v_R)\ge cD_R^{-1/2}\) and \(\sqrt{T_R}\,m_w(v_R)\to\infty\), where \(v_R=T_R/K\). Thus even a vanishing fraction of the usual iid-field strength can select the opposite wall assignment with probability tending to one. The extra condition matters at the endpoint, where \(b_R\) can diverge. [Pure finite-wall bound (6)–(8)](endpoint-screening-test.md) · [Strict-record square kernel](dynamic-wick-square.md) · [Endpoint bubble relative to the magnetic variance](endpoint-bubble.md)

There is also a same-environment experiment with just two spin counts. Draw independent equilibria under the two imposed walls in a common \(h\), and put \(r(h)=\Pr(M_+\le M_-\mid h)\). Both counts are exactly conserved along all subsequent closed exchange trajectories. Uniform-field integration of the covariance bound gives each centered \(M_\pm\) a sub-Gaussian proxy \(C nK\). The two counts are conditionally independent, so Chernoff's bound gives the true hard-wall upper test
\[
                   A_w(h)^2 \le C\log[1/r(h)] .                     \tag{5a}
\]
For any nonnegative smooth core shape with \(\max_i w_i\le C n^{-1/2}\), FKG gives the same upper bound up to its shape constant by comparison with the full uniform mode. At zero field the pure-wall lower bound in the preceding paragraph yields \(D_R\ge c/[1+\log(1/r(0))]\) on the applicable records. At small fixed \(T>0\) on strict records, (5) gives \(m_w(v)\ge cD_R^{-1/2}-C\). Bound the event \(A_w(h)<m_w(v)/2\) by (1) and use (5a) on its complement. After enlarging constants to include deficits bounded away from zero, this gives
\[
 \mathbb E_g r(\sqrt v g)\le C_T e^{-c_T/D_R},\qquad
 D_R\ge\frac{c_T}{1+\log(C_T/\mathbb E_g r(\sqrt v g))}.            \tag{5b}
\]
On the endpoint Gaussianizing records, (1), (5a) and the known quenched core gain still force \(\mathbb E r\to0\) at every fixed \(T>0\). A fixed positive reversal probability would thus certify the desired Binder subsequence. The count experiment needs neither a partition function ratio nor a reconstruction of the boundary cluster.

## What any duration of conserved current can detect

Fix either imposed hard wall \(s\) and use the actual nearest-neighbor Kawasaki heat bath with the interior field held fixed. Denote the complete spin trajectory up to time \(t\), started from the grand-canonical equilibrium for that wall and that field, by \(\mathcal P^s_{h,t}\). For any two deterministic fields \(h,h+\eta w\) the initial relative entropy in either direction is at most \(C\eta^2 K\). Indeed the second derivative of the physical log partition function along this direction is \(\operatorname{Var}S_w\le CK\) by (1). For the trajectory, conditional on the initial state, realize rate-one bond clocks and heat-bath resampling of the orientation of an opposite-spin pair. The natural parameter of its Bernoulli sign changes by \(\eta(w_x-w_y)\), since its two possible field energies differ by \(2\eta(w_x-w_y)\). The one-update entropy is at most \(\eta^2(w_x-w_y)^2/2\) by the \(\log\cosh\) Hessian bound. The attempt clocks and the unchanged equal-spin cases contribute zero. Keeping every proposal and then projecting onto the physical path gives
\[
  {\rm KL}(\mathcal P^s_{h,t}\,\|\,\mathcal P^s_{h+\eta w,t})
        \le C\eta^2 K+\tfrac12t\eta^2\sum_{xy\subset I:\,x\sim y}
                                           (w_x-w_y)^2,                \tag{6}
\]
with each bond counted once. For the smooth core shape the sum is \(O(R^{-2})\). The bound applies to all functions of the trajectory, including any collection of nonlinear current marks. With the two iid fields from (3) and \(T_R^{\rm B}=R^2\chi_R\) up to the fixed probe convention, it yields
\[
 \mathbb E\,{\rm KL}(\mathcal P^s_{h_1,t}\,\|\,\mathcal P^s_{h_2,t})
          \le C \delta^2 T(1+t/T_R^{\rm B}).                         \tag{7}
\]
One may observe both imposed walls using independent paths, adding their two entropy bounds. A common initial configuration removes the first term in (6). [Equilibrium conservative clocks and actual signed currents](conserved-current.md) · [Earlier path comparison in nonconserved clocks](event-screening.md)

For the full uniform mode equality of the two exchange generators is pointwise. Each swap preserves \(M\), so its rate and every fixed-sector equilibrium law are unchanged by a uniform field. Even in separately equilibrated grand-canonical runs, the entire likelihood ratio for any time horizon is just the initial sector likelihood ratio. More explicitly, in chronological path space for the same wall,
\[
 {\rm KL}(\mathcal P^s_{h,\infty}\,\|\,\mathcal P^s_{h+\eta w,\infty})
       ={\rm KL}\bigl({\cal L}_{s,h}(M)\,\|\,{\cal L}_{s,h+\eta w}(M)\bigr)
       \le C\eta^2 K.
\]
The identity also holds at time zero. In particular on the shrinking-strength records following (5), the two path laws at either imposed wall converge to each other in mean total variation, on an unlimited horizon, while their four-partition-function wall assignment selects \(\operatorname{sign}U\) with probability tending to one.

For a core mode at fixed \(T>0\) on Gaussianizing endpoint records, take \(\delta=m_w(v)^{-1/2}\). Equations (3)–(4) give \(L/(2\sqrt{T m_w(v)})\to U\) in \(L^2\) difference and \(e_R\to0\). Equation (7) and Pinsker give vanishing mean total-variation difference for each imposed-wall trajectory up to any \(t=o(T_R^{\rm B}m_w(v))\), including growing multiples of the true conserved magnetic clock. Equivalently, with equal prior on two hypotheses assigning the known pair of environments to two prescribed walls in opposite orders, the optimum decision from the two entire paths has error \(1/2-o(1)\). The Gibbs weights of these very same assignments have mean less likely probability \(e_R\to0\). This is a quantitative obstruction to bounding the unweighted hard-wall gain by the statistical difference of fixed-wall current histories. A lower bound on the pairing ambiguity in (4) or the same-field count reversal in (5a) is still missing.
