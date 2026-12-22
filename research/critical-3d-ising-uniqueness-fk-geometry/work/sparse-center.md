# Sampling one connected center per tile at polynomial spacing

Let \(R=1/a\), \(n=\lfloor R\rfloor\), \(\chi_n=\sum_{\|x\|_\infty\le n}G(x)\), and \(b_R=V(1/R)^{-1/2}\) for the fixed smooth window of the unit. For integer \(1\le m\le R\), partition the lattice into \(B=mz+\{0,\ldots,m-1\}^3\). Take center \(c_B=mz+r_m\), with each component of \(r_m\) equal to \(\lfloor (m-1)/2\rfloor\). Keep the center when it has an open path internal to \(B\) to its vertex boundary. For every global FK cluster \(C\), set
\[
 S_C(f)=\sum_{x\in C}f(x/R),\qquad
 A_C(f)=m^3\sum_{B:\ c_B\in C,\ c_B\leftrightarrow_B\partial B} f(c_B/R).
\]
The colored sum uses the independent Edwards–Sokal signs of the original clusters. All surviving centers have an open arm of length at least \(\lfloor(m-1)/2\rfloor\). The local observations are the partition of \(\{c_B\}\cup\partial B\) by interior bonds and the intertile bond states. Joining the complete partitions across intertile edges recovers the needed global grouping of centers, including possible reconnections arbitrarily far from the observed tiles.

For every real Schwartz \(f\),
\[
 \boxed{\qquad b_R^2\,\mathbb E\sum_C |A_C(f)-S_C(f)|^2
           \ \le\ C_f\,\frac{m^3}{\chi_n} .\qquad} \tag{1}
\]
Thus \(m^3=o(\chi_n)\) suffices. For example \(m=\max(1,\lfloor R^{4/9-\eta}\rfloor)\), \(0<\eta<4/9\), works from the bound \(\chi_n\ge c n^{4/3}\) in [BC1–6](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md). For a compact positive interval of scale ratios the same polynomial \(m(R)\) works simultaneously at all the individual radii \(\lambda R\), with uniform error bounds. Signs convert (1) to a same-scale \(L^2\) field estimate. It controls every fixed joint characteristic function, conditional covariance entries in \(L^1\), and the relative smooth-window standardization via Cauchy–Schwarz.

## Fourier comparison on the original lattice

First include every center. The signed probe difference then has coefficients \(d_x=(m^3{\bf1}_{x\in r_m+m\mathbb Z^3}-1)f(x/R)\). Given the FK bonds, averaging the cluster signs gives the exact identity
\[
 \mathbb E\sum_C\left|\sum_{x\in C} d_x\right|^2
 =\mathbb E\left|\sum_x d_x\sigma_x\right|^2
 \le C\int_{\mathbb T^3}|\widehat d(k)|^2 |k|_{\mathbb T}^{-2}\,dk .
\]
Here \(|k|_{\mathbb T}\) is Euclidean distance to \(2\pi\mathbb Z^3\) and \(dk\) is Haar measure. For the inequality use the finite periodic nearest-neighbor infrared bound at nonzero frequencies, with factor \(C/\sum_i(1-\cos k_i)\), and pass to the critical infinite-volume law. In this model the vanishing critical magnetization implies uniqueness of the Gibbs state, so the periodic limit equals the prescribed free state. Weak convergence of the torus spectral measures follows from convergence of all their Fourier coefficients. Away from zero the torus Riemann sums give measure domination by the indicated density. A possible atom at zero vanishes because \(G(x)\to0\): the normalized box average of the Fourier characters tends to the indicator of the origin on the torus and the corresponding average of \(G\) tends to zero. The majorant is integrable in three dimensions. See [Aizenman–Duminil-Copin–Sidoravicius, Proposition 1.3 and the critical continuity result](https://www.unige.ch/~duminil/publi/Ising3d.pdf). Schwartz sums pass from finite support by absolute summability.

The mask \(m^3{\bf1}_{x\in r_m+m\mathbb Z^3}-1\) has Fourier modes \(p\in P_m\setminus\{0\}\), where \(P_m=(2\pi/m)\mathbb Z^3\bmod 2\pi\), with coefficients of modulus one. By Poisson summation the sampled smooth probe satisfies \(|\widehat{f(\cdot/R)}(k)|\le C_{f,N}R^3(1+R|k|_{\mathbb T})^{-N}\) for any \(N>3\). Put \(w_p(k)=(1+R|k+p|_{\mathbb T})^{-N}\). Since the frequency spacing is \(2\pi/m\ge 2\pi/R\), shell counting gives \(\sum_{p\in P_m} w_p(k)\le C_N\) uniformly. In particular,
\[
 |\widehat d(k)|^2\le C_{f,N} R^6\sum_{p\ne0}w_p(k).
\]
For \(p\ne0\) split the integral at \(|k|_{\mathbb T}=|p|_{\mathbb T}/2\). On the outside, bound the singular weight by \(4/|p|_{\mathbb T}^2\) and use \(\int w_p\le C R^{-3}\). On the inside, \(w_p\le C(R|p|_{\mathbb T})^{-N}\), while the integral of \(|k|_{\mathbb T}^{-2}\) there is at most \(C|p|_{\mathbb T}\). Since \(R|p|_{\mathbb T}\ge 1\), the result on both regions is \(C R^{-3}|p|_{\mathbb T}^{-2}\). Finally \(\sum_{p\ne0}|p|_{\mathbb T}^{-2}\le C m^3\): the shell of grid radius \(j\) has \(O(j^2)\) sites and each costs \(O(m^2/j^2)\). Thus the unnormalized quadratic error is at most \(C_f R^3 m^3\). The window equals one on a cube of side \(n\), so BC5 and positivity give \(V(1/R)\ge cR^3\chi_n\) for large \(R\).

## Removal of failed centers and sampling threshold

When a center fails the path test, its global cluster is confined to its own tile without meeting the boundary. Two failed centers belong to different global clusters. Pathwise, the squared \(\ell^2(C)\)-norm of the removed contribution is therefore at most
\[
 m^6\sum_B|f(c_B/R)|^2\le C_f R^3m^3 .
\]
The sum estimate is uniform for \(m/R\le1\) by Schwartz decay. Combine with the preceding bound by the squared triangle inequality to obtain (1).

For the preliminary estimate retaining **every** center, the scale \(m^3/\chi_n\) is also a lower error bound up to constants for \(f=\psi\), \(m\ge2\), \(m=o(R)\). The event that a center is an isolated FK vertex has probability at least \((1-p)^6\), \(p=1-e^{-2\beta_c}\), by the FK conditional closed-edge lower bound. On that event its singleton cluster contributes exactly \((m^3-1)^2\psi(c_B/R)^2\) to the squared error. Summing this positive part over centers where \(\psi=1\) costs at least \(cR^3 m^3\) before normalization. The reverse bound \(V(1/R)\le C R^3\chi_n\) follows from a fixed finite cover of the window support by translates of the \(n\)-cube and BC5. After the path test these isolated centers have been removed, so this argument gives sharpness only for the preliminary all-center estimator. Identifying the distribution of the surviving, globally reconnected center groups between different observation scales remains open.
