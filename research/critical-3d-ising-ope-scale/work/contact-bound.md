# Averaged contact for the native weighted walk

This deterministic estimate applies to the walk with transition probability \(P(x,z)=F_z/\sum_{w\sim x}F_w\) that appears in the native conditional-spin equation. It pays the singleton contact term after averaging; it does not estimate the nonlinear thermal remainder.

## Lemma

Let \(\Omega\subset\mathbb Z^3\) be finite. Suppose \(F_x>0\) for every vertex in \(\Omega\) and its nearest-neighbor boundary, and suppose on every edge having at least one endpoint in \(\Omega\)
\[
a h^2\le c_{xz}:=F_xF_z\le b h^2
\tag{1}
\]
for fixed \(0<a\le b<\infty\). The walk is killed at its first exit from \(\Omega\). For \(y\in\Omega\), set
\[
H_y(x)=\mathbb P_x(\tau_y<\tau_{\Omega^c}),
\qquad H_y(y)=1.
\]
For any probability array \(\mu\) supported in \(\Omega\) with \(\|\mu\|_\infty\le A r^{-3}\), \(r\ge1\),
\[
\boxed{\quad
\sum_{x,y\in\Omega}\mu(x)\mu(y)H_y(x)
\le C\frac{b}{a}\frac{1+A}{r}.
\quad}
\tag{2}
\]
The constant is numerical and independent of \(h,\Omega,r\). In particular, the average over a near window of width \(r=\rho R\), with \(\rho>0\) fixed, is \(O(R^{-1})\) whenever the local crossed gains are uniformly comparable. Folded windows are covered because their multiplicity weights have maximum at most \(8r^{-3}\).

## Proof

Put \(C_x=\sum_{z\sim x}c_{xz}\). Then \(P(x,z)=c_{xz}/C_x=F_z/\sum_{w\sim x}F_w\). The killed conductance Laplacian is
\[
(L_c f)(x)=\sum_{z\sim x}c_{xz}(f(x)-f(z)),\qquad f=0\text{ outside }\Omega.
\]
Writing \(C\) also for the diagonal matrix with entries \(C_x\), one has \(I-P=C^{-1}L_c\), so
\[
G_P:=(I-P)^{-1}=L_c^{-1}C.
\]
The strong Markov property at \(\tau_y\) gives
\[
G_P(x,y)=H_y(x)G_P(y,y).
\]
Since the visit at time zero contributes one, \(G_P(y,y)\ge1\), whence \(H_y(x)\le G_P(x,y)\). Entrywise nonnegativity of \(L_c^{-1}\), and \(C_y\le6bh^2\), imply
\[
\sum_{x,y}\mu(x)\mu(y)H_y(x)
\le6bh^2\,\langle\mu,L_c^{-1}\mu\rangle.
\tag{3}
\]

Let \(L_0\) be the killed combinatorial Laplacian with all edge conductances one. The Dirichlet forms satisfy \(L_c\succeq ah^2L_0\). Inversion of positive definite forms reverses order, so
\[
\langle\mu,L_c^{-1}\mu\rangle
\le(ah^2)^{-1}\langle\mu,L_0^{-1}\mu\rangle.
\tag{4}
\]
The variational formula for the inverse Dirichlet form bounds the last quadratic expression by the corresponding whole-lattice Green energy. One may take increasing finite boxes to justify this statement; transience in three dimensions also follows directly from the integrable Fourier formula below. Extend \(\mu\) by zero and put \(\widehat\mu(k)=\sum_x\mu(x)e^{ik\cdot x}\). Then
\[
\langle\mu,L_0^{-1}\mu\rangle
\le\frac1{(2\pi)^3}\int_{[-\pi,\pi]^3}
\frac{|\widehat\mu(k)|^2}{\lambda(k)}\,dk,
\qquad \lambda(k)=2\sum_{i=1}^3(1-\cos k_i).
\tag{5}
\]
On the frequency cube \(\lambda(k)\ge c|k|^2\). In \(|k|\le r^{-1}\), the bound \(|\widehat\mu(k)|\le1\) makes the integral at most \(C\int_0^{1/r}ds=C/r\). On the complement, \(\lambda(k)^{-1}\le Cr^2\). Plancherel and \(\sum_x\mu(x)^2\le\|\mu\|_\infty\) give an upper bound \(Cr^2 A r^{-3}=CA/r\). Combining (3)–(5) proves (2).

No pointwise heat-kernel estimate, continuum exponent, or Gaussian scaling limit was used. The dimension enters in the low-frequency integral and the density bound. In the actual critical model, the inherited SQ geometry supplies (1) with \(h=h_R\) on any fixed near cube and its one-step enlargement that lie inside its separation envelope. At a fixed subcritical temperature a macroscopically wide cube need not have comparable \(F_x\); the constants in (1) may deteriorate, and the physical Wick weight is independently cut off as described in the pinned backend.

## What is and is not paid

If a discrete mean-value representation for the DSS kernel fixes its diagonal value to one, the harmonic propagation of that single-site boundary value contributes at most the left side of (2). The contact therefore vanishes after fixed-ratio averaging. It cannot by itself produce an order-one Binder floor. Any such floor must be supplied by the actual nonlinear interior forcing or by a nonvanishing outer boundary contribution. No estimate for either term is asserted in this lemma.
