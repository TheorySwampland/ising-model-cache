# Exact quadratic transport of the hardening score

**Eighth-batch continuation.** [bulk-response-quotient.md](bulk-response-quotient.md), BR21–BR32 and BR46, pays the complete conditional amplitude counterterm at the two prescribed endpoints, including the scalar variance correction. The exact remaining response is in the actual sign law with its conditional-mean observable and complete action score. Its drift includes the conditional interaction term omitted by using only the prior quantile velocity; BR39 gives its full next coefficient. No \(\int|\beta'|\) estimate is assumed, and the genuine sign-law bulk covariance remains open.

**Seventh-batch continuation.** [quadratic-response-geometry.md](quadratic-response-geometry.md) rewrites the quadratic mass/dilation combination as exact one-site quantile transport plus a physical interaction score. Conditional centering pays the apparent singular radial velocity in normalized source transport by \(C/\chi_{\rm eff}\). QG65–QG74 select finite calibration curves on every observation scale for which this integrated contact cost and the smooth source-gradient cost vanish, while keeping prescribed endpoint accuracies. An observed-source Fisher matrix separates the best shape tangent from the actual calibration tangent. The interaction-score response and nonlinear mean-velocity projection remain. [susceptibility-adaptive-window.md](susceptibility-adaptive-window.md), SW38, also shortens the paid initial interval to any \(g_R\gg\chi_I(R)\).

Date: 2026-10-29 (UTC), sixth exploration batch. Status: new author derivations, not independently reviewed or formally certified. This note continues the finite calibrated-flow reduction of [critical-hardening-flow.md](critical-hardening-flow.md). It does not differentiate the infinite-volume critical curve.

There are two concrete improvements to that reduction. First, the quartic hardening insertion can be replaced **exactly** by a quadratic mass/energy insertion in every variance-normalized homogeneous moment, and more generally in normalized smooth source functionals. Second, the initial interval next to the hard-spin endpoint can be paid by the existing finite-volume comparison. The remaining response integral need only start at an explicit positive softness, so absolute integrability of a singular score at zero is no longer a hypothesis.

The note also proves a source-energy bound for quadratic insertions and an \(O(R^{-1})\) response bound for fixed-support perturbations at the actual critical states. Those local estimates do not control the homogeneous bulk score.

## 1. Finite-volume model and the dilation Ward identity

Let \(G=(V,E_G)\) be a finite free subgraph of \(\mathbb Z^3\), or a finite cubic torus. Every edge is counted once. Write
\[
 \tau=g^{-1}>0,\qquad
 E(\phi)=\sum_{\{x,y\}\in E_G}\phi_x\phi_y,\qquad
 M(\phi)=\sum_{x\in V}\phi_x^2,\qquad
 Q(\phi)=\sum_{x\in V}(\phi_x^2-1)^2.
 \tag{ST1}
\]
The zero-field law has density proportional to
\(\exp[-H]\), with \(H=\tau^{-1}Q-\beta E\). Its physical score is
\[
 r_x=\partial_{\phi_x}H
      =4\tau^{-1}(\phi_x^3-\phi_x)
                         -\beta\sum_{y\sim_Gx}\phi_y.
 \tag{ST2}
\]
Define
\[
 T_x=\phi_xr_x-1,\qquad
 T_\lambda=\sum_x\lambda_xT_x,\qquad
 D_\lambda=\sum_x\lambda_x\phi_x\partial_{\phi_x}.
 \tag{ST3}
\]
Finite-dimensional integration by parts gives
\[
 \boxed{\mathbb E[T_\lambda F]=\mathbb E[D_\lambda F],
        \qquad \mathbb ET_\lambda=0.}
 \tag{ST4}
\]
Quartic tails remove the boundary term for every polynomial used below, as well as for smooth bounded source functions with polynomially bounded derivatives. To see ST4 directly, integrate
\(\partial_{\phi_x}(\phi_xF e^{-H})\).

Put \(R=\sum_x\phi_xr_x=T_{\mathbf1}+|V|\) and
\(D=D_{\mathbf1}\). Then
\[
 \operatorname{Cov}(F,R)=\mathbb E[DF].
 \tag{ST5}
\]
If \(F\) is homogeneous of degree \(p\), the right side is \(p\mathbb EF\).

The algebraic identity behind the transport is
\[
 R=4\tau^{-1}\left(\sum_x\phi_x^4-M\right)-2\beta E,
\]
\[
 \boxed{\tau^{-2}Q
   =\frac{R}{4\tau}+\frac{\beta}{2\tau}E
                        -\tau^{-2}M+\tau^{-2}|V|.}
 \tag{ST6}
\]
All terms, including the volume constant, are explicit. The constant disappears in a covariance.

## 2. Exact cancellation after variance normalization

Let \(\beta(\tau)\) be any \(C^1\) finite-volume path. No criticality is assumed along it. The original hardening score from HF41 is
\[
 U_\tau=\tau^{-2}Q+\beta'(\tau)E.
 \tag{ST7}
\]
Define its quadratic representative
\[
 \boxed{
 K_\tau=\kappa_\tau E-\tau^{-2}M,\qquad
 \kappa_\tau=\beta'(\tau)+\frac{\beta(\tau)}{2\tau}.}
 \tag{ST8}
\]
For a fixed polynomial \(F\), ST5–ST6 imply
\[
 \frac d{d\tau}\mathbb EF
 =\frac1{4\tau}\mathbb E[DF]
                             +\operatorname{Cov}(F,K_\tau).
 \tag{ST9}
\]

Fix a nonzero reference linear source
\(X_w=\sum_xw_x\phi_x\), with \(V=\mathbb EX_w^2>0\). At zero field this is its variance. For a homogeneous polynomial \(F\) of degree \(p\), set
\[
 \mathcal C_{F,w}(A)=
   \operatorname{Cov}(F,A)
     -\frac p2\,\frac{\mathbb EF}{V}
                            \operatorname{Cov}(X_w^2,A).
 \tag{ST10}
\]
The subtraction is defined at the current model parameters. In particular
\[
 \mathcal C_{F,w}(R)=
 p\mathbb EF-\frac p2\frac{\mathbb EF}{V}\,2V=0.
 \tag{ST11}
\]

**Theorem ST-Q — exact quadratic normalized response.**
\[
 \boxed{
 \frac d{d\tau}\frac{\mathbb EF}{V^{p/2}}
 =V^{-p/2}\mathcal C_{F,w}(K_\tau)
 =\tau^{-2}V^{-p/2}
             \mathcal C_{F,w}(b_\tau E-M),}
 \tag{ST12}
\]
where
\[
 b_\tau=\tau^2\beta'(\tau)+\frac{\tau\beta(\tau)}2.
 \tag{ST13}
\]
Thus HF45–HF46 may use the quadratic insertion ST8 at every finite \(\tau\). This is an exact identity, with no local-action truncation, contact remainder, or volume error.

It holds in particular for every mixed product
\(F=\prod_{j=1}^pX_{v_j}\), using one common reference variance. Signed and complex source coefficients do not alter the algebra. Odd-degree expectations vanish in the zero-field state.

### 2.1 Smooth cylinders and generating functions

Let \(Y_j=X_{v_j}/\sqrt V\), where the source profiles are fixed along the path. For a smooth function \(f\) with the stated integrability, let
\(\mathcal D f(y)=\sum_jy_j\partial_jf(y)\). Since
\[
 \frac{V'}{2V}=\frac1{4\tau}
                   +\frac{\operatorname{Cov}(X_w^2,K_\tau)}{2V},
\]
the same cancellation gives
\[
 \boxed{
 \frac d{d\tau}\mathbb Ef(Y)
 =\operatorname{Cov}(f(Y),K_\tau)
   -\frac{\operatorname{Cov}(X_w^2,K_\tau)}{2V}
                                      \mathbb E[\mathcal Df(Y)].}
 \tag{ST14}
\]
The formula includes bounded smooth cylinder functions and characteristic functions. For the normalized source pressure
\(W_\tau(h)=\log\mathbb E\exp(\sum_jh_jY_j)\), it becomes
\[
 \partial_\tau W_\tau(h)
 =\mathbb E_hK_\tau-\mathbb EK_\tau
   -\frac{\operatorname{Cov}(X_w^2,K_\tau)}{2V}
                                      \sum_jh_j\mathbb E_hY_j.
 \tag{ST15}
\]
Here \(\mathbb E_h\) is the finite tilted expectation. At real \(h\) all quantities are ordinary expectations; the identity extends analytically wherever the displayed denominator is nonzero. No coefficientwise moment assertion is inferred solely from an inequality of generating functions.

### 2.2 Sign observables

For every bounded function \(F(s)\) of the signs, ST4 holds with
\(D_\lambda F=0\). One proof is to integrate separately in each orthant: the flux factor \(\phi_x\) vanishes at the face \(\phi_x=0\). Equivalently,
\(\mathbb E[T_x\mid s]=0\) at every sign record. Consequently
\[
 \frac d{d\tau}\mathbb E F(s)
       =\operatorname{Cov}(F(s),K_\tau).
 \tag{ST16}
\]
Thus the same quadratic transport also represents the exact sign-law response, without any physical-source normalization. Conditioning ST16 on the signs gives its complete effective-action score; it does not turn the remaining mass/energy covariance into a nearest-neighbor Ising covariance.

## 3. Calibrated coefficients and kinetic versus mass operators

Use one of the finite calibration curves of HF24–HF30, with calibration source \(w_c\), reference variance \(V_{0,c}\), \(q_c=\|w_c\|_2^2/8\), and \(z_0=z_{\beta_I}\). In this subsection all covariances are in the **calibration graph**, which need not be the later observation graph. The target is
\[
 V_c(\tau)=e^{2z_0\tau}(V_{0,c}+\tau q_c),\qquad
 \lambda_c(\tau)=\partial_\tau\log V_c
              =2z_0+\frac{q_c}{V_{0,c}+\tau q_c}.
 \tag{ST17}
\]
Write
\[
 A_c=\operatorname{Cov}(X_{w_c}^2,E)>0,\qquad
 B_c=\operatorname{Cov}(X_{w_c}^2,M).
 \tag{ST18}
\]
The positivity of \(A_c\) is the finite GKS/nondegeneracy statement already proved in HF28. Apply ST9 to \(X_{w_c}^2\):
\[
 \lambda_cV_c=\frac{V_c}{2\tau}
                   +\kappa_\tau A_c-\tau^{-2}B_c.
\]
Hence the calibrated coefficient has the exact quadratic formula
\[
 \boxed{
 b_\tau=
 \frac{B_c+(\tau^2\lambda_c-\tau/2)V_c}{A_c},
 \qquad
 \beta'(\tau)=\frac{b_\tau}{\tau^2}-\frac{\beta(\tau)}{2\tau}.}
 \tag{ST19}
\]
This replaces the quartic covariance in HF42 by two quadratic covariances and an explicit dilation/variance term.

Let \(\zeta_c=B_c/A_c\), \(\rho_c=V_c/A_c\), and
\(P_c=M-\zeta_cE\). Then
\[
 \operatorname{Cov}(X_{w_c}^2,P_c)=0,
\]
\[
 K_\tau=-\tau^{-2}P_c+
                  \left(\lambda_c-\frac1{2\tau}\right)\rho_cE.
 \tag{ST20}
\]
The last energy term is necessary. Replacing the score just by
\(-\tau^{-2}P_c\) would calibrate a different variance evolution. For example, an uncorrected constant-variance target has \(\lambda_c=0\), leaving
\(-\rho_cE/(2\tau)\). A pure projected mass insertion would require the raw calibration variance to scale as \(\sqrt\tau\), which is not the hard-spin matching target.

All these expressions concern actual finite calibration curves. Their denominators and coefficients are finite integrals; no differentiability of \(\beta_c(g)\) is invoked. At each fixed calibration graph, HF30 supplies the finite hard-endpoint derivative, so
\[
 b_\tau/\tau\longrightarrow\beta_I/2
                 \quad(\tau\downarrow0).
 \tag{ST21}
\]
The separate terms in ST8 nevertheless remain singular. The cancellation occurs in the normalized response, not as a pointwise smallness of the quadratic polynomial.

### 3.1 Exact kinetic decomposition with the free boundary retained

Let \(D=6\), \(A_G\) be the adjacency matrix and
\(\mathcal L_G=D I-A_G\), as in HF1. Define the Dirichlet quadratic kinetic observable
\[
 \mathcal K_G=\phi^T\mathcal L_G\phi
  =\sum_{\{x,y\}\in E_G}(\phi_x-\phi_y)^2
                       +\sum_x(D-d_x)\phi_x^2.
 \tag{ST22}
\]
The final sum is the exact missing-neighbor boundary term. Since
\(E=(DM-\mathcal K_G)/2\),
\[
 \boxed{
 K_\tau=\tau^{-2}
       \left[\left(\frac{Db_\tau}{2}-1\right)M
                         -\frac{b_\tau}{2}\mathcal K_G\right].}
 \tag{ST23}
\]
This identifies the mass and kinetic components without treating the Dirichlet boundary as a periodic one. Neither coefficient is automatically an irrelevant direction. In particular the sign of the off-diagonal coefficients of \(\mathcal K_G\) prevents using a positive-coefficient GKS estimate while retaining their cancellation.

The same algebra can be understood by the exact change of variables
\(\phi=\tau^{1/4}\psi\). Up to a constant,
\[
 H=\sum_x\psi_x^4-\frac2{\sqrt\tau}\sum_x\psi_x^2
                              -\beta\sqrt\tau\,E(\psi).
 \tag{ST24}
\]
Variance-normalized homogeneous observables are unchanged by the scalar transformation. Their remaining parameter response is therefore a response of the quadratic mass and pair parameters in ST24. This is a coordinate identity, not a weak-coupling infrared construction.

## 4. Local transport, boundary fields, and the even contact score

### 4.1 A localized hardening direction

For arbitrary real weights \(\lambda_x\), put
\[
 Q_\lambda=\sum_x\lambda_x(\phi_x^2-1)^2,\qquad
 M_\lambda=\sum_x\lambda_x\phi_x^2,\qquad
 E_\lambda=\sum_{\{x,y\}\in E_G}
                         (\lambda_x+\lambda_y)\phi_x\phi_y.
 \tag{ST25}
\]
The weighted version of ST6 is
\[
 \tau^{-2}Q_\lambda
 =\frac{T_\lambda}{4\tau}
       +\frac{\beta}{4\tau}E_\lambda-\tau^{-2}M_\lambda
       +\left(\tau^{-2}+\frac1{4\tau}\right)\sum_x\lambda_x.
 \tag{ST26}
\]
Consider a first variation of site softness
\(\tau_x(\varepsilon)=\tau+\varepsilon\lambda_x\) at the homogeneous model, with \(\beta\) fixed. For homogeneous \(F\) of degree \(p\), its normalized derivative is
\[
 \begin{split}
 \partial_\varepsilon\left.\frac{\mathbb E_\varepsilon F}
                         {V_\varepsilon^{p/2}}\right|_{\varepsilon=0}
 =V^{-p/2}\bigg\{&
 \frac1{4\tau}\left[
       \mathbb E D_\lambda F
       -\frac p2\frac{\mathbb EF}{V}
                           \mathbb E D_\lambda X_w^2\right]\\
 &+\mathcal C_{F,w}
      \left(\frac{\beta}{4\tau}E_\lambda-\tau^{-2}M_\lambda\right)
                                                   \bigg\}.
 \end{split}
 \tag{ST27}
\]
For a product of linear sources,
\(D_\lambda F=\sum_jX_{\lambda v_j}\prod_{i\ne j}X_{v_i}\).
If \(\lambda\) is a common constant on the union of the observed source supports and the reference source support, the square bracket vanishes exactly. The weights can vary elsewhere.

For an indicator \(\lambda=\mathbf1_A\), edges inside \(A\) have weight two in \(E_\lambda\), and edges crossing its boundary have weight one. This is the interface contribution for a hardening perturbation confined to \(A\); it cannot be omitted.

There is also a useful weighted kinetic identity. Let
\(L_G=\operatorname{diag}(d_x)-A_G\) be the graph Laplacian and
\(b_x=D-d_x\). Then
\[
 \begin{split}
 DM_\lambda-E_\lambda
 ={}&\frac12\sum_{\{x,y\}\in E_G}
                   (\lambda_x+\lambda_y)(\phi_x-\phi_y)^2\\
 &+\sum_x\left[b_x\lambda_x
                  +\frac12(L_G\lambda)_x\right]\phi_x^2.
 \end{split}
 \tag{ST28}
\]
The cutoff-Laplacian mass term is supported at the transition of \(\lambda\); it is signed in general. This formula keeps both the observation-domain boundary and the perturbation-support boundary explicit.

### 4.2 Fixed external boundary amplitudes

The principal results use free or periodic boundary and zero field. If a finite Hamiltonian also contains a linear term
\(-\sum_xh_x(\tau)\phi_x\), the quadratic representative in ST8 is replaced by
\[
 K_\tau^{\,h}
 =\left(\beta'+\frac{\beta}{2\tau}\right)E-\tau^{-2}M
                 +\sum_x\left(h_x'+\frac{h_x}{4\tau}\right)\phi_x.
 \tag{ST29}
\]
This follows by retaining \(-h_x\) in \(r_x\). For fixed exterior amplitudes with \(h_x=\beta\,b_x^{\rm ext}\), the coefficient of the boundary insertion is
\(\beta'+\beta/(4\tau)\), not the interior-edge coefficient. The algebraic cancellation still holds for normalization by the raw second moment. The zero-field applications above use variance because their mean is zero; no centered-field comparison under arbitrary exterior data is inferred here.

### 4.3 The even dilation score has only contacts

The new score \(T_x\) is even under global sign flip. Applying ST4 to \(T_y\) gives
\[
 \boxed{
 \operatorname{Cov}(T_x,T_y)=
 \begin{cases}
  1+4g\,\mathbb E[\phi_x^2(3\phi_x^2-1)],&x=y,\\
  -\beta\,\mathbb E[\phi_x\phi_y],&x\sim_Gy,\\
  0,&x\ne y,\ x\not\sim_Gy.
 \end{cases}}
 \tag{ST30}
\]
For the diagonal, use
\(\phi_x\partial_x(\phi_xr_x-1)=\phi_xr_x+\phi_x^2\partial_xr_x\) and
\(\mathbb E\phi_xr_x=1\). For distinct sites, the only derivative is
\(\partial_xr_y=-\beta\mathbf1_{x\sim_Gy}\).

The uniform single-site moment bounds already proved in the unit imply, for bounded \(\beta\), \(g\ge1\), and every fixed \(p\ge1\),
\[
 \boxed{\|T_a\|_p\le C_p\sqrt g\,\|a\|_2.}
 \tag{ST31}
\]
For \(p=2\), this follows directly from the absolute row bound in ST30. Here is an all-order argument. With \(D_a=\sum_xa_x\phi_x\partial_x\),
\[
 D_aT_a=
 \sum_xa_x^2\phi_xr_x+
 \sum_{x,y}a_xa_y\phi_x\phi_y\,\partial_xr_y.
\]
Its \(L^m\) norm is at most \(C_mg\|a\|_2^2\): the diagonal terms use the uniform polynomial moments, and the edge terms use bounded degree and
\(2|a_xa_y|\le a_x^2+a_y^2\). Apply ST4 to \(T_a^{2m-1}\), then Hölder, to obtain
\(\|T_a\|_{2m}^2\le(2m-1)\|D_aT_a\|_m\). This proves ST31.

For fixed \(g\), a target-scaled source
\(a_x=c\,a^{3-\Delta}f(ax)\) therefore satisfies
\[
 \|T_a\|_p\le C_{p,f,c}\sqrt g\,a^{3/2-\Delta}\longrightarrow0
                  \quad(\Delta<3/2).
 \tag{ST32}
\]
This is an even contact observable, distinct from the odd cubic score in the earlier equation-of-motion note. The norm bound is not uniform along arbitrarily fast \(g(a)\). The cancellation in ST12 is algebraic and remains exact along those paths; it does not rely on treating the global dilation score as small in norm.

## 5. Source-energy bounds and the part controlled by locality

Consider a finite zero-field ferromagnetic quartic model, with its covariance \(G\), a nonnegative source \(w\), \(V=w^TGw>0\), and
\(u=Gw\). For a quadratic insertion
\[
 A(\phi)=\sum_x a_x\phi_x^2
             +\sum_{\{x,y\}\in E_G}c_{xy}\phi_x\phi_y,
\]
define its positive source energy
\[
 \mathcal E_A(w)=\sum_x|a_x|u_x^2
               +\sum_{\{x,y\}\in E_G}|c_{xy}|u_xu_y.
 \tag{ST33}
\]

**Theorem ST-E — quadratic insertion bound.** If
\(F=\prod_{j=1}^pX_{v_j}\), \(p\) is even and \(|v_j(x)|\le w_x\), then
\[
 \boxed{
 V^{-p/2}|\mathcal C_{F,w}(A)|
                  \le C_p\,\frac{\mathcal E_A(w)}V.}
 \tag{ST34}
\]
The constant is independent of the graph and the source support. Signed or complex profiles are allowed through the envelope. The same estimate holds for finite sums of such products, with their absolute coefficients.

Here is a proof with the source coefficient extraction made explicit. First take \(a_x,c_{xy}\ge0\), and perturb the physical log weight by \(+\alpha A\). An onsite term changes the quadratic coefficient of the quartic prior, while an edge term increases a ferromagnetic pair coupling. Both remain in the finite Griffiths–Simon class, so GKS and GHS apply. At a nonnegative field \(h\), GHS gives
\[
 \operatorname{Cov}_h(\phi_x,\phi_y)\le G(x,y),
 \qquad m(h)\le Gh.
\]
It follows that
\[
 0\le\partial_\alpha
       \log\mathbb E_\alpha e^{tX_w/\sqrt V}\big|_{\alpha=0}
 \le \frac{t^2}{V}\mathcal E_A(w),\qquad t\ge0.
 \tag{ST35}
\]
In this calculation \(V\) is held fixed at the unperturbed covariance. Indeed,
\(\langle\phi_x\phi_y\rangle_h-G(x,y)\le m_x(h)m_y(h)\), including \(x=y\); the lower bound is GKS.

The unperturbed source generating function at \(t=1\) is at most \(e^{1/2}\). Every coefficient of its \(\alpha\)-derivative is nonnegative:
\[
 \partial_\alpha\mathbb E_\alpha e^{tX_w/\sqrt V}\big|_0
  =\sum_{n\ge0}\frac{t^n}{n!V^{n/2}}
                         \operatorname{Cov}(X_w^n,A).
\]
Thus ST35 at \(t=1\) yields
\[
 0\le\operatorname{Cov}(X_w^p,A)
             \le p!e^{1/2}V^{p/2-1}\mathcal E_A(w).
 \tag{ST36}
\]
GKS bounds the absolute covariance for the mixed signed product by this positive-envelope covariance. GHS bounds \(|\mathbb EF|\) by \(C_pV^{p/2}\); use ST36 also at order two in the subtraction ST10. This proves ST34 for positive coefficients. Decompose a signed quadratic insertion into its positive and negative coefficient parts and use linearity to prove the general statement.

The argument requires no differentiability of a thermodynamic pressure. It is finite-dimensional and passes to fixed-source infinite-volume expectations whenever the displayed insertions have finite support, using the established moment convergence.

For the homogeneous quadratic score ST8 it gives
\[
 |\mathscr D_{F,w}(\tau)|
 \le C_p\left(\tau^{-2}+\frac D2|\kappa_\tau|\right)
                            \frac{\|Gw\|_2^2}{V}.
 \tag{ST37}
\]
On a finite graph, \(G\) is positive semidefinite with nonnegative entries, so
\[
 \frac{\|Gw\|_2^2}{w^TGw}\le\|G\|_{\rm op}
                        \le\max_x\sum_yG(x,y).
 \tag{ST38}
\]
This is a volume-free expression in the source covariance, but at criticality the available free-box row estimate is \(CL^2\). It therefore does not give a vanishing bound for a homogeneous bulk response. Nor can the signed mass/energy cancellation in ST8 be retained by replacing \(\mathcal E_A\) with an unproved signed version.

### 5.1 A nontrivial local insertion estimate at the actual critical state

There is a useful regime in which ST34 does vanish. Work in either the actual infinite critical Ising state or the actual homogeneous critical quartic state, with \(g\) sufficiently large for the uniform infrared constants already proved in the unit. For the quadratic response statement use the quartic state; an Ising mass insertion is constant. Let
\[
 w_R=\mathbf1_{\Lambda_R},\qquad
 V_R=\mathbb EX_{w_R}^2,\qquad
 \chi_R=\sum_{x\in\Lambda_R}G(0,x).
 \tag{ST39}
\]
The retained critical infrared bounds give
\(\chi_R\le CR^2\) and the sliding comparison
\(\chi_s\le C(s/r)^2\chi_r\), uniformly for these models. Positivity and translation invariance give
\[
 V_R\ge cR^3\chi_{R/2}.
 \tag{ST40}
\]
For \(z\in\Lambda_{c_1R}\), \((Gw_R)(z)\le\chi_{(c_1+1)R}\). Hence the sliding estimate and ST40 imply
\[
 \sup_{z\in\Lambda_{c_1R}}
       \frac{(Gw_R)(z)^2}{V_R}\le\frac{C_{c_1}}R.
 \tag{ST41}
\]

Let \(A_R\) be any quadratic insertion whose sites and edge endpoints lie in \(\Lambda_{c_1R}\), and let
\[
 \|A_R\|_{\rm coef}
       =\sum_x|a_x|+\sum_{\{x,y\}}|c_{xy}|.
\]
For the local tilted law \(d\mu_\alpha\propto e^{\alpha A_R}d\mu\), ST34 gives the rigorous infinitesimal estimate
\[
 \boxed{
 \left|\partial_\alpha
   \left.\frac{\mathbb E_\alpha F}
     {(\mathbb E_\alpha X_{w_R}^2)^{p/2}}\right|_{\alpha=0}
   \right|
 \le \frac{C_{p,c_1}}R\,\|A_R\|_{\rm coef}.}
 \tag{ST42}
\]
The observables are finite source products with \(|v_j|\le w_R\). Thus every fixed-support quadratic insertion has \(O(R^{-1})\) normalized response. The same holds for growing collections whose total coefficient mass is \(o(R)\). This is a pointwise response at a critical state; integrating through arbitrary inhomogeneous tilted states would require corresponding bounds along that deformation.

The localized hardening formula ST27 also gives a fixed-strength result. For \(\lambda\) supported in \(\Lambda_{c_1R}\), the quadratic part has total coefficient mass at most
\[
 C\|\lambda\|_1(\tau^{-2}+\tau^{-1}).
\]
For the dilation part, Hölder, GHS and uniform single-site moments bound each localized source \(X_{\lambda v_j}\) in \(L^p\) by \(C_p\|\lambda\|_1\). Since \(V_R\ge cR^3\), the normalized square bracket in ST27 is at most
\(C_p\|\lambda\|_1R^{-3/2}\). Therefore, at every fixed finite \(\tau>0\) in the stated critical family,
\[
 \boxed{
 \left|\partial_\varepsilon
   \left.\frac{\mathbb E_\varepsilon F}
          {V_\varepsilon^{p/2}}\right|_{\varepsilon=0}\right|
 \le C_{p,c_1}\|\lambda\|_1
 \left[\frac{\tau^{-2}+\tau^{-1}}R
                     +\frac1{\tau R^{3/2}}\right].}
 \tag{ST43}
\]
The last term is the paid local dilation/source term. A fixed-support hardening perturbation is therefore invisible to these broad normalized moments at first order. This does not cover a homogeneous perturbation, whose coefficient mass grows like the volume. The estimate is also not uniform as \(\tau\downarrow0\); the next section handles that endpoint in a different way.

## 6. Pay the initial hardening layer and integrate only the quadratic score

Retain the finite calibration construction and endpoint choices of HF48–HF53. Fix a terminal \(0<\tau_*\le\tau_0\), an observation source \(w_R\) supported in \(\Lambda_R\), and an observation free box \(D_{L_R}\), with \(L_R\ge2R\). The calibration is performed in a separately chosen larger source/domain, producing a smooth curve \(\beta_R(\tau)\) such that
\[
 \beta_R(0)=\beta_I,\qquad
 |\beta_R(\tau)-\beta_I|\le K\tau,\qquad
 \epsilon_R=L_R^2
          |\beta_R(\tau_*)-\beta_c(1/\tau_*)|.
 \tag{ST44}
\]
No approximation to the infinite critical curve is assumed at intermediate \(\tau\).

Choose any positive cutoff \(\tau_R\le\tau_*\) for which
\[
 L_R^2\tau_R\longrightarrow0.
 \tag{ST45}
\]
At this cutoff, the existing BC finite-graph theorem and HF26 directly compare the calibrated soft state with the original critical Ising state in the same observation box:
\[
 |m_{2k}^{D_{L_R}}(\beta_R(\tau_R),\tau_R)
             -m_{2k}^{D_{L_R}}(\beta_I,0)|
                    \le C_kL_R^2\tau_R.
 \tag{ST46}
\]
The notation uses the actual variance of each displayed state; its variance ratio is controlled by the order-two version of the same theorem. The error uses
\((|\beta_R(\tau_R)-\beta_I|+\tau_R)\chi_{I,L_R}\le CL_R^2\tau_R\). It has no extensive action-remainder term. For mixed sources use one common reference variance and the positive-envelope version of BC/HW.

Now compute ST12 only in the observation box and only over
\([\tau_R,\tau_*]\). Write
\[
 \mathscr D_{2k,R}^{\rm quad}(\tau)
 =V_\tau^{-k}\mathcal C_{X_{w_R}^{2k},w_R}
          \left[
           \left(\beta_R'(\tau)+\frac{\beta_R(\tau)}{2\tau}\right)E
                          -\tau^{-2}M\right].
 \tag{ST47}
\]
The derivative \(\beta_R'\) may be evaluated by ST19 in the calibration graph; the covariance in ST47 is in the observation graph.

**Theorem ST-H — shortened response criterion.** Let
\(d_R=R/L_R\). For small \(d_R,\epsilon_R,L_R^2\tau_R\), the exact critical normalized moments satisfy
\[
 \boxed{
 \begin{split}
 &|m_{2k}^{\infty,\,{\rm crit}\ \varphi^4_{1/\tau_*}}(w_R)
               -m_{2k}^{\infty,\,{\rm crit}\ I}(w_R)|\\
 &\ \le C_k\left[
       d_R(1+\log(1/d_R))^{k-1}
               +\epsilon_R+L_R^2\tau_R\right]
          +\int_{\tau_R}^{\tau_*}
                         |\mathscr D_{2k,R}^{\rm quad}(\tau)|\,d\tau.
 \end{split}}
 \tag{ST48}
\]

The proof uses the same critical free-box capture and terminal temperature comparison as HF49. Integrate the exact quadratic identity from \(\tau_R\), and use ST46 for the initial segment. This proves the display. There is no claim that
\(\int_0^{\tau_R}|\mathscr D_{2k,R}(\tau)|d\tau\) is small: only the endpoint difference of that interval is needed and has been bounded directly. In particular oscillation of finite calibration derivatives near zero does not enter the paid error.

A concrete choice is
\[
 L_R=\lceil R^2\rceil,\qquad
 \tau_R=R^{-5},\qquad g_R=R^5.
 \tag{ST49}
\]
HF's ambient-first critical selection permits choosing the larger calibration source and then its ambient domain so that
\[
 |\beta_R(\tau_*)-\beta_c(1/\tau_*)|\le L_R^{-3}.
 \tag{ST50}
\]
The necessary calibration scales are not quantitatively bounded, but their existence at this specified endpoint was proved in HF37–HF39. With these choices all terms in square brackets in ST48 are
\[
 O_k\!\left(R^{-1}(1+\log R)^{k-1}+R^{-2}\right).
 \tag{ST51}
\]
The only remaining term is the explicit quadratic projected-response integral over \([R^{-5},\tau_*]\).

Thus a sufficient replacement for HF54 is
\[
 \boxed{
 \int_{R^{-5}}^{\tau_*}
           |\mathscr D_{2k,R}^{\rm quad}(\tau)|\,d\tau\longrightarrow0
 \quad\text{for every fixed }k,}
 \tag{ST52}
\]
with ST47 and the fixed observation/calibration construction above. Use the ST10 mixed-product projection for common-normalization field moments. This condition no longer asks for a uniform absolute-response estimate at the singular hard endpoint.

The cutoff strength \(g_R=R^5\) lies inside the already proved homogeneous comparison window \(g_R\gg R^2\). If desired, the actual critical quartic state at this moving strength can be inserted in place of Ising using HW-A, at an additional
\(O_k(R^{-1}(1+\log R)^{k-1})\) cost. The criterion therefore directly compares a fixed finite critical strength with a specified moving critical family, with its endpoint and boundary costs paid.

### 6.1 A two-endpoint calibration uses the full known moving window

There is a stronger version if one uses HF's critical selection at both endpoints. For each \(R\), prescribe \(\tau_R>0\) and the fixed \(\tau_*\). Applying HF37 separately at these two positive numbers, first choose one calibration source large enough for both requirements, then one ambient calibration domain large enough for both. The resulting single smooth finite curve can satisfy
\[
 \epsilon_R^{(j)}
 =L_R^2|\beta_R(\tau^{(j)})-\beta_c(1/\tau^{(j)})|
       \longrightarrow0,
 \qquad \tau^{(0)}=\tau_R,\quad\tau^{(1)}=\tau_*.
 \tag{ST53}
\]
Here the subscript \(j=0\) labels the initial endpoint, not zero softness. This finite intersection of two eventual bounds needs no uniform approximation to the critical curve on the intervening interval. The calibration sizes may depend on \(R,\tau_R,\tau_*\) and the two requested tolerances.

Use the critical quartic free-box capture at both endpoints and the finite temperature comparison there. The exact direct bound is
\[
 \boxed{
 \begin{split}
 &|m_{2k}^{\infty,\,{\rm crit}\ \varphi^4_{1/\tau_*}}(w_R)
     -m_{2k}^{\infty,\,{\rm crit}\ \varphi^4_{1/\tau_R}}(w_R)|\\
 &\quad\le C_k\left[
      d_R(1+\log(1/d_R))^{k-1}
                      +\epsilon_R^{(0)}+\epsilon_R^{(1)}\right]
       +\int_{\tau_R}^{\tau_*}
                    |\mathscr D_{2k,R}^{\rm quad}(\tau)|\,d\tau.
 \end{split}}
 \tag{ST54}
\]
The constants are uniform for the large-\(g\) family. This direct comparison does not require ST45.

To compare with Ising as well, put
\[
 x_R=R^2\tau_R,\qquad
 \mathfrak h_k(x)=x^{1/3}[1+\log(1/x)]^{k-1}.
\]
Whenever \(x_R\to0\), HW-A adds only \(C_k\mathfrak h_k(x_R)\) to the right side of ST54. Thus the sufficient condition becomes
\[
 \boxed{
 R^2\tau_R\to0,\quad d_R\to0,\quad
 \epsilon_R^{(0)}+\epsilon_R^{(1)}\to0,\quad
 \int_{\tau_R}^{\tau_*}
               |\mathscr D_{2k,R}^{\rm quad}(\tau)|\,d\tau\to0.}
 \tag{ST55}
\]
For instance \(\tau_R=R^{-2-\varepsilon}\), with any fixed \(\varepsilon>0\), pays the initial Ising comparison at rate
\(R^{-\varepsilon/3}(1+\log R)^{k-1}\). One may instead choose
\(\tau_R=[R^2\ell(R)]^{-1}\) for any prescribed \(\ell(R)\to\infty\).
This uses the full moving-hardening window already proved, rather than imposing a stronger one just to control the finite initial box.

### 6.2 The separate scalar amplitude ledger

The preceding comparisons concern variance-normalized moments. They do not identify a fixed-power amplitude. For the reference observation source the exact scalar response, before variance normalization, is
\[
 \boxed{
 \mathscr A_R(\tau):=\partial_\tau\log V_\tau
 =\frac1{2\tau}
       +\frac{\kappa_\tau\operatorname{Cov}(X_w^2,E)
                     -\tau^{-2}\operatorname{Cov}(X_w^2,M)}
                    {V_\tau}.}
 \tag{ST56}
\]
All quantities on the right are in the observation graph. On the calibration graph and its own reference source this equals the prescribed \(\lambda_c\) of ST17; no such equality is inferred for a different observation source.

Under the two endpoint tubes ST53, variance capture and the finite temperature response give, for small endpoint errors,
\[
 \boxed{
 \log\frac{V_{\infty,\,{\rm crit}\ 1/\tau_*}(w_R)}
               {V_{\infty,\,{\rm crit}\ 1/\tau_R}(w_R)}
 =\int_{\tau_R}^{\tau_*}\mathscr A_R(\tau)\,d\tau
       +O\!\left(d_R+\epsilon_R^{(0)}+\epsilon_R^{(1)}\right).}
 \tag{ST57}
\]
The logarithm is legitimate because the endpoint variance ratios are positive and close to one. The identity follows by integrating ST56 inside the observation box and then replacing the two endpoint variances by their actual critical infinite-state values.

Convergence of this scalar integral to a finite constant would supply a finite multiplicative variance ratio. Together with the common-normalization mixed-moment comparison, that would identify the scalar conversion needed for a fixed-power field normalization. Its convergence is not proved here. The explicit \(1/(2\tau)\) term in ST56 must be combined with the mass covariance; integrating it separately would again destroy the hard-endpoint cancellation.

## 7. What remains after the exact transport

The quadratic reduction changes the operator that must be controlled. It does not make that operator vanish. The identity ST23 includes mass and kinetic terms with large, canceling coefficients as \(\tau\downarrow0\). Using radial concentration separately on \(M-|V|\), or taking absolute values of the two terms in ST8, destroys the cancellation and gives no useful homogeneous infrared estimate.

The calibration quotient ST19 removes no additional response by itself. It enforces the chosen finite calibration variance, while the normalized observation responses require ST12 or ST14. If the calibration and observation sources differ, their covariances are deliberately computed in their different graphs. The extra term in ST20 is especially important in this distinction.

The local estimate ST43 controls fixed-support and sufficiently sparse insertions at the actual critical state. HF's homogeneous score has nonzero coefficients throughout the observation box. ST37–ST38 bound it by a source susceptibility, with prefactors depending on \(\tau^{-1}\), and do not show decay as the observation scale grows. No summability of the full mass/energy covariance, no sign of its projected residual, and no spectral dimension for that residual has been established.

Even the one-site model shows why quadratic transport is not a proof that normalized statistics are unchanged. At \(\beta=0\), its one-site Laplace expansion gives
\(\mathbb E\phi^2=1-\tau/4+O(\tau^2)\), while integration by parts gives
\(\mathbb E\phi^4-\mathbb E\phi^2=\tau/4\). Consequently
\[
 \frac{\mathbb E\phi^4}{(\mathbb E\phi^2)^2}
                   =1+\frac{\tau}{2}+O(\tau^2).
 \tag{ST58}
\]
The normalized response is nonzero although the dilation term has canceled exactly. The infrared issue is additional spatial control of the residual, not another use of global homogeneity.

What is now fully paid is the global dilation response, the microscopic boundary/interface terms, and the initial hardening layer. The unresolved normalized-shape comparison is the scale-integrated covariance of the exact quadratic mass/energy combination along the calibrated finite curves in ST52 or the more flexible ST55. The scalar integral ST57 separately records the amplitude obligation. Controlling these quantities would complete the corresponding comparison steps without a differentiable infinite critical manifold. The existence, non-Gaussianity and full conformal properties of an infrared field remain separate open conclusions.

## Sources and dependency scope

- [critical-hardening-flow.md](critical-hardening-flow.md), HF24–HF30 and HF37–HF54: finite calibration curves, their uniform displacement, ambient-first critical selection and the prior endpoint/boundary ledger. This note replaces its quartic insertion and pays its initial response interval; it does not re-audit those constructions.
- [equation-of-motion-matching.md](equation-of-motion-matching.md), EM3 and EM8–EM12, and [critical-window.md](critical-window.md), the uniform site moments: related odd-score integration by parts and the moment inputs used for ST31. The even multiplicative score and its identities are derived above.
- [critical-boundary-comparison.md](critical-boundary-comparison.md), the finite-graph moment theorem; [homogeneous-hardening-window.md](homogeneous-hardening-window.md), HW-A: the cutoff-layer comparison and the optional exact critical moving-strength endpoint.
- [quartic-boundary-capture.md](quartic-boundary-capture.md), QB14 and its critical infrared inputs: the uniform susceptibility bounds used in ST40–ST43. Its primary source is M. Aizenman and H. Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 5, Proposition 5.1 and Theorem 5.6, within their stated real-spin scope. No four-dimensional Gaussian conclusion is used.
- Finite GKS/GHS and their Griffiths–Simon passage are the same published inputs already specified in [quartic-transfer.md](quartic-transfer.md), Section 4, and [quartic-boundary-capture.md](quartic-boundary-capture.md): Gunaratnam–Panagiotis–Panis–Severo, [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2), Proposition 3.24 and Appendix B, together with the cited finite-Ising GHS inequality. They justify the positive quadratic deformation used in ST35–ST36.

The transport identities, calibrated quadratic coefficient, local insertion estimate and shortened response criterion are supplied with their derivations. No claim of literature novelty, independent certification, or completion of the original conformal-limit problem is made.
