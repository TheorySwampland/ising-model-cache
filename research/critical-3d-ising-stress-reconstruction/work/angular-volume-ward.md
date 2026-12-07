# One local strain sequence for unbounded finite angular bandwidth

Use \(\Omega=\rho\,dx=e^{-x^TAx}dx\) and \(L_\rho\) from [the weighted-volume theorem](weighted-volume-ward.md). Call a compact smooth velocity admissible when \(e^{-x_1}L_\rho v\), restricted to the circles \((r\cos\theta,r\sin\theta,z)\), has angular Fourier degree at most some finite integer \(m(v)\) independent of \((r,z)\). Its radial and axial coefficients are arbitrary smooth profiles subject to compatibility on the axis and the zero weighted integral. There is **one symmetric shrinking original-spin tensor sequence** giving unit one-insertion Ward responses on every admissible strain, for arbitrary ordinary compact smooth magnetic words on every magnetic tangent. The growing bandwidth does not require increasing differentiability of the magnetic profiles in a fixed-order estimate. Its contact extension realizes any finite string of these transports, with reflected-norm convergence for tests compactly on one side with clearance. The admissible velocities are dense in the smooth compact velocity space, but the resulting readings have unbounded norms on a fixed compact velocity test space already for one two-bump word on each tangent with nonzero regular covariance.

## Exact local reconstruction with first mask derivatives

Fix a ball \(B\), a point \(c\in B\), and a degree \(N\). For \(x\in B\), write \(d=x-c\) and
\[
 W_c h(x)_k=(h(c)d)_k+
 \int_0^1(1-t)d_i d_j
     (\partial_i h_{jk}+\partial_j h_{ik}-\partial_k h_{ij})(c+td)\,dt .
\]
If \(h=e(v)\), then \(v(x)=R_c(x)+W_c h(x)\) for a single rigid velocity \(R_c(x)=v(c)+(\operatorname{skew}\nabla v(c))d\). Only one mask derivative occurs, regardless of bandwidth.

Set \(n=-2Ax\). There are six finite real linear combinations of point evaluations \(\ell_i\) inside \(B\) with these properties:

* Each combination uses points on a single circular arc in \(B\) at some fixed \(r>0,z\), and annihilates all \(e^{r\cos\theta}\) times trigonometric polynomials of degree at most \(N\).
* The six numbers \(\ell_i(n\cdot R)\) determine the six coefficients of a rigid velocity \(R\).

Indeed, an ordinary trigonometric polynomial \(p\) agreeing on any open arc with \(e^{r\cos\theta}q\) for a trigonometric polynomial \(q\) must vanish for \(r>0\). In the complex variable \(s=e^{i\theta}\) the two Laurent polynomials would satisfy \(p(s)=\exp(r(s+s^{-1})/2)q(s)\) on \(\mathbb C^*\), which has incompatible growth along the positive real axis unless both vanish. Every function outside the finite-dimensional span on an arc is detected by a finite linear combination of point evaluations annihilating that span: evaluate a basis at an invertible choice of nodes, interpolate, and evaluate the residual at one additional node. A rigid field invisible to all these combinations would therefore have \(n\cdot R=0\) on every circular arc in \(B\) off the axis, because \(n\cdot R\) is a polynomial of degree at most two in Cartesian coordinates. Polynomial uniqueness and distinct eigenvalues of \(A\) force \(R=0\), as in [the fixed-band construction](compressible-ward-bracket.md). Finite-dimensional duality selects six combinations.

Given a mask \(h\), solve for a rigid \(R\) by taking
\[
          \ell_i(n\cdot R)=-\ell_i(\operatorname{tr}h+n\cdot W_ch),
                   \quad 1\le i\le6 .
\]
Define the output on the ball as \(R+W_c h\). For \(h=e(v)\) and \(m(v)\le N\) the equations express \(\ell_i(L_\rho v)=0\); hence the output is identically \(v\). For any mask, each output derivative of order \(k\) is bounded by \(C_{B,N,k}\|h\|_{C^{k+1}(B)}\). The constants may grow with \(N\); the derivative loss is one.

## Native implementation on one schedule

Cover the cube \([-N,N]^3\) and a collar by finitely many such balls of diameter at most \(1/N\). Patch their outputs using smooth cutoffs subordinate to the balls summing to a compact cutoff which is one on the cube and between zero and one globally. Denote this operator by \(D_N\). It has propagation at most \(1/N\), and its \(C^k\) operator bound from \(C^{k+1}\) is a finite \(C_{N,k}\). For a compact admissible \(v\), \(D_Ne(v)=v\) globally once its support lies in the cube and \(N\ge m(v)\). The smooth extension by zero outside the covering is part of the cutoff construction.

Let \(I_a h(y)=a^3\sum_p h(ap)\eta_{\lambda}(y-ap)\) with a smooth compact unit mollifier in the unit ball and \(\lambda=1/\log(1/a)\) at small mesh. For each fixed \(k\),
\[
             \|I_a-1\|_{C^{k+2}\to C^{k+1}}\longrightarrow0 .
\]
Indeed convolution costs \(O(\lambda)\) in this estimate, and cubical Riemann summation of each kernel derivative of order at most \(k+1\) costs \(O_k(a\lambda^{-k-2})\) for \(a\le\lambda\), uniformly in the center. Choose decreasing mesh thresholds so that at stage \(N\) the products of these errors with \(1+C_{N,k}\) are below \(1/N\) simultaneously for \(k\le N\), and \(\lambda\le1/N\). This gives a single slow schedule \(N(a)\to\infty\). Transpose the sample-to-velocity coefficients of \(D_N I_a\) onto the original one-site force scores, with readout \(G_a((D_N I_a h)|_{a\mathbb Z^3})\). The coefficients are independent of the velocities, magnetic words and state, symmetric in the mask indices, and supported within \(2/N+O(a)\) of the tensor site. The line integrals above give finite deterministic coefficients after inserting the finite stencil of lattice samples. The force scores are centered.

For every fixed admissible \(v\), these mask velocities converge to \(v\) in every fixed \(C^k\) norm. Their supports stay in a common compact set. The conditioned one-site identity of the weighted-volume theorem now yields \(\mathbb E[\delta_vF]\) for all ordinary compact smooth words. For several such strains apply the [ordered contact prescription](ordered-ward-contact.md) at the velocity marks before the last transpose. All estimates there are on the uniformly bounded mask velocities and their fixed derivatives; moving the mask transpose to the end increases the exceptional diagonal radius only to \(O_k(a+1/N)\). This yields the ordered responses and the one-sided reflected states on the stated tests. For jointly varying profiles these bounds apply on each fixed angular degree to compatible strains and smooth families of magnetic slots; no estimates on unrelated symmetric masks enter the conclusion.

## Density and failure of a distributional extension of this sequence

Given arbitrary \(v\in C_c^\infty\), project \(e^{-x_1}L_\rho v\) onto angular modes \(|j|\le m\) by the rotation group about the third axis and multiply back by \(e^{x_1}\). The result converges to \(L_\rho v\) in every smooth norm on a common compact set: integration by parts in the rotation parameter gives arbitrarily rapid uniform decay for all Cartesian derivatives on the rotation-saturation of the support. Subtract a multiple tending to zero of a fixed positive compact order-zero mode to restore zero weighted integral. The [compact divergence primitive](compressible-ward-bracket.md) is continuous on a common coordinate box after division by \(\rho\). Apply it to the difference of these weighted divergences and add that correction to \(v\). The resulting admissible velocities converge smoothly on a fixed compact box to \(v\).

On a tangent with nonzero regular covariance, take the [two separated positive magnetic bumps](weighted-volume-ward.md) and a smooth velocity equal to a fixed translation near one support and zero near the other, with nonzero true response. Its strain is zero on neighborhoods of both supports. For all fine meshes the force coefficient \(D_NI_a e(v)\) vanishes there by shrinking propagation. Every one-site conditional score then reads zero exactly, since no magnetic profile uses its marked spin. Thus this sequence gives zero on that velocity. On a fixed compact box containing the above approximants, pointwise boundedness of its two-bump readings on *all* smooth velocities would give equicontinuity by uniform boundedness on the Fréchet space of tests supported in the box. Density and the true continuous Ward derivative would then give the correct limit also on this velocity, a contradiction. Hence on that box there is even a smooth velocity with unbounded two-bump readings along the sequence. This identifies the obstruction to passing from arbitrarily high finite angular bandwidth to the full distributional stress.
