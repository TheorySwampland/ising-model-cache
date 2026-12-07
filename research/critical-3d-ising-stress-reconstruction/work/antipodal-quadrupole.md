# Resolving the tensor polarization of a split spin pair with two bulk probes

Use the actual nonzero contact-free magnetic selector in the [foundation](../input/foundation.md), with window normalization. Its covariance is the positive Yukawa mixture \(K(r)=(4\pi r)^{-1}\int e^{-mr}d\eta(m)\), with \(K(r)\le C r^{-3/2}\) near zero. Write \(s_n\) for its ordinary magnetic moments. The [spherical quadrupole](quadrupole-magnetic-compactness.md) without a multiplicative power of the split is
\[
 Q^b_{ij}(x)=\int_{S^2} H_{ij}(n)\,\Phi(x-bn/2)\Phi(x+bn/2)\,d\omega(n),
 \qquad H_{ij}(n)=n_i n_j-\delta_{ij}/3 .
\]
Here \(\omega\) is uniform probability. Its vacuum expectation is zero. A stationary strain with sources at fixed macroscopic distances is the test of conserved stress. The following separate measurement works at distances comparable to the split and determines an open tensor reading of the original interacting operator.

Fix a center \(x_0\), a unit vector \(d\), and \(b>0\) sufficiently small. Use **any** nonnegative smooth unit-integral magnetic profiles \(f,g\) supported within \(\epsilon b\) of \(x_0-bd/2,x_0+bd/2\), respectively. The tensor center may likewise be integrated with any nonnegative smooth probability profile supported within \(\epsilon b\) of \(x_0\), or held pointwise at \(x_0\) in tangent kernels. Set \(u=x-bn/2, v=x+bn/2\). With the three profiles understood in all subsequent averages, define the positive scalar
\[
 D(b,\epsilon)=\int d\omega(n)\,\mathbb E_{x,y,z}
       [K(|u-y|)K(|v-z|)+K(|v-y|)K(|u-z|)] ,
\]
where this expectation denotes integration against the specified profiles, not an additional spin law. For an additional fixed ordinary magnetic word \(F\) with smooth compact profiles supported at positive distance from the center, one has
\[
 \frac{\langle Q^b_{ij}\,X(f)X(g) F\rangle}{D(b,\epsilon)}
   =H_{ij}(d)\,\langle F\rangle
              +O_F((\log(1/\epsilon))^{-1/3}) .                   \tag{1}
\]
The error is uniform in all these probability profiles, all directions and \(0<b\le b_0\), with \(b_0\) chosen to keep the four nearby labels away from the spectators. The constants depend on the tangent, on \(b_0\) and on the spectators. With no spectators one obtains a sign-definite shear measurement by choosing a shear matrix \(A\) and direction with \(d^T A d>0\). Both probes are ordinary volume probes with separated supports. At small \(\epsilon\), \(D\ge c K(c_0 b)^2\log(1/\epsilon)\) for fixed numerical \(c,c_0>0\). All estimates below use true Ising moments. At relative resolution tending to zero the entire leading tensor, including its coefficient in units of two measured covariances, is fixed.

## Two close pairs

The Ising four-point inequality gives
\[
 0\le -U_4(u,v,y,z)\le 2K(|u-v|)K(|y-z|).
\]
For example GKS gives the lower bound on the four-spin moment by *each* chosen pairing, and the switching four-point inequality bounds the absolute cumulant by twice the minimum of the three pair products. It applies at separated arguments and almost everywhere under volume integration. This version and its mass-normalized lift are used in [connected mass response](connected-mass-response.md). As \(|u-v|=b\) and \(|y-z|\ge b(1-2\epsilon)\), this cumulant costs at most \(C K(b/2)^2\), uniform even at simultaneous matching collisions. Also \(K(b)K(|y-z|)\) does not depend on \(n\) and its integral against \(H\) is zero. Thus the full magnetic tensor differs from the weighted integral of the two crossed pair products by at most \(C K(b/2)^2\). The inequalities do not require taking a Gaussian subsequence.

Here are angular bounds that retain their constants over different covariance scales. Write \(\theta\) for the distance to the closer of \(d,-d\) on the unit sphere. Outside caps of small radius \(\delta\) (with \(8\epsilon< c\delta\)), the distances of all crossed legs are at least \(c\delta b\), so the total crossed mass there is at most \(2K(c\delta b)^2\). On a matching cap, at \(C\epsilon<\theta<c'\delta\), both matched distances are at most \(C' b\theta\), so their product is at least \(K(C' b\theta)^2\). For \(C'\theta<c\delta\), monotonicity of \(rK(r)\) gives
\[
 K(C'b\theta)\ge (c\delta/(C'\theta))K(c\delta b).
\]
Angular integration with \(d\omega\asymp\theta\,d\theta\) consequently gives
\[
 D(b,\epsilon)\ \ge\ c_1\delta^2 K(c\delta b)^2\log(c_2\delta/\epsilon)
                                                               \tag{2}
\]
whenever the logarithm is positive with room in the interval. A fixed \(\delta\) yields the earlier logarithmic lower bound. This proof is pointwise in the three profile positions on their indicated supports and requires no uniform height bounds on the normalized bumps. The quantities at positive widths are finite by local integrability, since the magnetic variables are independent integrations.

On either cap \(H(n)-H(d)=O(\delta)\). On the complement the preceding upper bound and (2) yield relative error at most \(C/[\delta^2\log(c_2\delta/\epsilon)]\). Taking \(\delta=(\log(1/\epsilon))^{-1/3}\) for sufficiently small \(\epsilon\) proves polarization concentration at the rate in (1). For a fixed small cap (2) shows that the cumulant error divided by \(D\) is \(O(1/\log(1/\epsilon))\). The two distinct collisions are responsible for the logarithm: each single covariance is integrable on the sphere at this selector.

## Arbitrary external spectator order

The same reduction keeps the *actual* spectator moment in the leading term. It suffices to prove the following angular-integrated error bound with a constant depending on their fixed profiles:
\[
  \langle Q^b_{ij}\,X(f)X(g)F\rangle
  =\langle F\rangle\int H_{ij}(n)\,\mathbb E_{x,y,z}
       [K(|u-y|)K(|v-z|)+K(|v-y|)K(|u-z|)]\,d\omega(n)
        +O_F(K(c_3b)^2).                                             \tag{3}
\]
Here \(c_3>0\) is fixed. Odd spectator number vanishes throughout. Consider the orientation nearer to \(d\), where the potentially coincident pairs are \((u,y),(v,z)\); for the opposite half sphere interchange \(u,v\). All local-to-local edges outside these two matching pairs are then bounded by \(K(c_3b)\), including the edge between the two bulk probes. Each edge joining a local label to a spectator costs a bounded kernel, since their supports have positive clearance. Products on disjoint purely spectator pairs integrate with uniform bounds by local integrability, even when their profiles overlap.

Expand the magnetic word by first subtracting \(K(|u-y|)s_{n+2}(v,z,\mathrm{spectators})\) and then subtracting the \((v,z)\) pair from the latter moment. The connected error when a pair is subtracted is nonnegative on pinned spin products and bounded by a finite sum of pairings in which the two subtracted labels **both cross to other labels**. Indeed switch one connection between the pair and its complement as in [the original crossing inequality](tangential-face.md); in the remaining ordinary even moment the other label of the original pair must match another leg. Apply ordinary pairing domination to that remaining moment. For the second subtraction multiply the resulting bound by the first matched covariance. This gives a finite sum of complete pairings of all labels **other than** pairings containing both designated matching edges. This argument does not factor an Ising cumulant with actual spectators. Signs of the spectator profiles are allowed by absolute envelopes in the error estimate.

If such a pairing has one matching edge and the two other local labels do not match each other, both those labels must attach to spectators. The integral of the remaining matching kernel on the sphere is at most \(C b^{-3/2}\), uniformly over the offset of a magnetic pin within its small probe ball: the sphere of physical radius \(b/2\) has normalized cap area \(O((r/b)^2)\) inside any ball of radius \(r\le b\), and the singularity is at most \(Cr^{-3/2}\). Nonzero positive Yukawa mass on some compact mass interval gives \(K(c_3b)\ge c'/b\) on this range of \(b\), which pays that single cap integral. If the pairing contains no matching edge, it costs \(C_F(1+K(c_3b)^2)\) since there can be at most two purely local edges. The crossed product associated with the *opposite* orientation is also bounded by \(K(c_3b)^2\) on this half sphere. This proves (3) after adding both orientations. Choosing the constant in (2) at a fixed cap so \(c\delta<c_3\) gives (1) for every fixed spectator word. The argument also applies on separated compact sets of pinned spectator positions with no mutual coincidences.

## Local spin implementation and the order of scales

At fixed positive \(b,\epsilon\), the tensor is a limit of original local spin pairs. Use a smooth small mollifier at each internal leg, volume sampling with the original window normalization, a finite sphere quadrature, and the optional smooth tensor mask at \(x_0\). At fixed internal smearing these are ordinary magnetic moments. Removing the internal smearing at fixed split is justified by the same disjoint-pair integrability used in [the native quadrupole lift](quadrupole-magnetic-compactness.md#realization-using-the-original-spins). One may also use smooth angular integration directly. Center the native tensor and take its traceless component. Its physical support about the tensor test lies within \(b/2+o(b)\) at the chosen slow stages. The functions entering the two external spin sums are the stated ordinary compact smooth volume profiles.

For any prescribed sequences of stage parameters \(b\downarrow0\), \(\epsilon\downarrow0\) and profiles as above there is a common sufficiently slow choice of mesh thresholds on the magnetic selector realizing (1) along these stages, including a countable list of fixed spectator words by diagonalization. The magnetic correlation inequalities in (1)–(3) are uniform in \(b,\epsilon\) in the tangent; no rate of native convergence for arbitrary fast changes of the external profiles is asserted. The probe radii and distances here shrink with the internal spin separation. The fixed-volume Ward shear test in [quadrupole magnetic compactness](quadrupole-magnetic-compactness.md#a-relative-translation-testing-only-shear) still rules out bounded multiples of \(Q^b/b\) as a normalized stress. Matching (1) at the internal split alone does not set the coefficient of a force across a macroscopic closed surface.
