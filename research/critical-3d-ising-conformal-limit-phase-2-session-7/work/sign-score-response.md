# Magnetic cluster deletion and the remaining even sign-score response

**Eleventh-batch continuation.** [six-color-response.md](six-color-response.md), SX3–SX14, identifies the exact conditional-kernel partner of every high-color sign score. In the full raw-physical response, all even sectors of degree at least four cancel pointwise, including the complete four-star remainder and color six. The standalone bounds and signs below remain statements about their sign-score components; no standalone sixth-color decay is inferred. SX34–SX44 retain the complete response as a bond-geometry flow with paid physical endpoints.

**Tenth-batch continuation.** [calibration-variation.md](calibration-variation.md) proves critical continuity, uniform selection of the actual finite HF curves and weighted temperature variation. [low-color-transport.md](low-color-transport.md), LT24–LT31, therefore pays SS53's former path obligation: the complete color-at-least-eight response is \(O(T^3/R)\), including along the actual critical Stieltjes path. LT13–LT23 pay the full conditional-kernel contribution; LT32–LT42 retain the low-color response and give a nonpositive sign to its leading four-star component. The sign is not assigned to the total response.

Date: 2026-10-29, UTC. Ninth exploration batch.
Status: author derivation with identified inherited inputs; not an
independent review or a literature-priority claim. ENTRY.md was reread
in full. The original conformal-limit proposition remains open.

This note pays a part of the **complete even sign-score response**.
At actual criticality, the part of a complete even insertion in
cluster-color degrees at least eight has normalized bulk response at
most \(C_p\|\mathcal A\|_{\rm col}/R\) to broad linear sources.
Colors of degree at least four contribute exactly zero
to their variance response. The statements cover both raw sign and raw
physical sources at their respective variances.

The proof extends NG's complete-cluster deletion to nonnegative
magnetic fields, with every \(2\cosh H_C\) factor retained. A pointwise
magnetic bound for the actual sign field follows from conditional FKG,
a physical-field comparison and physical GHS; sign GHS is not assumed.
The first nonlinear score is also identified explicitly: its
four-color part is a negative four-spin star, tested by a positive
weighted four-cluster mass product.

These are instantaneous insertion statements. BR's nonlinear
conditional-mean source and integration over arbitrary calibrated
curves retain separate costs, specified in Section 8.

**Concurrent scope.** During this derivation, session 6 published
[quasilocal-color-reduction.md at 150eea20](https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/quasilocal-color-reduction.md).
QC1–QC13 were read. That note extends the zero-field color covariance
argument to complete quasilocal records with polynomial support costs,
and also states the exact orthogonality to physical quadratics. Those
overlapping observations are credited. The magnetic ghost comparison
and the normalized **bulk insertion** bounds below keep connections to
the observed source before summing the insertion sites; they are not
deduced merely from summability of a local score's covariance.

## 1. Magnetic annealed FK laws and complete-cluster deletion

First use a finite free graph \(D=(V,E)\), nonnegative \(J_{xy}\), and
an arbitrary product radial prior \(\prod_x\rho_x(dr_x)\) on
\([0,\infty)^V\), with finite partition functions. Allow a nonnegative
sign field \(t_x\) and a nonnegative physical field \(h_x\). At fixed
radii, ordinary Ising has pair couplings \(J_{xy}r_xr_y\) and fields
\[
                    \ell_x(r_x)=t_x+h_xr_x.
 \tag{SS1}
\]
The quartic prior is
\(\rho_g(dr)\propto e^{-g(r^2-1)^2}\mathbf1_{r>0}\,dr\).
Keep only the physical FK bonds in \(\omega\). For their cluster \(C\),
write \(H_C=\sum_{x\in C}\ell_x(r_x)\). The exact radial/bond weight is
\[
 \prod_x\rho_x(dr_x)
 \prod_{xy\in E}e^{-J_{xy}r_xr_y}
             (e^{2J_{xy}r_xr_y}-1)^{\omega_{xy}}
                    \prod_{C\in\mathcal C(\omega)}2\cosh H_C.
 \tag{SS2}
\]
Given \((r,\omega)\), the cluster signs are independent and
\[
               E[\varepsilon_C\mid r,\omega]=\tanh H_C.
 \tag{SS3}
\]
One may equivalently add a plus ghost with couplings \(\ell_x(r_x)\).
Conditional on the physical bonds and radii, its different physical
clusters connect to the ghost independently, with probabilities
\(\tanh H_C\). They are still counted as distinct *physical* clusters
even if the ghost joins them.

### 1.1 Radial comparison in a field

The radial marginal is the product prior tilted by the finite Ising
partition function \(Z_I(r;t,h)\). With
\(B_x=\sum_{y:xy\in E}J_{xy}r_y s_xs_y+h_xs_x\), ordinary field GKS gives
\[
 \partial_{r_x}\partial_{r_y}\log Z_I
 =J_{xy}\mathbf1_{xy\in E}\langle s_xs_y\rangle
                       +\operatorname{Cov}(B_x,B_y)\ge0
 \quad(x\ne y).
 \tag{SS4}
\]
Every coefficient in \(B_x,B_y\) is nonnegative. The radial marginal
is therefore log-supermodular and associated. This is NG4/TC9's radial
FKG mechanism with both types of source retained.

A product tilt \(e^{-\sum b_xr_x}\), \(b_x\ge0\), decreases this radial
law. Conditional ordinary FK expectations of increasing augmented-bond
events increase with every radius: physical couplings and physical
ghost couplings increase, while sign ghost couplings stay fixed.
Thus suppressing the priors decreases the annealed augmented-bond law.

The free-domain comparison NG6–NG7 also extends. For an induced
subgraph \(K\subset D\), condition on its exterior radii. The logarithmic
derivative of \(Z_{I,D}/Z_{I,K}\) in an inside radius is a sum of
nonnegative pair-correlation differences, nonnegative crossing-edge
terms, and
\(h_x(\langle s_x\rangle_D-\langle s_x\rangle_K)\ge0\).
Ordinary field GKS supplies the signs. Radial association followed by
ordinary FK parameter/domain monotonicity proves domination by the
larger free graph. This works for all product priors in the stated
class, including the suppressed ones.

### 1.2 Exact outside law and distinct ghost connections

Reveal a complete physical cluster \(C(a)=S\), its internal bonds and
its radii \(r_S=u_S\). Every physical crossing bond is closed, retaining
the exact outside factor
\[
 e^{-\sum_{y\notin S}b_yr_y},\qquad
 b_y=\sum_{x\in S:xy\in E}J_{xy}u_x\ge0.
 \tag{SS5}
\]
The factor \(2\cosh H_S\) and its possible revealed ghost-connection
indicator depend only on revealed data. The remaining law is exactly
the magnetic annealed FK law on \(D\setminus S\), with suppressed
product priors and the original \(t,h\) on the complement. It is
dominated by the unsuppressed free law, then by the original law.

Let \(m_x^{t,h}=E_{t,h}s_x\), the probability that \(x\) connects to the
ghost. Induction using SS5 proves
\[
 \boxed{
 \mathbb P_{t,h}\!\left(
 a_1,\ldots,a_q\text{ are in distinct physical clusters,
 each connected to the ghost}\right)
                         \le\prod_{i=1}^q m_{a_i}^{t,h}.}
 \tag{SS6}
\]
Indeed, reveal the first cluster, its radii and its ghost status.
The event is impossible if another marked vertex is in that cluster.
Otherwise apply the induction hypothesis in the changed-prior outside
law, bound each remaining one-point ghost probability by the original
one, and average the first ghost indicator. Stochastic order is used
only for individual increasing ghost events *after* induction; the
distinctness event itself is nonmonotone.

Equivalently SS6 bounds
\[
 E_{t,h}\!\left[
 \mathbf1_{\{C(a_i)\ {\rm distinct}\}}
                  \prod_{i=1}^q\tanh H_{C(a_i)}\right].
 \tag{SS7}
\]
No positive-field color was replaced by a fair color.

## 2. A pointwise magnetic bound for the actual sign field

Use the actual quartic model on a bounded-degree finite free graph,
with homogeneous \(\beta\) in a fixed positive compact interval and
\(g\ge g_0\). Constants below are uniform in the graph and large \(g\).
Write
\[
 G^s(x,y)=E_0s_xs_y,\qquad G^\phi(x,y)=E_0\phi_x\phi_y.
\]
BO's bounds conditional on every complete zero-field bond record imply
\[
                c_*G^s(x,y)\le G^\phi(x,y)\le C_*G^s(x,y).
 \tag{SS8}
\]
For the lower off-diagonal bound use
\(E[r_xr_y\mid\omega]\ge3/16\); for the upper bound use conditional
second moments and Cauchy–Schwarz. Diagonal moments satisfy the same
uniform comparison.

Let \(\nu^{\rm phys,h}\) be the sign marginal in a physical field \(h\),
and \(\nu^{\rm sign,t}\propto e^{\sum t_xs_x}\nu_0\) the actual sign
law in an added sign field. Conditional FKG on product sign intervals
makes \(m_x(s;h)=E_h[\phi_x\mid s]\) increasing in each sign and each
physical-field coordinate. The bounded-source complete mean expansion,
used in PC23, gives, after increasing \(g_0\),
\[
 E_h[|\phi_x|\mid s]\ge c_0,\qquad c_0=1/2,\qquad 0\le h_x\le4.
 \tag{SS9}
\]
This is uniform in every complete sign record.

The function \(m_x(s;0)-c_0s_x\) is increasing in \(s\). At coordinate
\(x\) its jump is nonnegative by SS9; at other coordinates this is
conditional FKG. Its zero-field expectation is zero. Physical FKG gives
\(\nu^{\rm phys,h}\succeq\nu_0\), and conditional field monotonicity gives
\(m_x(s;h)\ge m_x(s;0)\). Consequently
\[
                  c_0 E_{\nu^{\rm phys,h}}s_x\le E_h\phi_x.
 \tag{SS10}
\]

For the actual sign conditional half-log odds \(L_x(\eta;h)\),
\[
 \partial_{h_y}L_x
   =\tfrac12[m_y(+_x,\eta;h)-m_y(-_x,\eta;h)]\ge0,\qquad
                         \partial_{h_x}L_x\ge c_0.
 \tag{SS11}
\]
Integrate along the segment from zero to \(t/c_0\), for \(0\le t_x\le2\).
Its odds dominate \(L_x(\eta;0)+t_x\). The two exact sign
specifications are attractive by PC1–PC5's conditional FKG argument;
the monotone heatbath comparison gives
\[
                  \nu^{\rm sign,t}\preceq\nu^{\rm phys,t/c_0}.
 \tag{SS12}
\]
Only the physical quartic law now uses GHS,
\(E_h\phi_x\le\sum_yG^\phi(x,y)h_y\). SS8 and SS10–SS12 prove
\[
 \boxed{
 E_{\nu^{\rm sign,t}}s_x\le K\sum_yG^s(x,y)t_y\quad(0\le t\le2),
 \qquad
 E_{\nu^{\rm phys,h}}s_x\le K\sum_yG^\phi(x,y)h_y\quad(0\le h\le4).}
 \tag{SS13}
\]
This is a pointwise bound using the original zero-field covariance.
It is not a GHS theorem for the sign marginal. Integrating the first
bound along a source ray also gives
\[
       \log E_0e^{S_t}\le\tfrac K2 t^TG^st\qquad(0\le t\le2).
 \tag{SS14}
\]

## 3. Local even score components and their source diagrams

All expectations here are at zero field. Let \(A_S(s_S)\) be bounded,
supported on a finite set \(S\), and globally even. Given the actual
amplitudes and bonds, expand it in the independent fair colors of the
clusters meeting \(S\):
\[
 A_S=\sum_{q\ {\rm even}}A_S^{[q]},\qquad
 A_S^{[q]}=\sum_{\substack{B\subset\mathcal C_S(\omega)\\|B|=q}}
                    a_{S,B}(\omega)\prod_{C\in B}\varepsilon_C,
\]
\[
 a_{S,B}=2^{-|\mathcal C_S|}\sum_{\varepsilon}
                       A_S(s(\varepsilon))\prod_{C\in B}\varepsilon_C,
 \qquad |a_{S,B}|\le\|A_S\|_\infty.
 \tag{SS15}
\]
The partition of \(S\) can depend on connections far away. These
components live on the joint amplitude/FK/color space, and need not be
local sign functions. Their sum is exactly the original insertion.

Use either linear source family
\[
 Z_u^s=S_u=\sum_xu_xs_x,\qquad
 Z_u^\phi=X_u=\sum_xu_x\phi_x.
 \tag{SS16}
\]
Let \(\ell\in\{s,\phi\}\), \(w\ge0\), \(|u_j|\le w\), and put
\[
 V_\ell=E(Z_w^\ell)^2,\qquad F_\ell=\prod_{j=1}^pZ_{u_j}^\ell,
 \qquad a_x^\ell=(G^\ell w)(x)/\sqrt{V_\ell}.
 \tag{SS17}
\]
The source is conditionally linear in the colors, with nonnegative
reference cluster weights
\[
 W_C^s=\sum_{x\in C}w_x,\qquad W_C^\phi=\sum_{x\in C}r_xw_x.
 \tag{SS18}
\]
The other source rows have color coefficients of absolute value at most
\(W_C^\ell\). Fair-color orthogonality gives exactly
\[
 E A_S^{[q]}=0\ (q>0),\qquad E[F_\ell A_S^{[q]}]=0\ (q>p),
\]
\[
 \boxed{\operatorname{Cov}((Z_w^\ell)^2,A_S^{[q]})=0\quad(q\ge4).}
 \tag{SS19}
\]
The physical assertion holds because the radii are fixed before
applying color orthogonality.

**Theorem SS-L.** For fixed even \(p\) and even \(4\le q\le p\),
\[
 \boxed{
 V_\ell^{-p/2}|E[F_\ell A_S^{[q]}]|
 \le C_p\|A_S\|_\infty
         \sum_{\substack{I\subseteq S\\|I|=q}}\prod_{x\in I}a_x^\ell.}
 \tag{SS20}
\]
The constants do not depend on the graph or support. By SS19 this is
also its contribution to the variance-normalized moment derivative.

For the proof, replace \(a_{S,B}\) by \(|a_{S,B}|\) in SS15, calling
the resulting color polynomial \(A_{S,+}^{[q]}\). It is not pointwise
positive. But every Taylor coefficient of
\[
 E_\varepsilon[e^{zZ_w^\ell}A_{S,+}^{[q]}]
   =\sum_B|a_{S,B}|
        \prod_{C\in B}\sinh(zW_C^\ell)
        \prod_{C\notin B}\cosh(zW_C^\ell)
 \tag{SS21}
\]
is nonnegative for \(z\ge0\). Expanding the mixed product directly gives
\[
 |E[F_\ell A_S^{[q]}]|
                  \le E[(Z_w^\ell)^p A_{S,+}^{[q]}].
\]
The order-\(p\) coefficient, evaluated at \(z=1/\sqrt{V_\ell}\), is at
most the entire nonnegative sum times \(p!\).

This source is a sign field for \(\ell=s\), and a physical field for
\(\ell=\phi\). Since \(V_s\ge\|w\|_2^2\), and
\(V_\phi\ge\|w\|_2^2/2\) after increasing \(g_0\), it is within the
fixed domain of SS13. Its partition ratio is bounded by a constant,
using SS14 or physical GHS. In that tilted law the conditional color
expectation is \(\prod_{C\in B}\tanh H_C\).
Choose one deterministic representative in \(S\) from each chosen
cluster. SS6 and SS13 bound its expectation by
\(K^q\prod_{x\in I}a_x^\ell\). Dropping the representative restriction
only enlarges the sum over \(q\)-element subsets of \(S\).
The bound on \(a_{S,B}\), and \(q\le p\), prove SS20. Positive Taylor
coefficients have been justified explicitly; no signed-coefficient
inequality has been differentiated.

## 4. Summation of every generated interaction

Let an even insertion have its specified complete support decomposition
\[
 \mathcal A=\sum_S A_S,\qquad
 \|\mathcal A\|_{\rm col}
       :=\sup_x\sum_{S\ni x}2^{|S|}\|A_S\|_\infty<\infty.
 \tag{SS22}
\]
HF/BR complete action derivatives have this norm by choosing their
support exponent larger than \(\log2\). Symmetrizing each term under
global sign flip preserves its support and norm. Constants do not
contribute to covariances. Define
\[
 K_q(\mathcal A)=\frac1q\sup_x\sum_{S\ni x}
                   {|S|-1\choose q-1}\|A_S\|_\infty,\qquad
 \mathfrak D_q^\ell(w)=\sum_{x\in D}(a_x^\ell)^q.
 \tag{SS23}
\]
Arithmetic-geometric mean gives
\[
 \sum_{\substack{I\subseteq S\\|I|=q}}\prod_{x\in I}a_x
       \le\frac1q {|S|-1\choose q-1}\sum_{x\in S}a_x^q.
 \tag{SS24}
\]
Thus the local bound sums without paying the volume:
\[
 \boxed{
 V_\ell^{-p/2}|E[F_\ell\mathcal A^{[q]}]|
       \le C_p K_q(\mathcal A)\mathfrak D_q^\ell(w)
                                      \quad(4\le q\le p).}
 \tag{SS25}
\]
Covariance Cauchy–Schwarz gives \(a_x^s\le1\), and gives
\(a_x^\phi\le C\) by the uniform diagonal moment bound. Only \(q\le p\)
can contribute, so
\[
 \boxed{
 V_\ell^{-p/2}|E[F_\ell\mathcal A^{[\ge8]}]|
       \le C_p\|\mathcal A\|_{\rm col}\mathfrak D_8^\ell(w).}
 \tag{SS26}
\]
Its scalar-variance contribution is exactly zero.

For completeness there is an entire-source version. Put
\(Y_j=Z_{u_j}^\ell/\sqrt{V_\ell}\), fix \(|z|_1\le T\), and suppose
\[
 T\|w\|_\infty/\sqrt{V_\ell}\le2,\qquad
                            KT\sup_xa_x^\ell\le1.
 \tag{SS27}
\]
Apply SS21 to the envelope field \(Tw/\sqrt{V_\ell}\), then SS24.
For \(q\ge8\), use
\((KT)^q(a_x)^q\le(KT)^8(a_x)^8\); the binomial sum is absorbed by
\(2^{|S|}\). This proves
\[
 \boxed{
 |E[e^{\sum_jz_jY_j}\mathcal A^{[\ge8]}]|
        \le C_T\|\mathcal A\|_{\rm col}\mathfrak D_8^\ell(w),}
 \qquad C_T=C e^{CT^2}(KT)^8.
 \tag{SS28}
\]
The sign field in SS27 stays within SS13–SS14's domain; the allowed
physical-field domain is at least as large. There is no normalization
derivative from these sectors, by SS19.

## 5. Critical bulk response above the sixth color

Use the actual infinite critical quartic free state, \(g\ge g_0\), and
\(w_R(x)=f(x/R)\), where \(f\ge0\) is fixed, bounded, compactly supported
and bounded below on a ball. For either source family define
\(\chi_\ell(R)=\sum_{|x|_\infty\le R}G^\ell(0,x)\).
The physical MMS/sliding estimates in QB/SW and SS8 give
\[
 V_\ell(w_R)\asymp R^3\chi_\ell(R),\qquad \chi_\ell(R)\le CR^2,
\]
\[
 (G^\ell w_R)(x)
  \le C\chi_\ell(R)\min\{1,R/(1+|x|_\infty)\}.
 \tag{SS29}
\]
For the far part, physical MMS bounds a correlation by its axial
value at the sup-norm distance. QB16 gives
\(G^\phi(se_1)\le C\chi_\phi(R)/(sR^2)\) for \(s\ge R\); summing over
the \(O(R^3)\) source sites gives SS29. The near part follows from
positivity and sliding. SS8 transfers it to signs, without assuming
reflection positivity of their generated action.

For fixed \(q>3\), summing the tail yields
\[
 \boxed{
 \mathfrak D_q^\ell(w_R)
       \le C_q R^3\left(\frac{\chi_\ell(R)}{R^3}\right)^{q/2}.}
 \tag{SS30}
\]
In particular
\[
 \mathfrak D_4\le C\chi_\ell(R)^2/R^3,\qquad
 \mathfrak D_6\le C(\chi_\ell(R)/R^2)^3,\qquad
                         \boxed{\mathfrak D_8\le C/R.}
 \tag{SS31}
\]
The constants may be uniform in the retained large-\(g\) critical
family. The exact primary inputs are [ADC, Proposition 5.1, (5.3)]
and [ADC, Theorem 5.6], in their stated real-spin scope.

**Corollary SS-H.** At an actual critical parameter,
\[
 \boxed{
 V_\ell^{-p/2}|E[F_\ell\mathcal A^{[\ge8]}]|
                   \le C_{p,f}R^{-1}\|\mathcal A\|_{\rm col}.}
 \tag{SS32}
\]
The entire-source version follows from SS28 on every fixed compact
source set for sufficiently large \(R\): SS29 gives
\(\sup_xa_x^\ell\le CR^{-1/2}\), and the other condition in SS27 also
holds. This is a bulk insertion estimate, not merely a local
high-color field estimate.

In a finite actual critical free domain \(D\), suppose the source
variance has the paid capture
\[
 V_{\ell,D}(w_R)\ge c_{\rm cap}V_{\ell,\infty}(w_R),\qquad c_{\rm cap}>0.
 \tag{SS33}
\]
Physical and annealed sign free-domain monotonicity bound its source
covariance numerator by the infinite one. SS30–SS32 then hold with
factor \(c_{\rm cap}^{-q/2}\), in particular \(c_{\rm cap}^{-4}\) in
SS32. QB and its sign comparison pay a fixed capture ratio in the
observation boxes already used by this unit.

For an infinite collection of support terms, SS24–SS30 make the
high-color covariance sum absolutely convergent. This defines its
response functional. It does not assert that the extensive score is
an integrable infinite-volume random variable or differentiate the
infinite critical curve.

### 5.1 A conditional improvement for color six

There is no unconditional decay in the middle bound of SS31. If one
positive bump is tight at the proposed normalization
\(cR^{-(3-\Delta)}\), with \(\Delta>1/2\), the inherited Gaussian
fourth-moment bound and Paley–Zygmund argument of SW-P give
\[
                         \chi_\ell(R)\le C R^{3-2\Delta}.
 \tag{SS34}
\]
Sign/physical variances are comparable by SS8. Under this explicit
premise,
\[
 \mathfrak D_q^\ell(w_R)\le C_qR^{3-q\Delta},\qquad
                  \mathfrak D_6^\ell(w_R)\longrightarrow0.
 \tag{SS35}
\]
No exponent or tightness is supplied here. The fourth-color bound
only decays from this argument when \(\Delta>3/4\), which the original
problem does not assume.

## 6. Exact scalar and fourth-shape formulas for the low sectors

Use one nonnegative source and either \(\ell\). Given geometry write
\[
 T_\omega=\sum_CW_C^2,\quad U_\omega=\sum_CW_C^4,\quad
 K_\omega=3T_\omega^2-2U_\omega,\quad V=E T_\omega,\quad M_4=E K_\omega.
 \tag{SS36}
\]
Write the insertion's first sectors as
\[
 \mathcal A^{[0]}=a_0,\qquad
 \mathcal A^{[2]}=\sum_{C<D}a_{CD}\varepsilon_C\varepsilon_D,\qquad
 \mathcal A^{[4]}=\sum_{C<D<E<F}a_{CDEF}
                     \varepsilon_C\varepsilon_D\varepsilon_E\varepsilon_F.
 \tag{SS37}
\]
The color-zero component fluctuates with geometry, even after removing
spin-independent constants. Conditional Rademacher calculation gives
\[
 \boxed{
 \operatorname{Cov}((Z_w^\ell)^2,\mathcal A)
       =\operatorname{Cov}(T_\omega,a_0)
                            +2E\sum_{C<D}a_{CD}W_CW_D.}
 \tag{SS38}
\]
For the normalized fourth moment, its exact insertion response is
\(V^{-2}(B_0+B_2+B_4)\), where
\[
 B_0=\operatorname{Cov}(K_\omega,a_0)
                    -\frac{2M_4}{V}\operatorname{Cov}(T_\omega,a_0),
\]
\[
 B_2=4E\sum_{C<D}a_{CD}W_CW_D
       \left[3T_\omega-2(W_C^2+W_D^2)-\frac{M_4}{V}\right],
\]
\[
                   \boxed{B_4=24E\sum_{C<D<E<F}
                                      a_{CDEF}W_CW_DW_EW_F.}
 \tag{SS39}
\]
The coefficient of a specified two-color monomial in
\((\sum_CW_C\varepsilon_C)^4\) is
\(4W_CW_D[3T_\omega-2(W_C^2+W_D^2)]\); the four-color coefficient is
\(24W_CW_DW_EW_F\). This proves the formulas with every normalization
term retained. Colors above four are exactly absent from this
fourth-moment response.

For raw sign sources only, the actual complete thermal score
\(\mathcal T=\partial_\beta H_{\rm sign}\) has the paid denominator
\[
 \operatorname{Cov}(S_w^2,\mathcal T)=\partial_\beta V_s(w)
                         \ge2c[V_s(w)-\|w\|_2^2],
 \tag{SS40}
\]
by TC6. When \(\chi_s(w)\ge2\), this is a positive uniform fraction
of \(V_s\). The finite constant-sign-variance tangent is consequently
well defined:
\[
 \beta'=-\alpha_w,\qquad
 \alpha_w=\frac{\operatorname{Cov}(S_w^2,\partial_\tau H_{\rm sign})}
                 {\operatorname{Cov}(S_w^2,\partial_\beta H_{\rm sign})}.
 \tag{SS41}
\]
The finite implicit-function theorem gives its local curve.
Both numerator and denominator use exactly SS38's color-zero/two
formula. Its remaining fourth shape response is SS39 applied to
\(\partial_\tau H_{\rm sign}-\alpha_w\partial_\beta H_{\rm sign}\).
This does not bound \(\alpha_w\) or identify an infinite critical tangent.
For physical sources the conditional amplitude changes with \(\beta\);
TC's physical lower derivative is not being assigned to the sign score
alone.

## 7. The first nonlinear score is a four-cluster insertion

RC23 and BR's justified derivative remainder give the complete action
\[
 H_{\rm sign}=\beta E+vA_1+v^2A_2+R_3,\qquad v=\tau/8,
\]
\[
 \|R_3\|_\kappa\le C\tau^3,\quad
 \|\partial_\tau R_3\|_\kappa\le C\tau^2,\quad
 \|\partial_\beta R_3\|_\kappa\le C\tau^3.
 \tag{SS42}
\]
Here \(E=\sum_{xy\in E}s_xs_y\), \(N_x=\sum_{y\sim x}s_y\), and \(d_x\)
is the actual finite-graph degree. \(A_1\) is a pair action. The entire
second coefficient is
\[
 A_2=P_\beta-3\beta^3\mathcal Q_4,\qquad
       \mathcal Q_4=\sum_x\sum_{\{a,b,c\}\subset N_G(x)}s_xs_as_bs_c,
 \tag{SS43}
\]
where the pair action and constant are explicitly
\[
 \begin{split}
 P_\beta={}&\beta^3\sum_{xy\in E}N_xN_y
   -\frac{\beta^3}{2}\sum_x(3d_x-2)s_xN_x
   +\frac{9\beta^2}{4}\sum_xN_x^2\\
   &-\frac{39\beta}{2}E+\frac{\beta^2}{2}|E|.
 \end{split}
 \tag{SS44}
\]
After reducing \(s_x^2=1\), every term in \(P_\beta\) has spin degree
at most two and range at most three. To verify the reduction, substitute
\(b_x=\beta s_xN_x\), \(K_{xy}=\beta s_xs_y\) in RC23 and use
\[
 N_x^3=(3d_x-2)N_x+6\sum_{\{a,b,c\}\subset N_G(x)}s_as_bs_c,
\]
\[
 \sum_{xy\in E}(s_yN_x+s_xN_y)=\sum_xN_x^2,\qquad
                                      \sum_xs_xN_x=2E.
 \tag{SS45}
\]
Thus no other four-spin term occurs at this displayed order, including
at a free boundary.

Along a finite \(C^1\) curve \(\beta(\tau)\), put
\[
 \mathscr S=(\partial_\tau+\beta'\partial_\beta)H_{\rm sign},\qquad
             c_4=\frac{3\beta^3\tau}{32}
                            +\frac{9\beta^2\beta'\tau^2}{64}.
 \tag{SS46}
\]
The color-four projection of one star is exactly
\[
 (s_xs_as_bs_c)^{[4]}
   =\mathbf1_{\{C(x),C(a),C(b),C(c)\ {\rm distinct}\}}s_xs_as_bs_c.
 \tag{SS47}
\]
Pair actions have no color-four component. Hence
\[
 \boxed{
 \mathscr S^{[4]}=-c_4\mathcal Q_4^{[4]}+\mathcal R^{[4]},\quad
 \mathscr S^{[\ge6]}=\mathcal R^{[\ge6]},\quad
 \|\mathcal R\|_{\rm col}\le C(\tau^2+\tau^3|\beta'|).}
 \tag{SS48}
\]
This uses the complete SS42 remainder. The exact law is not replaced
by a pair or four-spin truncation.

Define the nonnegative four-cluster source quantity
\[
 \begin{split}
 \mathcal F_w^\ell=V_\ell^{-2}
 \sum_x\sum_{\{a,b,c\}\subset N_G(x)}
 E\big[&
 \mathbf1_{\{C(x),C(a),C(b),C(c)\ {\rm distinct}\}}\\
 &W_{C(x)}^\ell W_{C(a)}^\ell W_{C(b)}^\ell W_{C(c)}^\ell\big].
 \end{split}
 \tag{SS49}
\]
SS20 gives \(\mathcal F_w^\ell\le C\mathfrak D_4^\ell(w)\).
SS39 and SS47 give the complete fourth-color response
\[
 \boxed{
 V_\ell^{-2}E[(Z_w^\ell)^4\mathscr S^{[4]}]
     =-24c_4\mathcal F_w^\ell
       +O\!\left((\tau^2+\tau^3|\beta'|)\mathfrak D_4^\ell(w)\right).}
 \tag{SS50}
\]
For a fixed-temperature direction \(\beta'=0\), its displayed leading
four-color component lowers the normalized fourth moment and raises
the Binder deficit. A bounded finite-curve derivative has the same
leading sign near zero softness. This is one component's sign:
SS39's color-zero/two terms can compensate it. No scale-uniform lower
bound on \(\mathcal F_w\) is proved, and the error is bounded by
\(\mathfrak D_4\), not by an unproved multiple of \(\mathcal F_w\).

For this same complete score, SS26 and SS48 also give
\[
 V_\ell^{-p/2}|E[F_\ell\mathscr S^{[\ge8]}]|
    \le C_p(\tau^2+\tau^3|\beta'|)\mathfrak D_8^\ell(w).
 \tag{SS51}
\]
At an actual critical parameter with captured broad source this is
\(C_p(\tau^2+\tau^3|\beta'|)/R\). Color six has the same coefficient
bound with \(\mathfrak D_6\), and requires the extra decay in SS34–SS35.
No general rule relating spin degree to hardening order beyond the
displayed polynomial has been assumed.

## 8. Scope of a path application

For a fixed raw sign source the exact finite path derivative is
\[
 \frac d{d\tau}\frac{E S_w^p}{V_s^{p/2}}
  =V_s^{-p/2}\left[
    \operatorname{Cov}(S_w^p,\mathscr S)
    -\frac p2\frac{E S_w^p}{V_s}
                              \operatorname{Cov}(S_w^2,\mathscr S)\right].
 \tag{SS52}
\]
The complete high-color portion is paid whenever the explicit diagram
ledger in the actual finite observation law satisfies
\[
 \boxed{\int_{\tau_-}^{\tau_+}
     (\tau^2+\tau^3|\beta'(\tau)|)
                  \mathfrak D_{8,\tau}^s(w_R)\,d\tau\longrightarrow0.}
 \tag{SS53}
\]
The analogous estimate applies to the sign-score covariance part of the
raw physical-source response, with \(\mathfrak D_8^\phi\); its conditional
amplitude derivative is still retained.

A sufficient quantitative instance is a uniform captured-critical
diagram bound \(\mathfrak D_{8,\tau}\le C/R\), together with
\(\int(\tau^2+\tau^3|\beta'|)\,d\tau=o(R)\). Neither is inferred from
QG's almost-everywhere critical selection or its \(O(\tau)\) corridor.
A bounded curve can have large variation, and a slightly supercritical
finite observation law need not obey a critical diagram bound.

BR's \(M_w=\sum_xw_xE[\phi_x\mid s]\) generally has odd color degrees
above one, so \(M_w^2\) can correlate with color-four and higher scores.
The score-free macroscopic null-field statements in NG/QC do not permit
deleting those correlations under an extensive score. SS19 and SS38
are stated for the raw linear sources SS16. Their extension to BR's
conditional mean needs another paid argument. BR's endpoint reduction
remains intact.

The new conclusions are SS6, SS13, the complete high-color bulk bound
SS32, and the explicit four-cluster score SS50. Low-color bulk
response, a common fixed-strength odd projection, scalar amplitude
matching, the compatible infrared construction and the full original
conformal limit remain open.

## Sources and inherited scopes

- [nonlinear-projection-geometry.md](nonlinear-projection-geometry.md),
  NG1–NG10: exact annealed law and zero-field complete-cluster deletion.
  SS1–SS7 extend it to magnetic weights and a ghost. NG's concurrent
  credit to session 8's SN derivation is retained.
- [positive-completion-comparison.md](positive-completion-comparison.md),
  PC1–PC5 and PC22–PC24: sign attractiveness, conditional physical
  monotonicity and positive own-sign jump. SS10–SS13 are the new
  pointwise response consequence.
- [thermal-completion-response.md](thermal-completion-response.md),
  TC6: the actual sign lower thermal response, used for SS40 only.
- [quartic-boundary-capture.md](quartic-boundary-capture.md), QB14–QB16,
  and [susceptibility-adaptive-window.md](susceptibility-adaptive-window.md),
  SW22 and SW-P: critical sliding, variance capture and tightness.
  Physical/sign bounds use
  [boundary-observable-transfer.md](boundary-observable-transfer.md).
- [reflection-positive-completion.md](reflection-positive-completion.md),
  RC23–RC26, and [bulk-response-quotient.md](bulk-response-quotient.md),
  BR38 and BR43–BR44: complete second-order action and justified
  derivative remainder. No local-norm error is substituted for an
  unproved low-color bulk covariance estimate.
- M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling
  limits of critical 4D Ising and \(\phi^4_4\) models*,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 5,
  Proposition 5.1 and Theorem 5.6. The exact MMS axial comparison was
  refreshed for SS29; no four-dimensional Gaussian conclusion is used.
- T. Gunaratnam, C. Panagiotis, R. Panis and F. Severo,
  *Random tangled currents for \(\varphi^4\): translation invariant
  Gibbs measures and continuity of the phase transition*,
  [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2), Appendix B.
  Physical and absolute-value FKG were refreshed; SS4 states the
  explicit magnetic product-prior extension used in the new proof.

All new color/source and coefficient calculations are derived above.
A finite consistency calculation through uv checked SS43–SS45 by
exact rational arithmetic on all 400 configurations of a four-vertex
path, a six-leaf star and the eight-vertex cube at \(\beta=2/3\).
It also checked every two-color and four-color coefficient in SS39
for six distinct integer cluster weights. These checks accompany
the displayed algebra; they are not a critical-scale simulation or
an independent review. Local links, equation tags and display
delimiters were checked.

Other units are read-only; no Forum post is part of this note.
