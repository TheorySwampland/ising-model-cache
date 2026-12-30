# An exact local entropy flow on separator records

Date: 2026-10-27 (America/Los_Angeles). Forward exploration from main c2e894f5e02b5b57601a2571180929ef1dd008fd, with the concurrent session-1 update e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e preserved by the parent task. The complete unit ENTRY.md was reread. This note develops a new separator-only flow; it does not re-audit the existing moment-record construction.

## 1. The result and its distinction from interaction-norm closure

There is a natural sequence of local, source-independent Markov kernels that preserves the actual critical zero-source state exactly. Retain the spins on a grid of separator planes and resample each finite interior from its original conditional Ising law. With nested grids these kernels are commuting conditional projections. The relative entropies lost at successive scales telescope exactly.

The useful new estimate is an averaged conditional-variance bound. Conditional mean spins are increasing functions of the separator spins. Original-state FKG and the original infrared bound consequently imply

\[
E_\mu\operatorname{Var}(X_a(f)\mid\mathcal S_m)
\le C\|f\|_{\mathcal H}^{\,2}v_a,\qquad
v_a=b_a^2a^{-5}\ell^2,\quad \ell=am.
\tag{EF1}
\]

This does not assume an infrared bound uniform over boundary conditions. The corresponding deterministic conditional-variance ceiling is larger by a factor m:

\[
\operatorname{Var}(X_a(f)\mid\mathcal S_m)
\le C\|f\|_{\mathcal H}^{\,2}q_a,\qquad q_a=m v_a.
\tag{EF2}
\]

Combining the two estimates with the original pressure envelope gives the following statement for every fixed source radius R, including signed sources:

\[
\begin{aligned}
D(\mu_f\|\mu_f\mathsf H_m)
+D(\mu_f\mathsf H_m\|\mu_f)
&\le C_R v_a
 \exp\{C_R\omega_a+C_R\sqrt{\log(2+m)}\},\\
\omega_a&=b_am^3.
\end{aligned}
\tag{EF3}
\]

Here \(\mathsf H_m\) is the zero-source heat-bath kernel, and \(\mu_f\) is the original full-spin law tilted by the smooth source \(X_a(f)\). Section 5 gives the explicit all-strength dependence on R. The comparison is between the complete spin laws, not just a finite collection of moments.

At pressure normalization \(b_a=P^{-1}(a^3)\le C a^{9/4}\), choose \(\ell\asymp a^\theta\). For every fixed R and \(\theta>1/4\),

\[
\mathrm{KL}=O_R\!\left(
 a^{2\theta-1/2}e^{C_R\sqrt{\log(1/a)}}\right),\qquad
\mathrm{TV}\le a^{\theta-1/4-o(1)}.
\tag{EF4}
\]

For any number of nested dyadic scales, the sum of the forward, successive-step relative entropies is exactly the terminal relative entropy in (EF3). No scale-count factor is introduced. Together with the actual-law separator-source estimate from [separator-observables.md](separator-observables.md), this gives a local source reconstruction with vanishing error throughout

\[
\boxed{\qquad 1/4<\theta<3/4.\qquad}
\tag{EF5}
\]

Only separator spins are retained. Block magnetization labels and their hard constraints are not needed for this result. The retained zero-source law still has a growing interface alphabet and interactions of surface order. Its macroscopic behavior, and the noncollapse of a pressure-normalized field tangent, remain uncontrolled.

The second result in this note makes the zero-source obstruction concrete. Deleting any fixed finite set E of original lattice bonds has relative entropy of order \(|E|\), in both directions. For a physical box partitioned into mesoscopic cells, this cost is of order \(a^{-2}/\ell\). It is a microscopic cost, and is different from the source-dependent pressure defect studied in [bond-response.md](bond-response.md).

## 2. Actual-model inputs and source scales

Throughout, \(\mu\) is the prescribed infinite-volume critical nearest-neighbor free Ising state on \(\mathbb Z^3\). We use its DLR property, spin-flip symmetry, FKG, and

\[
0\le G(x-y)=E_\mu\sigma_x\sigma_y
\le \frac C{1+|x-y|}.
\tag{EF6}
\]

These are the original-model inputs already recorded and sourced in [conditional-fluctuation.md](conditional-fluctuation.md). Finite ferromagnetic Ising measures are FKG even with mixed-sign fixed boundary fields. Their spin means are increasing in the boundary spins. No covariance comparison on a weakened graph is used below.

Use the source Hilbert space from [separator-response.md](separator-response.md):

\[
\|f\|_{\mathcal H}
=\|(1+|x|^2)^3f(x)\|_{H^4(\mathbb R^3)}.
\tag{EF7}
\]

It controls \(\sup_x(1+|x|)^6|f(x)|\), and hence all lattice sums needed here. In particular, uniformly for \(0<a\le1\),

\[
\sum_x|f(ax)|\le C a^{-3}\|f\|_{\mathcal H},
\qquad
\sum_x f(ax)^2\le C a^{-3}\|f\|_{\mathcal H}^2.
\tag{EF8}
\]

Let

\[
X_a(f)=b_a\sum_x f(ax)\sigma_x,\qquad b_a=P^{-1}(a^3).
\]

The original pressure envelope, proved in [source-growth.md](source-growth.md), gives for every real t

\[
\log E_\mu e^{tX_a(f)}
\le C\bigl(|t|R+t^2R^2\bigr),
\qquad \|f\|_{\mathcal H}\le R.
\tag{EF9}
\]

It applies as well to lattice coefficients dominated by \(C R(1+|ax|)^{-6}\), without a smoothness requirement on those coefficients. We will use this extension when a source is set to zero on the separators. All sums are absolutely convergent at every fixed mesh. In particular the source tilts below are bounded Radon--Nikodym reweightings at each fixed a, even though their deterministic bounds need not be uniform as \(a\downarrow0\).

For an integer \(1\le m\le a^{-1}\), put \(\ell=am\), and define

\[
\begin{array}{lll}
v_a=b_a^2a^{-5}\ell^2=b_a^2a^{-3}m^2,
&q_a=b_a^2a^{-6}\ell^3=b_a^2a^{-3}m^3=m v_a,\\[2mm]
\omega_a=b_am^3=b_aa^{-3}\ell^3,
&\rho_a=b_aa^{-3/2}/\ell.
\end{array}
\tag{EF10}
\]

The first is an averaged conditional-variance scale; the second is a deterministic ceiling; the third bounds the largest single-cell source amplitude; the fourth is the original-law separator-field scale. With \(\ell\asymp a^\theta\),

\[
v_a\le C a^{2\theta-1/2},\quad
q_a\le C a^{3\theta-3/2},\quad
\omega_a\le C a^{3\theta-3/4},\quad
\rho_a\le C a^{3/4-\theta}.
\tag{EF11}
\]

The distinction between v and q is essential. The new source-family theorem uses v, and does not require q to tend to zero.

## 3. A separator-only infinite-volume heat bath

### 3.1 Product conditional law and locality

For \(z\in\mathbb Z^3\), set

\[
\begin{aligned}
B_z&=mz+\{0,\ldots,m-1\}^3,\\
I_z&=mz+\{1,\ldots,m-1\}^3,\\
\Sigma_m&=\{x:\ x_i\in m\mathbb Z
                  \text{ for at least one }i\},\\
\mathcal S_m&=\sigma(\sigma_x:x\in\Sigma_m).
\end{aligned}
\tag{EF12}
\]

Unlike the record in separator-flow.md, this record includes no interior moments. For a separator configuration s, let \(\pi_z^s\) be the finite Ising measure on \(I_z\), with the original internal couplings and boundary spins fixed to s. Its boundary dependence is finite and local.

There are no edges between distinct \(I_z\)'s. The DLR specification on the union of any finite collection of interiors therefore factors into the corresponding \(\pi_z^s\)'s. That conditional specification depends on the exterior only through s. Conditioning down to \(\mathcal S_m\) shows that

\[
\mu(d\sigma\mid\mathcal S_m=s)
=\delta_s(d\sigma_{\Sigma_m})\prod_z\pi_z^s(d\sigma_{I_z})
\quad\text{for }\mu^{\mathcal S_m}\text{-almost every }s.
\tag{EF13}
\]

There is no passage through a conditional thermodynamic limit in an individual interior: each interior is finite.

The right-hand side also defines a Markov kernel \(\mathsf H_m(\sigma,d\sigma')\) for every starting configuration. Keep \(\sigma'_{\Sigma_m}=\sigma_{\Sigma_m}\), and independently sample all finite interiors from their \(\pi_z^{\sigma_{\Sigma_m}}\). The countable product exists by its consistent finite cylinder laws. Its dependence on the starting configuration is measurable because every finite set of output coordinates involves finitely many finite kernels.

For bounded measurable F,

\[
\mathsf H_mF=E_\mu[F\mid\mathcal S_m]\quad \mu\text{-a.s.},
\qquad
\mu\mathsf H_m=\mu.
\tag{EF14}
\]

This is a local, zero-source, exact heat bath. It makes no approximation to the zero-source law.

### 3.2 Exact nesting

If M is an integer multiple of m, then
\(\Sigma_M\subset\Sigma_m\). Consequently

\[
\mathsf H_m\mathsf H_M
=\mathsf H_M\mathsf H_m
=\mathsf H_M.
\tag{EF15}
\]

The conditional-expectation version follows from the tower property. For completeness, the explicit product kernels can be chosen so that the identity holds on every cylinder function for every starting configuration. Applying \(\mathsf H_m\) does not change \(\Sigma_M\), which proves one order. For the other, inside a fixed M-interior, the simultaneous m-interior heat bath preserves the finite M-interior Gibbs law with its fixed outer boundary. The small interiors fit inside the large ones, and the fine separator spins inside each large interior are simply the spins left fixed during that update. Apply this finite-volume invariance independently in the large interiors. The cylinder-law identity then gives (EF15) for the countable product.

Thus a succession of nested updates has exactly the same transition kernel as its final update. This property remains true when the number of scales grows with the mesh.

### 3.3 The retained action and local source insertions

At zero source, integrating the interiors gives the local separator specification with formal weight

\[
\exp\!\left\{\beta_c
   \sum_{\{u,v\}\subset\Sigma_m,\ u\sim v}s_us_v\right\}
\prod_z Z_{I_z}(s_{\partial I_z};0).
\tag{EF16}
\]

This is a statement about finite-volume conditional weights of the actual marginal; the infinite product is not being declared a normalized density. A finite change of separator spins changes finitely many terms.

The exact conditional source functional is

\[
\begin{aligned}
\Gamma_{m,f}(s)
&=\log E_\mu[e^{X_a(f)}\mid\mathcal S_m=s]\\
&=b_a\sum_{x\in\Sigma_m}f(ax)s_x
 +\sum_z\log
 \frac{Z_{I_z}(s_{\partial I_z};\,b_af)}
      {Z_{I_z}(s_{\partial I_z};\,0)}.
\end{aligned}
\tag{EF17}
\]

Each insertion in the second sum depends only on the adjacent separator spins. Its absolute value is at most
\(r_z(f)=b_a\sum_{x\in I_z}|f(ax)|\), and \(\sum_z r_z(f)<\infty\). Therefore (EF17) is an absolutely convergent local source functional. It is generally nonlinear in s.

The boundary alphabet per block grows as \(2^{O(m^2)}\), and changing boundary bonds can change a log partition function by \(O(m^2)\). Locality is exact; a uniform small interaction norm is not asserted.

## 4. An averaged conditional-variance bound from the original state

Define

\[
m_x(s)=E_\mu[\sigma_x\mid\mathcal S_m=s].
\]

If x is interior, this is a spin mean in one finite ferromagnetic Ising system and is increasing in every separator spin. If x belongs to the separator, it is the corresponding coordinate. The separator marginal of the original FKG state is associated, so

\[
\operatorname{Cov}_\mu(m_x,m_y)\ge0.
\]

The total-covariance identity now gives

\[
0\le
E_\mu\operatorname{Cov}_\mu(\sigma_x,\sigma_y\mid\mathcal S_m)
=G(x-y)-\operatorname{Cov}_\mu(m_x,m_y)
\le G(x-y).
\tag{EF18}
\]

The first inequality holds because each finite conditional Ising measure is FKG. Conditional covariance is zero if either spin is on the separator or if the spins are in distinct interiors.

For any signed probe g put

\[
V_g^0(s)
=\operatorname{Var}_\mu(X_a(g)\mid\mathcal S_m=s)
=\sum_z
  \operatorname{Var}_{\pi_z^s}
       \left(b_a\sum_{x\in I_z}g(ax)\sigma_x\right).
\tag{EF19}
\]

Replacing the two coefficients by their absolute values, using (EF18), and summing the original infrared bound over a block yields

\[
\begin{aligned}
E_\mu V_g^0
&\le b_a^2\sum_z\sum_{x,y\in I_z}
       |g(ax)g(ay)|G(x-y)\\
&\le C b_a^2m^2\sum_x g(ax)^2\\
&\le C\|g\|_{\mathcal H}^2 v_a.
\end{aligned}
\tag{EF20}
\]

For the middle inequality, use \(2|g_xg_y|\le g_x^2+g_y^2\) and
\(\sup_x\sum_{|y-x|\le Cm}(1+|x-y|)^{-1}\le Cm^2\).

Independence of interiors and bounded spins also give the deterministic bounds

\[
\begin{aligned}
0\le V_g^0(s)
&\le \sum_z r_z(g)^2
\le b_a^2m^3\sum_x g(ax)^2
\le C\|g\|_{\mathcal H}^2q_a,\\
\sup_z r_z(g)&\le C\|g\|_{\mathcal H}\omega_a.
\end{aligned}
\tag{EF21}
\]

Neither (EF18) nor (EF20) asserts a boundary-uniform critical correlation estimate. Some boundary fibers may be atypical. It is their average in the actual state that is paid.

## 5. Signed sources and the finite-source Fisher response

Let \(\mu_f=e^{X_a(f)}\mu/Z_a(f)\), and write
\(P_f^m=\mu_f^{\mathcal S_m}\). Its density relative to the original separator law is

\[
L_f(s)=\frac{E_\mu[e^{X_a(f)}\mid\mathcal S_m=s]}
                  {Z_a(f)}.
\]

Since \(E_\mu X_a(f)=0\), Jensen gives \(Z_a(f)\ge1\). Conditional Jensen and (EF9) imply, for every real \(p\ge1\),

\[
\|L_f\|_{L^p(\mu^{\mathcal S_m})}
\le \exp\{C(R+pR^2)\},
\qquad \|f\|_{\mathcal H}\le R.
\tag{EF22}
\]

This remains true for a separator-masked source with the same coefficient envelope.

Let \(V_g^h(s)\) denote the conditional variance of \(X_a(g)\) when each interior is tilted by a source h, with separators fixed to s. In one interior the Radon--Nikodym derivative of that tilt relative to its zero-source fiber is at most \(e^{2r_z(h)}\). Minimizing the squared deviation over its center therefore gives

\[
V_g^h(s)\le e^{C R\omega_a}V_g^0(s),
\qquad \|h\|_{\mathcal H}\le R.
\tag{EF23}
\]

This elementary comparison uses a bound on one cell's source, not on the total source or on the boundary interaction.

For \(p\ge2\), apply Holder to (EF22), and interpolate between the first moment and the deterministic ceiling in (EF20)--(EF21):

\[
\begin{aligned}
E_{P_f^m}V_g^h
&\le C\|g\|_{\mathcal H}^2v_a\,
 e^{C(R\omega_a+R+pR^2)}m^{1/p}.
\end{aligned}
\tag{EF24}
\]

The endpoint marginal \(P_f^m\) and the fiber source h can be different. This distinction will be needed in the entropy proof.

For R positive take \(p=2+\sqrt{\log(2+m)}/R\). For R zero use (EF20). Enlarging the fixed constants gives the explicit all-strength bound

\[
\boxed{
E_{P_f^m}V_g^h
\le C\|g\|_{\mathcal H}^2v_a\,A_a(R),\quad
A_a(R)=
\exp\!\left\{
C\bigl[R\omega_a+R+R^2+
                 R\sqrt{\log(2+m)}\bigr]\right\}.
}
\tag{EF25}
\]

It holds uniformly for f and h in the radius-R source ball, including the masked-source versions described after (EF9). This is an all-strength bound with explicit growth, not a claim of an R-independent constant.

### Fisher loss after observing the separators

For the statistical source family \(\mu_f\), the full score in direction g is \(X_a(g)-E_{\mu_f}X_a(g)\). The score after observing \(\mathcal S_m\) is its conditional expectation. Thus the difference between the full and observed Fisher forms is

\[
\mathcal I_f(g,h)-\mathcal I_f^{\,m}(g,h)
=E_{\mu_f}\operatorname{Cov}_{\mu_f}
       (X_a(g),X_a(h)\mid\mathcal S_m).
\tag{EF26}
\]

It is positive semidefinite, and (EF25), with fiber source f, bounds its operator norm on \(\mathcal H\) by \(C v_a A_a(R)\).

There is a sharper same-background assertion for nonnegative f. Apply the monotone-conditional-mean argument directly in \(\mu_f\). Its FKG property gives the counterpart of (EF18), while ordinary GHS along the nonnegative source path gives
\(\operatorname{Cov}_{\mu_f}(\sigma_x,\sigma_y)\le G(x-y)\).
Consequently

\[
E_{\mu_f}\operatorname{Var}_{\mu_f}
 (X_a(g)\mid\mathcal S_m)
\le C\|g\|_{\mathcal H}^2v_a,\qquad f\ge0.
\tag{EF27}
\]

This removes the subpolynomial loss from the Fisher estimate at a nonnegative background. It does not replace (EF25) for an endpoint-weighted family of different conditional backgrounds, and we do not use it to strengthen the signed-source entropy conclusion.

## 6. Endpoint relative entropy and an exact multiscale chain

### 6.1 Both directions at one scale

The heat-bathed source law has density

\[
\frac{d(\mu_f\mathsf H_m)}{d\mu}
=\frac{E_\mu[e^{X_a(f)}\mid\mathcal S_m]}{Z_a(f)}.
\tag{EF28}
\]

It has the same separator marginal \(P_f^m\) as \(\mu_f\), and uses the zero-source conditional product law in every fiber.

For a fixed separator configuration let
\(\psi_s(t)=\log E_\mu[e^{tX_a(f)}\mid\mathcal S_m=s]\).
The direct separator source contributes only a linear term. The second derivative is \(V_f^{tf}(s)\). The two conditional Bregman identities are therefore

\[
\begin{aligned}
D(\mu_f(\cdot\mid s)\|\mu(\cdot\mid s))
 &=\int_0^1 t\,V_f^{tf}(s)\,dt,\\
D(\mu(\cdot\mid s)\|\mu_f(\cdot\mid s))
 &=\int_0^1(1-t)V_f^{tf}(s)\,dt.
\end{aligned}
\tag{EF29}
\]

Average both identities under the endpoint separator law \(P_f^m\). Equation (EF25) applies with the two distinct sources f and tf, so

\[
\boxed{
D(\mu_f\|\mu_f\mathsf H_m)
+D(\mu_f\mathsf H_m\|\mu_f)
\le \mathscr E_a(R),\qquad
\mathscr E_a(R)=C R^2v_a A_a(R).
}
\tag{EF30}
\]

Pinsker gives total variation at most \(C\sqrt{\mathscr E_a(R)}\). In particular the actual zero-source product channel reconstructs the whole source family from its separator marginal. It is not necessary to know, estimate, or sample a different conditional channel for each source.

The use of the endpoint marginal in (EF29) matters. Replacing that marginal by \(P_{tf}^m\) during the integration would be an unjustified change of measure. The cross-weight estimate (EF25) is what pays this step.

For any prior supported on the source ball, the same theorem gives

\[
I(F;\sigma\mid\mathcal S_m)\le \mathscr E_a(R).
\tag{EF31}
\]

Indeed the conditional mutual information is no larger than the average divergence of each conditional source law from the fixed zero-source conditional channel. Thus the small quantity is information about the macroscopic source parameter, even if the retained separators contain substantial microscopic information.

### 6.2 The local entropy flow

Choose \(m_0=1\), and a nested dyadic sequence
\(m_0<m_1<\cdots<m_J\). Let

\[
\nu_0=\mu_f,\qquad
\nu_j=\mu_f\mathsf H_{m_j},\qquad
r_j=\frac{d\nu_j}{d\mu}
    =E_\mu[r_0\mid\mathcal S_{m_j}].
\tag{EF32}
\]

By (EF15), \(\nu_{j+1}=\nu_j\mathsf H_{m_{j+1}}\). The same zero-source local kernels are used for all source parameters.

For \(i<j\), \(r_j=E_\mu[r_i\mid\mathcal S_{m_j}]\). Since \(\log r_j\) is measurable with respect to that coarser record,

\[
E_\mu r_i\log r_j=E_\mu r_j\log r_j.
\]

It follows that

\[
D(\nu_i\|\nu_j)=D(\nu_i\|\mu)-D(\nu_j\|\mu).
\tag{EF33}
\]

Consequently the entire entropy chain satisfies

\[
\boxed{
\sum_{j=1}^J D(\nu_{j-1}\|\nu_j)
=D(\mu_f\|\nu_J)
=D(\mu_f\|\mu)-D(\nu_J\|\mu)
\le\mathscr E_{a,m_J}(R).
}
\tag{EF34}
\]

There is no restriction on J beyond the nested finite terminal mesh. A sum of reverse relative entropies is not claimed. The terminal reverse entropy is separately controlled by (EF30).

This is a genuine closure of the smooth-source information class under a natural scale flow: the class
\(\{\mu_f\mathsf H_{m_j}:\|f\|_{\mathcal H}\le R\}\)
maps exactly into the corresponding class at every coarser scale. It does not assert closure of an explicitly bounded class of zero-source effective interaction potentials.

### 6.3 Source radius and pressure-scale rates

For fixed R and \(\ell\asymp a^\theta\), \(\theta>1/4\), (EF11) gives \(\omega_a\to0\) and

\[
\mathscr E_a(R)
\le C_R a^{2\theta-1/2}
       \exp\{C_R\sqrt{\log(1/a)}\}.
\tag{EF35}
\]

The subpolynomial factor is smaller than every fixed negative power of a. For any
\(0<\eta<2\theta-1/2\), the right-hand side is \(O_{R,\eta}(a^\eta)\).

The explicit expression in (EF25) also permits growing source balls:
if \(R_a=o(\sqrt{\log(1/a)})\) and theta is fixed above \(1/4\), then
\(\mathscr E_a(R_a)\to0\). The statement is uniform over that entire ball, not an estimate of the expectation of a pathwise supremum over sources.

## 7. Removing the direct separator source

Write

\[
W=b_a\sum_{x\in\Sigma_m}f(ax)\sigma_x,\qquad
Y=X_a(f)-W,
\]

and let \(\mu_Y=e^Y\mu/Ee^Y\). The original-law bound SO3 in separator-observables.md gives a subGaussian scale \(C R\rho_a\) for W. Repeating its source interpolation with the explicit envelope (EF9) gives

\[
D(\mu_f\|\mu_Y)+D(\mu_Y\|\mu_f)
\le\mathscr D_a(R),\qquad
\mathscr D_a(R)=C R^2\rho_a^2
                   e^{C(R+R^2)}.
\tag{EF36}
\]

Set \(\bar\nu_Y=\mu_Y\mathsf H_m\). The conditional source laws of \(\mu_f\) and \(\mu_Y\), given the separators, agree exactly because W is separator-measurable. Apply the entropy chain rule:

\[
\begin{aligned}
D(\mu_f\|\bar\nu_Y)
 &=D(P_f^m\|P_Y^m)
   +E_{P_f^m}D(\mu_f(\cdot\mid s)\|\mu(\cdot\mid s)),\\
D(\bar\nu_Y\|\mu_f)
 &=D(P_Y^m\|P_f^m)
   +E_{P_Y^m}D(\mu(\cdot\mid s)\|\mu_f(\cdot\mid s)).
\end{aligned}
\tag{EF37}
\]

Data processing and (EF36) pay the marginal terms. The masked version of (EF25) pays the second conditional term as well as the first one. Hence

\[
\boxed{
D(\mu_f\|\bar\nu_Y)+D(\bar\nu_Y\|\mu_f)
\le C\bigl[\mathscr E_a(R)+\mathscr D_a(R)\bigr].
}
\tag{EF38}
\]

This is an entropy-chain argument, not a triangle inequality for relative entropy.

The retained source density for \(\bar\nu_Y\) is the product of the local partition ratios in (EF17), with its first, direct-separator term removed. The source is still encoded by nonlinear functions of the boundary spins. Deleting its direct linear contribution does not remove the boundary spins' predictive role.

For a fixed source radius, both errors vanish in the window (EF5). At the balanced choice \(\theta=1/2\),

\[
\begin{aligned}
\mathrm{KL}
&\le C_R a^{1/2}
        e^{C_R\sqrt{\log(1/a)}},\\
\mathrm{TV}&\le a^{1/4-o(1)}.
\end{aligned}
\tag{EF39}
\]

Here \(q_a=O(1)\), so a deterministic all-record conditional-variance estimate would not by itself prove a vanishing reconstruction error. The improvement comes from the actual-state average in (EF20).

The same window and convergence hold for
\(R_a=o(\sqrt{\log(1/a)})\), using the displayed all-strength bounds. The sharper moment-record rates in separator-response.md remain complementary; this note's gain is a nested, source-independent local channel without the moment record.

## 8. An entropy ball that the scale flow actually preserves

The source-family conclusion uses the special pressure control on its likelihoods. There is also a more general entropy-budget statement, with a weaker scale window but an exact dynamic closure.

Fix a probe g and let

\[
R_g=X_a(g)-E_\mu[X_a(g)\mid\mathcal S_m],
\qquad Q_g=\sum_z r_z(g)^2.
\tag{EF40}
\]

If \(Q_g=0\), the residual is zero and the assertions below are immediate. Otherwise, conditionally on the separator record,
\(R_g=\sum_z R_{g,z}\) is a sum of independent centered variables. Each summand has range of length \(2r_z(g)\), absolute value at most \(2r_z(g)\), and variance \(v_z(s)\). Its conditional moment generating function \(M_z(t)\) satisfies

\[
1\le M_z(t)\le e^{t^2r_z(g)^2/2},\qquad
M_z(t)-1
\le \frac{t^2}{2}v_z(s)e^{2|t|r_z(g)}.
\tag{EF41}
\]

The first inequality is Jensen plus Hoeffding's elementary bounded-variable estimate. For the second, subtract the constant and linear terms in the exponential series and bound the remainder by \(t^2R_{g,z}^2e^{|tR_{g,z}|}/2\).

Telescoping finite products of the \(M_z\)'s and then passing to the absolutely convergent countable sum yields

\[
E[e^{tR_g}\mid\mathcal S_m]-1
\le \frac{t^2}{2}V_g^0
   \exp\{2|t|\sqrt{Q_g}+t^2Q_g/2\}.
\tag{EF42}
\]

Average over \(\mu\), substitute
\(t=\sqrt{2\lambda/Q_g}\,Z\), where Z is a standard normal independent of the spins, and integrate. For any fixed sufficiently small \(\lambda>0\), for instance \(\lambda=1/16\), the Gaussian integral is finite. The identity
\(E_Z e^{\sqrt{2\lambda/Q_g}ZR_g}=e^{\lambda R_g^2/Q_g}\)
therefore proves

\[
E_\mu e^{\lambda R_g^2/Q_g}
\le 1+C\frac{E_\mu V_g^0}{Q_g}.
\tag{EF43}
\]

This retains the small actual mean variance. It is stronger for this purpose than replacing the right-hand side by a fixed constant.

For any \(\nu\ll\mu\) with finite relative entropy H, the entropy variational inequality and \(\log(1+x)\le x\) give

\[
\begin{aligned}
E_\nu R_g^2
&\le C\bigl[Q_g D(\nu\|\mu)+E_\mu V_g^0\bigr]\\
&\le C\|g\|_{\mathcal H}^2(q_aH+v_a).
\end{aligned}
\tag{EF44}
\]

By data processing and (EF14),

\[
D(\nu\mathsf H_m\|\mu)\le D(\nu\|\mu).
\tag{EF45}
\]

Thus the entropy ball around the actual zero-source law is exactly preserved by every scale step. This is a dynamic statement about the natural kernels, not a proposed entropy budget for an unspecified approximation.

Use the natural coupling \(\sigma\sim\nu\),
\(\sigma'\sim\mathsf H_m(\sigma,\cdot)\). Both configurations have the same separator record, so their conditional predictors cancel. Applying (EF44) to both marginal laws and using (EF45) gives

\[
E|X_a(g)(\sigma)-X_a(g)(\sigma')|^2
\le C\|g\|_{\mathcal H}^2(q_aH+v_a).
\tag{EF46}
\]

For a complete nested chain, its endpoint transition kernel is exactly \(\mathsf H_{m_J}\). Equation (EF46) therefore applies with only the terminal q and v, without summing over scales. A fixed finite vector of probes obeys the corresponding squared Euclidean coupling bound after summing their squared norms.

At pressure normalization, an entropy budget \(H_a\) is sufficient whenever

\[
v_a+q_aH_a\longrightarrow0.
\tag{EF47}
\]

For example, if \(1/2<\theta<3/4\), any
\(H_a=o(a^{-(3\theta-3/2)})\) satisfies this condition. The fixed smooth-source family has the stronger conclusion (EF30) already for \(\theta>1/4\); one need not apply the weaker generic entropy-ball bound to it.

These assertions concern the change caused by applying the heat bath to a specified law. They do not say that every entropy-controlled law has the same macroscopic retained means as \(\mu\).

## 9. A concrete obstruction: the actual cost of cutting bonds

Here the reference law is an actual nearest-neighbor Ising state at a finite positive coupling beta. It can be a finite lattice subgraph with free or fixed boundary, or an infinite DLR state modified on a fixed finite bond set. There are no unbounded additional external fields. In the application beta is \(\beta_c\).

Let E contain N distinct nearest-neighbor bonds whose endpoints are random spins, and set

\[
A_E=\sum_{\{u,v\}\in E}\sigma_u\sigma_v,\qquad
\frac{d\mu_s}{d\mu_1}
=\frac{e^{-(1-s)\beta A_E}}
       {E_{\mu_1}e^{-(1-s)\beta A_E}},
\quad 0\le s\le1.
\tag{EF48}
\]

Thus \(\mu_0\) deletes exactly the bonds in E, and \(\mu_1\) is the original law. Every quantity in (EF48) is a bounded finite reweighting. No infinite-set cutting limit is implicit.

### 9.1 An induced matching supplies a variance density

The lattice degree is at most six. Greedily select a bond from E and discard every remaining bond with an endpoint in the closed neighborhood of either selected endpoint. Each selection discards at most
\(2\cdot6\cdot7=84\) bonds. It produces an induced matching of size at least N/84 in the underlying full nearest-neighbor graph.

Condition on every spin except the two endpoints of each selected bond. Under \(\mu_s\), the selected pairs are independent. Each pair has a finite two-spin law

\[
\pi(\tau,\upsilon)\propto
\exp\{J\tau\upsilon+h_1\tau+h_2\upsilon\},
\quad 0\le J\le\beta,\quad |h_1|,|h_2|\le5\beta.
\tag{EF49}
\]

Each of its four atom probabilities is at least \(e^{-22\beta}/4\).
With the exterior fixed, the contribution of one pair to \(A_E\), up to a constant, is

\[
F(\tau,\upsilon)=\tau\upsilon+c_1\tau+c_2\upsilon.
\]

The coefficient of \(\tau\upsilon\) is exactly one because that selected bond belongs to E. For any pair law with the above probability lower bound,

\[
\begin{aligned}
\operatorname{Var}_\pi F
&=\min_c\sum_{\tau,\upsilon}
       \pi(\tau,\upsilon)(F-c)^2\\
&\ge \frac{e^{-22\beta}}4
      \min_c\sum_{\tau,\upsilon}(F-c)^2\\
&=e^{-22\beta}(1+c_1^2+c_2^2)
\ge e^{-22\beta}.
\end{aligned}
\tag{EF50}
\]

The induced matching prevents interactions between different selected pairs. Add their conditional variances and then use total variance. Uniformly for \(0\le s\le1\),

\[
\operatorname{Var}_{\mu_s}A_E
\ge \frac{e^{-22\beta}}{84}N.
\tag{EF51}
\]

This lower bound is a local finite-energy estimate. It does not use critical long-distance correlations.

### 9.2 Both relative entropies have surface order

Let
\(\psi(s)=\log E_{\mu_1}e^{-(1-s)\beta A_E}\).
Then \(\psi''(s)=\beta^2\operatorname{Var}_{\mu_s}A_E\). The two endpoint relative entropies are

\[
\begin{aligned}
D(\mu_1\|\mu_0)&=\int_0^1s\,\psi''(s)\,ds,\\
D(\mu_0\|\mu_1)&=\int_0^1(1-s)\psi''(s)\,ds.
\end{aligned}
\tag{EF52}
\]

Since \(|A_E|\le N\), the log likelihood ratios are at most \(2\beta N\). Equations (EF51)--(EF52) prove

\[
\boxed{
\frac{\beta^2e^{-22\beta}}{168}|E|
\le D(\mu_1\|\mu_0),\,D(\mu_0\|\mu_1)
\le 2\beta|E|.
}
\tag{EF53}
\]

The constants are deliberately crude; their strict positivity is what is needed.

For a fixed physical cube of side of order one, a lattice box of side \(L\asymp a^{-1}\) divided into cells of side m has

\[
|E|\asymp \frac{L^3}{m}
\asymp \frac{a^{-2}}{\ell}
\tag{EF54}
\]

grid-interface bonds, when \(L/m\) tends to infinity. If desired, cutting its outer boundary adds \(O(L^2)\) bonds and has the same or smaller order. Equation (EF53) applies to each such finite cut set.

The cost per microscopic site vanishes as \(1/m\); the entropy in a fixed physical box diverges. This is not a contradiction, and it does not by itself show a change in the limiting smooth field.

### 9.3 Why the generic entropy-ball criterion does not pay for this cut

For the exact cut law \(\nu=\mu_0\) relative to the original \(\mu_1\), let
\(H_{\rm cut}=D(\mu_0\|\mu_1)\).
The elementary bound \(P(h)\le h\), obtained by bounding each finite-volume magnetic weight by \(e^{h|\Lambda|}\), implies

\[
b_a=P^{-1}(a^3)\ge a^3.
\tag{EF55}
\]

Consequently (EF53)--(EF54) give

\[
q_aH_{\rm cut}
\ge c\,b_a^2a^{-8}\ell^2
\ge c\,(\ell/a)^2
=c\,m^2.
\tag{EF56}
\]

Thus the sufficient criterion (EF47) cannot hold for a full mesoscopic grid cut with \(m\to\infty\). This rules out a particular proposed use of the entropy budget; it does not rule out a more source-sensitive cancellation or coupling.

Retaining higher polynomial moments can make the previously proved static residual much smaller. The degree-k residual variance scale from replica-geometry.md is
\(b_a^2a^{-5}\ell^{2k+4}\). Multiplying it by the cut entropy gives

\[
C b_a^2a^{-7}\ell^{2k+3}
\le C a^{-5/2}\ell^{2k+3},
\tag{EF57}
\]

which can vanish for sufficiently large fixed k. However, that estimate compares a field with the retained moments under each law. It does not compare the joint retained moment laws before and after cutting. Increasing k does not supply that missing comparison.

In contrast, the local heat-bath flow of Sections 3--8 preserves the exact zero-source state, and therefore incurs no zero-source cut cost. It controls source information lost by replacing conditional source fibers by conditional zero-source fibers.

## 10. What is now paid, and what remains open

The concrete new mechanism consists of three compatible properties:

* The separator-only posterior is an exact product of finite Ising systems. Its heat-bath kernels are local, source-independent and exactly nested.
* Original FKG plus the original infrared bound control their averaged conditional source variance by v, a factor m below the deterministic ceiling q. The original pressure envelope converts this into signed, source-ball-uniform endpoint entropy and Fisher bounds.
* The forward entropy lost in any nested sequence telescopes to the terminal loss. A generic relative-entropy ball around the original law is also invariant under the flow, with the terminal smooth-observable coupling estimate (EF46).

The source-only conclusion remains narrower than a complete constructive renormalization scheme. The retained separator law in (EF16) can still have large surface interactions, and its exact source insertion in (EF17) is generally nonlinear. No uniform small-potential class, mixing estimate for the separator law, or computable approximation to its critical macroscopic distribution has been supplied. In particular, the nonzero-tangent and conformal-limit parts of the original target remain open.

The cut-entropy lower bound identifies one genuine reason that an ordinary zero-source relative-entropy comparison with independent cells is too expensive for the separator-only criterion. It must not be confused with the field-dependent boundary cancellation pursued in bond-response.md, or with the one-step checkerboard ultraviolet analysis in [checkerboard-noise.md](checkerboard-noise.md).

The concurrent session-1 note [retained-response-06.md at e6ef4ca](https://github.com/TheorySwampland/ising-model-cache/blob/e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-06.md) studies the separate issue of microscopic separator information and moment-conditioned reconstruction. It is contextual related work, not a premise of any proof above. The present information statements always specify the smooth source parameter, and do not assert microscopic independence of separator and interior configurations.

All new inequalities in this note have been derived above from the actual-model inputs. No weak-graph infrared estimate, boundary-uniform critical clustering, or pressure noncollapse has been assumed.
