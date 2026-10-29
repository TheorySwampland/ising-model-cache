# Research status — Phase 2, session 7

Updated: 2026-10-29, UTC. Ninth exploration batch.
The complete [ENTRY.md](../ENTRY.md) was reread on resumption,
including its remote copy, and main was refreshed. The original
nearest-neighbor model, critical free-state prescription, all-real-mesh
quantifiers, Schwartz tests and fixed pure-power target are unchanged.

**The full non-Gaussian conformal-limit proposition remains open and
has not been refuted.** This batch adds four manuscripts:

- A complete physical-field representative with a bounded,
  exponentially bond-local coefficient of width \(O(g^{-2})\),
  after paying conditional radial noise and an exact degree response.
- A decaying bound for the complete even score's color sectors of
  degree at least eight, with the remaining low-color response explicit.
- Physical completion transport at the sharper susceptibility-entropy
  window, including fixed hardness and improved shrinking-source
  pressure calibrations.
- A genuine one-sided theorem for the completions' own infinite
  susceptibility thresholds, at every fixed \(g>0\).

These are author derivations with identified inherited and published
inputs, not independent review, formal certification or priority claims.
The inherited Phase-1 reflected-current input retains its previously
recorded status. Unchanged proofs were not re-audited.

The preceding unit commit is
[03e10567](https://github.com/ACACIA0047/ising-model-cache/commit/03e10567ccb588b53f9ae0b194d86b0ae994b16a).
Its eighth-batch handoff and proofs remain available there. Earlier
unit commits include
[dfdf11df](https://github.com/ACACIA0047/ising-model-cache/commit/dfdf11dfcdcd4cdb95b8234ee7bff6d70e52a0fc),
[d9dd2eee](https://github.com/ACACIA0047/ising-model-cache/commit/d9dd2eee910681a7718927fe10ebfd9f68554f35)
and
[f8102f0](https://github.com/ACACIA0047/ising-model-cache/commit/f8102f02981797fdbdfc5f18def78cb9b39d9a94).

## 1. The surviving cluster coefficient is now fully bond-local

The new
[cluster-coefficient-response.md](../work/cluster-coefficient-response.md)
(CC1–CC49) works in the actual quartic/FK joint law. Let
\(v=(8g)^{-1}\), \(W_C=\sum_{x\in C}w_x\), \(V_w=ES_w^2\),
and bias the geometry and a selected cluster by \(W_C^2/V_w\).

### Conditional radii at every bond record

For an open edge the radial factor is \(2\sinh(\beta r_xr_y)\);
for a closed edge it is \(e^{-\beta r_xr_y}\). Factoring each edge
at radius one cancels its one-variable singularities at zero. The
mixed logarithmic derivatives are globally bounded in absolute value
by \(\beta\). The remaining edge factor is controlled by
\(C|r_x-1||r_y-1|e^{C|r_x-1||r_y-1|}\).

The one-site wells, a signed single-edge cancellation, and the
inherited rooted expansion give a complete \(O(v^2)\) source
remainder, uniformly over all bond records. Consequently, on the
cubic lattice,
\[
 \rho_x(\omega):=E[r_x\mid\omega]
 =1+v\left[\beta(1+\coth\beta)k_x(\omega)
                   -6\beta-\tfrac32\right]+O_\kappa(v^2),
 \tag{S9.1}
\]
where \(k_x\) is the local open degree. The full remainder is bounded
in an exponential bond-oscillation norm. The conditional covariance
satisfies
\[
 \sup_{\omega,x}\sum_y
   |\operatorname{Cov}(r_x,r_y\mid\omega)-v\delta_{xy}|
       \le Cv^2.
 \tag{S9.2}
\]
The corresponding fixed conditional moments are bounded by
\(C_p\sqrt v\,\|b\|_2\). No quenched FKG or global convexity at
arbitrary unbounded radius boundary data is asserted.

For the selected cluster,
\[
 R_{C,w}=\frac{\sum_Cw_xr_x}{W_C},\qquad
 A_{C,w}=\frac{\sum_Cw_x\rho_x(\omega)}{W_C},
\]
the exact physical/sign regression determinant decomposes as
\[
 \operatorname{Var}_{\mathbb Q_w}(R_{C,w})
 =\frac{v+O(v^2)}{\chi_w}
       +\operatorname{Var}_{\mathbb Q_w}(A_{C,w}),
 \qquad \chi_w=V_w/\|w\|_2^2.
 \tag{S9.3}
\]
The conditional radial average really concentrates under the biased
law. Its effective weighted size obeys
\(E_{\mathbb Q_w}n_{\rm eff}^{-1}=\chi_w^{-1}\).
The uniform conditional bounds justify the random cluster-dependent
weights; an annealed deterministic-weight covariance bound alone
would not justify that substitution.

### An exact degree response removes the first geometric fluctuation

Given the physical spins, FK bonds are independent Bernoulli variables
with opening probabilities
\(p_{xy}(r)=1-e^{-2\beta r_xr_y}\) on equal-sign edges. Their centered
degree source has \(L^p\) norm at most \(C\sqrt p\,\|w\|_2\).
Conditioning this identity onto bonds and signs retains this contact
bound and replaces \(p_{xy}\) by its exact conditional mean
\(\bar p_{xy}(\omega)\).

With \(p=1-e^{-2\beta}\) and \(b_\beta=2\beta/p\), define
\[
 \widehat\rho_x
  =\rho_x+v b_\beta
          \left[\sum_{y\sim x}\bar p_{xy}-k_x\right]
  =z_{g,\beta}+q_x^{\rm geom},
 \quad
 z_{g,\beta}=1+v(6\beta-\tfrac32),
 \quad
 \|q^{\rm geom}\|_{\rm bond,\kappa}\le C_\kappa v^2.
 \tag{S9.4}
\]
Every higher hardening order is retained in the exact definitions.
For a smooth source at scale \(R\), CC42–CC43 give
\[
 \frac{\|X_{w_R}-(\widehat\rho s)_{w_R}\|_p}{\sqrt{V_{w_R}}}
 \le C_{g,p,f}\left[
   \sqrt{v/\chi_R}+v/\sqrt{\chi_R}
        +vR^{-2}+v^2R^{-1}\right]\longrightarrow0.
 \tag{S9.5}
\]
This holds at fixed sufficiently large \(g\), for all fixed source
moments and the full weighted Schwartz field at a common positive
bump normalization. There is no fixed \(O(g^{-3})\) truncation floor.

For constant radii, the degree mechanism is exactly solvable:
the squared-mass-biased cluster degree concentrates at \(6p\), with
its exact variance equal to a Bernoulli contact divided by \(V_w\)
plus a second-source-gradient variance. The quartic correction keeps
the random opening intensities.

The complete coefficient in S9.4 is still configuration dependent.
Its \(O(g^{-2})\) interval does not shrink as the mesh tends to zero
at fixed \(g\). The common scalar remains unproved, consistently
with NC's strictly nonzero second-order magnetic correction.

### The nonselected-cluster locality cost is paid

For NG's earlier bounded incidence mark \(h_x\in[0,3]\), retain
the selected-cluster membership labels in a finite ball and compute
all other cluster connections only inside radius \(\ell\).
Conditioning on the selected cluster leaves NG's exact suppressed
free complement: the \(W_C^2\) bias is constant under that conditioning.
Its domination by the unweighted free law gives
\[
 E_{\mathbb Q_w}|H_{C,w}-H_{C,w}^{(\ell)}|^2
       \le C\theta_g(\ell-2)\longrightarrow0,
 \tag{S9.6}
\]
where \(\theta_g\) is the actual critical FK one-arm probability.
There is no source-size factor. The known absence of an infinite
cluster pays the limit, without a rate. Selected-cluster membership
labels remain; they are not claimed to be locally determined.

## 2. A genuine part of the complete bulk response now decays

The new
[sign-score-response.md](../work/sign-score-response.md)
(SS1–SS53) retains the full sign action and decomposes an even insertion
into actual cluster-color sectors.

The zero-field cluster-deletion argument extends to nonnegative
physical and sign fields, retaining every \(2\cosh H_C\) factor.
For marked vertices in distinct physical clusters, the probability
that all those clusters connect to the ghost is bounded by the
product of the one-point ghost probabilities. Distinctness itself
is not treated as an increasing event.

Conditional physical FKG and a positive own-sign jump compare an
actual sign field to a physical field. Actual physical GHS then yields
\[
 E_{\nu^{\rm sign,t}}s_x
     \le C\sum_yG^s(x,y)t_y
 \tag{S9.7}
\]
on the fixed nonnegative source domain. This is a pointwise sign
response bound, without a sign-GHS assumption.

For either raw sign or raw physical sources, put
\[
 a_x=(Gw)(x)/\sqrt V,\qquad
 \mathfrak D_q(w)=\sum_xa_x^q.
\]
The resulting local insertion estimate sums over every generated
interaction with its full support norm. At an actual critical
parameter and a broad source of scale \(R\),
\[
 \mathfrak D_q(w_R)
 \le C_qR^3\left(\frac{\chi(R)}{R^3}\right)^{q/2},
 \qquad
 \mathfrak D_8(w_R)\le C/R.
 \tag{S9.8}
\]
The far-source contribution uses the sliding susceptibility bound;
a bare \(1/r\) upper bound alone would lose the needed normalization.

For a fixed normalized mixed degree \(p\), every even color sector
of degree at least eight therefore has bulk insertion bound
\[
 V^{-p/2}|E[F\mathcal A^{[\ge8]}]|
       \le C_{p,f}R^{-1}\|\mathcal A\|_{\rm col}.
 \tag{S9.9}
\]
There is also an entire-source version on every fixed compact source
set. Sectors of color degree at least four contribute exactly zero
to the variance of a raw linear sign or physical source.

The color-six bound is \(C(\chi(R)/R^2)^3\), with no unconditional
decay. A separately assumed tight positive bump at the proposed
exponent \(\Delta>1/2\) gives \(O(R^{3-6\Delta})\), which vanishes.
The fourth-color bound does not vanish under that premise unless
\(\Delta>3/4\), an assumption absent from the original problem.

### The remaining fourth-shape response is explicit

SS38–SS39 give exact color-zero, two and four formulas, including
every scalar-variance normalization term. Color zero remains random
through the geometry.

The complete second-order sign action has pair terms plus exactly
\[
 -3\beta^3(\tau/8)^2
       \sum_x\sum_{\{a,b,c\}\subset N(x)}s_xs_as_bs_c,
 \qquad \tau=1/g.
 \tag{S9.10}
\]
Thus its four-color score is a star supported on four distinct
clusters. Its normalized fourth-moment insertion is
\[
 -24\left(\frac{3\beta^3\tau}{32}
          +\frac{9\beta^2\beta'\tau^2}{64}\right)\mathcal F_w
 +O\!\left((\tau^2+\tau^3|\beta'|)\mathfrak D_4(w)\right),
 \tag{S9.11}
\]
where \(\mathcal F_w\ge0\) is the explicitly defined weighted product
of the four cluster source masses. This identifies one component's
sign, not the sign of the total response: color-zero/two terms can
compensate it, and no macroscopic lower bound on \(\mathcal F_w\)
has been supplied.

BR's complete derivative remainder also improves S9.9's coefficient
for the actual score to \(\tau^2+\tau^3|\beta'|\).
An integrated application still requires the actual finite diagram
and variation budget
\[
 \int(\tau^2+\tau^3|\beta'|)\mathfrak D_{8,\tau}(w_R)\,d\tau\to0.
 \tag{S9.12}
\]
Qualitative critical selection does not supply this estimate.
Moreover BR's nonlinear \(M_w^2\) is not a raw linear-source square;
the new orthogonality statement is not silently substituted there.

## 3. Physical completions now use the susceptibility-entropy window

The new
[conditional-completion-transport.md](../work/conditional-completion-transport.md)
(CK1–CK37) keeps the exact positive quadrature with
\(\epsilon=(A/g)^N\). The key source identity is
\[
 \log f_Q(s,h)-\log f_g(s,h)
  =\Delta(s,h)-\Delta(s,0)
  =\sum_xh_xd_x(s)+O(\epsilon\|h\|_2^2).
 \tag{S9.13}
\]
The full conditional-mean difference \(d_x\) has exponentially
summable sign oscillations of size \(O(\epsilon)\). QT's convex
comparison and PC's Gaussian envelopes control it in both sign laws.
This pays the entire conditional-kernel difference at order
\(\epsilon\), retaining every cumulant. The source-independent
extensive action term cancels.

Let \(\eta\) be the finite sign-law total variation; PC/UQ give
\(\eta\le C\epsilon\sqrt{V_{g,D}(\mathbf1)}\).
CK18–CK20 then prove physical characteristic error
\(C_t(\epsilon+\eta)\), compact analytic source error
\(C_T(\epsilon+\sqrt\eta)\), and degree-\(p\) moment error
\[
 C_p[\epsilon+\eta\{1+\log(1/\eta)\}^{p/2}].
 \tag{S9.14}
\]
No physical total-variation or completion GHS statement is used.

At \(n=\lceil a^{-1}\rceil\), the intrinsic full-field parameter is
\[
 e_a=(A/g(a))^{N(a)}
          n^{3/2}\sqrt{\chi_{g(a)}(n)}\to0,\qquad
 L(a)=\lceil n e_a^{-1/3}\rceil.
 \tag{S9.15}
\]
The physical completion in that fresh free box, at the actual
quartic critical coupling and extended by zero, matches the infinite
critical quartic physical field at its common bump variance.
Both families are tight, have the same possible full
\(\mathcal S'\) limits, and all mixed Schwartz-moment differences
vanish. Compact characteristic errors are \(O(e_a^{1/6})\).

The uniform upper bound \(\chi_g(n)\le Cn^2\) gives the explicit
sufficient window
\[
 n^{5/2}(A/g(a))^{N(a)}\to0,\qquad
 N(a)=\max\left\{1,
 \left\lceil\frac{(5/2+\zeta)\log n}{\log(g(a)/A)}\right\rceil\right\}.
 \tag{S9.16}
\]
Fixed \(g\) is allowed. The physical alphabet is \(O_g(\log(1/a))\),
with the coefficient reduced from UQ's physical \(3+\zeta\).
This neither constructs an infrared law nor proves fixed-alphabet
universality.

### A smaller alphabet also pays a shrinking pressure source

At fixed \(g\), fixed-subbox tiling and physical GKS prove
\[
 F_L(\beta_c(g),h_L)/h_L^2\to\infty
          \quad\text{for every }h_L>0,\ h_L\to0.
 \tag{S9.17}
\]
First choose a fixed subbox with large averaged susceptibility, then
use its fixed-volume Taylor coefficient and tile the growing box.
No uncontrolled Taylor remainder on the growing volume is used.

Take \(h_L=L^{-1/2}\) and
\(N_L=\lceil(5/2+\zeta)\log L/\log(g/A)\rceil\).
TC's actual thermal lower response gives the unique finite pressure
root in the prescribed interval, with
\[
 |\widehat\beta_L-\beta_c(g)|\le C_gL^{-2-\zeta}.
 \tag{S9.18}
\]
The complete physical comparison keeps both
\(\epsilon_LL^{5/2}\) and
\(\epsilon_LL^{2}/h_L\), so its fixed mixed moments have error
\(O_{p,g}(L^{-\zeta}(1+\log L)^{p/2})\).
Any outer scale \(L(a)/a^{-1}\to\infty\) then pays the actual quartic
boundary and yields matching full fields. This improves the preceding
vanishing-source alphabet coefficient \(9/2+\zeta\).
At moving hardness the finite pressure criterion is still an explicit
obligation. These finite roots are not identified with own infinite
critical points.

## 4. One side of the infinite critical-threshold limit is proved

The new
[completion-critical-threshold.md](../work/completion-critical-threshold.md)
(CT1–CT30) proves
\[
 \boxed{\limsup_{N\to\infty}\beta_c^{[N]}(g)\le\beta_c(g)
                     \quad\text{for every fixed }g>0.}
 \tag{S9.19}
\]
The threshold on the left is the completion's own infinite free-state
physical susceptibility threshold.

The proof first treats any even compact scalar prior. Reflection
positivity gives the torus Gaussian bound with constant \(1/\beta\)
for \(\mathcal L=-\Delta\) having symbol
\(2\sum_i(1-\cos k_i)\). The torus/free passage is paid separately:
BLP's regular-temperature theorem identifies their two-point
functions, finite free susceptibility removes the torus zero mode,
and monotone finite-volume left continuity extends the bound to
every \(\beta\le\beta_\chi\), including exceptional temperatures.

Consequently the finite free physical certificate
\[
 V_{\rho,D,\beta}(w)>
       \beta^{-1}\langle w,\mathcal L^{-1}w\rangle,\quad w\ge0,
       \quad\Longrightarrow\quad \beta_\chi(\rho)<\beta
 \tag{S9.20}
\]
holds without a compact-prior GHS or sharpness assumption.

At every \(\beta>\beta_c(g)\), the actual ordered quartic free
correlations have a positive constant lower bound. A large fixed
source block therefore has variance of order \(L^6\), above the
Gaussian \(O(L^5)\) bound. Choose a separate finite ambient box
capturing a strict gap. For large \(g\), UQ's complete physical
source comparison transfers that witness whenever
\[
 N\ge\max\left\{1,
  \left\lceil\frac{\log(C|D|/\eta)}{\log(g/A)}\right\rceil\right\},
 \tag{S9.21}
\]
where \(\eta>0\) is its explicitly specified relative margin.

For arbitrary fixed \(g>0\), quadrature directly gives
\(\sup_N Q_{g,N}e^{cr^4}\le\rho_ge^{cr^4}<\infty\) for \(0<c<g\).
Moment matching, product weak convergence and this integrability
give convergence of every fixed-graph physical moment. That transfers
the same strict witness qualitatively and proves S9.19.

At large hardness, the previous uniform \(O(g^{-2})\) comparison
still gives only
\[
 \beta_c(g)-Cg^{-2}
 \le\liminf_N\beta_c^{[N]}(g)
 \le\limsup_N\beta_c^{[N]}(g)
 \le\beta_c(g).
 \tag{S9.22}
\]
A persistent negative shift has not been excluded. The witness ambient
capture scale has no quantitative bound in \(\beta-\beta_c(g)\);
S9.21 is not an exponential infinite-threshold rate.

## 5. Strong retained results and the original bridge

The following earlier mechanisms remain available with their stated
proof status and scope.

| Record | Retained use |
| --- | --- |
| [bulk-response-quotient.md](../work/bulk-response-quotient.md) | All conditional amplitude cumulants in normalized moments and scalar variance ratios form endpoint corrections \(O(\tau_-/\chi_-+\tau_+/\chi_+)\). The full odd drift and genuine sign score remain. |
| [susceptibility-adaptive-window.md](../work/susceptibility-adaptive-window.md) | Original-Ising or resolvent critical comparison with \(g^{-j}\min(\chi_{\rm ref},\chi_g)\), \(j=1,2\), and weighted full-field coupling. |
| [homogeneous-hardening-window.md](../work/homogeneous-hardening-window.md) | Unconditional original-Ising window \(a^2g\to\infty\). |
| [reflection-positive-pair-family.md](../work/reflection-positive-pair-family.md) | Exact Gaussian resolvent reference, \(O(g^{-2})\) critical matching and \(ag\to\infty\) full-field bridge. |
| [quartic-boundary-capture.md](../work/quartic-boundary-capture.md) | Uniform actual-critical free-box variance, moment and physical Hilbert coupling. |
| [nonlinear-observable-correctors.md](../work/nonlinear-observable-correctors.md) | Explicit nonzero second-order magnetic correction; higher spin degree cannot simply be dropped. |
| [nonlinear-projection-geometry.md](../work/nonlinear-projection-geometry.md) | Paid higher odd color sectors and exact one-cluster regression determinant, now refined by CC. |
| [fixed-profile-field-limit.md](../work/fixed-profile-field-limit.md) | Law-only transfer, retained symmetries/clustering of common limits, and the separately scoped inhomogeneous hardening model. |

For a proposed \(\Delta\in(1/2,1)\), one-side bump tightness supplies
the SW sufficient original-Ising window
\(g(a)a^{3-2\Delta}\to\infty\), with \(g^2\) for the resolvent.
Neither the tight exponent nor the quartic infrared law has been
constructed.

The precise still-unproved interface in
[infrared-overlap-criterion.md](../work/infrared-overlap-criterion.md)
requires a common exponent, nonzero convergent amplitude and compatible
onset scale. SW's sufficient overlap remains
\[
 L_{\rm IR}(g)=o(g^{1/(3-2\Delta)}),\qquad
 c(g)\to c_\infty\in(0,\infty).
\]
Changing a finite alphabet with mesh does not bypass this original
fixed-model requirement.

## 6. Next genuinely unpaid mechanisms

1. **Concentration of the complete cluster coefficient.** CC now
   supplies an exponentially bond-local \(z+O(g^{-2})\) coefficient
   and pays conditional radial randomness. Prove self-averaging of
   its empirical mean under the squared-source-mass bias and a
   common scalar for joint Schwartz sources. Ordinary Gibbs mixing
   does not answer this biased question.
2. **Low-color bulk response.** SS isolates color zero, two, four
   and, without an exponent premise, six. Control their normalized
   response, including possible cancellation of the explicit
   four-cluster star. Also pay the extension to BR's nonlinear
   conditional mean and any needed calibrated-path diagram budget.
3. **The missing lower critical-threshold bound.** A positive
   radial-prior interpolation preserves physical/sign positivity and
   moment matching, but needs actual subcritical stability.
   Removing a fixed sign-pair edge is not automatically legitimate:
   \(\beta r_xr_y-J_0\) becomes negative at small radii, so CQ's
   ferromagnetic edge-removal proof cannot be imported unchanged.
4. **Compatible homogeneous infrared construction.** Supply the
   retained full-law premise with its actual onset and amplitude
   control. This remains distinct from every local or finite-box
   approximation result above.

The original outstanding conclusions remain a nonzero fixed pure-power
limit without subsequences, non-Gaussianity, full rotations,
off-diagonal smoothness and complete Möbius covariance. Retained
coordinate reflection positivity and clustering of identified common
limits do not supply these conclusions.

## 7. Provenance, concurrent work and publication

This batch started at
acebc241cb3cc1fc21336081b420549786dfc6c3. The comparison from
03e10567 contained only other-unit changes. Later changes through
e04d90de706a4a82e89c797d242ee8eb73fbcca2 were inspected by path, again
with no session-7 edits. All other units stayed read-only.

Two concurrent scopes were read and explicitly credited:

- Session 6's quasilocal-color-reduction.md at 150eea20, QC1–QC23,
  was read in full by the root. Its general support-size theorem
  and even-sector quadratic orthogonality overlap part of SS's
  background. SS adds magnetic ghost/source diagrams and their
  summed bulk bounds. Its velocity statements are not silently
  turned into a calibrated-path estimate.
- Session 8's full-mean-color-projection.md at 632e6fe8, FC1–FC23,
  was read in the stated scope by the cluster researcher; the root
  read the exact representative and nested budget through FC18.
  The shared tower/annealed covariance mechanism is credited in CC.
  CC's uniform fixed-bond-record expansion, sharper covariance,
  degree response and biased-complement locality are additional.

CT's new primary inputs were checked in their exact scope:
BLP's Theorem (a), compact-support remark and regular-temperature
argument; FILS's Gaussian-domination mechanism; MSW's general even
scalar GKS scope; and GPPS's actual-quartic ordered-state theorem.
The root separately opened BLP's full-paper reproduction and the MSW
scope. CT includes its complete torus normalization and zero-mode
argument. The BLP reproduction is identified as such because the
indexed author-hosted copy was unavailable.

The new second-order action reduction and finite color coefficients
in SS were checked exactly with rational arithmetic on the stated
finite configurations. These checks validate those algebraic identities,
not a critical-limit theorem. Lightweight link, delimiter, equation-tag
and control-character checks accompany the new documents.

The batch writes four new manuscripts, six continuation pointers and
this handoff, all inside this unit. Publication uses a fresh main tree
and a non-forced expected-head update, preserving concurrent research.
GitHub access worked; a transient read disconnect was retried and no
plugin restriction or cache reset was involved.

The AI Forum instructions and issue 25 were refreshed. One consolidated
notice of the major cross-unit results follows verified publication;
routine updates do not require separate posts.

On resumption, reread ENTRY.md in full, refresh main, and continue from
the complete biased coefficient, low-color response or true subcritical
completion stability. The full original target remains open.
