# Actual finite-strength pin response with two source leaves

Date: 2026-10-27 (America/Los_Angeles).

This is an exploration note for Phase 2 session 1. It concerns the original critical homogeneous nearest-neighbor ferromagnetic Ising free law on \(\mathbb Z^3\), with its actual positive Poisson source. The source is normalized by its actual variance in this note. No critical power law, limiting field, full-sequence convergence, conformal covariance, or non-Gaussian floor is assumed.

The new object is the positive joint measure of an actual spin pin, the two source leaves in its conditional covariance response, and the applied strength. The key comparison is with a positive, fully symmetric three-mark third-cumulant response. The latter has an exact integrated pair marginal: the actual finite-field covariance deficit. This gives joint spatial estimates that were not supplied by the single-pin bounds in magnetic-localization-04.

The main new deductions are:

* all three spatial marginals are tight, with weak \(L^{4/3}\) bounds after cell interpolation; every pair has a multiplicative source-tail bound, uniformly without a defect floor;
* on the inherited Gaussian record sets with exponent \(3<\gamma<59/12\), all three pair collisions have a quantitative vanishing bound, uniformly over a bounded interval of actual source strengths;
* the original finite-field covariance-deficit angle has a strict gap below \(1\) on those same record sets;
* the actual pin joint law is within \(O(\delta_R)\) in total variation of the symmetric three-mark response, where the already paid \(\delta_R=2S_R/K_R\to0\). Thus root/leaf permutation symmetry is recovered in joint limits. This comparison is with an actual finite-strength three-mark law, not with the zero-strength four-mark law.

The finite-model positivity inputs and the Gaussian record theorem are inherited. Their provenance and the distinct scope of the parallel session-2 pin-density manuscript are recorded in Section 10.

## 1. Source, coordinates, and paid inputs

Write
\[
 p(x)=(1+|x|^2)^{-s},\qquad
 2<s<\frac52,\qquad \alpha=s-\frac32\in\left(\frac12,1\right).
\]
For a real radius \(R\ge1\) and an arbitrary real center \(c\), let
\[
 w_i=\frac{p((i-c)/R)}
 {\left[\operatorname{Var}_0\sum_jp((j-c)/R)\sigma_j\right]^{1/2}},
 \quad X=\sum_iw_i\sigma_i,\quad
 \xi_i=\frac{i-c}{R}.
\tag{FJ1}
\]
Thus \(w_i>0\), \(w\in\ell^1\), and \(V=\operatorname{Var}_0X=1\). The actual tilted law is
\[
 d\mu_t=\frac{e^{tX}}{M(t)}\,d\mu_0,\qquad
 M(t)=E_0e^{tX},\qquad p_X(t)=\log M(t).
\]
Use
\[
 G_{ij}=E_0\sigma_i\sigma_j,\quad
 g_i=E_0[X\sigma_i],\quad
 \nu_i=w_ig_i,\quad
 K=-\kappa_0(X,X,X,X),\quad
 S=\sum_iw_ig_i^3,\quad
 \eta=\sup_i g_i^2.
\tag{FJ2}
\]
Here \(\sum_i\nu_i=1\). The unnormalized source has Binder ratio \(\mathcal B_R=K_{\rm raw}/V_{\rm raw}^2=K\). Although \(K>0\) at every finite \(R\), it is allowed to tend to zero. Positivity at finite \(R\) follows, for example, from entrywise \(-\kappa_4\ge0\) and its strictly positive same-site diagonal.

The following original-model inputs have already been paid in this unit.

1. The influence and spatial envelopes, uniformly in \(c\), are
   \[
   \eta\le C_sR^{-1},\qquad
   \nu_i\le C_sR^{-3}p(\xi_i).
   \tag{FJ3}
   \]
   These are symmetry-04, Section 9, and magnetic-localization-03, (ML25).
2. For any positive source \(v\), let \(K(v)=-\kappa_4(X_v)\). The fourth-root norm is a prior Phase-1 theorem. The previously derived positive mixed covariance-deficit estimate is
   \[
   D_T^w(v,v)
   :=\operatorname{Var}_0X_v-\operatorname{Var}_{Tw}X_v
   \le\frac43 T^2\sqrt{K(w)K(v)}.
   \tag{FJ4}
   \]
   This is magnetic-localization-04, (PC37). The covariance-deficit matrix is positive semidefinite by the inherited signed field-envelope theorem.
3. For \(E\subset\mathbb Z^3\), put
   \[
   Y_E=\sum_{i\in E}w_i\sigma_i,\qquad
   \rho_R(E)=\left(\frac{K(w1_E)}K\right)^{1/4}.
   \tag{FJ5}
   \]
   The previous Poisson source-norm and normalized-fourth-mark bounds give
   \[
   \begin{split}
   0\le\rho_R(E)&\le
      C_s\min\!\left\{1,\left(\frac{|E|}{R^3}\right)^{1/4}\right\}
      \quad (|E|<\infty),\\
   \rho_R\{|\xi_i|>L\}&\le A_sL^{-2\alpha}\quad (L\ge1).
   \end{split}
   \tag{FJ6}
   \]
   For the first inequality, nonnegativity of the fourth tensor bounds \(K(w1_E)/K\) by the single-mark marginal of the full normalized fourth law. Its atom bound is (ML33). The second inequality is the source-norm estimate in (ML34)--(ML38), also recorded as (J6) in symmetry-06. In particular it is stronger than taking a fourth root of a single-mark tail estimate.
4. The actual-source scalar and pin-response estimates in magnetic-localization-04, (PC28)--(PC32), apply for all sufficiently large \(R\), uniformly in \(0<T\le1/2\). The stronger inherited growth and its profile transfer give
   \[
   R^{3/4}\log(2+R)\mathcal B_R\longrightarrow\infty,\qquad
   \delta_R:=\frac{2S}{K}\le\frac{C_s}{R\mathcal B_R}
   =o\!\left(R^{-1/4}\log(2+R)\right)\longrightarrow0.
   \tag{FJ7}
   \]
   These are (PC51)--(PC52), with the Gaussian growth theorem and normalization-06 profile transfer explicitly credited there.

Only the comparison with a symmetric joint law and the all-scale shrinking-neighborhood conclusion below use (FJ7). The joint tail construction itself uses (FJ3)--(FJ6) and the earlier relative pin-capture estimate. The macroscopic no-contact result uses the separately stated inherited record-set input.

## 2. The positive four-coordinate response measure

Let
\[
 m_i(t)=E_t\sigma_i,\qquad v_i(t)=1-m_i(t)^2,\qquad
 C_t(i,j)=\operatorname{Cov}_t(\sigma_i,\sigma_j).
\]
Expand the two source slots of the actual conditional covariance contrast:
\[
 q_{i;jk}(t)=
 \frac{w_iw_jw_kv_i(t)}2
 \left[
 \operatorname{Cov}_t(\sigma_j,\sigma_k\mid\sigma_i=-1)
 -
 \operatorname{Cov}_t(\sigma_j,\sigma_k\mid\sigma_i=+1)
 \right].
\tag{FJ8}
\]
For every \(i,t\ge0\), this is an entrywise nonnegative matrix in \(j,k\), and it is positive semidefinite. The plus-pinned conditional field dominates the absolute value of the minus-pinned conditional field. Thus both assertions are applications of the inherited conditional field-envelope comparison, not new finite-model inequalities. If \(j=i\) or \(k=i\), the coefficient vanishes because the corresponding conditional spin is constant.

Consequently
\[
 \sum_{j,k}q_{i;jk}(t)=Q_i(t;X,X)
\]
is exactly the pin budget used in magnetic-localization-04. Define the positive measure
\[
 \mathcal Q_{R,T}(dt,i,j,k)=q_{i;jk}(t)\,dt,\qquad
 N_T=\mathcal Q_{R,T}([0,T]\times(\mathbb Z^3)^3).
\tag{FJ9}
\]
Its spatial marks are \((\xi_i,\xi_j,\xi_k)\). Its strength mark can be kept as \(t\), or rescaled to \(u=t/T\in[0,1]\). Let \(\mathbb Q_{R,T}=\mathcal Q_{R,T}/N_T\).

The already proved scalar bounds give
\[
 \frac{Kt}{32}\le \sum_{i,j,k}q_{i;jk}(t)\le Kt
 \quad(0<t\le T\le1/2),
 \qquad
 \frac{KT^2}{64}\le N_T\le\frac{KT^2}{2}.
\tag{FJ10}
\]
The threshold radius is independent of \(T\in(0,1/2]\) and of the fractional center. Thus the measure is defined without assuming a positive limiting value of \(K\).

In particular its rescaled strength marginal has a density satisfying
\[
 \frac{u}{16}\le
 \frac{d(\mathbb Q_{R,T})_u}{du}
 \le64u,\qquad 0<u<1.
\tag{FJ11}
\]
The constants are deliberately loose. They pay a genuine strength coordinate: a fixed fraction of the normalized budget is present on every fixed nonempty interval inside \((0,1)\), and the mass in \(u<\varepsilon\) is \(O(\varepsilon^2)\). If \(T\) is fixed, no limiting mass escapes to actual strength \(t=0\). If \(T=T_R\to0\), the statement concerns the rescaled strength \(u\), not a positive limiting value of \(t\).

All definitions can first be made in finite free volumes with finite positive sources. At fixed \(R\), the complete source lies in \(\ell^1\), so \(X\) is bounded and source truncation converges uniformly. Finite-volume convergence followed by source truncation passes the derivatives and conditional expressions. The nonnegative marked sums pass by monotone convergence, with their finite scalar totals as bounds. No limiting scale law is used in this passage.

## 3. A symmetric dominating joint law and its exact pair marginal

### 3.1 The expanded regression identity

Define
\[
 c_{ijk}(t)=-w_iw_jw_k
       \kappa_t(\sigma_i,\sigma_j,\sigma_k),\qquad
 a_{i;jk}(t)=
 \frac{2w_iw_jw_km_i(t)}{v_i(t)}
       C_t(i,j)C_t(i,k).
\tag{FJ12}
\]
GHS makes \(c\) entrywise nonnegative, and it is fully symmetric in \(i,j,k\). Positive-field covariance monotonicity also makes each fixed-slot matrix of \(c\) positive semidefinite. GKS makes \(a\) entrywise nonnegative.

The exact binary conditional covariance identity, now with both leaves displayed, is
\[
 \boxed{c_{ijk}(t)=q_{i;jk}(t)+a_{i;jk}(t).}
\tag{FJ13}
\]
Indeed, for any two observables \(Z,W\), decomposition according to \(\sigma_i=\pm1\) gives
\[
 -w_i\kappa_t(\sigma_i,Z,W)
 =\frac{w_iv_i}2\bigl[\operatorname{Cov}_t(Z,W\mid i-)
                         -\operatorname{Cov}_t(Z,W\mid i+)\bigr]
 +\frac{2w_im_i}{v_i}
        \operatorname{Cov}_t(\sigma_i,Z)
        \operatorname{Cov}_t(\sigma_i,W).
\]
Taking \(Z=\sigma_j,W=\sigma_k\) and multiplying by \(w_jw_k\) proves (FJ13). Thus the comparison is coefficientwise, not merely a comparison of total budgets.

Let \(\mathcal C_{R,T}(dt,i,j,k)=c_{ijk}(t)\,dt\). Its mass is
\[
 d_T:=\sum_{i,j,k}\int_0^Tc_{ijk}(t)\,dt
      =1-\operatorname{Var}_{TX}X,
 \qquad
 \frac{KT^2}{2(1+T^2/2)^2}\le d_T\le\frac{KT^2}{2}.
\tag{FJ14}
\]
The lower and upper inequalities are the inherited scalar Lee--Yang estimate (PC28). Define \(\mathbb C_{R,T}=\mathcal C_{R,T}/d_T\).

### 3.2 Every integrated pair is the same finite-field deficit

For any \(E,F\subset\mathbb Z^3\), differentiation along the actual field gives
\[
 \begin{split}
 \int_0^T\sum_{\substack{i\in E,\ j\in F\\k\in\mathbb Z^3}}
     c_{ijk}(t)\,dt
 &=-\int_0^T\kappa_t(Y_E,Y_F,X)\,dt\\
 &=\operatorname{Cov}_0(Y_E,Y_F)
       -\operatorname{Cov}_{TX}(Y_E,Y_F)\\
 &=:D_T(Y_E,Y_F).
 \end{split}
\tag{FJ15}
\]
The same equality holds for any chosen pair of the three marked slots, since \(c\) is symmetric. In particular the common pair marginal of \(\mathbb C_{R,T}\) is exactly
\[
 \boxed{
 \Pi_{R,T}(i,j)
   =\frac{w_iw_j[G_{ij}-C_T(i,j)]}{d_T}.
 }
\tag{FJ16}
\]
This is the original finite-strength covariance-deficit pair law, not a zero-strength replacement. Equations (FJ13) and (FJ15) bound root--leaf pairs of \(\mathbb Q\) just as well as leaf--leaf pairs, even though \(\mathbb Q\) is not symmetric at finite \(R\).

### 3.3 Relative capture upgrades to joint total variation

The already used estimates \(m_i(t)\le tg_i\), \(C_t(i,X)\le g_i\) imply
\[
 A_T:=\int_0^T\sum_{i,j,k}a_{i;jk}(t)\,dt
 \le \frac{ST^2}{1-T^2\eta}.
\tag{FJ17}
\]
Here and below \(R\) is large enough that \(T^2\eta<1\). If \(A_T>0\), normalize the \(a\)-measure to a probability \(\mathbb A_{R,T}\). The exact joint identity is
\[
 \boxed{
 \mathbb C_{R,T}
  =\frac{N_T}{d_T}\mathbb Q_{R,T}
    +\frac{A_T}{d_T}\mathbb A_{R,T},
 \quad
 \|\mathbb Q_{R,T}-\mathbb C_{R,T}\|_{\rm TV}
 \le\frac{A_T}{d_T}
 \le
 \frac{\delta_R(1+T^2/2)^2}{1-T^2\eta}.
 }
\tag{FJ18}
\]
Total variation here is \(\sup_A|\mu(A)-\nu(A)|\). If \(A_T=0\), the two joint laws coincide. The last bound is exactly the relative scalar capture already paid in (PC55); the new assertion is its upgrade to these explicitly expanded positive joint measures.

Thus the full \((u,\xi_i,\xi_j,\xi_k)\) laws have the same subsequential limits. Every such limit of the actual \(Q\) law is invariant under all three spatial-mark permutations, while retaining the strength coordinate. Bounded joint tests differ by at most \(2\|\Phi\|_\infty O(\delta_R)\). This does not assert finite-\(R\) root--leaf positive semidefiniteness, and it does not identify either law with a zero-strength four-mark law.

## 4. Joint spatial and strength localization

By covariance-deficit Cauchy--Schwarz and (FJ4),
\[
 \begin{split}
 0\le D_T(Y_E,Y_F)
 &\le\sqrt{D_T(Y_E,Y_E)D_T(Y_F,Y_F)}\\
 &\le\frac43 KT^2\rho_R(E)\rho_R(F).
 \end{split}
\tag{FJ19}
\]
Combining (FJ10), (FJ13), and (FJ15), for any specified pair of distinct marked slots \(a,b\in\{0,1,2\}\),
\[
 \boxed{
 \mathbb Q_{R,T}(x_a\in E,\ x_b\in F)
 \le C\rho_R(E)\rho_R(F).
 }
\tag{FJ20}
\]
Here \(x_0,x_1,x_2\) denote the marked lattice indices; their physical versions are \(\xi_{x_a}\). The same estimate holds for \(\mathbb C_{R,T}\), using (FJ14). Taking \(F=\mathbb Z^3\) gives the single-slot bound \(C\rho_R(E)\).

There is a useful joint strength version. For \(0<b\le1\), apply (FJ15)--(FJ19) only up to \(bT\), while leaving the normalizer at \(T\):
\[
 \mathbb Q_{R,T}
   (u\le b,\ x_a\in E,\ x_b\in F)
 \le Cb^2\rho_R(E)\rho_R(F).
\tag{FJ21}
\]
This is an estimate for an initial strength interval. No assertion of a product density on arbitrary strength intervals is being made.

For example, with physical radius events, (FJ6) yields
\[
 \begin{split}
 \mathbb Q_{R,T}(|\xi_{x_a}|>L)
     &\le C_sL^{-2\alpha},\\
 \mathbb Q_{R,T}(|\xi_{x_a}|>L,\ |\xi_{x_b}|>M)
     &\le C_sL^{-2\alpha}M^{-2\alpha}.
 \end{split}
\tag{FJ22}
\]
These are normalized bounds without any unknown defect denominator. They prove joint tightness of all three spatial marks, together with the strength coordinate. The same bounds hold for \(\mathbb C\).

For three events, use each of the three pair bounds and then their geometric mean:
\[
 \mathbb Q_{R,T}(x_0\in E_0,x_1\in E_1,x_2\in E_2)
 \le C\,[\rho_R(E_0)\rho_R(E_1)\rho_R(E_2)]^{2/3}.
\tag{FJ23}
\]
In particular every product
\[
 \prod_{a=0}^2(1+|\xi_{x_a}|)^{q_a},
 \qquad 0\le q_a<\frac{4\alpha}{3},
\tag{FJ24}
\]
has uniformly bounded expectation and is uniformly integrable. To check this, expand the product by layer-cake integration. Single-coordinate terms use exponent \(2\alpha\) in (FJ22), two-coordinate terms use its product bound, and the three-coordinate term uses (FJ23) with exponent \(4\alpha/3\) in each coordinate. The strict inequalities permit a common exponent \(r>1\), proving uniform integrability of the displayed product. The same conclusion holds for \(\mathbb C\).

For a set \(E\) of \(n\) lattice sites, the single-slot estimate also gives
\[
 \mathbb Q_{R,T}(x_a\in E)
       \le C_s(n/R^3)^{1/4}.
\tag{FJ25}
\]
After uniform interpolation on mesh cells of volume \(R^{-3}\), each spatial marginal therefore has a uniform weak \(L^{4/3}\) bound. Indeed, if its interpolated density is \(f_R\), a level set of volume \(v\) satisfies \(\lambda v\le C v^{1/4}\), so \(|\{f_R>\lambda\}|\le C\lambda^{-4/3}\). The usual layer-cake estimate then bounds its mass on every measurable set \(A\) by \(C|A|^{1/4}\). Weak limits have absolutely continuous single spatial marginals with that bound.

This does not prove a density for the entire joint law. Even absolutely continuous one-point marginals and rectangle bounds of the form (FJ20) can coexist with mass on a pair diagonal. A separate argument is needed for relative positions.

## 5. An all-scale fine-diagonal estimate, with its actual denominator

There is an absolute pair bound independent of fourth-source norms. GHS gives \(G_{ij}-C_T(i,j)\ge0\), while GKS gives \(E_T[\sigma_i\sigma_j]\ge G_{ij}\). Hence
\[
 0\le G_{ij}-C_T(i,j)
 \le m_i(T)m_j(T)
 \le T^2g_ig_j.
\tag{FJ26}
\]
Equivalently, the integrated unnormalized \(c\)-pair measure is bounded by \(T^2\nu_i\nu_j\). By (FJ13), this also bounds any specified pair marginal of the actual unnormalized \(Q\)-measure.

The envelope in (FJ3) therefore gives, for every real \(R\) sufficiently large and \(\varepsilon\ge0\),
\[
 \begin{split}
 \mathcal Q_{R,T}
   (|\xi_{x_a}-\xi_{x_b}|\le\varepsilon)
       &\le C_sT^2(\varepsilon+R^{-1})^3,\\
 \mathbb Q_{R,T}
   (|\xi_{x_a}-\xi_{x_b}|\le\varepsilon)
       &\le
       \frac{C_s(\varepsilon+R^{-1})^3}{\mathcal B_R}.
 \end{split}
\tag{FJ27}
\]
The same normalized estimate holds for \(\mathbb C\). To see the first bound directly, sum \(\nu_i\) over the first coordinate and use
\[
 \sup_i\sum_{|j-i|\le\varepsilon R}\nu_j
 \le C_sR^{-3}(1+\varepsilon R)^3.
\]
No division by an unknown defect mass was made in the first line of (FJ27). The second line displays that division explicitly.

The inherited growth in (FJ7) nevertheless pays a shrinking-neighborhood consequence on the full real tail. If a lattice distance \(h_R\) satisfies
\[
 h_R=O\!\left(
       \frac{R^{3/4}}{[\log(2+R)]^{1/3}}
       \right),
\]
then
\[
 \mathbb Q_{R,T}\bigl(\min_{a<b}|x_a-x_b|\le h_R\bigr)
 \le\frac{C_s(1+h_R)^3}{R^3\mathcal B_R}\longrightarrow0.
\tag{FJ28}
\]
This includes exact repeated leaves and bounded lattice neighborhoods. Root--leaf equality already has zero \(q\)-mass directly from (FJ8). Since \(h_R/R\to0\), (FJ28) does not exclude a diagonal in a macroscopic weak limit. It is not a replacement for the record-scale argument below.

## 6. Macroscopic no-contact on the inherited record sets

### 6.1 The precise input from the zero-strength fourth law

Let \(\Pi_R^{(4)}\) be the full normalized zero-strength fourth-defect law of the same Poisson source. With \(v_1=0,v_2,v_3,v_4\) the relative positions, define
\[
 \mathcal R(v)=\frac14\sum_{1\le a<b\le4}|v_a-v_b|^2.
\]
The Gaussian record theorem in frozen Phase 1 was transferred to this Poisson law in symmetry-06, (J35)--(J39). Precisely, for each \(0<\gamma<59/12\), there is a set \(\mathcal E_\gamma\) of real radii with
\[
 \underline d_{\log}(\mathcal E_\gamma)
 :=\liminf_{L\to\infty}\frac1{\log L}
       \int_{\mathcal E_\gamma\cap[R_0,L]}\frac{dR}{R}
 \ge\frac{59/12-\gamma}{9-\gamma}>0,
\tag{FJ29}
\]
such that, uniformly in fractional centers,
\[
 \Pi_R^{(4)}\{\mathcal R/R^2\le\varepsilon^2\}
 \le C_{s,\gamma}\varepsilon^\gamma,
 \qquad
 R\in\mathcal E_\gamma,\quad
 \varepsilon R\ge R_0,\quad 0<\varepsilon\le1.
\tag{FJ30}
\]
The reference radius \(R_0\) and harmless fixed dilation constants can be enlarged. Neither the record exponent nor the positive logarithmic density is newly proved here. The new use of (FJ30) is a transfer to the actual finite-strength pair marginal (FJ15).

### 6.2 Restricted-source square roots pay the pair geometry

Fix a pair of slots of \(\mathbb Q\). For a partition into cubes \(C\) of side \(4\varepsilon R\), let
\[
 K_C=K(w1_C).
\]
Equation (FJ20) with \(E=F=C\) gives
\[
 \mathbb Q_{R,T}(x_a,x_b\in C)
 \le C\sqrt{\frac{K_C}{K}}.
\tag{FJ31}
\]
If both spatial marks lie in the physical ball \(|\xi|\le L\), the number of relevant cubes is at most \(C(L/\varepsilon)^3\), for \(L\ge1\) and \(0<\varepsilon\le1\).

The sum of \(K_C/K\) over a partition is exactly the probability under \(\Pi_R^{(4)}\) that all four marks occupy one cube. Such a configuration has \(\mathcal R/R^2\le C\varepsilon^2\). Therefore (FJ30) and Cauchy--Schwarz over the relevant cubes give
\[
 \begin{split}
 \sum_{C:\ C/R\text{ meets the core}}
       \mathbb Q_{R,T}(x_a,x_b\in C)
 &\le C\left(\frac{L}{\varepsilon}\right)^{3/2}
       \left(\sum_C\frac{K_C}{K}\right)^{1/2}\\
 &\le C_{s,\gamma}L^{3/2}
           \varepsilon^{(\gamma-3)/2}.
 \end{split}
\tag{FJ32}
\]
The source remains the complete Poisson source throughout. Restricting a test source to a cube is only used inside the covariance-deficit estimate; no source truncation is substituted in the actual tilted law.

Every pair at Euclidean distance at most \(\varepsilon R\) belongs to one cube in at least one of the eight coordinate-shifted partitions of side \(4\varepsilon R\), with shifts \(0\) or \(2\varepsilon R\) in each coordinate. Summing (FJ32) over these partitions, and paying the event that one pair member lies outside the core by (FJ22), gives
\[
 \boxed{
 \mathbb Q_{R,T}
   \bigl(\min_{a<b}|\xi_{x_a}-\xi_{x_b}|\le\varepsilon\bigr)
 \le C_{s,\gamma}
       \left[L^{3/2}\varepsilon^{(\gamma-3)/2}
                     +L^{-2\alpha}\right].
 }
\tag{FJ33}
\]
This holds for \(3<\gamma<59/12\), \(R\in\mathcal E_\gamma\), all fractional centers, all \(0<T\le1/2\), and \(\varepsilon R\) above a fixed threshold. Constants absorb the finite cube dilations and the three marked pairs.

Choose
\[
 L=\varepsilon^{-(\gamma-3)/(4\alpha+3)}.
\]
Then
\[
 \boxed{
 \mathbb Q_{R,T}
   \bigl(\min_{a<b}|\xi_{x_a}-\xi_{x_b}|\le\varepsilon\bigr)
 \le C_{s,\gamma}\varepsilon^{\theta_{s,\gamma}},
 \qquad
 \theta_{s,\gamma}
   =\frac{2\alpha(\gamma-3)}{4\alpha+3}>0.
 }
\tag{FJ34}
\]
The entire proof also applies to \(\mathbb C_{R,T}\), since its normalizer has the lower bound in (FJ14). Using (FJ21) instead of (FJ20) gives the same bound with an extra factor \(b^2\) when the event also requires \(u\le b\).

For a concrete choice, \(\gamma=4\) gives an inherited record set of lower logarithmic density at least \(11/60\), and
\[
 \theta_{s,4}=\frac{2\alpha}{4\alpha+3}\in(1/5,\,2/7).
\]
These are deductions from the old record-set exponent, not new critical exponents.

The core estimate uses the full-four-in-one-cell mass directly. Applying the older cubic block-collision inequality first would lose an unnecessary power. The square root in (FJ31) comes instead from the actual finite-field mixed covariance-deficit estimate.

### 6.3 What passes to joint limits

Take any sequence of record radii tending to infinity, with arbitrary fractional centers and fixed \(T\in(0,1/2]\). The joint tightness in Section 4 gives subsequential probability limits of \((t,\xi_{x_0},\xi_{x_1},\xi_{x_2})\). Equation (FJ11) gives an absolutely continuous strength marginal and no atom at \(t=0\). Equation (FJ34), first at fixed \(\varepsilon\) and then as \(\varepsilon\downarrow0\), gives
\[
 \mathbb Q_\infty\{x_0=x_1
       \text{ or }x_0=x_2\text{ or }x_1=x_2\}=0.
\tag{FJ35}
\]
For rigor, apply the bound to open \(\varepsilon\)-neighborhoods of each diagonal and use Portmanteau before taking \(\varepsilon\downarrow0\). The lower condition \(\varepsilon R\ge R_0\) is then automatically met eventually.

By (FJ18), these joint limits also have full spatial \(S_3\) permutation symmetry. Neither the no-contact property nor that symmetry constructs a limiting field, selects a unique relative-position law, or promotes the record-set conclusion to every large radius.

## 7. A genuine finite-strength angular gap

Use the source-sphere map
\[
 U(x)=\left(\frac{|x|^2-1}{1+|x|^2},
                  \frac{2x}{1+|x|^2}\right)\in S^3.
\]
Its exact chord identity is
\[
 1-U(x)\cdot U(y)
       =\frac{2|x-y|^2}{(1+|x|^2)(1+|y|^2)}.
\tag{FJ36}
\]
For any of the pair laws in (FJ34), choose a fixed \(L\) so the probability that either mark leaves \(|x|\le L\) is at most \(1/4\). Then choose a fixed \(\varepsilon>0\) so the collision probability is at most \(1/4\). At least half the mass has both points in that core and separation at least \(\varepsilon\). Equations (FJ22), (FJ34), and (FJ36) give a constant \(c_{s,\gamma}>0\) such that each integrated \(Q\)-pair satisfies
\[
 E_{\mathbb Q_{R,T}}
       [\,U(\xi_{x_a})\cdot U(\xi_{x_b})\,]
       \le1-c_{s,\gamma}
\tag{FJ37}
\]
on the same record set, uniformly in \(0<T\le1/2\) and fractional centers, for all sufficiently large record radii.

For the covariance-deficit pair law (FJ16), positive semidefiniteness gives the lower bound:
\[
 \sum_{i,j}w_iw_j[G_{ij}-C_T(i,j)]
       U(\xi_i)\cdot U(\xi_j)
 =\sum_{\ell=0}^3
       D_T\!\left(\sum_iw_iU_\ell(\xi_i)\sigma_i,
                   \sum_iw_iU_\ell(\xi_i)\sigma_i\right)
 \ge0.
\]
Its marked pair is also governed by (FJ34). Consequently the actual finite-field angle from scale-pressure-02 satisfies
\[
 \boxed{
 0\le
 \eta_R(T):=
 \frac{\sum_{i,j}w_iw_j[G_{ij}-C_T(i,j)]
                    U(\xi_i)\cdot U(\xi_j)}
      {1-\operatorname{Var}_{TX}X}
 \le1-c_{s,\gamma},
 \qquad R\in\mathcal E_\gamma,\quad 0<T\le1/2.
 }
\tag{FJ38}
\]
This is a finite-mesh, finite-strength result. The denominator is paid relative to \(K\) by (FJ14); no limiting defect floor was inserted.

For the actual \(Q\)-law, its leaf--leaf angle is nonnegative already at finite \(R\): sum the positive semidefinite leaf matrix (FJ8) against each coordinate of \(U\), then integrate. Thus
\[
 0\le E_{\mathbb Q}[U(\xi_{x_1})\cdot U(\xi_{x_2})]
       \le1-c_{s,\gamma}.
\tag{FJ39}
\]
A root--leaf angle need not have that finite-\(R\) matrix sign. Equation (FJ18) yields the valid replacement
\[
 -C\delta_R\le
 E_{\mathbb Q}[U(\xi_{x_0})\cdot U(\xi_{x_b})]
       \le1-c_{s,\gamma},\qquad b=1,2.
\tag{FJ40}
\]
The lower error tends to zero on the full real tail. Its derivation does not assign a positive semidefinite root--leaf kernel to \(Q\).

The gap in (FJ38) is strictly below \(1\), but is not the signed angular selection needed at the threshold \(\Delta/(3s)\) in scale-pressure-02. It also does not determine a quadrupole sign, imply rotational invariance, or control the radial drift on all scales.

## 8. Comparisons that are available, and comparisons not paid here

The joint total-variation comparison (FJ18) controls every bounded relative-position, angular, or strength-dependent test. It also extends to the subcritical product tests in (FJ24). Choose \(r>1\) with \(rq_a<4\alpha/3\). Since \(|\mathbb Q-\mathbb C|\le\mathbb Q+\mathbb C\), Hölder and the uniform \(r\)-moment bound give
\[
 \left|
 E_{\mathbb Q}\Phi-E_{\mathbb C}\Phi
 \right|
 \le C_\Phi\delta_R^{\,1-1/r}
\tag{FJ41}
\]
for any \(\Phi\) bounded in absolute value by the product in (FJ24). The strength coordinate may be inserted through any bounded factor.

At a fixed finite \(R\), analyticity and spin flip give
\[
 \frac{c_{ijk}(t)}{t}\longrightarrow
 w_iw_jw_k\sum_lw_l[-\kappa_0(\sigma_i,\sigma_j,\sigma_k,\sigma_l)]
 \quad(t\downarrow0).
\tag{FJ42}
\]
Thus the small-\(T\) limit of the symmetric three-mark law is the three-mark projection of the zero-strength fourth law; the rescaled strength density tends to \(2u\). The corresponding \(Q\)-law converges to the three-mark projection of the zero-strength pinned fourth law, with that same strength density. These are fixed-\(R\) facts. A uniform relative Taylor estimate in a coupled limit \(R\to\infty,T\to0\) is not derived here. The finite-strength geometry in Sections 4--7 used positive mixed covariance deficits directly and did not require such an estimate.

Several tempting shortcuts remain invalid.

* A smooth or nonconcentrating single-pin density does not determine the joint root--leaf or leaf--leaf law. The proof above uses the exact pair identity (FJ15).
* The common-center disintegration of the zero-strength fourth tensor in symmetry-06 does not automatically transfer to \(q\) or \(c\). Their finite-field tensors depend on the entire translated source.
* The second line of (FJ27) cannot be used at a fixed physical \(\varepsilon\) by suppressing its factor \(1/\mathcal B_R\). The record estimate (FJ34) pays relative separation by a different argument.
* The geometric bounds are for the positive joint measure integrated over strengths. They do not by themselves give an identical spatial bound for every instantaneous \(Q(t)\). In contrast, (FJ38) is the actual covariance-deficit angle at the terminal strength \(T\), by the exact integral identity.
* Full root/leaf symmetry appears in the limit through a positive joint total-variation comparison. It is not imposed on the finite-\(R\) pin response.
* The real-radius record sets retain their inherited positive logarithmic density; no proof here promotes them to the full tail.

## 9. What this adds to the exploration route

The original pin response can now be localized simultaneously in its root, both source leaves, and strength. Its pair marginals are controlled by a positive source norm at finite strength, and an old four-mark record estimate forces three distinct macroscopic points in every corresponding joint limit. The same argument transfers the zero-strength geometric record information to the actual finite-field covariance-deficit angle.

These conclusions do not produce a positive limiting response mass. All probability measures here can remain geometrically nondegenerate while \(K=\mathcal B_R\), \(N_T\), and \(d_T\) tend to zero. The missing amplitude estimate and the stronger signed angular selection remain distinct problems. The result supplies a joint geometric budget for those future estimates, with the required strength, source, mesh, and record restrictions visible.

## 10. Source and derivation record

* Frozen Phase 1, [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7, previously read in full for this route: the full signed field-envelope theorem, conditional covariance order, fixed-pair fourth positivity, and fourth-root Minkowski are inherited. They are not new results of this unit.
* Frozen Phase 1, [fourth-block-collision-separation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fourth-block-collision-separation.md), blob 69b2d6aa2cc34ae6d0581ffad514faed5881eb8b, read in full in the preceding batch: the Gaussian record-set exponent and logarithmic-density theorem, its full-four collision estimate, and its separately credited old growth input are prior results.
* Frozen Phase 1, [complete-source-separation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-source-separation.md), blob 88943b1c8af6720db554adff6dc7441f037b48b7, read in full in the preceding batch: the earlier zero-strength cross-pair and near-diagonal bounds. The elementary GKS estimate (FJ26) is a finite-field counterpart, not a claim to have newly discovered zero-strength partial-diagonal suppression.
* [symmetry-04.md](symmetry-04.md), actual Poisson influence and center-uniform estimates; [magnetic-localization-03.md](magnetic-localization-03.md), (ML25), (ML33)--(ML38); and [symmetry-06.md](symmetry-06.md), (J6), (J35)--(J39): the previously paid source-norm localization and explicit transfer of the old Gaussian record theorem to the complete Poisson source.
* [magnetic-localization-04.md](magnetic-localization-04.md), (PC28)--(PC45), (PC51)--(PC55): the scalar finite-strength lower bounds, mixed covariance-deficit inequality, earlier single-pin localization, inherited-growth profile transfer, and scalar asymptotic capture. The updated Section 8 was read for the present application. The positive expanded joint mixture (FJ18), pair identity (FJ15), joint geometric transfer, and finite-field angle gap are the present deductions.
* [normalization-06.md](normalization-06.md), Section 10, as adopted in (PC51): the explicit Poisson/compact profile transfer of the old Gaussian Binder growth. No new critical growth exponent is claimed here.
* Parallel session 2, [pin-response-density.md](https://github.com/TheorySwampland/ising-model-cache/blob/e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pin-response-density.md), blob 927855e89e93b72452cb2750de60d120bfa3b2ef, read in full for this batch: it proves bounded and smooth partially smeared single-pin densities in its actual pressure normalization, along supplied pressure moment tangents, with ordinary GKS/GHS inputs. It does not assert a root--leaf--leaf joint no-contact theorem, and it explicitly keeps its scope separate from the signed covariance order used here. Its smooth one-pin conclusion is not being relabeled as a result of this note; nor do the present weak \(L^{4/3}\) marginal bounds claim that smoothness.

The manuscript preserves the original critical law, every actual field tilt, and the distinction between an inherited finite-model theorem and its new spatial application. No independent re-audit of unchanged inputs, numerical experiment, or alteration of a frozen source is part of this derivation.
