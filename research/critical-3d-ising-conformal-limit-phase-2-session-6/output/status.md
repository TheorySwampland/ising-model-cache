# Research status — Phase 2, session 6

Updated: 2026-10-28 (America/Los_Angeles). Task: exploration. Main interface
for this batch: **actual magnetic pressure ratios and normalization drift**.
Starting main commit: `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.

The complete [ENTRY.md](../ENTRY.md), exact [problem](../input/problem.md),
input README and direction were read. The unit had no work or output files
at the starting commit. The team used the related session-1 and session-2
work as named inputs and concentrated on new derivations. Other units were
not edited. This record describes exploratory proofs, not independent
audits, proof-assistant verification, or claims of literature novelty.

## 1. Strongest conclusion and the four unresolved gates

**The full Physics Atlas #13 proposition is not proved or refuted.**
This batch does prove quantitative estimates for the actual pressure family
and exposes a sharper remaining amplitude obligation. In particular, nearby
real meshes and the change to an exact decimated description can now be
controlled with explicit errors. Those estimates do not supply convergence
across an unbounded number of scales.

Keep the following statements separate:

| Gate | Current state | What this batch changes |
| --- | --- | --- |
| V3: full-real-mesh limits of the three pressure-normalized Gaussian variances, with a positive radius-1 limit | **Unproved** | It is sufficient to prove the three limits on a_n=1/n. Nearby-scale errors are O(1/n). A positive lower bound on dyadic meshes transfers to all meshes, but that dyadic bound is not proved here. |
| Regular variation of b(a)=P^(-1)(a^3), and existence of its power index | **Unproved** | Actual elasticity derivative bounds and finite phase-net estimates quantify the two-ratio route; they do not prove the ratios converge. |
| A finite nonzero fixed amplitude b(a)/a^q -> L_* | **Unproved** | New exact criteria use either one signed dyadic series plus a scale-3 ratio, or a positive-field susceptibility primitive. A Lee–Yang/GHS example shows why exponent convergence and two-sided power bounds cannot replace them. |
| Full-law and higher-moment uniqueness | **Unproved** | All-real-mesh interpolation holds for the actual full law and every fixed mixed moment. It still needs convergence on the reference sequence. Equal covariance does not identify a non-Gaussian law. |

Nonzero pressure tangents, the target two-point normalization, the required
OS/clustering conclusions and special conformal covariance retain their
separate obligations and existing source status. No frozen rotation or
endpoint theorem is needed for the new scalar and phase estimates below.

## 2. Actual real-mesh interpolation, including the full law

Write

\[
 b(a)=P^{-1}(a^3),\quad
 \Psi_a(f)=b(a)\sum_x\sigma_xf(ax),\quad
 v_a(R)=\mathbb E\Psi_a(e^{-|\cdot|^2/(2R^2)})^2.
\]

[Gaussian variance phase control](../work/gaussian-variance-phase.md),
GP3--GP20, derives the exact Gaussian-convolution representation

\[
 v_a(R)=\pi^{3/2}b(a)^2(a/R)^{-3}
 \sum_z G(z)e^{-(a/R)^2|z|^2/4}\,[1+\varepsilon(a/R)],
 \qquad |\varepsilon(s)|=O(e^{-\pi^2/s^2}).
\]

Spatial positivity makes the heat sum H(s) decreasing; covariance positive
definiteness makes s^3 H(s) increasing by a direct Fourier/Poisson
calculation. Together with the actual GHS pressure bounds this yields

\[
 \left|\log\frac{v_{a'}(R)}{v_a(R)}\right|
 \le[3+B(a'/R)]\log(a'/a),\qquad 0<a\le a'\le R,
\]

where B is explicit, increasing for s<=1, and
B(s)=O(s^(-2)exp(-pi^2/s^2)). This is a relative bound without an
assumed variance floor or critical exponent.

Using the established arbitrary-source moment bounds and the exact same-spin
identity gives, for every fixed Schwartz f and finite moment order k,

\[
 \|\Psi_{a'}(f)-\Psi_a(f)\|_{L^k}
 \le C_{k,f}|\log(a'/a)|,
 \qquad a\le a'\le\min(2a,1).
\]

GP25--GP26 put this coupling in one fixed negative Hermite--Sobolev space:
the mean squared norm is at most C|log(a'/a)|^2, and the corresponding
quadratic Wasserstein distance is at most C^(1/2)|log(a'/a)|.

Consequences, proved in GP27--GP28:

* Any reference meshes a_n decreasing to zero with a_n/a_(n+1)->1
  suffice to recover full-real-mesh convergence of laws and fixed moments.
* For a_n=1/n, the phase error between adjacent reference meshes is O(1/n).
* A positive liminf c on dyadic Gaussian variances gives a full-mesh liminf
  at least c/8; using the nearest endpoint improves the constant.
* Dyadic convergence alone still leaves phase variation. The note includes
  a scalar log-periodic illustration with the same slope bound; it is not
  an actual-Ising counterexample.

GP29 isolates a genuine pressure/two-point mismatch,
q(a)-3/2-eta(a), whose logarithmic primitive controls the radius-1 variance.
Its integrability and a limit of q(a) remain proposed model estimates.

## 3. Quantitative pressure rigidity and a weaker fixed-amplitude criterion

[Pressure phase control](../work/pressure-phase-control.md), PC4--PC9,
uses only actual convexity and GHS to prove

\[
 E(h)=\frac{hP'(h)}{P(h)},\quad R(h)=\frac{hP''(h)}{P'(h)},
 \quad\frac{dE}{d\log h}=E(1+R-E),\quad -2\le E'\le1.
\]

For Q(a)=dlog b/dlog a=3/E(b(a)), the corresponding derivative is
Q[3-Q(1+R)], between -9 and 9/4. These are uniform moduli, not limiting
exponents. PC13--PC17 convert a locally uniform log-ratio error epsilon
to an effective-exponent error O(sqrt(epsilon)), with explicit constants.

PC22 supplies a finite phase-net estimate for log 2 and log 3. Its cost is
the sum of a known Lipschitz net error and accumulated actual ratio errors.
It assumes no unproved Diophantine rate for log 3/log 2.

The sharper amplitude criterion in PC25--PC32 is worth using in a
continuation. For a_n=a_0 2^(-n), the two conditions

\[
 \sum_{n\ge0}\left[
 \log\frac{b(a_n)}{b(a_n/2)}-q\log2\right]
 \text{ converges as a finite signed series},
 \qquad
 \frac{b(a)}{b(a/3)}\longrightarrow3^q
\]

are necessary and sufficient for b(a)/a^q to have a finite positive limit.
The second limit is along all real meshes. The proof uses a finite irrational
phase net based at earlier points of the one convergent orbit. It needs
neither all-phase summability of the dyadic error nor a separately proved
regular-variation theorem. The actual two hypotheses remain unpaid.

## 4. A spatially interpretable amplitude primitive and a stronger obstruction

[Pressure amplitude](../work/pressure-amplitude.md), PA3--PA10,
proves for the actual pressure, with M=P' and chi=M',

\[
 \frac{P(h)}{h^p}\longrightarrow A\in(0,\infty)
 \quad\Longleftrightarrow\quad
 \int_0^{h_0}\left[
 \frac{h\chi(h)}{M(h)}-(p-1)\right]\frac{dh}{h}
 \text{ has a finite improper signed limit}.
\]

The resulting b amplitude is A^(-1/p). Absolute integrability is sufficient
and supplies an explicit error. The integrand is the actual positive-field
integrated truncated two-point response divided by magnetization, minus
p-1. Its value tending to zero is insufficient.

The same note constructs

\[
 \mathcal P(h)=\sum_{n\ge1}w_n\log\cosh(nh),\quad
 w_n=Z_p^{-1}n^{-p-1}
       [2+\sin(\log\log(n+e))],\quad\sum_nnw_n=1.
\]

This separate locked-cluster pressure has convexity, GHS magnetization
concavity, bounded/saturated magnetization, vanishing spontaneous
magnetization, divergent zero-field susceptibility, finite-volume Lee–Yang
approximants and a positive Stieltjes representation in squared field.
It is regularly varying, has two-sided h^p bounds, and both response
exponents converge. Nevertheless its pressure and inverse-normalizer
amplitudes have different finite positive subsequential limits.
Choosing 6/5<p<4/3 also preserves the relevant scalar magnetic lower bound.

**Scope of this obstruction:** it is not the prescribed homogeneous
nearest-neighbor model. In fact it fails that model's homogeneous
arbitrary-source comparison: a source 1/n on one locked cluster gives
log cosh 1, while n mathcal P(1/n) tends to zero. Thus it rules out closing
the amplitude gap from the listed scalar properties alone. It leaves the
interaction with the genuine spatial source inequality as a concrete route.

## 5. Integrable transfer to the exact coarse marginal

The session-2 [decimation pressure estimate][bdp] supplies an exact-model
input. If Q_L(h)=L^(-3)P_dec,L(L^3h) is the pressure of the actual
period-L retained-spin marginal in original volume/source units, then

\[
 P(h)\le Q_L(h)\le
 \bigl(\sqrt{P(h)}+K hL^{3/2}\bigr)^2,
 \quad K=\sqrt{29/(2\beta_c)}.
\]

Define D_L(h)=K L^(3/2)h/sqrt(P(h)). The published small-field magnetic
lower bound, as already used in session 2, gives P(h)>=A h^(4/3).
The following are new derivative-level consequences of that input.

### 5.1 Normalization drift

[Decimation drift transfer](../work/decimation-drift-transfer.md),
DT9--DT19, uses optimized convex secants and GHS to show

\[
 |E_{Q_L}(h)-E_P(h)|\le20\sqrt{D_L(h)}
\]

when D_L(h)<=1/4. For beta_L(a)=Q_L^(-1)(a^3), it then proves

\[
 \left|\log\frac{\beta_L(a)}{b(a)}\right|
       =O(L^{3/2}a^{3/4}),\qquad
 \left|\frac{d\log\beta_L}{d\log a}
       -\frac{d\log b}{d\log a}\right|
       =O(L^{3/4}a^{3/8}).
\]

The latter error is integrable against da/a at fixed L. The note gives
explicit constants, transfers fixed-amplitude and absolute-drift criteria,
and treats growing total periods L_n<=C a_n^(-alpha), alpha<1/2, on
geometric meshes. Its derivative estimates freeze each L_n; no derivative
of an integer-valued period schedule is taken.

The retained-site normalizer obeys
b_dec,L(La)=L^3 beta_L(a), so a fixed amplitude changes by L^(3-q)
in retained-site units. This density/mesh conversion must be retained.

### 5.2 Susceptibility response

[Decimation susceptibility transfer](../work/decimation-susceptibility.md)
adds Lee–Yang control of positive-field derivatives to the exact comparison.
The finite even zero products give, for k>=2,

\[
 |F^{(k)}(h)|\le(k-1)!\frac{F'(h)}{h^{k-1}}
                \le2(k-1)!\frac{F(h)}{h^k},
 \qquad F=P,Q_L.
\]

Symmetric second differences then control the actual susceptibility ratio
r_F(h)=hF''(h)/F'(h), with an error O(sqrt(D_L(h))). At fixed L this
is O(L^(3/4)h^(1/6)), integrable against dh/h. Consequently the signed
and absolute susceptibility-primitive criteria transfer between P and
Q_L. This connects the PA3 criterion directly to the actual coarse law.

**What is paid:** a change of exact description adds no uncontrolled
logarithmic-amplitude drift. **What is not paid:** convergence of the
retained critical response itself to a selected exponent. An unresolved
slow drift can be shared by both descriptions. The transfer estimates do
not construct a critical RG fixed point or prove V3.

## 6. Best next research targets

The new continuity and transfer bounds are adequate for their stated roles;
do not repeat them without a new issue. Concentrate the next batch on one
of the following substantive missing estimates:

1. **Actual coarse susceptibility cancellation.** Control the signed
   primitive of hQ_L''/Q_L'-(p-1), or obtain a summable error from the
   retained critical interaction. Section 5 then transfers it to P with
   paid error. A pointwise limiting exponent alone is not enough.
2. **One pressure orbit and one independent scale.** Prove convergence of
   the actual signed dyadic defect series and the scale-3 ratio. PC28
   supplies the complete phase interpolation; no all-phase dyadic premise
   needs to be added.
3. **Actual Gaussian variance convergence.** Prove Cauchy control for
   v_(1/n)(1), v_(1/n)(2), v_(1/n)(3), including positive radius-1 mass,
   or control the magnetic/radial mismatch in GP29. Integer-mesh
   convergence now suffices for the full-real-mesh quantifier.
4. **Use spatial information in amplitude selection.** The locked-cluster
   example identifies exactly why homogeneous arbitrary-source domination
   cannot be dropped. Seek a scale-sensitive consequence of that spatial
   inequality or the fixed finite-range interaction that excludes the
   constructed scalar drift.

There is no claim that these outstanding estimates are routine. They are
the mathematical limit reached in this batch, rather than a missing
interpolation or an unexamined change of normalization.

## 7. Source ledger and continuation notes

The following baseline manuscripts were read where relevant, without a new
independent audit:

* session-2/work/pressure-dilation.md, especially Sections 1--3 and 7--9:
  V3, regular variation, and the separate amplitude/high-order obligations.
* session-2/work/pressure-scaling.md and source-growth.md:
  the actual pressure, source comparison, moment bounds and normalization.
* session-1/work/symmetry-09.md, Sections 7--9:
  posterior selection versus amplitude selection for positive transport.
* session-2/work/balaban-decimation-pressure.md, blob
  `60bbf649712a1209f75edee0a1ca282097e7cd7e`:
  the exact marginal pressure comparison imported in Section 5.
* Duminil-Copin--Tassion, [arXiv:1502.03050v3][dct], Proposition 2.3
  and Section 2.6: small-field magnetization lower bound.
* Duminil-Copin--Panis, [arXiv:2404.05700v2][dcp], Theorem 1.5:
  the three-dimensional eta<=1/2 conclusion assumes existence of eta;
  no exponent existence or fixed amplitude is imported from it.

Each work note contains its full new derivation and exact applicability
conditions. The repository task continues to use the same fixed model and
completion standard. No theorem for a cluster example, a pressure proxy or
a different normalization has been substituted for that goal.

[bdp]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-decimation-pressure.md
[dct]: https://arxiv.org/html/1502.03050v3
[dcp]: https://arxiv.org/html/2404.05700v2
