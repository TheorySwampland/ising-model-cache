# The scales carrying a divergent magnetic susceptibility

Fix an actual window-normalized magnetic tangent \(\mu\) of the original spins, with covariance \(c\delta_0+K(|x|)\). Write \(\mu_R=\mathcal R_R\mu\) for its magnetic law at scale \(R\) after restoring the unit reference-window variance. Let \(\gamma_C,\gamma_W\) be the window-normalized pure Coulomb and pure white Gaussian fields. The [two-window criterion](two-window-ward-criterion.md) selects a Coulomb cluster law if \(\int_1^\infty K(R)dR=\infty\). The following result locates the scales that carry this integral, bounds their covariance error, and supplies a common native stress measurement on entire intervals of scales.

For every magnetic neighborhood \(N\) of \(\gamma_C\) (including any finite list of joint moment tests) and every \(L\ge0\),
\[
 \int_{\{R\ge1:\ \exists\,1\le s\le e^L,\ \mu_{sR}\notin N\}}
                  K(R)\,dR\ \le C_{\psi,N}(1+L).                         \tag{1}
\]
The constant is uniform over all actual tangents. When the line susceptibility diverges, sampling \(R\in[1,T]\) proportionally to \(K(R)dR\) thus selects the pure Coulomb Gaussian law with probability tending to one, simultaneously on a whole multiplicative interval. Its logarithmic length may be any \(L(T)=o(\int_1^T K(R)dR)\). No white contact remains in the selected law. For covariance there is a linear integrated estimate: the left side with the exceptional-set indicator replaced by
\[
 \sup_{1\le s\le e^L}\big|\operatorname{Cov}_{\mu_{sR}}(X(f),X(g))
                      -\operatorname{Cov}_{\gamma_C}(X(f),X(g))\big|
\]
is at most \(C_\psi(1+L)N(f)N(g)\), where \(N(f)=\|f\|_1+\|f\|_2\).

There is a short-distance counterpart even on a contact-free tangent. Put \(u(R)=R^{-3}\mathbb E_\mu X(\psi(\cdot/R))^2\). With \(R\le1\), measure \(u(R)dR/R\) and \(e^{-L}\le s\le1\), both estimates hold for \(\gamma_W\), using \(N_1(f)=N(f)+\|\nabla f\|_2\) for the covariance bound. This sampling has divergent total mass exactly when
\[
                  c>0\quad\text{or}\quad
                  \int_0^1 r^2 K(r)\log(1/r)\,dr=\infty .                  \tag{2}
\]
Thus the second condition alone selects pure white Gaussian magnetic behavior on almost all ultraviolet scales for this weight, even when the tangent from which one starts has no white contact.

## Integrated two-window deficit

Use the compact original tangent family and its exact [bilateral normalization flow](../input/foundation.md). Write \(w(R)=R^{-5}\mathbb E_\mu X(\psi(\cdot/R))^2\). The positive Yukawa representation makes \(w\) nonincreasing, while \(u(R)=R^2w(R)\) is nondecreasing by the radial monotonicity of the reference-window autocorrelation \(b\); both equal one at \(R=1\). The Coulomb deficit of the law at \(sR\) is
\[
          d_C(\mu_{sR})=1-\frac{w(2sR)}{w(sR)}
                   \ \le\ 1-\frac{w(2e^L R)}{w(R)}\qquad(1\le s\le e^L).
\]
Multiply by \(w(R)dR/R\) and integrate on \(1\le R\le T\). After translating the logarithmic variable, the contribution at the upper endpoint has negative sign; the lower endpoint costs at most \(\log2+L\). Moreover \(4\pi R K(R)\le C_\psi w(R)\), by restricting the formula for \(w\) to an annulus inside the unit ball where \(b>0\) and using that \(rK(r)\) decreases. The deficit is continuous and its only zero on the compact family is \(\gamma_C\): at zero the covariance has only the massless pole, and the [finite-spectrum magnetic rigidity](finite-spectrum-rigidity.md) identifies the *entire* law. Hence \(d_C\) has positive minimum outside \(N\), unless the exceptional set is empty. This gives (1). The pointwise linear covariance bound from the two-window criterion gives the integrated estimate by the same calculation. In particular a bounded continuous functional of the full magnetic law converges in the sampled mean to its Coulomb value; the exceptional weight in (1) controls any fixed threshold.

For the ultraviolet calculation put \(d_W(\mu_{sR})=u(2sR)/u(sR)-1\). Since \(u(2t)/u(t)\le4\), for \(e^{-L}\le s\le1\)
\[
 d_W(\mu_{sR})\le4\left(1-\frac{u(sR)}{u(2sR)}\right)
                  \le4\left(1-\frac{u(e^{-L}R)}{u(2R)}\right).
\]
Multiplication by \(u(R)\le u(2R)\) and integration over \(0<R\le1\) cost at most \(4u(2)(L+\log2)\le16(L+\log2)\); integrate first on a finite log interval. Vanishing of this continuous deficit forces the pure white law by the independent white splitting. Apply the same compactness argument and the linear white covariance estimate. To check (2), use \(u(R)=c\|\psi\|_2^2+\int b(x/R)K(|x|)\,dx\). The compactly supported \(b\) is bounded above and bounded away from zero on a small centered ball. Tonelli bounds \(\int_0^1 b(x/R)dR/R\) between fixed positive multiples of \(\log(1/|x|)\) near zero; local three-dimensional integrability handles the remaining annulus.

## One finite-range stress measurement over the typical scales

For clarity write \(X_\epsilon=\rho_\epsilon*X\) with a smooth real compactly supported unit mollifier of radius \(\epsilon\). In the Coulomb case with covariance \(\alpha/(4\pi r)\), use the centered quadratic
\[
 S^C_{\epsilon,ij}=\alpha^{-1}:\!\big(\partial_i X_\epsilon\,\partial_jX_\epsilon
               -\tfrac12\delta_{ij}|\nabla X_\epsilon|^2\big)\!: .
\]
In the white case with covariance \(c_W\delta_0\), take
\(S^W_{\epsilon,ij}=-(2c_W)^{-1}\delta_{ij}:X_\epsilon^2:\).
Center in the measured law at each scale; the constants \(\alpha,c_W\) are fixed by the common window. For each endpoint these quadratics converge in their one-insertion magnetic readings against *uncut* smooth products to the full translation Ward value. In the Coulomb case apply Wick pairing to the two differentiated fields and use \(-\Delta(\alpha G_0*f)=\alpha f\) for each contracted leg. Integration by parts against \(e(v)\) gives \(f v\cdot\nabla(\alpha G_0*g)+g v\cdot\nabla(\alpha G_0*f)\) integrated over the two legs. In the white case their contractions give \(-c_W(\operatorname{div}v)fg\) integrated over space. In each case the other legs keep all ordinary pairings. Mollification can be removed uniformly on fixed boxes, bounded orders, and probes and velocities in the unit \(C^2\) ball, by the local integrability of the Coulomb gradient or the white approximate identity.

At each fixed resolution, dependence of these readings and of the Ward target on the magnetic law is continuous, uniformly on the indicated test families. Approximate the families in \(C^1\) by finite nets and use uniform finite-box mass bounds for the ordinary magnetic moment measures, including their diagonals. The smoothed stress is a quadratic with smooth joint kernel integrated against the mask, and the source transport uses just one derivative. Choose \(\epsilon_j\downarrow0\) with endpoint errors at most \(1/j\) for the first \(j\) orders and boxes, on unit test balls. For some neighborhood \(N_j\) the same stress at this fixed resolution has error at most \(2/j\) there against the actual magnetic moments of each law.

For either divergent sampling measure one can choose the resolutions so there is **one exceptional set of finite total sampling weight**. Prescribe any increasing sequence of log lengths \(L_j\to\infty\). For stage \(j\), (1) or its ultraviolet version shows that the entire bad set for \(N_j,L_j\) has finite measure. Choose strictly increasing \(T_j\to\infty\) so the tail of that set at \(R\ge T_j\), respectively \(R\le T_j^{-1}\), has measure at most \(2^{-j}\). Use stage \(j\) on the band \(T_j\le R<T_{j+1}\) or \(T_{j+1}^{-1}<R\le T_j^{-1}\). The union of the bad scales in those bands has total sampling measure at most one. At every other scale in the band, the same quadratic at resolution \(\epsilon_j\) satisfies all its Ward tests uniformly at every dilation between \(R\) and \(e^{L_j}R\) in the infrared, or between \(e^{-L_j}R\) and \(R\) in the ultraviolet. Divergence of the total sampling measure guarantees that these successful trials carry unbounded total weight. The rate of growth of the band endpoints can depend on the given tangent.

This experiment lifts to the original spins. For a fixed stage the entire range of physical dilations is compact in \((0,\infty)\). On a magnetic subsequence producing \(\mu\), window-normalized lattice moments at meshes \(a/R'\) converge uniformly to the dilated moments for \(R'\) in that compact range: rewrite all smears and the reference variance at mesh \(a\), where their scaled tests form compact families and the reference variance has a strictly positive minimum. Insert the same differentiated or undifferentiated mollified *lattice* magnetizations in the quadratic and center at the actual lattice expectation. Fixed-stage spatial Riemann sums and the same magnetic convergence preserve the uniform readings, also for the full test families by finite nets. Choose one sufficiently fine original mesh per stage, along the given subsequence, so this additional error is at most \(1/j\) throughout its scale range. Stencils have shrinking physical range in the tested coordinates. The sampling describes which deterministic original scaling experiments succeed. The convergence being measured concerns one stress and arbitrary finite magnetic words; no ordinary variance bound for the stress is used.
