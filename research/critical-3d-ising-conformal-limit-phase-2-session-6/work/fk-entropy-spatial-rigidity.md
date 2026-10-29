# FK entropy concentration, spatial averaging, and a noncollapse obstruction

Date: 2026-10-28, America/Los_Angeles. Phase 2, session 6.
Continuation from main `82d9df67e7ada7d8c56190158f78e12aea6f51d0`.
The complete ENTRY.md was reread. Other units are read-only. These are
author derivations, without an independent review or a literature-novelty
claim.

**Continuation.** [fk-entropy-quantitative-gaussian.md](fk-entropy-quantitative-gaussian.md)
now pays the spatial-average condition using the actual relative covariance
decay, and supplies an explicit finite-mesh entropy-to-fourth-mass bound
at every bounded variance normalization. [entropy-record-normalization.md](entropy-record-normalization.md)
combines it with the existing finite pressure--Binder theorem to obtain
entropy/collapse equivalence on actual subquadratic pressure records,
without assuming pressure regular variation. The derivation below is
retained with its original scope.

## 1. Result: a spatial restriction on freezing the FK geometry

Use the exact critical nearest-neighbor Ising free state, its ordinary
zero-field FK coupling, and the pressure normalization

\[
 b(a)=P^{-1}(a^3),\qquad
 \Psi_a(f)=b(a)\sum_x f(ax)\sigma_x.
 \tag{ER1}
\]

Fix a nonnegative \(f\in C_c^\infty(\mathbb R^3)\). For each FK cluster
\(C\), write

\[
 m_{a,C}(f)=b(a)\sum_{x\in C}f(ax),\quad
 B_a(f)=\sum_Cm_{a,C}(f)^2,\quad
 A_{k,a}(f)=\sum_Cm_{a,C}(f)^{2k},\quad D_a(f)=A_{2,a}(f).
 \tag{ER2}
\]

Let \(\mathcal H_{a,f}(t)\) be the relative entropy of the ordinary FK
law tilted by the spin source \(t\Psi_a(f)\), relative to its zero-source
law. The preceding [entropy note](fk-source-entropy-tangents.md),
ST19--ST24, proves that, along any mesh sequence,

\[
 \mathcal H_{a,f}(t_*)\longrightarrow0\text{ for one fixed }t_*>0
 \quad\Longleftrightarrow\quad
 \operatorname{Var} B_a(f)\longrightarrow0.
 \tag{ER3}
\]

The new result uses spatial translation, not another scalar entropy
expansion. For a nonnegative compactly supported smooth probability
density \(\rho\), put

\[
 (f*\rho)(x)=\int f(x-y)\rho(y)\,dy,\qquad
 v_a(h)=\mathbb E\Psi_a(h)^2.
\]

**Spatial rigidity theorem.** Let \(a_n\downarrow0\), and assume the
equivalent conditions in (ER3) along this sequence. Then

\[
 \boxed{
 \limsup_{n\to\infty}\mathbb E D_{a_n}(f)
 \le
 \left[
  \inf_{\substack{\rho\in C_c^\infty,\ \rho\ge0\\\int\rho=1}}
       \limsup_{n\to\infty} v_{a_n}(f*\rho)
 \right]^2 .}
 \tag{ER4}
\]

In particular, if the variances of some increasingly spread spatial
averages tend to zero after the mesh limit, then
\(\mathbb E D_{a_n}(f)\to0\). The quantitative Gaussian comparison
ST32 then applies to every finite signed source family dominated by
a constant multiple of \(f\). Its covariance convergence, when needed
to identify one Gaussian limit, remains a separate condition.

There is a useful consequence involving the unit's main scalar target.
Assume actual pressure regular variation

\[
 \frac{P(sh)}{P(h)}\longrightarrow s^p\quad(h\downarrow0),
 \qquad s>0,\qquad 1<p<2.
 \tag{ER5}
\]

Then for every fixed \(t_*>0\) and every mesh sequence,

\[
 \boxed{
 \mathcal H_{a_n,f}(t_*)\longrightarrow0
 \quad\Longleftrightarrow\quad
 v_{a_n}(f)\longrightarrow0.}
 \tag{ER6}
\]

Thus, under (ER5), a positive lower bound for the variance of this
pressure-normalized source forces a positive entropy liminf at every
fixed positive source amplitude. This is a qualitative positive lower
bound, not an explicit numerical entropy constant.

Neither regular variation nor noncollapse is proved here. The theorem
does not provide the critical exponent, fixed normalization amplitude,
or full scaling law. It does rule out one tempting combination of
prospective estimates: in the noncollapsed, regularly varying regime
\(1<p<2\), the geometry cannot become asymptotically unchanged under
every fixed positive source.

## 2. Inputs that already hold for the actual family

The finite-graph identities and limiting conventions in
[fk-source-entropy-tangents.md](fk-source-entropy-tangents.md), ST5--ST10,
give

\[
 \mathbb E[\Psi_a(h)^2\mid\omega]=B_a(h),\qquad
 \mathbb E B_a(h)^r\le\mathbb E|\Psi_a(h)|^{2r}
 \quad(h\ge0).
 \tag{ER7}
\]

Every fixed nonnegative Schwartz source has uniformly bounded moments
of all orders, and uniformly bounded exponential moments at every
fixed linear source amplitude. We use these bounds for compact sources
and for one strictly positive Schwartz envelope.

The zero-source FK law is FKG. Merging two clusters changes their
nonnegative source masses from \(m,n\) to \(m+n\). This elementary
operation is the only ordering input used below.

The actual FK law is invariant under lattice translations. Passing
from these translations to physical translations requires a small
source comparison; Section 4 gives it explicitly. No continuum
ergodicity, mixing rate, pointwise scaling kernel, or pressure-variance
lower bound is assumed.

## 3. Covariance concentration controls every higher cluster power

This section is a finite-source inequality before any scaling limit.
Suppress \(a,f\), and let \(B=\sum_Cm_C^2\), \(A_k=\sum_Cm_C^{2k}\),
where \(k\ge2\). For \(R>0\), define a nonnegative convex function
\(q_{k,R}\) by

\[
 q_{k,R}(0)=q_{k,R}'(0)=0,\qquad
 q_{k,R}''(u)=2k(2k-1)\min(u,R)^{2k-2},\quad u\ge0.
 \tag{ER8}
\]

It equals \(u^{2k}\) for \(0\le u\le R\), and is at most
\(u^{2k}\) everywhere. Put

\[
 F_{k,R}=\sum_Cq_{k,R}(m_C),\qquad
 L_{k,R}=k(2k-1)R^{2k-2}.
\]

For one merger,

\[
 \begin{split}
 0\le\Delta F_{k,R}
 &=\int_0^m\!\int_0^nq_{k,R}''(s+t)\,dt\,ds\\
 &\le2L_{k,R}mn=L_{k,R}\Delta B.
 \end{split}
 \tag{ER9}
\]

Consequently both \(L_{k,R}B+F_{k,R}\) and
\(L_{k,R}B-F_{k,R}\) are increasing FK observables. FKG yields

\[
 \operatorname{Var}F_{k,R}\le L_{k,R}^2\operatorname{Var}B.
 \tag{ER10}
\]

The approximation error is zero if every mass is at most \(R\).
Since \(A_k\le B^k\),

\[
 0\le A_k-F_{k,R}\le B^k\mathbf1_{\{B>R^2\}},\qquad
 \mathbb E(A_k-F_{k,R})^2
       \le R^{-2}\mathbb E B^{2k+1}.
 \tag{ER11}
\]

Combining the centered \(L^2\) triangle inequality with (ER10)--(ER11)
gives the explicit bound

\[
 \boxed{
 \operatorname{Var}A_k
 \le2k^2(2k-1)^2R^{4k-4}\operatorname{Var}B
          +\frac{2\mathbb E B^{2k+1}}{R^2}.}
 \tag{ER12}
\]

All functions can first be used on finite graphs and finite sources.
Their infinite-volume and source-truncation limits are legitimate by
(ER7). In particular, with the uniform moments already available,

\[
 \operatorname{Var}B_a(f)\to0
 \quad\Longrightarrow\quad
 \operatorname{Var}A_{k,a}(f)\to0\quad\text{for every fixed }k\ge2.
 \tag{ER13}
\]

For \(0<\operatorname{Var}B_a(f)\le1\), setting
\(R=(\operatorname{Var}B_a(f))^{-1/(4k-2)}\) gives the rate
\(\operatorname{Var}A_{k,a}(f)\le C_{k,f}
(\operatorname{Var}B_a(f))^{1/(2k-1)}\).
This controls fluctuations of all higher conditional color cumulants.
It does not say that their means vanish.

## 4. Physical translation preserves the concentrated mass spectrum

Write \(f_y(x)=f(x-y)\). For each fixed \(y\in\mathbb R^3\), choose
\(z_a\in\mathbb Z^3\) with \(|az_a-y|\le\sqrt3a\). Smooth compact
support supplies a fixed compact nonnegative envelope \(h_y\), and
constants independent of small \(a\), such that

\[
 |f_y-f_{az_a}|\le C_ya h_y,\qquad
 f_y+f_{az_a}\le C_yh_y.
 \tag{ER14}
\]

Clusterwise Cauchy--Schwarz shows

\[
 |B_a(f_y)-B_a(f_{az_a})|\le C_ya B_a(h_y).
 \tag{ER15}
\]

For every fixed \(k\ge2\), the difference-of-powers inequality
similarly gives

\[
 |A_{k,a}(f_y)-A_{k,a}(f_{az_a})|
       \le C_{k,y}a B_a(h_y)^k.
 \tag{ER16}
\]

These errors are \(O(a)\) in every fixed \(L^r\), by (ER7).
Lattice translation invariance makes the laws at \(f_{az_a}\) and
\(f\) identical. Thus (ER3) for one source implies
\(\operatorname{Var}B_a(f_y)\to0\) for every fixed physical
translate. Moreover, after extracting a subsequence on which the
means of \(A_{k,a}(f)\) converge,

\[
 A_{k,a}(f_y)\longrightarrow p_k
       \quad\text{in }L^2,
 \qquad k\ge2,
 \tag{ER17}
\]

where each \(p_k\) is deterministic and independent of \(y\).
The same subsequence works simultaneously for all integer \(k\ge2\)
and all rational translations. Uniform moments justify this countable
diagonal extraction. The argument does not assume convergence of the
field or of its covariance.

## 5. Extracting persistent cluster measures without losing the small clusters

For each actual cluster define the positive locally finite measure

\[
 \nu_{a,C}=b(a)\sum_{x\in C}\delta_{ax}.
 \tag{ER18}
\]

Fix one strictly positive Schwartz function \(g\), for example
\(g(x)=\exp(-\sqrt{1+|x|^2})\). Order the clusters by decreasing
\(M_{a,i}=\nu_{a,i}(g)\), breaking ties by any fixed enumeration of
lattice vertices. At each mesh the total \(g\)-mass is finite, so this
ordering is possible. Pad by zero measures if necessary. Put
\(B_{a,g}=\sum_iM_{a,i}^2\). Then

\[
 M_{a,i}^2\le B_{a,g}/i.
 \tag{ER19}
\]

For a compact set \(K\),
\(\nu_{a,i}(K)\le(\inf_Kg)^{-1}\sqrt{B_{a,g}}\).
The uniform moments of \(B_{a,g}\) therefore give tightness of each
positive measure in the vague topology, and jointly of the countable
ordered list and \(B_{a,g}\). Along a further subsequence they have a
joint distributional limit \((\nu_1,\nu_2,\ldots,B_g^*)\), with
each \(\nu_i\) a positive Radon measure and \(B_g^*<\infty\) almost
surely. One may realize this convergence almost surely in the
countable product of the usual Polish spaces of positive Radon
measures and \(\mathbb R_+\).

For every fixed compactly supported continuous \(h\), choose
\(C_h\) with \(|h|\le C_hg\). For \(k\ge2\), the ordered tail obeys

\[
 \sum_{i>N}|\nu_{a,i}(h)|^{2k}
 \le \frac{C_h^{2k} B_{a,g}^k}{(N+1)^{k-1}}.
 \tag{ER20}
\]

Indeed the squared \(g\)-mass of the largest remaining cluster is
at most \(B_{a,g}/(N+1)\), while the sum of the remaining squared
masses is at most \(B_{a,g}\). The moments in (ER7) make the right
side uniformly integrable. Finite-coordinate vague convergence,
then \(N\to\infty\), proves

\[
 A_{k,a}(h)\longrightarrow\sum_i\nu_i(h)^{2k}
       \quad(k\ge2)
 \tag{ER21}
\]

jointly in distribution and with every fixed moment for any fixed
finite compact test family. In the almost-sure realization the same
convergence follows directly from (ER20) and convergence of \(B_{a,g}\).

There is deliberately no equality in (ER21) at \(k=1\). A collection
of individually vanishing clusters may retain a positive total
quadratic mass. That Gaussian small-cluster contribution must not be
identified with the countable persistent measures \(\nu_i\).
For second powers we only use finite partial sums and the resulting
lower bound.

## 6. A countable spectrum forces each surviving convolution to be constant

Combine (ER17) and (ER21), for all rational \(y\) and integers
\(k\ge2\). Almost surely,

\[
 \sum_i\nu_i(f_y)^{2k}=p_k.
 \tag{ER22}
\]

If \(p_2=0\), the desired fourth-mass conclusion already holds.
Otherwise define the finite measure on \([0,\sqrt{p_2}]\)

\[
 \lambda_y=\sum_{i:\,\nu_i(f_y)>0}
       \nu_i(f_y)^4\,\delta_{\nu_i(f_y)^2}.
 \tag{ER23}
\]

Its \(j\)-th moment is \(p_{j+2}\), for every integer \(j\ge0\).
Polynomials are uniformly dense in the continuous functions on this
compact interval, so these moments determine \(\lambda_y\) uniquely.
It is therefore one deterministic measure \(\lambda\), independent
of every rational \(y\). This uses every higher power in (ER22), not
just the second and fourth conditional moments.

Let \(S\) be the positive square roots of its atom locations. It is
countable. It has only finitely many elements above any fixed
\(\varepsilon>0\): a source mass of at least \(\varepsilon\)
contributes at least \(\varepsilon^4\) to \(p_2\). Thus
\(S\cup\{0\}\) is a compact countable subset of the real line.
Every \(\nu_i(f_y)\), for rational \(y\), belongs to this set.

For each positive Radon measure \(\nu_i\), the map

\[
 y\longmapsto\nu_i(f_y)
 \tag{ER24}
\]

is continuous: nearby translated tests lie in one compact set and
converge uniformly. Rational approximation puts its value in
\(S\cup\{0\}\) for every real \(y\). A continuous function on the
connected space \(\mathbb R^3\) with values in a countable subset of
\(\mathbb R\) is constant, by the intermediate-value theorem.
Consequently,

\[
 \boxed{\nu_i(f_y)=\nu_i(f)=:\alpha_i
                    \quad\text{for every }y\in\mathbb R^3.}
 \tag{ER25}
\]

Only this convolution is proved constant. The argument does not need
or assert that each \(\nu_i\) is a multiple of Lebesgue measure.
One fixed convolution can have a nontrivial kernel; promoting (ER25)
to an identity for the measure itself would require further tests.

For any admissible probability density \(\rho\), positivity and
Tonelli give \(\nu_i(f*\rho)=\alpha_i\). Finite-coordinate
convergence and the uniform moments imply, for every \(N\),

\[
 \mathbb E\sum_{i\le N}\alpha_i^2
 \le\liminf_n v_{a_n}(f*\rho).
 \tag{ER26}
\]

Let \(N\to\infty\). Since \(\sum_i\alpha_i^4=p_2\),
\(\sum_i\alpha_i^2\ge\sqrt{p_2}\) pointwise. Hence

\[
 \sqrt{p_2}\le\liminf_n v_{a_n}(f*\rho).
 \tag{ER27}
\]

To obtain (ER4) for the original sequence, first choose a subsequence
realizing \(\limsup\mathbb E D_a(f)\), and perform the preceding
extractions on it. Uniform integrability gives
\(p_2=\limsup\mathbb E D_a(f)\). The right side of (ER27) is no
larger than the full sequence's limsup, for each \(\rho\). Taking
the infimum proves (ER4). No averaging radius is sent to infinity
before the mesh limit.

## 7. Two ways to remove the surviving constant convolution

### 7.1 An explicit spatial-average hypothesis

Let \(\rho\in C_c^\infty\) be a nonnegative probability density and
\(\rho_R(y)=R^{-3}\rho(y/R)\). If

\[
 \lim_{R\to\infty}\limsup_{n\to\infty}
          v_{a_n}(f*\rho_R)=0,
 \tag{ER28}
\]

then (ER3) and (ER4) imply \(\mathbb E D_{a_n}(f)\to0\).
This hypothesis is weaker than a complete clustering theorem. For
example, it follows for a moment-convergent stationary field limit
if \(\mathbb E[\Psi(f)\Psi(f_y)]\to0\) as \(|y|\to\infty\):
the variance of the average is a double integral of this bounded
covariance, and the mass of pairs at bounded separation tends to
zero under \(\rho_R\otimes\rho_R\).

The actual lattice state's ergodicity at each fixed mesh does not
justify (ER28), because its spatial averaging and mesh limits have
the opposite order. Nor does a critical infrared upper bound alone
provide a mesh-uniform estimate after an unproved normalization
lower bound. Neither shortcut is used here.

Consequently, suppose a pressure-normalized field subsequence has
moment convergence, the covariance averaging property (ER28) for
this positive envelope \(f\), and a non-Gaussian limiting evaluation
at some signed \(h\) with \(|h|\le C f\). Then
\(\liminf_n\mathcal H_{a_n,f}(t)>0\) for every fixed \(t>0\).
Otherwise a further zero-entropy subsequence would have
\(\mathbb E D_{a_n}(f)\to0\), and ST32, with the convergent
covariance, would make that same \(h\)-evaluation Gaussian. This
conditional obstruction does not require pressure regular variation.

### 7.2 Pressure regular variation supplies the average estimate

Assume (ER5), initially allowing any \(p>1\) in the pressure range.
The exact arbitrary-source comparison is

\[
 \log\mathbb E e^{t\Psi_a(h)}
 \le a^3\sum_x\frac{P(b(a)|t h(ax)|)}{P(b(a))}.
 \tag{ER29}
\]

For each fixed compact smooth \(h\) and fixed real \(t\), monotonicity
of the ratios and their continuous pointwise limit give uniform
convergence on bounded source intervals. Riemann sums therefore yield

\[
 \limsup_{a\downarrow0}\log\mathbb E e^{t\Psi_a(h)}
       \le |t|^p\|h\|_p^p.
 \tag{ER30}
\]

This is the pressure-normalized regular-variation upgrade in
session 2's source-growth.md, SG23--SG25. Its slowly varying
normalization factor is allowed; no fixed amplitude is assumed.

Symmetry and \(\cosh u\ge1+u^2/2\) give
\(v_a(h)\le2(\mathbb E e^{\Psi_a(h)}-1)\). Young's convolution
inequality gives

\[
 \|f*\rho_R\|_p^p
       \le\|f\|_1^p\|\rho\|_p^p R^{-3(p-1)}.
\]

Thus

\[
 \boxed{
 \limsup_{a\downarrow0}v_a(f*\rho_R)
 \le2\left[
  \exp\{\|f\|_1^p\|\rho\|_p^pR^{-3(p-1)}\}-1
 \right]\longrightarrow0.}
 \tag{ER31}
\]

The inference requires \(p>1\). At \(p=1\), this bound does not
exclude a surviving constant convolution. No limiting covariance
or separate clustering input is needed for (ER31).

## 8. Under subquadratic regular variation, entropy vanishes only with variance

Assume \(1<p<2\). If \(\mathcal H_{a_n,f}(t_*)\to0\), Sections
3--7 and (ER3) give \(\mathbb E D_{a_n}(f)\to0\). The already
proved ST3 then says

\[
 \left|\mathbb E e^{it\Psi_{a_n}(f)}
                -e^{-t^2v_{a_n}(f)/2}\right|
           \le\frac{t^4}{4}\mathbb E D_{a_n}(f)\longrightarrow0.
 \tag{ER32}
\]

Choose any further subsequence on which the bounded variances converge
to \(v\). Equation (ER32) gives a centered Gaussian limit of variance
\(v\). The uniform exponential moments from Section 2 pass its
Laplace transform, while (ER30) implies

\[
 \frac{v t^2}{2}\le |t|^p\|f\|_p^p\qquad(t\in\mathbb R).
\]

Since \(p<2\), this forces \(v=0\). Every variance subsequential
limit is zero, proving the forward implication in (ER6).

Conversely, if \(v_{a_n}(f)=\mathbb E B_{a_n}(f)\to0\), uniform
third moments and Cauchy--Schwarz give

\[
 \mathbb E B_{a_n}(f)^2
 \le[\mathbb E B_{a_n}(f)]^{1/2}
           [\mathbb E B_{a_n}(f)^3]^{1/2}\longrightarrow0.
 \tag{ER33}
\]

Therefore \(\operatorname{Var}B_{a_n}(f)\to0\), and (ER3) gives
entropy convergence. This converse does not require regular variation.

An immediate consequence is the following conditional lower bound:

\[
 \begin{gathered}
 \text{(ER5) with }1<p<2,\qquad
 \liminf_{a\downarrow0}v_a(f)>0\\
 \Longrightarrow\quad
 \liminf_{a\downarrow0}\mathcal H_{a,f}(t)>0
 \quad\text{and}\quad
 \liminf_{a\downarrow0}\operatorname{Var}B_a(f)>0,
 \qquad t>0.
 \end{gathered}
 \tag{ER34}
\]

If either liminf on the second line were zero, a sequence attaining
zero would contradict (ER6). There is no unproved uniform entropy
constant hidden in this argument; the resulting positive constant
can depend on the actual family, the source and its amplitude.

## 9. Consequences, limitations, and sources

The previous scalar identity
\(\kappa_4(\Psi_a(f))=3\operatorname{Var}B_a(f)-2\mathbb E D_a(f)\)
allows a negative fourth cumulant when entropy vanishes but the
cluster fourth mass persists. A single spin realizes that mechanism.
The new theorem shows its spatial cost: any surviving cluster in such
a scaling sequence has a nondecaying convolution against every
translate of this source. A vanishing spatial-average variance
excludes that mechanism. This does not invalidate the earlier
finite-source certificate with small, positive entropy; it restricts
the stronger asymptotic zero-entropy scenario.

The proof keeps the infinitesimal-cluster covariance separate from
the persistent positive measures. The former can survive as Gaussian
variance when (ER28) holds and entropy vanishes. Only the additional
subquadratic source growth in (ER30), with \(p<2\), forces that
remaining Gaussian variance to collapse.

For the original target, (ER34) is a necessary geometric property of
any noncollapsed pressure-normalized regime with \(1<p<2\). It may
help judge proposed simplifications of the FK geometry and interpret
the geometry term in the magnetic susceptibility. It does not prove
the positive entropy, the noncollapse, the pressure index, the
summability of normalization drift, or any conformal identity.

Dependencies and their scope:

* [fk-source-entropy-tangents.md](fk-source-entropy-tangents.md),
  ST5--ST10, ST19--ST24 and ST32: the actual FK coupling, uniform
  moments, one-source entropy/concentration equivalence, and signed
  Gaussian approximation. Its finite-graph Edwards--Sokal and FKG
  sources remain in force; no new independent audit is made.
* [fk-magnetic-elasticity.md](fk-magnetic-elasticity.md): ordinary
  bond laws and the positive-source entropy conventions. Neither
  entropy here nor the cluster measures are those of a ghost-only
  posterior or a proxy cluster model.
* Session 2's [source-growth.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md),
  SG1, SG4--SG6 and SG23--SG25; pinned blob
  `9b2712530d7b8d31d93c5eb2530825b181c7693a` at the starting snapshot:
  the actual arbitrary-source pressure comparison, pressure-family
  moments, and the conditional regular-variation source upgrade.
* Session 2's [pressure-scaling.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-scaling.md),
  Section 2.2; pinned blob
  `cd07779f4cc20788c8a5172756ef13e54ba6e931`: the elementary exclusion
  of a nonzero Gaussian under subquadratic Laplace growth. The
  present note uses pressure normalization and (ER5), not that
  note's separately hypothesized fixed-power upper bound.

The capped cluster-power inequality, translated mass-spectrum
argument, positive-measure extraction, and spatial-average bound
(ER4) are derived in full above. Compactness of positive Radon
measures, polynomial approximation on a compact interval, and the
intermediate-value theorem are used in their ordinary forms. No
scaling-limit cluster theorem, continuum cluster uniqueness, or
unproved microscopic mixing estimate is imported.
