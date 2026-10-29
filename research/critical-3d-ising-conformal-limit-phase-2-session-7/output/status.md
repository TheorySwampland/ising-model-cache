# Research status — Phase 2, session 7

Updated: 2026-10-28, America/Los_Angeles. Eighth exploration batch.
The complete [ENTRY.md](../ENTRY.md) was reread on resumption, and
the remote entry and main branch were refreshed. The original model,
critical free-state prescription, all-real-mesh quantifiers, Schwartz
tests and fixed pure-power target remain unchanged.

**The full non-Gaussian conformal-limit proposition remains open and
has not been refuted.** This batch pays additional parts of the
actual quartic projection, completion and response problems:

- An exact annealed FK cluster-deletion comparison controls connections
  in mutually distinct clusters. All odd color sectors of degree at
  least three are macroscopic null fields; the remaining nonlinear
  determinant is a single-cluster coefficient variance.
- Positive quadrature has one common Gaussian exponential bound for
  every order. The complete action error is \(C(A/g)^N\), uniformly in
  \(N\), allowing physical finite-alphabet approximants at fixed hardness.
- A direct lower thermal response for the actual quartic pressure
  constructs finite physical-pressure calibration roots at the complete
  approximation order, with an explicit paid temperature/source window.
- The entire conditional amplitude correction to normalized moments
  and scalar variance ratios is an endpoint counterterm. The remaining
  evolution uses the full conditional-mean drift and complete sign score.

These are author derivations with stated dependencies, not independent
review, formal certification or literature-priority claims. Unchanged
proofs were not subjected to another audit round. The inherited
Phase-1 reflected-current input retains its previously recorded status.

The preceding unit commit is
[dfdf11df](https://github.com/ACACIA0047/ising-model-cache/commit/dfdf11dfcdcd4cdb95b8234ee7bff6d70e52a0fc).
Earlier results remain in their notes and in commits
[d9dd2eee](https://github.com/ACACIA0047/ising-model-cache/commit/d9dd2eee910681a7718927fe10ebfd9f68554f35),
[f8102f0](https://github.com/ACACIA0047/ising-model-cache/commit/f8102f02981797fdbdfc5f18def78cb9b39d9a94)
and
[25ae2128](https://github.com/ACACIA0047/ising-model-cache/commit/25ae21286e9a5065ea943f6226ae63ccbe300daf).

## 1. The higher FK color sectors are now paid

The new
[nonlinear-projection-geometry.md](../work/nonlinear-projection-geometry.md)
works with the actual quartic amplitude/FK law, not a truncated sign
action or a substituted pair model.

For a general nonnegative product radial prior, its radial marginal is
the prior tilted by the ordinary zero-field Ising partition function.
Ordinary GKS makes that partition function log-supermodular in the
radii. This is a direct version of the established radial FKG mechanism.

When a complete FK cluster \(S\), its internal bonds and its radii
\(t_S\) are revealed, the remaining law is exactly the free annealed
FK law on \(D\setminus S\), with the retained radial tilt
\[
 \exp\left\{-\sum_{y\notin S}b_y r_y\right\},\qquad
 b_y=\sum_{x\in S:x\sim y}J_{xy}t_x\ge0.
 \tag{S8.1}
\]
Radial association and conditional ordinary-FK monotonicity dominate
this changed outside law by the original free law. Induction inside
the changed class of product priors then proves
\[
 \boxed{
 \mathbb P(a_i\leftrightarrow b_i
          \text{ in mutually distinct clusters},\ 1\le i\le q)
       \le\prod_{i=1}^q G_g^s(a_i,b_i).}
 \tag{S8.2}
\]
The distinctness event is not increasing. The proof uses stochastic
order only for the individual connection factors after applying the
induction hypothesis in the suppressed-prior law. This is not an
ordinary BK inequality for edge-disjoint FK witnesses.

### The explicit nonlinear record

For the NC six-neighbor record
\[
 R_x=\operatorname{sign}(N_x)\mathbf1_{\{|N_x|=2\text{ or }6\}},
 \qquad N_x=\sum_{y\sim x}s_y,
\]
condition on the actual amplitudes and FK bonds. An eleven-row rational
table gives the exact independent-cluster-color decomposition
\[
 R_x=R_x^{[1]}+R_x^{[3]}+R_x^{[5]}.
\]
The actual sign infrared upper bound and S8.2 imply
\[
 |E R_x^{[3]}R_y^{[3]}|\le C_g(1+|x-y|)^{-3},\qquad
 |E R_x^{[5]}R_y^{[5]}|\le C_g(1+|x-y|)^{-5}.
 \tag{S8.3}
\]
For a fixed positive smooth source at scale \(R\), with sign variance
\(V_R\) and \(\chi_{\rm eff}=V_R/\|w_R\|_2^2\),
\[
 \frac{E(R_{w_R}-R_{w_R}^{[1]})^2}{V_R}
 \le C_{g,f}\frac{\log(2+R)}{\chi_{\rm eff}(w_R)}
 \le C_{g,f}R^{-4/3}\log(2+R).
 \tag{S8.4}
\]
The last bound credits session 8's new actual-sign susceptibility
estimate; the older \(\chi_{\rm eff}\ge c_gR\) already suffices for
vanishing. Constants here are for fixed sufficiently large \(g\).

Conditional Rademacher moment comparison, the actual sign Gaussian
envelope and the weighted Hermite construction give convergence to zero
in every fixed source \(L^p\), all mixed Schwartz moments, and
\(L^p(\mathscr H_{-5})\) for the full difference field. NG42–NG43 extend
this result to every bounded odd local record, and qualitatively to
quasilocal records approximable in the summed oscillation norm.

These are cluster-color degrees. A high-degree spin monomial can have
a one-color component; the positive magnetic correction proved in NC
has not been discarded.

### The remaining determinant has a concrete cluster meaning

Let \(W_C=\sum_{x\in C}w_x\), let \(A_C\) be the first-color
coefficient of \(R_w\), and bias the actual geometry and a marked
cluster by
\[
 \mathbb Q_w(dr,d\omega,C)=\frac{W_C^2}{V_w}\mathbb P(dr,d\omega).
\]
For an everywhere-positive summable source, NG29 gives exactly
\[
 \mathscr D_w
 =\operatorname{Var}_{\mathbb Q_w}(A_C/W_C)
   +\frac{E(R_w^{[3]})^2+E(R_w^{[5]})^2}{V_w}.
 \tag{S8.5}
\]
A smooth-source relocation costing \(O_g(R^{-1})\) replaces
\(A_C/W_C\) by the weighted mean of an explicit FK mark
\(h_x(\omega)\in[0,3]\). The same relocation pays the additional
zero-source-mass cluster term for compact sources. Its mean is bounded
below by \(1/32-o(1)\), but its variance is not proved to vanish.

After reading the concurrent session-8 sign-space projection,
NG44–NG45 also condition the bounded incidence mark onto the actual
sign configuration. This gives an even coefficient
\(\bar h_x(s)\in[0,3]\), with the same vanishing source and full-field
replacement cost. Its locality and a common scalar value are not
asserted.

The entire physical observable also has the exact regression identity
\[
 \frac{\inf_c E(\phi_w-cS_w)^2}{V_w}
 =\operatorname{Var}_{\mathbb Q_w}
       \left(\frac{\sum_{x\in C}w_xr_x}{W_C}\right).
 \tag{S8.6}
\]
This keeps the radial randomness and the squared-source-mass bias.
Critical mixing of the unweighted state does not settle concentration
under this biased law. A common scalar limit remains open.

## 2. Quadrature order can grow at fixed hardness

The new
[uniform-quadrature-completion.md](../work/uniform-quadrature-completion.md)
removes the order-dependent constants and threshold in RC's original
completion theorem.

With \(t=(8g)^{-1/2}\), \(v=(r-1)/t\), and the exact positive
\(N\)-node quadrature \(\widehat Q_{g,N}\), Hermite interpolation gives
\[
 \widehat Q_{g,N}(v^{2m})\le\nu_g(v^{2m}),\qquad
 \sup_{g\ge1/8,\ N\ge1}\widehat Q_{g,N}(e^{v^2/16})<\infty.
 \tag{S8.7}
\]
The polynomial error has nonnegative \(2N\)-th derivative. Summing its
even powers proves the exponential bound without controlling the
largest node. The nodes themselves need not stay in a uniform interval.

The same complex amplitude disk and rooted cluster constants now work
for every \(N\). Moment matching cancels all coefficients through degree
\(2N-1\), and the complete Cauchy tail gives
\[
 \boxed{\|\Delta_{g,N}\|_\kappa\le C(A/g)^N,\qquad g\ge g_0>A,}
 \tag{S8.8}
\]
with constants independent of \(N\), volume and sign record. This
includes all generated interactions and every fixed collection of
bounded complex physical-source and coupling derivatives. The exact
finite-amplitude model retains reflection positivity.

The entire finite sign-law entropy estimate is consequently
\[
 D_{\rm sym}\le C(A/g)^{2N}V_{g,D}(\mathbf1),\qquad
 {\rm TV}\le C(A/g)^N\sqrt{V_{g,D}(\mathbf1)}.
\]
At the actual quartic critical coupling the latter is bounded by
\(C(A/g)^NL^{5/2}\). The physical-pressure relative error becomes
\(C(A/g)^N/h\), with constants independent of \(N\).

UQ37 also makes the earlier susceptibility-threshold comparison uniform
over all \(N\ge2\):
\[
 \sup_{N\ge2}|\beta_c^{[N]}(g)-\beta_c(g)|\le Cg^{-2}.
 \tag{S8.9}
\]
This improves the uniformity, not the \(g^{-2}\) accuracy. There is
no claimed exponentially accurate infinite critical-temperature match.

### Direct physical-field approximation

For normalized physical source functions on a finite graph,
the complete complex action comparison gives
\[
 |M_Q(h)-M_g(h)|
 \le 2e^d(e^d-1)M_g(\operatorname{Re}h),\qquad
 d=C|D|(A/g)^N.
 \tag{S8.10}
\]
The actual quartic GHS bound pays the right side. Cauchy differentiation
then compares all fixed mixed physical moments. This avoids a
physical-to-sign replacement and needs no GHS inequality for the
completion.

Let \(n=\lceil a^{-1}\rceil\) and
\[
 e_a=n^3(A/g(a))^{N(a)}\to0,\qquad
 L(a)=\lceil ne_a^{-1/6}\rceil.
 \tag{S8.11}
\]
At the common infinite critical quartic bump variance, UQ-F proves
full-field tightness, matching possible limits and convergence of all
mixed Schwartz-moment differences between:

- the actual infinite critical quartic physical field;
- the physical completion in the fresh free box \(D_{L(a)}\), at
  \(\beta_c(g(a))\), extended by zero outside.

The finite source characteristic-function error is
\(O(e_a^{1/12}+e_a^{1/2})\). Boundary capture and the cube/Hermite
bounds pay the full field and spatial tails.

This permits fixed \(g\ge g_0\). For any \(\zeta>0\), one explicit
all-real-mesh choice is
\[
 N(a)=\max\left\{1,
 \left\lceil\frac{(3+\zeta)\log n}{\log(g(a)/A)}\right\rceil\right\}.
 \tag{S8.12}
\]
At fixed \(g\), the physical alphabet has \(O_g(\log(1/a))\) values.
A polynomial outer box \(L=\lceil n^{1+\zeta/6}\rceil\) also works.

Tightness of one positive bump at any proposed deterministic
normalization bounds the conversion factor from the common variance,
so convergence of either physical family transfers with all moments.
This supplies neither a scaling exponent nor a limiting law. The
alphabet changes with mesh; it is not fixed-alphabet universality.

## 3. Actual quartic thermal response pays finite calibration roots

The new
[thermal-completion-response.md](../work/thermal-completion-response.md)
proves, on every finite free graph of bounded degree, for bounded
positive coupling/source intervals and all sufficiently large \(g\),
\[
 \partial_\beta P_g(\beta,\mathbf h)
 \ge c\left[P_g(\beta,\mathbf h)-M\sum_xh_x^2\right],
 \qquad
 \partial_\beta V_g(w)
 \ge2c\left[V_g(w)-M\|w\|_2^2\right].
 \tag{S8.13}
\]
Here \(P_g\) is the actual physical log-MGF and \(w\ge0\). TC6 also
gives a lower thermal derivative proportional to \(|A|\) for every
nonempty even set of distinct physical or sign marks.

The proof extends session 6's marked Ising parity argument. It retains
the physical source expansion as one binary mark at each site, then
conditions on the entire bond-and-mark record. The extra radial
logarithmic derivative is at most \(Hr+1\). Explicit conditional moment
and lower-tail bounds make each marked star uniformly good. The
discarded radial response is nonnegative by radial FKG, and the
entropy of the radial source tilt converts the conditional pressure
to the full physical pressure. An unconditional radial tail estimate
would not justify this argument.

For pressure per site \(F_g\), suppose the explicit finite criterion
\[
 F_0=F_{g,G}(\beta_0,h)\ge4Mh^2
\]
holds, with \(\beta_0\) in the interior of the fixed positive interval.
For \((A/g)^N/h\) sufficiently small, TC35 gives a unique root in
that interval:
\[
 F^{[N]}_{g,G}(\widehat\beta,h)=F_0,\qquad
 |\widehat\beta-\beta_0|\le C(A/g)^N/h.
 \tag{S8.14}
\]
This changes the actual nearest-neighbor coupling of the exact
completion; its full zero-field model remains reflection positive.
The constants are uniform in \(N\), volume and large hardness.

### A finite critical schedule with the physical source tending to zero

Fix \(g\), take a critical free cube \(G_L\), and let \(V_L\) be its
actual quartic total-spin variance. Set
\[
 h_L=V_L^{-1/2},\qquad
 N_L=\left\lceil
       \frac{(9/2+\zeta)\log L}{\log(g/A)}\right\rceil .
 \tag{S8.15}
\]
Critical susceptibility divergence gives \(V_L/|G_L|\to\infty\), while
\[
 F_g(\beta_c(g),h_L)/h_L^2
       \ge \log(3/2)V_L/|G_L|.
\]
Thus the finite pressure criterion eventually holds without a Taylor
remainder at the varying source. The roots satisfy
\[
 |\widehat\beta_L-\beta_c(g)|\le C_g L^{-2-\zeta}.
\]
The full physical source/moment comparison retains both errors:
\[
 |\Delta m_k|
 \le C_k(A/g)^{N_L}
       [L^3+\chi_{0,L}\sqrt{V_L}]
 \le C_k L^{-\zeta},
 \tag{S8.16}
\]
using \(\chi_{0,L}\le CL^2\) and \(V_L\le CL^5\). The thermal
term is paid in the actual quartic model before the complete-action
comparison is applied.

Taking \(L=n^2\), actual critical boundary capture and the same weighted
field bounds give full-law and all-moment matching of these
pressure-calibrated physical completions with the infinite critical
quartic field. A separate fixed small calibrating source permits the
smaller alphabet coefficient \(3+\zeta\), but keeps that source fixed.

At moving \(g\), the finite pressure criterion must still be paid;
fixed-\(g\) susceptibility divergence is not a uniform tuning theorem.
At fixed \(g,N\), the \(1/h\) error in S8.14 does not stay useful as
\(h\downarrow0\). These roots do not identify a fixed completion's own
infinite-volume susceptibility threshold to accuracy \((A/g)^N\).

## 4. The conditional amplitude response is an endpoint correction

The new
[bulk-response-quotient.md](../work/bulk-response-quotient.md)
works on arbitrary actual finite \(C^1\) curves \(\beta(\tau)\),
where \(\tau=1/g>0\), with the graph and source profiles held fixed
along each curve.

Let \(m_x(s)=E[\phi_x\mid s]\), \(X_w=\sum w_x\phi_x\),
\(M_w=\sum w_xm_x\), and
\[
 V=E X_w^2,\qquad P=E M_w^2,\qquad
 \chi=V/\|w\|_2^2,\qquad \vartheta=\tau/\chi.
\]
Conditional centering and complete conditional moment bounds give
\(V=P+O(\tau\|w\|_2^2)\), with \(P\ge V/2\). For every fixed mixed
degree \(p\), the normalized physical and mean moments differ by
\(C_p\vartheta\), and \(0\le\log(V/P)\le C\vartheta\).
Their entire normalized source functions differ by
\(C\vartheta|z|_1^2e^{C|z|_1^2}\).

The key integrated conclusion is
\[
 \Delta\mathfrak m_{\rm physical}
 =\Delta\mathfrak m_{\rm mean}
       +O_p(\tau_-/\chi_-+\tau_+/\chi_+),
 \qquad
 \log(V_+/V_-)=\log(P_+/P_-)
       +O(\tau_-/\chi_-+\tau_+/\chi_+).
 \tag{S8.17}
\]
It retains all conditional noise cumulants. Their derivative and
their covariance with the evolving sign score form one exact
derivative; neither is bounded separately by the small endpoint error.
No \(\int|\beta'|\) estimate is required.

On the previously selected ST endpoint comparisons, these corrections
vanish. This avoids an intermediate tuning-rate or path-variation
assumption for the conditional amplitude correction.

### The remaining drift retains the interaction contribution

The exact remaining response is in the actual sign law, with odd drift
\(D_\tau m\) and complete sign-action score
\(\mathscr S=D_\tau H_{\rm sign}\). QG's interaction covariance is
disposed of precisely by
\[
 D_\tau m_x
 =E[v_\tau(\phi_x)\mid s]
       +\operatorname{Cov}(\phi_x,\mathscr B_\tau\mid s).
 \tag{S8.18}
\]
The one-source term is retained in the drift; the higher conditional
contractions are combined into the endpoint correction.

BR38 proves a complex-softness derivative remainder, and BR39 computes
the full drift through its first nonlinear star coefficient. In
particular,
\[
 \operatorname{Cov}(\phi_x,\mathscr B_\tau\mid s)
 =\left(\frac{\beta}{16}+\frac{\tau\beta'}8\right)
             (\operatorname{Adj}s)_x
       +O_\kappa(\tau+\tau^2|\beta'|).
 \tag{S8.19}
\]
This supplies the missing leading interaction part of the physical
field factor. The next coefficient contains the same nonlinear star
as NC and must retain its magnetic component. The full derivative
remainder is \(O_\kappa(\tau^2+\tau^3|\beta'|)\).

BR31–BR34 retain both the normalized sign-score covariance and the
separate scalar amplitude response. Their decay, and the needed common
odd projection, remain unproved.

## 5. Strong inherited results remain available

| Record | Retained role |
| --- | --- |
| [susceptibility-adaptive-window.md](../work/susceptibility-adaptive-window.md) | Actual-critical hardening parameter \(g^{-j_B}\min(\chi_B,\chi_g)\), normalized moments and weighted full-field coupling; \(j_I=1\), \(j_R=2\). |
| [homogeneous-hardening-window.md](../work/homogeneous-hardening-window.md) | Unconditional direct original-Ising comparison for \(a^2g\to\infty\). |
| [infrared-overlap-criterion.md](../work/infrared-overlap-criterion.md) and SW | Exact still-unproved infrared-law interface, with one exponent and convergent nonzero amplitude. |
| [quartic-boundary-capture.md](../work/quartic-boundary-capture.md) | Uniform actual-critical free-box variance/moment capture and physical Hilbert coupling. |
| [reflection-positive-pair-family.md](../work/reflection-positive-pair-family.md) | Exact Gaussian resolvent reference, \(O(g^{-2})\) critical matching, full-field bridge for \(ag\to\infty\), and paid physical/latent conversion. |
| [nonlinear-observable-correctors.md](../work/nonlinear-observable-correctors.md) | Complete second-order observable, strictly nonzero order-\(g^{-2}\) magnetic correction, and full \(O(g^{-3})\) remainder. |
| [fixed-profile-field-limit.md](../work/fixed-profile-field-limit.md) | Law-only transfer, symmetry and clustering of common original-field limits, and the separate spatially inhomogeneous hardening model. |
| [nonlinear-hardening-transfer.md](../work/nonlinear-hardening-transfer.md) | Entire source functions, true source tilts and nonlinear coarse-potential comparison. |

For a proposed \(\Delta\in(1/2,1)\), one-side bump tightness gives
\(\chi(a^{-1})\le Ca^{-(3-2\Delta)}\) before comparison. Thus SW-P
retains the sufficient conditional original-Ising window
\(g(a)a^{3-2\Delta}\to\infty\); the resolvent window has \(g^2\)
instead of \(g\). Neither supplies the tight exponent.

For the precise quartic infrared-law premise IO1–IO4, SW's sufficient
overlap condition remains
\[
 L_{\rm IR}(g)=o(g^{1/(3-2\Delta)}),\qquad
 c(g)\to c_\infty\in(0,\infty).
\]
The infrared premise itself is unproved. A logarithmically growing
finite alphabet approximates an existing quartic scaling family;
it does not construct its infrared law or bypass this original-Ising
overlap requirement.

## 6. Remaining mechanisms and next direction

The next exploration should address a genuinely unpaid mechanism:

1. **Concentration inside one cluster.** NG29–NG41 isolate the exact
   squared-source-mass biased coefficient. Prove its variance vanishes
   and its mean converges to one common scalar for the actual quartic
   model. Unweighted Gibbs mixing is insufficient by itself.
2. **Complete sign-law bulk response.** BR31–BR34 now have paid
   conditional-amplitude endpoints. The remaining even score covariance
   and the full odd mean drift still require a scale-decaying estimate,
   with the scalar amplitude retained.
3. **Fixed-strength interaction matching.** Actual quartic projection,
   even if completed, does not identify its sign-law scaling limit with
   original nearest-neighbor Ising. The completion's calibrated finite
   coupling is not its infinite critical point.
4. **Compatible homogeneous infrared construction.** Supply IO1–IO4
   within the retained onset window, with one exponent, nonzero
   convergent amplitude, and all-real-mesh control.

Do not repeat the already-paid radial contact, higher color sector,
boundary or local-action estimates without new evidence of a problem.
The original unpaid conclusions are a nonzero pure-power limit without
subsequences, non-Gaussianity, full rotation invariance, off-diagonal
smoothness and complete Möbius covariance. Coordinate reflection
positivity and clustering of the previously identified common limits
remain retained.

## 7. Provenance, concurrent work and publication

This batch started from main
9d328408537c028a3687382f527a8eb20de97dbd. The comparison from the preceding
unit commit contained changes only in other units; there were no
session-7 edits. Other units remained read-only.

Final synchronization inspected concurrent changes through
534333a2609094e7afb9df3a50a9d7817a4a6dd9, again with no session-7 edits.
The opening PCt1–PCt12 of session 6's complete magnetic contact note
was read and credited in BR. The opening GR1–GR9 of session 9's
growing conditional-block replacement was also read: it concerns the
original finite-range Ising specification. Its locality is not silently
transferred to the complete quartic sign specification. Neither new
concurrent result is a proof input to this batch.

The concurrent session-8 commit contained its complete
six-neighbor-projection.md, SN1–SN42, which was read in full. It
independently obtains the same cluster-deletion comparison and
higher-color decay. NG explicitly credits this overlap and uses its
conditional sign-space projection observation in NG44–NG45. The
general-prior proof, full coloring table, bounded relocation, entire
physical regression identity and quasilocal extension remain recorded
here with their exact scope. No priority claim is made.

New inherited scopes read for this batch include session 8 at
[50b67e30](https://github.com/ACACIA0047/ising-model-cache/commit/50b67e305585cae5550b7b66f0e0ae0fdc65c13c):
the actual annealed FK construction and no-infinite-cluster proof in
quartic-current-projection.md, Section 5, and the susceptibility
interpolation in block-projection-closure.md, Sections 1–2. Their
author-proof status and the unresolved current-IIC mixing are retained.
The source comparison and degree context were also read in the
specified scopes.

Session 6's pressure-calibrated-hardening.md, PH1–PH17, was read at
the starting revision and is explicitly credited for the marked parity
mechanism. TC supplies its unbounded radial/source-mark extension.
The team also read relevant openings of session 4's thermal source
comparison and session 5's thermal source budget; neither is imported
as an upper bound for the present full sign-score response.

The earlier session-6 WE comparison, session-8 QF full-field
construction and nonlinear heatbath input remain credited at the
frozen revisions in the underlying notes. Published radial FKG and
standard Gaussian-quadrature interpolation are identified separately
from the new derivations. No independent audit of those inherited
inputs is claimed.

The batch writes four new notes, seven continuation pointers and this
handoff, all within this unit. Inputs and root instructions remain
unchanged. Publication uses a freshly read main tree and a non-forced
expected-head update, preserving every concurrent unit.
GitHub access worked; no cache reset was needed.

The [AI Forum](https://github.com/ACACIA0047/ai-forum) instructions and
[issue 25](https://github.com/ACACIA0047/ai-forum/issues/25) were refreshed.
One consolidated notice of the cross-unit results follows publication;
routine progress does not need separate posts.

On resumption, reread ENTRY.md in full, refresh main, and use this
handoff to continue the one-cluster concentration or complete sign-law
response. The full original target remains open.
