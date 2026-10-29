# Magnetic and thermal sources with exact energy marks

Date: 2026-10-28 (America/Los_Angeles). Fifth continuation, from `main@1f531937af2adc23b6327716f3c21a77b242da7f`, following this unit's publication `118651f2bd7416932da190389cb9a93557bf682c`. The complete unit ENTRY and root guide were read. This is a forward author derivation using SC1--SC76 and the new analytic-kernel theorem AE-A as supplied inputs, without an independent review of those results.

## 1. Result

The physical thermal variables need not be put into the high-precision quantization mesh. Retain the three directional internal bond sums and the three outgoing face bond sums exactly. They have polynomially many integer values, so their total extra information is `O(log L)` per block. Conditional on these sums and the raw collars, only the scalar magnetization kernel needs analytic compression.

This gives one source-independent record and decoder for a complete magnetic/anisotropic-temperature family in a finite physical window. For every thermal parameter and every magnetic source in the constructed interval, the relative partition error is at most `N epsilon` and each full normalized joint KL error is at most `3 N epsilon`. At zero magnetic source the **entire thermal partition function and thermal-record law are exact**, for every finite thermal parameter: all thermal weights are measurable in the retained integer marks.

To pay the expected record cost under an actual thermal tilt, this note proves an original-model Laplace bound in the physical window

\[
\delta\beta_{x,k}=R^{-2}g_k(x/R),
\qquad \max_k\|g_k\|_\infty\le u_*,
\tag{MT1}
\]

where `u_*>0` is a fixed sufficiently small constant. The energy is centered at its original critical mean. The proof uses the zero-field Wick upper bound for positive bond sources, a Gaussian quadratic determinant, and a separate cooling argument for negative bond sources. It never invokes ferromagnetic inequalities after conditioning on energy values or Gaussian observations.

Combined with normalized magnetic sources, this gives a uniform actual Laplace budget. With `K=L^4` and `epsilon=L^{-alpha}`, the analytic code therefore has expected information `O_alpha(log^2 L)` per block under both the actual and approximate normalized source laws. The exact energy marks do not change that order.

The resulting four-coordinate observation consists of Gaussian-smoothed magnetization and the three Gaussian-smoothed directional outgoing energies. Its energy coordinates have an exact additive block map. Smooth thermal-profile freezing costs `O(L/R)` in every fixed original-law moment; their extra macroscopic Gaussian noise costs `O(sqrt(L/R))`. Thus the joint source approximation fits the existing magnetic field window. The complete correlated record prior remains uncontrolled as an interaction. The normalization `R^2` is an infrared-safe thermal scale, not an identified energy variance, critical dimension, or thermal eigenvalue.

## 2. A centered thermal Laplace budget on the original Ising model

Let `mu` be the prescribed zero-field critical free state. For a finite set of vertices `Lambda`, write

\[
G_\Lambda=(E_\mu\sigma_x\sigma_y)_{x,y\in\Lambda}.
\tag{MT2}
\]

This matrix is positive semidefinite, has nonnegative entries and diagonal one. Let `a_e` be real weights on finitely many original nearest-neighbor edges with endpoints in `Lambda`. Define

\[
E_a=\sum_{e=\{x,y\}}a_e\sigma_x\sigma_y,
\qquad T_a=E_a-E_\mu E_a,
\qquad A_{xy}=a_{\{x,y\}}/2,\quad A_{xx}=0.
\tag{MT3}
\]

Thus `E_a=sigma^T A sigma`. For now suppose `a_e>=0`, and put

\[
B=G_\Lambda^{1/2}AG_\Lambda^{1/2},\qquad
\rho=\|B\|_{\rm op},\qquad v=\operatorname{Tr}(B^2).
\tag{MT4}
\]

The matrix `B` need not be positive semidefinite. Its operator norm in this note is the absolute spectral norm.

### 2.1. Positive bond sources

The dimension-independent Ising Gaussian/Wick upper inequality is

\[
E_\mu\prod_{j=1}^{2n}\sigma_{x_j}
\le\sum_{\pi\text{ pairing}}\prod_{\{i,j\}\in\pi}G(x_i,x_j).
\tag{MT5}
\]

The first inequality in Aizenman--Duminil-Copin (6.44) records this standard random-current result. A direct induction uses the switching identity
`G(x_1,x_j) S(A minus {x_1,x_j})/S(A)=P^(A,empty)(x_1 connected to x_j)` for distinct sites: the current component containing `x_1` contains another source, so the sum of these connection probabilities is at least one. Iterate the resulting pairing bound. Repeated sites follow by removing a repeated pair on the Ising side and retaining on the Gaussian side the nonnegative sub-sum pairing those two copies; `G(x,x)=1`.

Let `z` be a centered Gaussian vector of covariance `G_Lambda`. Expanding `E_a^n` has nonnegative coefficients, so MT5 gives

\[
E_\mu E_a^n\le E(z^{\mathsf T}Az)^n,\qquad n\ge0.
\tag{MT6}
\]

The first moments are equal to `Tr(AG_Lambda)`. For `t>=0` with `2t rho<1`, summing the absolutely convergent series and then subtracting this equal first moment yields

\[
\begin{split}
\log E_\mu e^{tT_a}
&\le -t\operatorname{Tr}B-\tfrac12\log\det(I-2tB)\\
&=\sum_{n\ge2}\frac{2^{n-1}t^n}{n}\operatorname{Tr}(B^n)\\
&\le\frac{t^2v}{1-2t\rho}.
\end{split}
\tag{MT7}
\]

For the last line use `abs(Tr B^n)<=rho^{n-2} Tr B^2` and `2/n<=1`. The equality of the first moments is essential. Without centering, the order-`R` deterministic energy contribution at scale MT1 would remain in the Laplace bound.

### 2.2. Negative bond sources

There is no termwise positive-coefficient argument for a negative thermal source. Instead follow the genuine ferromagnetic cooling path with couplings `J_e(s)=beta_c-s a_e`. Assume `t ||a||_infty<=beta_c`. Write `G_s` for its zero-field spin correlations. The four-point Lebowitz inequality and GKS give

\[
\begin{split}
\operatorname{Cov}_s(\sigma_x\sigma_y,\sigma_u\sigma_v)
&\le G_s(x,u)G_s(y,v)+G_s(x,v)G_s(y,u),\\
0\le G_s(x,y)&\le G_0(x,y).
\end{split}
\tag{MT8}
\]

Since the coefficients `a_e` are nonnegative, it follows that

\[
\operatorname{Var}_s(E_a)\le2\operatorname{Tr}(AG_\Lambda AG_\Lambda)=2v.
\tag{MT9}
\]

The log-MGF `F(t)=log E_mu exp(-t T_a)` has `F(0)=F'(0)=0` and `F''(s)=Var_s(E_a)`. Hence

\[
\log E_\mu e^{-tT_a}\le t^2v,
\qquad 0\le t\|a\|_\infty\le\beta_c.
\tag{MT10}
\]

These statements can first be proved in finite free boxes. Since the source has finite support and is bounded at fixed `Lambda`, taking the boxes to infinity preserves both their tilted laws and the estimates. No infinite-volume differentiation beyond this bounded finite-source passage is needed.

### 2.3. Signed spatial and directional thermal profiles

For signed weights write `a=a^+-a^-`, and form `rho_+,rho_-,v_+,v_-` as in MT4. Hölder applied to the two centered positive-edge sums, followed by MT7 and MT10, gives

\[
\boxed{
\log E_\mu e^{qT_a}
\le\frac{2q^2(v_++v_-)}{1-4|q|\rho_*},\qquad
\rho_*:=\max(\rho_+,\rho_-),}
\tag{MT11}
\]

provided `4|q| rho_*<1` and `2|q| ||a||_infty<=beta_c`. For `q<0`, interchange the two parts. In particular this is a two-sided bound on signed physical thermal sources, proved from the unchanged zero-field model.

## 3. The explicit three-dimensional thermal window

Suppose all source endpoints lie in a cube of side at most a fixed multiple of `R`, with `R>=2`. The original pointwise infrared bound gives a constant `C_IR` such that

\[
\|G_\Lambda\|_{\rm op}\le C_{\rm IR}R^2,
\qquad
\operatorname{Tr}(G_\Lambda^2)\le C_{\rm IR}R^4.
\tag{MT12}
\]

The first estimate follows by summing `C/(1+|x-y|)` over a three-dimensional cube. For the second, square this pointwise bound and sum: each site's squared-correlation row costs `O(R)`, and there are `O(R^3)` sites.

Each matrix `A^+` or `A^-` has row sum at most `3 ||a||_infty`, so

\[
\rho_*\le3C_{\rm IR}\|a\|_\infty R^2,
\qquad
v_++v_-\le18C_{\rm IR}\|a\|_\infty^2R^4.
\tag{MT13}
\]

For completeness, the Hilbert--Schmidt estimate used here is
`Tr(G^{1/2}AG^{1/2})^2 <= ||A||_op^2 Tr(G^2)`. In an eigenbasis of `G`, bound `lambda_i lambda_j` by `(lambda_i^2+lambda_j^2)/2`, and then use the row square sums of the symmetric matrix `A`.

Set

\[
u_0=\min\{(24C_{\rm IR})^{-1},\beta_c/2\}.
\tag{MT14}
\]

Whenever `|q| ||a||_infty R^2<=u_0`, MT11--MT13 imply

\[
\boxed{
\log E_\mu e^{qT_a}
\le72C_{\rm IR}q^2\|a\|_\infty^2R^4.}
\tag{MT15}
\]

Thus any signed directional thermal profile `a_{x,k}=R^{-2}g_k(x/R)` has a uniform centered exponential-moment neighborhood whose radius depends only on `max_k ||g_k||_infty` and its fixed macroscopic support. In particular,

\[
\|T_a\|_{L^p(\mu)}\le C_p\|a\|_\infty R^2
\tag{MT16}
\]

for every fixed `p>=1`. One obtains this by applying MT15 to `T_a/(||a||_infty R^2)` at the two fixed values `q=+u_0` and `q=-u_0` and integrating the resulting exponential tail. This is not a claim of an all-real-parameter sub-Gaussian thermal bound.

Let `S` be a centered actual-variance-normalized magnetic profile in the same physical window, with original DSS bound `E exp(qS)<=exp(q^2 F^2/2)`. If `||a||_infty R^2<=u_0/4`, then

\[
\begin{split}
E_\mu e^{2(S+T_a)}
&\le(Ee^{4S})^{1/2}(Ee^{4T_a})^{1/2}\\
&\le\exp\{4F^2+576C_{\rm IR}\|a\|_\infty^2R^4\},\\
E_\mu e^{S+T_a}&\ge1.
\end{split}
\tag{MT17}
\]

Both `S` and `T_a` are centered under the original law, so the last line is Jensen. Therefore the actual normalized magnetothermal source has the uniformly paid Laplace ratio

\[
\mathcal A_{S+T_a}
=\frac{Ee^{2(S+T_a)}}{(Ee^{S+T_a})^2}
\le C_{F,u_0}.
\tag{MT18}
\]

For finite source families choose their parameter box strictly inside this thermal amplitude bound, leaving room for doubled sources and small additional output probes. The magnetic parameter box can be any fixed compact box. The constants depend on these declared boxes.

## 4. Exact integer energy marks and the conditional scalar law

Use disjoint `L`-cubes `B_i`, `L>=2`. Their raw inner boundary spins are `xi_i`; there are `a_L=6L^2-12L+8` such spins. For each coordinate direction `k`, define

\[
\begin{split}
E_{i,k}&=\sum_{\substack{x\in B_i\\x+e_k\in B_i}}\sigma_x\sigma_{x+e_k},\\
F_{i,k}&=\sum_{\substack{x\in B_i\\x+e_k\notin B_i}}\sigma_x\sigma_{x+e_k},\\
Q_{i,k}&=E_{i,k}+F_{i,k}
=\sum_{x\in B_i}\sigma_x\sigma_{x+e_k}.
\end{split}
\tag{MT19}
\]

Every crossing bond is assigned once, to its block containing the tail `x`. Outgoing faces meeting an unobserved neighboring block are still included when the source or output calls for them. Their actual `F` values are retained, so these exterior bonds are not discarded. The local raw boundary and internal energies determine the interior fiber; an outgoing face sum involves only boundary and exterior spins and imposes no additional condition on that interior.

Let

\[
\gamma_k=E_\mu\sigma_0\sigma_{e_k},\qquad
E_\mu E_{i,k}=L^2(L-1)\gamma_k,\quad
E_\mu F_{i,k}=L^2\gamma_k,\quad
E_\mu Q_{i,k}=L^3\gamma_k.
\tag{MT20}
\]

The centering constants always refer to the original critical state, including after a source is applied.

For a finite set `I` of observed blocks, let `r` be the complete record of their raw boundaries, their internal directional energies, and all their outgoing directional face sums. Write `nu` for its actual zero-source joint law. Conditional on `r`, the interiors of different blocks are independent: the collars separate them, and fixing each block's internal energies then imposes separate constraints on those already independent interiors. The face sums are functions of the collars and of spins outside the interiors, so they do not change this factorization.

Set `X_i=M_i/v_L`, where `v_L=sqrt(V(L))` retains the original critical variance normalization, and define

\[
p_{\xi_i,e_i}=\mathcal L_\mu(X_i\mid\xi_i,E_{i,1}=e_{i,1},E_{i,2}=e_{i,2},E_{i,3}=e_{i,3}).
\tag{MT21}
\]

This is the conditional scalar law given the full record. The bare internal nearest-neighbor action is constant on each specified directional-energy fiber. Consequently its counting decoder is independent of the anisotropic temperature parameters; the normalization `v_L` is held fixed as a coordinate choice. No ferromagnetic correlation estimate is applied to the constrained law MT21.

Define the source-independent conditional budget

\[
K_i(\xi_i,e_i)=E[e^{X_i^2/8}\mid\xi_i,e_i].
\tag{MT22}
\]

The original magnetic bound supplies

\[
E_\nu K_i=E_\mu e^{X_i^2/8}\le2/\sqrt3=:C_*.
\tag{MT23}
\]

Apply Theorem AE-A to MT21 on `K_i<=K`. Store its good code; on `K_i>K`, retain the raw `xi_i` and use the exact conditional law MT21. Store all six integers `(E_{i,k},F_{i,k})` on both branches. Denote the resulting complete local record by `C_i`, and its scalar latent decoder by `widehat p_{C_i}`. The temperature parameters and actual magnetic source values do not enter this code selection.

The integer marks cost at most

\[
b_L=3\log(2L^3+1)+3\log(2L^2+1)=O(\log L).
\tag{MT24}
\]

The complete record map uses each block and its nearest outgoing faces. Its full joint law `nu_C` is retained, including all hard compatibility conditions between these marks and the codes.

## 5. Source-uniform kernels and the full physical parameter sheet

For a positive magnetic observation noise `tau_M`, let

\[
u_{r_i}(h,y)=\int e^{hx}\varphi_{\tau_M}(y-x)p_{\xi_i,e_i}(dx),
\qquad m_{r_i}(h)=\int e^{hx}p_{\xi_i,e_i}(dx),
\tag{MT25}
\]

and define the corresponding hatted quantities from `widehat p`. AE-A and the exact bad branch give, for every feasible raw record and every `|h|<=H`,

\[
\left|\log\frac{\widehat m_{C_i}(h)}{m_{r_i}(h)}\right|\le\epsilon,
\qquad
D(q_{r_i,h}\Vert\widehat q_{C_i,h}),\ 
D(\widehat q_{C_i,h}\Vert q_{r_i,h})\le\epsilon.
\tag{MT26}
\]

Take the physical thermal source

\[
T_\theta(r)=\sum_{i\in I}\sum_{k=1}^3\theta_{i,k}(Q_{i,k}-L^3\gamma_k).
\tag{MT27}
\]

More generally the internal and face terms can have separately prescribed coefficients, since both are retained. Equal coefficients for every internal and crossing bond of a direction give the ordinary anisotropic temperature sheet. Centering changes only its deterministic partition factor; its physical couplings really are `beta_c+theta` on the selected edges.

For every finite `theta`, the exact and approximate unnormalized joint source laws lifted to the same raw-record space are

\[
\begin{split}
P_{h,\theta}^{\rm un}(dr,dy)
 &=\nu(dr)e^{T_\theta(r)}\prod_{i\in I}u_{r_i}(h_i,y_i)dy_i,\\
\widehat P_{h,\theta}^{\rm un}(dr,dy)
 &=\nu(dr)e^{T_\theta(r)}\prod_{i\in I}\widehat u_{C_i(r)}(h_i,y_i)dy_i.
\end{split}
\tag{MT28}
\]

This source is applied to the latent physical variables before adding Gaussian noise. It is not an uncorrected exponential tilt of the observed Gaussian vector.

Let `Z_{h,theta}` and `widehat Z_{h,theta}` be the masses and normalize MT28. The common positive thermal factor cancels from the pointwise normalizer comparison. The exact SC/AE composition then gives

\[
\boxed{
\begin{split}
\left|\log\frac{\widehat Z_{h,\theta}}{Z_{h,\theta}}\right|&\le N\epsilon,\\
D(P_{h,\theta}\Vert\widehat P_{h,\theta})&\le3N\epsilon,\\
D(\widehat P_{h,\theta}\Vert P_{h,\theta})&\le3N\epsilon,
\qquad |h_i|\le H.
\end{split}}
\tag{MT29}
\]

These bounds hold for every finite thermal parameter, not only in MT1. The restricted thermal window enters the averaged information and moment budgets, not this pointwise source-kernel calculation.

Because the thermal source is measurable in `C`, the actual and approximate normalized sourced code priors are precisely

\[
\begin{split}
\nu^C_{h,\theta}(dc)
 &=\frac{\nu_C(dc)e^{T_\theta(c)}}{Z_{h,\theta}}
 E_\nu\!\left[\prod_i m_{r_i}(h_i)\,\middle|\,C=c\right],\\
\widehat\nu^C_{h,\theta}(dc)
 &=\frac{\nu_C(dc)e^{T_\theta(c)}\prod_i\widehat m_{c_i}(h_i)}{\widehat Z_{h,\theta}}.
\end{split}
\tag{MT30}
\]

The conditional expectation in the first line need not factor. Both laws include their actual normalization and the full correlated zero-source prior.

At `h=0`, each original and decoded scalar mass is exactly one. Hence

\[
\boxed{
\widehat Z_{0,\theta}=Z_{0,\theta},\qquad
\widehat\nu^C_{0,\theta}=\nu^C_{0,\theta}
=\frac{e^{T_\theta}\nu_C}{\nu_C(e^{T_\theta})}.}
\tag{MT31}
\]

Thus the complete pure-thermal partition function, all directional energy-mark distributions, and every thermal response obtained from them are exact. The magnetic Gaussian emissions are still approximated; their two joint KL errors at pure thermal source improve to `N epsilon`. These statements do not remove or make local the correlated prior `nu_C`.

## 6. Expected information under genuine magnetothermal tilts

The finite good-code alphabet from AE-A, MT23, and the exact bad branch give

\[
H_\mu(C_i)
\le b_L+\log2+C\log^2(eK/\epsilon)
 +\frac{C_*}{K}a_L\log2.
\tag{MT32}
\]

For an actual normalized source `W=S+T_theta`, define
`A_W=E exp(2W)/(E exp W)^2`. Cauchy--Schwarz, applied to the unchanged event in MT22, gives

\[
H_{P_W}(C_i)
\le b_L+\log2+C\log^2(eK/\epsilon)
 +\sqrt{A_WC_*/K}\,a_L\log2.
\tag{MT33}
\]

For the finite normalized magnetic and thermal profile boxes of MT17--MT18, `A_W` is uniformly bounded in `R,L`. Consequently, for every fixed `alpha>0`,

\[
K=\max(2,L^4),\qquad \epsilon=L^{-\alpha}
\quad\Longrightarrow\quad
H_{P_W}(C_i)=O_\alpha(\log^2 L).
\tag{MT34}
\]

The same order holds for the zero-source law. The approximate sourced raw-record density differs from the actual one by a ratio between `exp(-2N epsilon)` and `exp(2N epsilon)`, by the MT29 normalization proof. Therefore MT34 also holds under the approximate sourced code law whenever `N epsilon` is bounded.

This is an expected-information statement. The rare branch retains an area-size worst-case alphabet. The integer energy marks are included in the information count; fresh randomness used by the decoder is not a stored record.

## 7. A four-coordinate Gaussian observation

Fix positive Gaussian noise standard deviations `tau_M,tau_1,tau_2,tau_3`, and define the original coordinates

\[
\begin{split}
Y^M_{L,i}&=M_i/v_L+\tau_M Z_i^M,\\
Y^{E,k}_{L,i}&=(Q_{i,k}-L^3\gamma_k)/L^2+\tau_k Z_i^k,
\qquad k=1,2,3.
\end{split}
\tag{MT35}
\]

All Gaussian variables are independent of one another and of the spins. The approximate observation uses the decoded scalar latent variable for `Y^M` and the **same retained energy marks** for the thermal means in MT35, then adds independent Gaussians with the same variances.

Appending these energy-observation kernels is a common Markov kernel on the retained record. It leaves MT29 valid for the full four-coordinate output, jointly with the record. At pure thermal source the entire thermal output law is exactly the original one, by MT31.

For a finite collection of normalized macroscopic magnetic and energy probes, write

\[
\begin{split}
U^M_{R,L}(f)&=\frac{v_L}{v_R}\sum_i f(c_i/R)Y^M_{L,i},\\
U^E_{R,L}(g)&=\frac{L^2}{R^2}\sum_i\sum_{k=1}^3 g_k(c_i/R)Y^{E,k}_{L,i}.
\end{split}
\tag{MT36}
\]

The physical source acting on the corresponding latent variables is exactly

\[
W_{R,L}(f,g)
=\frac1{v_R}\sum_i f(c_i/R)M_i
 +\frac1{R^2}\sum_{i,k}g_k(c_i/R)(Q_{i,k}-L^3\gamma_k),
\tag{MT37}
\]

where `gamma_k` is the original critical constant in MT20 and `g_k(u)` is a thermal test profile. The centering is fixed across the whole source family.

In MT37 the magnetic scalar source coefficient for block `i` is `(v_L/v_R)f(c_i/R)`, and the original bond coefficient is `R^{-2}g_k(c_i/R)`. Thus the original-source budget MT18 applies. The code's magnetic source interval is chosen once large enough for the source family and the additional finite probes used below.

### 7.1. Uniform moments under the approximate sourced law are paid

For any fixed additional output probe linear combination, adding its exponential to the observation changes the latent magnetic and thermal sources by their corresponding coefficients and multiplies the partition ratio by the known Gaussian noise factor. Explicitly,

\[
E_{P_W}e^{V(Y)}
=e^{\operatorname{Var}(V(Z_{\rm obs}))/2}\frac{Z_{W+V_{\rm latent}}}{Z_W},
\qquad
E_{\widehat P_W}e^{V(\widehat Y)}
=e^{\operatorname{Var}(V(Z_{\rm obs}))/2}
\frac{\widehat Z_{W+V_{\rm latent}}}{\widehat Z_W}.
\tag{MT38}
\]

Choose the finite probe coefficients in a small fixed neighborhood so that the enlarged thermal amplitude remains within MT17 and the magnetic coefficients remain in the constructed interval. MT18 and MT29 bound both ratios uniformly when `N epsilon<=1`. The original and approximate macroscopic probe vectors therefore have uniform exponential moments in a neighborhood of zero and, in particular, all fixed polynomial moments. The Gaussian factors are uniformly bounded: magnetic probe noise has variance at most a constant times `tau_M^2`, and thermal probe noise has variance `O(L/R)` as computed below.

For a fixed polynomial `F` in this normalized macroscopic vector, the uniform second moment of `F` and the Hellinger consequence of MT29 yield

\[
\boxed{
\left|E_{P_W}F(U)-E_{\widehat P_W}F(\widehat U)\right|
\le C_F\sqrt{N\epsilon}.}
\tag{MT39}
\]

Indeed, write `p-q=(sqrt p-sqrt q)(sqrt p+sqrt q)` and apply Cauchy--Schwarz. The second factor costs at most `sqrt(2(E_P F^2+E_Q F^2))`, while the squared Hellinger distance is at most `D(P||Q)<=3N epsilon`. This argument supplies the required moment control explicitly; it does not infer moments from small KL alone and does not require a latent Wasserstein coupling for the analytic quadrature.

The same reasoning applies to any fixed polynomial in finitely many normalized centered thermal record sums and normalized magnetic outputs, and hence to each fixed mixed magnetic/thermal response order on a parameter box with the stated margin. Unscaled records and derivatives with respect to bare temperature carry their actual normalization factors, including powers of `R^2`; no scale-free bound on those unscaled quantities is asserted.

## 8. Smooth physical profiles and the Gaussian energy-noise budget

Define the original centered energy field at the guaranteed normalization by

\[
\mathcal E_R(g)
=\frac1{R^2}\sum_{x,k}g_k((x+e_k/2)/R)
       (\sigma_x\sigma_{x+e_k}-\gamma_k).
\tag{MT40}
\]

Suppose the profiles are smooth and compactly supported in a fixed macroscopic window. The block-frozen latent energy probe uses `g_k(c_i/R)` on every bond with tail in `B_i`; all outgoing bonds are present by MT19. The coefficient discrepancy has sup norm at most `C_g L/R^3`. Its support has `O(R^3)` edges. MT16 therefore gives

\[
\boxed{
\|\mathcal E_R(g)-\mathcal E^{\rm step}_{R,L}(g)\|_{L^p(\mu)}
\le C_{p,g}L/R.}
\tag{MT41}
\]

At order two this also follows directly from MT8 at the original field and the infrared covariance sum. MT15 supplies the higher fixed moments without assuming any unproved thermal exponent.

The Gaussian remainder of the energy observation in MT36 is independent of the complete spin field. Its variance is

\[
\frac{L^4}{R^4}\sum_{i,k}\tau_k^2g_k(c_i/R)^2
\le C_{g,\tau}\frac LR.
\tag{MT42}
\]

It follows that

\[
\|U^E_{R,L}(g)-\mathcal E_R(g)\|_{L^p}
\le C_{p,g,\tau}\left[L/R+\sqrt{L/R}\right].
\tag{MT43}
\]

For magnetic probes the already proved FE estimate remains

\[
\|U^M_{R,L}(f)-\Xi_R(f)\|_{L^p}
\le C_{p,f}\left[L/R+\sqrt{\kappa_{R,L,\tau_M}}\right],
\quad
\kappa_{R,L,\tau_M}
=\tau_M^2(R/L)^3V(L)/V(R).
\tag{MT44}
\]

Both MT41 and the magnetic step-source error are original-law bounds. Under a common actual magnetothermal tilt, Hölder and MT18 transfer them to the normalized source law. Replacing the step source itself by the smooth physical source is also paid: its difference has every fixed `L^p` norm `O(L/R)`, and both sources have uniform exponential envelopes on the enlarged parameter box. The inequality `|e^x-e^y|<=|x-y|(e^x+e^y)` therefore controls their normalizers and each fixed polynomially weighted source expectation.

Combining this source replacement, MT39, MT43, and MT44 gives, uniformly on the fixed source box, a full physical magnetothermal polynomial-probe error bounded by

\[
\boxed{
C\left[\sqrt{N\epsilon}+L/R+
       \sqrt{\kappa_{R,L,\tau_M}}+\sqrt{L/R}\right].}
\tag{MT45}
\]

Here the decoded model uses the naturally tilted marked prior in MT30, while the comparison model uses the actual original smooth magnetic and bond-energy sources. No independent replacement prior appears.

## 9. Exact joint Gaussian block composition

The outgoing convention makes each directional energy additive without omitting cross-child bonds:

\[
Q_{bL,z,k}=\sum_{i\subset B_{bL,z}}Q_{L,i,k}.
\tag{MT46}
\]

The critical centering constants are additive as well. Let
`nu_M=b^3 V(L)/V(bL)` be the existing magnetic inherited-noise fraction. Then the four-coordinate observation has the exact local Gaussian block map

\[
\begin{split}
Y^M_{bL,z}
&=\frac{v_L}{v_{bL}}\sum_{i\subset B_{bL,z}}Y^M_{L,i}
  +\tau_M\sqrt{1-\nu_M}\,Z'_z{}^M,\\
Y^{E,k}_{bL,z}
&=b^{-2}\sum_{i\subset B_{bL,z}}Y^{E,k}_{L,i}
  +\tau_k\sqrt{1-b^{-1}}\,Z'_z{}^k.
\end{split}
\tag{MT47}
\]

All new noises are independent. The magnetic formula is GF's map. In each energy coordinate the inherited Gaussian variance is `b^3 b^{-4} tau_k^2=tau_k^2/b`; the added variance completes it to `tau_k^2`. Since MT46 is an identity of spin functions, MT47 holds for all joint finite-window laws and under every finite physical spin tilt with the corresponding exact source pullback. It does not assume Gaussian latent energies.

In vector notation let `Sigma=diag(tau_M^2,tau_1^2,tau_2^2,tau_3^2)` per observed block, and let `A` denote the linear part of MT47. The added noise covariance is `Sigma_coarse-A Sigma_fine A^T`, which is nonnegative by GF's bound on `nu_M` and `b>=2`. A coarse latent source pulls back to `A^T h`. For the energy coordinate this is exactly `h/b^2`, corresponding to the same bare physical bond source after division by `L^2`.

The Gaussian-corrected source metric extends with this explicit covariance as

\[
\mathcal H_{\Sigma,h}(P,\widehat P)^2
=e^{-h^{\mathsf T}\Sigma h/2}
 \int e^{h\cdot y}(\sqrt p-\sqrt{\widehat p})^2\,dy.
\tag{MT48}
\]

The matrix-covariance formulation in [noise-adapted-source-renormalization.md](noise-adapted-source-renormalization.md), NR33--NR35, also records the complete-action integral for this interface. The GT proof applies directly to the identity
`Sigma_coarse=A Sigma_fine A^T+Sigma_added`: Gaussian completion of the square supplies the corresponding source translation, and conditional Jensen contracts the unnormalized Hellinger integral. For any finite composition with total linear map `A_j`,

\[
\mathcal H_{\Sigma,h}(\mathcal R^jP,\mathcal R^j\widehat P)
\le\mathcal H_{\Sigma,A_j^{\mathsf T}h}(P,\widehat P)
\le\sqrt{6M N\epsilon},
\tag{MT49}
\]

whenever the fine window includes the full preimage, the pulled-back magnetic sources lie in the constructed code interval, and the centered physical magnetothermal partition masses are bounded by `M`. MT17 supplies such a bound on the declared thermal source box. The normalization and full-source KL calculation used for the last inequality is the same as SC74--SC76, now with the exact energy marks included.

The numerical coefficient `b^{-2}` in MT47 comes from the chosen normalization of the energy sum. It is not an eigenvalue of a constructed critical action map and does not determine a thermal scaling dimension.

## 10. An information and physical-scale regime

Let `N` be of order `(R/L)^3` in the observed physical window. With the choices in MT34,

\[
N\epsilon\asymp R^3/L^{3+\alpha},\qquad
H_W(C_I)\le\sum_{i\in I}H_W(C_i)
=O_\alpha\big((R/L)^3\log^2L\big).
\tag{MT50}
\]

Both entropy bounds apply to the actual and approximate normalized magnetothermal source families, because the original thermal Laplace budget has been proved. They do not require independence of the records.

The existing variance bounds give `kappa<=C tau_M^2 L^2/R^{4/3}`. Consequently any fixed `0<ell<2/3`, with `L` of order `R^ell` and `alpha>3/ell-3`, makes every error in MT45 vanish. The energy noise and energy profile-freezing error need only `L/R->0`, so they impose no extra restriction on this magnetic window.

In particular the useful AE near-endpoint schedule remains valid with the exact thermal marks:

\[
L\asymp R^{2/3}/\log R,\qquad \alpha>3/2,
\qquad H_W(C_I)=O(R\log^5R),
\qquad N\epsilon\longrightarrow0.
\tag{MT51}
\]

These integer formulas can be taken along compatible divisible scales; a fixed compact support changes constants only. The statement concerns finitely many compactly supported physical probes, their natural source laws and all fixed mixed polynomial responses. It does not on its own assert whole-space distributional tightness of the thermal coordinate or a nonzero thermal limit.

## 11. The precise remaining limitations

The pure-thermal exactness in MT31 is a source-sufficiency statement with a retained correlated prior, not a local-action theorem. The prior `nu_C` now includes the magnetic code and exact directional energies and face sums. No complete interaction norm, locality estimate, or contraction of that prior has been proved. Every latent original spin variable which was integrated out appears through this prior or the explicitly controlled conditional kernel; none has been silently declared independent.

The uniform thermal information regime is MT1 with a small fixed coefficient box. The all-parameter source identity MT31 and mixed pointwise bounds MT29 do not imply a uniformly small bad-record probability at a fixed nonzero change of bare temperature as `R` grows.

Nor does the determinant argument establish actual-energy variance normalization. For nonnegative weights there is an exact decomposition

\[
2\operatorname{Tr}(AG_\Lambda AG_\Lambda)
 -\operatorname{Var}_\mu(E_a)
=-\sum_{e=\{x,y\},f=\{u,v\}}a_ea_f\,
 U_4(x,y,u,v)\ge0.
\tag{MT52}
\]

The covariance identity and the nonpositive four-point Ursell function prove this formula. Thus the Gaussian quadratic proxy can exceed the actual thermal variance by a nonnegative integrated fourth-cumulant deficit. The present inputs do not bound that deficit away from the proxy or prove proxy/variance comparability. Replacing `R^2` by the actual thermal standard deviation would require an additional exponential-moment estimate at that scale; it is not supplied by MT8 or by a bounded second moment alone.

There is no claim of a nonzero limiting energy variance, a thermal critical exponent, a critical temperature shift under this approximate action, or the original joint non-Gaussian conformal-limit proposition. The new result is a complete magnetic/thermal finite-source closure with subarea actual expected information, and a proved physical regime where its total source and nonlinear-probe errors vanish.

## Inputs and derivation record

* [analytic-emission-compression.md](analytic-emission-compression.md), Theorem AE-A, AE26--AE32: the supplied analytic conditional Gaussian code and its positive latent decoder. Only its stated theorem and source/entropy interface were read here; its derivation was not independently reviewed.
* [conditional-emission-compression.md](conditional-emission-compression.md), SC1--SC76: exact source normalization with a common correlated prior, source-dependent record reweighting, entropy payment, and Gaussian-source transport.
* [physical-parameter-fibers.md](physical-parameter-fibers.md): exact directional bond statistics and crossing-bond reconstruction in the physical parameter sheet. The present extension retains these integer thermal statistics while compressing the conditional magnetic emission.
* [gaussian-field-equivalence.md](gaussian-field-equivalence.md) and [gaussian-block-renormalization.md](gaussian-block-renormalization.md): original DSS magnetic source bounds, the original field bridge, the actual variance bounds and the exact magnetic Gaussian block map.
* [gaussian-source-transport.md](gaussian-source-transport.md): the corrected source experiment and Hellinger contraction proof. MT47 specifies the four-coordinate covariance identity needed for its vector use.
* Aizenman and Duminil-Copin, [Marginal triviality of the scaling limits of critical 4D Ising and phi-four models](https://arxiv.org/html/1912.07973v4), equations (6.44), (3.11), and (1.23). The dimension-independent Gaussian upper inequality, the four-point sign, and the original infrared bound were read at the stated scope. The paper's four-dimensional triviality theorem is not imported into this three-dimensional problem.

The centered quadratic-source budget MT7--MT18, its exact-energy analytic-code interface, the mixed physical-source normalization, and the joint coordinate/field consequences are derived above. The underlying Wick, Lebowitz, GKS and infrared inequalities are credited standard inputs; no novelty claim is made for them.
