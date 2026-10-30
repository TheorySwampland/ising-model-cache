# Full one-parity stress reduction and its quantitative odd-vector boundary gate

Date: 2026-10-28 (America/Los_Angeles). Eighth exploration batch, starting from main 534333a2609094e7afb9df3a50a9d7817a4a6dd9. The unit entry and root guide were read in full. These are author-level exploratory derivations, without independent review or a claim of literature priority.

**Ninth-batch continuation.** [The Boolean chain-defect reduction](stress-vector-chain-defect.md)
replaces the enhanced $U_j$ by a paid spin derivative and one explicit
radius-two cubic/quintic polynomial, modulo 42 fixed original contacts.
[The FK-color estimate](stress-vector-color-reduction.md) removes its fifth
color in original linear magnetic-source pairings, leaving colors one and three;
the third has the separate susceptibility-deficit bound. [Retained-source
linearization](retained-source-linearization.md) instead pays the complete
induced-source replacement against the large tensor and score after retaining
the scalar pressure. These are distinct source interfaces, and neither proves
the remaining signed stress response.


**Tenth-batch continuation.** [The retained FK-color gate](fk-color-retained-source.md),
CB25, joins the exact polynomial vector reduction to the pressure-corrected
retained source and removes its fifth color in the magnetic experiment.
[Joint retained stress sources](joint-retained-stress-source.md) keeps
the additional conditional covariance and scalar response needed with
local-even sources. The signed tensor/low-color cancellation remains
the next estimate.

**Eleventh-batch continuation.** [The two-source current gate](two-source-current-stress.md),
CW32, expresses the full original two-magnetic-source residual through
signed current avoidance and an explicitly evaluated endpoint contact.
[The current-dipole note](stress-vector-current-dipole.md), CD32,
gives a separate averaged-parity tensor/three-difference formulation.
[The retained hierarchy](retained-stress-hierarchy.md) pays the finite
conditional source formulas at every fixed tensor multiplicity.
The new formulas preserve, rather than assume, the missing signed
cancellation.

## 1. Advance and remaining obligation

The [preceding stress projection][stress] removed only the degree-five conditional chaos from the original divergence residual. Here the complete conditional decomposition is carried down to degree one. Every degree at least two has magnetic-source response bounded by

$$
C b_a^2a^{-4}=O(a^{1/3}).
\tag{SL1}
$$

The retained part is identified explicitly as a score in the actual finite-range decimated Gibbs law, minus a specified tensor with only one parity of pairs replaced by conditional means. In the degree-one sector, the score centered on the integrated parity gives an exact discrete source divergence. The opposite-center score gives a fixed local odd vector $U_j$ with zero ordinary magnetic amplitude, together with a finite first-gradient contact whose scalar amplitude is denoted by $\omega$.

There is a factor $a^{-1}$ in front of $U_j$. Reflection symmetry and qualitative odd matching do not remove that factor. The [surface Poisson contact estimate][budget] instead gives a quantitative replacement of $U_j$ by its explicit cube-boundary predictor at radius proportional to $\sqrt{\log(1/a)}$. The derivative-enhanced replacement error is $a^{1/4-o(1)}$.

The resulting obligation is an explicit response identity for the retained core and this growing boundary predictor, with its contact target displayed in (SL28). The boundary response is not proved to vanish; nor is the retained core claimed to be tight. The calculation removes all higher conditional chaos and isolates the derivative-scale issue from unamplified fixed-local matching errors.

## 2. Fixed objects, sources, and the actual grids

Work in the prescribed zero-field critical nearest-neighbor free Ising state $\mu$. Put

$$
m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\qquad
q_x=1-m_x^2\ge q_*:=\operatorname{sech}^2(6\beta_c),\qquad
\xi_x=\sigma_x-m_x.
\tag{SL2}
$$

Fix one parity $I$, put $J=I^c$, and write $K_I=\mu[\,\cdot\mid\sigma_J]$. Conditional on $\sigma_J$, the spins in $I$ are independent with means $m_u$ and variances $q_u$. All projections below use this single choice of parity.

The inherited normalization and sources are

$$
\Phi_a(f)=b_a\sum_xf(ax)\sigma_x,\qquad
H_z=\sum_{\ell=1}^nz_\ell f_\ell,\qquad X_{a,z}=\Phi_a(H_z),
\qquad b_a^2\le C_Ma^{13/3}.
\tag{SL3}
$$

The last estimate is the boundary-load consequence adopted in [MT3a][moderate], under the same-mesh M0 premise $\mu[\Phi_a(\rho)^2]\le M$. The $f_\ell$ are fixed Schwartz tests. We use the inherited magnetic exponential envelope, fixed-local odd oscillation comparison, and qualitative masked odd matching [QM14--QM19][matching]. No spin scaling limit or numerical critical exponent is assumed.

Use the unchanged score, edge averaging, tensor, and strain from [B6.19--B6.24][transport] and [SP2--SP3][stress]:

$$
P_j(x)=\frac{\xi_x}{q_x}\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2,
\qquad
\bar v_{j,a}(y)=\frac{v_j(y+ae_j/2)+v_j(y-ae_j/2)}2,
$$
$$
\mathcal P_a^{\rm e}(v)=\frac1a\sum_{x,j}\bar v_{j,a}(ax)P_j(x),
\qquad
\mathcal R_a^0(v)=\mathcal P_a^{\rm e}(v)
-\mathcal T_a^0(\mathcal S_a(v)).
\tag{SL4}
$$

The raw tensor contraction has no extra $a^3$; it is a deterministic term plus $\sum_{\{u,w\}}c^h_{uw}\sigma_u\sigma_w$. Its coefficients are $-\beta_ch_{ii}(ax)/2$ on $\{x-e_i,x+e_i\}$, $+\beta_ch_{ij}$ on $\{x+e_i,x+e_j\}$, and $-\beta_ch_{ij}$ on $\{x,x+e_i+e_j\}$. The offdiagonal tests are sampled at the actual common plaquette center. Every pair has same-parity endpoints. The diagonal strain is the actual centered edge-to-vertex difference; the offdiagonal strain is the actual symmetric edge-to-plaquette difference.

Initially $v$ is compact and smooth. Every source estimate below is also uniform for $v_L(y)=\chi(y/L)v(y)$, $L\ge1$, when $v$ is a polynomial vector field of degree at most two. The cutoff radius $L$ is different from the lattice scale $a^{-1}$ and from the block radius used later.

## 3. The complete conditional chaos above degree one is paid

For a local spin function $F$, its unique multiaffine representation in the $I$ spins gives the exact conditional expansion

$$
F=\sum_{A\subset I}(K_I\partial_AF)\,\xi_A,\qquad
\xi_A=\prod_{u\in A}\xi_u,\qquad
\partial_uF=\frac{F(\sigma_u=1)-F(\sigma_u=-1)}2.
\tag{SL5}
$$

Only sites in the local support occur. Indeed, expand the multiaffine polynomial about the conditional means; its coefficient at $\xi_A$ is its derivative evaluated at those means, which is $K_I\partial_AF$. Each coefficient is $\sigma_J$ measurable. Distinct $\xi_A$ are conditionally orthogonal.

Define the retained, linear, and higher-degree sectors of the actual residual by

$$
\begin{aligned}
C_a^I(v)&=K_I\mathcal R_a^0(v),\\
L_a^I(v)&=\sum_{u\in I}\xi_uK_I\partial_u\mathcal R_a^0(v),\\
N_{a,\ge2}^I(v)&=\mathcal R_a^0(v)-C_a^I(v)-L_a^I(v).
\end{aligned}
\tag{SL6}
$$

The score has conditional degree at most five, as will also follow from (SL10); the tensor has degree at most two. Thus $N_{a,\ge2}^I$ has degrees two through five. It contains the previously isolated quintic term exactly, and also every intervening conditional chaos.

For any retained-measurable coefficient $c_A$ and $t_u=b_aH_z(au)$, conditional independence gives

$$
\mu[c_A\xi_Ae^{X_{a,z}}]
=\left(\prod_{u\in A}\sinh t_u\right)
\mu\!\left[c_A\prod_{u\in A}q_u\,
e^{X_{a,z}-\sum_{u\in A}t_u\sigma_u}\right].
\tag{SL7}
$$

All local score coefficients are bounded by a fixed constant depending only on $\beta_c$, since $q_x\ge q_*$. There are only finitely many conditional monomials per site. Their deterministic weights are bounded by finite shifts of $a^{-1}|\bar v_a|+|\mathcal S_av|$. The source factors in (SL7) supply at least two powers of $b_a$. Weighted Schwartz summation and the magnetic exponential envelope therefore give, on every fixed complex source ball,

$$
\boxed{
\sup_{\|z\|_1\le T}
|\mu[N_{a,\ge2}^I(v)e^{X_{a,z}}]|
\le C_{T,f,v,M}b_a^2a^{-4}=O(a^{1/3}).}
\tag{SL8}
$$

The tensor's degree-two term alone costs $O(b_a^2a^{-3})$. For the cutoff family $v_L$, the constant is uniform in $L$: each lattice sum contains the vector or strain multiplied by at least two shifted Schwartz source factors. Cauchy's formula on a larger fixed source ball gives (SL8) for every fixed source derivative, including all repeated magnetic labels.

The linear sector has an equally explicit first-order response. For $c_u=K_I\partial_u\mathcal R_a^0(v)$, which is independent of $\sigma_u$,

$$
\mu[\xi_uc_ue^{X_{a,z}}]
=\mu[q_uc_ue^{X_{a,z}}
\{\sinh t_u\cosh t_u-\sigma_u\sinh^2t_u\}].
$$

The braces equal $t_u+O(|t_u|^2)$. After summation the error has the same bound as (SL8). Consequently

$$
\boxed{
\mu[\mathcal R_a^0(v)e^{X_{a,z}}]
=\mu[C_a^I(v)e^{X_{a,z}}]
+b_a\sum_{u\in I}H_z(au)
\mu[q_uK_I\partial_u\mathcal R_a^0(v)e^{X_{a,z}}]
+O(b_a^2a^{-4}).}
\tag{SL9}
$$

This is a one-parity statement. No claim is made that the two parity projections commute, or that subtracting both sets preserves conditional degree one.

## 4. Closed local formulas for the retained score and its derivatives

Fix $x,j$, and abbreviate $p=x+e_j$, $m=x-e_j$, and $T_{xj}=N(x)\setminus\{p,m\}$. In this section the letter $m$ without a subscript denotes the endpoint only. The factor $\sigma_p-\sigma_m$ vanishes whenever the two axial spins agree; otherwise their sum is zero. Hence the score admits the exact smaller polynomial

$$
\boxed{
P_j(x)=\frac{\sigma_p-\sigma_m}{4}
\left[\sigma_x\left\{1+\cosh\!\left(2\beta_c\sum_{w\in T_{xj}}\sigma_w\right)\right\}
-\sinh\!\left(2\beta_c\sum_{w\in T_{xj}}\sigma_w\right)\right].}
\tag{SL10}
$$

At $x\in J$, the four transverse spins and two axial spins belong to the integrated parity. Put $c=\cosh(2\beta_c)$, $s=\sinh(2\beta_c)$, and define the retained local functions

$$
\begin{aligned}
C_{xj}&=\frac12\left\{\prod_{w\in T_{xj}}(c+sm_w)
+\prod_{w\in T_{xj}}(c-sm_w)\right\},\\
S_{xj}&=\frac12\left\{\prod_{w\in T_{xj}}(c+sm_w)
-\prod_{w\in T_{xj}}(c-sm_w)\right\},\\
B_{xj}&=\sigma_x(1+C_{xj})-S_{xj},\\
\Pi_{xj}&=K_IP_j(x)=\frac{m_{x+e_j}-m_{x-e_j}}4 B_{xj}.
\end{aligned}
\tag{SL11}
$$

For $x\in I$, $K_IP_j(x)=0$, and its only integrated-spin derivative is

$$
q_xK_I\partial_xP_j(x)
=D_j\sigma_x:=\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2.
\tag{SL12}
$$

For $x\in J$ and $u\sim x$, the exact coefficient $K_I\partial_uP_j(x)$ is the formal multiaffine derivative $\partial_{m_u}\Pi_{xj}$, holding the retained spins fixed. More explicitly,

$$
K_I\partial_uP_j(x)=
\begin{cases}
+B_{xj}/4,&u=x+e_j,\\
-B_{xj}/4,&u=x-e_j,\\
\dfrac{m_{x+e_j}-m_{x-e_j}}4
\{\sigma_x\partial_{m_u}C_{xj}-\partial_{m_u}S_{xj}\},
&u\in T_{xj}.
\end{cases}
\tag{SL13}
$$

The derivatives here act on the displayed finite products, not on the dependence of the conditional means on retained spins. This distinction makes the conditional-chaos coefficients unambiguous.

The retained tensor is also explicit. If $\mathcal T_a^0(h)=d_a(h)+\sum c^h_{uw}\sigma_u\sigma_w$, then

$$
K_I\mathcal T_a^0(h)
=d_a(h)+\sum_{\{u,w\}\subset I}c^h_{uw}m_um_w
+\sum_{\{u,w\}\subset J}c^h_{uw}\sigma_u\sigma_w.
\tag{SL14}
$$

Thus $C_a^I(v)=a^{-1}\sum_{x\in J,j}\bar v_{j,a}(ax)\Pi_{xj}
-K_I\mathcal T_a^0(\mathcal S_a(v))$. This is not the two-parity replacement $\mathcal T_a^m$ in the preceding note.

## 5. The retained score is a canonical score in the actual decimated law

Let $\nu=\mu|_J$. Eliminating the independent $I$ spins gives its exact finite-range Gibbs specification, with star potentials

$$
\sum_{u\in I}\log\!\left[2\cosh\!\left(\beta_c\sum_{x\sim u}\sigma_x\right)\right].
\tag{SL15}
$$

This statement is about the local specification, not an infinite unnormalized density. At $x\in J$ put $H_u^x=\sum_{y\sim u,\,y\ne x}\sigma_y$. Its single-site conditional mean and variance are

$$
\begin{aligned}
h_x^\nu&=\frac12\sum_{u\sim x}
\log\frac{\cosh[\beta_c(H_u^x+1)]}{\cosh[\beta_c(H_u^x-1)]},\\
M_x&=\tanh h_x^\nu,\qquad Q_x^\nu=1-M_x^2\ge q_*.
\end{aligned}
\tag{SL16}
$$

Each summand in $h_x^\nu$ has absolute value at most $\beta_c$, proving the bound. Let $\nu_x$ denote conditional averaging of the retained spin $\sigma_x$ with all other retained spins fixed, and set

$$
d_{xj}=\nu_x\!\left[\frac{m_{x+e_j}-m_{x-e_j}}2\right].
$$

Then there is an exact pointwise identity of local retained functions:

$$
\boxed{\Pi_{xj}=\frac{\sigma_x-M_x}{Q_x^\nu}\,d_{xj}.}
\tag{SL17}
$$

To prove it, take any local retained function $F$. Original single-site Boolean integration by parts gives

$$
\nu[\Pi_{xj}F]
=\mu[P_j(x)F]
=\mu[D_j\sigma_x\,\partial_xF]
=\nu\!\left[\frac{m_{x+e_j}-m_{x-e_j}}2\partial_xF\right]
=\nu[d_{xj}\partial_xF].
\tag{SL18}
$$

The canonical score on the right side of (SL17) has the same pairing with every such $F$. Finite energy makes every finite retained configuration have positive probability, so equality of the local functions follows. In particular $\nu_x\Pi_{xj}=0$ exactly.

This identifies the retained term as an actual decimated Ward score, with its actual state and conditional transport coefficient. It does not replace $\nu$ by an original-lattice Ising law or assert any continuum stress limit. Source pairing remains exact: for retained $F$, $\mu[Fe^{X_{a,z}}]=\nu[F K_Ie^{X_{a,z}}]$. The induced source $K_Ie^{X_{a,z}}$ must be kept; its replacement by a linearized source is not asserted for the large retained core.

## 6. The score's linear sector separates into an exact divergence and one odd vector

For a translated local odd record $O_u$, define

$$
\Psi_a^I(O,g)=b_a\sum_{u\in I}g(au)O_u,\qquad
\Phi_a^J(g)=b_a\sum_{x\in J}g(ax)\sigma_x.
$$

The score contribution in (SL9), before taking expectation, is exactly

$$
\begin{aligned}
&b_a\sum_{u\in I}H_z(au)q_uK_I\partial_u\mathcal P_a^{\rm e}(v)\\
&\quad=\frac{b_a}{a}\sum_{u\in I,j}
H_z(au)\bar v_{j,a}(au)D_j\sigma_u\\
&\qquad\quad+\frac{b_a}{a}\sum_{u\in I,j}\sum_{r\in\{\pm e_1,\pm e_2,\pm e_3\}}
H_z(au)\bar v_{j,a}(a(u+r))q_uK_I\partial_uP_j(u+r).
\end{aligned}
\tag{SL19}
$$

The first line on the right has an exact deterministic summation by parts:

$$
\frac{b_a}{a}\sum_{u\in I,j}H_z(au)\bar v_{j,a}(au)D_j\sigma_u
=-\Phi_a^J\!\left(\sum_jD_{j,a}(\bar v_{j,a}H_z)\right),
\quad
D_{j,a}g(y)=\frac{g(y+ae_j)-g(y-ae_j)}{2a}.
\tag{SL20}
$$

Only after this cancellation do we use the ordinary parity fraction [QM18][matching]. The source response of (SL20) is
$-\frac12\mu[\Phi_a(\operatorname{div}(vH_z))e^{X_{a,z}}]+o(1)+O(a^2)$.
There is no amplified matching error in this step.

The other line defines two fixed local odd records, explicitly computable from (SL13):

$$
\begin{aligned}
U_j(u)&=q_u\sum_{r\in\{\pm e_1,\pm e_2,\pm e_3\}}K_I\partial_uP_j(u+r),\\
W_{jk}(u)&=q_u\sum_{r\in\{\pm e_1,\pm e_2,\pm e_3\}}
r_k K_I\partial_uP_j(u+r).
\end{aligned}
\tag{SL21}
$$

They are retained-measurable, uniformly bounded, and supported at a fixed distance from $u$. Their mathematical translates define local records on the full lattice; the displayed sum uses their translates anchored in $I$.

Taylor expansion of the deterministic vector coefficient, including its actual edge average, gives

$$
\begin{aligned}
&\frac{b_a}{a}\sum_{u\in I,j,r}H_z(au)\bar v_{j,a}(a(u+r))
q_uK_I\partial_uP_j(u+r)\\
&\quad=\frac1a\sum_j\Psi_a^I(U_j,v_jH_z)
+\sum_{j,k}\Psi_a^I(W_{jk},H_z\partial_kv_j)
+E_a(v,z).
\end{aligned}
\tag{SL22}
$$

The response of $E_a$ is $O(a)$, with all fixed source derivatives. Indeed, the coefficient remainder divided by $a^2$ belongs to a bounded source-weighted Schwartz family. Each remaining record is a fixed local odd function. The inherited odd oscillation comparison bounds its $b_a$-normalized masked sum in $L^2$, and Cauchy--Schwarz with the magnetic exponential envelope leaves the displayed factor $a$. The same argument is uniform over the conformal cutoff family.

Let $\lambda_O$ denote the inherited fixed-local odd magnetic amplitude. Reflection in the $j$ coordinate at the anchor changes $U_j$ into $-U_j$. Cubic covariance of the amplitude functional therefore gives

$$
\lambda_{U_j}=0,\qquad
\lambda_{W_{jk}}=\omega\,\delta_{jk},\qquad
\omega:=\lambda_{W_{11}}.
\tag{SL23}
$$

For the second identity, independent coordinate reflections eliminate offdiagonal amplitudes, and coordinate permutations make the diagonal ones equal. An explicit diagonal formula is
$W_{jj}(u)=-q_u(B_{u+e_j,j}+B_{u-e_j,j})/4$.
No sign or numerical value of $\omega$ is claimed.

Masked odd matching, followed by the exact parity fraction, now pays the unamplified second term in (SL22): its response equals
$\frac\omega2\mu[\Phi_a(H_z\operatorname{div}v)e^{X_{a,z}}]+o(1)$.
The enhanced odd-vector term is kept as

$$
\Xi_a^I(v,H_z)=\frac1a\sum_j\Psi_a^I(U_j,v_jH_z).
\tag{SL24}
$$

## 7. Tensor contact and the reduced residual identity

For the tensor, only its pairs in $I$ contribute to the degree-one conditional projection. Exactly,

$$
q_uK_I\partial_u\mathcal T_a^0(h)
=\sum_{w:\{u,w\}\subset I}c^h_{uw}q_um_w,\qquad u\in I.
$$

The projected coefficient array is precisely [SP19][stress], now summed over $I$ only. The actual midpoint cancellation of its face-diagonal amplitudes is unchanged. With $\alpha_{\rm ax}=\lambda_{q_0m_{2e_1}}$, masked matching gives

$$
b_a\sum_{u\in I}H_z(au)
\mu[q_uK_I\partial_u\mathcal T_a^0(h)e^{X_{a,z}}]
=-\frac{\beta_c\alpha_{\rm ax}}2
\mu[\Phi_a(H_z\operatorname{tr}h)e^{X_{a,z}}]
+o(1)+O(a^2).
\tag{SL25}
$$

The factor $1/2$ is the proved parity fraction, not an assumed continuum density. For $h=\mathcal S_a(v)$, its trace is $\operatorname{div}v+O(a^2)$ in the source-weighted seminorms.

Combine (SL9), (SL20), (SL22)--(SL25). With all fixed source derivatives and uniformly for the conformal cutoffs,

$$
\boxed{
\begin{aligned}
\mu[\mathcal R_a^0(v)e^{X_{a,z}}]
={}&\mu[(C_a^I(v)+\Xi_a^I(v,H_z))e^{X_{a,z}}]\\
&-\frac12\mu[\Phi_a(\operatorname{div}(vH_z))e^{X_{a,z}}]\\
&+\frac{\omega+\beta_c\alpha_{\rm ax}}2
\mu[\Phi_a(H_z\operatorname{div}v)e^{X_{a,z}}]
+o(1)+O(a^{1/3}).
\end{aligned}}
\tag{SL26}
$$

The $o(1)$ consists only of unamplified matching errors for fixed local records and the parity fraction. Every factor $a^{-1}$ not paid by an exact finite difference remains visible in $C_a^I$ or $\Xi_a^I$.

The inherited full score transport also calibrates the retained score by itself. Removing the tensor terms from the derivation and using [B6.16][transport] gives

$$
\begin{aligned}
&\mu[(K_I\mathcal P_a^{\rm e}(v)+\Xi_a^I(v,H_z))e^{X_{a,z}}]\\
&\quad=-\frac12\mu[\Phi_a(\operatorname{div}(vH_z))e^{X_{a,z}}]
-\frac\omega2\mu[\Phi_a(H_z\operatorname{div}v)e^{X_{a,z}}]+o(1).
\end{aligned}
\tag{SL27}
$$

This is an actual decimated source-action interface. It follows from the paid full score action; it is not a separate construction of a conserved stress.

## 8. Why zero amplitude is insufficient, and the quantitative boundary replacement

The implication $\lambda_{U_j}=0\Rightarrow\Xi_a^I\to0$ is not supplied by odd matching. Even the elementary full-lattice record $O_u=\sigma_{u+e_j}-\sigma_{u-e_j}$ has $\lambda_O=0$, while exactly

$$
\frac{b_a}{a}\sum_ug(au)(\sigma_{u+e_j}-\sigma_{u-e_j})
=-2\Phi_a(D_{j,a}g).
$$

This can have a nonzero derivative-field limit whenever the corresponding magnetic response does. A vector representation can therefore carry a derivative response despite zero scalar magnetic amplitude. No inference that $U_j$ has this particular limiting derivative form is made.

There is, however, a quantitative replacement available for this specified vector. Let $P_{B_r}O=\mu[O\mid\sigma_{B_r^c}]$ be the finite-block boundary predictor, with a centered cube large enough to contain the fixed support of $O$. The companion [surface Poisson contact bounds][budget], PC15 and PC18--PC20, construct the exact contact representation of $O-P_{B_r}O$ and prove its derivative-enhanced source estimate, including arbitrary masks of absolute value at most one. Their coefficient budget is

$$
C_{2,r}\le\|O\|_\infty(2r+1)^3p_*^{-1/2}
\exp\!\{2\beta_c[(2r+1)^2+(2r+1)+1]\},
\qquad p_*=(1+e^{12\beta_c})^{-1}.
$$

Set $R=a^{-1}$ and

$$
r(a)=\max\!\left\{r_0,\left\lfloor\sqrt{\frac{\log R}{96\beta_c}}\right\rfloor\right\},
\qquad C_{2,r(a)}\le R^{1/12+o(1)},
$$

where the fixed $r_0$ contains every $U_j$ support. The general coefficient estimate PC15 gives the enhanced pure-magnetic bound $C b_a^2a^{-4}C_{2,r}$ directly. By (SL3) this is at most $C_MR^{-1/3}C_{2,r}$, hence $R^{-1/4+o(1)}$ at the displayed radius. At actual variance normalization this is equivalently bounded by $CR C_{2,r}/\chi(R)$, as in PC17. Thus the application is valid under the same M0 premise as the rest of this note. Apply it to each $U_j$, with the parity mask and the test $v_jH_z$. Define the explicit boundary insertion

$$
\Xi_{a,\partial}^I(v,H_z)
=\frac{b_a}{a}\sum_{u\in I,j}v_j(au)H_z(au)
P_{u+B_{r(a)}}[U_j(u)].
$$

Then, uniformly on fixed complex magnetic source balls, with all fixed derivatives,

$$
\mu[(\Xi_a^I-\Xi_{a,\partial}^I)e^{X_{a,z}}]
=O(a^{1/4-o(1)}).
$$

Here $a^{1/4-o(1)}$ means a bound $a^{1/4}\exp[O(\sqrt{\log(1/a)})]$ times a fixed power of $\log(1/a)$; in particular it is $O(a^{1/4-\epsilon})$ for every fixed $\epsilon>0$ on sufficiently small meshes. The uniform conformal-cutoff version follows from the uniform source-weighted Schwartz bounds. The companion estimate also treats fixed local-even source fields, but the full residual reduction above is only claimed here for magnetic sources.

The finite-block predictor depends on the boundary spins of both parities in general. Its introduction does not preserve the retained-measurability of $U_j$. All pairings in this note remain in the original state, so no identification with a predictor in $\nu$ is needed.

For each fixed $r$, $U_j-P_{B_r}U_j$ is an exact odd contact and has zero ordinary magnetic amplitude; hence $\lambda_{P_{B_r}U_j}=0$. This does not establish an enhanced response estimate for the growing predictors themselves. Neither qualitative convergence of a fixed-local matching error nor uniform smallness of an unscaled boundary predictor supplies that missing derivative-scale estimate.

## 9. The remaining stress gate, with its contact target

Substitute the quantitative boundary replacement into (SL26). The original residual has vanishing magnetic response in the declared topology if and only if the following explicit difference tends to zero:

$$
\boxed{
\begin{aligned}
&\mu[(C_a^I(v)+\Xi_{a,\partial}^I(v,H_z))e^{X_{a,z}}]\\
&\quad-\frac12\mu\!\left[
\Phi_a\!\left(v\cdot\nabla H_z+
(1-\omega-\beta_c\alpha_{\rm ax})H_z\operatorname{div}v\right)
e^{X_{a,z}}\right]
\longrightarrow0.
\end{aligned}}
\tag{SL28}
$$

The equivalence is with uniformity on each fixed source ball, every fixed derivative, and the same cutoff family. Its paid error is an unamplified qualitative matching error plus $O(a^{1/4-o(1)})$. No convergence of the magnetic field is required to state this difference-of-responses criterion.

All components of (SL28) are specified: the retained score is (SL11) or equivalently the canonical decimated score (SL17); the retained tensor is (SL14); the boundary data arise from the finite local vector (SL13), (SL21), with the displayed logarithmic-radius schedule. The target includes both calibrated contact amplitudes. In particular, setting both terms in the first line separately to zero would usually fail to match the required contact action.

What remains is control of this retained and boundary response combination, and the separate construction and normalization of a continuum tensor distribution. No finite-range divergence representation of $U_j$ has been proved, no limiting descendant coefficient has been assigned to it, and no signed response bound for the retained core follows from the conditional degree reduction. The new quantitative work is the removal of every degree at least two and the replacement of the enhanced odd-vector contact interior by a controlled, explicit growing boundary observable.

## 10. Inputs and provenance

- [Translation contact transport][transport], B6.16 and B6.19--B6.26: paid complete magnetic score action and unchanged actual-grid residual.
- [Stress contact projection][stress], SP2--SP5 and SP15--SP31: raw pair coefficients, boundary-load normalization, fixed-local trace contact, and the preceding quintic-only reduction.
- [Quasilocal odd matching][matching], QM5--QM6 and QM14--QM19: odd moment comparison, arbitrary masked matching, exact parity fraction, and its qualitative limitation.
- [Moderate contact tilts][moderate], MT3a: the already adopted susceptibility/boundary-load exponent underlying (SL3).
- [Surface Poisson contact bounds][budget], PC15, PC18--PC20, and PC25--PC26: explicit finite-block contact budget, arbitrary-mask version, and logarithmic-radius boundary replacement. Its finite-volume inverse proof is supplied there rather than repeated here.

The conditional algebra, closed retained-score formulas, canonical decimated-score identity, and the specified vector/contact interface are the derivations of this note. No external numerical value of $\beta_c$, $\omega$, or $\alpha_{\rm ax}$ is used.

[transport]: translation-contact-transport.md
[stress]: stress-contact-projection.md
[matching]: quasilocal-odd-matching.md
[moderate]: moderate-contact-tilts.md
[budget]: surface-poisson-contact-bounds.md

## Sixteenth-batch continuation

[Cylinder response transport](cylinder-response-transport.md),
CY2 and CY19--CY24, now bounds the enhanced reflection-odd
vector against every bounded-gradient magnetic cylinder.
Applying it to derivatives of a bounded-\(C^2\) cylinder
pays the retained translation score uniformly in the mesh.
The response of that score admits uniform removal of
translation, rotation, dilation and SCT polynomial cutoffs.
The proof uses the exact root-color segment derivative and
the conditional algebra above; it does not amplify ordinary
odd matching. The retained residual still contains the raw
tensor. Its calibrated exterior, descendant coefficient and
full Ward cancellation remain unestimated.

