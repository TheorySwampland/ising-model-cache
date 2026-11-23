# A finite-range innovation correction for the averaged potential

Status: exact original-model identities and explicit finite-Ising sign obstructions. The Green-weighted difference of two nonlinear-square responses is an almost nonnegative quantity after a local thermal contact is removed. This is stronger than applying DSS to a nonlinear variable, which is not valid. It does not yet give the directional lower bound for the stopped even response.

Throughout, use the same far source \(M\), crossed gains \(F_x\), conditional means \(T_x\), coefficients \(\theta_x\), compensated odd fields \(B_x\), and walk \(P\) as in [the stopped response](stopped-scale-response.md). All sites whose innovations are used lie outside \(\operatorname{supp}M\).

## 1. What a positive ground-state starting law actually changes

Let \(\Omega\) be a finite connected near domain, \(P_\Omega\) its killed transition matrix, and \(G=(I-P_\Omega)^{-1}\). Write \(m_x=F_x\sum_{z\sim x}F_z\). If \(\phi>0\) satisfies \(P_\Omega\phi=(1-\lambda)\phi\) for the leading eigenvalue, then
\[
 \mu_x=\frac{m_x\phi_x}{\sum_zm_z\phi_z},\qquad
 \mu^{\mathsf T}G=\lambda^{-1}\mu^{\mathsf T}.
 \tag{A1}
\]
This follows directly from reversibility: the displayed \(\mu\) is a left eigenvector with the same eigenvalue. If the walk is also killed at \(y\), the rank-one Green formula gives
\[
 G^{(y)}(x,z)=G(x,z)-\frac{G(x,y)}{G(y,y)}G(y,z),
\]
and hence
\[
 \sum_x\mu_xG^{(y)}(x,z)
 =\lambda^{-1}\left[\mu_z-\frac{\mu_yG(y,z)}{G(y,y)}\right].
 \tag{A2}
\]
The bracket is nonnegative, but this does not determine the sign of its pairing with \(J_{zy}\). Even for a two-site killed domain, changing to its positive ground-state law only multiplies the sum \(J_{xy}+J_{yx}\) by a positive factor. Thus a failure of the symmetrized two-site sign survives this change of starting law. The formula is an occupation identity, not a coercive estimate. Any application of a ground-state source to the fixed macroscopic test must additionally retain the required source-density bound; no such extra hypothesis is hidden in (A1).

## 2. The innovation correction is supported on a site and its nearest neighbor

Define the genuine heat-bath innovation and its conditional variance by
\[
 \xi_x=\sigma_x-T_x,\qquad A_x=1-T_x^2,
 \qquad r_x=\sigma_x-\theta_x\sum_{z\sim x}\sigma_z=\xi_x+B_x.
 \tag{A3}
\]
Both \(\xi_x\) and \(B_x\) have zero response to \(M\). For any function \(f\), let
\(\partial_xf=(f|_{\sigma_x=1}-f|_{\sigma_x=-1})/2\). Conditioning at \(x\) gives the exact identity
\[
 E[\xi_x f\mid\sigma_{\{x\}^c}]=A_x\partial_xf.
 \tag{A4}
\]
In particular
\[
 Q(\xi_x,\sigma_y)=-t_x\,\mathbf1_{x=y},
 \qquad t_x=\operatorname{Cov}(A_x,M^2).
 \tag{A5}
\]
Indeed for \(x\ne y\), both \(\sigma_y\) and \(M\) omit \(x\), so the two requisite mixed moments vanish. For \(y=x\), the conditional expectation of \(\xi_x\sigma_x\) is \(A_x\). No nonlinear DSS inequality was used.

For neighboring sites, put
\[
 d_{y;x}=\partial_xT_y
 =\frac{\tanh[\beta(S_{y;x}+1)]-\tanh[\beta(S_{y;x}-1)]}{2},
 \qquad S_{y;x}=\sum_{z\sim y,\ z\ne x}\sigma_z,
\]
\[
 u_{xy}=\operatorname{Cov}(A_xd_{y;x},M^2).
 \tag{A6}
\]
Although the local observable in (A6) is not written symmetrically, the number is: conditioning \(\xi_x\xi_y\) in either order proves
\[
 u_{xy}=u_{yx},\qquad
 Q(\xi_x,\xi_y)=
 \begin{cases}
 -t_x,&x=y,\\
 u_{xy},&x\sim y,\\
 0,&|x-y|_1>1.
 \end{cases}
 \tag{A7}
\]
For example, \(\partial_x\xi_y=-d_{y;x}\) when \(x\sim y\), so \(\operatorname{Cov}(\xi_x\xi_y,M^2)=-u_{xy}\). If the sites are not neighbors, \(\xi_y\) omits \(x\) and (A4) makes this covariance zero. The same argument gives \(\operatorname{Cov}(\xi_xB_y,M^2)=0\) beyond nearest neighbors.

**Sparse correction lemma.** For all near sites,
\[
 \boxed{Q(r_x,r_y)=Q(B_x,B_y)+C_{xy},}
 \tag{A8}
\]
where
\[
 C_{xy}=
 \begin{cases}
 -t_x,&x=y,\\
 \theta_y t_x+\theta_x t_y-u_{xy},&x\sim y,\\
 0,&|x-y|_1>1.
 \end{cases}
 \tag{A9}
\]
To verify the neighboring entry directly, (A4) gives
\(\operatorname{Cov}(\xi_xB_y,M^2)=u_{xy}-\theta_y t_x\), and the reversed term equals \(u_{xy}-\theta_x t_y\). Add the innovation product, whose covariance is \(-u_{xy}\), and negate the sum. On the diagonal, \(E[r_x^2\mid\sigma_{\{x\}^c}]=A_x+B_x^2\) gives (A9). These calculations also verify every factor and the repeated-site term.

## 3. The exact double Green cancellation

Restrict the matrix indices in this section to a finite \(\Omega\). Let
\[
 L=I-P_\Omega,\qquad G=L^{-1},\qquad
 \mathsf T_{xx}=\frac{t_x}{2F_x^2},\qquad
 \mathsf E_{xy}=\frac{Q(\xi_x,\xi_y)}{2F_xF_y},\qquad
 \mathsf B_{xy}=\frac{Q(B_x,B_y)}{2F_xF_y}.
 \tag{A10}
\]
The normalized correction in (A9) is exactly
\[
 \boxed{\mathsf C=-L\mathsf T-\mathsf T L^{\mathsf T}-\mathsf E.}
 \tag{A11}
\]
On a neighboring pair, for example, the first two terms contribute
\(P(x,y)t_y/(2F_y^2)+P(y,x)t_x/(2F_x^2)\), which equals
\((\theta_x t_y+\theta_y t_x)/(2F_xF_y)\). On the diagonal they give \(-2\mathsf T_{xx}\), while \(\mathsf E_{xx}=-\mathsf T_{xx}\). Thus the contact also agrees. The same identity follows by writing (A5) in matrix form. The use of a killed matrix causes no missing boundary term here: innovations at sites in \(\Omega\) are orthogonal, in the stated mixed-moment sense, to every distinct boundary spin as well.

Let \(v_x\) be the original DSS vectors and let
\[
 h_x=E_x[v_{X_{\tau_{\Omega^c}}}],\qquad w_x=v_x-h_x.
\]
Then \(h\) is the harmonic extension of the exterior DSS vectors, and
\(Lw=b\), where \(b_x\) is the DSS vector of the **linear** source \(r_x/F_x\). This is valid because the full-neighbor definition of \(r_x\) retains precisely the exterior part removed by the harmonic extension. Therefore
\[
 [\langle w_x,w_y\rangle]_{x,y}
 =G(\mathsf B+\mathsf C)G^{\mathsf T}
 =G\mathsf B G^{\mathsf T}-\mathsf T G^{\mathsf T}
  -G\mathsf T-G\mathsf E G^{\mathsf T}.
 \tag{A12}
\]

For a positive probability array \(\mu\), put \(\nu=G^{\mathsf T}\mu\ge0\),
\[
 S_B=\sum_x\frac{\nu_x}{F_x}B_x,
 \qquad S_\xi=\sum_x\frac{\nu_x}{F_x}\xi_x.
\]
Taking the quadratic form of (A12) proves
\[
 \boxed{
 -\frac12\operatorname{Cov}(S_B^2-S_\xi^2,M^2)
 =\left\|\sum_x\mu_x(v_x-h_x)\right\|^2
   +2\sum_x\mu_x\nu_x\frac{t_x}{2F_x^2}.}
 \tag{A13}
\]
Every quantity in (A13) is from the original spin law and the same far source. The nonnegative term is a DSS norm of a linear source, not a purported DSS norm of either nonlinear variable.

The [local even-response bound](common-green-response.md), (C1)–(C4), proves \(|t_x|\le CF_x^2\) on the SQ window. Its refined recursive Gaussian inequality retains the exact disconnected term before subtracting it; a total pairing bound alone would not suffice. The contact Green-energy estimate (C16) there then pays
\(\sum_x\mu_x\nu_x=\mu^{\mathsf T}G\mu\le C/r\) for \(\|\mu\|_\infty\le Ar^{-3}\). The conductance proof is the same positive-kernel comparison as in [the contact lemma](contact-bound.md): \(G=L_c^{-1}\operatorname{diag}(m)\), with \(m\asymp h_R^2\), and the whole-lattice Fourier split bounds the resulting Green quadratic form by \(C/r\). Consequently (A13) gives the genuine averaged sign
\[
 -\tfrac12\operatorname{Cov}(S_B^2-S_\xi^2,M^2)\ge-C/r.
 \tag{A14}
\]
Thus (A14) is unconditional on the inherited SQ windows. Neither (A13) nor (A14) supplies a fixed positive lower bound or the direction of the inner product that occurs in the single-Green potential \(N\).

That directional distinction is exact in [common-green-response, (C7)–(C9), (C19)](common-green-response.md). Put \(v_\mu=\sum_x\mu_xv_x\), \(h_\mu=\sum_x\mu_xh_x\), and \(w_\mu=v_\mu-h_\mu\). Its identity is
\[
 N=\langle w_\mu,v_\mu\rangle-\mathcal R_\mu,
 \qquad
 \mathcal R_\mu=\sum_{x,y}\mu_x\mu_yH_y(x)
       [1-\langle h_y,v_y\rangle],
 \qquad 0\le\mathcal R_\mu\le\mathcal H(\mu)\le C/r.
 \tag{A14a}
\]
Consequently
\[
 N=\frac12\bigl(\|w_\mu\|^2+\|v_\mu\|^2-\|h_\mu\|^2\bigr)
   -\mathcal R_\mu.
 \tag{A14b}
\]
The squared displacement in (A13) is paid, but an input-versus-boundary norm comparison or another directional estimate is still required. DSS does not by itself compare those two positive-source norms.

## 4. The innovation form is indefinite in an actual six-neighbor Ising star

The indefinite term \(\mathsf E\) in (A13) cannot simply be dropped using DSS. This already fails at every positive coupling in the induced nearest-neighbor star consisting of a site \(x\) and its six lattice neighbors. Take \(M=\sigma_a+\sigma_b\) on two leaves and choose a third leaf \(\ell\).

Put \(t=\tanh\beta\). In the original zero-field free star law, the six bond signs \(\eta_i=\sigma_x\sigma_i\) are independent and identically distributed, each with mean \(t\). With \(S=\sum_{i=1}^6\eta_i\),
\[
 A_x=\operatorname{sech}^2(\beta S),\qquad
 M^2=2+2\eta_a\eta_b.
\]
Permutation symmetry and \(S^2=6+2\sum_{i<j}\eta_i\eta_j\) imply
\[
 t_x=\operatorname{Cov}(A_x,M^2)
 =\frac1{15}\operatorname{Cov}(\operatorname{sech}^2(\beta S),S^2)<0.
 \tag{A15}
\]
For the strict sign, \(\operatorname{sech}^2(\beta S)\) is strictly decreasing in \(S^2\), and \(S^2\) is nonconstant with positive probabilities at all its possible values when \(0<t<1\). The identity
\(2\operatorname{Cov}(f(Y),Y)=E[(f(Y)-f(Y'))(Y-Y')]\) with an independent copy \(Y'\) proves the strict negative sign.

For the leaf, \(T_\ell=t\sigma_x\), so \(A_\ell=1-t^2\) is constant. Write \(a=-t_x>0\). Equation (A7) then gives the exact principal matrix
\[
 \boxed{
 [Q(\xi_i,\xi_j)]_{i,j\in\{x,\ell\}}
 =a\begin{pmatrix}1&-t\\-t&0\end{pmatrix}.}
 \tag{A16}
\]
Its determinant is \(-t^2a^2<0\). On positive coefficients \((1,c)\), the form equals \(a(1-2tc)\), so it is negative for \(c>1/(2t)\). Thus even copositivity fails. This holds when the coupling parameter is set to the actual \(\beta_c(\mathbb Z^3)\); the finite star is not itself an infinite-volume critical system.

The sign obstruction can also occur for positive occupation weights. In the killed domain \(\Omega=\{x,\ell\}\),
\[
 F_x=2t,\quad F_\ell=2t^2,\quad
 p=P(x,\ell)=\frac{t^2}{1+5t^2},\quad P(\ell,x)=1.
\]
For the uniform starting law, \(\nu=G^{\mathsf T}(1/2,1/2)\) equals
\[
 \nu_x=\frac1{1-p},\qquad
 \nu_\ell=\frac{1+p}{2(1-p)}.
\]
After the physical \(F\) normalization, \(\mathsf E\) on these sites is
\(\alpha\left(\begin{smallmatrix}1&-1\\-1&0\end{smallmatrix}\right)\), where \(\alpha=a/(8t^2)>0\). Therefore
\[
 \nu^{\mathsf T}\mathsf E\nu=-\frac{\alpha p}{(1-p)^2}<0.
 \tag{A17}
\]
This is an original Ising example with an actual killed-walk occupation vector, not an arbitrary matrix counterexample. Its small geometry does not refute a fixed-ratio critical estimate; it rules out the proposed algebraic positivity shortcut.

## 5. The sparse correction itself is not a positive form

Nor can one replace the argument by a claim that \(C\) in (A9) is always nonnegative as a quadratic form on positive coefficients. Use the twelve-site induced graph in [the residual sign note](residual-sign.md), with \(M=\sigma_0+\sigma_1\), and set \(t=\tanh\beta=4/5\). For coefficients
\[
 (a_3,a_4,a_5,a_6,a_7,a_8)=(1,2,1,1,5,1)
\]
and zero elsewhere, exact original-spin summation gives
\[
 \boxed{
 a^{\mathsf T}Ca
 =-\frac{13718621407069095205466757693171493398832683264}
 {2444160473201260617461608788476081938931176973375}<0.}
 \tag{A18}
\]
This certificate can be reproduced without diagonalizing a numerical matrix. Weight each of the \(2^{12}\) spin configurations by
\(\prod_{ij\in E}(5+4\sigma_i\sigma_j)\), normalize the finite sum, and compute
\(\operatorname{Cov}[(\sum a_xB_x)^2-(\sum a_xr_x)^2,M^2]\). The exact coefficients \(\theta_x\) at the six listed sites are, respectively,
\[
 \frac{1137332}{3398785},\quad\frac{5572}{22181},\quad
 \frac{141244}{419595},\quad\frac{20}{41},\quad
 \frac{1410820}{7572693},\quad\frac{20}{41}.
\]
For a local neighbor sum \(s\), the conditional mean is the rational number
\(\operatorname{sgn}(s)(9^{|s|}-1)/(9^{|s|}+1)\). These data determine (A18) by finite rational arithmetic. This example concerns a different temperature from the infinite-volume critical target; it disproves an all-temperature consequence of DSS and reversibility, not the target critical lower bound.

## 6. What this attempt pays and what remains

The principal-eigenfunction change of starting law pays an exact occupation formula, but does not cure a symmetrized sign failure. The innovation decomposition pays every short-distance correction and shows that the dangerous square response is accompanied by a finite-range noise term. After double Green dressing the local diagonal remainder reduces to a single Green contact, rather than a free positive intersection contribution. Formula (A13) is the correct averaged identity to retain.

What remains is a positive **directional** response at fixed \(\rho\): the stopped potential pairs the boundary-removal displacement with the input DSS vector, while (A13) controls its squared norm. Neither the actual Ising innovations nor the sparse correction have the positivity that would bridge those quantities automatically. The failed positivity mechanisms above are explicit; no field exponent or Gaussian limit was used to reject them.

## 7. Fixing the local linear subtraction does not supply a pointwise sign

The same issue persists for the far-source-independent local field
\[
 D_x=T_x-\frac16\sum_{z\sim x}\sigma_z.
 \tag{A19}
\]
This field is useful because a smooth far magnetic profile makes its crossed gain a small discrete Laplacian of \(F\). Its local even response nevertheless need not have a favorable sign.

On the same twelve-site graph, take the complete six-neighbor root \(x=7\), \(y=6\), \(M=\sigma_3+\sigma_4\), and \(t=\tanh\beta=1/5\). Original-spin summation with weights \(\prod_{ij\in E}(5+\sigma_i\sigma_j)\) gives
\[
 \operatorname{Cov}(\sigma_7\sigma_6,M^2)
 =\frac{1149752448}{15100723225},\qquad
 \sum_{z\sim7}\operatorname{Cov}(\sigma_z\sigma_6,M^2)
 =\frac{34491999744}{75503616125}.
\]
Conditioning at the root therefore yields
\[
 \boxed{\operatorname{Cov}(D_7\sigma_6,M^2)
 =\frac{95616}{75503616125}>0.}
 \tag{A20}
\]
Thus generic Walsh-coefficient or Ursell signs cannot prove that this covariance is pointwise nonpositive either. The source in this finite certificate is not a macroscopic smooth profile; the certificate rejects a local-sign shortcut and leaves a critical Green-averaged estimate open.

The [exact verifier](../script/verify_innovation.py) checks the star determinant and its actual occupation vector, the sparse correction formula and rational negative value (A18), and the positive fixed-composite value (A20). It enumerates each needed finite graph/temperature law once and uses only Python's standard-library rational arithmetic. Running `uv run python script/verify_innovation.py` passed every assertion.
