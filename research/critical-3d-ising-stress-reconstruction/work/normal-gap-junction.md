# The junction weight of two perpendicular normal gap insertions

Use a finite rectangular free box, two interior coordinate cuts normal to \(x,y\), and \(L\) sites along their common \(z\) direction. Let \(Z_S\) be the ordinary zero-field partition function of the box enlarged by inserting one complete vacant row in each direction in \(S\subset\{x,y\}\). Write \(\rho_S(\sigma)\) for the marginal likelihood, relative to the original box, of the original labeled spins in that enlarged box, retaining the natural shifted labeling. Its expectation against any probe is exactly the complete gap experiment on that enlarged box. The single-plane factors \(\rho_x,\rho_y\) are the \(T^2/T\) adjacent-row ratios for their own normal transfers times the respective partition-function constants; integrating the new row gives these ratios directly.

The joint likelihood equals \(\rho_x\rho_y\) times a positive factor \(C_\Lambda\). Up to a spin-independent normalization, its logarithm admits a uniformly exponentially accurate approximation by a spin function on a tube about the crossing line:
\[
 \big|\log C_\Lambda(\sigma)-c_\Lambda-\Gamma_w(\sigma)\big|
       \le C L q^w,\qquad q=4\tanh\beta_c<1.                       \tag{1}
\]
Here \(\Gamma_w\) uses only retained spins on the two single-plane collars within \(w+O(1)\) lattice spacings of the line, and the constants do not depend on the dimensions of the box. The factor can depend on those spins even at positive temperature in the smallest crossing box. Thus the unmodified product of two transverse Euler insertions and the [joint rectangular difference](transverse-gap-contact.md) already differ at the level of finite Gibbs specifications.

## Exact surgery in the hidden rows

Given the retained configuration, let \(u\) be the inserted \(x\)-row and \(v\) the inserted \(y\)-row, with *independent* conditional laws for their respective one-gap boxes. They are ordinary square Ising sheets with nearest-neighbor interaction \(\beta_c\) in fixed fields from their two adjacent retained rows. Write \(u^-_z,u^+_z\) for the two sites straddling the \(y\)-cut in the first sheet and \(v^-_z,v^+_z\) for the analogues in the second. Then
\[
 C_\Lambda(\sigma)=\frac{Z_x Z_y}{Z_\varnothing Z_{xy}}\,
  \mathbb E^\sigma_{u,v}\!
  \left[\sum_{\eta\in\{\pm1\}^L}\exp\!\left\{\beta_c
     \left(\sum_{z=1}^{L-1}\eta_z\eta_{z+1}+
       \sum_{z=1}^L [\,\eta_z(u_z^-+u_z^++v_z^-+v_z^+)
                        -u_z^-u_z^+-v_z^-v_z^+\,]\right)\right\}\right].       \tag{2}
\]
Indeed, remove the two transverse sheet bonds at every \(z\), fill their joint vacancy by the new line \(\eta\) and join that line to the four neighbors. All other hidden bonds and fields agree with those in the independent sheet specifications. All deleted *original* bonds have canceled exactly in the ratio of the three likelihoods. Formula (2) also bounds the absolute logarithm of the conditional factor by \(CL\), uniformly in the boundary data.

To see that this factor need not be constant, take a \(2\times2\times1\) free box with both cuts in the middle, and put \(\beta>0\). In a checkerboard retained state the four sheet fields vanish. The conditional factor in (2) without its partition-function constant is \(2\cosh^2\beta\). In a striped state with the left column plus and the right column minus the four fields are \(0,0,2\beta,-2\beta\). Summing the four peripheral sites at fixed \(\eta\), and dividing by their two sheet partition functions, gives
\[
  \frac{4\cosh^2\beta\,\cosh(3\beta)}
       {e^\beta+e^{-\beta}\cosh(4\beta)} > 2\cosh^2\beta .
\]
For strictness, multiply \(2\cosh(3\beta)-e^\beta-e^{-\beta}\cosh(4\beta)\) by \(2e^{5\beta}\); the result is \((e^{2\beta}-1)^3(e^{2\beta}+1)>0\).

## Exponential sensitivity bound across a sheet

With unit nearest-neighbor coupling the classical infrared critical-point bound gives \(\beta_c\le W/6<0.253\), where \(W\) is Watson's cubic lattice integral. In particular \(4\tanh\beta_c<1\). The bound and its normalization are recorded in the [review of the classical bounds, Section 1.2](https://arxiv.org/pdf/2611.31872#page=3).

Consider the logarithm of the hidden partition-function ratio in (2) as a function of the dimensionless fields \(h_b\) on the two sheets. Its derivative in \(h_b\) is the difference of the mean spin at \(b\) in the surgically joined system and in the corresponding independent sheet. Pin the four sheet boundary lines \(u^\pm,v^\pm\). Outside those lines the conditional Gibbs specifications now coincide, for all field values, since every changed bond touches only pinned or new-line spins. In any remaining sheet component the single-site conditional Bernoulli probabilities vary by at most \(\tanh\beta_c\) per changed nearest neighbor, uniformly in the field. In a coupling by common heat-bath updates the disagreement probabilities are therefore bounded by the sum of paths from the site to the pinned boundary weighted by \((\tanh\beta_c)^\ell\). Explicitly, take a stationary coupling of the finite update chains, bound each site's disagreement by the weighted neighbor sum at its update, and iterate to the boundary; the residual after \(m\) iterations is at most \(q^m\). Consequently the difference of the two means at distance \(d\) from the pinned lines is bounded by \(2q^d/(1-q)\), including after averaging over either pinned boundary law. This proof requires no mixing estimate in the full three-dimensional system or in the joined graph.

Set the external fields deeper than \(w\) to zero on the two sheets to define \(\Gamma_w\) by the logarithm of the resulting conditional factor. At every depth there are at most \(4L\) affected fields and \(|h_b|\le2\beta_c\). Integrating the derivative estimate and summing the geometric series proves (1) with \(c_\Lambda=\log[Z_xZ_y/(Z_\varnothing Z_{xy})]\). Spin reversal leaves the approximant even. Fields at the included sites are determined by the retained spins at one normal step.

For clarity the finite-box signed second insertion has reading
\[
 a^{-2}\,\mathbb E_\varnothing
   [(1-\rho_x-\rho_y+\rho_x\rho_y C_\Lambda)F] .
\]
Replacing \(C_\Lambda\) here by \(\exp(c_\Lambda+\Gamma_w)\) costs at most \(a^{-2}(e^{CLq^w}-1)\,\mathbb E_{xy}|F|\), with the magnetic expectation in the joint enlarged box. For fixed smooth compact source profiles the latter is bounded uniformly by free-box comparison of each positive even moment envelope to the infinite-volume bound and Hölder; the retained labels occupy a bounded enlarged support. For example, with \(L\) polynomial in \(1/a\), a sufficiently large logarithmic width gives a physically shrinking junction tube and vanishing replacement error. These are uniform finite-box statements. Passing to the critical infinite-volume tangent with the true factor uses free exhaustion for the four ordinary expectations at each mesh; a shrinking-width replacement along that exhaustion additionally requires \(a\log L\to0\) and enough width to make \(Lq^w=o(a^2)\). No limit for the undressed product after \(a^{-2}\) rescaling is needed in (1) or (2).
