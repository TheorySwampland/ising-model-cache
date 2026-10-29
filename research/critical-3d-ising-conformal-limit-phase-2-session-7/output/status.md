# Research status — Phase 2, session 7

Updated: 2026-10-28 (America/Los_Angeles), second exploration batch. The complete [ENTRY.md](../ENTRY.md) was reread on resumption. The authoritative [problem](../input/problem.md) and [direction](../input/direction.md) remain unchanged.

**The complete critical three-dimensional Ising conformal-limit proposition remains open; it has not been refuted.** The new results have explicit author derivations and identified published inputs. They are not independently reviewed, formally certified, or claimed to be novel in the literature.

The first unit batch is committed at [17bfe834bde303a3e7160783bdd00bc489076071](https://github.com/ACACIA0047/ising-model-cache/commit/17bfe834bde303a3e7160783bdd00bc489076071). This continuation started from main at 56d8b6748f6528c962bb6f63b45124b61c485f04. It advances the recorded critical-shift, source-response, and fourth-defect interfaces rather than rechecking unchanged proofs.

## 1. Quantitative critical-parameter control

For the exact family
\[
 d\mu_{\Lambda,\beta,g}(\phi)\propto
 \exp\left\{\beta\sum_{\langle xy\rangle\subset\Lambda}\phi_x\phi_y
             -g\sum_x(\phi_x^2-1)^2\right\}d\phi,
\]
write \(\beta_I=\beta_c^{\rm Ising}\), \(b_I=6\beta_I\), and \(c_I=6\beta_I/\tanh\beta_I\).

The new [quantitative critical-shift note](../work/critical-shift-quantitative.md), CQ3–CQ5, proves
\[
 \boxed{
 \beta_I\frac{(1-b_I/(8g))(1-c_I/(8g))}{(1+1/(8g))^2}
 \ \le\ \beta_c(g)\
 \le\ \frac{\beta_I}{1-\log(2g)/(2g)}.}
 \tag{S7.1}
\]
The upper bound is the first batch's Wells result, valid for \(g\ge64\). The new lower bound requires \(g\ge1\) and \(c_I/(8g)<1\). Consequently
\[
 (\beta_I-\beta_c(g))_+
 \le\frac{\beta_I(2+b_I+c_I)}{8g},
 \qquad
 \boxed{|\beta_c(g)-\beta_I|=O(\log g/g).}
 \tag{S7.2}
\]
No sign of the displacement, leading coefficient, or two-sided \(O(g^{-1})\) rate is proved.

The lower bound compares the quartic single-site law in Wells order with \(A\sigma+Z\), where \(A=1+v\), \(v=1/(8g)\), and \(Z\) is an independent Gaussian of variance \(v\). Exact Gaussian integration gives the auxiliary Ising matrix
\[
 K_{\rm eff}=A^2K(I-vK)^{-1}.
\]
An elementary edge-removal identity plus GKS transports each distant-pair response to the nearest-neighbor edges along its generating walk. The whole walk expansion sums, giving an upper Ising comparison temperature
\[
 \beta_+=\frac{A^2\beta}{(1-s)(1-r)},\qquad
 s=6\beta v,\qquad r=\frac{s}{\tanh(A^2\beta)}.
\]
The Gaussian covariance and conditional source smoothing are retained explicitly. Finite susceptibility at \(\beta_+<\beta_I\) then proves the lower side of S7.1. No susceptibility exponent is assumed.

The same note proves a useful obstruction: the Bernoulli Wells radius squared \(q_g=1-C/g\), with any fixed \(C\), fails its all-odd-moment condition at sufficiently high orders along a hardening sequence. Near order \(n=2gq_g\), the negative contribution close to \(\phi^2=0\) has a larger polynomial prefactor than the positive saddle. This limits that comparison method, not the possible true critical-shift rate.

## 2. Uniform source and Binder transfer within the soft model

The new [quartic-transfer note](../work/quartic-transfer.md) works in the symmetric translation-invariant free soft state, or on cubic periodic tori. Its sign law is the **actual soft sign marginal**, not a separate nearest-neighbor Ising law. Put
\[
 X_w=\sum_xw_x\phi_x,\quad S_w=\sum_xw_xs_x,\quad
 M_w=\mathbb E[X_w\mid s],\quad s_x=\operatorname{sign}\phi_x,
\]
\[
 Y_w=S_{\widetilde w},\qquad
 \widetilde w_y=\left(1-\frac3{16g}\right)w_y
                   +\frac{\beta}{8g}\sum_{x\sim y}w_x.
\]
Uniformly in volume, source support, bounded coupling, and sufficiently large \(g\),
\[
 \boxed{\|M_w-Y_w\|_p\le Cg^{-2}\|S_{|w|}\|_p,\qquad
        \|M_w-S_w\|_p\le Cg^{-1}\|S_{|w|}\|_p.}
 \tag{S7.3}
\]
This removes the old deterministic \(\ell^1\)-source loss. The proof derives a convex comparison for odd functions of a symmetric associated sign law, then applies the summable sign oscillations of the complete local remainder. Translation invariance is used explicitly; these relative estimates are not asserted for arbitrary finite free boxes.

For \(w\ge0\), \(V_w=\operatorname{Var}(S_w)\) satisfies
\[
 V_w\ge\|w\|_2^2,\qquad \|S_w\|_p\le C_p\sqrt{V_w},\qquad
 \operatorname{Var}(X_w)=(1+O(g^{-1}))V_w.
 \tag{S7.4}
\]
The higher-moment estimate is proved using soft-model GHS, conditional Jensen, and S7.3. GHS is not assumed for the sign marginal.

For \(\mathcal B(Z)=-\kappa_4(Z)/\operatorname{Var}(Z)^2\),
\[
 \boxed{|\mathcal B(X_w)-\mathcal B(S_w)|\le C/g}
 \tag{S7.5}
\]
holds for every nonzero nonnegative source, uniformly over all its spatial scales and without a variance-growth assumption. The finer contact ledger is
\[
 \operatorname{Var}(X_w)
  =\operatorname{Var}(Y_w)+\frac{\|w\|_2^2}{8g}+O(g^{-2}V_w),
 \qquad
 \kappa_4(X_w)=\kappa_4(Y_w)+O(g^{-2}V_w^2).
 \tag{S7.6}
\]
Subtracting the displayed variance contact gives an \(O(g^{-2})\) comparison of the normalized fourth defect, with a proved positive denominator. The order-\(g^{-1}\) conditional Gaussian variance cancels from the unnormalized fourth cumulant. This corrects a statistic; it does not subtract an independent Gaussian sample from the original field.

For target-type weights \(w_{a,x}=c\,a^{3-\Delta}f(ax)\), **any** choice \(g(a)\to\infty\) now gives soft/own-sign source and all mixed-moment agreement, provided a common nonnegative Schwartz envelope has uniformly bounded variance under either the soft or its sign law. S7.4 supplies the higher moments. The required target-normalized variance bound is not established here.

No positive macroscopic Binder lower bound is obtained. A lower bound proved for either member of S7.5 would transfer to the other with error \(C/g\).

## 3. A finite-box response bound at the susceptibility scale

The new [localized-response note](../work/localized-response.md) compares two finite ferromagnetic pair-Ising actions. Define
\[
 \delta=\max_x\sum_y|K^1_{xy}-K^0_{xy}|,\qquad
 \chi_0=\max_x\sum_yG_0(x,y),\qquad \epsilon=\delta\chi_0.
\]
For \(h\ge0\), when \(\epsilon<1\),
\[
 \boxed{
 |W_{K^1}(h)-W_{K^0}(h)|
 \le\frac{\epsilon}{2(1-\epsilon)^2}\,h^TG_0h.}
 \tag{S7.7}
\]
GHS localizes the bond response through source-induced magnetizations. The zero-field Lebowitz inequality controls a monotone coupling envelope by a finite-volume Riccati estimate. The interpolation need not stay critical.

For the soft action, retain the complete first-order pair interaction
\[
 K^1_{xy}=
 \beta\left(1-\frac3{8g}\right)\mathbf1_{x\sim y}
 +\frac{\beta^2}{8g}|N(x)\cap N(y)|\mathbf1_{x\ne y}.
\]
Its row discrepancy from the original Ising action is at most
\(C(|\beta-\beta_I|+g^{-1})\). The whole \(O(g^{-2})\) multispin remainder is paid at cost \(C|\Lambda|/g^2\). GHS is not applied to that remainder.

For free boxes of side order \(R\), the classical original-Ising critical bound gives \(\chi_0\le CR^2\). Combining S7.1 and S7.7 yields the explicit common critical window
\[
 \boxed{\frac{R^2\log(2g)}g\longrightarrow0.}
 \tag{S7.8}
\]
Under S7.8, every nonnegative block observable, divided by its original critical-Ising free-box standard deviation, has the same asymptotic fixed moments under the soft model at \(\beta_c(g)\) and Ising at \(\beta_I\). Their possible subsequential laws and Binder statistics agree. For example, \(g=R^{2+\varepsilon}\), any fixed \(\varepsilon>0\), suffices. This does not prove existence of a common limit or a positive fourth defect.

| Comparison | Sufficient window and scope |
| --- | --- |
| Soft versus its own signs, translation-invariant state | Any \(g(a)\to\infty\), conditional on bounded variances of nonnegative target-source envelopes; all fixed mixed moments transfer. |
| Soft versus own-sign Binder statistic | Error \(C/g\) on every nonnegative source scale, without the envelope-variance hypothesis. |
| Soft and Ising normalized free-box blocks at common coupling \(\beta_I\) | \(R^2/g\to0\); soft-critical tuning is not asserted in this row. |
| Soft-critical and Ising-critical normalized free-box blocks | \(R^2\log(2g)/g\to0\); all fixed moments and possible subsequential laws agree. |
| Unnormalized target-source log generating functions in free boxes | At the respective critical couplings, \(R^{1+2\Delta}\log(2g)/g\to0\) suffices using only the classical infrared bound; this alone does not bound the individual target-source variances. |
| Entire finite-box sign law versus Ising | The prior total-volume bound remains available; no whole-law total-variation improvement follows from the new observable bound. |

These are finite-volume comparisons. Sending an otherwise empty exterior to infinity can still increase their cost. Approximation of the prescribed infinite-volume critical state by these free boxes remains unproved at the needed observation scales.

## 4. Exact cubic matching and Gaussian contact noise

The new [equation-of-motion note](../work/equation-of-motion-matching.md) derives directly from the quartic density
\[
 R_x=\phi_x^3-\phi_x-\frac{\beta}{4g}\sum_{y\sim x}\phi_y,
 \qquad
 \mathbb E[R_wF]=\frac1{4g}\mathbb E[D_wF],
 \qquad
 \|R_w\|_p\le C_p\|w\|_2/\sqrt g.
 \tag{S7.9}
\]
The bounds are uniform in volume, bounded coupling, and \(g\ge1\), with no critical-correlation decay assumption. Single-score cumulants with two or more linear-field insertions vanish exactly; the two-score covariance consists of explicit local contacts.

For any trial \(\Delta<3/2\), hence throughout the target range,
\[
 \left\|\Phi^{(3)}_{a,g}(f)
 -\left(1+\frac{3\beta}{2g}\right)\Phi^{(1)}_{a,g}(f)\right\|_p
 \le C_{p,f}
 \left(a^{3/2-\Delta}/\sqrt g+a^{2-\Delta}/g\right).
 \tag{S7.10}
\]
This identifies a specified lattice cubic composite with the linear soft field up to explicit mixing and a vanishing error. It does not define the cube of a limiting distribution.

At its own normalization, \(\sqrt{2g}\,a^{3/2}\sum_xR_xf(ax)\) has Gaussian white-noise cylinder limits along every \(g(a)\to\infty\). A quantitative characteristic-function identity proves independence from any convergent linear soft-field cylinders; bounded field moments also give mixed-moment factorization. This is a Gaussian result for equation-of-motion noise, not for the long-range field.

## 5. Durable proof map and inputs

| Record | Main result |
| --- | --- |
| [critical-shift-quantitative.md](../work/critical-shift-quantitative.md) | New Gaussian-mixture Wells comparison, path sensitivity, quantitative lower critical shift, correlation envelope, and obstruction to fixed-\(C/g\) Bernoulli Wells margins. |
| [quartic-transfer.md](../work/quartic-transfer.md) | New convex comparison, relative source bounds, normalized moments, uniform Binder transfer, and improved joint windows with own signs. |
| [localized-response.md](../work/localized-response.md) | New pair-response bound, full remainder ledger, and explicit critical free-box moment windows. |
| [equation-of-motion-matching.md](../work/equation-of-motion-matching.md) | New composite/contact identities, score moment estimates, cubic matching, and Gaussian noise factorization. |
| [local-effective-action.md](../work/local-effective-action.md) | Prior complete sign action: \(\frac1{16g}\sum_x(b_x^2-3b_x)\), with every omitted interaction in a volume-uniform exponentially weighted \(O(g^{-2})\) norm. |
| [source-matching.md](../work/source-matching.md) | Prior holomorphic extension, conditional mean/covariance, and bounded-tilt noise bounds used by the new observable estimates. |
| [critical-temperature.md](../work/critical-temperature.md) | Prior all-odd-moment Wells comparison and logarithmic upper critical bound. |
| [subcritical-stability.md](../work/subcritical-stability.md) | Prior finite-set certificate and uniform stability of each fixed subcritical interval, retained as a useful independent route. |
| [critical-window.md](../work/critical-window.md) | Prior uniform radial concentration and joint unscaled critical-state hardening with all fixed local polynomial moments. |
| [finite-graph-hardening.md](../work/finite-graph-hardening.md) | Prior elementary finite-graph action, pressure, moment, and cumulant bounds with explicit constants. |
| [infrared-frontier.md](../work/infrared-frontier.md) | Prior primary-source scope and exact bare map \(\lambda_{\rm bare}=4g/(\beta^2a)\); the compatible strong-coupling infrared theorem remains absent. |

The first-batch derivations are preserved. Continuation pointers were added to the three directly superseded interface notes; its original status remains available at the first-batch commit.

Published inputs in this continuation are Wells comparison, GKS/GHS/Lebowitz inequalities, quartic Griffiths–Simon approximation and FKG, the free-state susceptibility framework, and the classical original-Ising critical infrared bound. Each note identifies exact sources and proves the additional estimates. No unpublished theorem from another unit is a proof dependency.

## 6. Remaining obstruction and next entry

The critical-shift gap is now quantitative, and own-sign source matching no longer needs the former fast-hardening window under the stated variance hypothesis. The unresolved bridge is the response of the **complete critical sign law** on growing scales and its connection to a compatible soft infrared construction.

The exact finite-volume interpolation remains
\[
 \log\mathbb E_{\nu_1}e^X-\log\mathbb E_{\nu_0}e^X
 =\int_0^1\left(\mathbb E_{\nu_t^X}U_g-\mathbb E_{\nu_t}U_g\right)dt,
 \qquad \nu_t\propto e^{H_I+tU_g}.
 \tag{S7.11}
\]
Now \(\|U_g\|_\kappa\le C\log g/g\), and its explicit first-order pair part has S7.7. The remainder and the thermodynamic boundary cost still prevent an infinite-volume scale-uniform estimate. The interpolation is not assumed critical.

On resumption, reread ENTRY.md in full and this status. The useful next targets are:

1. Control the critical free-box boundary error jointly with S7.8, or derive a source response that stays bounded when the exterior volume grows.
2. Treat the entire \(O(g^{-2})\) remainder through a genuine critical response estimate rather than its total-volume cost; even symmetry alone does not give GHS.
3. Obtain a positive macroscopic fourth-defect lower bound for the soft or its sign field. The new theorems transfer a witness but do not create it.
4. Match this hardening path with an actual local \(\Phi^4_3\) critical infrared construction and a fixed pure-power field normalization. The known ultraviolet and massless-existence results remain insufficient.

A fixed exponent in \((1/2,1)\), finite nonzero pure-power amplitude, full real-mesh convergence in \(\mathcal S'\), all moments at that normalization, non-Gaussianity, the full OS package, smooth separated-point functions, and complete Möbius covariance remain unproved for the original limit. No current result refutes them.

## 7. Synchronization and scope

GitHub access worked on resumption, so no cache refresh was needed. Main advanced during the batch through session-8 commit 05897c0494ea356df13b8359859bce37649d4ac5 and session-10 commit 870769c1a85fc2b36519ad6ac98baa889ea21e52. Both concurrent batches are preserved, with the latter used as the publication base.

Session 9's opening status and scalar-score discussion were read at the starting snapshot for context. Session 8's opening status was read at its new commit: it records the limitation of exact source-preserving elimination and the need for genuine rescaling or a justified restricted tangent class. Neither unit's proof is imported or independently audited.

Only this unit's work notes and status are changed. Root instructions, input files, shared navigation, and every other unit remain unchanged.
