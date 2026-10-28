# A mass gap behind every fixed periodic point record

Date: 2026-10-28 (America/Los_Angeles). Twelfth exploration batch, starting from main c57b8aa9f61e0632805d176b9c71d14f48c480ec. The unit ENTRY was reread in full. This is an author derivation using the precisely identified published local-current comparison and sharpness inputs below; it is not an independent mathematical review or a priority claim.

## 1. Outcome and the change in the retained description

Let beta_c be the critical inverse temperature of the nearest-neighbor Ising model on the original cubic lattice. For an integer m at least 2, retain exactly

\[
Q_m=(m\mathbb Z)^3,
\qquad H_m=\mathbb Z^3\setminus Q_m,
\tag{PM1}
\]

where H_m has its induced nearest-neighbor graph. The graph H_m is connected; in particular its Ising conditional law is not a product of finite cells. Nevertheless, for every fixed m,

\[
\boxed{\beta_c(H_m)>\beta_c.}
\tag{PM2}
\]

Consequently there are finite constants A_m and xi_m such that its zero-field correlation at the original beta_c satisfies

\[
0\le G_m(x,y)\le A_m e^{-|x-y|_1/\xi_m},
\qquad x,y\in H_m.
\tag{PM3}
\]

The constants are allowed to deteriorate with m. No power bound for xi_m or the susceptibility is obtained. This qualification matters: (PM3) does not automatically give a useful estimate at the polynomial spacings of normalization-09.

The new use of (PM2) is different from an improved source-transport error. Conditioning the original critical law on *any* point record produces the pair Ising model on H_m with its actual, generally mixed-sign boundary field. Published arbitrary-field covariance comparison then gives uniform conditional exponential decay for every record, and a unique uniformly quasilocal backward kernel. A diagonal choice of m tending to infinity sufficiently slowly makes the retained density vanish while its reconstruction range vanishes in physical units. The companion [interface-boundary-04.md](interface-boundary-04.md) gives the resulting actual retained specification and a finite-range nonlinear predictor that still carries the whole-strength pressure budget.

The actual marginal on Q_m remains a critical interacting law. The mass in (PM2) belongs to the *hidden* graph after conditioning, not to that retained marginal. In particular no Binder floor or uniqueness of a continuum tangent follows merely from (PM2).

## 2. Published input and the periodic extension being used

Three distinct public inputs are used.

1. Aizenman--Grimmett, [Strict monotonicity for critical points in percolation and ferromagnetic models](https://www.statslab.cam.ac.uk/~grg1000/papers/jsp63-817.pdf), Journal of Statistical Physics 63 (1991), 817--835, DOI 10.1007/BF01029985. The input is the local two-current rerouting assertion in Section 4, leading from (4.4) to (4.7), on printed pages 833--834. Theorem 2 is stated for translation-invariant couplings. It is **not** directly applied to a periodically diluted lattice here. Section 3 below extracts the uniform local estimate from its proof and performs the finite-period summation and temperature interpolation explicitly.
2. Duminil-Copin, [Lectures on the Ising and Potts models on the hypercubic lattice](https://www.ihes.fr/~duminil/publi/2017PIMS.pdf), Theorem 2.12 and the sentence immediately following it, printed page 32. This is the random-cluster sharpness theorem, explicitly stated to extend to every infinite locally finite quasi-transitive graph. For q=2, Edwards--Sokal gives exponential Ising correlations below the critical inverse temperature. It is used on the *unweighted* graph H_m after the strict gap has been proved. The arbitrary inhomogeneous version of a transitive-graph theorem is not presumed.
3. Ding--Song--Sun, [A new correlation inequality for Ising models with external fields](https://arxiv.org/pdf/2107.09243v3), Corollary 1.3, equation (1.4), in the finite-graph arbitrary-real-field form already used in retained-response-10 and interface-boundary-03. For a fixed ferromagnetic pair graph, each field-dependent truncated covariance is at most its zero-field free covariance. This is an entrywise statement. The signed-source bounds below follow by absolute values and the Schur bound; they do not require a signed Loewner strengthening.

The relevant Aizenman--Grimmett statement and its full local proof discussion, and the sharpness theorem with its quasi-transitive scope, were read for this derivation. The finite-source pressure transfer in Section 7 adopts the existing probability theorem T28 of normalization-05 and the fourth-scale Lee--Yang denominator WS28--WS31 of retained-response-10. The eventual explicit small ratio in Section 8 additionally adopts the already attributed broad-source variance and Binder bounds from normalization-09; these are not new public inputs asserted by this note.

## 3. Comparing a periodic family of thermal derivatives

Use dimensionless edge couplings k_e, so the Gibbs weight contains exp(sum_e k_e sigma_e). First keep every nearest-neighbor edge, and suppose

\[
0<a\le k_e\le b<\infty.
\tag{PM4}
\]

For a finite plus-boundary box Lambda and an interior observation o, write

\[
F_\Lambda(k)=\langle\sigma_o\rangle_{\Lambda,k}^{+},
\qquad
I_e(k)=\partial_{k_e}F_\Lambda
=\operatorname{Cov}_{\Lambda,k}^{+}(\sigma_o,\sigma_x\sigma_y),
\quad e=\{x,y\}.
\tag{PM5}
\]

An exterior endpoint has its fixed value +1. Edges with both endpoints fixed contribute zero and are omitted.

### 3.1 The local comparison and why equal couplings are unnecessary

The two-current expression in AG (4.4) writes I_e as a positive sum with two distinguished long components: one meets o and the other meets the plus boundary, and they do not join. Changing the two endpoints of the local energy insertion by a bounded distance changes only the required local routing of those components. The local assertion immediately preceding AG (4.6), together with its endpoint/boundary version used after (4.7), supplies a modification in a box of bounded radius. The modification deletes current occupations and inserts only occupations 1 or 2 on nearest-neighbor bonds. It preserves the exterior currents, the source constraints, and separation of the two components.

Here is the uniformity in an inhomogeneous environment, which is the feature needed below. For a fixed modification box with at most N edges, summing an erased occupation has cost at most exp(b); insertion of 1 or 2 has inverse weight at most max(a^{-1},2a^{-2}). For two currents and all choices of the finitely many retained local occupation patterns, the total preimage weight is therefore bounded by a finite factor depending only on a,b,N. This statement is about the *sum* of preimage weights; it does not bound the number of possible integer occupations by a finite constant. The partition-function denominator is the same on both sides and cancels.

The geometric routing assertion is independent of the numerical couplings. Thus its proof before the final translation-invariant sum gives, for energy bonds e and f at mutual distance at most r,

\[
I_e(k)\le C(a,b,r) I_f(k).
\tag{PM6}
\]

The constant is uniform in Lambda, o, and every array satisfying (PM4). One may obtain the two-endpoint version by two applications of the anchored comparison (4.7), using an intermediate local pair; a source pair in that comparison need not itself be an edge with positive coupling. Coincident endpoints are avoided by choosing the intermediate endpoint distinct from the other endpoint. The cases near o or the plus boundary use the endpoint version of the same local routing, not an assumption that the insertion stays macroscopically far from them. Boxes are taken larger than the fixed routing radius, which suffices for the limit below.

Only this bounded-distance comparison is taken from the AG local argument. A general strict-monotonicity assertion for arbitrary diluted graphs is not being imported.

### 3.2 A periodic set controls every thermal derivative

Select just one bond incident to each future hole:

\[
\mathcal B_m=\{\{z,z+e_1\}:z\in Q_m\}.
\tag{PM7}
\]

Every nearest-neighbor bond is within C m of one of these bonds. In a finite box, round toward its interior near the boundary so that the selected bond has at least one unfixed endpoint. The number of ordinary bonds assigned to any selected bond is at most C m^3, uniformly in the box size. Applying (PM6) and summing gives a finite constant kappa_m, enlarged to be at least 1, such that

\[
\sum_{e\notin\mathcal B_m}I_e(k)
\le\kappa_m\sum_{e\in\mathcal B_m}I_e(k),
\tag{PM8}
\]

whenever all couplings are in a fixed compact positive band. All constants in kappa_m can be chosen uniformly over that band. The sum is over the finite-volume active edges. The rounding changes neither the edge family in the Hamiltonian nor its periodic definition; it only specifies an assignment for the estimate.

Let k_e=u off the selected family and k_e=v on it. Equation (PM8) is exactly

\[
\partial_u F_\Lambda(u,v)
\le\kappa_m\partial_v F_\Lambda(u,v).
\tag{PM9}
\]

There is no missing factor from the density m^{-3}: the assignment multiplicity is already included in kappa_m.

## 4. A strict gap before any bond is deleted

Choose the compact band [beta_c/4,2 beta_c] in (PM8), and its corresponding kappa_m. Put

\[
\varepsilon_m=\frac{\beta_c}{8(\kappa_m+1)},
\qquad \beta_0=\beta_c-\varepsilon_m,
\qquad \beta_+=\beta_c+\varepsilon_m.
\tag{PM10}
\]

Follow the coupling path

\[
u(t)=\beta_0+t,
\qquad v(t)=\beta_0-\kappa_m t,
\qquad 0\le t\le2\varepsilon_m.
\tag{PM11}
\]

All couplings remain in the chosen band. Along this path (PM9) gives

\[
\frac{d}{dt}F_\Lambda(u(t),v(t))\le0.
\tag{PM12}
\]

At its endpoint the ordinary coupling is beta_+, while the selected coupling is

\[
v_* =\beta_c-(2\kappa_m+1)\varepsilon_m
>\frac34\beta_c
>\frac12\beta_+.
\tag{PM13}
\]

Decrease the selected couplings further to beta_+/2. Griffiths monotonicity and (PM12) imply that the finite-volume plus magnetization of this periodically weakened model is no larger than the homogeneous one at beta_0. The latter tends to zero as Lambda increases, since beta_0 is strictly below the original critical point. Hence the weakened model has zero spontaneous magnetization at beta_+.

Now delete *all* edges incident to Q_m. The selected bonds (PM7) are among the deleted bonds; every other surviving bond retains coupling beta_+. This is an additional decrease of ferromagnetic couplings. Spins on Q_m become isolated, and the remaining model is precisely the Ising model on H_m. For every observation o in H_m,

\[
\langle\sigma_o\rangle^{+}_{H_m,\beta_+}=0,
\qquad
\beta_c(H_m)\ge\beta_+>\beta_c.
\tag{PM14}
\]

This is the asserted strict inequality. No comparison at zero selected coupling was used in the local rerouting estimate: the entire derivative path had a positive lower coupling bound, and ordinary Griffiths monotonicity performed the final deletion.

## 5. Exponential hidden correlations and arbitrary conditional fields

For m at least 2, H_m is connected. A path meeting a removed point can be detoured around that point through a neighboring elementary square; when necessary choose a transverse coordinate so that the detour does not meet another point of Q_m. Equivalently, the union of coordinate lines having at least one nonzero residue modulo m is connected and contains every remaining vertex. Translation by Q_m acts on H_m with finitely many vertex orbits. Thus it is an infinite locally finite quasi-transitive graph.

Apply the q=2 sharpness theorem to this unweighted graph at beta_c, which is strictly below its critical inverse temperature by (PM14). The finite number of vertex orbits gives uniform A_m,xi_m in (PM3). Graph distance is at least ambient lattice distance, so the displayed ambient exponential bound follows. Define

\[
\chi_m=\sup_{x\in H_m}\sum_{y\in H_m}G_m(x,y)<\infty,
\qquad
T_m(r)=\sup_x\sum_{|x-y|_1\ge r}G_m(x,y).
\tag{PM15}
\]

After enlarging constants and halving the exponential rate if necessary,

\[
T_m(r)\le C_m e^{-r/(2\xi_m)}.
\tag{PM16}
\]

Let D be any finite induced subgraph of H_m and let h_x be arbitrary real fields, including fields induced by fixed retained spins or by an exterior boundary condition. DSS, followed by zero-field ferromagnetic domain monotonicity, gives

\[
0\le\operatorname{Cov}_{D,h}(\sigma_x,\sigma_y)
\le\langle\sigma_x\sigma_y\rangle_{D,0}^{\rm f}
\le G_m(x,y).
\tag{PM17}
\]

In particular, for any real finitely supported z,

\[
\operatorname{Var}_{D,h}\Bigl(\sum_xz_x\sigma_x\Bigr)
\le\sum_{x,y}|z_x|G_m(x,y)|z_y|
\le\chi_m\sum_xz_x^2.
\tag{PM18}
\]

Integrating the second derivative of its log moment-generating function, along the field h+t z, proves the centered conditional Gaussian bound

\[
\boxed{
E_{D,h}\exp\!\left[t\sum_xz_x(\sigma_x-E_{D,h}\sigma_x)\right]
\le\exp\!\left(\frac{\chi_m t^2}{2}\sum_xz_x^2\right),
\quad t\in\mathbb R.
}
\tag{PM19}
\]

This covers signed sources because (PM18) used absolute values; it does not incorrectly infer a matrix order from (PM17).

For completeness, (PM17) also pays uniqueness with arbitrary fixed fields. Interpolating any two exterior spin configurations gives, at an interior x, a difference of means at most 2 beta_c times the sum of G_m(x,y) over boundary incidences. This tends to zero exponentially when the boundary recedes. Monotone coupling between the extremal exterior conditions extends the conclusion from single spins to every finite spin vector. Thus the hidden Gibbs law is unique for every point record and every fixed real additional field. Finite-volume conditional laws converge to it, and (PM17)--(PM19) survive this limit. This justifies applying these bounds to the actual regular conditional law of the original infinite critical state.

## 6. The true predictor on the sparse record

Let mu be the original infinite critical free state and let

\[
\mathcal Q_m=\sigma(\sigma_z:z\in Q_m),
\quad X=\sum_xw_x\sigma_x,
\quad M_m=E_\mu[X\mid\mathcal Q_m],
\quad w\in\ell^1\cap\ell^2.
\tag{PM20}
\]

Conditioning on Q_m gives exactly the hidden pair model with fields

\[
h_x(\eta)=\beta_c\sum_{z\in Q_m:z\sim x}\eta_z,
\qquad x\in H_m.
\tag{PM21}
\]

The retained part of X is deterministic under this conditioning. Therefore (PM19) yields, for every eta and real t,

\[
0\le W_{m,t}(\eta)
:=\log E[e^{t(X-M_m)}\mid\mathcal Q_m](\eta)
\le\tfrac12 D_m(w)t^2,
\qquad
D_m(w)=\chi_m\sum_{x\in H_m}w_x^2.
\tag{PM22}
\]

The lower bound is conditional Jensen. Source truncation justifies (PM22) for the stated summable sources. It follows in particular that

\[
E(X-M_m)^2\le D_m(w),\qquad
\|X-M_m\|_p\le C_p\sqrt{D_m(w)}
\quad(1\le p<\infty).
\tag{PM23}
\]

Unlike the SP19 flow estimate, (PM22) holds separately for every retained record. It is not inferred from the unconditional residual bound in normalization-09.

For a broad source w_x=b f((x-c)/R) with a fixed rapidly decaying or admissible Poisson profile,

\[
D_m(w)\le C_f\chi_m b^2R^3.
\tag{PM24}
\]

At the original fixed pure-power amplitude b=c_Phi R^{-(3-Delta)}, this is at most C_f c_Phi^2 chi_m R^{2Delta-3}. No variance-dependent normalization has been imposed in this statement.

## 7. Whole-strength nonlinear retention from the conditional bound

Assume now that w is nonnegative and nonzero. Write

\[
S=E X^2,\quad K=-\kappa_4(X)>0,\quad B=K/S^2,
\quad H_Y(t)=\tfrac12t^2\operatorname{Var}Y-\log Ee^{tY}.
\tag{PM25}
\]

Global spin flip makes X and M_m symmetric. Conditional Jensen and (PM22) give

\[
0\le P_X(t)-P_{M_m}(t)\le\tfrac12D_m(w)t^2,
\qquad
|H_X(t)-H_{M_m}(t)|\le\tfrac12D_m(w)t^2.
\tag{PM26}
\]

The latter bound uses Var(X)-Var(M_m)=E(X-M_m)^2 in [0,D_m], so both compensated terms lie in the same interval. The old theorem T28 applies with A=S and epsilon squared equal to D_m, because X and M_m are sub-Gaussian with proxy S, and (PM22) gives that proxy for the residual. If D_m is at most S, it gives, on the whole real axis,

\[
|H_X(t)-H_{M_m}(t)|
\le\min\{512e D_m S t^4,\ D_m t^2/2\}.
\tag{PM27}
\]

Combining this with the original Lee--Yang denominator from WS28--WS31,

\[
H_X(t)\ge h\!\left(\sqrt{K/12}\,t^2\right),
\qquad h(u)=u-\log(1+u),
\tag{PM28}
\]

and using exactly the two-regime algebra of WS32--WS33 proves

\[
\boxed{
\sup_{t\ne0}\left|\frac{H_{M_m}(t)}{H_X(t)}-1\right|
\le12288e\frac{D_m S}{K}
 +\sqrt{12}\frac{D_m}{\sqrt K}
\le(12288e+\sqrt{24})\frac{D_m S}{K}.
}
\tag{PM29}
\]

The last step uses the original B at most 2. No Lee--Yang property is assigned to the nonlinear predictor. Whenever the right side tends to zero, all complete 2<p<4 pressure-Mellin ratios converge to one simultaneously, by integration of the pointwise relative bound with the positive Mellin weight. This is a new application of the old generic comparison, not a new derivation of T28 or of the original Lee--Yang product.

## 8. A deterministic slow diagonal preserving locality and response

For the Poisson source, adopt exactly the previous all-real-scale bounds

\[
S\ge c_f b^2R^{13/3},
\qquad
\inf_c R^{3/4}\log(2+R) B_{R,c}\longrightarrow\infty.
\tag{PM30}
\]

Equations (PM24) and (PM30) give

\[
\frac{D_m S}{K}
\le C_f\frac{\chi_m R^{-4/3}}{B_{R,c}}.
\tag{PM31}
\]

For each fixed m this tends to zero. To make m increase while retaining all constants, take the nested spacings m_j=2^j, j at least 1. Once the finite constants chi_{m_j}, C_{m_j}, xi_{m_j} are fixed, choose increasing thresholds R_j tending to infinity such that for every R at least R_j,

\[
\chi_{m_j}R^{-7/12}\log(2+R)\le2^{-j},
\quad m_j/R\le2^{-j},
\quad \frac{\xi_{m_j}[\log(2+R)+\log(2+C_{m_j})]}{R}\le2^{-j}.
\tag{PM32}
\]

All three conditions are possible because the constants for a fixed j are finite. Increase each threshold further to meet the finite additional locality constants in the companion action construction. Define m(R)=m_j for R_j at most R less than R_{j+1}. Then m(R) tends to infinity on the full real scale, its point density tends to zero, and (PM29) tends to zero uniformly in the real center. The records are nested because m_j divides m_{j+1}; conditional reconstruction composes by the ordinary tower property, with no accumulated depth error.

For any fixed candidate Delta in (1/2,1), (PM32) also implies D_{m(R)}(w) tends to zero at the original amplitude in (PM24). In particular every fixed residual L^p norm tends to zero. The same choice works uniformly for Delta in any fixed compact subinterval of the candidate range.

The exponential tails in (PM16) permit a radius r(R) with r(R)/R tending to zero and with the deterministic local-predictor error smaller than any prescribed fixed inverse power of R. The companion note constructs that predictor and pays its own compensated whole-strength comparison. Thus the point description can be simultaneously sparse, local in physical units, and faithful to the complete nonlinear source budget.

There is no effective polynomial spacing or polynomial reconstruction length asserted by this diagonal argument. The old polynomial SP/WS retention windows remain valid independently, but adding locality to those particular windows would require quantitative growth bounds for the hidden mass constants.

## 9. Scope of the advance

The previous point-record description kept an exact but potentially nonlocal backward kernel because its deleted graph was connected. Connectedness remains true; the new strict critical-point comparison supplies the missing conditional mass. This yields a real conditional-model estimate rather than a substitution of an independent-cell law.

The source and its normalization have not been changed. The point marginal is the actual marginal of the prescribed critical state, and the conditional fields include every retained spin configuration. The final local action is allowed to have a strong local part and a range growing in lattice units. Its Gibbsianity does not imply a small Dobrushin norm or a spectral gap for the marginal itself.

In fact its zero-field susceptibility is infinite at every fixed spacing. Let G denote the original two-point function and t_c=tanh(beta_c)>0. For x in the half-open m-cell with corner z in Q_m, a nearest-neighbor path and GKS give

\[
G(0,z)\ge G(0,x)G(x,z)
\ge t_c^{3m}G(0,x).
\]

Summing cell by cell therefore gives, in the extended nonnegative sense,

\[
\sum_{x\in\mathbb Z^3}G(0,x)
\le m^3t_c^{-3m}\sum_{z\in Q_m}G(0,z).
\tag{PM33}
\]

The left side is infinite in the prescribed critical free state; the already adopted original bound chi_R at least c R^{4/3}, with provenance in [normalization-06.md](normalization-06.md), Section 1, is more than sufficient. Thus the actual retained law has divergent susceptibility although every hidden conditional law has the finite susceptibility (PM15). This makes the distinction between hidden mass and retained criticality quantitative; a uniqueness criterion implying summable retained correlations cannot be inferred from (PM3).

What remains open is the collective response of that actual critical marginal: a nonzero macroscopic nonlinear amplitude, selection of a fixed exponent and amplitude, uniqueness along every real mesh, the complete moment hierarchy, and full conformal covariance. This note removes the connected-complement locality obstruction to an exact sparse description; it does not remove those separate physical obligations.
