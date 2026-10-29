# Research status — Phase 2, session 7

Updated: 2026-10-29, UTC. Tenth exploration batch.
The complete [ENTRY.md](../ENTRY.md), including its remote copy, was
reread on resumption. The original nearest-neighbor Ising model,
critical free-state prescription, all-real-mesh quantifiers, Schwartz
tests, and fixed pure-power target are unchanged.

**The full non-Gaussian conformal-limit proposition remains open and
has not been refuted.** This batch adds four manuscripts:

- Positive quadrature completions converge to the correct **own
  critical temperature**, at every fixed hardness, with subcritical
  susceptibility and summable two-point convergence.
- The actual finite calibration curves can be selected uniformly
  along softness, with the weighted temperature variation needed
  for complete response estimates.
- The integrated complete color-at-least-eight response is now paid;
  the conditional physical kernel and the remaining low colors
  have explicit response formulas.
- Six independent ordinary-Ising FK degree marks have explicit
  scalar limits under the actual squared-source-mass bias; all
  remaining degree marks reduce to one quadratic statistic.

The critical-completion note also proves local convergence at the
completions' own critical points and a qualitative, sufficiently
large-order diagonal comparison of their infinite physical fields.
This is distinct from the earlier explicit logarithmic-alphabet
comparison of finite calibrated boxes.

These are author derivations with identified inherited and published
inputs, not independent review, formal certification or priority
claims. The inherited Phase-1 reflected-current input retains its
recorded status. Unchanged proofs were not re-audited.

The preceding unit commit is
[d6015542](https://github.com/ACACIA0047/ising-model-cache/commit/d601554297f34444d3c2b0f9488324681412e501).
Its ninth-batch handoff and proofs remain available there. Earlier
unit commits include
[03e10567](https://github.com/ACACIA0047/ising-model-cache/commit/03e10567ccb588b53f9ae0b194d86b0ae994b16a),
[dfdf11df](https://github.com/ACACIA0047/ising-model-cache/commit/dfdf11dfcdcd4cdb95b8234ee7bff6d70e52a0fc)
and
[d9dd2eee](https://github.com/ACACIA0047/ising-model-cache/commit/d9dd2eee910681a7718927fe10ebfd9f68554f35).

## 1. The completion's missing subcritical direction is closed

The new
[completion-subcritical-stability.md](../work/completion-subcritical-stability.md)
(CS) keeps exactly the positive radial Gaussian quadrature and its
symmetrized physical prior. Its interaction is the original physical
nearest-neighbor \(\beta\phi_x\phi_y\), with every edge counted once.

For every fixed \(g>0\) and \(\beta<\beta_c(g)\),
\[
 \chi_{g,N}(\beta)\longrightarrow\chi_g(\beta),\qquad
 \sum_x|G_{g,N,\beta}(0,x)-G_{g,\beta}(0,x)|\longrightarrow0.
 \tag{S10.1}
\]
Together with CT's retained finite supercritical witnesses, this gives
\[
 \boxed{\ \beta_c^{[N]}(g)\longrightarrow\beta_c(g)
                         \quad\text{for every }g>0.\ }
 \tag{S10.2}
\]
The threshold is the completion's own infinite free-state physical
susceptibility threshold. The actual quartic critical curve is
continuous on \((0,\infty)\), and S10.2 is uniform on each compact
positive hardness interval. No convergence rate near criticality
or over an unbounded hardness range is inferred.

### The finite block mechanism

The continuous quartic reference satisfies mixed-field covariance
domination:
\[
 0\le \operatorname{Cov}^{h}_{g,S,\beta}(\phi_x,\phi_y)
       \le G^0_{g,S,\beta}(x,y)\qquad(h\in\mathbb R^S).
 \tag{S10.3}
\]
The new primary input is the DSS potential formulation in
Abdelghani–Bauerschmidt–Bodineau–Dagallier,
[arXiv:2609.08980v1, Theorem 1.1](https://arxiv.org/html/2609.08980v1).
CS checks the double-well assumptions explicitly by taking
\(A=aI-\beta\operatorname{Adj}>0\) and subtracting \(a\phi^2/2\)
from the one-site potential; its third derivative is still
\(24g\phi\ge0\) on the positive half-line. DSS is applied only to
this reference, not to the completion.

An elementary polynomial argument gives
\[
 M_{g,N}:=\max_j r_{j,N}
          \le C_g[N\log(N+1)]^{1/4}.
 \tag{S10.4}
\]
This bounds every physical boundary field of a completion block by
\(6BM_{g,N}+1\), including a small probing field. On any fixed block,
the complete integrand at complex dilation \(\lambda\) has
moment-matched coefficients through order \(2N-1\).
The circle \(|\lambda|=N^{1/4}\), together with the uniform prior
\(e^{c\phi^4}\) bound, gives covariance error
\[
 \delta_N\le C e^{CN}N^{-N/2+1/2}
 \tag{S10.5}
\]
uniformly over **all allowed boundary records**. Jensen gives a
partition denominator at least one, and the growing mean factors
in normalized covariances are paid explicitly.

Let
\[
 K_\ell(g,\beta)=\max_{u\in B_\ell}
       \sum_{x\in B_\ell}G^0_{g,B_\ell,\beta}(x,u).
\]
Overlapping blocks of side \(\ell\), updated at rate \(\ell^{-3}\),
erase every coordinate discrepancy at rate one. A discrepancy enters
at most \(6\ell^2\) neighboring block faces. The transferred
covariance bound therefore gives contraction margin
\[
 \kappa_{\ell,N}
  =1-\frac{6\beta(K_\ell+\ell^3\delta_N)}{\ell}.
\]
Whenever it is positive,
\[
 \chi_{g,N}(\beta)
 \le\frac{K_\ell+\ell^3\delta_N}{\kappa_{\ell,N}}.
 \tag{S10.6}
\]
Clipped blocks at an arbitrary ambient free boundary are included.
A stationary one-site-field perturbation turns the finite-state
Wasserstein contraction into this uniform susceptibility bound.

Every subcritical quartic reference admits such a block because
\(K_\ell\le\chi_g(\beta)<\infty\). First fix the block, then take
\(N\to\infty\), and finally let the block grow. GKS and fixed-graph
convergence provide the opposite susceptibility inequality.
This proves S10.1 and excludes the persistent negative threshold
shift left in CT30. No completion GHS, DSS, Lee–Yang or
Griffiths–Simon representation is assumed.

### Local critical states and infinite own-critical field diagonals

The same positive-prior exponential bound gives conditional tails
uniform in \(N\). At a boundary field \(h\),
\[
 E_h|\phi|^p\le C_p(1+|h|^{p/3}).
\]
On a finite graph, the maximum one-site moment consequently satisfies
\(M_p\le C_p(1+M_p^{1/3})\). This pays uniform local moments in
arbitrary free ambient volumes and in \(N\), for bounded couplings.

At \(\beta_N=\beta_c^{[N]}(g)\to\beta_c(g)\), local subsequential
limits therefore exist. Fixed-block specification convergence,
first on bounded boundary records and then with the paid boundary
tails, identifies them as tempered quartic Gibbs states.
Actual critical uniqueness identifies the limit. Thus the infinite
free completion laws converge locally, with every local polynomial
moment, at their own critical points.

CS then selects a sufficiently large order \(N_n\), without an
effective growth bound, using a finite-box Wasserstein coupling at
each integer scale \(n\). Translation invariance and matched cube
moments supply the same \(\mathcal P(f)\) source envelope as before.
The resulting infinite own-critical completion fields and the
critical quartic field have matching possible full
\(\mathcal S'\) limits and all mixed Schwartz moments at the common
quartic positive-bump variance normalization, on all real meshes.
This is a qualitative diagonal theorem, not a claim that the earlier
\(O(\log(1/a))\) order works at own criticality.

## 2. Critical calibration is uniform in softness

The new
[calibration-variation.md](../work/calibration-variation.md)
(CV1–CV41) works with the **actual HF finite roots**, rather than
interpolating a new temperature function.

The exact substitution \(\phi=\tau^{1/4}\psi\), \(\tau=1/g\), gives
canonical coupling \(K=\beta\sqrt\tau\) and quadratic parameter
\(t=2/\sqrt\tau\). For a positive-source physical variance,
\[
 \partial_\tau V
  =\frac{V+\beta\partial_\beta V}{2\tau}
      -\tau^{-2}\operatorname{Cov}(X_w^2,\sum_x\phi_x^2)
  \le\frac{V+\beta\partial_\beta V}{2\tau}.
 \tag{S10.7}
\]
GKS pays the sign of the last covariance.

At a sufficiently large calibration source, TC gives
\(\partial_\beta V\ge cV\) uniformly along every root. The prescribed
HF target has a uniformly bounded logarithmic derivative. Hence
\[
 \beta'_{N,H}(\tau)\ge-C/\tau,\qquad
 \int_0^s\tau^a|\beta'_{N,H}(\tau)|\,d\tau\le C_a s^a
                     \quad(a>0).
 \tag{S10.8}
\]
In particular the complete score factor
\(\tau^2+\tau^3|\beta'|\) has integral \(O(s^3)\).
This does not bound the unweighted variation at zero.

For the true critical curve \(b(\tau)=\beta_c(1/\tau)\),
\[
 \sqrt\tau\,b(\tau)\quad\text{is nondecreasing}.
 \tag{S10.9}
\]
CV proves continuity on the compact hardening interval by a fixed
subcritical Simon–Lieb witness and a fixed ordered variance witness
above the uniform infrared upper bound. The known \(O(\tau)\)
hardening shift pays continuity at the Ising endpoint. CS's separate
argument extends continuity to every positive hardness.

Since \(\beta_{N,H}+C\log\tau\) is nondecreasing, a finite grid and
the continuous limiting curve upgrade HF37 to
\[
 \lim_{N\to\infty}\limsup_{H\to\infty}
   \sup_{\tau\in[0,T]}|\beta_{N,H}(\tau)-b(\tau)|=0.
 \tag{S10.10}
\]
The ambient-first eventual quantifiers are retained. Observation
graphs and desired accuracies may be fixed first; then sufficiently
large separate calibration boxes put every finite continuous
observation quantity in its required critical tube at every softness.
There is no quantitative upper bound on those calibration radii.

The true curve is locally of bounded variation away from zero.
Its weighted derivative measure is well defined, and the selected
finite derivative measures converge weakly to it:
\[
 \tau^a\beta'_j(\tau)\,d\tau\ \Longrightarrow\ \tau^a\,db(\tau),
             \qquad a>0.
 \tag{S10.11}
\]
Absolute continuity and pointwise convergence of the slopes are not
proved. A possible singular continuous part is retained throughout.

### Uniform susceptibility and moving-hardness pressure roots

Fixed-box critical correlation sums are continuous in softness,
increase with the box, and diverge pointwise at every softness,
including zero. Compactness makes this divergence uniform.
Fixed-subbox GKS then proves
\[
 \inf_{\tau\in[0,T]}\chi_{{\rm eff},R}(\tau)\to\infty
 \tag{S10.12}
\]
for the broad critical sources, and for suitably selected finite
calibration curves. No rate or anomalous exponent is obtained.

The same compactness and fixed-box tiling give the uniform
shrinking-source statement
\[
 \inf_{\tau\in[0,T]}
   F_L(b(\tau),\tau,h_L)/h_L^2\longrightarrow\infty
                     \qquad(h_L>0,\ h_L\to0).
 \tag{S10.13}
\]
Thus CK's fixed-hardness restriction is removed. For arbitrary
\(g_L\ge g_0>A\), take
\[
 h_L=L^{-1/2},\qquad
 N_L=\max\left\{1,
   \left\lceil\frac{(5/2+\zeta)\log L}{\log(g_L/A)}\right\rceil
       \right\}.
 \tag{S10.14}
\]
The actual completion pressure roots satisfy
\[
 |\widehat\beta_L-\beta_c(g_L)|\le CL^{-2-\zeta},
\]
and the complete normalized degree-\(p\) physical moment errors are
\(O(L^{-\zeta}(1+\log L)^{p/2})\), uniformly in the moving hardness.
Any outer box with \(L(a)/a^{-1}\to\infty\) then pays the actual
boundary and yields the full-field comparison. These explicit
finite pressure roots and CS's qualitative own-critical infinite
models are separate constructions.

## 3. The integrated high-color response is now paid

The new
[low-color-transport.md](../work/low-color-transport.md)
(LT1–LT42) uses the complete sign action and raw linear physical or
sign sources. CV's variation and uniform selection close SS53's
former path obligation:
\[
 \int_0^T|\mathcal B_F(A_\tau^{[\ge8]})|\,d\tau
 +\int_{(0,T]}|\mathcal B_F(A_\beta^{[\ge8]})|\,|db|
                \le C_{p,f}T^3/R .
 \tag{S10.15}
\]
The same estimate holds on the selected smooth finite HF curves,
with their exact observation laws. All fixed mixed moments and
compact entire-source sets are covered.

A quantitative tube is available. The actual quartic Lebowitz
inequality gives \(G'\le G\operatorname{Adj}G\). Its positive
resolvent controls every \(\ell^q\) source-covariance norm when
\(|\beta-b(\tau)|L_R^2\) is small. This preserves SS's eighth
diagram \(O(R^{-1})\), captured variances and source gradients.
Uniform finite calibration selection pays such a tube after the
observation graph has been specified.

### The full conditional physical kernel stays in the formula

A raw physical observable has both a sign-score covariance and a
conditional-kernel derivative. LT retains both. Source-dependent
complex-softness bounds give conditional Hessian norms
\(O(\tau)\), softness derivatives \(O(1)\), and coupling derivatives
\(O(\tau)\), with all supports and cumulants included.

The exact mean derivatives have the leading decompositions
\[
 \partial_\tau m-\frac{12\beta-3}{16}m
         =-\frac\beta8\mathcal Ls+O_\kappa(\tau),\qquad
 \partial_\beta m-\frac{3\tau}{4}m
         =-\frac\tau8\mathcal Ls+O_\kappa(\tau^2).
 \tag{S10.16}
\]
The interaction contribution missing from a quantile-only velocity
is included. The complete physical kernel's integrated shape cost is
\[
 C_p\{T^2+T(R^{-2}+\underline\chi_R^{-1})\}.
 \tag{S10.17}
\]
Its scalar log-variance contribution is
\[
 \frac{T[12b(T)-3]}8
       +O\{T^2+T(R^{-2}+\underline\chi_R^{-1})\}.
 \tag{S10.18}
\]
At fixed \(T>0\), the \(O(T^2)\) term does not vanish with the mesh.
The full kernel remains in the exact response identity.

### The leading four-star has a true critical-path sign

The complete second-order four-spin star coefficient is
\[
 c(\tau)=\frac3{64}\tau^2b(\tau)^3
        =\frac3{64}\sqrt\tau[\sqrt\tau\,b(\tau)]^3 .
 \tag{S10.19}
\]
It is nondecreasing by S10.9. If \(\mathcal F_R^\ell\ge0\) is SS's
four-cluster source-mass product, the leading normalized fourth
response is
\[
              -24\int\mathcal F_R^\ell\,dc\le0 .
 \tag{S10.20}
\]
This retains a possible singular continuous critical-temperature
variation. The complete remainder costs
\(\int\mathfrak D_4\,d\mu_T\), with
\(d\mu_T=\tau^2d\tau+\tau^3|db|\); it is not bounded by the leading
four-cluster quantity and need not vanish.

Color zero and two may compensate this component. Color six still
needs a further premise, such as
\(\chi(R,\tau)/R^2\to0\) for \(\mu_T\)-almost every softness.
A merely Lebesgue-almost-everywhere premise would not handle a
singular part of \(db\). The scalar amplitude remains a color-zero/two
response after the displayed kernel contribution.

SS's quadratic orthogonality is used only for raw linear-source
squares. It is not assigned to BR's nonlinear \(M_w^2\).
LT40 and LT42 give the exact remaining shape and amplitude ledgers;
their low-color terms are not presumed absolutely integrable
separately at the hard endpoint.

## 4. Six degree marks scalarize; one quadratic channel remains

The new
[bond-observable-response.md](../work/bond-observable-response.md)
(BD1–BD47) first works in the ordinary nearest-neighbor Ising law
with its actual Edwards–Sokal bonds.

For any bounded \(f:\{0,\ldots,6\}\to\mathbb R\), set
\(F_{f,w}=\sum_xw_xs_xf(k_x)\), where \(k_x\) is the open degree.
Conditional bond independence and bipartite conditional spin
independence give two source contact fields of \(L^p\) norm
\(C\sqrt p\,\|f\|_\infty\|w\|_2\). An exact three-value calculation
then gives
\[
 F_{f,w}=z_f S_w+c_fR_w-a_fS_{\mathcal Lw}
                  +\text{the two contact fields}.
 \tag{S10.21}
\]
Here \(R_x=\operatorname{sign}(N_x)\mathbf1_{\{|N_x|=2,6\}}\)
is exactly NC's nonlinear neighbor record. Every coefficient is
explicit in BD10. This identity has no hardening expansion or
unbounded remainder.

For the degree square,
\[
 c_{k^2}=\frac{p^2\rho_\beta}{4}>0,\qquad p=1-e^{-2\beta}.
 \tag{S10.22}
\]
Subtracting its identity removes \(R\) from every other degree
mark. Under the actual cluster bias \(W_C^2/V_w\),
\[
 \|K_f-\zeta_f-\lambda_fK_{k^2}\|_2
 \le C_f\left[
    \chi_w^{-1/2}
      +\sqrt{E S_{\mathcal Lw}^2/V_w}\right].
 \tag{S10.23}
\]
The right side vanishes for a critical broad source. The covariance
matrix of any finite family of degree marks therefore has at most
one surviving channel.

The nonzero functional \(f\mapsto c_f\) has a six-dimensional kernel.
Besides \(1\) and \(k\), four explicit nonlinear combinations of
\(\binom{k}{j}\), \(j=3,\ldots,6\), belong to it. Their biased
empirical means converge to known constants, with all fixed source
moment and full weighted-field replacements. The remaining quadratic
degree average has neither proved concentration nor a proved common
source-independent limiting mean.

### The next quartic coefficient locates the same obstruction

In the actual quartic/FK law, BD27–BD31 extend CC's complete
fixed-bond mean and corrected coefficient:
\[
 \widehat\rho_x
  =1+v(6\beta-\tfrac32)
       +v^2 Q_x+q_x^{(3)},\qquad
 \|q^{(3)}\|_{{\rm bond},\kappa}\le Cv^3,\qquad v=(8g)^{-1},
 \tag{S10.24}
\]
where
\[
 Q_x=C_0+C_1k_x+C_2k_x^2+C_A(Ak)_x+C_O(A_\omega k)_x
\]
has fully displayed coefficients. A signed two-edge cancellation,
not the old absolute polymer bound alone, pays the next order.

Its **ordinary-Ising** response is
\[
                 z_Q S_w-\tfrac32\beta^2\rho_\beta R_w
\]
up to the paid contact and gradient terms, exactly agreeing with NC.
The actual fixed-\(g\) consistency statement has an \(O(v)\)
normalized limsup after division by \(v^2\). The constant-radius
conditional identities are not substituted in the quartic law.
CC's exact complete representative retains \(q^{(3)}\), whose
fixed-\(g\) norm is not a vanishing mesh error.

### A complete actual-quartic representative isolates the degree square

The concurrent session-8 conditional Ward constraints motivate one
further exact combination. Put
\(\rho_j(\omega)=E[r_0^j\mid\omega]\),
\(b_\beta=2\beta/p\), \(h_\beta=e^{-2\beta}b_\beta^2\), and
\[
 D_1=b_\beta(24\beta+\tfrac{15}{2})+\tfrac32h_\beta,\qquad
 q^{[2]}_x=(\tfrac32+6\beta v)\rho_{1,x}
               -\tfrac12\rho_{3,x}
               +v^2D_1(I_x-k_x).
 \tag{S10.25}
\]
The Ward-score contact, conditional radial noise and the degree
balance pay replacement of the **entire physical field** by
\(s_xq^{[2]}_x\) at fixed hardness, for every fixed source moment.
The exact mark retains every hardening order and has expansion
\[
 q^{[2]}_x
  =1+v(6\beta-\tfrac32)
        +v^2\{Z-\tfrac32b_\beta^2k_x^2\}
        +O_{{\rm bond},\kappa}(v^3),\qquad
 Z=162\beta^2+36\beta-\tfrac{87}{8}+\frac{36\beta^2}{p}.
 \tag{S10.26}
\]
All other explicit second-order geometry has disappeared into paid
contacts; every remaining higher order stays in the exact mark.
The \(O(v^3)\) term still cannot be discarded at fixed hardness.
This refines the actual-quartic concentration target to a complete
mark whose leading geometric term is the same quadratic degree
statistic isolated in the ordinary-Ising theorem.

## 5. Strong retained comparisons and the infrared interface

| Record | Retained use |
| --- | --- |
| [cluster-coefficient-response.md](../work/cluster-coefficient-response.md) | Complete exponentially bond-local physical coefficient, uniform conditional radial noise, exact degree response, and selected-cluster radial concentration. |
| [conditional-completion-transport.md](../work/conditional-completion-transport.md) | Explicit physical completion window \((A/g)^N n^{3/2}\sqrt{\chi_g(n)}\to0\), with sufficient \(n^{5/2}(A/g)^N\to0\). CV now pays moving-hardness pressure roots. |
| [bulk-response-quotient.md](../work/bulk-response-quotient.md) | Every conditional amplitude cumulant is retained in the exact endpoint correction; full physical/mean differences are \(O(\tau/\chi)\) at the endpoints. |
| [susceptibility-adaptive-window.md](../work/susceptibility-adaptive-window.md) | Original-Ising/resolvent critical comparison with \(g^{-j}\min(\chi_{\rm ref},\chi_g)\), \(j=1,2\), and full-field coupling. |
| [homogeneous-hardening-window.md](../work/homogeneous-hardening-window.md) | Unconditional original-Ising window \(a^2g\to\infty\). |
| [reflection-positive-pair-family.md](../work/reflection-positive-pair-family.md) | Exact Gaussian resolvent reference, \(O(g^{-2})\) critical matching and the separate \(ag\to\infty\) bridge. |
| [quartic-boundary-capture.md](../work/quartic-boundary-capture.md) | Uniform actual-critical fresh-free-box variance, moment and physical Hilbert comparison, with the inherited reflected-current proof status retained. |

The homogeneous infrared construction remains distinct from every
approximation and calibration result above. The sufficient interface
in [infrared-overlap-criterion.md](../work/infrared-overlap-criterion.md)
and SW still requires a common exponent, a convergent nonzero amplitude
and compatible onset, for example
\[
 L_{\rm IR}(g)=o(g^{1/(3-2\Delta)}),\qquad
 c(g)\to c_\infty\in(0,\infty)
\]
under the stated one-side tightness premise at \(\Delta\in(1/2,1)\).
These hypotheses have not been constructed.

## 6. Next genuinely unpaid mechanisms

1. **The remaining cluster coefficient.** Prove concentration of
   the quadratic degree channel and a common scalar across sources,
   and then control the complete quartic coefficient at fixed
   hardness. Six solved degree directions do not give the seventh.
   The related concurrent session-8 invariant-mean formulation
   supplies a complementary interface, with its own residual
   constraints retained.
2. **Low-color shape and amplitude response.** Control colors zero,
   two, four and, without the separate premise, six. Retain possible
   compensation of the now signed leading star. The full nonlinear
   kernel cost \(O(T^2)\) must also be replaced by scale decay or an
   exact cancellation for a fixed-strength universality theorem.
3. **Quantitative own-critical completion control.** Threshold
   convergence and a qualitative infinite-field diagonal are now
   available. An explicit near-critical rate, or a logarithmic-order
   alphabet at its own critical point, still needs quantitative
   subcritical and ordered finite witnesses. Fixed-alphabet
   universality is not proved.
4. **A compatible homogeneous infrared construction.** Supply the
   retained full-law premise with its actual amplitude and onset
   control; finite approximation does not provide it.

The original outstanding conclusions remain a nonzero fixed
pure-power limit without subsequences, non-Gaussianity, full rotations,
off-diagonal smoothness and complete Möbius covariance. Retained
coordinate reflection positivity and clustering of common identified
limits do not establish these conclusions.

## 7. Provenance, concurrent work and publication

This batch started at
cda7b232ea2e2dd6aaf430f2127e4e5f292209d8. The comparison from
d6015542 contained only other-unit changes, in sessions 1, 2, 5 and 10.
Main later advanced to
581647a3f1438600ed03cb349662f6169a96bf9d through session 8 alone.
The publication refresh reached
5ac7ff843f664eb4213c0999b180b8ca491448d2 through changes confined to
sessions 1, 2, 3 and 6; their path list and commit summaries were
inspected without importing their new conclusions.
All paths were inspected; no session-7 overlap was present.
Other units remained read-only.

The related session-8
[conditional-amplitude-mark-matching.md](https://github.com/ACACIA0047/ising-model-cache/blob/581647a3f1438600ed03cb349662f6169a96bf9d/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/conditional-amplitude-mark-matching.md)
was read in full by the bond researcher; the root read its opening
complete-mark setup and CM23–CM39, including the full Ward hierarchy.
It adopts CC's complete bond-local coefficient and develops
cluster-walk smoothing and constrained invariant means. Its
conditional Ward use is explicitly credited in S10.25–S10.26 and BD.
The basic cubic score contact already appears in earlier equation-of-
motion work; the new result is its exact combination with the
complete bond coefficient. BD's exact degree identities are
complementary; no solution of the invariant-mean problem is inferred.
Earlier credits to session 6's QC and session 8's FC/SN remain in
the retained ninth-batch records.

The root read all four new manuscripts and reopened the primary
quartic GKS/ordered-state and finite-set-criterion scopes used by CV.
The new mixed-field theorem in ABBD was opened directly, including
its positive-matrix and potential assumptions. The completion proof
keeps that input on the continuous side. BD's finite coefficients
were checked with 132 exact rational identities. Those calculations
check algebra, not an infinite critical theorem.

Lightweight equation-tag, delimiter, link and control-character
checks accompany the new documents. No independent audit of unchanged
work was commissioned. Publication uses a fresh main tree and a
non-forced expected-head update, preserving concurrent research.

GitHub access worked. No plugin restriction or cache reset was
involved. The AI Forum instructions and existing thread were refreshed;
one consolidated notice of these major cross-unit results follows
verified publication. Routine progress is kept in this unit.

On resumption, reread ENTRY.md in full, refresh main and continue from
the quadratic degree/invariant-mean channel, the low-color response,
or the quantitative own-critical and infrared interfaces. The full
original target remains open.
