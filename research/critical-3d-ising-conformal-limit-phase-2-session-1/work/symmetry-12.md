# Product limits of growing sparse cores and the sharp sampling threshold

Date: 2026-10-28 (America/Los_Angeles). Thirteenth exploration batch, continuing published main 0ef13b7c3419f74fa6b3cfbb9fa748ffe1b8fa8f. The complete unit ENTRY was read. These are author derivations, without an independent review or a claim of historical priority. Other units and the frozen Phase 1 remain read-only.

## 1. Actual-model results

Throughout, mu is the prescribed infinite-volume critical free state of the nearest-neighbor Ising model on Z^3. For an integer m at least 2 and a real L at least 1, set

\[
 I_L=\mathbb Z^3\cap[-L,L]^3,\qquad
 V_{m,L}=m I_L,\qquad
 \nu_{m,L}=\mathcal L_\mu((\sigma_{mz})_{z\in I_L}).
\tag{WP1}
\]

Let pi_L be independent unbiased spins on the same finite index set. There are fixed positive constants c_0,C, depending only on the original model, such that

\[
 \boxed{
 \begin{aligned}
 \chi^2(\nu_{m,L}\Vert\pi_L)&\le C\frac{(L+1)^4}{m^2},\\
 D(\nu_{m,L}\Vert\pi_L)&\le C\frac{(L+1)^4}{m^2},\\
 \|\nu_{m,L}-\pi_L\|_{\rm TV}&\le C\frac{(L+1)^2}{m}
 \end{aligned}
 \quad\hbox{if }\frac{(L+1)^2}{m}\le c_0.
 }
\tag{WP2}
\]

Thus an entire growing core, with order L^3 observed spins, has a product-law approximation whenever L=o(sqrt(m)). This is an estimate for its actual joint law, including arbitrary functions of all those spins. It is stronger than convergence of each fixed finite marginal. The proof uses the original ordinary-moment Wick upper bound, a positive even-cycle expansion, and the original infrared bound. It does not use the hidden mass theorem, an effective pair interaction, or an assumed continuum limit.

There is also a sharp original-model constraint on linear reconstruction. For any fixed nonzero nonnegative smooth compactly supported profile f, put

\[
 b_R=c_\Phi R^{\Delta-3},\qquad
 X_R=b_R\sum_x f(x/R)\sigma_x,\qquad
 Z^{\rm pt}_{R,m}=b_Rm^3\sum_{z\in(m\mathbb Z)^3}
                         f(z/R)\sigma_z,
 \qquad \tfrac12<\Delta<1.
\tag{WP3}
\]

The same conclusion below holds for the exactly mass-preserving cell source of SP17. If m at least 2 and R/m tends to infinity, then, for every fixed p>0,

\[
 \boxed{
 c_{p,f}\,b_Rm^{3/2}R^{3/2}
 \le \bigl(E|X_R-Z^{\rm pt}_{R,m}|^p\bigr)^{1/p}
 \le C_{p,f}\,b_Rm^{3/2}R^{3/2}.
 }
\tag{WP4}
\]

In particular the residual tends to zero in probability if and only if

\[
 m^3R^{2\Delta-3}\longrightarrow0,
 \quad\hbox{equivalently}\quad
 m=o(R^{1-2\Delta/3}).
\tag{WP5}
\]

The sufficient cell-source upper estimate was already proved in [normalization-09.md](normalization-09.md), SP19–SP20. The new part is the matching lower bound in the actual Ising law, its probability consequence, and its combination with the growing-core product theorem. Section 6 also pays the difference between the cell source and the literal raw point field in (WP3).

At R=mL with L tending to infinity and L=o(sqrt(m)), the product theorem gives Gaussian sampled fluctuations. Their exact noise scale is s_R=b_Rm^(3/2)R^(3/2). On that scale the original bulk source tends to zero, while the raw point source converges to a nondegenerate Gaussian. For every candidate Delta in the target interval, s_R tends to infinity in this regime. Thus the Gaussian product-core limit cannot be substituted for a scaling limit of the original pure-power field.

## 2. Inherited Ising inputs and the ordinary Wick bound

Only the following original-model inputs are needed for the product theorem:

1. Zero-field spin-flip symmetry and nonnegative even spin correlations in finite free ferromagnetic Ising models and their specified infinite free limit.
2. The usual random-current switching lemma and its ordinary-moment Wick upper bound.
3. The critical infrared consequence

\[
 0\le G(x,y):=E_\mu\sigma_x\sigma_y
 \le \frac{C}{1+|x-y|},\qquad x,y\in\mathbb Z^3.
\tag{WP6}
\]

These are inherited inputs. Their use here concerns ordinary spin moments, not alternating Ursell signs or coupling monotonicity of higher Ursell functions. In particular, the previously withdrawn CJN import is not used.

For clarity, the ordinary Wick estimate can be recalled directly from switching. In a finite zero-field free model, let S be an even set of distinct sites, choose i in S, and write m_S=E product_{j in S} sigma_j. Under two currents with source sets S and the empty set, the component of i contains another site j of S. Switching gives

\[
 m_S\,\Pr^{S,\varnothing}(i\leftrightarrow j)
 =G(i,j)\,m_{S\setminus\{i,j\}}.
\tag{WP7}
\]

Summing over j in S minus i and using the union bound therefore gives

\[
 m_S\le\sum_{j\in S\setminus\{i\}}
       G(i,j)m_{S\setminus\{i,j\}}.
\tag{WP8}
\]

Iteration, with m_empty=1, yields

\[
 0\le m_S\le
 \sum_{M\in\mathcal M(S)}\prod_{\{i,j\}\in M}G(i,j),
\tag{WP9}
\]

where M(S) is the set of perfect matchings of S. Repeated occurrences are allowed in its usual list version: cancel two equal spins on the left and, on the right, retain the pairings that pair those two occurrences together, with covariance G(i,i)=1; induction pays the reduced list. If a source partition has zero weight, the undivided switching identity and the same inequality apply. Passage to the prescribed infinite state uses bounded finite spin products. Equation (WP9) is the standard Wick upper bound; its appearance here is not a new correlation inequality.

The public source check is explicit: Aizenman–Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and phi_4^4 models*, [author PDF](https://www.ihes.fr/~duminil/publi/20194dising.pdf), Lemma 2.3 and (2.6) give switching; the first inequality in (5.43) states (WP9). Those statements are not restricted to the paper's four-dimensional limiting theorem. Duminil-Copin's [2017 lectures](https://www.ihes.fr/~duminil/publi/2017PIMS.pdf), Theorem 4.8 and (4.17), give (WP6) in dimension three. The stated source passages were inspected for this note.

## 3. A complete finite-marginal determinant bound

Let V={x_1,...,x_N} be any finite set of distinct sites and let nu be its actual zero-field marginal. Let pi be uniform measure on {−1,1}^N. Define the symmetric matrix

\[
 A_{ij}=G(x_i,x_j)\quad(i\ne j),\qquad A_{ii}=0,
 \qquad \rho=\|A\|_{\rm op}.
\tag{WP10}
\]

All entries of A are nonnegative. The diagonal is deliberately removed; the identity matrix of single-spin variances is not part of the small-correlation matrix.

For S contained in {1,...,N}, put chi_S(eta)=product_{i in S} eta_i. The Walsh characters form an orthonormal basis in L^2(pi), and

\[
 \frac{d\nu}{d\pi}(\eta)=\sum_{S}m_S\chi_S(\eta),\qquad
 1+\chi^2(\nu\Vert\pi)=\sum_Sm_S^2.
\tag{WP11}
\]

Odd S have m_S=0. For even S, the right side of (WP9) is the hafnian haf(A_S), namely the sum of matching products. It follows that

\[
 1+\chi^2(\nu\Vert\pi)
 \le \sum_{S\ {m even}}\operatorname{haf}(A_S)^2.
\tag{WP12}
\]

### 3.1 The two-matching cycle count

Expand each square on the right as an ordered pair of perfect matchings, with the first matching colored red and the second blue. Every connected component of their union is either a double edge or an even simple cycle. The components have disjoint vertex sets.

A double edge {i,j} has one coloring and weight A_ij^2. An unoriented simple cycle of even length ell at least four has two alternating colorings and total weight 2 times the product of its edge entries. Therefore the complete right side of (WP12) is exactly the sum over vertex-disjoint collections of these components, with the empty collection contributing one.

Now expand

\[
 \exp\!\left(\sum_{k\ge1}
                 \frac{\operatorname{tr}(A^{2k})}{2k}\right).
\tag{WP13}
\]

The k=1 term has coefficient tr(A^2)/2=sum_{i<j}A_ij^2, exactly the double-edge weight. For ell=2k at least four, an unoriented simple ell-cycle occurs in tr(A^ell) through ell starting points and two orientations. Division by ell gives its required factor two. The exponential's factorials give the required product weight for each unordered collection of distinct components. Restricting that expansion to simple even cycles and double edges with mutually disjoint vertices thus gives precisely the sum in (WP12). All discarded repeated-vertex walks and all overlapping collections have nonnegative weights. This proves the inequality coefficientwise; no Gaussian law with covariance A is being asserted.

If rho<1, the positive series converges and the spectral theorem evaluates (WP13). Consequently

\[
 \boxed{
 1+\chi^2(\nu\Vert\pi)
 \le \det(I-A^2)^{-1/2}
 \le \exp\!\left(
       \frac{\|A\|_F^2}{2(1-\rho^2)}\right).
 }
\tag{WP14}
\]

For the last inequality, write the logarithm as one half of sum_j minus log(1-lambda_j^2), and use minus log(1-u) at most u/(1-rho^2). This includes negative eigenvalues of A; only their squares occur.

Jensen under nu and Cauchy–Schwarz under pi give the consequences

\[
 \begin{aligned}
 D(\nu\Vert\pi)
 &\le\log(1+\chi^2(\nu\Vert\pi)),\\
 \|\nu-\pi\|_{\rm TV}
 &\le\tfrac12\sqrt{\chi^2(\nu\Vert\pi)},\\
 |E_\nu F-E_\pi F|
 &\le\sqrt{\chi^2(\nu\Vert\pi)}\,
                      (E_\pi|F|^2)^{1/2}
 \quad(F\in L^2(\pi)).
 \end{aligned}
\tag{WP15}
\]

The last line is useful for unbounded normalized observables on a growing finite set, where total variation alone would not justify moment passage.

## 4. Applying the bound to the actual sparse point core

For the sites x_i=mz_i with z_i in I_L, (WP6) gives

\[
 A_{ij}\le\frac{C}{m|z_i-z_j|}\qquad(i\ne j).
\tag{WP16}
\]

Counting sites in shells of width one, uniformly in z_i,

\[
 \sum_{j\ne i}A_{ij}
 \le \frac{C}{m}\sum_{r=1}^{C(L+1)}r
 \le C\frac{(L+1)^2}{m},
\]
\[
 \sum_{j\ne i}A_{ij}^2
 \le\frac{C}{m^2}\sum_{r=1}^{C(L+1)}1
 \le C\frac{L+1}{m^2}.
\tag{WP17}
\]

There are at most C(L+1)^3 sites. Symmetry and the row bound therefore imply

\[
 \rho\le C\frac{(L+1)^2}{m},\qquad
 \|A\|_F^2\le C\frac{(L+1)^4}{m^2}.
\tag{WP18}
\]

Choose c_0 in (WP2) so that rho at most 1/2 and the exponential's argument in (WP14) is bounded. Equations (WP14)–(WP18) prove (WP2). A translated window has the same bound by original lattice stationarity. A fixed different compact shape contained in a box of radius C_f L only changes its constant.

This is the unconditional critical marginal. It is not a comparison uniform over arbitrary exterior retained configurations. Small interactions inside a finite core do not by themselves bound the effective field produced by the entire exterior. The companion interface analysis addresses a different object, the worst-case specification influence and the mass forced to escape beyond a growing core.

## 5. Gaussian fluctuations within the product regime

Suppose L=L(m) tends to infinity and L^2/m tends to zero. Let a_{m,z} be deterministic real weights supported in I_L, normalized by sum_z a_{m,z}^2=1, with max_z |a_{m,z}| tending to zero. Put

\[
 T_m=\sum_{z\in I_L}a_{m,z}\sigma_{mz}.
\tag{WP19}
\]

The corresponding independent-spin sum has moment generating function product_z cosh(t a_{m,z}). Taylor expansion of log cosh, uniformly for t in each fixed compact real interval, yields its convergence to exp(t^2/2). Indeed sum a^4 at most max a^2 tends to zero.

The error in passing to the actual law is bounded without a growing sup norm. Independent-spin Gaussian domination gives E_pi exp(2tT_m) at most exp(2t^2), and (WP15) gives

\[
 \left|E_\mu e^{tT_m}
       -\prod_z\cosh(t a_{m,z})\right|
 \le C\frac{(L+1)^2}{m}e^{t^2}.
\tag{WP20}
\]

Every fixed independent-spin moment of T_m is uniformly bounded. Applying (WP15) to T_m^k therefore also pays all fixed moment differences. Thus

\[
 T_m\ \Longrightarrow\ N(0,1),
 \qquad E_\mu T_m^k\longrightarrow E N(0,1)^k
 \quad(k\ge0).
\tag{WP21}
\]

The same argument applies jointly to finitely many weight arrays whose Gram matrices converge and whose maximal coefficients vanish: apply (WP20) to each fixed linear combination and (WP15) to each fixed polynomial. This is an actual Gaussian limit for sparse observations in the displayed regime. It says nothing yet about the original spin field on a macroscopic region containing all the intervening sites.

The chi-square bound also has an exact two-replica consequence useful for the companion retained-response calculation. For independent actual replicas sigma,tau on this core, let q_z=sigma_mz tau_mz. The Walsh coefficients of q are m_S^2, so its density relative to unbiased independent overlap bits satisfies

\[
 \left\|\frac{d\mathcal L(q)}{d\pi_L}-1\right\|_\infty
 \le\sum_{S\ne\varnothing}m_S^2
 =\chi^2(\nu_{m,L}\Vert\pi_L)
 \le C\frac{(L+1)^4}{m^2}.
\tag{WP22}
\]

This positive full-density estimate, stronger than total variation for the overlap, is available before any observation channel. Its subsequent all-strength posterior use belongs to the companion retained-response work.

## 6. The sharp linear point-reconstruction cost

The lower bound uses the original finite-energy property in the opposite conditioning direction from the hidden-mass theorem. Let Q_m=(m Z)^3 and condition on all spins in H_m=Z^3 minus Q_m. Since no two retained points are nearest neighbors for m at least 2, their conditional law is a product, with

\[
 E[\sigma_z\mid\sigma_{H_m}]
 =\tanh\!\left(\beta_c\sum_{y\sim z}\sigma_y\right),\qquad
 \operatorname{Var}(\sigma_z\mid\sigma_{H_m})
 \ge v_*:=\operatorname{sech}^2(6\beta_c)>0.
\tag{WP23}
\]

For a finite collection of retained spins this follows directly from the original DLR specification; conditioning on the remaining retained spins changes none of the displayed one-site kernels. Conditional expectation then proves the product statement given H_m. No estimate on hidden correlations is needed.

For a finitely supported real coefficient array r, the law of total variance consequently gives

\[
 E\left(\sum_xr_x\sigma_x\right)^2
 \ge E\operatorname{Var}\left(\sum_xr_x\sigma_x
                                      \middle|\sigma_{H_m}\right)
 \ge v_*\sum_{z\in Q_m}r_z^2.
\tag{WP24}
\]

The first moment vanishes in the original zero-field state. The same lower bound follows for summable arrays by truncation, but compact sources suffice below.

### 6.1 Exactly mass-preserving cell source

Use the half-open cells C_z=z+{0,...,m−1}^3 and the positive map

\[
 (\mathcal A_m w)_z=\sum_{x\in C_z}w_x
 \quad(z\in Q_m),\qquad
 Z^{\rm cell}_{R,m}=\sum_z(\mathcal A_m w)_z\sigma_z,
 \quad w_x=b_Rf(x/R).
\tag{WP25}
\]

This is precisely the already studied map SP17. For the residual D_cell=X_R−Z_cell, its coefficient at z is minus sum_{x in C_z minus z} w_x. Choose a fixed ball on which f is at least a positive number. When R/m tends to infinity, at least c_f(R/m)^3 complete cells lie in that ball at physical scale. In each such cell the coefficient's absolute value is at least c_f b_R(m^3−1). Since m at least 2, m^3−1 at least (7/8)m^3. Equation (WP24) proves

\[
 E D_{\rm cell}^2\ge c_f b_R^2m^3R^3.
\tag{WP26}
\]

The inherited actual-lattice flow theorem SP19 gives the upper exponential estimate

\[
 E e^{tD_{\rm cell}}
 \le\exp\!\left(C_f b_R^2m^3R^3t^2/2\right),
 \qquad t\in\mathbb R.
\tag{WP27}
\]

This adoption uses only that theorem's original homogeneous edge-flow domination. It is not applied to the conditional point marginal or to the hidden graph.

### 6.2 The literal raw point field has the same cost

The source in (WP3) uses m^3 w_z at each retained point. Its residual coefficient at z is exactly −(m^3−1)w_z. The same positive ball and (WP24) give the lower bound (WP26) for D_pt=X_R−Z_pt as well.

Here is a payment of the upper bound, rather than silently replacing cell averages by point values. Let z(x) be the corner of the cell containing x and define e_x=w_x−w_{z(x)}. If m at most R, smoothness and compact support give

\[
 |e_x|\le C_f b_R(m/R)\mathbf1_{\{|x|\le C_fR\}},\qquad
 \sum_xe_x^2\le C_f b_R^2m^2R.
\tag{WP28}
\]

Writing W_r=sum_x r_x sigma_x, the exact identity is

\[
 D_{\rm pt}=D_{\rm cell}+W_e-W_{e-\mathcal A_m e}.
\tag{WP29}
\]

SP19 applied to the signed array e gives a sub-Gaussian proxy C_f b_R^2m^5R for the last term. For the middle term, the ordinary Wick estimate, with absolute coefficients, gives a sub-Gaussian proxy Var(W_|e|). The infrared sum over a box of radius C_f R is at most C_f R^5, so (WP28) bounds that proxy by C_f b_R^2m^2R^3. Both proxies are at most C_f b_R^2m^3R^3 when 2 at most m at most R. Holder applied to the three exponential factors in (WP29) therefore gives (WP27), with a different constant, for D_pt too. Independence of those three terms is not asserted.

Put s_R=b_Rm^(3/2)R^(3/2). For either residual, the lower variance and upper exponential estimate imply

\[
 c_f s_R^2\le ED^2\le C_f s_R^2,
 \qquad ED^4\le C_f s_R^4.
\]

Paley–Zygmund applied to D^2 then gives constants a_f,p_f>0 such that

\[
 \boxed{\Pr(|D|\ge a_fs_R)\ge p_f.}
\tag{WP30}
\]

The upper Gaussian tail and (WP30) prove (WP4) for every fixed p>0. They also prove the probability equivalence (WP5), including sequences for which s_R has no limit: any subsequence bounded below away from zero violates convergence of the residual to zero in probability. This is an actual noise lower bound, not just optimality of a deterministic flow construction.

## 7. The product-core Gaussian is the reconstruction noise

Let R=mL, where m tends to infinity, L tends to infinity, and L^2/m tends to zero. Keep f from (WP3) and set

\[
 s_R=b_Rm^{3/2}R^{3/2},\qquad
 v_f=\int_{\mathbb R^3}f(u)^2\,du>0.
\tag{WP31}
\]

All retained sites that enter the compact source are in a coarse box of radius C_f L. The product theorem and the triangular-array argument of Section 5 give

\[
 \frac{Z^{\rm pt}_{R,m}}{s_R}
 =L^{-3/2}\sum_{z\in\mathbb Z^3}f(z/L)\sigma_{mz}
 \ \Longrightarrow\ N(0,v_f),
\tag{WP32}
\]

with all fixed moments. The independent variance is the Riemann sum L^−3 sum_z f(z/L)^2, and the maximal coefficient tends to zero. The growing-window chi-square error tends to zero in (WP15), paying the same moments in the actual law.

In contrast, the original infrared bound gives

\[
 \frac{EX_R^2}{s_R^2}
 \le C_f\frac{b_R^2R^5}{b_R^2m^3R^3}
 =C_f\frac{L^2}{m}\longrightarrow0.
\tag{WP33}
\]

The ordinary Wick bound also gives X_R/s_R tending to zero in every fixed L^p. Combining this with (WP32), using Holder for mixed products, proves the full joint conclusion

\[
 \boxed{
 \left(\frac{X_R}{s_R},
       \frac{Z^{\rm pt}_{R,m}}{s_R},
       \frac{X_R-Z^{\rm pt}_{R,m}}{s_R}\right)
 \ \Longrightarrow\ (0,N,-N),\qquad N\sim N(0,v_f),
 }
\tag{WP34}
\]

again with every fixed mixed moment. The same conclusion holds jointly for any fixed finite list of smooth compact profiles, with Gaussian covariance integral f_i f_j.

At the unchanged pure-power amplitude,

\[
 s_R^2
 =c_\Phi^2m^{2\Delta}L^{2\Delta-3}
 =c_\Phi^2m^{3\Delta-3/2}
       (L/\sqrt m)^{-(3-2\Delta)}
 \longrightarrow\infty
 \qquad(\tfrac12<\Delta<1).
\tag{WP35}
\]

Consequently the raw point source in this product regime is not tight at the target amplitude. Equation (WP34) identifies its leading Gaussian part and the reconstruction residual, rather than drawing that conclusion from a variance upper estimate. The displayed near-independent regime corresponds to m much larger than R^(2/3), whereas the sharp reconstruction requirement (WP5) asks m much smaller than R^(1−2Delta/3); the latter exponent is strictly below 2/3 throughout the target interval.

No optimality of L=o(sqrt(m)) as a product-law window is claimed. The actual critical two-point function could permit a larger window than the infrared input alone pays. What is sharp here is the linear sampling residual for the specified sources. Any improved product theorem would still have to respect the actual reconstruction cost (WP4).

## 8. Consequence for the current research frontier

The new constraint separates two genuine limits of the same original point record. At a growing but sufficiently small coarse core, its entire law becomes product, and all smooth normalized sampled sums are Gaussian. To reconstruct the original critical field at the target amplitude, a much larger collective region is required. The small-core Gaussian is explicitly accounted for by local sampling noise and cannot select the surviving critical field law.

This is compatible with the companion result that the effective point specification must retain a nonzero amount of influence outside a growing core, despite vanishing influence inside each fixed core. It also supplies the overlap-density input (WP22) for the companion analysis of the actual finite-strength observation experiment. Neither conclusion is an assertion that the infinite retained marginal has small total interaction or a convergent strong core under iteration.

No original-field tightness, nonzero macroscopic Binder floor, anomalous exponent, fixed pure-power amplitude, rotational Ward identity, or conformal covariance is proved. The field approximation SF remains useful, but its surviving collective law is not replaced by the product-core limit obtained here.

## 9. Source and derivation record

* Aizenman–Duminil-Copin, [author PDF](https://www.ihes.fr/~duminil/publi/20194dising.pdf), Lemma 2.3/(2.6) and the first inequality of (5.43): standard switching and the ordinary Wick upper bound. The relevant passages were read. Equations (WP7)–(WP9) recall their elementary induction; no higher Ursell monotonicity theorem is imported.
* Duminil-Copin, [2017 lectures](https://www.ihes.fr/~duminil/publi/2017PIMS.pdf), Theorem 4.8/(4.17): the original critical three-dimensional two-point upper bound. The stated theorem was read. No numerical estimate of an anomalous exponent is used.
* [normalization-09.md](normalization-09.md), SP10, SP16–SP20 and SP38: inherited original edge-flow domination and the signed cell-source sub-Gaussian upper estimate with its already proved sufficient pure-power window. The new actual finite-energy lower bound makes that reconstruction window necessary for these sources; (WP28)–(WP29) pay the literal point-value version.
* [symmetry-11.md](symmetry-11.md), SF13–SF30: the distinct local nonlinear sparse-field construction and its conditional concentration. Those results are not used to prove the product theorem or the sampling lower bound, and are not re-claimed here.
* The parent route suggested the determinant expression after the actual growing-core product question was identified. The explicit cycle weights in Section 3, geometry sum, finite-energy matching lower bound, and Gaussian sampling-noise limit are fully derived above. The interface route separately develops worst-case influence and hidden susceptibility; the retained-response route develops the observation-channel use of (WP22).

All new arguments are analytic. There was no numerical experiment, repeated certification of an unchanged result, or independent review round in this note.
