# An all-strength pin law and a positive angular scale budget

Date: 2026-10-27 (America/Los_Angeles).

This note continues the original critical homogeneous nearest-neighbor Ising free law on \(\mathbb Z^3\). The complete root AGENTS and unit ENTRY, scale-pressure-02, and symmetry-07 were reread for this continuation. Only this new exploration note is written.

The main addition is an exact positive scale budget. A Mellin average of the actual positive-field three-mark response supplies a centered angular energy. After averaging the fractional lattice center, the Poisson dilation production is the future-scale resolvent of that energy. The remainder beyond a finite logarithmic-scale window has an explicit exponential bound, without a macroscopic defect floor.

For \(16/5<p<4\), the energy can also be taken from the two leaves of the actual all-strength pin response, with an error integrable in logarithmic scale. This uses the inherited critical Binder growth, the already paid maximal single-spin influence, and a new all-strength bound on the regression part of the pin identity. It does not say that a fixed bounded strength window captures the Mellin functional.

The old fractional norm, its Hessian Schur inequality, and its hyperbolic subsolution inequality are inherited from normalization-03. They are not counted as new results. The present deductions are the joint-measure interpretation, the all-strength actual-pin capture, the exact positive scale integral and its finite-window control, and the explicit obstruction from escape in the strength coordinate.

An additional exact Stieltjes representation identifies the fourth-angle selection with a relative-radius annulus moment. Its associated Fisher information is not an integrable Lyapunov quantity: the already established record-scale geometry forces a positive logarithmic-scale mean for it. That failure is kept distinct from the positive weighted production budget.

## 1. Original amplitude and the inherited fractional functional

Keep the prescribed construction parameters
\[
 \frac12<\Delta<1,\qquad s=3-\Delta,\qquad
 \lambda=s\Delta,\qquad c>0.
\]
Writing \(R=r/a\) and \(\zeta=z/a\), the source from scale-pressure-02 is exactly
\[
 w_{R,\zeta}(i)=c\,2^sR^{-s}
       p((i-\zeta)/R),\qquad p(x)=(1+|x|^2)^{-s}.
\tag{AB1}
\]
The amplitude \(c\,2^sR^{-s}\) is retained. The fractional center \(\zeta\) may be averaged over \([0,1)^3\), but the spin law is never changed. Let
\[
 X_w=\sum_iw_i\sigma_i,\quad
 V(w)=E_0X_w^2,\quad K(w)=-\kappa_0(X_w,X_w,X_w,X_w),
\]
and \(P_w(t)=\log E_0e^{tX_w}\). All positive sources used below belong to \(\ell^1\) at a fixed \(R\).

For \(2<p<4\), use precisely normalization-03's functional
\[
 c_p=-\frac{\pi}{p\sin(\pi p/2)}>0,\qquad
 F_p(w)=\frac1{c_p}\int_0^\infty
       \left(\frac{t^2V(w)}2-P_w(t)\right)t^{-p-1}\,dt,
 \qquad N_p(w)=F_p(w)^{1/p}.
\tag{AB2}
\]
The factorization and endpoint arguments in (M6)--(M22) give
\[
 F_p(w)=\sum_j r_j(w)^{p/2},\qquad
 \sum_jr_j=V(w)/2,\qquad K(w)=12\sum_jr_j^2.
\]
In particular
\[
 \left(\frac K{12}\right)^{p/4}
 \le F_p
 \le \left(\frac V2\right)^{2-p/2}
            \left(\frac K{12}\right)^{p/2-1},
 \qquad
 N_p\le\sqrt{V/2}.
\tag{AB3}
\]
The upper interpolation follows from Hölder for the positive root sequence. \(N_p\) is a monotone, one-homogeneous convex gauge on the nonnegative source cone. Its signed Hessian formula and radial Schur inequality at a positive base are also inherited.

At a fixed positive source write
\[
 D_t(i,j)=G_{ij}-\operatorname{Cov}_{tw}(\sigma_i,\sigma_j).
\]
It is both entrywise nonnegative and positive semidefinite. These two properties are separate applications of the old field comparison and signed envelope theorem. The existing Hessian formula is
\[
 F_{p,ij}(w)=\frac1{c_p}\int_0^\infty t^{1-p}D_t(i,j)\,dt.
\tag{AB4}
\]
The Gaussian factor, when present in a limiting Lee--Yang law, cancels in \(F_p\). All formulas here are first statements about the bounded original lattice source.

## 2. A positive Mellin law on strength and three spatial marks

As in symmetry-07, set
\[
 c_{ijk}(t)=-w_iw_jw_k
       \kappa_{tw}(\sigma_i,\sigma_j,\sigma_k)\ge0.
\]
GHS supplies the entrywise sign. The array is fully symmetric in the three marked sites. Define
\[
 Z_{p,w}=c_p\,p(p-1)(p-2)F_p(w),
 \qquad
 d\mathbb C_{p,w}(t,i,j,k)
   =\frac{t^{2-p}c_{ijk}(t)}{Z_{p,w}}\,dt.
\tag{AB5}
\]
This is a probability measure on all \(t>0\) and all three lattice marks.

Here are the normalization and integrability details. Put
\[
 d_w(t)=V(w)-P_w''(t).
\]
Then \(\sum_{ijk}c_{ijk}(t)=d_w'(t)=-P_w'''(t)\ge0\), and
\[
 \begin{split}
 \int_0^\infty t^{2-p}d_w'(t)\,dt
 &=(p-2)\int_0^\infty t^{1-p}d_w(t)\,dt\\
 &=c_p\,p(p-1)(p-2)F_p(w).
 \end{split}
\tag{AB6}
\]
At zero, \(d_w(t)=O(t^2)\); at infinity, \(0\le d_w(t)\le V(w)\). Thus the integration-by-parts boundary terms vanish for \(2<p<4\). Positivity justifies all marked sums by Tonelli. This also constructs the measure for the complete \(\ell^1\) source without an unproved pointwise large-field decay estimate for each third cumulant.

For finite coordinate directions, the same integral is the third derivative of \(F_p\). That derivative identification is not needed to justify an infinite unsigned sum: (AB6) already pays it. Bounded coefficient ratios, such as the Poisson parameter directions, are then controlled by the total positive measure.

Every pair marginal is
\[
 \boxed{
 \Pi_{p,w}(i,j)=
       \frac{w_iw_jF_{p,ij}(w)}{p(p-1)F_p(w)}.
 }
\tag{AB7}
\]
Indeed, sum one marked slot in (AB5), use
\[
 \sum_kc_{ijk}(t)=w_iw_j\partial_tD_t(i,j),
\]
and integrate by parts with \(t^{2-p}\). Euler differentiation also gives the common one-mark marginal
\[
 \boxed{
 \nu_{p,w}(i)=\frac{w_iF_{p,i}(w)}{pF_p(w)}.
 }
\tag{AB8}
\]
This is the already studied Poisson source mark, rather than a newly postulated mark law.

For the Poisson source write
\[
 U_i=\left(\frac{|(i-\zeta)/R|^2-1}{1+|(i-\zeta)/R|^2},
        \frac{2(i-\zeta)/R}{1+|(i-\zeta)/R|^2}\right)\in S^3,
\]
and define
\[
 m_p=\sum_i\nu_{p,w}(i)U_i,\qquad
 \eta_p=\sum_{i,j}\Pi_{p,w}(i,j)U_i\cdot U_j,\qquad
 e_p=\eta_p-|m_p|^2.
\tag{AB9}
\]
The pair kernel is positive semidefinite, has total mass one, and has row marginal \(\nu_{p,w}\). Cauchy--Schwarz in its positive quadratic form gives, for any real \(f\),
\[
 \sum_{i,j}\Pi_{p,w}(i,j)f_if_j
       \ge\left(\sum_i\nu_{p,w}(i)f_i\right)^2.
\]
Applying this to the four coordinates of \(U\) proves
\[
 \boxed{0\le e_p\le1-|m_p|^2\le1.}
\tag{AB10}
\]
Thus \(e_p\) is a centered pair correlation in a specified actual joint response law. It is not the variance of a single spherical mark, and it is not the uncentered fixed-strength angle in scale-pressure-02.

The one-mark density and tail bounds (ML32)--(ML40) apply directly to (AB8). Consequently all three spatial marginals of \(\mathbb C_{p,w_{R,\zeta}}\) are tight, uniformly in fractional centers, and their interpolated densities are bounded independently of \(F_p\). This is a spatial statement. The strength coordinate need not be tight.

## 3. All-strength capture by the actual conditional pin response

For the actual tilted law let
\[
 m_i(t)=E_{tw}\sigma_i,\quad v_i(t)=1-m_i(t)^2,
 \quad g_i=E_0[X_w\sigma_i].
\]
Retain the genuine conditional response from symmetry-07:
\[
 q_{i;jk}(t)=\frac{w_iw_jw_kv_i(t)}2
   \left[\operatorname{Cov}_{tw}(\sigma_j,\sigma_k\mid i-)
         -\operatorname{Cov}_{tw}(\sigma_j,\sigma_k\mid i+)\right]\ge0.
\]
Its leaf matrix is positive semidefinite. The exact binary decomposition is
\[
 c_{ijk}(t)=q_{i;jk}(t)+a_{i;jk}(t),
 \quad
 a_{i;jk}(t)=\frac{2w_iw_jw_km_i(t)}{v_i(t)}
        C_t(i,j)C_t(i,k)\ge0.
\tag{AB11}
\]
The new estimate here integrates the regression term over every positive strength.

### 3.1 An individual all-strength regression bound

Define
\[
 r_i(t)=\frac{m_i'(t)}{v_i(t)}
       =\frac12\{E_{tw}[X_w\mid i+]-E_{tw}[X_w\mid i-]\}.
\]
Differentiating the conditional means gives
\[
 r_i'(t)=\frac12\{
      \operatorname{Var}_{tw}(X_w\mid i+)
      -\operatorname{Var}_{tw}(X_w\mid i-)\}\le0.
\tag{AB12}
\]
The inequality is precisely the inherited conditional covariance order. Thus
\[
 0\le r_i(t)\le r_i(0)=g_i,\qquad
 m_i'(t)=v_i(t)r_i(t)\ge0,\qquad m_i(t)\le tg_i.
\]
The total regression at pin \(i\) can be written without a potentially small denominator:
\[
 A_i(t):=\sum_{j,k}a_{i;jk}(t)
        =2w_i r_i(t)m_i(t)m_i'(t).
\]
For \(g_i>0\), \(t\ge m_i(t)/g_i\). Since \(2-p<0\),
\[
 \begin{split}
 \int_0^\infty t^{2-p}A_i(t)\,dt
 &\le2w_ig_i\int_0^\infty
             t^{2-p}m_i(t)m_i'(t)\,dt\\
 &\le2w_ig_i^{p-1}\int_0^1m^{3-p}\,dm\\
 &=\frac{2}{4-p}w_ig_i^{p-1}.
 \end{split}
\tag{AB13}
\]
If \(g_i=0\), the response is zero and the same bound holds. Only monotonicity and \(m_i(t)\le1\) were used at the upper endpoint.

### 3.2 The critical Poisson relative payment

For this comparison alone normalize the source by its actual variance, so \(V=1\). Put
\[
 \eta_{\rm inf}=\sup_i g_i^2,\qquad
 B=K,\qquad f_p=F_p.
\]
Because \(\sum_iw_ig_i=1\), (AB13) gives
\[
 \int_0^\infty t^{2-p}\sum_iA_i(t)\,dt
       \le\frac{2}{4-p}\eta_{\rm inf}^{(p-2)/2}.
\]
After division by (AB6),
\[
 \varepsilon_{p,R}
 :=\frac{\text{Mellin regression mass}}{Z_{p,w}}
 \le C_p\frac{\eta_{\rm inf}^{(p-2)/2}}{f_p}
 \le C_p\frac{\eta_{\rm inf}^{(p-2)/2}}{B^{p/4}}.
\tag{AB14}
\]
The already paid original-model inputs are
\[
 \eta_{\rm inf}\le C_s/R,\qquad
 R^{3/4}\log(2+R)B_R\longrightarrow\infty.
\]
The second input is the inherited Gaussian Binder growth with the profile transfer in normalization-06 and magnetic-localization-04, (PC51). Consequently, for every fixed
\[
 \boxed{\frac{16}{5}<p<4,}
\]
one has uniformly in fractional centers
\[
 \boxed{
 \varepsilon_{p,R}
 \le C_{p,s}R^{-\kappa_p}[\log(2+R)]^{p/4},
 \qquad \kappa_p=\frac{5p}{16}-1>0.
 }
\tag{AB15}
\]
This upper bound is integrable in \(dR/R\). For example \(p=7/2\) gives \(\kappa_p=3/32\). The endpoint \(p=16/5\) is not paid by the stated growth theorem.

Normalize \(t^{2-p}q_{i;jk}(t)\,dt\) by its own total mass, obtaining \(\mathbb Q_{p,w}\), for all sufficiently large \(R\). The exact positive decomposition (AB11) then gives
\[
 \boxed{
 \|\mathbb Q_{p,w}-\mathbb C_{p,w}\|_{\rm TV}
       \le\varepsilon_{p,R}.
 }
\tag{AB16}
\]
The probability measures include the entire strength coordinate. A common positive multiplication of the source rescales that coordinate and leaves this total-variation comparison unchanged. Thus the auxiliary variance normalization in proving (AB14) does not change the prescribed amplitude in (AB1).

This is all-strength relative capture. It does not state that the mass lies in a fixed bounded interval of \(t\), or of the dimensionless strength introduced below.

### 3.3 A nonnegative actual-pin angular energy

Under \(\mathbb Q_{p,w}\), use its two leaves \(j,k\), and define
\[
 e_p^Q=
 E_{\mathbb Q_{p,w}}[U_j\cdot U_k]
       -|E_{\mathbb Q_{p,w}}U_j|^2.
\tag{AB17}
\]
The two leaf marginals agree. Summing the positive semidefinite leaf matrices in (AB11) over pins and strengths produces a positive pair matrix whose row marginal is exactly that leaf marginal. Its radial Schur inequality therefore gives
\[
 0\le e_p^Q\le1,\qquad
 |e_p^Q-e_p|\le6\varepsilon_{p,R}.
\tag{AB18}
\]
The second bound follows from (AB16): the pair dot product changes by at most \(2\varepsilon\), the vector mean by at most \(2\varepsilon\), and its squared norm by at most \(4\varepsilon\).

No root--leaf matrix sign is used. The exact positivity in (AB18) belongs to the two source leaves of the actual conditional contrast.

## 4. The inherited hyperbolic inequality becomes an exact angular identity

For the original Poisson source, in the orthonormal hyperbolic frame,
\[
 E_\alpha w_i=s w_iU_{i,\alpha},\qquad
 \Delta_H w=-\lambda w.
\]
Euler differentiation, (AB7), and (AB8) give
\[
 E_\alpha\log N_p=s(m_p)_\alpha,
\]
and
\[
 D^2N_p(w)[E_\alpha w,E_\alpha w]
 =s^2(p-1)N_p(w)
   \left\{E_{\Pi_{p,w}}U_{i,\alpha}U_{j,\alpha}
                       -(m_p)_\alpha^2\right\}.
\]
Summing the four directions yields
\[
 \boxed{
 (\Delta_H+\lambda)N_p(w_{a,q})
       =\Lambda_p\,N_p(w_{a,q})e_p(a,q),
 \qquad \Lambda_p=s^2(p-1).
 }
\tag{AB19}
\]
The chain rule and nonnegative right side are the previously proved (M33)--(M34) of normalization-03. Equation (AB19) identifies that same right side with a centered correlation of the positive joint measure (AB5); it is not a claim to have newly proved the subsolution inequality.

Similarly, without taking the \(p\)-th root,
\[
 (\Delta_H+p\lambda)F_p
       =s^2p(p-1)F_p\,\eta_p.
\]
The centered energy in (AB19), rather than the uncentered angle alone, is the convenient quantity for a positive first-order scale budget.

## 5. Exact center averaging and positive scale dissipation

Let \(\ell=\log R\) and define
\[
 n_p(\ell,\zeta)=N_p(w_{e^\ell,\zeta}),\qquad
 \bar n_p(\ell)=\int_{[0,1)^3}n_p(\ell,\zeta)\,d\zeta,
\]
\[
 \bar e_p(\ell)
 =\frac{\int_{[0,1)^3}n_p(\ell,\zeta)e_p(\ell,\zeta)\,d\zeta}
        {\bar n_p(\ell)}.
\tag{AB20}
\]
This is an \(N_p\)-weighted center average of the centered energy. It is not obtained by first mixing the one-mark means and then subtracting the square of that mixed mean.

Lattice stationarity makes every source functional periodic in \(\zeta\). In the \((R,\zeta)\) coordinates the hyperbolic operator is
\[
 \Delta_H=\partial_\ell^2-3\partial_\ell+R^2\Delta_\zeta.
\]
The last term integrates to zero over the center cell. Thus (AB19) gives the exact finite-mesh identity
\[
 \bar n_p''-3\bar n_p'+\lambda\bar n_p
       =\Lambda_p\bar n_p\bar e_p.
\tag{AB21}
\]
No center alias has been discarded in this equation.

Since \(s+\Delta=3\) and \(s\Delta=\lambda\), factor the left side. Define the norm production
\[
 \mathcal P_p(\ell)=\Delta\bar n_p(\ell)-\bar n_p'(\ell).
\]
Then
\[
 \boxed{
 \mathcal P_p'-s\mathcal P_p
       =-\Lambda_p\bar n_p\bar e_p.
 }
\tag{AB22}
\]
This is the desired positive scale balance. On every finite interval,
\[
 \boxed{
 e^{-sL}\mathcal P_p(L)-e^{-sU}\mathcal P_p(U)
       =\Lambda_p\int_L^Ue^{-sv}\bar n_p(v)\bar e_p(v)\,dv.
 }
\tag{AB23}
\]
The production agrees with the infinitesimal norm Jensen loss for the positive Poisson radius mixture in symmetry-04. Indeed, applying its exact mixture to the convex one-homogeneous \(N_p\), averaging the center, and taking the radius difference quotient gives
\[
 (R/r)^{-\Delta}\bar N_p(R)\le\bar N_p(r),
 \qquad
 \lim_{h\downarrow0}
 \frac{\bar n_p(\ell)-e^{-\Delta h}\bar n_p(\ell+h)}h
       =\mathcal P_p(\ell).
\]
The present calculation identifies this nonlocal smoothing production with a local angular curvature integrated over future scales.

### 5.1 The future boundary is paid without a bump hypothesis

Monotonicity of the first source derivative and
\(|\partial_\ell w_i|\le s w_i\) give
\[
 |\bar n_p'|\le s\bar n_p.
\]
The inherited microscopic upper bound \(N_p(w)\le\gamma_p^{1/p}\sum_iw_i\) and (AB1) give
\[
 0<\bar n_p(\ell)\le C_{p,s,c}e^{\Delta\ell}
 \quad(\ell\ge0).
\]
Hence \(e^{-sU}\mathcal P_p(U)\to0\), because \(s>\Delta\). Letting \(U\to\infty\) in (AB23) proves
\[
 \boxed{
 \mathcal P_p(\ell)
 =\Lambda_p\int_0^\infty e^{-sv}
             \bar n_p(\ell+v)\bar e_p(\ell+v)\,dv\ge0.
 }
\tag{AB24}
\]
Thus positivity of the production also follows directly from the inherited hyperbolic inequality and the actual bounded-spin growth bound. No bounded-variance hypothesis, subsequential limit, or positive defect floor is used.

Set
\[
 b_p(\ell)=\frac{\mathcal P_p(\ell)}{\bar n_p(\ell)}
       =\Delta-\partial_\ell\log\bar n_p(\ell).
\]
One has \(0\le b_p\le3\), and
\[
 \boxed{
 b_p(\ell)
 =\Lambda_p\int_0^\infty e^{-sv}
       \frac{\bar n_p(\ell+v)}{\bar n_p(\ell)}
       \bar e_p(\ell+v)\,dv.
 }
\tag{AB25}
\]
Because \(-s\le\partial_\ell\log\bar n_p\le\Delta\),
\[
 e^{-sv}\le\frac{\bar n_p(\ell+v)}{\bar n_p(\ell)}
       \le e^{\Delta v}.
\]
In particular the future-scale remainder is explicitly bounded:
\[
 \boxed{
 0\le
 b_p(\ell)-\Lambda_p\int_0^Le^{-sv}
       \frac{\bar n_p(\ell+v)}{\bar n_p(\ell)}
       \bar e_p(\ell+v)\,dv
 \le\frac{\Lambda_p}{s-\Delta}e^{-(s-\Delta)L}.
 }
\tag{AB26}
\]
This bound is uniform in the current mesh and contains no \(1/F_p\), \(1/K\), or other unpaid amplitude factor.

For example,
\[
 \Lambda_p\int_0^Le^{-2sv}\bar e_p(\ell+v)\,dv
 \le b_p(\ell)
 \le\Lambda_p\int_0^Le^{-(s-\Delta)v}\bar e_p(\ell+v)\,dv
       +\frac{\Lambda_p}{s-\Delta}e^{-(s-\Delta)L}.
\tag{AB27}
\]
A fixed positive lower bound for the production ratio therefore forces a positive angular-energy budget in a fixed future window, with the window length and constants explicit. Conversely, a positive energy integral on a fixed future window gives a positive production ratio. These statements concern scale production, not a non-Gaussian mass floor.

### 5.2 The same budget with actual pin leaves

For \(16/5<p<4\), replace \(\bar e_p\) by
\[
 \bar e_p^Q(\ell)=
 \frac{\int n_p(\ell,\zeta)e_p^Q(\ell,\zeta)\,d\zeta}
      {\bar n_p(\ell)}\ge0.
\]
Equations (AB15), (AB18), and (AB25) give
\[
 \boxed{
 b_p(\ell)
 =\Lambda_p\int_0^\infty e^{-sv}
       \frac{\bar n_p(\ell+v)}{\bar n_p(\ell)}
       \bar e_p^Q(\ell+v)\,dv+\mathcal E_p(\ell),
 }
\tag{AB28}
\]
where
\[
 |\mathcal E_p(\ell)|
 \le C_{p,s}e^{-\kappa_p\ell}(1+\ell)^{p/4},
 \qquad
 \int_{\ell_0}^\infty|\mathcal E_p(\ell)|\,d\ell<\infty.
\tag{AB29}
\]
The proof is the convolution bound
\[
 |\mathcal E_p(\ell)|
 \le6\Lambda_p\int_0^\infty
       e^{-(s-\Delta)v}\varepsilon_{p,e^{\ell+v}}\,dv.
\]
The positive pin integral beyond a future window of length \(L\) is bounded by the right side of (AB26), since \(0\le e_p^Q\le1\). Thus the budget is expressed by a genuine conditional covariance experiment on the original Ising law, with an integrable relative error.

This all-strength measure is different from a terminal-field boundary response, and different from a measure integrated only over \(0<t<T\). Their normalizers and strength weights must not be identified.

### 5.3 Restoring the original center

Symmetry-04, (B38)--(B39), pays the original-center alias for \(F_p\), its fixed radius derivatives, and the full strength integral. The lower bound
\[
 F_p(w_{R,\zeta})\ge c_{p,s,c}R^{3-ps}
\]
is microscopic but sufficient to pass through the real derivatives of \(F_p^{1/p}\). Consequently the center difference of \(n_p\), its first two scale derivatives, and its relative logarithmic derivatives is \(O(e^{-\gamma R})\), after reducing \(\gamma>0\).

Applying (AB19) also compares \(\bar e_p\) with the energy at \(\zeta=0\); the horizontal center Laplacian is exponentially small with the same relative payment. Therefore (AB25)--(AB29) hold at the original centered source after adding an \(O(e^{-\gamma R})\) error. In particular the actual amplitude \(cR^{-s}\) and every sufficiently large real \(R\) are retained. Center averaging is a paid intermediate operation, not a change of normalization or a scale subsequence.

## 6. What the positive budget selects, and what remains to be estimated

The exact logarithmic-amplitude equation is
\[
 \log\frac{\bar n_p(U)}{\bar n_p(L)}
       =-\int_L^U\{b_p(\ell)-\Delta\}\,d\ell.
\tag{AB30}
\]
Thus the stationary value for the positive future energy in (AB25) is
\(\Delta/\Lambda_p\). It is not zero.

Several precise consequences follow.

* If \(\int_L^\infty|b_p(\ell)-\Delta|\,d\ell<\infty\), then the original-amplitude \(N_p\) tends to a finite strictly positive value. The original-center alias does not change this conclusion.
* If \(b_p\ge\Delta+\varepsilon\) on the full real tail, then \(N_p=O(R^{-\varepsilon})\), and \(K\le12N_p^4=O(R^{-4\varepsilon})\).
* Under the already stated one-positive-bump variance bound (P17), a persistent \(b_p\le\Delta-\varepsilon\) is impossible, because it would force \(N_p\) to grow exponentially in \(\ell\), while \(N_p\le\sqrt{V/2}\).

For \(p>16/5\), the first sufficient condition can equivalently be imposed on the positive actual-pin future integral in (AB28), because (AB29) is integrable. Under P17, a positive limiting \(N_p\), together with the upper interpolation bound in (AB3), would give a positive fourth-defect floor for this source. No such energy selection estimate is proved here.

The advance over a signed angular-error resolvent is that (AB25) and (AB28) have a nonnegative integrand and a floor-free finite-window remainder. The unpaid issue is whether that actual positive budget approaches, stays above, or stays below its nonzero target. Positivity alone does not choose among these possibilities.

## 7. Strength escape is exactly a Binder obstruction

The strength coordinate of the Mellin law must be kept separate from physical scale. For an arbitrary-amplitude source use the dimensionless strength
\[
 \tau=t\sqrt{V(w)},\qquad
 B(w)=K(w)/V(w)^2,\qquad f_p(w)=F_p(w)/V(w)^{p/2}.
\]
In these variables the law is the same as that of the variance-one source. In particular
\[
 f_p\ge(B/12)^{p/4},\qquad f_p\le2^{-p/2}.
\tag{AB31}
\]
For \(0<T\le1/2\), the scalar Lee--Yang estimate (PC29) gives
\[
 \boxed{
 c_p' \frac{B}{f_p}T^{4-p}
 \le\mathbb C_{p,w}\{\tau\le T\}
 \le C_p' \frac{B}{f_p}T^{4-p}.
 }
\tag{AB32}
\]
The upper estimate holds, with a \(T\)-dependent fixed constant, for every fixed \(T>0\). To see this, the exact scalar product formula gives
\(0\le-P'''(\tau)\le B\tau\) for the positive normalized source, while the lower estimate is uniform on \((0,1/2]\).

It follows, along any sequence of these actual sources, that
\[
 \boxed{
 B_R\longrightarrow0
 \quad\Longleftrightarrow\quad
 \mathbb C_{p,w_R}\{\tau\le T\}\longrightarrow0
       \text{ for every fixed }T>0.
 }
\tag{AB33}
\]
For the forward direction, \(B/f_p\le C B^{1-p/4}\to0\). For the converse, use the lower bound at \(T=1/2\) and the uniform upper bound on \(f_p\).

More uniformly, tightness of the family of \(\tau\)-marginals is equivalent to a positive lower bound on the Binder ratio along that family. A Binder lower bound pays the upper tail because
\[
 \int_T^\infty\tau^{2-p}d'(\tau)\,d\tau
 \le T^{2-p}V=T^{2-p}
\]
in the variance-one normalization. Conversely, a fixed bounded interval carrying a fixed positive probability in (AB32) forces \(B\) to be bounded below. There is no escape to zero strength: (AB31)--(AB32) give a uniform \(O(T^{4-p})\) bound there.

For \(p>16/5\), the same conclusions hold for the actual pin Mellin law along \(R\to\infty\), by (AB16). Thus both all-strength laws may have tight, regular spatial marginals and nearly identical joint geometry, while their dimensionless strength goes to infinity. The comparison does not solve the Binder problem.

This is also why the finite-strength record geometry in symmetry-07 cannot simply be integrated over all strengths and declared to capture a fixed fraction of \(F_p\). Such a capture would already supply precisely the missing non-Gaussian input.

## 8. Common-center Stieltjes representation of the original fourth angle

This section records a second route and its limitation. It uses only the actual zero-field fourth tensor
\[
 D_4(i_1,i_2,i_3,i_4)=-\kappa_0(\sigma_{i_1},\ldots,\sigma_{i_4})\ge0
\]
and the complete common-center integral in symmetry-06.

Let \(v_1=0,v_2,v_3,v_4\in\mathbb Z^3\), let
\(\theta=(\theta_1,\ldots,\theta_4)\) have the Dirichlet \((s,s,s,s)\) law, and put
\[
 d(v,\theta)=\sum_j\theta_j|v_j|^2
                  -\left|\sum_j\theta_jv_j\right|^2\ge0.
\]
Define a positive measure, independent of \(R\), by
\[
 \mu_s(A)=\sum_{v_2,v_3,v_4}
     D_4(0,v_2,v_3,v_4)
     \Pr_\theta\{d(v,\theta)\in A\}.
\tag{AB34}
\]
The measure is locally finite: the finite common-center fourth source integral at \(R=1\) bounds its mass on every compact interval. Its atom at zero is \(2\), coming from four equal sites.

Set
\[
 \beta=4s-\frac32,\qquad
 C_s^{(4)}=\frac{\pi^{3/2}\Gamma(\beta)}{\Gamma(4s)}.
\]
The Feynman parameter identity and the common-center integration give
\[
 H(v/R):=\int_{\mathbb R^3}\prod_{j=1}^4
                 p(a+v_j/R)\,da
 =C_s^{(4)}
       E_\theta(1+d(v,\theta)/R^2)^{-\beta}.
\]
The two amplitude conventions are therefore
\[
 \begin{split}
 \overline K_{\mathrm{height}\,1}(R)
 &=C_s^{(4)}R^{8s}
      \int_0^\infty(R^2+x)^{-\beta}\mu_s(dx),\\
 \boxed{\overline K_{\mathrm{pure}}(R)}
 &\boxed{=(c\,2^s)^4C_s^{(4)}R^{4s}
      \int_0^\infty(R^2+x)^{-\beta}\mu_s(dx).}
 \end{split}
\tag{AB35}
\]
The second line is the original fixed-power normalization (AB1). Indeed center integration first gives \(R^3H(v/R)\); replacing \(1+d/R^2\) by \((R^2+d)/R^2\) contributes \(R^{2\beta}\); and the original amplitude contributes \(R^{-4s}\). These factors give \(R^{3+2\beta-4s}=R^{4s}\). The same-site atom then contributes \(R^{3-4s}\), agreeing with the microscopic endpoint in scale-pressure-02.

Normalize \((R^2+x)^{-\beta}\mu_s(dx)\) to a probability, and set
\[
 Z_R=\frac{R^2}{R^2+x}\in[0,1],\qquad
 k(\ell)=\log\overline K_{\mathrm{pure}}(e^\ell).
\]
Differentiation under the positive integral gives
\[
 k'=4s-2\beta E Z_R.
\tag{AB36}
\]
Let \(\overline\eta_0(R)\) be the \(K(R,\zeta)\)-weighted center average of the zero-strength fourth pair angle. The exact center-averaged version of (S24)--(S25), followed by differentiation of (AB35), yields
\[
 \boxed{
 \overline\eta_0(R)
 =1-\frac{\beta(\beta+1)}{3s^2}
          E[Z_R(1-Z_R)].
 }
\tag{AB37}
\]
For completeness, the logarithmic derivative of the integrand in (AB35) is
\(4s-2\beta Z_R\), and its second logarithmic derivative is
\(-4\beta Z_R(1-Z_R)\). Substitution in
\(\overline K''-3\overline K'+4\lambda\overline K
 =12s^2\overline K\,\overline\eta_0\)
reduces the constant term to \(12s^2\) and the remaining term to
\(-4\beta(\beta+1)E[Z_R(1-Z_R)]\), proving (AB37).

The stationary angle target is now an exact relative-radius annulus target:
\[
 \overline\eta_0-\frac{\Delta}{3s}
 =\frac{\beta(\beta+1)}{3s^2}
 \left[
   \frac{s(4s-3)}{\beta(\beta+1)}
          -E[Z_R(1-Z_R)]
 \right].
\tag{AB38}
\]
The factor \(Z_R(1-Z_R)=R^2x/(R^2+x)^2\) concentrates on relative dispersions \(x\) comparable to \(R^2\). This gives a concrete original-tensor target. Positivity of \(\mu_s\) alone does not select that moment.

### Why the immediate Fisher argument does not close the scale problem

The score of the posterior measure in (AB35) is
\(-2\beta(Z_R-EZ_R)\). Its scale Fisher information is
\[
 I_R=4\beta^2\operatorname{Var}(Z_R)\ge0.
\]
Differentiating (AB36) gives the exact identity
\[
 \boxed{
 I_R=k''+
       \frac{12s^2}{\beta+1}(1-\overline\eta_0(R)).
 }
\tag{AB39}
\]
This identity is not a finite unweighted dissipation budget. The previously established zero-strength record gap gives
\(\overline\eta_0\le1-c_{s,\gamma}\) on a set of positive logarithmic density. Also \(k'\) is uniformly bounded, either by (AB36) or by the earlier source derivative formula. Integrating (AB39) therefore gives
\[
 \liminf_{U\to\infty}\frac1{U-L}
       \int_L^U I_{e^\ell}\,d\ell>0.
\tag{AB40}
\]
The positive constant retains the inherited record-set density and gap. Thus this Fisher information has an infinite full-tail integral in the actual model under the already paid record geometry.

Its score includes the deterministic dilation of the relative-radius observation. Even a scale-invariant continuum profile can carry such information about the observation scale. Treating it as an already centered entropy production would erase that transport and would contradict (AB40). The weighted positive production balance (AB23) is a different quantity and remains valid.

## 9. Actual finite ferromagnets allow both strength directions for the pair angle

A further tempting route is to impose monotonicity of the finite-field angle as strength increases. That is not a consequence of the inherited positivity, conditional order, or spherical source geometry. Both directions occur in genuine finite ferromagnetic Ising models with positive Poisson coefficients. These examples are obstructions to a universal inference, not counterexamples to the specified critical cubic model.

### 9.1 A two-spin example with a strict increase

Take two coupled zero-field spins with correlation \(0<\rho<1\), positive source coefficients \(a,b\), and distinct source-sphere directions \(U_1,U_2\), with \(z=U_1\cdot U_2<1\). Let \(\eta(t)\) be the actual covariance-deficit pair angle. Its angle is \(1-(1-z)r(t)\), where \(r(t)\) is the off-diagonal pair mass.

Put \(A=a^2+b^2\), \(B=ab\), and
\[
 D=A^2-2B^2+4\rho AB+6\rho^2B^2.
\]
The explicit zero-field fourth tensor and the large-field covariance limit give
\[
 r(0)=\frac{2\rho B(A+2\rho B)}D,\qquad
 r(\infty)=\frac{2\rho B}{A+2\rho B}.
\]
Their difference is
\[
 r(0)-r(\infty)
 =\frac{4\rho(1-\rho^2)B^3}{D(A+2\rho B)}>0.
\tag{AB41}
\]
Thus \(\eta(0)<\eta(\infty)\), and some two finite positive strengths have a strict increase. The coefficients can be exactly the Poisson weights of any two distinct lattice sites; no free choice of angular coefficients is required.

### 9.2 A finite-coupling example with a strict decrease

Use three sites \(0,(1,0,0),(1,1,0)\). Isolate the first spin and couple only the latter two by a nearest-neighbor ferromagnetic edge of strength \(J\). At source radius one and center zero, omit the common amplitude and take the actual Poisson coefficients
\[
 1,\qquad b_1=2^{-s},\qquad b_2=3^{-s}.
\]
As \(J\to\infty\), the last two spins align, independently of the first. Let
\[
 A=1,\quad B=b_1+b_2<1,\qquad
 \eta_A=1,\quad
 \eta_B=\frac{|b_1U_1+b_2U_2|^2}{B^2}<1.
\]
The strict last inequality uses the two distinct source-sphere directions. In this aligned limit the two independent sign components give
\[
 \eta(t)=
 \frac{A^2\tanh^2(tA)\eta_A
             +B^2\tanh^2(tB)\eta_B}
      {A^2\tanh^2(tA)+B^2\tanh^2(tB)}.
\tag{AB42}
\]
Consequently
\[
 \eta(0)-\eta(\infty)
 =\frac{(\eta_A-\eta_B)A^2B^2(A^2-B^2)}
        {(A^4+B^4)(A^2+B^2)}>0.
\tag{AB43}
\]
The zero-strength endpoint and the large-field endpoint are continuous functions of \(\rho=\tanh J\), including \(\rho=1\), with strictly positive denominators. Hence (AB43) remains strict for all sufficiently large finite \(J\). Continuity in \(t\) then supplies two finite positive strengths with a strict decrease in an ordinary finite-coupling ferromagnet.

No hard constraint is required for the counterexample; the aligned model was used only to exhibit a strict open inequality that persists at finite coupling. All finite-field positivity and conditional comparisons remain valid. Thus strength monotonicity cannot supply the missing angle ordering without an additional property specific to the actual critical spatial model.

## 10. What remains unpaid

The main result is an actual positive scale integral with a controllable future window, and, for \(p>16/5\), an actual-pin version with a logarithmically integrable error. It retains the original fixed amplitude and all real meshes. This is a new selection target, not an estimate that its target value is attained.

The open alternatives remain visible:

* the positive future pin energy may have a persistent surplus, in which case the fractional norm and fourth defect decay;
* its centered deviation from the target may be integrable, which would select a nonzero fractional amplitude under the stated conditions;
* its strength mass may escape to \(\tau=\infty\), which is exactly Binder Gaussianization and is compatible with all proved spatial tightness;
* the relative-radius annulus moment in (AB38) may retain scale dependence. The positive Stieltjes representation and the old record geometry do not determine it.

No full rotational or special conformal invariance, all-scale angular threshold, bounded variance, non-Gaussian floor, or joint field-law uniqueness is inserted as an input.

## 11. Source and derivation record

* [normalization-03.md](normalization-03.md), (M6)--(M22) and (M33)--(M34): the already proved fractional Lee--Yang functional, signed Hessian, radial Schur bound, positive-cone norm, and hyperbolic subsolution identity. The relevant complete derivations were read before using them here. Neither the norm nor the subsolution inequality is newly claimed.
* Frozen Phase 1, [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7, previously read in full: signed field-envelope comparison, conditional covariance order, and the underlying fourth-form inputs. These are inherited finite-model theorems.
* [symmetry-04.md](symmetry-04.md), (B12), (B38)--(B39), Section 9: exact positive Poisson radius mixing, full-strength center alias bounds, microscopic denominator payment, and the actual Poisson influence bound. [magnetic-localization-03.md](magnetic-localization-03.md), (ML32)--(ML40): the existing \(F_p\) one-mark spatial geometry.
* [magnetic-localization-04.md](magnetic-localization-04.md), (PC29), (PC51)--(PC55), and [normalization-06.md](normalization-06.md), Section 10: finite-strength scalar estimates and the explicitly credited inherited Binder growth with profile transfer. Only the new all-strength integration (AB13) and its relative consequence (AB15)--(AB18) are claimed here.
* [scale-pressure-02.md](scale-pressure-02.md), read in full for this continuation: original pure-power amplitude, exact pressure/fourth scale equations, and the stationary fourth-angle target. [symmetry-07.md](symmetry-07.md), also reread in full: the actual positive three-mark finite-strength response, its binary regression decomposition, and the distinction between finite-field, zero-strength, and integrated-strength laws.
* [symmetry-06.md](symmetry-06.md), Sections 4--5 and (J35)--(J44): exact common-center disintegration, Dirichlet--Student integral, and the Poisson transfer of the inherited Gaussian record geometry. The Stieltjes radial prefactors in (AB35) are derived explicitly here.
* Frozen Phase 1, [fourth-block-collision-separation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fourth-block-collision-separation.md), blob 69b2d6aa2cc34ae6d0581ffad514faed5881eb8b, previously read in full: the record-set theorem and its old growth provenance. Their exponents and density are not new results of this note.

All new conclusions above have explicit author derivations. No numerical evidence, independent audit of unchanged inputs, or modification of a frozen source is used.
