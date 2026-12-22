# Concentration of the physical bond score and a vanishing thermal coefficient

Date: 2026-10-30 (UTC). Continuation baseline:
main dbd7f421b826bcaad5a90c724d0bde2847fcf375.
The complete unit ENTRY.md was reread. These are exploratory author
derivations, not an independent verification or a priority claim.
Only this new manuscript is written in this continuation.

## 1. What is paid

The remaining alternative-connection term in
[thermal-screening-flow.md](thermal-screening-flow.md), TF10--TF11,
admits an upper bound with a coefficient tending to zero relative to
the free-variance budget. The argument does not identify that term
with the posterior calibration defect in
[screening-transport-potential.md](screening-transport-potential.md),
ST9. Section 7 proves that such an identification cannot hold in
general, even for a single-site screen.

The new mechanism uses the actual FK bond score. Its negative
exponential tilt changes internal bond odds along a genuine cooling
path, with all physical exterior couplings fixed. An exact
positive-field energy covariance bound makes that score subGaussian
in its lower tail throughout the cooling path. Entropy transport
then bounds the complete screened thermal response.

Here is the finite statement. Let \(D\) be a finite spin graph, with
ferromagnetic internal pair couplings \(J_e\ge0\) and fixed
nonnegative physical boundary fields. Encode the latter by one fixed
plus ghost, retaining every physical edge and its multiplicity.
Let \(\phi_J\) be the resulting ordinary FK law, \(C\) its plus
cluster, and
\[
 \begin{gathered}
 W_f=\sum_{x\in D}f_x{\bf1}_{\{x\in C\}},\qquad f_x\ge0,\qquad
 Q_J^f(t)=\phi_J(e^{-tW_f}),\\
 d\psi_{J,t}=\frac{e^{-tW_f}}{Q_J^f(t)}\,d\phi_J,\qquad
 p_e=1-e^{-2J_e},\\
 m_x=\langle\sigma_x\rangle_J^+,\qquad
 G_{xy}=\langle\sigma_x\sigma_y\rangle_{J,D}^{\rm free},
 \qquad V_f=f^{\mathsf T}Gf.
 \end{gathered}
 \tag{BT1}
\]
The free matrix \(G\) is a comparison kernel on the unchanged
internal graph with zero boundary fields. It is not the law used
to define \(C\), \(Q\), or the screened thermal derivative.

Fix a deterministic internal-edge profile \(r_e\ge0\).
Require \(r_e=0\) whenever \(J_e=0\); zero terms below are then
interpreted as zero. Let \(A_r\) be the symmetric weighted
adjacency matrix, with \((A_r)_{xy}\) equal to the sum of \(r_e\)
over internal physical edges joining \(x\) and \(y\). Thus
\[
 E_r(\sigma)=\sum_e r_e\sigma_{e^-}\sigma_{e^+}
             =\tfrac12\sigma^{\mathsf T}A_r\sigma .
\]
Define
\[
 \boxed{\quad
 K(J,r)=
 4\sum_e\frac{r_e^2}{p_e}
 +\frac12\operatorname{tr}(A_rGA_rG)
 +(A_rm)^{\mathsf T}G(A_rm).
 \quad}
 \tag{BT2}
\]
All terms are finite on this finite graph. The first is genuine
conditional bond noise. In particular it must not be silently
bounded independently of \(J_e\) when \(r_e=1\) and \(J_e\downarrow0\).

Put
\[
 L_r(\omega)=\sum_e\frac{2r_e}{p_e}\omega_e,\qquad
 \Lambda_{J,r}^f(t)=-D_r\log Q_J^f(t),
 \qquad D_r=\sum_e r_e\partial_{J_e}.
\]
Then, for every \(t\ge0\) and every \(\lambda\ge0\),
\[
 \boxed{
 \begin{aligned}
 \log\phi_J\exp[-\lambda(L_r-\phi_JL_r)]
       &\le \tfrac12K(J,r)\lambda^2,\\
 0\le\Lambda_{J,r}^f(t)
       &=\phi_JL_r-\psi_{J,t}L_r\\
       &\le
       \sqrt{2K(J,r)D(\psi_{J,t}\Vert\phi_J)}
        \le \sqrt2\,t\sqrt{V_fK(J,r)} .
 \end{aligned}}
 \tag{BT3}
\]
The last constant uses the already proved origin case of ST5.
An independent use of the centered wired-mass subGaussian bound
gives the same theorem with constant \(2\), as shown below.

For the original critical nearest-neighbor model on
\(D=B_{2R}\subset\mathbb Z^3\), keep all physical exterior couplings
at \(\beta_c\), take \(f={\bf1}_{B_R}\), and write
\[
 V_R=\operatorname{Var}_{\mu_{\beta_c}}S_{B_R},\qquad
 \varepsilon_\ell=\langle\sigma_0\rangle_{B_\ell,\beta_c}^+.
\]
Allow arbitrary \(0\le J_e\le\beta_c\) internally and
\(0\le r_e\le1\), with
\(\sup_{e:r_e>0}r_e^2/p_e\le B<\infty\).
There is a constant \(C_B\), independent of \(R,t,J,r\), such that
\[
 \boxed{
 \begin{aligned}
 0\le\sum_e r_e\mathcal R_{J,e}^f(t)
       &\le\Lambda_{J,r}^f(t)\\
       &\le C_B\,tV_R
          \left[R^{-1/6}+
                 \varepsilon_{\lfloor\sqrt R\rfloor}\right],
 \qquad t\ge0.
 \end{aligned}}
 \tag{BT4}
\]
Here \(\mathcal R_{J,e}^f\) is exactly TF10's nonnegative
alternative-connection remainder, with its actual edge marginal.
Critical magnetization continuity makes the bracket tend to zero.

The hypotheses include the critical box with every internal
coupling \(\beta_c\), arbitrary profiles \(r_e\in[0,1]\), and
uniformly positive internal couplings on the active edges.
They also include \(r_e=J_e/\beta_c\) throughout arbitrary cooling
arrays, with zero edges inactive. They do not assert a uniform
pointwise bound for \(r_e=1\) on an edge at zero coupling.
Section 6 nevertheless gives finite comparisons all the way to
zero couplings, because the score singularity is integrable.

BT4 pays the full thermal upper coefficient left open after ST15,
rather than only the direct bridge contribution. It is an absolute
upper relative to \(tV_R\). It supplies neither a positive lower
fraction of the actual thermal response nor a bound on the
ordinary standardized boundary mean.

## 2. A positive-field Gaussian upper for energy covariance

We need a refinement of the raw zero-field ghost Lebowitz bound:
using only the latter would leave a spurious product of four
magnetizations in the energy variance.

For a finite ferromagnet with nonnegative fields, write
\[
 C_{ab}=\operatorname{Cov}(\sigma_a,\sigma_b),\qquad
 k_{abc}=-\kappa_3(\sigma_a,\sigma_b,\sigma_c)\ge0 .
\]
The disagreement-replica identity behind session 3's PO9--PO10,
before contraction, is
\[
 \kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
 =8\operatorname{Cov}(Q_aQ_b,T_cT_d)
       +2(m_c k_{abd}+m_d k_{abc}),
 \qquad
 Q_x=\frac{\sigma_x-\sigma'_x}{2},\quad
 T_x=\frac{\sigma_x+\sigma'_x}{2}.
\]
The two replicas are independent and have the same physical law.

For completeness, the sign needed here has the same exact
scope as the imported Lebowitz result. Conditional on the
disagreement set \(D_*=\{x:\sigma_x\ne\sigma'_x\}\), the \(Q\)
spins have a zero-field ferromagnetic law with doubled
couplings on \(D_*\). The \(T\) spins have doubled couplings
and doubled nonnegative fields on its complement. They are
conditionally independent. The conditional expectation of
\(Q_aQ_b\) increases with \(D_*\), and that of \(T_cT_d\)
decreases. The disagreement-set law is associated by the
published theorem. Their covariance is therefore nonpositive.
If labels repeat, the corresponding square is an occupancy
indicator, with the same monotonicity. No distinct-label
assumption is needed.

Consequently, for any choice of the last two labels,
\[
 \kappa_4(a,b,c,d)\le2(m_c k_{abd}+m_d k_{abc}).
\]
Average over the six choices of the unordered last pair,
counting labeled slots even when sites coincide. Each
\(m_a k_{bcd}\) occurs three times, with coefficient two.
Thus
\[
 \boxed{\quad
 \kappa_4(a,b,c,d)
       \le m_a k_{bcd}+m_b k_{acd}
                    +m_c k_{abd}+m_d k_{abc}.
 \quad}
 \tag{BT5}
\]
This is an upper bound, not a nonpositive sign assertion for
the fourth cumulant in a physical field.

Expand the covariance of two energy monomials into centered
cumulants. Its fourth cumulant and four negative \(m\,k\)
terms cancel against BT5. The result is
\[
 \begin{aligned}
 0\le\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v)
 \le{}&
 C_{xu}C_{yv}+C_{xv}C_{yu}\\
 &+m_xm_uC_{yv}+m_xm_vC_{yu}\\
 &+m_ym_uC_{xv}+m_ym_vC_{xu}.
 \end{aligned}
\]
The lower sign is GKS. Summing with nonnegative edge weights,
and using the stated symmetric-adjacency convention, gives
\[
 \boxed{\quad
 \operatorname{Var}(E_r)
 \le \frac12\operatorname{tr}(A_rCA_rC)
                 +(A_rm)^{\mathsf T}C(A_rm).
 \quad}
 \tag{BT6}
\]
This is exactly the covariance expression of a Gaussian
quadratic energy with covariance \(C\) and mean \(m\), used
as an upper bound. It does not assert that the spin law is
Gaussian. The proof works on every finite inhomogeneous pair
graph and through hard plus-pin limits. Only nonnegative
physical fields are used in this section.

Under any reduction of the internal couplings from \(J\),
with the physical exterior fields fixed, GKS and GHS give
\[
 0\le m_{\rm cooled}\le m,\qquad
 0\le C_{\rm cooled}\le G_{\rm cooled}^{\rm free}\le G
\]
entrywise. The last two terms of BT2 therefore dominate
BT6 for every profile obtained by decreasing the individual
\(r_e\)'s along such a cooling path.

## 3. Negative bond-score tilts are physical cooling

Fix the coefficients \(2r_e/p_e\) at their values in BT1.
For \(\lambda\ge0\), define the actual tilted bond law
\[
 d\phi_{J,\lambda}^{\,r}
 =\frac{e^{-\lambda L_r}}{\phi_Je^{-\lambda L_r}}\,d\phi_J .
\]
This is again an ordinary random-cluster law. Indeed its
internal edge odds satisfy
\[
 \boxed{
 \frac{p_e(\lambda)}{1-p_e(\lambda)}
   =\frac{p_e}{1-p_e}
          \exp\!\left[-\frac{2\lambda r_e}{p_e}\right],
 \qquad
 J_e(\lambda)=\frac12\log\!\left[
  1+(e^{2J_e}-1)e^{-2\lambda r_e/p_e}\right].
 }
 \tag{BT7}
\]
Inactive edges stay unchanged. Every active coupling remains
in \([0,J_e]\) for all \(\lambda\ge0\). The cluster factor
is unchanged, and no exterior edge is modified. In particular
this argument never extrapolates a linear cooling coordinate
into an antiferromagnetic coupling.

Use the Edwards--Sokal coupling at \(J(\lambda)\). Conditional
on the spins, the physical bonds are independent and an
internal bond is open with probability
\(p_e(\lambda){\bf1}_{\{\sigma_x=\sigma_y\}}\).
Therefore
\[
 \begin{aligned}
 \mathbb E[L_r\mid\sigma]
   &=\sum_e\frac{r_ep_e(\lambda)}{p_e}
       +\sum_e\frac{r_ep_e(\lambda)}{p_e}\sigma_x\sigma_y,\\
 \mathbb E\operatorname{Var}(L_r\mid\sigma)
   &\le4\sum_e\frac{r_e^2}{p_e},\\
 \operatorname{Var}_{\phi_{J,\lambda}^{\,r}}(L_r)
   &\le4\sum_e\frac{r_e^2}{p_e}
       +\operatorname{Var}_{\mu_{J(\lambda)}^+}
             (E_{r(\lambda)}),\qquad
 r_e(\lambda)=r_e\frac{p_e(\lambda)}{p_e}\le r_e .
 \end{aligned}
 \tag{BT8}
\]
BT6 and the monotone reference bounds following it show that
this last variance is at most \(K(J,r)\), uniformly for
all \(\lambda\ge0\).

Set
\(H(\lambda)=\log\phi_J\exp[-\lambda(L_r-\phi_JL_r)]\).
Then \(H(0)=H'(0)=0\) and
\[
 H''(\lambda)
   =\operatorname{Var}_{\phi_{J,\lambda}^{\,r}}(L_r)
   \le K(J,r).
\]
Two integrations prove the first line of BT3. Its all-\(\lambda\)
scope is the reason no clipping error is needed in the entropy
transport step. This is stronger than using only the energy
variance at the initial coupling.

## 4. Transport from screening entropy

Differentiate the original FK edge weights, with source,
boundary, and coefficients \(r\) frozen. Since
\[
 \partial_{J_e}\log
       [p_e^{\omega_e}(1-p_e)^{1-\omega_e}]
       =2\omega_e/p_e-2,
\]
normalization cancels the constants and gives
\[
 \Lambda_{J,r}^f(t)=\phi_JL_r-\psi_{J,t}L_r .
\]
Both \(L_r\) and \(W_f\) increase with the full bond
configuration. Original-law FKG gives the nonnegative sign.
No association is assigned to the full screened bond law.

For any \(\lambda>0\), the entropy variational inequality
and BT3's first line yield
\[
 \phi_JL_r-\psi_{J,t}L_r
 \le\frac{D(\psi_{J,t}\Vert\phi_J)}{\lambda}
                            +\frac{K(J,r)\lambda}{2}.
\]
Optimization over all positive \(\lambda\) proves the middle
upper bound of BT3.

The precise source entropy budget is
\[
 \boxed{
 \begin{aligned}
 D(\psi_{J,t}\Vert\phi_J)
       +D(\phi_J\Vert\psi_{J,t})
 &=t\,[\phi_JW_f-\psi_{J,t}W_f]\\
 &\le t^2 V_f .
 \end{aligned}}
 \tag{BT9}
\]
This is the ordinary-origin case of ST5, equivalently TU2's
original screening mean-displacement bound. Both relative
entropies concern the full original bond laws; their density
ratio is a function of \(C\). There is no extra hidden
conditional-bond entropy. BT9 proves the displayed constant
\(\sqrt2\) in BT3.

The following independent argument records the proof's
dependence on that sharper comparison. The ordinary centered
wired mass has the already paid subGaussian envelope
\[
 g(t)=\log\phi_J e^{-t(W_f-\phi_JW_f)},\qquad
 0\le g(t)\le\tfrac12t^2V_f .
\]
It follows from Edwards--Sokal conditional Jensen and the
arbitrary-real-field covariance domination of the spin
linear statistic, as recorded in CC11--CC12. Convexity gives
\[
 D(\psi_{J,t}\Vert\phi_J)=t g'(t)-g(t)
     \le g(2t)-2g(t)\le2t^2V_f .
\]
This would give \(2t\sqrt{V_fK}\) in BT3 without using ST5.
The pointwise thermal gain therefore does not depend on
an optimal entropy constant.

The new variance proxy is for the bond score, not for a
screened spin energy at a mixed-sign field. All energy
variance estimates in Sections 2--3 concern ordinary
nonnegative-field plus laws at genuinely cooled couplings.

## 5. Full-box geometry and the alternative-connection sum

Return to the original model and the notation preceding BT4.
The additional original-model inputs here are the already
adopted infrared/MMS bound and reflected lower variance:
\[
 G_{\beta_c}(x,y)\le\frac{C}{1+|x-y|_\infty},
 \qquad V_R\ge cR^{13/3},\qquad V_{2R}\le64V_R.
\]
These are not postulated scaling exponents. They have the
source scope recorded in ST15 and session 2's BL5--BL11.

For \(0\le r_e\le1\), the weighted adjacency has operator
norm at most six. Entrywise comparison with the critical
kernel, or a Hilbert--Schmidt estimate, gives
\[
 \operatorname{tr}(A_rGA_rG)
 \le36\sum_{x,y\in B_{2R}}G_{\beta_c}(x,y)^2
 \le CR^4.
\]
For \(1\le\ell\le R/4\), let
\[
 S_\ell=\{x\in B_{2R}:|x|_\infty\ge2R-\ell\}.
\]
This is a bookkeeping split only; no holes or interactions
are introduced. Critical plus-domain comparison bounds
\(m_x\) by \(\varepsilon_\ell\) off this strip.
Consequently
\[
 (A_rm)_x\le6\varepsilon_\ell+
                         6{\bf1}_{S_{\ell+1}}(x).
\]

We use a sharper strip variance than its full-volume
susceptibility bound. The strip lies in a union of six
coordinate slabs of thickness \(O(\ell+1)\).
At any fixed normal coordinate, the two-dimensional
transverse sum of \(1/(1+|x-y|_\infty)\) over a square of
side \(O(R)\) is \(O(R)\), uniformly in the location of
\(x\). Summing its \(O(\ell+1)\) normal coordinates proves
\[
 \sup_{x\in B_{2R}}\sum_{y\in S_{\ell+1}}
                 G_{\beta_c}(x,y)\le C(\ell+1)R.
\]
Since \(|S_{\ell+1}|\le C(\ell+1)R^2\), this yields
\[
 \boxed{
 \operatorname{Var}_{\mu_{\beta_c}}S_{S_{\ell+1}}
       \le C(\ell+1)^2R^3,\qquad
 (A_rm)^{\mathsf T}G(A_rm)
       \le C\left[\varepsilon_\ell^2V_R+
                            (\ell+1)^2R^3\right].
 }
 \tag{BT10}
\]
The second estimate uses quadratic Cauchy--Schwarz for the
positive semidefinite critical covariance matrix, and the
fixed-box comparison \(V_{2R}\le64V_R\).

The conditional bond noise is at most \(C_B R^3\).
Therefore
\[
 \boxed{
 \begin{aligned}
 K(J,r)&\le C_B R^3+CR^4+
            C\varepsilon_\ell^2V_R+C(\ell+1)^2R^3,\\
 \frac{K(J,r)}{V_R}
   &\le C_B\left[
       R^{-1/3}+\varepsilon_\ell^2+
                            (\ell+1)^2R^{-4/3}\right].
 \end{aligned}}
 \tag{BT11}
\]
Take \(\ell=\lfloor\sqrt R\rfloor\), which is admissible
for sufficiently large \(R\). The displayed upper is
\(C_B[R^{-1/3}+\varepsilon_{\lfloor\sqrt R\rfloor}^2]\).
Also \(V_f\le V_R\) by free coupling and volume comparison.
This proves BT4 from BT3.

For active positive couplings TF11 is the exact identity
\[
 \Lambda_{J,r}^f(t)
 =\sum_e r_e(1+\tanh J_e)\Xi_{J,e}^f(t)
                  +\sum_e r_e\mathcal R_{J,e}^f(t),
 \qquad \Xi_{J,e}^f,\mathcal R_{J,e}^f\ge0.
\]
Thus BT4 controls the entire previously unpaid remainder.
It does not replace its definition by a new statistic.

If \(r_e=J_e/\beta_c\), then \(0\le r_e\le1\) and
\[
 \frac{r_e^2}{p_e}
   =\frac{J_e^2}{\beta_c^2(1-e^{-2J_e})}
\]
is uniformly bounded on \(0\le J_e\le\beta_c\), with limit
zero at \(J_e=0\). This is a genuine extension through
inhomogeneous zero couplings, for that multiplicative
direction. It does not remove the active-edge qualification
for an arbitrary additive derivative.

## 6. Finite comparisons and zero-coupling endpoints

There is also a finite cooling statement with the actual
coupling-dependent free kernel retained. Let \(J(s)\) be
a piecewise continuously differentiable decreasing path,
\(r(s)=-J'(s)\ge0\), with physical exterior fixed.
Keep the source and its normalization fixed along the path.
Whenever active couplings are positive, BT3 integrates to
\[
 \boxed{
 0\le\log\frac{Q_{J(s_1)}^f(t)}{Q_{J(s_0)}^f(t)}
 \le\sqrt2\,t\int_{s_0}^{s_1}
                  \sqrt{V_f(J(s))K(J(s),r(s))}\,ds .
 }
 \tag{BT12}
\]
An endpoint with zero couplings is permitted when the
displayed integral is finite; take the finite-graph
continuous limit after integration. The integrand retains
the actual shrinking free kernel \(G_{J(s),D}\) and actual
ordinary plus mean \(m_{J(s)}\). This does not introduce
a screened-complement spin law.

For a fully explicit original-box consequence, let
\[
 0\le J^-\le J^+\le\beta_c,\qquad
 \delta=\max_e(J_e^+-J_e^-).
\]
Take the straight path \(J(s)=J^+-s(J^+-J^-)\),
\(0\le s<1\), and \(r_e=J_e^+-J_e^-\).
For a constant depending only on \(\beta_c\),
\[
 p_e(s)\ge cJ_e(s)\ge c(1-s)r_e,\qquad
 \sum_e\frac{r_e^2}{p_e(s)}
                  \le\frac{C\delta R^3}{1-s}.
\]
The other two terms of BT2 are at most
\[
 C\delta^2\left[R^4+
          \varepsilon_{\lfloor\sqrt R\rfloor}^2V_R\right]
\]
by BT10--BT11 with the factor \(\delta\) kept in the
adjacency matrix. The square-root singularity is integrable.
Hence, for every \(t\ge0\),
\[
 \boxed{
 \begin{aligned}
 0\le\log\frac{Q_{J^-}^{\,{\bf1}_{B_R}}(t)}
                 {Q_{J^+}^{\,{\bf1}_{B_R}}(t)}
 &\le Ct\sqrt{V_R}\left[
       \sqrt\delta\,R^{3/2}
       +\delta R^2
       +\delta\varepsilon_{\lfloor\sqrt R\rfloor}\sqrt{V_R}
                                      \right]\\
 &\le CtV_R\left[
       \sqrt\delta\,R^{-2/3}
       +\delta\bigl(R^{-1/6}
                    +\varepsilon_{\lfloor\sqrt R\rfloor}\bigr)
                                      \right].
 \end{aligned}}
 \tag{BT13}
\]
If \(\delta=0\), both sides are zero. This includes complete
internal cuts and arbitrarily small initial internal
couplings. It does not assign a bounded additive score at a
zero edge; the limit is paid by its integral.

If the active initial couplings are at least \(j_*>0\) and
\(\delta\le j_*/2\), the entire path has \(p_e(s)\ge c_{j_*}>0\).
The conditional noise is then \(O(\delta^2R^3)\), and BT13
improves to
\[
 0\le\log\frac{Q_{J^-}(t)}{Q_{J^+}(t)}
 \le C_{j_*}\delta\,t\sqrt{V_R}
       \left[R^2+\varepsilon_{\lfloor\sqrt R\rfloor}\sqrt{V_R}\right]
 \le C_{j_*}\delta\,tV_R
     \left[R^{-1/6}+\varepsilon_{\lfloor\sqrt R\rfloor}\right].
\]
This finite statement has no additive \(t^2V_R\) term. Its
proof is complementary to an endpoint comparison based only
on centered wired-mass concentration: it pays a score
variance all along a physical cooling path.

In particular, start at the critical internal profile and take
\(t=T/\sqrt{V_R}\), with \(T>0\) fixed. Every ordered cooling
change satisfying
\[
 \delta_R\le
 \frac{a}{R^2+\varepsilon_{\lfloor\sqrt R\rfloor}\sqrt{V_R}}
\]
has log screening cost at most \(C aT\), for large \(R\).
The smallness condition keeps the path above \(\beta_c/2\),
so the uniform positive-coupling estimate applies. This gives
a bounded-cost comparison window, but no independently
controlled screening endpoint within that window.

## 7. Why the posterior defect alone cannot pay the remainder

The new estimate leaves a useful exact limitation on a
different proposed route. Take an original ordinary-plus
physical graph with two adjacent lattice vertices \(x,y\),
internal coupling \(J_e>0\), and every physical exterior
bond positive and finite. Retain all five exterior bonds
at each vertex; after exterior wiring their multiplicity
is still present. Screen only \(x\), with strength \(h>0\).
Put
\[
 a=1-e^{-h},\qquad m=\phi_J(x\leftrightarrow g),\qquad
 Q(h)=1-am.
\]

The calibrated physical negative field has
\(u=\operatorname{atanh}a\). Its free-formation correction
on any complement \(S=D\setminus C\) is either one, if
\(x\notin S\), or
\(\mu_S^{\rm free}(1+a\sigma_x)=1\), if \(x\in S\).
The screened wired-set law and the calibrated physical
plus-cluster law therefore agree exactly. Every comparison
bias \(d_{\varnothing,h{\bf1}_x}(f)\) vanishes.

The same is true after hard avoidance of \(x\), because
\(2\mu_D^{\rm free}(\sigma_x=+)=1\). Consequently the
single-site terminal-avoidance posterior in ST8--ST10 has
zero bias and zero total ST9 defect budget at every
horizon, for every observed nonnegative \(f\).

Nevertheless let \(Z_e\) be the actual alternative
connection event from TF8. In this two-site physical
graph it says that both vertices connect to the exterior
using their exterior bonds. Thus \(Z_e=1\) implies
\(x\leftrightarrow g\), and finite energy gives
\(0<\phi_JZ_e\) and \(m<1\). TF10 is exactly
\[
 \boxed{\quad
 \mathcal R_e(h)=
   \frac{(1-\tanh J_e)a}{1-am}
             \,\phi_J(Z_e)(1-m)>0 .
 \quad}
 \tag{BT14}
\]
This uses the actual edge marginal, not a law obtained by
deleting the interaction. The identity follows directly
from
\(\mathbb E[e^{-hI_x}\mid\eta]
       =1-a\,\mathbb E[I_x\mid\eta]\).
It rules out a universal domination of the thermal
remainder by the ST9 defect budget alone. It does not rule
out a target-specific comparison with an additional term
or an explicit inverse-horizon factor.

There is also a general small-screen mismatch on any fixed
finite graph. Let the screen be \(tw\), and define
\[
 P_w(C)=\sum_{i<j}w_iw_j
       {\bf1}_{\{i,j\notin C\}}\,G_{D\setminus C}(i,j).
\]
The actual free-complement law and zero-field symmetry give
the analytic expansion
\[
 R_{D\setminus C}(1-e^{-tw})
             =1+t^2P_w(C)+O(t^3).
\]
Using the exact calibrated density relation from SC12,
\[
 \begin{aligned}
 d_{\varnothing,tw}(f)
   &=-t^2\operatorname{Cov}_{\phi_J}(W_f,P_w(C))
                      +O(t^3),\\
 \mathcal R_e^w(t)
   &=t(1-\tanh J_e)
             \operatorname{Cov}_{\phi_J}(W_w,Z_e)+O(t^2).
 \end{aligned}
 \tag{BT15}
\]
All constants here may depend on the fixed graph and
weights. No uniform-in-scale Taylor remainder is claimed.
The first coefficient is nonnegative, because \(P_w(C)\)
decreases with \(C\). The second is nonnegative by original
FKG and is strictly positive in BT14's example.

For clarity, the exact physical partition identity retains
the unmatched first-order term. Let
\(p_i=1-e^{-tw_i}\), \(u_i=\operatorname{atanh}p_i\),
and \(r_t(C)=R_{D\setminus C}(p)\). If
\(Z_J^+( -u)\) is the spin partition function with the same
physical exterior and the additional negative field
\(-u\), then
\[
 \frac{Z_J^+(-u)}{Z_J^+(0)}
       =\left(\prod_i\cosh u_i\right)
          Q_J^w(t)\,\psi_{J,t}r_t .
\]
For a deterministic thermal direction,
\[
 \boxed{\quad
 \Lambda_{J,r}^w(t)=
 \langle E_r\rangle_J^+
 -\langle E_r\rangle_{J,-u}^{+}
 +D_r\log(\psi_{J,t}r_t).
 \quad}
 \tag{BT16}
\]
The last term is \(O(t^2)\) on a fixed finite graph.
The physical energy difference carries the ordinary
linear thermal response. It need not vanish when the
formation correction is one.

No sign for the last term, or mixed-field GHS assertion,
is used. BT3 bounds the full left side by a different
physical cooling experiment, avoiding precisely this
unpaid mixed-field derivative.

## 8. What remains

The initial ordinary mean is still unknown at the required
normalization. BT4 says that the normalized thermal score
has a coefficient tending to zero compared with \(tV_R\);
it does not give a scale-uniform value of
\(\phi_{\beta_c}W_R/\sqrt{V_R}\).

At \(t=T/\sqrt{V_R}\), BT4 gives an upper of order
\[
 T\sqrt{V_R}
       \left[R^{-1/6}+
              \varepsilon_{\lfloor\sqrt R\rfloor}\right].
\]
This is smaller than the previous \(O(T\sqrt{V_R})\)
volume-variance envelope, but can still diverge. A cooling
interval wide enough to reach an independently controlled
screening endpoint, while paying an order-one normalized
cost, has not been established. The same issue is visible
in the finite metric length BT12. Neither critical
continuity nor the reflected lower variance alone
supplies that interval.

The hard-avoidance sum of the actual shrinking free kernel
in ST7 and ST11 remains a distinct geometric question.
BT12 uses a deterministic physical cooling kernel; it
does not replace a randomly punctured complement by a
box kernel. The conditional third-cumulant thermal saving
in TC22 is also not obtained by differentiating BT3
twice in the source: no such inference is made.

The positive adjacent fraction of CC, ST15's direct bridge
bound, and the present bound for the full alternative
connection sum are all paid. The ordinary boundary load,
a uniform lower quantile, a Binder floor, and the complete
conformal-limit target remain unresolved.

## Sources, adopted scope, and targeted concurrent comparison

- J. L. Lebowitz, *GHS and other Inequalities*,
  Communications in Mathematical Physics 35 (1974), 87--92,
  [primary text](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf),
  identity (2.3), Theorem (2.5a), and its associated
  disagreement-set proof. The finite nonnegative-field
  identity and sign are adopted in the exact scope already
  read in session 3's
  [pin-driver-onset.md at f76b3397](https://github.com/TheorySwampland/ising-model-cache/blob/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-driver-onset.md),
  PO9--PO10. That note was read in full for this continuation.
  Section 2 here writes the uncontracted identity, its
  repeated-mark scope, the six-pair averaging, and the
  complete energy covariance expansion. There is no
  positive-field fourth-cumulant sign assumption.
- [Thermal source comparison](thermal-source-comparison.md),
  TU2, and [screening transport potential](screening-transport-potential.md),
  ST5: the actual ordinary-origin screening displacement
  and full-bond entropy budget used in BT9.
  [Screening concentration and cancellation](screening-concentration-and-cancellation.md),
  CC11--CC12, supplies the independent centered
  subGaussian route. Its spin covariance input is
  Ding--Song--Sun,
  [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3, including arbitrary real fields; that
  stronger field scope is needed only for this independent
  centered-source proof, not for BT5--BT8.
- [Thermal screening flow](thermal-screening-flow.md),
  TF8--TF12: the exact actual-marginal alternative connection
  remainder and the decomposition of the thermal derivative.
  No screened full-bond FKG statement is imported or used.
- [Screened-cluster susceptibility](screened-cluster-susceptibility.md),
  SC12, and ST8--ST10: the calibrated physical density,
  single-avoidance identity, and posterior defect budget
  used in BT14--BT16. The original free-complement law is
  retained in the formation polynomial.
- Session 2,
  [boundary-load.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md),
  BL5--BL11, and its already adopted
  Duminil-Copin--Panis
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  Theorem 1.3/(1.13), infrared estimate and MMS comparison:
  \(V_R\ge cR^{13/3}\) and
  \(G_{\beta_c}(x)\le C/(1+|x|_\infty)\).
  These additional original-model bounds are used in
  Sections 5--6. The finite theorem BT3 does not require them.
  The qualitative limit \(\varepsilon_\ell\to0\) is the
  already adopted critical magnetization continuity
  theorem of Aizenman--Duminil-Copin--Sidoravicius,
  [primary text](https://www.unige.ch/~duminil/publi/Ising3d.pdf).
- A targeted concurrent read covered session 6's complete
  [quadratic-thermal-source-control.md at dbd7f421](https://github.com/TheorySwampland/ising-model-cache/blob/dbd7f421b826bcaad5a90c724d0bde2847fcf375/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/quadratic-thermal-source-control.md),
  blob c96f7d4840a6acfc7c7f2150628e8cb857963655.
  QT2--QT14 controls a symmetric zero-field spin-source
  response by its actual quadratic response using a
  free-ghost CJN inequality and an ODE. QT24--QT27 gives
  an ordered own-variance source comparison. Its stated
  quartic extension concerns a fixed single-site law.
  Those conclusions are not imported here. They concern
  different source laws from the ordinary plus wired-mass
  screening, the bond-log-odds lower-tail experiment, and
  the positive-field energy variance proved above.

