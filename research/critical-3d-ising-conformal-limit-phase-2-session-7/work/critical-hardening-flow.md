# A compensated hardening tangent and finite-volume critical calibrations

**Twelfth-batch continuation.** [GF](critical-geometric-flow.md) pays the full retained coefficient drift after variance normalization, using the fixed-hardness IIC scalar theorem [IM](cluster-iic-scalar-identification.md). Its exact geometry integrals retain the order: integrate in a finite graph, take the ambient limit, then increase the source scale. BP's separate sign-variance calibration paths implement that order; the original physical calibration target is not identified with them.

**Eleventh-batch continuation.** [bond-parameter-comparison.md](bond-parameter-comparison.md), BP22–BP28, constructs actual finite sign-variance calibration roots with \(|\gamma'|\le L\), uniform critical selection and weak-* convergence of their bounded slopes. BP1–BP21 independently proves the true critical curve is Lipschitz near the hard endpoint. These are new roots with an explicitly sign-based target; the physical targets and bounds below retain their own scope.

**Tenth-batch continuation.** [calibration-variation.md](calibration-variation.md), CV8–CV35, proves \(\beta'_{N,H}(\tau)\ge-C/\tau\) for the actual large-source roots below and uniform bounds on \(\int\tau^a|\beta'_{N,H}|\,d\tau\) for every \(a>0\). The continuous critical curve and finite-grid monotone sandwich upgrade HF37 to uniform selection on the entire softness interval. Arbitrarily small finite observation tubes and uniform critical susceptibility divergence are now available. [low-color-transport.md](low-color-transport.md) pays the integrated high-color score with these inputs. This does not identify a limiting covariance quotient with a pointwise critical derivative.

**Eighth-batch continuation.** [bulk-response-quotient.md](bulk-response-quotient.md) replaces the integrated conditional amplitude ledger by exact endpoint counterterms. On the already selected two-endpoint comparisons these vanish as \(\tau_-/\chi_-+\tau_+/\chi_+\to0\), so paying them does not require an intermediate tuning rate or a variation bound on the finite temperature curve. The complete sign-action response and odd conditional-mean drift remain; the latter retains all \(\beta'\)-dependent terms.

**Seventh-batch continuation.** [quadratic-response-geometry.md](quadratic-response-geometry.md), QG65–QG74, uses HF37's eventual quantifiers and bounded reverse Fatou to select finite smooth calibration curves with summable integrated distance to the actual critical curve and any prescribed finite set of endpoint accuracies. Their observation-source susceptibilities diverge almost everywhere in softness, so the new quantile-transport contact cost vanishes after integration; smooth source-gradient costs vanish as well. No derivative of the infinite critical curve or quantitative growth bound on calibration radii is assumed. The bulk interaction response and a complete \(O(g_*^{-2})\) kinematic remainder remain.

Date: 2026-10-29 (UTC), fifth exploration batch. Status: new author derivations with their dependencies and remaining assumptions stated below; not independently reviewed or formally certified. The original three-dimensional conformal-limit proposition remains open.

The preceding batch compares the homogeneous critical quartic family with Ising when \(g\gg R^2\). It does not connect a fixed finite \(g\) to that moving family. This note develops a finite-volume interpolation for that missing step. The main new facts are:

- The complete first-order sign action has an exact nearest-neighbor energy plus squared-Dirichlet-Laplacian decomposition, with the same scalar coefficient appearing in the physical source map.
- A local FK pivotal argument gives a uniform lower temperature derivative for every off-diagonal Ising two-point function. Combined with the existing FK sandwich, this constructs finite-volume variance-calibration curves within \(O(1/g)\) of the reference temperature, uniformly in volume.
- Their hard-spin tangents and their exact finite-\(g\) responses are explicit covariance expressions. Critical parameters can be selected by growing-source calibrations without differentiating \(\beta_c(g)\).
- A final response-integral criterion pays the critical free-boundary and endpoint-temperature errors. Its residual integral is a precise unresolved estimate, not an assumed irrelevant-operator theorem.

## 1. Exact first-order decomposition, including the free boundary

Let \(G=(V,E_G)\) be a finite subgraph of the cubic lattice, or a finite cubic torus, with ambient degree \(D=6\). Let \(A_G\) be its adjacency matrix and use the **Dirichlet lattice Laplacian**

\[
 \mathcal L_G=D I-A_G.
 \tag{HF1}
\]

At a free boundary this is not the degree-minus-adjacency matrix: the diagonal remains \(D\). Equivalently, extend spins by zero across missing neighbors when applying this operator. Put

\[
 E(s)=\sum_{\{x,y\}\in E_G}s_xs_y,\qquad
 Q_G(s)=\|\mathcal L_Gs\|_2^2,\qquad
 \tau=g^{-1}.
 \tag{HF2}
\]

The zero-source LE23 action, modulo a spin-independent constant, is

\[
 H_{\beta,\tau}^{\rm sign}(s)
 =\beta E(s)+\tau A_\beta(s)+R_{\beta,\tau}(s),
 \qquad
 A_\beta=-\frac{3\beta}{8}E+\frac{\beta^2}{8}
       \sum_x\sum_{\{y,z\}\subset N_G(x)}s_ys_z.
 \tag{HF3}
\]

Define

\[
 z_\beta=\frac{2D\beta-3}{16},\qquad
 a_\beta=2\beta z_\beta
        =-\frac{3\beta}{8}+\frac{D\beta^2}{4},
 \qquad r_\beta=\frac{\beta^2}{16}.
 \tag{HF4}
\]

**Proposition HF-A — complete algebraic tangent.** On every such finite graph,

\[
 \boxed{A_\beta=a_\beta E+r_\beta Q_G+\text{constant}.}
 \tag{HF5}
\]

Indeed, since \(s_x^2=1\),

\[
 \begin{split}
 \sum_x\sum_{\{y,z\}\subset N_G(x)}s_ys_z
 &=\frac12s^TA_G^2s-|E_G|\\
 &=2D E(s)+\frac12Q_G(s)
                -\frac{D^2|V|}{2}-|E_G|.
 \end{split}
 \tag{HF6}
\]

This identity proves HF5 with no translation or infinite-volume hypothesis.

There is a matching exact decomposition of the first-order physical source map LE25:

\[
 \widetilde w
 =w+\tau\left(-\frac3{16}I+\frac{\beta}{8}A_G\right)w
 =(1+\tau z_\beta)w-\frac{\tau\beta}{8}\mathcal L_Gw.
 \tag{HF7}
\]

The conditional variance contact is
\(\tau q_w\), where

\[
 q_w=\frac{\|w\|_2^2}{8}.
 \tag{HF8}
\]

The coefficient \(a_\beta=2\beta z_\beta\) is an algebraic identity, not a determination of the critical-temperature tangent.

### 1.1 Where the boundary term went

Let \(d_x\) be the actual degree, \(b_x=D-d_x\), and let
\(L_G=\operatorname{diag}(d_x)-A_G\) be the graph Laplacian. Expanding HF1 gives

\[
 Q_G(s)=\|L_Gs\|_2^2
       -2\sum_{\{x,y\}\in E_G}(b_x+b_y)s_xs_y
       +\text{constant}.
 \tag{HF9}
\]

Thus the first-order boundary interaction is
\(-(\beta^2/8)\sum_{\{x,y\}}(b_x+b_y)s_xs_y\). It has been retained inside \(Q_G\), not discarded. Similarly \(\mathcal L_Gw=L_Gw+bw\). For a source supported away from the free boundary, its Dirichlet Laplacian is the ordinary lattice Laplacian applied to its zero extension.

### 1.2 A completely explicit compensated first-order path

Fix a reference \(\beta_0>0\). There is a unique positive solution of

\[
 \beta_{\rm alg}(\tau)+\tau a_{\beta_{\rm alg}(\tau)}=\beta_0
 \tag{HF10}
\]

for all sufficiently small \(\tau\). It is explicitly

\[
 \boxed{
 \beta_{\rm alg}(\tau)=
 \frac{2\beta_0}
 {1-3\tau/8+
   \sqrt{(1-3\tau/8)^2+D\tau\beta_0}}.}
 \tag{HF11}
\]

Consequently the entire first-order truncated sign action along this path is

\[
 \beta_0E+\tau r_{\beta_{\rm alg}(\tau)}Q_G+\text{constant}.
 \tag{HF12}
\]

This is a useful concrete interpolation: its explicit nearest-neighbor coefficient is fixed. It is not asserted to be a critical path. In particular a squared lattice Laplacian in a microscopic spin action need not have zero thermal projection after coarse graining.

## 2. Differentiating the complete action and the physical source

For a connected-support interaction \(F=\sum_SF_S\), write
\[
 \|F\|_\kappa=\sup_x\sum_{S\ni x}e^{\kappa|S|}
                                      \|F_S\|_\infty.
 \tag{HF13}
\]

The remainder of HF3 can be chosen differentiable in \(\beta,\tau>0\), with, on any fixed compact coupling interval,

\[
 \|R_{\beta,\tau}\|_\kappa\le C\tau^2,\qquad
 \|\partial_\tau R_{\beta,\tau}\|_\kappa\le C\tau,\qquad
 \|\partial_\beta R_{\beta,\tau}\|_\kappa\le C\tau^2.
 \tag{HF14}
\]

The same estimates hold on a fixed complex physical-source polydisc. This derivative statement requires an extension of LE4; it is not obtained by differentiating its real inequality.

Here is that extension. At a fixed real \(\tau_*>0\), allow
\(|\tau-\tau_*|\le c\tau_*\), with a sufficiently small numerical \(c\), and a fixed small complex neighborhood of the compact \(\beta\)-interval. Then \(\operatorname{Re}(1/\tau)\ge c'/\tau_*\), and \(|1/\tau|\asymp1/\tau_*\). The one-site Laplace argument of LE11–LE12 works uniformly in this sector: expanding on \(|u|\le1/2\), the leading integral is
\(\sqrt{\pi\tau}/2\), with the branch positive on positive \(\tau\); the integrated odd coefficients vanish and the relative error is \(O(\tau_*)\). The Gaussian tail bound uses \(\operatorname{Re}(1/\tau)\), and the leading term bounds the complex normalizer away from zero. The same argument gives the two-term expansion with \(O(\tau_*^2)\) error.

Absolute moments of the resulting complex tilted one-site measures have the same powers of \(\tau_*\) as in SM7. The integration-by-parts estimate gives their signed first moment \(O(\tau_*)\), so the single-edge polymer cancellation is still \(O(\tau_*^2)\). The absolute rooted cluster estimates of LE16–LE22 therefore hold throughout the disk, uniformly in its center and graph volume. They give a normally convergent, support-assigned holomorphic remainder of norm \(C\tau_*^2\). Cauchy's formula on a circle of radius \(c\tau_*/2\) gives the middle estimate in HF14. A fixed-radius complex \(\beta\) circle gives the last estimate. Source derivatives are handled by SM8–SM10. This argument also shows that the finite-graph expectations below have one-sided first derivatives at \(\tau=0\).

For any \(C^1\) temperature path \(\beta(\tau)\), the exact sign score, modulo an irrelevant constant, is

\[
 \begin{split}
 \mathscr S_\tau
 &=\beta' E+A_\beta+\tau\beta'\partial_\beta A_\beta
          +\partial_\tau R+\beta'\partial_\beta R\\
 &=[\beta'+a_\beta+\tau\beta'a_\beta']E
        +[r_\beta+\tau\beta'r_\beta']Q_G
        +\partial_\tau R+\beta'\partial_\beta R.
 \end{split}
 \tag{HF15}
\]

For a fixed sign observable \(F\),
\(\frac d{d\tau}\langle F\rangle=\operatorname{Cov}(F,\mathscr S_\tau)\).
The last two terms are present even on HF11.

### 2.1 Exact hard-spin tangent of a physical polynomial

Let \(M_w(\phi)=\sum_xw_x\phi_x\), \(S_w(s)=\sum_xw_xs_x\), and let \(f\) be a fixed polynomial. At fixed finite graph and reference temperature \(\beta_0\), the conditional mean, covariance and higher-cumulant estimates SM1–SM2 and QT21 give

\[
 \begin{split}
 \left.\frac d{d\tau}\mathbb E_{\beta(\tau),\tau}
                         f(M_w)\right|_{\tau=0}
 ={}&\operatorname{Cov}_{I,\beta_0}
        \bigl(f(S_w),A_{\beta_0}+\beta'(0)E\bigr)\\
 &+\mathbb E_I\!\left[
      f'(S_w)S_{B_{\beta_0}w}\right]
       +\frac{q_w}{2}\mathbb E_I f''(S_w),
 \end{split}
 \tag{HF16}
\]

where \(B_\beta=z_\beta I-\beta\mathcal L_G/8\). For example, expand the polynomial conditionally on the signs. Its mean displacement is \(\tau S_{B_\beta w}+O(\tau^2)\), its centered variance is \(\tau q_w+O(\tau^2)\), and every conditional cumulant of order at least three is \(O(\tau^2)\) for this fixed source and order. The sign marginal contributes the covariance in the first line. Thus HF16 includes the complete first-order action, source averaging and Gaussian contact.

Choose \(\beta'(0)=-a_{\beta_0}\), divide the physical source by
\(Z(\tau)=e^{z_{\beta_0}\tau}\), and multiply its generating function by
\(\exp(-\tau q_wh^2/2)\). The residual first derivative is exactly

\[
 r_{\beta_0}\operatorname{Cov}_I(e^{hS_w},Q_G)
       -\frac{\beta_0h}{8}
          \mathbb E_I[e^{hS_w}S_{\mathcal L_Gw}].
 \tag{HF17}
\]

The multiplication subtracts specified contact coefficients of a generating function. It is not the subtraction of an independent Gaussian field from a probability space.

## 3. A uniform lower thermal response and calibrated curves

The next elementary inequality supplies a quantitative inverse for finite-source variance calibration.

**Lemma HF-P.** Consider a finite zero-field Ising graph of maximum degree at most \(D\), with every present edge of strength \(\beta\in[b,B]\), \(0<b<B<\infty\). For distinct vertices \(x,y\),

\[
 \boxed{\partial_\beta G_\beta(x,y)\ge c_{b,B,D}G_\beta(x,y),
 \qquad c_{b,B,D}=2\tanh(b)e^{-2BD}.}
 \tag{HF18}
\]

**Proof.** In the FK edge law the conditional probability of an edge being open lies between \(\tanh b\) and \(1-e^{-2B}\). For the increasing connectivity event \(F=\mathbf1_{\{x\leftrightarrow y\}}\), conditional covariance at edge \(e\) is
\(p_e(1-p_e)\mathbf1_{\{e\ {\rm pivotal}\}}\). The remaining term in the law of total covariance is nonnegative: both the conditional event probability and \(p_e\) are increasing functions of the other edges, whose marginal is associated. Therefore

\[
 \operatorname{Cov}(F,\omega_e)
 \ge \tanh(b)e^{-2B}\,\mathbb P(e\ {\rm pivotal}).
 \tag{HF19}
\]

Condition now on all edges not incident to \(x\). If \(y\) is reachable from \(x\) after some incident edges are inserted, there is a neighbor of \(x\) connected to \(y\) in this outside record. Select one such neighbor deterministically. Closing all other at most \(D-1\) incident edges makes the selected edge pivotal, regardless of its current value. Successive conditional closed-edge probabilities are at least \(e^{-2B}\). Consequently

\[
 \sum_{e\ni x}\mathbb P(e\ {\rm pivotal})
 \ge e^{-2B(D-1)}\mathbb P(x\leftrightarrow y).
 \tag{HF20}
\]

The FK weight is proportional to
\(2^{k(\omega)}(e^{2\beta}-1)^{|\omega|}\). Its temperature derivative is
\[
 \partial_\beta\mathbb EF
 =\frac{2}{1-e^{-2\beta}}\sum_e\operatorname{Cov}(F,\omega_e).
\]
Use its prefactor lower bound \(2\), HF19, HF20, and Edwards–Sokal. This proves HF18, including disconnected graphs where both sides can vanish.

It follows that every nonnegative source satisfies

\[
 \partial_\beta V_{I,\beta}(w)
 \ge c_{b,B,D}\bigl(V_{I,\beta}(w)-\|w\|_2^2\bigr).
 \tag{HF21}
\]

Suppose its nearest-neighbor overlap obeys
\[
 \sum_{\{x,y\}\in E_G}w_xw_y\ge\alpha_0\|w\|_2^2,
 \qquad \alpha_0>0.
 \tag{HF22}
\]
Turning off all edges but one and applying GKS gives
\(G_\beta(x,y)\ge\tanh b\) on each edge. Hence
\[
 V_{I,\beta}(w)\ge(1+2\alpha_0\tanh b)\|w\|_2^2,
 \qquad
 \partial_\beta\log V_{I,\beta}(w)\ge c_0>0,
 \tag{HF23}
\]
where \(c_0\) depends only on \(b,B,D,\alpha_0\).

### 3.1 Global finite-volume calibration at small softness

Fix \(\beta_0\in(b,B)\), a source satisfying HF22, and
\(V_0=V_{I,\beta_0}(w)\). With \(z_0=z_{\beta_0}\) and \(q=q_w\), define the corrected variance

\[
 \mathcal C_{G,w}(\beta,\tau)
 =e^{-2z_0\tau}\operatorname{Var}_{\beta,\tau}(M_w)-\tau q.
 \tag{HF24}
\]

**Theorem HF-C.** There are \(K,\tau_0>0\), depending only on the fixed parameter interval, \(D,\alpha_0\), such that for every such finite graph and source, the equation

\[
 \mathcal C_{G,w}(\beta_{G,w}(\tau),\tau)=V_0
 \tag{HF25}
\]

has a unique solution in a fixed compact subinterval of \((b,B)\), for \(0\le\tau\le\tau_0\), and

\[
 \beta_{G,w}(0)=\beta_0,\qquad
 |\beta_{G,w}(\tau)-\beta_0|\le K\tau.
 \tag{HF26}
\]

The curve is smooth for \(\tau>0\) and has a one-sided first derivative at zero. These assertions concern each finite graph; no volume-uniform bound on all its derivatives is asserted.

To prove existence with uniform constants, BC3 at order two gives
\[
 e^{-C\tau}V_{I,\beta e^{-C\tau}}(w)
 \le V_{\beta,\tau}(w)
 \le e^{C\tau}V_{I,\beta e^{C\tau}}(w).
 \tag{HF27}
\]
Its target \(e^{2z_0\tau}(V_0+\tau q)\) differs from \(V_0\) by a multiplicative \(e^{O(\tau)}\), uniformly since \(q\le V_0/8\). Integrate HF23. At \(\beta_0-K\tau\) the upper bound in HF27 is below the target, and at \(\beta_0+K\tau\) its lower bound is above the target, once \(K\) is chosen sufficiently large. Reduce \(\tau_0\) so all comparison couplings remain in \([b,B]\).

The physical quartic variance is strictly increasing in \(\beta\). GKS gives nonnegative covariance of every term in \(M_w^2\) with every edge energy, and
\[
 \partial_\beta V_{\beta,\tau}(w)
 \ge2\sum_{\{x,y\}\in E_G}w_xw_y
                          \operatorname{Var}(\phi_x\phi_y)>0.
 \tag{HF28}
\]
At \(\tau>0\) the finite quartic density is positive and the displayed edge products are nonconstant; HF22 ensures a positive coefficient. At \(\tau=0\), HF23 applies. Thus the root is unique throughout the interval and the finite-dimensional implicit function theorem proves its smoothness. HF14 and HF16 supply the one-sided statement at zero.

### 3.2 The explicit calibrated tangent

All expectations in the next display are ordinary finite Ising expectations at \(\beta_0\). Put
\[
 T_w=\operatorname{Cov}_I(S_w^2,E)>0,\qquad
 H_w=\mathbb E_I[S_wS_{\mathcal L_Gw}],
\]
\[
 \theta_w=
 \frac{\operatorname{Cov}_I(S_w^2,Q_G)-(4/\beta_0)H_w}{T_w}.
 \tag{HF29}
\]
Differentiating HF25 with HF16 gives
\[
 \boxed{\beta'_{G,w}(0)=-a_{\beta_0}-r_{\beta_0}\theta_w.}
 \tag{HF30}
\]
The scalar-source and contact terms cancel precisely because they were included in HF24. If \(w\) is constant on a regular torus, \(H_w=0\), and the residual score
\(Q_G-\theta_wE\) is orthogonal to \(S_w^2\) in covariance.

More generally define contact-corrected moments by
\[
 \mathcal P_{k,\tau}(x)=
 \sum_{j=0}^{\lfloor k/2\rfloor}
 \frac{k!}{j!(k-2j)!}\left(-\frac{\tau q}{2}\right)^j
                                      x^{k-2j},
 \qquad X_\tau=e^{-z_0\tau}M_w.
 \tag{HF31}
\]
The expectation of the corrected second-degree polynomial,
\(\mathbb E\mathcal P_{2,\tau}(X_\tau)\), equals \(V_0\) by HF25. Here \(\mathcal P_{2,\tau}(x)=x^2-\tau q\); no assertion about a new probability law is made. For every fixed integer \(k\),
\[
 \boxed{
 \left.\frac d{d\tau}
 \frac{\mathbb E\mathcal P_{k,\tau}(X_\tau)}{V_0^{k/2}}
 \right|_{\tau=0}
 =
 \frac{r_{\beta_0}}{V_0^{k/2}}
   \operatorname{Cov}_I(S_w^k,Q_G-\theta_wE)
 -\frac{k\beta_0}{8V_0^{k/2}}
       \mathbb E_I[S_w^{k-1}S_{\mathcal L_Gw}].}
 \tag{HF32}
\]
For \(k=2\) the right side is zero by HF29. Thus the thermal projection used here is an explicitly measured finite-source covariance quotient, not a claimed derivative of the infinite critical manifold.

### 3.3 Uniform control of the initial slopes

The edge-transport inequality CQ20–CQ21 can be symmetrized on a path \(y-x-z\). For a nonnegative linear combination \(F\) of even spin monomials,
\[
 \operatorname{Cov}(F,s_ys_z)
 \le\frac{1+\tanh(\beta_0)^{-1}}2
   [\operatorname{Cov}(F,s_xs_y)+\operatorname{Cov}(F,s_xs_z)].
 \tag{HF33}
\]
Summing over stars, with \(F=S_w^2\), gives
\[
 -\frac{3\beta_0}{8}
 \le\frac{\operatorname{Cov}(S_w^2,A_{\beta_0})}{T_w}
 \le-\frac{3\beta_0}{8}
       +\frac{\beta_0^2}{8}(D-1)
                       [1+\tanh(\beta_0)^{-1}].
 \tag{HF34}
\]
The source-Laplacian term also has a volume-independent bound. GKS implies
\(G(x,z)\ge G(x,y)G(y,z)\ge\tanh(b)G(x,y)\) when \(y\sim z\). Summing with positive weights gives
\[
 |\mathbb E S_wS_{\mathcal L_Gw}|
 \le D[1+\tanh(b)^{-1}]\,V_0.
 \tag{HF35}
\]
Combine HF23, HF30 and HF34–HF35. The initial calibration slopes are bounded independently of volume and source support. Bounded initial slopes and HF26 do not justify exchanging a large-volume limit with a derivative at \(\tau=0\).

## 4. Calibrations select critical parameters in an explicit order of limits

Set \(\beta_0=\beta_I\). For \(w_R=\mathbf1_{\Lambda_R}\), form the calibration HF25 on a larger **free** ambient cube \(\Lambda_H\), \(H>R\). Its reference variance is also computed in that ambient cube:
\[
 V_{0,R,H}=V_{I,\beta_I,\Lambda_H}^{\mathrm f}(w_R).
 \tag{HF36}
\]
The source overlap HF22 has a fixed positive lower bound for \(R\ge1\), so Theorem HF-C applies uniformly in \(R,H\). Denote its curve by \(\beta_{R,H}(\tau)\).

**Theorem HF-S — qualitative critical selection.** For every fixed \(0<\tau\le\tau_0\),
\[
 \boxed{
 \lim_{R\to\infty}\limsup_{H\to\infty}
   |\beta_{R,H}(\tau)-\beta_c(1/\tau)|=0.}
 \tag{HF37}
\]
The ambient-volume limit is taken first while the observed source remains fixed. No assertion is made here for \(H\asymp R\), or for an arbitrary prescribed relation \(H(R)\).

**Proof.** Write \(n_R=|\Lambda_R|\) and
\(V_{I,\infty}(w_R)\) for the critical infinite-state Ising variance. Its two qualitative properties are
\[
 \frac{V_{I,\infty}(w_R)}{n_R}\longrightarrow\infty,
 \qquad
 \frac{V_{I,\infty}(w_R)}{n_R^2}\longrightarrow0.
 \tag{HF38}
\]
For the first, fix any finite correlation radius and sum the nonnegative correlations from all interior source sites. Then let that radius increase, using divergence of the critical susceptibility. For the second, critical uniqueness makes the translation-invariant state ergodic with zero mean, so the mean ergodic theorem applied to the block average gives convergence to zero in \(L^2\).

Fix \(\varepsilon>0\), small enough that
\(\beta_\pm=\beta_c(1/\tau)\pm\varepsilon\) stay in the fixed positive compact interval. Below criticality the infinite soft susceptibility is finite, so
\[
 V_{\beta_-,\tau,\infty}(w_R)\le\chi_{\beta_-,\tau}n_R.
\]
Above criticality, the free state's even correlations equal those of the plus state: this follows from the classification of translation-invariant quartic Gibbs states in [GPPS, Theorem 1.2] and spin-flip symmetry. FKG in the plus state gives
\[
 V_{\beta_+,\tau,\infty}(w_R)
       \ge m(\beta_+,\tau)^2n_R^2,\qquad m(\beta_+,\tau)>0.
\]
By HF38, for all sufficiently large \(R\), the infinite-volume target
\[
 e^{2z_0\tau}
       [V_{I,\infty}(w_R)+\tau n_R/8]
\]
lies strictly between these two variances. At this fixed \(R\), all three finite-free-volume variances converge as \(H\to\infty\), with their second moments. Thus the strict inequalities hold for every sufficiently large \(H\). The unique finite calibration root is between \(\beta_-\) and \(\beta_+\), proving HF37.

This argument uses neither differentiability of \(\beta_c\) nor a macro-magnetization lower bound in a fresh free box of size comparable to the source. It only uses the actual infinite state above criticality and finite-source convergence to it.

An important consequence of the quantifiers is the following existence statement. Fix a terminal softness \(\tau_*>0\), an observation radius \(R\), a desired finite buffer size \(L_R\), and any accuracy \(\eta_R>0\). By choosing a sufficiently large **separate calibration source** \(\Lambda_{N_R}\), and then a sufficiently large calibration ambient domain \(\Lambda_{H_R}\), one can ensure
\[
 |\beta_{N_R,H_R}(\tau_*)-\beta_c(1/\tau_*)|
       \le\eta_R.
 \tag{HF39}
\]
The resulting entire finite curve still starts at \(\beta_I\), is smooth, and satisfies HF26. The required \(N_R,H_R\) are not quantitatively bounded by this proof. Only the specified endpoint is forced into this tube; no uniform approximation to the full critical curve is silently asserted.

## 5. Exact response at finite softness

In a finite graph, let
\[
 \mathcal E(\phi)=\sum_{\{x,y\}\in E_G}\phi_x\phi_y,\qquad
 \mathcal Q(\phi)=\sum_{x\in V}(\phi_x^2-1)^2.
 \tag{HF40}
\]
For any smooth finite curve \(\beta(\tau)\), \(\tau>0\), its physical score is exactly
\[
 U_\tau(\phi)=\tau^{-2}\mathcal Q(\phi)
                              +\beta'(\tau)\mathcal E(\phi).
 \tag{HF41}
\]
Thus \(\frac d{d\tau}\mathbb EF=\operatorname{Cov}(F,U_\tau)\) for every fixed polynomial \(F\). The apparently singular first term cannot be estimated by its absolute size near zero; its centered responses have the finite limit supplied by HF16.

On the calibration graph, the curve is explicitly determined by
\[
 \boxed{
 \beta'_{G,w}(\tau)=
 \frac{2z_0V_{\beta,\tau}(w)+e^{2z_0\tau}q_w
       -\tau^{-2}\operatorname{Cov}(M_w^2,\mathcal Q)}
      {\operatorname{Cov}(M_w^2,\mathcal E)}.}
 \tag{HF42}
\]
Its denominator is strictly positive by HF28. The quotient involves finite integrals in the original quartic model. Its limit at zero is HF30, so this is an actual finite-volume interpolation rather than notation for an unknown derivative of \(\beta_c\).

For the contact-corrected polynomials HF31, the complete response is
\[
 \frac d{d\tau}\mathbb E\mathcal P_{k,\tau}(X_\tau)
 =\operatorname{Cov}(\mathcal P_{k,\tau}(X_\tau),U_\tau)
   -z_0\mathbb E[X_\tau\mathcal P'_{k,\tau}(X_\tau)]
   -\frac{q_w}{2}\mathbb E\mathcal P''_{k,\tau}(X_\tau).
 \tag{HF43}
\]
Indeed \(\partial_\tau\mathcal P_{k,\tau}=-(q_w/2)\mathcal P''_{k,\tau}\), and \(X_\tau=e^{-z_0\tau}M_w\). This identity keeps the amplitude/source terms explicit at every finite softness.

### 5.1 Response of variance-normalized physical moments

For comparison of field shapes it is often preferable to avoid contact-corrected statistics and use the original physical observable with its actual variance. Write
\[
 V_\tau=\mathbb E M_w^2,\qquad
 m_{2k}(\tau)=\frac{\mathbb E M_w^{2k}}{V_\tau^k},
\]
\[
 F_{2k,\tau}=M_w^{2k}
           -k\,\frac{\mathbb E M_w^{2k}}{V_\tau}\,M_w^2.
 \tag{HF44}
\]
Then the exact derivative is
\[
 \boxed{
 \mathscr D_{2k}(\tau):=\frac d{d\tau}m_{2k}(\tau)
   =V_\tau^{-k}\operatorname{Cov}(F_{2k,\tau},U_\tau).}
 \tag{HF45}
\]
There is no omitted source or volume term in HF45. For a fixed mixed product
\(F=\prod_{j=1}^q M_{v_j}\), normalize by one positive reference source variance \(V_\tau=\mathbb E M_w^2\). The corresponding derivative is
\[
 \mathscr D_{\mathbf v}(\tau)
 =V_\tau^{-q/2}\left[
       \operatorname{Cov}(F,U_\tau)
       -\frac q2\,\frac{\mathbb EF}{V_\tau}
                      \operatorname{Cov}(M_w^2,U_\tau)\right].
 \tag{HF46}
\]
This permits common-normalization comparisons, not only the Binder ratio of a separate source.

At \(\tau=0\), insert HF16 into HF45. If
\(V=\mathbb E_I S_w^2\), \(m_{2j}=\mathbb E_I S_w^{2j}/V^j\), then
\[
 \begin{split}
 \mathscr D_{2k}(0)
 ={}&V^{-k}\operatorname{Cov}_I
       \left(S_w^{2k}-k\frac{\mathbb E_I S_w^{2k}}V S_w^2,\,
                    A_{\beta_0}+\beta'(0)E\right)\\
 &-\frac{k\beta_0}{4V^k}
    \left[\mathbb E_I S_w^{2k-1}S_{\mathcal L_Gw}
       -\frac{\mathbb E_I S_w^{2k}}V
                         \mathbb E_I S_wS_{\mathcal L_Gw}\right]\\
 &+\frac{kq_w}{V}
                  [(2k-1)m_{2k-2}-m_{2k}].
 \end{split}
 \tag{HF47}
\]
The scalar coefficient \(z_0\) has canceled exactly. The last line is the Gaussian-contact effect on a variance-normalized statistic; it vanishes identically for Gaussian moment values. Along the calibrated path, HF30 identifies the action score in the first line as
\(r_{\beta_0}(Q_G-\theta_wE)\), when the observation and calibration source coincide. If they differ, use the independently specified calibration source in HF30.

## 6. A scale-integrated criterion with boundary and endpoint costs paid

The response curve can be calibrated in one graph and used to define the temperature in another. This is useful because HF39 can place its endpoint very close to the actual critical parameter without making a differentiability assumption.

Fix a sufficiently small terminal \(\tau_*>0\). Let \(w_R\ge0\) be supported in \(\Lambda_R\), and use an observation domain \(D_{L_R}\), \(L_R\ge2R\). Choose any finite calibration curve \(\beta_R(\tau)\) supplied above, with \(\beta_R(0)=\beta_I\). In HF41 and HF45 compute the observables and covariances in the **observation** graph \(D_{L_R}\), at \((\beta_R(\tau),1/\tau)\). The derivative \(\beta_R'\) is computed from HF42 on its separate calibration graph.

Define the endpoint temperature cost
\[
 \epsilon_R=L_R^2
       |\beta_R(\tau_*)-\beta_c(1/\tau_*)|,
 \qquad
 d_R=\frac{R}{L_R}.
 \tag{HF48}
\]
For \(d_R,\epsilon_R\) sufficiently small, the prior critical free-box theorem and an ordinary finite-graph temperature response give

\[
 \boxed{
 \begin{split}
 &\left|
 m_{2k}^{\infty,\ {\rm critical}\ \varphi^4_{1/\tau_*}}(w_R)
       -m_{2k}^{\infty,\ {\rm critical}\ I}(w_R)
                  \right|\\
 &\quad\le C_k\left[
      d_R(1+\log(1/d_R))^{k-1}+\epsilon_R\right]
      +\int_0^{\tau_*}|\mathscr D_{2k,R}(\tau)|\,d\tau.
 \end{split}}
 \tag{HF49}
\]

Here each \(m_{2k}\) uses the variance of its own displayed physical state. A version with mixed products and one common reference-source variance replaces HF45 by HF46 and has the same endpoint costs, with constants for the fixed list of source envelopes.

### 6.1 Why each endpoint term is available

At both critical endpoints, QB3–QB5 in [quartic-boundary-capture.md](quartic-boundary-capture.md) compare the prescribed infinite state with its fresh free-box state. The variance deficit is at most \(CR/L_R\), and the normalized \(2k\)-moment error is bounded by
\(C_kd_R[1+\log(1/d_R)]^{k-1}\). Renormalizing by each actual variance changes this bound only by a constant. These statements apply to the exact original quartic family and original Ising model.

For completeness, the temperature comparison at the soft endpoint requires no reflection positivity away from criticality. On the finite observation graph set
\(\chi_*=\max_x\sum_yG_*(x,y)\), using the covariance at the actual critical quartic parameter. Its free-box infrared bound is \(\chi_*\le CL_R^2\), uniformly for the large-\(g\) family in this note. The Griffiths–Simon passage gives GKS, GHS, and the four-point Lebowitz inequality for the fixed one-site quartic law. Along a pair-coupling interpolation they imply the same matrix inequality as in the Ising proof of LR:
\[
 G'\le G\,|\dot J|\,G
 \quad\text{entrywise}.
 \tag{HF50}
\]
The usual positive resolvent bound applies if
\(\eta=D|\delta\beta|\chi_*<c\). GHS bounds the difference of source pressures by \(C\eta\,w^TG_*w\) at the variance-normalized source. GKS makes all coefficients of an ordered moment-generating-function difference nonnegative, so extracting a fixed even coefficient gives \(C_k\eta\). For a temperature below the reference, enlarge both comparison endpoints around it and use the same resolvent. The variance ratio is \(1+O(\eta)\); hence the own-variance-normalized moments differ by \(C_k\eta\). This proves the \(C_k\epsilon_R\) term in HF49.

This is the LR proof with real-spin GKS/GHS/Lebowitz inputs, all passed through the finite GS approximation. Diagonal covariances need not equal one; they are retained in \(G_*\) and \(\chi_*\). Mixed signed sources are bounded by their positive coefficient envelope as in HW11. No such assertion is being made for the range-two truncated pair family.

Inside the observation graph, integrate the exact identity HF45 between \(0\) and \(\tau_*\). The endpoints are precisely the free Ising model at \(\beta_I\) and the free soft model at the calibrated terminal temperature. This supplies the last term of HF49. The derivative extends continuously to zero at each fixed graph by HF16, so the integral is well defined.

### 6.2 One fully specified outer-scale choice

For example, choose
\[
 L_R=\lceil R^2\rceil.
 \tag{HF51}
\]
Use HF39 to choose a larger calibration source and then its ambient domain so that
\[
 |\beta_R(\tau_*)-\beta_c(1/\tau_*)|\le L_R^{-3}.
 \tag{HF52}
\]
These choices exist for every fixed \(\tau_*\). Then all boundary and endpoint-temperature terms in HF49 are bounded by
\[
 C_k\left[R^{-1}(1+\log R)^{k-1}+R^{-2}\right].
 \tag{HF53}
\]
The calibration scales are obtained through the qualitative order of limits in HF37; no numerical relation between them and \(R\) is asserted.

The following is therefore a concrete sufficient **finite-graph response criterion** for fixed-strength critical universality:
\[
 \boxed{
 \int_0^{\tau_*}|\mathscr D_{2k,R}(\tau)|\,d\tau\longrightarrow0
 \quad\text{for every fixed }k,}
 \tag{HF54}
\]
with the completely specified physical score HF41, derivative HF42, and observation construction HF51–HF52. For common-normalization field moments, require the corresponding statement for HF46 on each fixed finite list of source profiles.

For any moving family \(g(a)\gg a^{-2}\), the previously proved HW comparison already matches its critical field moments to Ising. Thus establishing HF54 and its common-normalization versions would connect the fixed terminal strength to that moving family. The present note proves the reduction and the endpoint controls, not HF54.

## 7. What the first tangent resolves, and what remains

### 7.1 The microscopic source terms can be separated at the hard endpoint

Let \(w_{R,x}=f(x/R)\), where \(f\ge0\) is a fixed nonzero compactly supported smooth profile, positive on a cube. Choose a smooth nonnegative envelope \(W_R\) for it and its derivatives. If the ambient boundary lies outside the source neighborhood,
\[
 |\mathcal L_Gw_R|\le C_fR^{-2}W_R.
 \tag{HF55}
\]
At the critical Ising hard endpoint, translation invariance and covering by finitely many translates of a cube on which \(f\) is bounded below give
\(V_I(W_R)\le C_fV_I(w_R)\). The same comparison holds in free domains with \(L_R/R\) large, by the proved critical variance capture. GHS and the positive envelope therefore give
\[
 \frac{|\mathbb E_I S_{w_R}^{k-1}S_{\mathcal L_Gw_R}|}
                         {V_I(w_R)^{k/2}}
 \le C_{k,f}R^{-2}.
 \tag{HF56}
\]
Also \(q_{w_R}/V_I(w_R)\to0\), by the first assertion of HF38 and the inner cube lower bound. Consequently the scalar, source-Laplacian, and contact effects in HF47 are either exactly canceled or vanish at growing scale at \(\tau=0\). In HF29, HF23 and HF56 show that the source correction to the projection coefficient is \(O(R^{-2})\).

The surviving first-order macroscopic question is therefore the normalized covariance with
\[
 Q_G-
 \frac{\operatorname{Cov}_I(S_{w_R}^2,Q_G)}
      {\operatorname{Cov}_I(S_{w_R}^2,E)}\,E,
 \tag{HF57}
\]
up to the explicitly bounded source term. This identifies the projected residual operator whose response must be studied. It is substantially more specific than an unspecified stability of a critical manifold.

### 7.2 Locality alone does not bound the integrated critical response

HF14 is a local interaction-norm estimate. Even for a bounded sign observable \(|F|\le1\), using it only through the absolute size of the action score gives
\[
 |\operatorname{Cov}(F,\partial_\tau R+\beta'\partial_\beta R)|
 \le C|V|\,[\tau+\tau^2|\beta'|].
 \tag{HF58}
\]
At fixed \(\tau_*>0\) this is not a vanishing observation-scale bound. Retaining only HF12 and silently dropping HF58 would remove a term that can be extensive. Similarly the positive log coefficient of \(Q_G\), or its formal fourth-order Fourier symbol in the bulk, does not establish a decaying response to HF57 in the interacting spin state.

The finite calibration curves do not cure this issue by definition: they cancel one specified variance response, while higher normalized moments require HF45–HF46. Nor does HF37 imply the derivative formula for \(\beta_c\). It supplies an iterated limit of parameters; interchanging that limit with the tangent at zero would require a uniform response theorem that is not proved here.

The remaining task can now be stated without a hidden boundary cost or an assumed critical derivative: control the finite projected stiffness responses HF45–HF46 uniformly along the calibrated curves, with a vanishing scale-integrated bound. Their leading hard-endpoint content is HF57, and their exact finite-softness content is HF41–HF43. A uniform decay estimate for that residual, together with the already paid endpoints, would give the desired fixed-strength-to-moving-strength bridge. No such decay, positive fourth-defect limit, pure-power exponent, or conformal field is asserted in this note.

### 7.3 Concurrent first-order model comparison

Session 6's [weak-even-fk-comparison.md at revision 756b8757d63a79329b7747cb19a0de676afe130b](https://github.com/TheorySwampland/ising-model-cache/blob/756b8757d63a79329b7747cb19a0de676afe130b/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md), WE30–WE35, derives
\[
 |\beta_c(g)-\beta_c^{(1)}(g)|\le Cg^{-2},
\]
where the first-order model retains the complete nearest-neighbor and range-two pair action LE23. Its weak-even-action FK envelopes are a concurrent author result, credited here at a frozen revision, not a published theorem or an input required for HF1–HF58. This strengthens critical-parameter matching to the complete first-order pair family; it does not identify a first derivative of the critical curve or bound HF54.

The companion [pair-truncation-reflection.md](pair-truncation-reflection.md) records a bond-reflection-positivity obstruction for that truncated family. The present endpoint ledger invokes infrared and reflection inputs only for the original critical quartic family and original Ising model.

## Sources and dependency scope

- [local-effective-action.md](local-effective-action.md), LE3–LE4 and LE23–LE25: complete action and first-order source coefficients. HF5–HF12 are new exact decompositions of those coefficients. HF14 extends its already stated cluster proof to a complex softness disk before taking a derivative.
- [source-matching.md](source-matching.md), SM1–SM2 and SM8–SM12; [quartic-transfer.md](quartic-transfer.md), QT21: conditional source derivatives and cumulants used in HF16. No derivative is taken from an absolute real-source error bound alone.
- [critical-boundary-comparison.md](critical-boundary-comparison.md), BC1–BC4: the exact finite FK/physical-moment envelope and the bounded critical-coupling interval. [critical-shift-quantitative.md](critical-shift-quantitative.md), CQ20–CQ21: the edge-removal covariance identity used only in HF33–HF34.
- [quartic-boundary-capture.md](quartic-boundary-capture.md), QB3–QB5: the actual critical quartic and Ising boundary estimates. Its inherited finite reflection argument and published GS/infrared inputs retain their stated authorship and scope. [localized-response.md](localized-response.md), Theorem 1, supplies the response proof extended through finite GS in HF50. The result does not assume reflection positivity for the first-order range-two pair action.
- **[GPPS]** T. S. Gunaratnam, C. Panagiotis, R. Panis and F. Severo, *Random tangled currents for \(\varphi^4\): translation invariant Gibbs measures and continuity of the phase transition*, [arXiv:2211.00319v2, primary HTML](https://arxiv.org/html/2211.00319v2), 23 March 2025. Theorem 1.2 supplies the translation-invariant Gibbs-state classification used above criticality in HF37; Theorems 1.2–1.3 give the critical uniqueness already used by this unit. Proposition 3.24 and Appendix B supply finite GS moment passage and the correlation inequalities used above.
- **[DP]** H. Duminil-Copin and R. Panis, *New lower bounds for the (near) critical Ising and phi4 models' two-point functions*, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), critical susceptibility convention (1.3) and the sharpness framework already documented in [subcritical-stability.md](subcritical-stability.md). Used for subcritical finite susceptibility and critical divergence in HF38.
- The finite FK covariance/pivotal proof HF18–HF23, the uniform calibration theorem, the iterated critical selection, and the exact compensated-response ledger are derived here. No independent re-audit of the unchanged comparison and boundary proofs was undertaken.

## Sixth-batch continuation: exact quadratic score and paid initial layer

[score-transport-identities.md](score-transport-identities.md), ST12–ST20,
replaces the quartic insertion in HF45–HF46 by an exact quadratic
mass/energy score after variance normalization. Its global dilation
term cancels identically. ST53–ST55 use this note's critical selection
at two prescribed endpoints, paying the initial comparison with any
moving family \(g_R\gg R^2\) and leaving only a shortened positive-softness
response integral. ST56–ST57 separately retain the scalar amplitude
integral. The remaining homogeneous quadratic response and that
amplitude convergence are unproved.
