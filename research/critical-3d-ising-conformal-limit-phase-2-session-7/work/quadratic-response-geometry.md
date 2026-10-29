# Radial transport and the geometry of the remaining critical response

**Tenth-batch continuation.** [calibration-variation.md](calibration-variation.md), CV26–CV35, strengthens QG65–QG70: the same finite HF curves can be selected uniformly close to the continuous critical curve, with weighted variation bounds and uniform observation-source susceptibility divergence. [low-color-transport.md](low-color-transport.md), LT13–LT31, pays the complete physical conditional-kernel response, including the interaction drift, and closes the integrated color-at-least-eight score budget. Its full-kernel scalar coefficient is distinct from the quantile-only kinematic coefficient below; the low-color bulk response remains.

**Eighth-batch continuation.** [bulk-response-quotient.md](bulk-response-quotient.md), BR17–BR35, integrates the complete conditional-cumulant correction as an endpoint term. Physical normalized moments and log-variance ratios reduce to those of the exact conditional-mean field with cost \(C_p(\tau_-/\chi_-+\tau_+/\chi_+)\), without a variation bound on the calibration curve. QG48's one-source conditional interaction covariance is retained in the full odd drift \(D_\tau m\); its higher contractions and the corresponding sign-law covariance are combined exactly. The pointwise transport estimates below remain valid, while the reduced unpaid response is now the full conditional-mean drift and complete sign score.

Date: 2026-10-29 (UTC), seventh exploration batch. Status: new author derivations, not independently reviewed or formally certified.

This note continues [score-transport-identities.md](score-transport-identities.md), without differentiating the infinite-volume critical curve. It gives an exact local transport representation of the remaining quadratic score. The singular radial velocity has a short-range conditional fluctuation. In normalized polynomial transport this fluctuation costs \(C/\chi_{\rm eff}\), uniformly as softness tends to zero: conditional centering pairs its apparent \(\tau^{-1/2}\) singularity with an ordinary amplitude fluctuation of size \(\tau^{1/2}\).

This pays a real part of the source and scalar-amplitude response. The interaction-score covariance and the spin projection of the conditional mean velocity remain. A separate, exact source-level Fisher decomposition identifies a normal/tangent compatibility condition; an independent-site example explains why replacing it by the microscopic Fisher norm loses the averaging mechanism.

## 1. An exact one-site transport

Let \(\tau=g^{-1}>0\), and write
\[
 V_\tau(x)=\frac{(x^2-1)^2}{\tau},\qquad
 \nu_\tau(dx)=Z_\tau^{-1}e^{-V_\tau(x)}\,dx,\qquad
 m_2(\tau)=\int x^2\,d\nu_\tau .
 \tag{QG1}
\]
The symbol \(V_\tau(x)\) in this section is a potential, not a source variance. For \(x\ge0\) define
\[
 a_\tau(x)=e^{V_\tau(x)}
       \int_x^\infty [u^2-m_2(\tau)]e^{-V_\tau(u)}\,du,
 \qquad a_\tau(-x)=-a_\tau(x).
 \tag{QG2}
\]
The integral in QG2 is zero at \(x=0\), by symmetry and the definition of \(m_2\). Thus the odd extension is smooth there. Direct differentiation gives
\[
 V_\tau'(x)a_\tau(x)-a_\tau'(x)=x^2-m_2(\tau).
 \tag{QG3}
\]
Define the odd velocity
\[
 \boxed{v_\tau(x)=\frac{x}{4\tau}-\frac{a_\tau(x)}{\tau^2}.}
 \tag{QG4}
\]
One-site integration by parts gives
\[
 \mathbb E_{\nu_\tau}(x^4-x^2)=\tau/4,
 \quad
 \mathbb E_{\nu_\tau}(x^2-1)^2=1-m_2(\tau)+\tau/4.
\]
Consequently QG3 implies the exact Stein equation
\[
 \boxed{
 V_\tau'v_\tau-v_\tau'
 =\tau^{-2}\big[(x^2-1)^2-
                    \mathbb E_{\nu_\tau}(x^2-1)^2\big].}
 \tag{QG5}
\]
Equivalently,
\[
 \partial_\tau\nu_\tau=-\partial_x(v_\tau\nu_\tau),
 \qquad
 \frac d{d\tau}\mathbb E_{\nu_\tau}f
                  =\mathbb E_{\nu_\tau}[v_\tau f'].
 \tag{QG6}
\]
There is zero flux at zero, since \(v_\tau(0)=0\). This is the quantile transport of the positive radial prior, extended oddly; it preserves the sign of a transported coordinate. For example, if \(F_\tau^+\) is the positive-half-line distribution function, then
\[
 v_\tau(x)=-\frac{\partial_\tau F_\tau^+(x)}
                         {\partial_xF_\tau^+(x)},\qquad x>0.
 \tag{QG7}
\]
No claim that this transport preserves a Gibbs interaction is being made.

## 2. Exact finite-graph score transport

Let \(G=(\mathcal V,\mathcal E)\) be a finite free graph of maximum degree \(D\), and let
\[
 d\mu_{\tau,\beta}(\phi)\ \propto\
 \exp\{\beta E(\phi)\}\prod_{x\in\mathcal V}\nu_\tau(d\phi_x),
 \qquad E(\phi)=\sum_{\{x,y\}\in\mathcal E}\phi_x\phi_y .
 \tag{QG8}
\]
The discussion also applies to periodic graphs. Along a finite \(C^1\) path \(\beta(\tau)\), put
\[
 \mathscr B_\tau(\phi)=\beta'(\tau)E(\phi)
   +\beta(\tau)\sum_{\{x,y\}\in\mathcal E}
       [v_\tau(\phi_x)\phi_y+\phi_xv_\tau(\phi_y)],
 \quad
 L_vF=\sum_xv_\tau(\phi_x)\partial_{\phi_x}F .
 \tag{QG9}
\]
All edges are counted once. Then
\[
 \boxed{\frac d{d\tau}\mathbb EF
       =\mathbb E L_vF+\operatorname{Cov}(F,\mathscr B_\tau).}
 \tag{QG10}
\]
To prove this, write the Gibbs divergence of the vector field \(v\):
\[
 \delta_\mu v=
 \sum_x\big[v_\tau(\phi_x)\partial_{\phi_x}H
                           -v_\tau'(\phi_x)\big].
\]
By QG5,
\[
 \delta_\mu v
 =\tau^{-2}\left\{Q-|\mathcal V|\mathbb E_{\nu_\tau}(x^2-1)^2\right\}
       -\beta\sum_{\{x,y\}}
           [v_\tau(\phi_x)\phi_y+\phi_xv_\tau(\phi_y)] .
\]
Its expectation is zero, and \(\mathbb E[(\delta_\mu v)F]=\mathbb E L_vF\). Centering the preceding identity proves QG10.

Thus the mass/dilation singularities in ST8 have been combined *before* estimating a covariance. The result is an exact local spin velocity and an exact interaction score. In fixed quantile coordinates, QG9 is simply the derivative of the physical pair interaction.

Let \(X_u=\sum_xu_x\phi_x\), \(w\ge0\), and
\[
 \mathcal V_w=\mathbb E X_w^2>0,\qquad
 \chi_{\rm eff}=\mathcal V_w/\|w\|_2^2 .
 \tag{QG11}
\]
For \(F=\prod_{j=1}^pX_{u_j}\), with \(|u_j|\le w\), define
\[
 \mathcal T_{F,w}(v)=\mathcal V_w^{-p/2}
 \left\{\mathbb E L_vF-
       \frac p2\frac{\mathbb EF}{\mathcal V_w}
                                      \mathbb E L_vX_w^2\right\}.
 \tag{QG12}
\]
The normalized response is exactly
\[
 \frac d{d\tau}\frac{\mathbb EF}{\mathcal V_w^{p/2}}
 =\mathcal T_{F,w}(v)
       +\mathcal V_w^{-p/2}\mathcal C_{F,w}(\mathscr B_\tau),
 \tag{QG13}
\]
where \(\mathcal C\) is ST10. A velocity \(v_x=c\phi_x\) makes QG12 zero, at every volume.

Fixed exterior amplitudes create a linear term \(\sum_x h_x(\tau)\phi_x\) in the log weight. In that case QG9 additionally contains
\[
 \sum_x[h_x'(\tau)\phi_x+h_x(\tau)v_\tau(\phi_x)].
 \tag{QG14}
\]
This is the complete boundary-field contribution. The estimates below use zero field and free or periodic boundary unless explicitly stated otherwise.

## 3. Conditional velocity estimates with uniform constants

The following estimates concern amplitudes conditional on an arbitrary complete sign record. They make no high-temperature assumption about those signs.

**Theorem QG-V.** Fix a maximum degree \(D\), a coupling bound \(B<\infty\), a support exponent \(\kappa<\infty\), and a moment order \(p<\infty\). There are \(\tau_0>0\) and finite constants depending only on these quantities such that the following statements hold on every finite free graph, for \(0<\tau\le\tau_0\), \(0\le J_{xy}\le B\), and every sign record \(s\). Set
\[
 m_x(s)=\mathbb E[\phi_x\mid s],\quad
 \bar v_x(s)=\mathbb E[v_\tau(\phi_x)\mid s],\quad
 \xi_x=\phi_x-m_x(s),\quad
 \eta_x=v_\tau(\phi_x)-\bar v_x(s).
 \tag{QG15}
\]
For every real coefficient vector \(u\),
\[
 \boxed{
 \|\xi_u\|_{L^p(\mu(\cdot\mid s))}
             \le C_p\sqrt{\tau}\,\|u\|_2,\qquad
 \|\eta_u\|_{L^p(\mu(\cdot\mid s))}
             \le C_p\tau^{-1/2}\|u\|_2.}
 \tag{QG16}
\]
The first bound is CN5. The second is new here. In particular,
\[
 \sup_x\sum_y|\operatorname{Cov}(v_\tau(\phi_x),
                      v_\tau(\phi_y)\mid s)|\le C/\tau .
 \tag{QG17}
\]
Moreover, the conditional mean has a complete quasilocal expansion
\[
 \boxed{\bar v_x(s)=
             \frac{\sum_{y\sim x}J_{xy}s_y-3s_x}{16}
                               +\mathcal R_{\tau,x}(s),}
 \tag{QG18}
\]
with an exponentially weighted rooted support norm
\[
 \sup_x\sum_{S\ni x} e^{\kappa|S|}
                  \|\mathcal R_{\tau,x;S}\|_\infty\le C\tau.
 \tag{QG19}
\]
Supports may be enlarged to connected closed neighborhoods as in LE21–LE22. The constants are constructive in the integral and cluster bounds below; no numerical optimality is asserted.

### 3.1 One-site bounds for the new marked observable

Put \(t=\sqrt{\tau/8}\) and \(r=1+tz>0\). The radial density, before bounded linear tilts, is
\[
 q_t(z)\,dz=I_t(0)^{-1}
       e^{-z^2/2-tz^3/2-t^2z^4/8}\mathbf1_{\{z>-1/t\}}\,dz .
 \tag{QG20}
\]
Its exponent is at least \(z^2/8\), as in CN8. Direct expansion of QG7 gives, in every fixed weighted \(L^p\) norm used below,
\[
 v_\tau(s(1+tz))
 =s\left\{\frac{z}{16t}-\frac{z^2+2}{32}
           +t\left(\frac{z^3}{32}+\frac{3z}{16}\right)\right\}
                      +O_{L^p}(t^2).
 \tag{QG21}
\]
Here the allowed weights are the absolute normalized tilted densities
\[
 I_t(\zeta)^{-1}e^{-z^2/2-tz^3/2-t^2z^4/8+\zeta z+L t^2z^2},
 \qquad |\zeta|\le A ,
\]
with fixed \(A,L,p\), and absolute value used for complex \(\zeta\).

For completeness, the first terms can be computed without inverting QG2. If \(u_t(z)\) is the quantile velocity of \(q_t\) in the variable \(t\), then
\[
 v_\tau(1+tz)=\frac{z+t u_t(z)}{16t}.
\]
Writing \(\varphi\) for the standard Gaussian density, the density expansion is
\[
 q_t(z)=\varphi(z)\left[
 1-\frac t2z^3+
 t^2\left\{\frac{z^6-z^4}{8}-\frac32\right\}\right]+O(t^3).
\]
The corresponding integrated coefficients divided by \(\varphi(z)\) are
\[
 \frac{z^2+2}{2},\qquad
 -\frac{z^5+4z^3+12z}{8}.
\]
Using \(u_t=-(\partial_tF_t)/q_t\) therefore gives
\[
 u_t(z)=-\frac{z^2+2}{2}
                   +t\left(\frac{z^3}{2}+3z\right)+O(t^2),
\]
which proves the displayed coefficients.

The integrated remainder is controlled as follows. In a fixed well neighborhood, ratios of the one-sided integrals in QG2 or QG7 are bounded by Gaussian tail ratios times fixed polynomials in \(z\). Taylor's formula through the required order is then dominated by
\(\exp(-c z^2+A|z|)\) times a fixed polynomial. One can first use
\(|z|\le t^{-1/10}\), where the Taylor remainder is uniform with such polynomial bounds, and then use the tail estimate on its complement. On \(r\le1/2\), splitting QG2 at \(\sqrt{m_2(\tau)}\) gives
\[
 |a_\tau(r)|\le C\min\{r,\tau/r\}\le C\sqrt\tau.
\]
On \(r\ge3/2\), its tail representation gives
\(|a_\tau(r)|\le C\tau/(1+r)\). On the intervening compact interval the integral ratios give the same required polynomial bounds. The exceptional regions are suppressed by \(e^{-c/\tau}\), so all fixed inverse powers of \(\tau\) are absorbed. These observations also give the global domination
\[
 \sqrt\tau\,|v_\tau(s(1+tz))|\le C(1+z^2)
 \quad\text{and}\quad
 \sup_{|\zeta|\le A}
 \int e^{c\sqrt\tau|v_\tau(s(1+tz))|}
                e^{Lt^2z^2}|d\nu_{t,\zeta}(z)|\le C_{A,L}
 \tag{QG22}
\]
for a sufficiently small fixed \(c>0\). The first inequality uses the cancellation in QG4 in the well neighborhood; bounding its two summands separately would not suffice there.

### 3.2 Connected marked amplitudes

Conditioned on \(s\), the exact amplitude factorization has one-site tilts
\[
 \zeta_x=t b_x,\qquad b_x=s_x\sum_yJ_{xy}s_y,\qquad |b_x|\le DB,
\]
and residual edges
\[
 \exp\{t^2J_{xy}s_xs_yz_xz_y\}.
 \tag{QG23}
\]
Insert a small complex source for the marked variable
\(\sqrt\tau\,v_\tau(s_x(1+tz_x))\). QG22 supplies uniform exponential moments on a fixed source disk. The normalized one-site integrals remain nonzero on a smaller disk: their value at zero is one and their derivatives have a uniform bound there. Their polynomial moments with the edge factor \(e^{Lt^2z^2}\) remain bounded.

Every connected \(m\)-edge amplitude activity is therefore bounded by
\((C B t^2)^m\), including a fixed number of marked vertices. The connected-edge count and hard-core criterion of LE19–LE20/CN12 apply after increasing their constants. For example, choose a support exponent \(\theta\) larger than the desired rooted exponent, and require
\[
 q_\theta=D^2CBt^2e^\theta<1/2,\qquad
 e^\theta q_\theta/(1-q_\theta)\le1 .
 \tag{QG24}
\]
Theorem 1 of Ueltschi, cited below, then supplies the convergent logarithm and its connected marked derivatives. Onsite marked cumulants are uniformly bounded; all connected non-onsite contributions have an absolutely summable anchored bound. Consequently, for \(k\ge2\),
\[
 |\kappa_{k,s}(\sqrt\tau\,\eta_u)|
       \le C_k\|u\|_2^2\|u\|_\infty^{k-2}.
 \tag{QG25}
\]
This follows by choosing the two largest coefficient factors in each connected support, using their product bound by the mean of their squares, and summing the anchored support norms. There are no singleton cumulants after centering. The moment–cumulant formula proves QG16; the two-marked version of the anchored bound proves QG17.

Finally, QG21 under the tilt \(tb_x\) gives
\[
 \mathbb E z=t(b_x-3/2)+O(t^3),\qquad
 \mathbb E z^2=1+O(t^2).
\]
The coefficient of \(t\) in the velocity expansion is odd, so it contributes only \(O(t^2)\) after expectation. Thus the one-site mean velocity equals \(s_x(b_x-3)/16+O(t^2)\). A single residual edge touching the marked site costs \(t^2\): its marked \(z_x\) moment is \(O(t^{-1})\), but the opposite endpoint's mean \(z_y\) is \(O(t)\). Connected contributions with at least two edges cost \(O(t^3)\) or better by the absolute bound. Summing with QG24 proves QG18–QG19. The extra cancellation is needed for the mean; an absolute one-site velocity bound alone would lose it.

## 4. The singular velocity noise costs only inverse susceptibility

This section is the principal source estimate. It is stronger than applying Cauchy–Schwarz directly to QG16, which would give only
\((\tau\chi_{\rm eff})^{-1/2}\).

**Theorem QG-C — conditional contact cost.** Under QG-V, for every fixed even \(p\), \(F=\prod_{j=1}^pX_{u_j}\), and \(|u_j|\le w\),
\[
 \boxed{|\mathcal T_{F,w}(\eta)|\le C_p/\chi_{\rm eff}.}
 \tag{QG26}
\]
Also,
\[
 \boxed{\left|\frac{2\mathbb E[X_w\eta_w]}
                                {\mathcal V_w}\right|
                         \le C/\chi_{\rm eff}.}
 \tag{QG27}
\]
These are uniform in \(\tau\), graph volume, source support, and the path derivative \(\beta'\); \(\eta\) itself is the conditional velocity fluctuation at the current parameters.

To prove QG26, expand
\[
 L_\eta F=\sum_{j=1}^p\eta_{u_j}
                         \prod_{i\ne j}(m_{u_i}+\xi_{u_i}).
\]
The term containing no \(\xi\) vanishes conditionally on the signs. A term with \(k\ge1\) centered amplitudes has conditional absolute expectation at most
\[
 C_p\tau^{(k-1)/2}\|w\|_2^{k+1}
                                  \prod_{\text{remaining }i}|m_{u_i}|.
 \tag{QG28}
\]
This uses conditional Hölder and QG16. Conditional Jensen and the physical GHS moment envelope give
\(\|m_u\|_q\le C_q\mathcal V_w^{1/2}\) for \(|u|\le w\). Dividing QG28 by \(\mathcal V_w^{p/2}\) therefore gives
\[
 \frac{C_p}{\chi_{\rm eff}}
                  \left(\frac{\tau}{\chi_{\rm eff}}\right)^{(k-1)/2}.
\]
Ferromagnetic GKS and the uniform single-site second-moment lower bound give \(\chi_{\rm eff}\ge c>0\), independently of volume. Summing the finitely many terms proves the unnormalized part of QG26. The normalization subtraction follows from the case \(p=2\), together with the physical moment envelope. For QG27 one can simply use
\(\mathbb E[X_w\eta_w]=\mathbb E[\xi_w\eta_w]\) and QG16.

Along a finite path the integrated contact cost is consequently
\[
 C_p\int_{\tau_-}^{\tau_+}
                           \frac{d\tau}{\chi_{\rm eff}(\tau,w)}.
 \tag{QG29}
\]
There is no singular lower-endpoint factor. If the observation graph and reference source are themselves the HF calibration graph/source, ST17 gives a uniform comparison with their Ising reference variance; then QG29 is at most
\[
 C_p(\tau_+-\tau_-)/\chi_{{\rm eff},I}(w).
 \tag{QG30}
\]
For a distinct observation graph/source, such a susceptibility bound must be supplied. Calibration somewhere else does not prove it. The exact cost QG29 remains valid without that premise.

## 5. A source transport criterion for shape and amplitude

Let \(c=c(\tau)\) be any real scalar, and define the odd sign observable
\[
 e_x(s)=\bar v_x(s)-c\,m_x(s).
 \tag{QG31}
\]
For the finite source list \(\mathcal U=\{w,u_1,\ldots,u_p\}\), set
\[
 \epsilon_{\mathcal U}(c)
   =\max_{u\in\mathcal U}
       \frac{\|\sum_xu_xe_x(s)\|_{L^2(\mu)}}{\sqrt{\mathcal V_w}}.
 \tag{QG32}
\]
The decomposition
\[
 v_\tau(\phi_x)=c\phi_x+e_x(s)+[\eta_x-c\xi_x]
\]
and QG26 give
\[
 \boxed{|\mathcal T_{F,w}(v)|
 \le C_p\left\{\epsilon_{\mathcal U}(c)
                  +\frac{1+|c|\tau}{\chi_{\rm eff}}\right\}.}
 \tag{QG33}
\]
For the sign-measurable \(e\) part, apply Cauchy–Schwarz to its source sum and the remaining product of physical source variables; GHS controls the latter. This requires only the \(L^2\) certificate QG32, for every fixed moment order. The factor \(1+|c|\tau\) comes from pairing \(\eta-c\xi\) with at least one physical \(\xi\) in the proof of QG26.

The corresponding scalar contribution obeys
\[
 \boxed{\left|
     \frac{2\mathbb E[X_w\,\sum_xw_xv_\tau(\phi_x)]}
                                      {\mathcal V_w}-2c\right|
 \le 2\epsilon_{\mathcal U}(c)
                    +C\frac{1+|c|\tau}{\chi_{\rm eff}}.}
 \tag{QG34}
\]
Indeed, \(X_w=m_w+\xi_w\), and the centered conditional noises pair only with one another. Thus *one and the same odd-velocity projection certificate* controls both normalized shape transport and the nontrivial part of scalar amplitude transport.

Combining QG13, QG33 and QG34 gives the explicit finite-path obligations
\[
 \begin{split}
 |\Delta m_F|
 \le{}& C_p\int\left[
       \epsilon_{\mathcal U}(c)+
                     \frac{1+|c|\tau}{\chi_{\rm eff}}\right]d\tau\\
 &+\int\left|
        \mathcal V_w^{-p/2}\mathcal C_{F,w}(\mathscr B_\tau)
                                                  \right|d\tau ,
 \end{split}
 \tag{QG35}
\]
\[
 \begin{split}
 \log\frac{\mathcal V_w(\tau_+)}{\mathcal V_w(\tau_-)}
 ={}&2\int_{\tau_-}^{\tau_+}c(\tau)\,d\tau
       +\int_{\tau_-}^{\tau_+}
                \frac{\operatorname{Cov}(X_w^2,\mathscr B_\tau)}
                                      {\mathcal V_w}\,d\tau\\
 &+O\left(\int_{\tau_-}^{\tau_+}
       \left[\epsilon_{\mathcal U}(c)+
                   \frac{1+|c|\tau}{\chi_{\rm eff}}\right]d\tau\right).
 \end{split}
 \tag{QG36}
\]
These are exact-response bounds, with no differentiability assumption on \(\beta_c\). In particular, the explicit scalar \(2\int c\) is only the kinematic amplitude contribution; the interaction term in QG36 cannot be discarded.

### 5.1 The leading scalar and the exact boundary gradient

Take a free subgraph of the cubic lattice, homogeneous coupling \(\beta\in[b,B]\), \(b>0\), and the Dirichlet operator
\(\mathcal L_G=6I-A_G\). The complete physical conditional-mean expansion in SM8 gives
\[
 m_x(s)=s_x+\tau\left\{\frac{\beta}{8}(A_Gs)_x
                                      -\frac3{16}s_x\right\}
                             +O_\kappa(\tau^2).
 \tag{QG37}
\]
Set \(c_0(\beta)=(6\beta-3)/16\). Equations QG18 and QG37 imply
\[
 \boxed{\bar v_x-c_0m_x
       =-\frac{\beta}{16}(\mathcal L_Gs)_x
                                      +O_\kappa(\tau).}
 \tag{QG38}
\]
The scalar in this equation is a velocity scalar. It differs from the full physical source coefficient \(z_\beta=(12\beta-3)/16\) in HF2/SM8; the interaction response in QG10 accounts for the difference. Identifying these two coefficients would omit a real response term.

Here is a volume-independent conversion of the remainder in QG38. The rooted support bound gives coordinate half-oscillations
\[
 \sup_x\sum_y e^{\lambda d_G(x,y)}
          \delta_y\mathcal R_x\le C_\lambda\tau .
\]
Use the uniform FK insertion constant
\(\varepsilon=\tfrac12\tanh(b/4)>0\) from BO19 and choose
\(\lambda>\log(1/\varepsilon)\). BO23–BO26 then give, for \(|u|\le w\),
\[
 \left\|\sum_xu_x\mathcal R_x(s)\right\|_2
                     \le C\tau\|S_w\|_2
                     \le C'\tau\sqrt{\mathcal V_w}.
 \tag{QG39}
\]
The last inequality is the physical/sign second-moment comparison BC2, or the elementary all-record lower radial bound BO17. This argument uses graph paths and the complete support norm. It does not require translation invariance or a distance between the source and the boundary.

Define the actual source-gradient ratio
\[
 \gamma_{\mathcal U}
    =\max_{u\in\mathcal U}
        \frac{\|S_{\mathcal L_Gu}\|_2}{\sqrt{\mathcal V_w}}.
 \tag{QG40}
\]
Symmetry of \(\mathcal L_G\) and QG38–QG39 prove
\[
 \epsilon_{\mathcal U}(c_0)\le C(\gamma_{\mathcal U}+\tau),
\]
\[
 \boxed{|\mathcal T_{F,w}(v)|
       \le C_p\left\{\gamma_{\mathcal U}
                                  +\tau+\chi_{\rm eff}^{-1}\right\}.}
 \tag{QG41}
\]
The same right side bounds the difference between the scalar kinematic contribution and \(2c_0=(6\beta-3)/8\).

All boundary costs are retained in QG40:
\[
 (\mathcal L_Gu)_x
   =\sum_{y\sim_Gx}(u_x-u_y)+(6-d_x)u_x .
 \tag{QG42}
\]
For a source meeting the free boundary, the last term need not be small. If a cutoff \(\lambda\) is used to localize a source, its precise additional term is
\[
 \mathcal L_G(\lambda u)_x
   =\lambda_x(\mathcal L_Gu)_x+
                \sum_{y\sim_Gx}(\lambda_x-\lambda_y)u_y .
 \tag{QG43}
\]
Thus a sharp cutoff can create a shell contribution; no bound of order \(R^{-2}\) is asserted for it.

For a fixed finite list of smooth profiles at scale \(R\), supported a distance of order \(R\) from the boundary, QG40 is \(O(R^{-2})\) at an actual critical homogeneous state, provided the reference nonnegative profile is positive on a ball of radius comparable to \(R\). Indeed, each discrete Laplacian is bounded by \(CR^{-2}\) times a positive profile on a comparable ball. Physical/sign moment comparison, the critical sliding bound QB14, and the positive reference core compare the variances of these two fixed-scale envelopes by a constant. In a finite actual critical free box, the same estimate follows when its already-paid variance-capture ratio is bounded away from zero. This statement concerns evaluation at critical parameters; it neither constructs a derivative of \(\beta_c\) nor supplies the same profile bound along every calibrated finite curve.

## 6. What remains in the interaction score

Let \(\nu_{\tau,\beta}^{\rm sign}\) be the exact finite sign law. Since \(v_\tau(0)=0\), integration of the divergence in QG10 separately on each orthant gives
\[
 \mathbb E[\delta_\mu v\mid s]=0.
 \tag{QG44}
\]
Therefore the centered logarithmic derivative of this sign law is exactly
\[
 \partial_\tau\log\nu_{\tau,\beta(\tau)}^{\rm sign}(s)
 =\overline{\mathscr B}_\tau(s)-\mathbb E\mathscr B_\tau,
 \qquad
 \overline{\mathscr B}_\tau(s)=
                              \mathbb E[\mathscr B_\tau\mid s].
 \tag{QG45}
\]
The unnormalized complete sign action can differ from
\(\overline{\mathscr B}\) by a sign-independent constant, which is immaterial here.

The first coefficients are
\[
 \overline{\mathscr B}_\tau(s)
 =\beta' E(s)+A_\beta(s)
                  +O_\kappa\big(\tau(1+|\beta'|)\big)
                     +\text{constant},
\]
\[
 A_\beta(s)=\frac{\beta^2}{16}\sum_x(A_Gs)_x^2
                                      -\frac{3\beta}{8}E(s).
 \tag{QG46}
\]
One can obtain this either by differentiating the complete action with HF14's paid derivative bounds, or from QG18 and the two-marked expansion in Section 3. For a neighboring pair, the conditional covariance of \(v_\tau(\phi_x)\) and \(\phi_y\) is \(O(\tau)\); the diagonal \(O(1)\) contact does not occur on an interaction edge. Hence the leading oriented-edge sum in QG9 is precisely \(A_\beta\). The \(O(\tau|\beta'|)\) term also retains the conditional amplitude correction to \(E(\phi)\).

Using HF1–HF6,
\[
 A_\beta=a_\beta E(s)
                 +r_\beta\|\mathcal L_Gs\|_2^2+\text{constant},
 \quad
 a_\beta=\frac{12\beta^2-3\beta}{8},\quad
 r_\beta=\frac{\beta^2}{16}.
 \tag{QG47}
\]
Thus an algebraic choice \(\beta'=-a_\beta\) removes the first nearest-neighbor energy coefficient, but leaves the complete Dirichlet-square insertion and higher corrections. Its free-boundary terms are already part of \(\mathcal L_G\). That choice is not asserted to be the calibrated or critical tangent.

There is one further distinction. For a physical observable \(F\),
\[
 \operatorname{Cov}(F,\mathscr B_\tau)
 =\operatorname{Cov}_{\rm sign}
       (\mathbb E[F\mid s],\overline{\mathscr B}_\tau)
        +\mathbb E\,\operatorname{Cov}(F,\mathscr B_\tau\mid s).
 \tag{QG48}
\]
QG26 pays the explicit transport noise in QG10. It does not, by itself, pay the second term in QG48, nor justify replacing \(\mathbb E[F\mid s]\) by a monomial in the signs inside a bulk score covariance. The existing complete source map is the appropriate place to retain those terms. Small endpoint observable errors cannot be differentiated against a growing critical score without a response bound.

The concrete reduction is therefore QG35–QG36 with the uniform contact cost and the odd mean-velocity certificate, together with the exact identification QG45. The genuinely critical interaction response remains explicit.

## 7. An exact source Fisher geometry

This section gives a different finite certificate. It concerns the observed source law, rather than the Fisher norm of all microscopic spins.

For clarity take one real source \(Y=X_w/\sqrt{\mathcal V_w}\), and write \(p(y)\) for its positive smooth density at a fixed \(\tau>0\). Define
\[
 q(y)=y^2-1,\qquad
 t(y)=-1-y\,\partial_y\log p(y).
 \tag{QG49}
\]
The score \(t\) is the dilation Stein score:
\[
 \mathbb E[t(Y)f(Y)]=\mathbb E[Yf'(Y)],\qquad
 \mathbb Et=0,\qquad \langle q,t\rangle=2.
 \tag{QG50}
\]
The integration by parts can also be obtained from ST4:
\[
 t(Y)=\mathbb E[T_{\mathbf1}\mid Y].
 \tag{QG51}
\]
In particular, all quantities below belong to \(L^2\) at every fixed finite graph and positive softness; no uniform-in-volume Fisher bound is assumed.

For a centered source-measurable \(a\), put
\[
 \mathsf Na=a-\tfrac12\langle q,a\rangle\,t.
 \tag{QG52}
\]
This is an oblique projection onto the subspace orthogonal to \(q\), with kernel spanned by \(t\). It is not generally the orthogonal \(L^2\) projection.

Let
\[
 e(Y)=\mathbb E[E-\mathbb EE\mid Y],\qquad
 m(Y)=\mathbb E[M-\mathbb EM\mid Y],
\]
\[
 \kappa=\beta'+\beta/(2\tau).
 \tag{QG53}
\]
ST14 and QG50 give the exact normalized marginal score
\[
 \boxed{\partial_\tau\log p_\tau(Y)
                =\kappa\,\mathsf Ne-\tau^{-2}\mathsf Nm.}
 \tag{QG54}
\]
To check the coefficient, the raw log-variance response is
\[
 \lambda_w=\partial_\tau\log\mathcal V_w
       =\frac1{2\tau}+\kappa\langle q,e\rangle
                                      -\tau^{-2}\langle q,m\rangle.
 \tag{QG55}
\]
The original dilation contribution \(t/(4\tau)\) cancels the same term from \(\lambda_wt/2\), leaving QG54.

Define the \(2\times2\) source Fisher matrix
\[
 I_{ee}=\|\mathsf Ne\|_2^2,\quad
 I_{em}=\langle\mathsf Ne,\mathsf Nm\rangle,\quad
 I_{mm}=\|\mathsf Nm\|_2^2.
 \tag{QG56}
\]
If \(I_{ee}>0\), set
\[
 \kappa_{\rm shape}=\tau^{-2}I_{em}/I_{ee},
 \qquad
 J_{\rm shape}=I_{mm}-I_{em}^2/I_{ee}\ge0 .
 \tag{QG57}
\]
Completing the square gives
\[
 \boxed{
 \|\partial_\tau\log p_\tau\|_2^2
 =\tau^{-4}J_{\rm shape}
                +I_{ee}(\kappa-\kappa_{\rm shape})^2.}
 \tag{QG58}
\]
Thus \(J_{\rm shape}\) measures the mass direction left after the best source-shape thermal cancellation. The second term pays the discrepancy of the actual finite path from that cancellation. If \(I_{ee}=0\), the thermal shape direction vanishes and the correct formula is simply \(\tau^{-4}I_{mm}\).

For a raw variance target \(\lambda_w\), with
\(a_w=\langle q,e\rangle>0\), the chosen tangent is
\[
 \kappa_{\rm cal}
   =\frac{\lambda_w-1/(2\tau)+\tau^{-2}\langle q,m\rangle}{a_w}.
 \tag{QG59}
\]
Equations QG58–QG59 are a precise normal/tangent compatibility test. Variance calibration determines one response functional. It does not imply that \(\kappa_{\rm cal}\) minimizes the observed shape speed.

For two positive softness endpoints, the source total-variation distance satisfies
\[
 d_{\rm TV}(p_{\tau_-},p_{\tau_+})
 \le\frac12\int_{\tau_-}^{\tau_+}
       \sqrt{\tau^{-4}J_{\rm shape}
                 +I_{ee}(\kappa-\kappa_{\rm shape})^2}\,d\tau.
 \tag{QG60}
\]
This follows from
\(\partial_\tau p=p\,\partial_\tau\log p\), Fubini and Cauchy–Schwarz. It is a simultaneous finite-source law certificate, not a bound inferred from a finite number of moments.

For a finite vector of linearly independent sources that includes \(w\), or has \(w\) in its linear span, take their common-reference normalized density and replace \(t\) by
\(-n-y\cdot\nabla\log p(y)\). Keep \(q=Y_w^2-1\) for the chosen reference source. Equations QG50–QG60 then hold with conditioning on the entire source vector. This controls its full joint law. The Fisher matrix is source dependent; it is not the Hessian of the microscopic bulk pressure.

## 8. Two exact obstructions to an indiscriminate Fisher bound

### 8.1 The microscopic norm pays volume even when a block shape barely moves

Take \(N\) independent copies of \(\nu_\tau\), with no edges, and
\[
 Y_N=\frac{\phi_1+\cdots+\phi_N}{\sqrt{N m_2(\tau)}}.
\]
Independence gives the exact fourth-moment formula
\[
 \mathbb EY_N^4
 =3+\frac1N\left\{\frac{m_4(\tau)}{m_2(\tau)^2}-3\right\},
 \quad
 \partial_\tau\mathbb EY_N^4
       =\frac1N\partial_\tau\frac{m_4(\tau)}{m_2(\tau)^2}.
 \tag{QG61}
\]
The normalized shape response therefore decays as \(N^{-1}\) at each fixed positive \(\tau\).

In contrast, let
\[
 U(x)=\tau^{-2}\big[(x^2-1)^2-\mathbb E(x^2-1)^2\big],
 \quad T(x)=xV_\tau'(x)-1.
\]
The best one-site dilation-control residual has variance
\[
 r_\tau=\inf_{a\in\mathbb R}\mathbb E[U-aT]^2>0.
 \tag{QG62}
\]
Strict positivity follows by comparing polynomial coefficients: the quartic-to-quadratic coefficient ratios in \(U\) and \(T\) are different, and \(\nu_\tau\) has a positive density on the line. Independence now gives
\[
 \inf_{a_1,\ldots,a_N}
 \operatorname{Var}\!\left(\sum_{i=1}^N[U(\phi_i)-a_iT(\phi_i)]\right)
                                  =N r_\tau .
 \tag{QG63}
\]
Thus even the optimally dilation-adjusted microscopic Fisher norm grows like \(\sqrt N\), while the exact Binder-type response is \(O(N^{-1})\). A bulk Cauchy–Schwarz estimate with that norm cannot recover source averaging. Conditioning on the observed source, or using the contact transport estimate QG26, is substantive.

### 8.2 Total variation at the atomic hard endpoint is too strong

For a single site, the normalized quartic source has a continuous density at every \(\tau>0\). The normalized hard-spin source is supported on two points. Their total-variation distance is exactly one, despite convergence of every fixed moment as \(\tau\downarrow0\). Consequently QG60 is not a replacement for the ST hard-endpoint comparison. It is a positive-softness certificate, or a certificate for suitably smoothed source laws when such smoothing is separately specified. The moment transport QG35 does not impose this microscopic total-variation requirement.

## 9. Integration with the calibrated endpoint ledger

The finite curves, two-endpoint critical tubes and boundary/source costs of ST53–ST57 are retained unchanged. Insert QG35 for their normalized response and QG36 for their scalar variance integral. The contact part is now explicitly paid by QG29. The remaining hypotheses can be separated:

1. an integrable source projection error \(\epsilon_{\mathcal U}(c)\) for the odd conditional mean velocity;
2. the normalized and scalar covariances of the exact interaction score \(\mathscr B_\tau\), retaining QG48;
3. the existing endpoint thermal tubes and critical finite/free boundary capture.

The leading source projection can be made explicit by QG38–QG43. At fixed \(\tau_*\), its \(O(\tau)\) remainder gives an \(O(\tau_*^2)\) integrated error, not a vanishing error as the observation scale grows. Removing that remainder requires a genuine odd-observable projection result. The concurrent [nonlinear-observable-correctors.md](nonlinear-observable-correctors.md) studies such local quotients; its scalar/source/contact decompositions do not by themselves settle the full velocity remainder.

The new [susceptibility-adaptive-window.md](susceptibility-adaptive-window.md) strengthens the already-paid moving endpoint: the direct comparison can start when
\[
 \tau_R\min\{\chi_I(R),\chi_{1/\tau_R}(R)\}\longrightarrow0,
 \tag{QG64}
\]
at the respective actual critical states, instead of using the worst-case sufficient condition \(R^2\tau_R\to0\). Its theorem supplies the corresponding optimized finite-volume and boundary ledger. This is an endpoint improvement; it does not establish a susceptibility lower bound throughout the intervening calibrated curve in QG29.

No estimate in this note proves vanishing of the bulk interaction-score integral, equality of a fixed finite-\(g\) infrared law with the Ising law, or convergence of the full scalar amplitude. The exact transport, its inverse-susceptibility contact cost, the common odd-velocity shape/amplitude certificate, and the source Fisher compatibility decomposition are the new conclusions.

### 9.1 Selecting curves that automatically pay the integrated contact cost

There is a further qualitative improvement to QG29. It uses the eventual quantifiers of HF37, without assuming monotonicity of the calibration root in its ambient domain.

**Theorem QG-S — almost-everywhere critical selection.** Fix
\(0<\tau_*\le\tau_0\). For every integer observation scale \(j\), prescribe a finite set of positive softnesses \(T_j\subset(0,\tau_*]\), with arbitrary positive accuracies \(d_{j,t}\), \(t\in T_j\). There are increasing calibration source radii \(N_j\) and finite calibration ambient radii \(H_j>N_j\) such that the actual HF curves
\[
 \beta_j(\tau)=\beta_{N_j,H_j}(\tau)
\]
have all the following properties:
\[
 \int_0^{\tau_*}
       |\beta_j(\tau)-\beta_c(1/\tau)|\,d\tau\le2^{-j},
 \quad
 |\beta_j(t)-\beta_c(1/t)|\le d_{j,t}\quad(t\in T_j),
 \tag{QG65}
\]
\[
 \beta_j(\tau)\longrightarrow\beta_c(1/\tau)
                       \quad\text{for almost every }\tau\in(0,\tau_*].
 \tag{QG66}
\]
Every curve is still a smooth finite calibration curve with
\(|\beta_j(\tau)-\beta_I|\le K\tau\). The radii in this construction have no quantitative growth bound.

**Proof.** First, the critical curve is measurable using HF37 alone. The bounded measurable functions
\[
 b_N(\tau)=\limsup_{H\to\infty}\beta_{N,H}(\tau)
\]
converge pointwise to \(\beta_c(1/\tau)\). Indeed, their distance to that critical value is at most
\[
 e_N(\tau)=\limsup_{H\to\infty}
           |\beta_{N,H}(\tau)-\beta_c(1/\tau)|,
 \qquad e_N(\tau)\longrightarrow0.
 \tag{QG67}
\]
The HF corridor and BC critical localization bound these errors by \(C\tau\), uniformly in \(N,H\). Dominated convergence gives
\(\int_0^{\tau_*}e_N\to0\). Bounded reverse Fatou gives, at each fixed \(N\),
\[
 \limsup_{H\to\infty}\int_0^{\tau_*}
       |\beta_{N,H}(\tau)-\beta_c(1/\tau)|\,d\tau
                      \le\int_0^{\tau_*}e_N(\tau)\,d\tau.
 \tag{QG68}
\]
Choose \(N_j\) large enough that the last integral is below \(2^{-j-2}\), that \(e_{N_j}(t)<d_{j,t}/2\) for each of the finitely many prescribed endpoints, and that \(N_j>N_{j-1}\). HF37 permits all these conditions simultaneously. Then choose \(H_j\) sufficiently large for QG65 and \(H_j>H_{j-1}\). The sum of the integrals in QG65 is finite, so Fubini implies pointwise summability of the errors almost everywhere, proving QG66.

The reference Ising variance in HF36 changes with \(H\). The roots \(\beta_{N,H}\) therefore need not be monotone in \(H\), and no such monotonicity was used. The finite set \(T_j\) and its accuracies may depend arbitrarily on \(j\), including a moving lower endpoint and the fixed terminal endpoint of ST53.

Now let the observation graph contain a cube of radius \(R_j\to\infty\), and let \(w_j\ge0\) be supported there, uniformly bounded, bounded below by a positive constant on a concentric cube of radius \(\rho R_j\), with fixed \(\rho>0\), and
\(\|w_j\|_2^2\asymp R_j^3\). Use the finite free observation measure at \((\tau,\beta_j(\tau))\). Then
\[
 \boxed{\chi_{{\rm eff},j}(\tau)\longrightarrow\infty
                       \quad\text{for almost every }\tau,}
 \tag{QG69}
\]
\[
 \boxed{\int_0^{\tau_*}
                 \frac{d\tau}{\chi_{{\rm eff},j}(\tau)}
                                      \longrightarrow0.}
 \tag{QG70}
\]

To prove QG69, fix a softness where QG66 holds and then fix a microscopic radius \(r\). For all sufficiently large \(j\), a positive fraction of the source sites lie in its positive core together with their radius-\(2r\) neighborhoods. GKS, applied by deleting the couplings outside each such neighborhood, gives
\[
 \chi_{{\rm eff},j}(\tau)
 \ge c_w\sum_{y\in\Lambda_r}
     G^{\rm f}_{\tau,\beta_j(\tau),\Lambda_{2r}}(0,y).
 \tag{QG71}
\]
The finite-graph correlations are continuous in \(\beta\) at this fixed \(\tau\). Take \(\liminf_j\), then let \(r\to\infty\). Free exhaustion and the infinite critical susceptibility of the nearest-neighbor quartic model make the right side diverge. Only that fixed-\(\tau\) divergence is needed, not a uniform lower correlation rate. The critical divergence is an established input in CQ, with primary source [DP] below.

Finally, \(\chi_{{\rm eff},j}\ge c>0\) uniformly for
\(0<\tau\le\tau_0\), as in the proof of QG26. Dominated convergence on the finite interval proves QG70. This includes the region near zero; alternatively its contribution is at most \(C\varepsilon\) on \((0,\varepsilon)\).

Thus the entire velocity-noise contact term vanishes along a selected sequence of actual finite calibration curves, simultaneously with the prescribed endpoint thermal accuracies. No rate of tuning to criticality and no bound on \(\beta_j'\) are required for this conclusion.

### 9.2 Paying smooth source gradients without uniform critical-path estimates

There is a useful weaker bound on QG40 that holds at every parameter along the selected curves. Suppose the observed profiles are fixed smooth functions sampled at scale \(R_j\), supported inside the observation graph so that their zero extension has no additional boundary jump. Then
\[
 \|\mathcal L_Gu_j\|_1\le C_{\mathcal U}R_j,
 \qquad \|w_j\|_2\ge cR_j^{3/2}.
 \]
Since \(|s_x|=1\), the source-gradient ratio obeys
\[
 \gamma_{\mathcal U,j}
 \le\max_u\frac{\|\mathcal L_Gu_j\|_1}{\sqrt{\mathcal V_{w_j}}}
 \le \frac{C_{\mathcal U}}
                   {R_j^{1/2}\sqrt{\chi_{{\rm eff},j}}}
 \le C'_{\mathcal U}R_j^{-1/2}.
 \tag{QG72}
\]
This is weaker than the actual-critical \(R^{-2}\) estimate, but it is uniform along the entire finite curve. It pays the integrated source-gradient term without assuming that the curve stays in a quantified critical tube at every softness. Sharp block indicators do not satisfy the displayed Laplacian bound; QG72 is stated for smooth profiles.

For any lower endpoints \(\tau_j\downarrow0\), QG41, QG70 and QG72 imply
\[
 \limsup_{j\to\infty}
   \int_{\tau_j}^{\tau_*}|\mathcal T_{F_j,w_j}(v)|\,d\tau
                                      \le C_p\tau_*^2 .
 \tag{QG73}
\]
The only term left on the right side is the complete \(O(\tau)\) quasilocal velocity remainder. The normalized radial contact and the explicit Laplacian costs vanish.

Likewise, let \(A^{\rm kin}_j\) denote the scalar kinematic contribution on the left side of QG34. The bounded corridor, QG66, and QG34 imply
\[
 \limsup_{j\to\infty}\left|
 \int_{\tau_j}^{\tau_*} A^{\rm kin}_j(\tau)\,d\tau
 -\frac18\int_0^{\tau_*}[6\beta_c(1/\tau)-3]\,d\tau
                            \right|\le C\tau_*^2.
 \tag{QG74}
\]
The integral displayed here is well defined by the measurability proved above. Using the retained \(O(\tau)\) critical shift, its leading term is
\((6\beta_I-3)\tau_*/8\), with \(O(\tau_*^2)\) error. This is a paid kinematic amplitude coefficient, not the full variance amplitude: the interaction integral in QG36 is still present.

The selection argument was suggested during the same exploration batch by the root agent and is derived here with its changing-reference and finite-endpoint qualifications. It gives a sequence indexed by every integer observation scale, not merely an unspecified subsequence of observation scales. For a real mesh parameter one may make the calibration choices piecewise constant in its integer observation scale; smoothness is required in \(\tau\) for each selected curve, not in the mesh.

## Sources and dependencies

- [U] Daniel Ueltschi, *Cluster expansions and correlation functions*, Moscow Mathematical Journal 4 (2004), 511–522, [arXiv:math-ph/0304003v3](https://arxiv.org/pdf/math-ph/0304003), Theorem 1 and equations (3)–(4). Used for the hard-core polymer logarithm after the explicit marked-activity criterion QG24; it is not applied directly to signed amplitude pair factors.
- [DP] Hugo Duminil-Copin and Romain Panis, *New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions*, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), the free critical-state framework around (1.3) and critical lower-bound discussion (1.7). Used in QG71 only for divergence of the quartic critical susceptibility at each fixed finite strength, as already retained in CQ.
- [conditional-noise-transfer.md](conditional-noise-transfer.md), CN5–CN12: the existing physical conditional fluctuation bound, Gaussian domination and connected amplitude factorization. Section 3 proves the new velocity-mark estimates rather than differentiating CN5.
- [source-matching.md](source-matching.md), SM8, and [critical-hardening-flow.md](critical-hardening-flow.md), HF1–HF14: complete source/action coefficients and paid derivative remainder.
- [boundary-observable-transfer.md](boundary-observable-transfer.md), BO19 and BO23–BO26: uniform insertion, graph-path source transport and conversion of complete quasilocal observable remainders.
- [score-transport-identities.md](score-transport-identities.md), ST4, ST8–ST14 and ST53–ST57: exact quadratic score, normalization, finite calibration and endpoint ledger.
- [quartic-boundary-capture.md](quartic-boundary-capture.md) and [susceptibility-adaptive-window.md](susceptibility-adaptive-window.md): existing actual-critical boundary/sliding inputs and the concurrent stronger moving endpoint.

All other displayed identities and bounds are derived above. Other research units were not modified.

