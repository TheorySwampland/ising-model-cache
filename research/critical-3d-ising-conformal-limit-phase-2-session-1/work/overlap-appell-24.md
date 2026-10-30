# Connected source tensors for actual Gaussian polynomial readouts

Twenty-fifth exploration batch for phase-2-session-1. Date: 2026-10-29 (UTC). Starting remote main: `0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12`; preceding own batch: `0b0279a3e709174b94e363dde490f7096df736fb`. The repository guide and unit ENTRY.md were read in full. These are author exploration derivations, without an independent audit or a claim of literature priority.

## Outcome

For every finite polynomial degree, an actual Gaussian readout is bounded by its connected source tensors, with all vacuum partition subtractions retained. In particular, the entire output-polynomial space of degree at most four has
\[
V_m^{(\le4)}(t)\le 2t^2A_X+\frac{t^4}{24}\|\mathcal C_4\|_{\rm F}^2,
\qquad t\ge0.
\]
The proof handles quadratic--quartic mixing under the actual output law. It does not replace that law by an independent Gaussian integration measure.

The full connected fourth tensor is not bounded here by a uniform multiple of the original signal. Moreover, the crude infinite cumulant sum obtained from the finite-degree inequality diverges at every positive time already for an interacting two-spin Ising source. Thus this result isolates a connected finite-degree target and a necessary resummation problem; it does not pay the complete general posterior response. The separate [one-port decoration theorem](overlap-decoration-24.md) does pay a complete response in its stated structural class.

For the Ising application, keep a finite original free zero-field ferromagnet, an arbitrary nonnegative source \(X=\sum_xw_x\sigma_x\), and its original variance \(C_X=EX^2>0\). Observe any finite coordinate set \(I\) at one original allocation \(D_uKD_u\preceq I\), where \(K_{ij}=G_{ij}^2\). Put
\[
v=D_uq_I,\qquad m=E[X^2/C_X\mid q],\qquad
h_i^X=(EX\sigma_i)^2/C_X,\qquad A_X=\sum_{i\in I}u_i^2(h_i^X)^2.
\]
Here \(q\) in the definition of \(m\) is the complete original overlap. All tensor coefficients may equivalently be computed directly using \(X^2/C_X-1\), by the tower property. No restriction of the original source to \(I\) is made.

## 1. A finite-degree Gaussian polynomial bound with all vacuum subtractions


This section is a separate general output-space result. Let \(v\) be any bounded random vector, \(N\sim N(0,I)\) independent, and \(Y=N+\sqrt t\,v\). Let \(f\in L^2\) be a latent observable with \(Ef=0\), independent of the added noise conditionally on the latent variables. Write \(\mathcal P_{\le d}(Y)\) for the space of centered polynomials of total degree at most \(d\), with its actual output inner product.

Define the symmetric input Appell tensors \(A_n(v)\) formally near the origin by
\[
\frac{e^{z\cdot v}}{Ee^{z\cdot v}}
=\sum_{n\ge0}\frac1{n!}\langle A_n(v),z^{\otimes n}\rangle.
\]
Thus \(A_0=1\) and \(EA_n(v)=0\) for \(n\ge1\). Define the actual output Appell tensors \(P_n(Y)\) in the same way, with \(Y\) replacing \(v\). Each has its monic degree-\(n\) term, so their contractions span all polynomials. Finally put
\[
\mathcal C_n=E[fA_n(v)]
=\operatorname{cum}(f,\underbrace{v,\ldots,v}_{n\text{ slots}}).
\tag{AP1}
\]
The last equality follows by differentiating the formal source-generating function
\(\log(Ee^{z\cdot v}+\lambda E[fe^{z\cdot v}])\) once in \(\lambda\) at zero, then in the observation variables. This requires only \(f\in L^2\), not an exponential moment of \(f\). It includes every partition subtraction required to separate the source from a vacuum component.

### Finite-degree theorem

For every finite \(d\) and every \(t\ge0\),
\[
\boxed{\quad
\|\operatorname{Proj}_{\mathcal P_{\le d}(Y)}f\|_2^2
\le\sum_{n=1}^d\frac{t^n}{n!}\|\mathcal C_n\|_{\rm F}^2.
\quad}
\tag{AP2}
\]

Let \(H_r(N)\) be the standard multivariate Gaussian Hermite tensor. The exact generating-function identity gives
\[
P_n(Y)=\sum_{k=0}^n\binom nk t^{k/2}
\operatorname{Sym}\bigl(H_{n-k}(N)\otimes A_k(v)\bigr).
\tag{AP3}
\]
Take a finite polynomial \(P=\sum_{n=1}^d\langle a_n,P_n(Y)\rangle\), with symmetric coefficient tensors. After collecting its Gaussian noise chaos of degree \(r\), its coefficient is a random tensor \(B_r(v)\) with \(EB_r(v)=a_r\) for \(r\ge1\). Indeed every contribution from an output degree greater than \(r\) contains a positive-degree input Appell tensor of mean zero. Gaussian chaos orthogonality, followed by Jensen, proves
\[
\operatorname{Var}P
=\sum_{r=0}^d r!E\|B_r(v)\|_{\rm F}^2
\ge\sum_{r=1}^d r!\|a_r\|_{\rm F}^2.
\tag{AP4}
\]
Here the scalar degree-zero term has mean zero and contributes a nonnegative variance. Meanwhile, conditioning on the latent variables removes every positive Gaussian noise chaos, so
\[
\operatorname{Cov}(f,P)=
\sum_{n=1}^d t^{n/2}\langle a_n,\mathcal C_n\rangle.
\]
Weighted Cauchy--Schwarz and the Hilbert-space variational formula for projection yield AP2. This proof uses the actual independent noise within the actual experiment; it does not replace the output law by a Gaussian measure.

If \(v\) is centrally symmetric and \(f\) is even, all odd \(\mathcal C_n\) vanish. For \(v=D_uq_I\) and the original source \(f=X^2/C_X-1\), the first two even tensors are
\[
\mathcal C_{2,ij}=\operatorname{Cov}(f,v_iv_j),
\]
\[
\mathcal C_{4,ijkl}=
E[fv_iv_jv_kv_l]
-\sum_{\{a,b\}\subset\{i,j,k,l\}}
K'_{ab}\,E[fv_cv_d],
\qquad K'=D_uKD_u,
\tag{AP5}
\]
where the sum has six labeled terms and \(c,d\) are the complementary slots. Repeated physical indices are allowed. These are the same tensors if \(f\) is first replaced by its full-overlap conditional expectation.

The inherited GA18/QG17 source estimate is \(\|\mathcal C_2\|_{\rm F}^2\le4A_X\). Therefore AP2 gives the genuinely finite-time fourth-degree result
\[
\boxed{\quad
V_m^{(\le4)}(t)
\le2t^2A_X+\frac{t^4}{24}\|\mathcal C_4\|_{\rm F}^2,
\qquad t\ge0.
\quad}
\tag{AP6}
\]
This is the entire polynomial space of degree at most four, including its mixing between quadratic and quartic terms. In particular, it does not pretend that the two degree sectors are orthogonal under the actual output law. AP4 pays that mixing through their independent-noise components.

## 2. The remaining connected source tensor and the failure of the crude all-order sum

The fourth tensor has a useful exact original-model interpretation. Tilt each original one-replica law by \(\exp(\lambda X^2/2)\), keep \(u\) and \(C_X\) fixed at their original values, and form two independent tilted replicas. Since source weights are positive, nonnegative \(\lambda\) adds ferromagnetic pair couplings; only differentiation at zero is used. Replica independence and direct differentiation of the overlap four-cumulant give
\[
\boxed{\quad
\mathcal C_{4,ijkl}
=\frac1{C_X}\left.\frac{d}{d\lambda}
\kappa_4^{(\lambda)}(u_iq_i,u_jq_j,u_kq_k,u_lq_l)
\right|_{\lambda=0}.
\quad}
\tag{AP7}
\]
This identity asserts no sign or coupling monotonicity of the derivative.

A possible connected bound would dominate \(|\mathcal C_4|\) by a fixed sum of the open-path tensors
\[
P_{ijkl}=u_i u_j u_k u_l\sqrt{h_i^Xh_l^X}
G_{ij}G_{jk}G_{kl}
\]
and their index permutations. Each such tensor has the exact payment
\[
\|P\|_{\rm F}^2
=(D_uh^X)^{\mathsf T}(D_uKD_u)^3(D_uh^X)
\le A_X.
\tag{AP8}
\]
The path contraction is paid; a domination of the actual source tensor by those paths is not. A raw Wick bound before the six subtractions in AP5 retains a disconnected pair trace. It cannot replace the needed connected estimate. The companion [critical-mesh route](overlap-signal-24.md), MP12--MP20, develops the spatial form of AP8, without assuming this missing domination.

Even if AP2 is written at every finite degree, its crude infinite right-hand side is not a generally convergent response expansion. Here is an exact original-source obstruction.

Take two spins with one finite coupling \(J>0\), set \(\theta=\tanh J\), \(k=\theta^2\), and use \(X=\sigma_1+\sigma_2\). Its original variance is \(C_X=2(1+\theta)\). The full centered even predictor is
\[
f=E[X^2/C_X\mid q]-1
=\frac{\theta}{(1+\theta)(1+k)}(q_1q_2-k).
\]
Use the admissible equal allocation \(u=(1+k)^{-1/2}>0\). The overlap input moment-generating function is
\[
M_v(z)=\cosh(uz_1)\cosh(uz_2)
+k\sinh(uz_1)\sinh(uz_2).
\]
The exact connected source generating ratio is
\[
\frac{E[fe^{z\cdot v}]}{Ee^{z\cdot v}}
=\theta(1-\theta)
\frac{\tanh(uz_1)\tanh(uz_2)}
{1+k\tanh(uz_1)\tanh(uz_2)}.
\tag{AP9}
\]
Differentiating once in \(z_2\) at zero leaves
\(\theta(1-\theta)u\tanh(uz_1)\). Thus, for odd \(r\),
\[
\operatorname{cum}(f,\underbrace{v_1,\ldots,v_1}_{r},v_2)
=\theta(1-\theta)u^{r+1}\tanh^{(r)}(0).
\]
Let \(a_r\) be the degree-\(r\) Taylor coefficient of \(\tanh z\). Its nearest poles are at \(\pm i\pi/2\), so its Taylor radius is \(\pi/2\) and \(\limsup_{r\to\infty}|a_r|^{1/r}=2/\pi\), with only odd coefficients nonzero. The tensor norm includes all \(r+1\) positions of the single index 2. Its degree-\(r+1\) contribution to the proposed infinite AP2 bound is consequently at least
\[
\theta^2(1-\theta)^2(tu^2)^{r+1}r!\,a_r^2.
\]
Along an infinite subsequence this does not even tend to zero, for every fixed \(t>0\): an exponential lower bound on \(|a_r|\) from its finite Taylor radius is overwhelmed by \(r!\). Hence
\[
\boxed{\quad
\sum_{n\ge1}\frac{t^n}{n!}\|\mathcal C_n\|_{\rm F}^2
=\infty\qquad\text{for every }t>0
\quad}
\tag{AP10}
\]
in this genuine finite Ising example. This is an analytic normalization obstruction, not a numerical scan or a failure of the actual finite-time response.

Polynomials are dense in the actual finite Gaussian-mixture output space: a square-integrable function orthogonal to all polynomials has an entire exponential transform with all derivatives zero, hence has zero Fourier transform. Nevertheless, passing the bound AP2 to that dense union can give the infinite, useless upper bound AP10. Repeated-coordinate channel nonlinearities must be resummed or their full high-degree normalization retained before an all-degree completion is plausible. The complete one-port response in [overlap-decoration-24.md](overlap-decoration-24.md), OP20, does not use that divergent series.

## Provenance and remaining target

[overlap-quadratic-23.md](overlap-quadratic-23.md), QG13--QG19, and its frozen GA provenance supply the finite-time quadratic readout and the already paid source curvature. Their relevant proofs were read for this continuation. AP2--AP6 are the new finite-degree connected-polynomial extension; AP9--AP10 give its exact all-order limitation. No higher-Ursell coupling monotonicity is imported.

The source-response contributor developed the Appell noise-chaos proof, the fourth-tensor formulation, and the analytic obstruction. The root contributor independently identified the two-spin factorial obstruction and supplied its original-source normalization. The signal contributor supplied the general open-path contraction and its critical-mesh refinement in [overlap-signal-24.md](overlap-signal-24.md), MP12--MP20; a domination of the actual connected source tensor remains unpaid. These are joint exploration developments, with no numerical example scan or independent audit of unchanged results.

The separate [scalar-response work](retained-response-24.md) concerns a positive compressed direction and retains its own assumptions and scope. Directional estimates do not by themselves control the full tensor Frobenius norm in AP6. Nor can a bound on a small polynomial predictor replace an upper bound on the complete posterior predictor in the physical deficit interface.

The fixed critical cubic model, a scale-uniform compact-source signal and nonlinear response, fixed pure-power normalization, full real-spacing field convergence, Schwartz mixed moments, complete OS property, and Möbius/SCT covariance remain open.
