# The surviving pinned budget has four distinct sites

Date: 2026-10-28 (America/Los_Angeles). Direct exploratory deduction from
session 2 `conditional-nonlinearity.md`; no independent review claimed.

**Synchronized scope.** Session 3's concurrent
[source-separation.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/source-separation.md)
was consulted at `05897c0494ea356df13b8359859bce37649d4ac5`. Its SS7
and SS15 establish a general pairing-projection bound and a stronger
near-source removal estimate for fixed compact diffuse profiles; SS29
excludes partial-diagonal mass. The positive pinned kernel used here
is bounded above by that note's fourth-deficit kernel, so its geometric
estimates also control the corresponding pinned subbudgets. This note
retains a direct arbitrary-summable-source bound in `(epsilon,v)`,
with explicit repeated-spin identities and no spatial regularity,
compact-support, or translation-invariance premise. It makes no
priority claim for the separation principle.

Let `w_i >= 0` be summable, `X = sum_i w_i sigma_i`, `v = E X^2`,
`c_j = E[X sigma_j]`, and `epsilon = sup_j w_j`. Expectations are in the
specified zero-field infinite-volume free Ising state. Write
`g_ij = E[sigma_i sigma_j]` and

\[
D_i(j,k,l)=-\kappa_3(\sigma_j,\sigma_k,\sigma_l\mid\sigma_i=+).
\]

All these numbers are nonnegative by ordinary GHS after a plus pin. Define

\[
K_{\mathrm{dist}}(w)=\sum_i w_i
 \sum_{j,k,l\ \mathrm{pairwise\ distinct}}w_jw_kw_lD_i(j,k,l).
\]

The inner sum is over ordered triples. The full `K(w)` is CN2 of the
cited note, with no restriction on the three source indices.

## Proposition

For every such source,

\[
0\le K(w)-K_{\mathrm{dist}}(w)
 \le 2\epsilon^2 v+6\epsilon v^{3/2}.
\tag{DP1}
\]

The pin `i` can also be required to be different from `j,k,l`: if a
conditioned spin appears in a third cumulant, that cumulant vanishes.
Thus the displayed distinct budget is a positive sum over four distinct
sites.

### Proof

Zero-field spin flip gives conditional first moments `g_ij`, conditional
second moments `g_jk`, and conditional variances/covariances by subtraction
of `g_ij g_ik`. Therefore

\[
D_i(j,j,j)=2g_{ij}(1-g_{ij}^2),
\qquad
D_i(j,j,k)=2g_{ij}(g_{jk}-g_{ij}g_{ik}).
\tag{DP2}
\]

These equations also hold when some index is the pin. GKS gives
`g_ij >= 0`, `c_j >= 0`, and the pinned law is ferromagnetic with
nonnegative fields, so its covariance is nonnegative. Summability
justifies all finite-source identities and passage by truncation.

The all-equal contribution is at most

\[
2\sum_j w_j^3\sum_i w_i g_{ij}
 =2\sum_j w_j^3c_j
 \le2\epsilon^2\sum_jw_jc_j=2\epsilon^2v.
\]

There are three placements of the singleton in an exactly-two-equal
triple. Its contribution is at most

\[
6\sum_{j\ne k}w_j^2w_k\sum_iw_i g_{ij}g_{jk}
 \le6\sum_jw_j^2c_j^2
 \le6\epsilon\,(\sup_jc_j)\sum_jw_jc_j
 \le6\epsilon v^{3/2}.
\]

The last step uses Cauchy--Schwarz, `c_j <= sqrt(v)`. Positivity supplies
the lower bound, proving DP1.

## Consequence for the exact continuum task

Along a source sequence with bounded variance and `epsilon -> 0`, the
repeated-source-index contribution vanishes. Under the hypotheses used in
CN4, its one-spin regression contribution `R(w)` also vanishes. Hence,
for every actual fourth-moment-convergent sequence covered by that note,

\[
K_{\mathrm{dist}}(w_a)\longrightarrow
 -\kappa_4(\Phi(\psi)).
\tag{DP3}
\]

For the usual `w_{a,i}=b_a psi(ai)` with fixed nonnegative smooth
Schwartz `psi`, the added hypothesis is only `b_a -> 0`, already present
in CN4. No critical exponent, rate for `g_ij`, or signed covariance
comparison is used in DP1. This refines the existing positive pin
diagnostic: a useful continuum lower certificate must retain four
distinct source sites, not only repeated-spin terms that are already
strictly positive on every finite set.

DP3 remains a conditional limit statement. It does not supply a positive
lower bound on the actual distinct budget, prove noncollapse, fix a
pure-power normalizer, or establish conformal covariance.

For the stronger condition that the positive budget escape every fixed
spatial neighborhood, see [finite-scale-gates.md](finite-scale-gates.md).
The exact local certificate and the GHS field-removal operation that
produce a positive microscopic budget are in
[field-removal-pin-certificate.md](field-removal-pin-certificate.md).
