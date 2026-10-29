# A local thermal comparison and its magnetic source cost

Date: 2026-10-28 (America/Los_Angeles). Research baseline: `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. This is an exploration note for direction 4. All observables below concern the nearest-neighbor Ising model. The comparison is proved; the uniform estimates needed to turn it into pressure noncollapse are not proved. No novelty claim or independent audit is made.

## 1. Outcome

A subcritical interior can reduce transmission of an outer plus boundary. Restoring the critical couplings costs magnetic response. The useful exact statement keeps that cost instead of silently assuming that a high-dimensional renormalization closes in dimension three.

Write

\[
m_r(h)=\langle\sigma_0\rangle^+_{B_r,\beta_c,h},
\qquad M(h)=\langle\sigma_0\rangle_{\mathbb Z^3,\beta_c,h},
\qquad \chi_r=\sum_{x\in B_r}\mu(\sigma_0\sigma_x).
\tag{TC1}
\]

The source `h` is dimensionless, appearing directly as `h sum sigma` in the exponent. For a finite set `S` containing the origin define

\[
\varphi_\beta(S)=\beta
 \sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
 \langle\sigma_0\sigma_x\rangle^{\mathrm f}_{S,\beta,0}.
\tag{TC2}
\]

Let `R>=2`, `0<delta<beta_c`, and suppose there is a specified set `0 in S subset B_(R-1)` with

\[
\varphi_{\beta_c-\delta}(S)\le q<1.
\tag{TC3}
\]

Then for every `0<=h<=h'`,

\[
\boxed{
m_{2R}(h)
\le q\,m_R(h')+M(h')
 +\chi_R\,[6\delta\,m_R(h')-(h'-h)]_+.
}
\tag{TC4}
\]

The coefficient `6` is the maximum lattice degree, not an unspecified scale-dependent constant. In particular, the often-used contraction

\[
m_{2R}(h)\le q m_R(h')+M(h')
\tag{TC5}
\]

is valid if `h'-h>=6 delta m_R(h')`. It is not valid just because the lower-temperature cutset (TC3) exists.

Equation (TC4) is one finite-scale estimate in the original model. Its cutset, two source strengths and thermal decrement can be chosen explicitly at a given radius. It permits a precise test of the method even when the compensation is insufficient.

## 2. Proof of the finite-step estimate

Use the plus measure in `B_(2R)`. Keep the couplings of all edges outside `E(B_R)` equal to `beta_c`, including the actual exterior-boundary couplings. For `t in [0,delta]`, set

\[
J_e(t)=\begin{cases}
\beta_c-\delta+t,&e\in E(B_R),\\
\beta_c,&e\notin E(B_R),
\end{cases}
\qquad
H(t)=h'-t\frac{h'-h}{\delta}.
\tag{TC6}
\]

All sources remain nonnegative. Denote this finite measure by `rho_t`, set `a=(h'-h)/delta`, and abbreviate

\[
C_t(0,x)=\operatorname{Cov}_{\rho_t}(\sigma_0,\sigma_x),
\qquad m_x(t)=\rho_t(\sigma_x).
\]

Differentiation of the finite partition function gives

\[
\frac{d}{dt}\rho_t(\sigma_0)
=\sum_{xy\in E(B_R)}
 \operatorname{Cov}_{\rho_t}(\sigma_0,\sigma_x\sigma_y)
 -a\sum_{x\in B_{2R}}C_t(0,x).
\tag{TC7}
\]

GHS, written as a third-cumulant inequality, gives

\[
\operatorname{Cov}_{\rho_t}(\sigma_0,\sigma_x\sigma_y)
\le m_x(t)C_t(0,y)+m_y(t)C_t(0,x).
\]

For `x in B_R`, the translate `x+B_R` is contained in `B_(2R)`. Monotonicity in domain, couplings and nonnegative source therefore gives `m_x(t)<=m_R(h')`. Every vertex has at most six incident edges, and all the two-point covariances are nonnegative. Hence

\[
\frac{d}{dt}\rho_t(\sigma_0)
\le [6m_R(h')-a]_+\sum_{x\in B_R}C_t(0,x).
\]

GHS removes the nonnegative sources from a covariance; ferromagnetic comparison then increases the finite free covariance to the infinite-volume critical free correlation. Consequently `sum_(B_R) C_t(0,x)<=chi_R`. Integrating (TC7) proves

\[
m_{2R}(h)-\rho_0(\sigma_0)
\le \chi_R[6\delta m_R(h')-(h'-h)]_+.
\tag{TC8}
\]

It remains to estimate `rho_0`. Use the boundary Simon--Lieb comparison, in the precise form of van Engelenburg--Garban--Panis--Severo [P1, Lemma 2.10]: a constant coupling `beta` in `B_R` and a set `S subset B_(R-1)` give

\[
\rho_0(\sigma_0)
-\langle\sigma_0\rangle^{\mathrm f}_{B_{2R},J(0),h'}
\le\varphi_{\beta_c-\delta}(S)
 \max_{x\in\partial^{\mathrm{ext}}S}\rho_0(\sigma_x).
\]

Its hypotheses hold here even though the couplings outside `B_R` have not been cooled. Since the external vertex boundary of `S` lies in `B_R`, the maximum is at most `m_R(h')`. The finite free magnetization is at most `M(h')` by ferromagnetic comparison and free exhaustion. Combining this with (TC8) proves (TC4).

The argument does not replace the ordinary plus box by a box with an additional inner plus shell. The only deformation is the specified change of actual interior couplings along a finite interpolation.

## 3. The response quotient that the coarse GHS bound discards

The exact increment can be retained more economically. Define

\[
\begin{split}
E_R&=\sum_{xy\in E(B_R)}\sigma_x\sigma_y,\\
A_R(t)&=\operatorname{Cov}_{\rho_t}(\sigma_0,E_R),\\
B_R^{\rm resp}(t)&=\operatorname{Cov}_{\rho_t}(\sigma_0,S_{B_{2R}}),\\
\alpha_R(t)&=\frac{A_R(t)}{B_R^{\rm resp}(t)}.
\end{split}
\tag{TC9}
\]

The denominator is strictly positive in finite volume: it contains `Var_(rho_t)(sigma_0)>0` and all remaining covariances are nonnegative. GKS gives `A_R(t)>=0`. Equations (TC7)--(TC8) can instead use the exact nonnegative error

\[
\boxed{
\mathcal E_R(\delta;h,h')
=\int_0^\delta
 B_R^{\rm resp}(t)\,[\alpha_R(t)-a]_+\,dt.
}
\tag{TC10}
\]

Thus the stronger finite-step bound is

\[
m_{2R}(h)\le q m_R(h')+M(h')+\mathcal E_R(\delta;h,h').
\tag{TC11}
\]

The actual signed increment is the same integral without positive part. Therefore even (TC10) can discard favorable cancellation in `t`, but it does not discard the local three-spin cumulant. The estimate in Section 2 proves

\[
0\le\alpha_R(t)
\le6m_R(h')\,
\frac{\sum_{x\in B_R}C_t(0,x)}{B_R^{\rm resp}(t)}
\le6m_R(h').
\tag{TC12}
\]

To identify the lost information exactly, put

\[
\begin{split}
L_R(t)&=\sum_{xy\in E(B_R)}
 \big[m_x(t)C_t(0,y)+m_y(t)C_t(0,x)\big],\\
D_R(t)&=-\sum_{xy\in E(B_R)}
 \kappa_{\rho_t}(\sigma_0,\sigma_x,\sigma_y)\ge0.
\end{split}
\]

Then

\[
\boxed{
A_R(t)=L_R(t)-D_R(t),\qquad
\alpha_R(t)=\frac{L_R(t)-D_R(t)}{B_R^{\rm resp}(t)}.
}
\tag{TC13}
\]

The positivity of `D_R` is paid by GHS. A useful lower estimate for its size is not. In particular, the sufficient condition `alpha_R(t)<=a` is the concrete inequality `D_R(t)>=L_R(t)-a B_R^resp(t)`. This is a response estimate involving the original local energy observable and a uniform magnetic perturbation. It is not a claim that the posterior after conditioning on a block magnetization obeys GHS.

## 4. A quantitative iteration with an explicit error budget

Let `R_j=2^j R_0`, let `h_j` decrease, and set `b_j=m_(R_j)(h_j)`. At step `j>=1`, choose a thermal decrement and set satisfying (TC3) at radius `R_(j-1)`, with contraction `q_j`. Equation (TC11) gives

\[
b_j\le q_jb_{j-1}+M(h_{j-1})+\mathcal E_j,
\tag{TC14}
\]

where `E_j` is defined by (TC10) for precisely that step. Iteration yields

\[
b_j\le\left(\prod_{k=1}^jq_k\right)b_0
 +\sum_{i=1}^j
 \left(\prod_{k=i+1}^jq_k\right)
 [M(h_{i-1})+\mathcal E_i].
\tag{TC15}
\]

There is no independence assumption between annuli in this deterministic inequality. Each step is a comparison of finite Gibbs expectations, and the entire conditional exterior geometry has been handled by the boundary comparison in Section 2.

For any positive proposed amplitude `g_j`, the condition

\[
\frac{(\prod_{k=1}^jq_k)b_0}{g_j}
 +\sum_{i=1}^j
 \frac{\prod_{k=i+1}^jq_k}{g_j}
 [M(h_{i-1})+\mathcal E_i]\le C
\tag{TC16}
\]

implies `m_(R_j)(0)<=C g_j`. This is only a conditional use of the proved iteration. In particular, taking `g_j=sqrt(V_(R_j))/|B_(R_j)|` would address the target scale, but neither the bulk term nor the response error in (TC16) has been paid at that amplitude.

## 5. Pressure records do not automatically pay the thermal cost

At a continuous pressure record `h` with the prefactor-one inequality `P(sh)<=s^p P(h)` for every `s` in a right neighborhood of one, differentiating at `s=1+` gives

\[
M(h)\le p\frac{P(h)}h.
\tag{TC17}
\]

The prefactor-one and right-neighborhood qualifications matter. In particular, (TC17) does not follow by differentiating a discrete-record estimate with a prefactor `A>1`, including `2^p` on the magnetic grid or `8` on the spatial grid in this unit's pressure records. For such a record, if `P(sh)<=A s^p P(h)` is available at one fixed `s>1`, convexity instead gives

\[
M(h)\le\frac{P(sh)-P(h)}{(s-1)h}
\le\frac{A s^p-1}{s-1}\frac{P(h)}h.
\tag{TC17a}
\]

For example `s=2` gives the explicit constant `A 2^p-1`, provided `2h` belongs to the record's valid range. Either form controls the bulk term at that specific field. Neither controls the plus-box term in the coarse budget `6 delta m_R(h)`, nor shows that `P(h)/h` is comparable to the original block standard deviation per site. The latter would already require a noncollapse estimate.

Even if an induction supplied `m_R(h)<=K P(h)/h`, a source increment comparable with `h` could absorb the coarse thermal term only when

\[
\Theta_R(h):=\delta\frac{P(h)}{h^2}
\tag{TC18}
\]

has a suitable bound. At pressure length `R^3P(h)` of order one, this is the same scale as `delta/(R^3 h^2)`. A lower-temperature sharp-length theorem does not by itself establish such a bound. Bounds at a few arbitrary good radii also do not prove it on the pressure record radii.

As a scaling diagnostic only, suppose there were powers `m_R(h_R)` of order `R^-Delta`, `h_R` of order `R^{-(3-Delta)}`, and a screening decrement of order `R^-y_t`. The ratio of the coarse GHS cost to the available magnetic source would then have order

\[
\frac{\delta_R m_R(h_R)}{h_R}
\asymp R^{\,3-2\Delta-y_t}.
\tag{TC19}
\]

This computation assumes those powers and proves none of them. If `3-2Delta>y_t`, a fixed multiplicative increase of the magnetic source cannot absorb that growing cost. The actual quotient (TC9) would need an additional reduction relative to the coarse estimate. This explains precisely why the high-dimensional strategy is not transferred by changing the dimension in its final formula.

No numerical exponent is used in any theorem in this note. The intrinsic unpaid quantity is (TC10), or an appropriately weighted version of it in (TC15), together with the bulk magnetic term.

## 6. What remains for the FK mass criterion

For the ordinary plus box `B_(2R)`, domain comparison gives

\[
\langle S_{B_R}\rangle^+_{B_{2R},0}\le |B_R|m_R(0).
\]

Consequently, an actual estimate `m_R(0)<=C sqrt(V_R)/|B_R|` would imply bounded `u_R` and therefore PS through SB14--SB16 of the adopted scalar-boundary note. Equations (TC14)--(TC16) exhibit one route to that estimate and preserve its full cost.

This note proves neither the required mean bound nor PS. Its usable new finite-scale object is the exact energy-to-magnetic response quotient (TC9), and its useful warning is that the coarse GHS source budget may grow on the very scales that the pressure argument needs. The next worthwhile input for this route is a bound on the weighted energy response in (TC10), exploiting the actual cumulant deficit (TC13), or a construction of a screening deformation with a smaller response cost. Merely obtaining a subcritical cutset at a prescribed radius is insufficient.

## Source ledger

- P1: D. van Engelenburg, C. Garban, R. Panis and F. Severo, *One-arm exponents of the high-dimensional Ising model*, [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2). Lemma 2.10 is the boundary comparison imported in Section 2; Section 3.2.2 motivated the cooling interpolation. Its high-dimensional sharp-length and magnetization estimates are not imported into dimension three.
- P2: R. B. Griffiths, C. A. Hurst and S. Sherman, *Concavity of magnetization of an Ising ferromagnet in a positive external field*, J. Math. Phys. 11, 790--795 (1970), [DOI:10.1063/1.1665211](https://doi.org/10.1063/1.1665211). Used only for the nonnegative-field third-cumulant sign and covariance monotonicity. These are also the standard model inputs of the adopted note below.
- R1: [scalar-boundary-entropy.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md), SB1--SB16: the denominator is the infinite-volume critical free-state variance, and the ordinary outer-boundary FK mass criterion is equivalent to bounded standardized plus mean.
- R2: [pressure-record-selection.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-record-selection.md), RS6--RS9: record pressure inequality used in (TC17).

Only this unit's note was written. Other units, root instructions and frozen navigation were read-only.
