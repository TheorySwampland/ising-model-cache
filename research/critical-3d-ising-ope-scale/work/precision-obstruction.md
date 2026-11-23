# A precision comparison fails before giving a native sign

This calculation tests a concrete attempt to prove the positive native finite-response lower bound (BT27) in [tilt-binder-transfer](tilt-binder-transfer.md). The attempt is to use the actual Ising covariance precision as a local attractive operator, and treat a distant ferromagnetic perturbation as adding positive precision conductances. Both the required locality and the required sign of the precision increment fail in actual homogeneous nearest-neighbor zero-field Ising laws. The calculation does not prove that the native averaged response is negative, and it does not disprove the M-matrix property of the precision itself.

## 1. The premise being tested

For the frozen original gain \(F=C_0w\), the native operator has the local form
\[
L_F(x,x)=\frac{\sum_{z\sim x}F_z}{F_x},\qquad
L_F(x,z)=-1\quad(z\sim x),
\]
and zero entries at other distinct sites. Its Dirichlet solution gives the original native difference source. A Gaussian regression argument could identify this local operator with a rescaled covariance precision only if that precision had the required local support. A further conductance comparison under the remote tilt would require nonpositive off-diagonal increments, corresponding to increasing attractive precision couplings.

These are specific, testable premises. An arbitrary positive-semidefinite precision increment does not have the second property. On a finite spin set containing the support of \(M=w^{\mathsf T}\sigma\), let \(C_s\) be its covariance under the even tilt \(e^{sM^2/2}\), and put \((Q_s)_{ij}=-\kappa_{4,s}(\sigma_i,\sigma_j,M,M)\). The existing DSS calculation gives \(C_s'=C_sww^{\mathsf T}C_s-Q_s/2\), with \(Q_s\succeq0\). Differentiating the matrix inverse therefore gives, for \(\mathcal K_s=C_s^{-1}\),
\[
\mathcal K_s'=-ww^{\mathsf T}
+\frac12\mathcal K_sQ_s\mathcal K_s.
\tag{P1}
\]
On indices outside \(\operatorname{supp}M\), the derivative principal block is positive semidefinite. That previously known quadratic-form fact is not counted as a new estimate here. The question is whether the actual model supplies the stronger local conductance sign that would permit the proposed Dirichlet comparison.

## 2. Locality already fails on a homogeneous square

Take the induced \(3\times3\) nearest-neighbor graph
\[
\{(i,j,0):0\le i,j\le2\},
\]
with free boundary, zero field, and one common coupling \(\tanh\beta=1/5\). Label \((i,j,0)\) by \(3i+j\). Let \(C\) be the full nine-spin covariance matrix. Exact spin summation and inversion give
\[
\boxed{(C^{-1})_{1,7}=-\frac{614425}{1626784503552}\ne0.}
\tag{P2}
\]
Sites \(1=(0,1,0)\) and \(7=(2,1,0)\) are not neighbors. Thus the full Ising precision is not supported on the original nearest-neighbor edges. Multiplying by positive diagonal matrices cannot remove this nonzero entry.

This is not a statement that the Ising conditional distribution is nonlocal. Its one-site conditional expectation still depends only on its actual neighbors. The failed identification is between that nonlinear conditional expectation and full linear regression, whose coefficients are determined by the precision.

## 3. A remote edge increase is not an increase of all precision conductances

In the same graph keep \(M=\sigma_1+\sigma_4\) and tilt by \(e^{sM^2/2}\). Since
\[
M^2/2=1+\sigma_1\sigma_4,
\]
this only strengthens the existing nearest-neighbor edge \(\{1,4\}\) by the dimensionless coupling \(s\). The local conditional laws at sites 3 and 5 are unchanged. Nevertheless
\[
\boxed{
\left.\frac{d}{ds}(C_s^{-1})_{3,5}\right|_{s=0}
=\frac{1023569866825}{6796586900571496704}>0.
}
\tag{P3}
\]
There is also a finite-step certificate. At the actual raw parameter defined by \(\tanh s=1/10\),
\[
\boxed{
(C_s^{-1}-C_0^{-1})_{3,5}
=\frac{55485864123925}{3039964419250557407232}>0.
}
\tag{P4}
\]
Both full precision matrices in this example have nonpositive off-diagonal entries. Their difference does not. In the convention where an attractive effective coupling is \(-\mathcal K_{ij}\), this particular coupling decreases when the specified ferromagnetic edge is strengthened.

To separate the measured sites from the perturbed sites by their entire local stars, take instead the actual three-dimensional induced block
\[
\{(i,j,k):0\le i,j\le2,\ 0\le k\le1\},
\]
again homogeneous, free, at \(\tanh\beta=1/5\). Label \((i,j,k)\) by \(6i+2j+k\). Use the far edge
\[
a=8=(1,1,0),\qquad b=9=(1,1,1),\qquad M=\sigma_a+\sigma_b,
\]
and near sites
\[
x=1=(0,0,1),\qquad y=17=(2,2,1).
\]
Every near-to-far distance is at least two. Exact arithmetic gives the strict rational interval
\[
\boxed{
\frac1{10^9}
<\left.\frac{d}{ds}(C_s^{-1})_{x,y}\right|_{s=0}
<\frac{11}{10^{10}}.
}
\tag{P5}
\]
The two diagonal derivatives are equal and strictly larger than this positive off-diagonal derivative. Thus this actual near \(2\times2\) precision derivative is positive definite, consistently with (P1), but is not an M-matrix. Neither affected near local conditional law sees the perturbed edge.

## 4. Exact verification of the sign

No floating-point approximation is used in (P2)–(P5). For any of the graphs let
\[
Z_A=\sum_{\sigma\in\{-1,1\}^{V}}
\sigma_A\prod_{\{i,j\}\in E}(5+\sigma_i\sigma_j).
\]
The omitted common edge factor cancels, so
\(C_{ij}=Z_{\{i,j\}}/Z_\varnothing\), with symmetric difference for repeated labels. For the tilted pair \(a,b\), set
\[
D_{ij}=\frac{Z_{\{i,j,a,b\}}}{Z_\varnothing}
-C_{ij}C_{ab}.
\]
Direct differentiation of the Ising measure gives \(C'_0=D\). If the exact rational vectors \(p_x,p_y\) solve
\(Cp_x=e_x\) and \(Cp_y=e_y\), then
\[
\left.\frac{d}{ds}(C_s^{-1})_{x,y}\right|_0
=-p_x^{\mathsf T}Dp_y.
\tag{P6}
\]
For a finite tilt, with \(z=\tanh s\), the exact matrix to invert is
\[
(C_s)_{ij}=
\frac{C_{ij}+z Z_{\{i,j,a,b\}}/Z_\varnothing}
{1+zC_{ab}}.
\tag{P7}
\]
The accompanying [verify_precision.py](../script/verify_precision.py) computes the integer sums by a Walsh transform, solves the covariance column equations over `Fraction`, verifies every one of those equations exactly, and then checks the displayed fractions and strict bounds. It sums 512 states for the square and 262144 states for the three-dimensional block. Run `uv run python script/verify_precision.py`.

## 5. Consequence for the attempted critical estimate

This attempted mechanism does not close (BT27). The local native Dirichlet operator is not the actual full precision, and the positive near precision derivative cannot be interpreted as adding nonnegative conductances: (P5) has the opposite off-diagonal sign. A Schur-complement variance comparison that uses only the positive quadratic form in (P1) still does not control the frozen mixed response.

These are finite-model counterexamples to the stated enabling premises, not critical bulk counterexamples. The temperature is specified exactly, without replacing the desired critical state by it. No inference about a positive macroscopic normalized weight is drawn from these small graphs. The critical positive lower bound for the original native response, with fixed \(\rho,\lambda\) and the same remote readout, remains unproved. Additional control particular to that geometry would be needed to use precision methods; the two failed premises above cannot supply it.
