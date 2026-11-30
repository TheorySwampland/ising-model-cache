# A transverse excursion of the lattice Langevin response

2026-11-30. A genuine response path with both source marks on one side of a plane can reach the plane and return. Its unnormalized mass is the physical Ising covariance with a reflected source plus an explicit nonnegative quantity measuring asymmetry of the Langevin environment at the first visit. Under an ordinary magnetic field the *change* of this asymmetry helps account for the original four-current signal. The full marked site and environment form a stopped Markov chain. Retaining the environment at the first visit gives a likelihood for the physical field change without observing the rest of the diffusion trajectory.

## The response bridge stopped at a plane

Work in a finite reflection-symmetric free cubic box at \(\beta_c\). Use a coordinate site mirror \(\theta\) with plane \(P\). It permutes both the site and edge coordinates of the [stationary lattice Langevin lift](lattice-langevin.md). Let \(h w\) be the physical applied field with \(w=\theta w\), let \(\rho_h\) denote the lift's equilibrium density, and set \(v_i(z)=\operatorname{sech}^2(\ell_i\cdot z)\). On the direct sum of one \(L^2(\rho_h)\) per site use
\[
 T_h=(1-\mathcal L_h)^{-1},\qquad
 K_h=M_{\sqrt v} B T_h M_{\sqrt v},\qquad f_a(i,z)=a_i\sqrt{v_i(z)}.
\]
Here \(B_{ij}=\beta_c\) between neighbours, \(B_{ii}=s^2+\beta_c\deg(i)\). The positive path with at least one visit has mass \(\Theta_h^{ab}(1)=\langle f_a,(I-K_h)^{-1} f_b\rangle=G_h(a,b)\), where \(G_h\) is the **centered physical spin covariance**. The independent Gaussian zero-visit contribution has already been removed. Every finite box has \(\|K_h\|<1\). [Positive covariances and endpoint law](langevin-response.md) · [Integrated physical transition and its spectral radius](visited-environment.md)

For a nonnegative, nonzero terminal bundle \(b\), put \(H_{b,h}=(I-K_h)^{-1} f_b\). This function is strictly positive almost everywhere on the connected graph. The actual response law normalized by \(G_h(a,b)\), for \(a\ge0\), starts with probability measure \(f_a H_{b,h}\,d(\#\times\rho_h)/G_h(a,b)\). At every visited state \(\xi=(i,z)\) it stops with probability \(f_b(\xi)/H_{b,h}(\xi)\). Its complementary transition has kernel
\[
              K_h(\xi,d\xi')\,H_{b,h}(\xi')/H_{b,h}(\xi).              \tag{1}
\]
The resolvent identity makes the two probabilities sum to one. Multiplying them along a finite history recovers its original Duhamel weight, and summing the latter gives total probability one. The actual elapsed time can be retained in (1), by replacing \(T_h(z,dz')\) with \(e^{-u}du\,P_u^h(z,dz')\). A path of the true diffusion between successive visited states is retained using its ordinary Markov law on this interval. The two independent outer exponential gaps can be integrated out. This construction keeps both the equilibrium environment and its time evolution.

Let \(a\) have support strictly in the positive half, and let \(\tau\) be the first visit to \(P\). Write \(\mathcal R\) for reflection on plane states \((i,z)\mapsto(i,\theta z)\). For a bounded observable \(F\) of the history up to \(\tau\), including the elapsed gaps and environment, (1) gives
\[
 \Theta_h^{a,\theta a}(F)=
 \Theta_h^{aa}\!\left[
    \mathbf1_{\{\tau<\infty\}}F\,
      H_{a,h}(\mathcal R\xi_\tau)/H_{a,h}(\xi_\tau)\right].            \tag{2}
\]
Every path to the opposite bundle crosses \(P\). On first arrival, all earlier factors are common, and the remaining mass is \(H_{\theta a,h}(\xi_\tau)=H_{a,h}(\mathcal R\xi_\tau)\) or \(H_{a,h}(\xi_\tau)\). A bounded version uses the positive target \(a+\theta a\). The conditional probability of ending in the opposite bundle given the crossing history is then \(H_{a,h}(\mathcal R\xi_\tau)/[H_{a,h}(\xi_\tau)+H_{a,h}(\mathcal R\xi_\tau)]\). Thus the comparison in (2) has an implementation using true paths and a bounded terminal-label probability.

## What a spatial reflection of the environment costs

Write \(U=\Lambda\setminus P\), let \(K=K_h\), and define
\[
 u_a=f_{a,P}+K_{PU}(I-K_{UU})^{-1}f_{a,U},\qquad
 \mathcal S=I-K_{PP}-K_{PU}(I-K_{UU})^{-1}K_{UP}.
\]
The positive vector \(u_a\) for \(a\ge0\) sums first-arrival histories. The inverse \(\mathcal S^{-1}=[(I-K)^{-1}]_{PP}\) is positivity preserving, bounded, positive definite and commutes with \(\mathcal R\). Set \(L_h(a)=\Theta_h^{aa}(\tau<\infty)\). Splitting at the first and last plane visits gives
\[
 \begin{split}
 L_h(a)&=\langle u_a,\mathcal S^{-1}u_a\rangle,\\
 G_h(a,\theta a)&=\langle u_a,\mathcal S^{-1}\mathcal R u_a\rangle,\\
 L_h(a)-G_h(a,\theta a)&=
        \tfrac12\|\mathcal S^{-1/2}(I-\mathcal R)u_a\|^2=:M_h(a)\ge0 .
 \end{split}                                                           \tag{3}
\]
The first equality is the earlier [visited-set Schur formula (3)](visited-environment.md). For the second, the two open halves of \(U\) have no connecting entry of \(K\), so only the plane term survives for opposite sources. In the third equality \(\mathcal R\) reflects the *whole* continuous state, including all off-plane coordinates. Formula (3) also defines the nonnegative quadratic forms \(L_h(b),M_h(b)\) for signed one-side \(b\) by their right-hand sides.

There is a finite-volume test showing that \(M_h\) genuinely contributes. On the three-site line \((-1,0,1)\) in the cubic lattice, take \(P=\{0\},a=\delta_1\) and any reflection-invariant field. Write \(k=B_{11}=B_{-1,-1}\), \(v_\pm=v_{\pm1}\). Here \(u_a(0,\cdot)=\beta_c\sqrt{v_0}\,T_h q_+\), where \(q_+=v_+(1+kT_h q_+)\). The reflected function \(q_-\) solves the same equation with \(v_-\). If \(M_h(a)=0\), positivity of \(v_0\), reflection symmetry and injectivity of \(T_h\) would force \(q_+=q_-\). The equations and \(1+kT_hq_+\ge1\) would then give \(v_+=v_-\) almost everywhere. The two different site coordinates in \(\ell_{\pm1}\) and the strictly positive density \(\rho_h\) preclude this. The example establishes strict memory on this graph at the physical lattice coupling. Its size in large boxes remains to be estimated.

At zero field (3) already pays a transverse fluctuation. On a weak Coulomb scale take a fixed nonzero smooth nonnegative source \(a\), in the original variance normalization, supported at distance at least \(\delta R\) on one side. The reflected covariance and ordinary variance converge to strictly positive finite limits after normalization, hence
\[
 \liminf_R\frac{\Theta_0^{aa}(\tau<\infty)}{\Theta_0^{aa}(1)}>0 .       \tag{4}
\]
Exhaust mirror-symmetric boxes at each fixed \(R\), using (3) for the lower bound. Both actual marks lie in the same open half-space. Their entire straight chord remains at distance at least \(\delta R\) from the plane. A visit therefore leaves the chord by at least \(\delta R\) and occurs strictly between those marks along the recorded path. The probability in (4) remains positive after requiring the two marks to be separated by \(cR\) for sufficiently small fixed \(c>0\). Indeed their zero-field joint measure is \(a_xa_y G(x,y)\), and its normalized Coulomb limit assigns arbitrarily little mass to \(|x-y|\le cR\) as \(c\downarrow0\). This is a fluctuation of the original Langevin derivative path; assigning the same crossing probability to the high-temperature odd component would require a separate comparison of ranges.

## A first-passage readout of the native four-point signal

At any \(h\) the exact finite-field identity from (3) is
\[
 G_0(a,\theta a)-G_h(a,\theta a)
       =[L_0(a)-L_h(a)]+[M_h(a)-M_0(a)].                              \tag{5}
\]
The negative second derivative at zero of \(G_h(a,\theta a)\) is the original \(-\kappa_4(a\cdot\sigma,(\theta a)\cdot\sigma,w\cdot\sigma,w\cdot\sigma)\). In the standard zero-field switching formula this is the volume-weighted four-mark current connection, with both insertions of the actual magnetic field retained. The following finite-field version also applies on the [scales carrying four separated positive probes](separated-deficit.md). Take two source packets on opposite sides of a coordinate plane separating their supports; on its positive side let \(a\) dominate the positive packet and the reflection of the negative one. A nonnegative \(\theta\)-invariant \(w\) can dominate the two remaining packets by adding their mirrors. These fixed positive envelopes use the same source variance normalization as the original packets. Rounding the mirror to a lattice plane is harmless by choosing slightly enlarged packets with a fixed support margin. The nonnegative four-point kernel now gives
\[
         -\kappa_4(a,\theta a,w,w)\ge c D_R .
\]
All fixed-source variances are bounded and the positive-cover fourth deficits are \(O(D_R)\). The [signed mixed-source Lee–Yang expansion](separated-deficit.md) thus gives, if \(D_R\to0\), for each fixed sufficiently small \(h>0\),
\[
 G_0(a,\theta a)-G_h(a,\theta a)
       =\tfrac12 h^2[-\kappa_4(a,\theta a,w,w)]+O_h(D_R^{3/2}).         \tag{6}
\]
Consequently at least one of the two **signed** changes on the right of (5) is \(\ge c' h^2D_R\) at all sufficiently large selected scales, after taking sufficiently large symmetric free boxes for each \(R\). This gives the scale of the physical excursion-or-memory signal. A positive uniform lower bound after \(R\to\infty\) remains open.

Only the history up to first arrival is needed to measure the left side of (5). Start at the first visited environment \(z_1\); let \(s_\tau\) be elapsed diffusion time from that visit to first arrival and let \(W_{s_\tau}\) be the driving increment reconstructed from the zero-field diffusion along this observed segment. For \(b=\theta a\), the likelihood of the field-\(h\) unnormalized prefix with respect to the zero-field one is
\[
 \mathscr L_h=
 \frac{\exp(h C_w(z_1))}{\rho_0[\exp(h C_w)]}
 \exp\!\left(\frac{h}{\sqrt2}c_w\cdot W_{s_\tau}
                 -\frac{h^2}{4}|c_w|^2s_\tau\right)
 \frac{H_{b,h}(\xi_\tau)}{H_{b,0}(\xi_\tau)} .
                                                                         \tag{7}
\]
The initial factor changes the equilibrium environment law. On each retained diffusion gap the physical drift changes by the constant \(h c_w\), giving the displayed Girsanov exponential. All visit factors \(v_i(z)\), the site matrix and the exponential time densities are common. The final ratio sums only the two possible continuation weights. One may first restrict the visit index and time to bounded intervals, then sum the positive finite-prefix densities. This requires no global martingale assumption under the already response-biased path law. In particular \(\Theta_0^{a,b}[1-\mathscr L_h]=G_0(a,b)-G_h(a,b)\) exactly. Its curvature at zero follows by differentiating this integrated identity in the finite spin system. Formula (7) retains the actual field and environment at the stopping state.

The distinction from a spatially Markov backbone can also be tested with a signed terminal bundle \(b\) supported on the positive side. If \(|F|\le1\) is any history observable up to first plane arrival in a cross experiment, the corresponding signed first-arrival vector obeys \(|u_{a,F}|\le u_a\). Thus
\[
 |\Theta_h^{a,\theta b}(F)|^2
 \le L_h(a)[G_h(b,\theta b)+M_h(b)].                                  \tag{8}
\]
For \(\ell\ge |b|\), the left supremum over such \(F\), before squaring, is the integral under \(\Theta_h^{a,\theta\ell}\) of the bounded quantity \(|H_{\theta b,h}(\xi_\tau)|/H_{\theta\ell,h}(\xi_\tau)\). It is an exact measure of how well the prefix distinguishes the signed far magnetic source. For comparison, at zero field in a physical parity graph an arbitrary bounded decoration depending on the source mark and only the half-current on its side obeys the same Schwarz bound with factors \(G_0(a,\theta a)G_0(b,\theta b)\). Splitting the high-temperature sum on the site mirror leaves the positive semidefinite boundary parity matrix \(Z_P^{D\triangle D'}\), proportional to the spin Gram \(\langle\sigma_D\sigma_{D'}\rangle_P\). The diagonal norm of the decorated positive source is bounded by its undressed one since \(|F\,\theta F|\le1\) term by term. These statements concern different sampled histories. For a remote Laplacian probe \(b\), the small native reflected norm \(G_0(b,\theta b)\) on a physical Gaussian Coulomb scale leaves \(M_0(b)\) as the explicit cost in transferring this prediction bound to the first-passage diffusion experiment.
