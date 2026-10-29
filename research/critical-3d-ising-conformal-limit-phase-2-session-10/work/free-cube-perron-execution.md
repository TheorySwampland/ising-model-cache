# Executed free-cube Perron certificates through 64 original spins

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@2b532354e5aa6f78bc9cc850e06634421e28062e`.
The complete unit entry was reread. This is a new finite computation
and its model correspondence, using the previously derived FR
comparison without rerunning any earlier partition sum or checker.
No independent mathematical review is claimed.

## 1. Outcome in the original conditional model

Let `I_n={1,...,n}^3`, let `u` index the `6n^2` face occurrences,
and let `x(u)` be the corresponding original spin. Edge and corner
spins occur on respectively two and three faces. For any original
exterior assignment and any finite real additional one-spin fields,
define the same normalized conditional covariance as FR1:

\[
 C_{S,a}(u,v)=\frac{\beta_c^2}{n}
   \operatorname{Cov}_{K_{S,a}}(\sigma_{x(u)},\sigma_{x(v)}).
 \tag{PE1}
\]

The new exact calculation proves the following uniform upper bounds:

| Cube side | Original spins | Original bonds | Face occurrences | Certified `lambda_max(Gamma_n)/n` upper | Certified `||C_(S,a)||_op` upper |
|---:|---:|---:|---:|---:|---:|
| 2 | 8 | 12 | 24 | `18/5` | `2349/10000` |
| 3 | 27 | 54 | 54 | `358/125` | `1869/10000` |
| 4 | 64 | 144 | 96 | `2601/1000` | `1697/10000` |

Here `Gamma_n` is the zero-field free-cube covariance, and the
displayed spectral bounds hold throughout `0<=tanh(beta)<=1/4`.
The inherited rigorous enclosure of the exact critical coupling
therefore covers the stipulated model. In particular,

\[
 \boxed{\sup_{S,a}\|C_{S,a}\|_{\rm op}
                \le\frac{1697}{10000}\quad(n=4).}
 \tag{PE2}
\]

No prescribed exterior law, source fit, or finite-to-infinite
approximation error is hidden in PE2. It is a pointwise estimate on
the actual conditional kernel. The sides two and four are the
dyadic cubes used in PR/FR. Side three is an auxiliary finite
conditional-cube calculation, not an invocation of a dyadic weighted
frame at an undefined size.

The decreasing numbers in the table are upper bounds at three finite
sizes. They do not prove monotonicity with side length, an asymptotic
rate, or an all-scale contraction. The fixed upper coupling endpoint
cannot replace exact criticality in such a statement.

## 2. Why finite free data bound every actual conditional covariance

Write `Gamma_n(t)` for the free-cube covariance on the same occurrence
frame. The already proved FR2--FR6, based on the finite arbitrary-field
Ding--Song--Sun comparison, give

\[
 0\le C_{S,a}\le\frac{\beta^2}{n}\Gamma_n(t)
 \quad\hbox{entrywise},\qquad
 \|C_{S,a}\|_{\rm op}
       \le\frac{\beta^2}{n}\lambda_{\max}(\Gamma_n(t)).
 \tag{PE3}
\]

The operator comparison follows from nonnegative entries and Perron
positivity, not from a Loewner inequality. Equality in the supremum
over all finite real fields is attained by cancelling the exterior
fields, as in FR5. Repeated occurrences are retained throughout.

Zero-field GKS makes `Gamma_n(t)` entrywise increasing. Thus an upper
certificate at `t_+=1/4` covers the entire allowed interval. This is
the monotonicity justification specific to this target; it does not
authorize endpoint-only checking of a signed Binder polynomial.

The prefactor is enclosed rationally. For `0<t<1`,

\[
 \sum_{k=0}^{m-1}\frac{t^{2k+1}}{2k+1}
 \le\operatorname{arctanh}t
 \le\sum_{k=0}^{m-1}\frac{t^{2k+1}}{2k+1}
      +\frac{t^{2m+1}}{(2m+1)(1-t^2)}.
 \tag{PE4}
\]

The code uses `m=12`, squares the upper rational enclosure and then
rounds its product with the certified spectral ratio *upward* to a
multiple of `1/10000`. This gives the last column of the table.
Floating-point values of beta are not used for acceptance.

## 3. A three-source quotient retains the full Perron eigenvalue

For the three cube sizes here, physical boundary spins are classified
by their number `k` of boundary coordinates: `k=1` on face interiors,
`k=2` on edges, and `k=3` at corners. These are exact orbits of the
full cubic symmetry group for `n=3,4`. For `n=2`, only the corner
orbit occurs. This assertion is not extrapolated to larger cubes,
whose boundary has further distinct symmetry orbits.

Let `V_k` be the physical orbit, `N_k=|V_k|`, and

\[
 S_k=\sum_{x\in V_k}\sigma_x,
 \qquad U_{k\ell}=E^{\rm f}_{I_n}S_kS_\ell.
 \tag{PE5}
\]

Every physical spin in orbit `k` has `k` face occurrences. For a
vector whose occurrence entries equal `v_k` on that orbit, the
matrix action is constant on each orbit and has quotient

\[
 (Qv)_k=\sum_\ell Q_{k\ell}v_\ell,
 \qquad Q_{k\ell}=\frac{\ell}{N_k}U_{k\ell}.
 \tag{PE6}
\]

Indeed `sum_(y in V_ell) G(x,y)` is independent of `x in V_k`
by cubic symmetry and equals `U_(k,ell)/N_k`. Multiplication by
`ell` restores all occurrences of the target spin.

At positive coupling the connected free cube has strictly positive
two-point entries. Its occurrence matrix therefore has a unique
positive Perron vector up to scale. Every cubic symmetry preserves
that vector, so it is constant on the stated orbits. Consequently

\[
 \boxed{\lambda_{\max}(\Gamma_n)=\lambda_{\max}(Q).}
 \tag{PE7}
\]

The quotient need not be symmetric in ordinary coordinates, but
with `D_kk=kN_k` it satisfies

\[
 D_{kk}Q_{k\ell}=k\ell U_{k\ell}
                  =D_{\ell\ell}Q_{\ell k}.
 \tag{PE8}
\]

The occurrence counts are `(24)` for side two, `(6,24,24)` for
side three, and `(24,48,24)` for side four, in increasing `k`.
The physical orbit counts are respectively `(8)`, `(6,12,8)`,
and `(24,24,8)`. These distinguish physical spins from their face
occurrences, a necessary part of the normalization.

## 4. The new integer transfer and its moment recurrence

For rational `t=a/b`, use each original bond weight

\[
                 b+a\sigma_x\sigma_y.
 \tag{PE9}
\]

Its common spin-independent proportionality factor cancels from
all normalized moments. A slice perpendicular to the third axis
contains `n^2` spins and `2n(n-1)` in-plane bonds. Consecutive
slices have exactly `n^2` vertical bonds. Summing these counts
gives `3n^2(n-1)`, the original cube's full bond count.

The vertical transfer from a slice configuration to the next is the
tensor product of `n^2` two-by-two matrices with diagonal entry
`b+a` and off-diagonal entry `b-a`. Applying one bit at a time
computes it exactly without a dense `2^(n^2)` by `2^(n^2)` matrix.
The largest new calculation uses `65536` slice configurations.

Retain the partition channel `Z`, all first moment channels `M_k`,
and the symmetric second moment channels `M_(k,ell)`. There are
ten channels when all three boundary orbits occur. After applying
the vertical transfer, write these channels as `T Z`, `T M_k`,
and `T M_(k,ell)`. If the new slice contributes source values `s_k`
and in-plane weight `w`, the exact updates are

\[
 \begin{aligned}
 Z'&=w\,TZ,\\
 M_k'&=w\{TM_k+s_kTZ\},\\
 M_{k\ell}'&=w\{TM_{k\ell}+s_kTM_\ell+s_\ell TM_k
                                      +s_ks_\ell TZ\}.
 \end{aligned}
 \tag{PE10}
\]

These follow by expanding the accumulated source sums after adding
one slice. They are valid also for `k=ell`, where both cross terms
are retained. The first slice starts with partition channel one
per configuration and zero source channels, without a vertical
transfer. After the last slice, summing its configurations gives
the exact integer partition `Z_tot` and numerators `N_(k,ell)`
for `U_(k,ell)=N_(k,ell)/Z_tot`.

All integers, moment numerators, positive-vector certificates and
row slacks are retained in
[free-cube-perron-certificate.json](free-cube-perron-certificate.json).
Global spin-flip symmetry is checked by the vanishing first
channels, and PE8 is checked exactly. These are bookkeeping checks
within the new construction, not an independent mathematical audit.

## 5. Rational acceptance, independent of numerical eigensolver accuracy

A positive integer vector `v` certifies the interval

\[
 \min_k\frac{(Qv)_k}{v_k}
 \le\lambda_{\max}(Q)
 \le\max_k\frac{(Qv)_k}{v_k}.
 \tag{PE11}
\]

For the upper bound, conjugate by the diagonal matrix `diag(v)`
and use its largest nonnegative row sum. The lower bound follows
by multiplying `Qv>=ell v` by a positive left Perron vector.
No spectral-gap assumption is needed.

The code uses a short floating-point power iteration only to select
an efficient integer vector, followed by exact rational evaluation
of every row. The retained vectors are

\[
 (1000000),\qquad
 (1175877,1087398,1000000),\qquad
 (1336109,1162469,1000000).
 \tag{PE12}
\]

Their orbit orders are those in Section 3. For the rational `r`
in the table, every stored row has a strictly positive residual

\[
                nr v_k-(Qv)_k>0.
 \tag{PE13}
\]

Equations PE6, PE9--PE10 and these residuals comprise the finite
certificate. Changing the discovery algorithm cannot change the
validity of a retained vector satisfying PE13. The rounded values
in the report are displays; the fraction fields and integer
partition data determine every acceptance statement.

## 6. Scope and next use

PE2 is the first executed FR Perron certificate in this unit. It
pays a finite upper bound in the original conditional model with
all boundary assignments and finite real fields. It does not prove
small boundary predictability for a macroscopic bulk source: that
is the different BP observable and its actual exterior law.

It also supplies no propagation estimate between the rows of the
table. The concurrent
[surface-gluing-obstruction.md](surface-gluing-obstruction.md),
SG1--SG24, proves the exact physical cut identity and a finite
resolvent upper certificate. Its scalar dyadic recursion has
feedback `q_n=beta lambda_max(Gamma_n^(3))`, where the superscript
denotes three adjacent child faces. At exact criticality it proves
`q_n>=1/2`, excluding a strict contraction from that scalar rule.

The saved data pay an additional finite rejection without another
partition sum. The PSD two-block comparison in SG gives
`lambda_max(Gamma_n^(3))>=lambda_max(Gamma_n)/2`. At `t_+=1/4`,
`beta_+>=1/4`. Thus the exact lower Perron rows in the report prove

\[
 q_3\ge\lambda_{\max}(\Gamma_3)/8>1073/1000>1,
 \qquad
 q_4\ge\lambda_{\max}(\Gamma_4)/8>13/10>1.
 \tag{PE14}
\]

Consequently the proposed resolvent condition `q_n<1` fails at the
upper endpoint for these two finite sizes. It cannot be certified
on the entire fixed enclosure. This rejects that specific
whole-enclosure gluing rule, not the validity of PE2 and not the
condition at the unknown exact critical coupling. The report also
retains the sharper rational lower bound using PE4's beta enclosure.
These new margins were evaluated from the saved transfer data.

A successful continuation must preserve surface-specific matrix
information or the explicit four-point damping term in SG's cut
identity beyond the scalar Gaussian resolvent bound.

Reproduce only this new finite calculation with

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/free-cube-perron-certificate.py
```

The earlier Binder and corridor certificates are not called.
The full conformal-limit statement, all-scale surface bound and
fixed positive Binder floor remain open.

## Sources

- [free-surface-response-gate.md](free-surface-response-gate.md),
  FR1--FR8 and FR20--FR22: exact conditional-kernel comparison,
  Perron target and coupling-interval scope. Its cited primary
  Ding--Song--Sun theorem is an adopted analytic input here.
- [pin-response-compression.md](pin-response-compression.md),
  PR2 and PR16: the original conditional cube and occurrence
  normalization.
- [surface-gluing-obstruction.md](surface-gluing-obstruction.md),
  SG1--SG24: the new finite gluing relation, its criticality
  obstruction and the three-face comparison used in PE14.
- The orbit quotient, source-jet recurrence, integer transfer and
  rational acceptance above describe the new computation in full.
