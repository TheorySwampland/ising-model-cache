# A radial two-point criterion for the full Ward identity on a continuous spectrum

Fix any actual **Euclidean-invariant** magnetic moment tangent of the original critical Ising field. Write its covariance as $C=c\delta+K(x)\,dx$, $c\ge0$, with $K(r)=\int_0^\infty e^{-mr}\eta(dm)/(4\pi r)$ and $\int(1+m^2)^{-1}\eta(dm)<\infty$. If $\int e^{b m}\eta(dm)<\infty$ for some $b>0$, this same tangent is Gaussian. The [native contact construction](native-contact-stress.md) consequently gives a shrinking local original-spin stress insertion with all unit translation Ward contacts, on the original magnetic subsequence. The mass measure may be continuous and may include zero mass. In particular every compactly supported mass measure qualifies. The underlying relativistic rigidity theorem is due to Baumann; the work here is to verify its reconstruction and spectral hypotheses from the native tangent and recover its full Euclidean collision terms.

## A test at one positive separation

Set $F(r)=4\pi rK(r)$. For any fixed $r>0$ and $b>0$, differentiation under the positive mass integral and monotone convergence give
$$
 \sum_{n=0}^{\infty}\frac{(r+b)^n}{n!}(-1)^n F^{(n)}(r)
       =\int_0^\infty e^{bm}\eta(dm),                              \tag{1}
$$
allowing either side to be infinite. Thus finiteness of this positive series at one separated two-point location suffices for the Ward conclusion. Each fixed derivative is an observable of the separated tangent covariance: first take original magnetic moment limits on smooth tests in disjoint neighborhoods, and then differentiate the analytic separated density, or use its finite differences after that limit. No finite-mesh uniform estimate in derivative order is used. Equivalently $F$ extends real analytically to a neighborhood of zero. Indeed a positive exponential moment supplies such an extension. Conversely at the origin the extended derivatives give $(-1)^n F^{(n)}(0)=\int m^n\,d\eta$ by monotone convergence from $r>0$, and the positive Taylor series at a sufficiently small negative argument gives the moment. The contact atom in $C$ does not enter these separated observations.

On every non-Gaussian Euclidean-invariant tangent one therefore has the sharp necessary condition
$$
 \limsup_{n\to\infty}
 \left[\frac{(-1)^n F^{(n)}(r)}{n!}\right]^{1/n}
                 =\frac1r \qquad (r>0).
 \tag{2}
$$
The positive series with $(r+b)^n$ in (1) diverges for every $b>0$, whereas replacing $r+b$ by any $0<t<r$ gives the finite Laplace transform at $r-t$. This determines its radius. Conditions (1) and (2) concern exponential ultraviolet mass tails and do not subsume sparse support with unrestricted mass weights.

## Wightman reconstruction from the native hierarchy

Use the Osterwalder–Schrader second reconstruction theorem, §IV.1, condition $E0''$ and Theorem $E''\to R'$. Its stronger product-test form asks for a single Schwartz seminorm on each one-coordinate test and a factorial bound in the order of the moment. For $p_s(f)=\sup_x(1+|x|)^s|f(x)|$, choose $s>3$. The positive measure $C(x-y)$ obeys
$$
 Q(|f|,|g|)\le D\,p_s(f)p_s(g)
$$
with $D$ independent of the two tests. Near the relative origin use local finiteness of $C$ and integrability of $(1+|x|)^{-s}$. Away from it $K$ is bounded, and the two separate weights are integrable. The full actual Ising moment measure is nonnegative and dominated at even order by the sum over magnetic Wick pairings. Thus for all Schwartz product tests,
$$
 |S_{2k}(f_1\otimes\cdots\otimes f_{2k})|
 \le (2k-1)!!\,D^k\prod_{i=1}^{2k}p_s(f_i).
$$
Odd moments vanish. Each fixed-order joint measure is tempered by the same domination. Replacing $p_s$ by a larger fixed defining Schwartz seminorm gives exactly the more-than-sufficient $E0''$ estimate, with constants of factorial growth. This avoids assuming that bare temperedness without an order bound suffices for reconstruction.

Translations, magnetic moment symmetry and reflection positivity on the polynomial domain are inherited from the original Ising field. Euclidean invariance of the *entire* hierarchy is the hypothesis in this note; it yields reflection positivity at every rotated plane. The cluster property follows from the [native compactness and association theorem](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/compactness-route.md): covariances of bounded smooth functions of finitely many nonnegative magnetic smears in widely separated boxes are bounded by a finite sum of cross two-point covariances, which tend to zero. Approximate general signed smooth smears by differences of nonnegative ones, and polynomials by bounded smooth truncations using their uniform moment envelope. The same Schwartz bounds extend the cluster statements by approximation. Hence the OS hypotheses for a local scalar Wightman field with unique cyclic vacuum hold in three space-time dimensions. Reconstruction identifies the analytically continued Schwinger data at distinct ordered times; distributions supported at coincident Euclidean positions will be recovered separately from the native inequalities. [Osterwalder and Schrader, 1975, §IV.1, (4.1)–(4.2)](https://doi.org/10.1007/BF01608978)

## Exponential decay in invariant mass

In two spatial dimensions the reconstructed two-point spectral measure, up to Fourier convention, is
$$
        d\widehat W_2(p)
         =\int \eta(dm)\frac{d^2k}{2\omega_m(k)}
                  \,\delta_{(\omega_m(k),k)}(dp),\qquad
                  \omega_m(k)=\sqrt{|k|^2+m^2}.
$$
This is fixed by uniqueness of the Laplace–Fourier transform of the measured Schwinger two-point function at positive time. The displayed Euclidean $c\delta$ is invisible at that stage. The mass entering Baumann's hypothesis is the Lorentz invariant $\sqrt{(p^0)^2-|k|^2}=m$, as opposed to the energy $p^0$. For $N>1$ the shell integral of $(1+p^0)^{-N}$ with respect to $d^2k/(2\omega_m)$ is $\pi(1+m)^{1-N}/(N-1)$ by polar integration, also at $m=0$. On the forward cone $1+p^0$ is comparable to $1+|p|$ in Euclidean norm. Positivity then shows that existence of an $\alpha>0$ for which $e^{\alpha\sqrt{p^2}}\widehat W_2$ is tempered is equivalent to $\int e^{b m}\,d\eta<\infty$ for some $b>0$: polynomial factors in the mass can be absorbed by slightly decreasing a positive exponent.

Baumann's Theorem 1 applies to a local Wightman field in dimension $d\ge3$ under this exponential temperateness assumption. It forces a generalized free field, with no extra absence-of-zero-mass hypothesis in dimension three. For dimension and conventions see also Fernández, Fröhlich and Sokal, Proposition 15.14. Thus the reconstructed connected four-point function vanishes and the original $U_4$ vanishes at distinct ordered Euclidean times, hence at all separated points by the native analyticity theorem. [Baumann, 1986, Theorem 1](https://doi.org/10.1063/1.527188) · [Fernández, Fröhlich and Sokal, §15.1, Proposition 15.14](https://webspace.science.uu.nl/~ferna107/papers/root.pdf)

Finally the Ising fourth cumulant charges no magnetic pair diagonal. For each diagonal $x_i=x_j$ use the crossed-pair bound on $-U_4$ for the partition $ij|kl$. In both positive dominating covariance products, $x_i,x_j$ are independent Lebesgue centers even if contact atoms occur in their relative coordinates. The diagonal has zero mass in each product. The full distribution $U_4$ therefore vanishes. The [corrected Lee–Yang fourth-deficit criterion](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md) then gives all moments Gaussian with covariance $c\delta+K$ and the original moment envelope gives determinacy, as in [the finite-spectrum proof](finite-spectrum-rigidity.md#higher-moments-and-stress). This verifies the full magnetic input to the original-spin Ward theorem, including overlapping tests. It leaves open which mass-tail behavior the known Euclidean selector actually has.
