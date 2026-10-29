# Research status — Phase 2, session 7

Updated: 2026-10-28 (America/Los_Angeles), third exploration batch. The complete [ENTRY.md](../ENTRY.md) was reread on resumption. The authoritative [problem](../input/problem.md) and [direction](../input/direction.md) remain unchanged.

**The complete critical three-dimensional Ising conformal-limit proposition remains open; it has not been refuted.** The results below have author derivations and identified published inputs. They are not independently reviewed, formally certified, or claimed to be novel in the literature.

The previous batches are [17bfe834](https://github.com/ACACIA0047/ising-model-cache/commit/17bfe834bde303a3e7160783bdd00bc489076071) and [bd2d5fc0](https://github.com/ACACIA0047/ising-model-cache/commit/bd2d5fc05459b567c170fc01b952ba95698f5e70). This continuation started from the latter. It adds four complete research notes, strengthens the critical and observable comparisons, and identifies a nonconstructive hardening band for the prescribed infinite-volume critical states.

## 1. Exact FK comparison and a two-sided \(O(g^{-1})\) critical shift

The strongest new input is [critical-boundary-comparison.md](../work/critical-boundary-comparison.md), BC1–BC35. On a finite free graph of maximum degree \(D\), let \(0\le J_e\le B\), soften any subset \(W\) with the exact potential \(g(r_x^2-1)^2\), and keep \(r_x=1\) outside \(W\). Set

\[
 J_e^\pm=
 \begin{cases}
 e^{\pm C/g}J_e,& e\cap W\ne\varnothing,\\
 J_e,& e\cap W=\varnothing.
 \end{cases}
 \tag{S7.1}
\]

For sufficiently large \(g\), with constants depending only on \(D,B\), the exact soft FK edge marginal satisfies

\[
 \boxed{
 P_{\mathrm{FK},I,J^-}\preceq
 P_{\mathrm{FK},\mathrm{soft},J,W}\preceq
 P_{\mathrm{FK},I,J^+}.}
 \tag{S7.2}
\]

For any fixed total degree \(p\), including repeated sites,

\[
 \boxed{
 e^{-C_p/g}\left\langle\prod_x\sigma_x^{m_x}\right\rangle_{I,J^-}
 \le
 \left\langle\prod_x\phi_x^{m_x}\right\rangle_{\mathrm{soft},J,W}
 \le
 e^{C_p/g}\left\langle\prod_x\sigma_x^{m_x}\right\rangle_{I,J^+},
 \qquad \sum_xm_x=p.}
 \tag{S7.3}
\]

The threshold and physical-moment factor may depend on \(p\); the coupling factor in S7.1 does not. Odd total degree vanishes by symmetry. Sign monomials satisfy the comparison without the radial factors. The bounds are uniform in volume, the softened subset, and source positions.

The new radial lemma conditions on every FK edge record. Writing
\(2\sinh(Jr_xr_y)=Jr_xr_y\int_{-1}^1e^{Jtr_xr_y}\,dt\)
turns its radial law into a positive mixture of models with bounded signed edge couplings and bounded polynomial prefactors \(r_x^{k_x}\), \(k_x\le D\). A one-site expansion and a connected amplitude-polymer sum prove uniform local moment ratios. In particular, for fixed-order \(m\),

\[
 \log E\prod_xr_x^{m_x}
 =
 \frac1{16g}\sum_x
 \bigl[2m_x(k_x+b_x)+m_x^2-4m_x\bigr]+O(g^{-2}),
 \qquad b_x=\sum_yj_{xy}.
 \tag{S7.4}
\]

The remainder counts only clusters meeting the changed source sites, not all sites in the graph. Integrating the selected-edge partition-function derivative then bounds every conditional FK edge odds by those of S7.1. A shared-uniform heatbath coupling proves S7.2 using attractiveness of the two comparison Ising FK laws; attractiveness of the soft edge marginal is not assumed. Cluster parity and the radial moment ratios give S7.3.

Let \(\beta_I=\beta_c^{\rm Ising}\), with unit nearest-neighbor edge coupling and critical parameters defined by free susceptibility divergence. Passing S7.3 to the infinite-volume free laws gives a susceptibility sandwich and hence

\[
 \boxed{
 \beta_Ie^{-C_*/g}\le\beta_c(g)\le\beta_Ie^{C_*/g},
 \qquad |\beta_c(g)-\beta_I|=O(g^{-1}).}
 \tag{S7.5}
\]

This improves the preceding \(O(\log g/g)\) absolute bound. It does not determine the displacement's sign or its leading coefficient. The earlier explicit Gaussian/Wells comparison and its obstruction to a fixed-\(C/g\), all-order Bernoulli Wells radius remain valid: S7.2 uses bounded-degree FK records, while S7.3 allows order-dependent radial factors. Those hypotheses are different.

## 2. Critical free-box moments at error \(O_k(\chi_0/g)\)

On a finite free graph, write \(G_0\) for the reference Ising correlation matrix at \(\beta_0\) and
\(\chi_0=\max_x\sum_yG_0(x,y)\). For any nonzero \(w\ge0\), use the same reference variance on both sides:

\[
 v=w^TG_0w,\qquad
 X=\frac{\sum_xw_x\sigma_x}{\sqrt v},\qquad
 Y=\frac{\sum_xw_x\phi_x}{\sqrt v}.
 \tag{S7.6}
\]

Combining S7.3 with the previous finite-graph pair-response theorem gives, for every fixed order \(k\),

\[
 \boxed{
 |E Y^k-E X^k|
 \le C_k\left[(|\beta-\beta_0|+g^{-1})\chi_0+g^{-1}\right],}
 \tag{S7.7}
\]

provided \(g\) is sufficiently large for that order and
\(C(|\beta-\beta_0|+g^{-1})\chi_0\le1/2\).
The proof is BC38a–BC41. It brackets \(\beta_0\) by monotone Ising comparison temperatures, bounds their normalized moment generating functions at source one, and uses GKS positivity of every coefficient of the difference series. It does not differentiate an uncontrolled real-source error.

At \(\beta=\beta_c(g)\), \(\beta_0=\beta_I\), S7.5 reduces S7.7 to \(C_k\chi_0/g\). The normalized fourth defect
\(\mathcal B(Z)=3-E Z^4/(E Z^2)^2\)
has the same order of error once the variance discrepancy is small. There is **no total-volume \( |V|/g^2\) condition**: the exact FK comparison handles the complete amplitude action.

The original critical infrared bound gives \(\chi_0\le C(R+1)^2\) for a free cube of radius \(R\). Therefore

\[
 \boxed{R^2/g\longrightarrow0}
 \tag{S7.8}
\]

suffices for agreement of every fixed normalized block moment, Binder statistic, and possible subsequential scalar law at the respective critical temperatures. This removes the previous logarithm. Positive finite source lists and signed profiles can be compared through a common nonnegative envelope with bounded reference variance; no mixed-sign GHS assertion is used.

These comparisons do not establish a limit, a positive fourth-defect lower bound, or approximation of the prescribed infinite-volume state by a free cube at the observation scale.

## 3. Own-sign source and cumulant transfer up to free boundaries

The second new note, [boundary-observable-transfer.md](../work/boundary-observable-transfer.md), removes translation invariance from the previous own-sign comparison. Its scope is arbitrary finite free graphs of bounded degree with present edge couplings in a fixed interval \(0<j\le J_e\le B\). Missing edges and disconnected graphs are allowed; constants may deteriorate as \(j\downarrow0\).

With \(s=\operatorname{sign}\phi\), define
\(X_w=\sum_xw_x\phi_x\), \(S_w=\sum_xw_xs_x\),
\(M_w=E[X_w\mid s]\), and

\[
 Y_w=S_{\widetilde w},\qquad
 \widetilde w_y=
 \left(1-\frac3{16g}\right)w_y
 +\frac1{8g}\sum_xJ_{xy}w_x.
 \tag{S7.9}
\]

For even integers \(q\ge2\),

\[
 \boxed{
 \|M_w-Y_w\|_q\le Cg^{-2}\|S_{|w|}\|_q,\qquad
 \|M_w-S_w\|_q\le Cg^{-1}\|S_{|w|}\|_q.}
 \tag{S7.10}
\]

The new mechanism is a uniform FK edge insertion probability. An elementary radial estimate proves such a lower bound for every conditioned edge record. For an increasing FK parity event, forcing a path costs at most an exponential in its length. This transports sign monomials between nearby source sites and controls the exponentially decaying kernel of conditional-mean oscillations. Translation invariance is unnecessary.

For \(w\ge0\), let \(V_w=\operatorname{Var}(S_w)\). Soft-model GHS, conditional Jensen, and S7.10 give
\(V_w\ge\|w\|_2^2\) and \(\|S_w\|_p\le C_p\sqrt{V_w}\).
The sign marginal is not assumed to satisfy GHS. The previous \(C/g\) raw Binder comparison and the \(C/g^2\) contact-corrected comparison consequently hold up to these free graph boundaries.

There are also mixed estimates. For \(V_i=\operatorname{Var}(S_{|w_i|})\),

\[
 \left|
 \operatorname{Cov}(X_{w_i},X_{w_j})
 -\operatorname{Cov}(Y_{w_i},Y_{w_j})
 -\frac{w_i\cdot w_j}{8g}
 \right|
 \le Cg^{-2}\sqrt{V_iV_j},
 \tag{S7.11}
\]
\[
 \left|
 \kappa_4(X_{w_1},X_{w_2},X_{w_3},X_{w_4})
 -\kappa_4(Y_{w_1},Y_{w_2},Y_{w_3},Y_{w_4})
 \right|
 \le Cg^{-2}\prod_{i=1}^4\sqrt{V_i}.
 \tag{S7.12}
\]

The leading conditional Gaussian variance is retained in S7.11 and cancels from the fourth cumulant. This compares the soft field with its actual own-sign law. It does not by itself compare that law with critical nearest-neighbor Ising, and it does not cover arbitrarily large imposed real boundary fields.

## 4. Spatial response and an infinite-volume hybrid theorem

The third new note, [spatial-response.md](../work/spatial-response.md), replaces a global row-susceptibility condition by a spatial matrix criterion.

For two ferromagnetic pair matrices, let \(D_e=|K_e^1-K_e^0|\), put
\(b_e=\sqrt{D_e}(e_u+e_v)\) for \(e=\{u,v\}\), and let \(B\) have columns \(b_e\).
With \(M=B^TG_0B\) and \(q=\|M\|<1\), the source generating functions satisfy

\[
 \boxed{
 |W_1(h)-W_0(h)|
 \le\frac12(B^TG_0h)^T(I-M)^{-1}(B^TG_0h)
 \le\frac{q}{2(1-q)}\,h^TG_0h,\qquad h\ge0.}
 \tag{S7.13}
\]

GKS and the zero-field Lebowitz inequality give an entrywise covariance differential inequality. An explicit Riccati envelope solves it; GHS then bounds the source-induced magnetizations. No unproved positive-semidefinite ordering of the varying covariance matrices is used.

If \(d_x=\sum_yD_{xy}\), define

\[
 \kappa=\sup_x\sum_yG_0(x,y)d_y,\qquad
 \mathcal E_D(h)=\sum_xd_x(G_0h)_x^2.
\]

Then \(q\le2\kappa\), and for \(\kappa<1/2\),
\[
 |W_1(h)-W_0(h)|\le\frac{\mathcal E_D(h)}{1-2\kappa}.
 \tag{S7.14}
\]
Finite local changes pass to the original infinite critical Ising state as bounded local tilts. Suitable summable decaying changes also fit the spatial criterion.

For a finite set \(S\), define the **hybrid** model by softening precisely \(S\) at coupling \(\beta_I\), with the exact infinite critical Ising state as the hard-spin background outside. The joint law is specified by the local factor
\[
 \exp\left\{\beta_I\sum_{e:e\cap S\ne\varnothing}
 s_xs_y(r_xr_y-1)\right\}
\]
relative to the original critical sign law and the independent radial reference measures on \(S\). This is a well-defined infinite-volume model; it is not the homogeneous soft model at \(\beta_c(g)\).

Let
\[
 \mathcal K(S)=\sup_x\sum_{y\in N[S]}G_I(x,y),
 \quad
 X=\frac{w\cdot\sigma}{\sqrt{w^TG_Iw}},
 \quad
 Y=\frac{w\cdot\phi}{\sqrt{w^TG_Iw}},
 \qquad 0\ne w\ge0,\quad \operatorname{supp}w\subset S.
\]
S7.1 changes only edges meeting \(S\). Applying S7.13 to this comparison and then summing S7.3 proves, for each fixed order \(p\),

\[
 \boxed{
 |E_{\rm hybrid}Y^p-E_I X^p|
 \le C_p\frac{\mathcal K(S)+1}{g},}
 \tag{S7.15}
\]
when \(g\) is large enough for that order and \(C\mathcal K(S)/g\le1/2\).
The same rate controls the normalized fourth defect. This theorem has no ambient-volume cost and no \(|S|/g^2\) remainder condition.

Using \(G_I(x,y)\le C/(1+|x-y|)\):

| Softened set \(S\) | Bound on \(\mathcal K(S)\) | Sufficient hardening window |
| --- | --- | --- |
| Cube of radius \(R\) | \(C(R+1)^2\) | \(R^2/g\to0\) |
| Shell of radius \(L\) and fixed thickness | \(C(L+1)\) | \(L/g\to0\) |
| Straight segment of length \(L\) | \(C\log(L+2)\) | \(\log(L+2)/g\to0\) |

These are comparisons inside the actual infinite critical Ising background, including when \(|S|/g^2\) diverges.

The absolute spatial response has a precise limitation for homogeneous perturbations. Constant \(d_x>0\) gives \(\kappa=\infty\). Moreover \(\mathcal E_D(h)=\infty\) for any nonzero finitely supported \(h\ge0\), because the original critical bubble \(\sum_xG_I(x,0)^2\) diverges by Duminil-Copin–Panis, Theorem 1.8. This uses an actual divergence theorem, not an inference from a non-summable upper bound. It diagnoses failure of this positive absolute-response estimate; it does not prove divergence of the true compensated critical response.

## 5. A nonconstructive hardening band for both full infinite-volume states

The fourth new note, [infinite-volume-diagonal.md](../work/infinite-volume-diagonal.md), draws a stronger consequence from the already established local critical hardening theorem.

Let \(\mu_g\) be the actual infinite-volume free quartic state at \(\beta_c(g)\), and let \(\mu_I\) be the prescribed original critical Ising state. For any trial \(1/2<\Delta<1\) and fixed \(c>0\), define both lattice distributions with the same normalization \(c\,a^{3-\Delta}\).

There is one deterministic band \(\Gamma(a)\to\infty\), independent of the test functions, moment order, \(c\), and this trial \(\Delta\), such that **every** \(g(a)\ge\Gamma(a)\) permits a coupling satisfying

\[
 \boxed{
 \|\Phi_{a,g(a)}-\Phi_{a,I}\|_{L^p(\mathcal E)}
 =o(a^M)
 \quad\text{for every fixed }p\ge1,\ M>0,}
 \tag{S7.16}
\]
on all real meshes \(a\downarrow0\). Here the fixed Hilbert space is
\[
 \mathcal E=\{T:(1+|z|^2)^{-3}T\in H^{-2}(\mathbb R^3)\}.
\]
Every lattice field belongs to this space and
\(|T(f)|\le\|T\|_{\mathcal E}\|(1+|z|^2)^3f\|_{H^2}\).

The explicit intermediate estimate is
\[
 \|\Phi_{a,g}-\Phi_{a,I}\|_{L^p(\mathcal E)}
 \le C_pa^{-\Delta}
 \left[g^{-1/2}+d_g(L)^{1/p}+(aL)^{-3}\right],
 \tag{S7.17}
\]
where \(d_g(L)\) is the actual total-variation distance of the two sign laws restricted to \(\Lambda_L\). A maximal coupling matches this finite restriction while preserving both full infinite-volume laws. Weighted tails control the entire exterior. Local convergence supplies a threshold for any fixed \(L\); choosing very large cores and sufficiently small errors on dyadic mesh intervals gives a single band valid for every real mesh and every fixed moment.

The additional thermal-modulus formulation expresses \(d_g(L)\) through finite-set pure-Ising correlation differences between \(\beta_I-C/g\) and \(\beta_I+C/g\), using the order-independent sign sandwich and finite-sign Fourier inversion. Critical uniqueness makes that modulus tend to zero for each fixed \(L\). No useful growing-\(L\) rate is obtained.

All fixed mixed Schwartz moments of the two fields differ by \(o(1)\) along this band, even without a prior uniform target-scale variance bound: the superalgebraic comparison pays for elementary polynomial growth of the separate moments. If either family has a full or subsequential limit in \(\mathcal S'\), the other has the same limit; the tempered-distribution Lévy continuity theorem supplies the law transfer. Established moment convergence and limiting identities would transfer as well.

Thus existence of an infinite-volume hardening band is no longer the missing statement. Its **effective rate and compatibility with a proved soft infrared construction** remain missing. The unknown local thresholds can exceed every proposed polynomial growth rate. S7.16 does not prove existence or non-Gaussianity of either limit, nor compatibility of a separately chosen \(g\)-dependent soft normalization with the required fixed \(c\).

## 6. Durable proof map and retained earlier results

| Record | Role |
| --- | --- |
| [critical-boundary-comparison.md](../work/critical-boundary-comparison.md) | New radial lemma uniform over FK records, edge and monomial sandwiches, absolute \(O(g^{-1})\) critical shift, and \(O_k(\chi_0/g)\) normalized critical block comparison. |
| [boundary-observable-transfer.md](../work/boundary-observable-transfer.md) | New path transport for own signs on general free graphs, relative source bounds, and mixed covariance/fourth-cumulant contacts. |
| [spatial-response.md](../work/spatial-response.md) | New spatial resolvent, geometric criteria, quantitative infinite-volume hybrid comparison, and homogeneous absolute-response obstruction. |
| [infinite-volume-diagonal.md](../work/infinite-volume-diagonal.md) | New all-real-mesh, all-source hardening band, weighted distributional coupling, moment and conditional law transfer. |
| [critical-shift-quantitative.md](../work/critical-shift-quantitative.md) | Retained explicit Gaussian-mixture Wells lower bound, walk sensitivity, and all-order Bernoulli-Wells obstruction. Its absolute-rate conclusion is strengthened by S7.5. |
| [quartic-transfer.md](../work/quartic-transfer.md) | Retained translation-invariant own-sign comparison, including zero coupling, normalized moments and Binder transfer. Its finite-free-boundary restriction is addressed under the hypotheses of Section 3. |
| [localized-response.md](../work/localized-response.md) | Retained finite-graph pair-response theorem used in Section 2. Its logarithmic and total-remainder costs are bypassed for the new positive-moment comparison. |
| [equation-of-motion-matching.md](../work/equation-of-motion-matching.md) | Retained exact cubic mixing, score contacts, uniform score moments, Gaussian noise cylinders and factorization. |
| [local-effective-action.md](../work/local-effective-action.md) | Complete sign action and all generated interactions in a volume-uniform exponentially weighted \(O(g^{-2})\) remainder norm. |
| [source-matching.md](../work/source-matching.md) | Holomorphic conditional source expansion, mean/covariance contacts, and bounded-tilt noise estimates. |
| [critical-window.md](../work/critical-window.md) | Uniform radial concentration and actual infinite-volume local critical hardening used in Section 5. |
| [critical-temperature.md](../work/critical-temperature.md), [subcritical-stability.md](../work/subcritical-stability.md) | Original qualitative critical convergence and independent Wells/subcritical certificates. |
| [finite-graph-hardening.md](../work/finite-graph-hardening.md) | Elementary finite-graph action, pressure, moment and cumulant estimates with explicit constants. |
| [infrared-frontier.md](../work/infrared-frontier.md) | Primary-source scope and the exact bare map \(\lambda_{\rm bare}=4g/(\beta^2a)\); a compatible strong-coupling critical infrared theorem is still absent. |

The earlier complete action remains
\[
 H_{\rm eff}(s)=H_I(s)+\frac1{16g}\sum_x(b_x^2-3b_x)
                  +\sum_A R_{g,A}(s),
 \qquad
 \sup_x\sum_{A\ni x}e^{\kappa|A|}\|R_{g,A}\|\le Cg^{-2}.
\]
No result in this batch silently discards that remainder.

The previous equation-of-motion field
\[
 R_x=\phi_x^3-\phi_x-\frac{\beta}{4g}\sum_{y\sim x}\phi_y
\]
still satisfies \(E[R_wF]=(4g)^{-1}E[D_wF]\) and
\(\|R_w\|_p\le C_p\|w\|_2/\sqrt g\). Its normalized white-noise limit concerns local score noise, not the long-range critical field.

External inputs are identified in the individual notes: the Ueltschi cluster summation theorem; GKS, GHS and Lebowitz inequalities; the established quartic free-state framework; critical Ising uniqueness; the original critical infrared bound and actual bubble divergence; and Lévy continuity for tempered random distributions. New estimates and representations are derived in the notes. No unpublished result from another unit is a proof dependency.

## 7. Remaining obstruction and next entry

On resumption, reread ENTRY.md in full and this status. The present results separate three questions that previously shared one hardening obstruction:

1. **Finite free graphs:** the critical-temperature shift and normalized positive block comparison now have \(O(g^{-1})\) and \(O_k(\chi_0/g)\) bounds. The full amplitude remainder no longer costs the volume in this comparison.
2. **Finite softened regions in the infinite critical state:** a genuine quantitative theorem is available with the spatial cost \(\mathcal K(S)/g\).
3. **Homogeneous infinite critical states:** an all-source hardening band exists, but its rate is unknown. The positive absolute spatial estimate diverges as the changed region fills the lattice.

The highest-value next targets are:

- Obtain a quantitative growing-region thermal modulus or a critical boundary comparison that turns S7.17 into an explicit homogeneous infinite-volume window. The sign FK sandwich is available as an exact input; its upper near-critical Ising envelope may be ordered.
- Find a source response sensitive to critical temperature compensation, beyond the divergent absolute Green-potential bound. The homogeneous conclusion cannot be inferred from the hybrid theorem by an unqualified thermodynamic limit.
- Match an admissible hardening band to an actual critical \(\Phi^4_3\) infrared construction along the divergent bare coupling \(4g/(\beta^2a)\), with a fixed finite nonzero pure-power normalization.
- Produce a positive macroscopic fourth-defect witness. The new theorems transfer such a witness under their hypotheses; they do not create one.

A fixed exponent in \((1/2,1)\), finite nonzero pure-power amplitude, existence and uniqueness of the full real-mesh scaling law, its non-Gaussianity, all required moments, the complete OS package, smooth separated-point functions, and full Möbius covariance remain unproved for the original model. No current result refutes them.

## 8. Synchronization and scope

GitHub access worked, so no cache refresh was needed. At integration, main had advanced from the starting commit through concurrent work in sessions 6, 9, 5, 1, 2, 4 and 3 to 39a4810d2c907ef780a912477bb43278d53adcad. The comparison showed no changes to this unit. Publication preserves that concurrent work and uses the current main head with a non-forced update. Main advanced again through session-8 commit 59bf22b6ffe6094164139cc7beddfd8183d5ab34 during publication; its changes were also outside this unit and were preserved as the updated publication base.

The opening statuses of sessions 6 and 2 were read for context: pressure-response escape and thermal stability in session 6, and growing good buffers with retained interface information in session 2. Their proofs were not imported or independently audited.

Only this unit's four new notes, four continuation pointers, and status are changed. Root instructions, input files, shared navigation, and every other unit remain unchanged.
