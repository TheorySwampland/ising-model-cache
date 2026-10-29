# A certified obstruction at the first lattice-bootstrap support

Date: 2026-10-28 (America/Los_Angeles). Exploration for session 10 from
`ising-model-cache` main `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.
This is a finite, exact certificate and an exploratory analytic deduction;
no independent review or solution of the continuum problem is claimed.

## 1. Result and its boundary

For every `t = tanh(beta)` in `[1/5, 1/4]`, we construct a strictly positive
probability distribution on

\[
S=\{0,\pm e_1,\pm e_2,\pm e_3\}
\]

which obeys the complete one-site Gibbs specification at the center,
all lattice-symmetry moment equalities that can be stated within this
support, global spin flip, full probability/square positivity, all
Griffiths first and second inequalities on this support, the full FKG
lattice condition on its 128 configurations, and all three classes of
reflection positivity allowed by the support. It also obeys the two
explicit square-deletion lower bounds below, all star-deletion moment
lower bounds, and every mixed third-cumulant GHS inequality after the
**center** is pinned plus.

Nevertheless, for every three distinct neighbors `j,k,l` of the center,

\[
-\kappa_3(\sigma_j,\sigma_k,\sigma_l\mid\sigma_0=+)=0.
\tag{SB1}
\]

Consequently these particular finite constraints cannot prove a strictly
positive lower bound for the central-pin distinct-source budget. This is
an exact zero optimum: central-pin GHS supplies the lower bound zero and
the displayed feasible family attains it. It is a limitation of the
chosen first hierarchy support and constraint list. It is not a
counterexample to the original Ising model, nor to positivity attainable
by a stronger finite hierarchy.

A concrete valid omitted constraint is already identified. At `t=1/5`,
GHS after pinning a **neighbor** plus is violated. Thus adding the full
family of pin choices is an actionable next calculation, not an assumption
that can be declared redundant. Section 7 records the exact violation.

**Second-batch continuation.**
[bootstrap-field-cuts.md](bootstrap-field-cuts.md) proves a positive
bound over the entire stated strengthened family, using central DLR,
one supported reflection row, plaquette deletion, and a field-removal
tangent. At the construction slice `r=3/10`, both distinct triple
types are at least `1/846000` throughout the same `t` interval.
The slice is not an asserted enclosure of the actual critical
nearest-neighbor correlation. This later result strengthens the
finite constraint list; it does not invalidate the exact witness for
the earlier, explicitly limited list below.

The companion [distinct-pin budget note](distinct_pin_budget.md) proves
that repeated source indices contribute at most
`2 ||w||_infinity^2 v + 6 ||w||_infinity v^(3/2)` to CN2. At bounded
variance and vanishing microscopic weights, all surviving pinned
nonlinearity is therefore carried by four distinct sites. This explains
the target in SB1. The stronger spatial-radius requirement is developed
in the unit's [finite-scale-gates.md](finite-scale-gates.md); distinctness alone is not a
macroscopic-scale estimate.

## 2. Relation to the probability-positive hierarchy

The primary source is Cho--Sun, *Bootstrap, Markov Chain Monte Carlo, and
LP/SDP Hierarchy for the Lattice Ising Model*, arXiv:2309.01016v2,
Definitions 11--12, Theorem 5, and Lemma 6:
<https://arxiv.org/html/2309.01016v2>.
Its probability-positive hierarchy has asymptotically Gibbs limits;
that theorem supplies no critical, scale-uniform convergence rate.
The calculation here uses its first nontrivial support `D_2=S` and the
full central Gibbs equations, so every candidate is an actual finite
probability law. A finite law satisfying these local equations need not
extend to an infinite-volume Gibbs law.

Let `p(s0,eta)` denote the configuration probabilities, where
`eta=(sigma_e1,sigma_-e1,sigma_e2,sigma_-e2,sigma_e3,sigma_-e3)`.
The complete central Gibbs equations are equivalent to

\[
p(s_0,\eta)=\mu(\eta)\,
 \frac{1+s_0 H_t(\sum_a\eta_a)}2,
\qquad
H_t(k)=\frac{(1+t)^k-(1-t)^k}{(1+t)^k+(1-t)^k}\quad(k\ge0),
\tag{SB2}
\]

with `H_t(-k)=-H_t(k)`. Here `mu` is an arbitrary nonnegative normalized
neighbor distribution; it is not a free boundary condition. The actual
infinite-volume marginal belongs to this class by conditional expectation.
The use of `t` makes every coefficient rational and avoids replacing a
continuous parameter interval by floating-point `beta` values.

Under cubic symmetry and spin flip, the six neighbors have only six
configuration orbits. If `(a,b,c)` counts the antipodal pairs of types
`++`, `--`, and mixed, identify `(a,b,c)` with `(b,a,c)` and use `a>=b`.
The orbit masses and sizes are

| Index | `(a,b,c)` | Orbit size |
|---|---:|---:|
| 0 | `(0,0,3)` | 8 |
| 1 | `(1,0,2)` | 24 |
| 2 | `(1,1,1)` | 12 |
| 3 | `(2,0,1)` | 12 |
| 4 | `(2,1,0)` | 6 |
| 5 | `(3,0,0)` | 2 |

Let their masses be `pi_0,...,pi_5`; distribute each mass uniformly over
its orbit. Then SB2 yields the entire 128-point probability distribution.
For fixed `t`, every moment is linear in these six masses.

For fixed nearest-neighbor moment `r`, the two possible distinct-leaf
pin budgets also become linear. Write

\[
q_o=m_{\{e_1,-e_1\}},\quad q_p=m_{\{e_1,e_2\}},\quad
u_A=m_{\{0,e_1,-e_1,e_2\}},\quad
u_B=m_{\{0,e_1,e_2,e_3\}}.
\]

They are

\[
T_A=r(q_o+2q_p)-\nu_A-2r^3,
\qquad T_B=3r q_p-\nu_B-2r^3.
\tag{SB3}
\]

There are 12 unordered triples of type A and 8 of type B. Fixing `r`
was a construction device for the witness. It is not an assertion that
the actual infinite-volume correlation equals the chosen value.

## 3. Explicit rational witness

Set

\[
r=\frac3{10},\quad d=\frac8{125}+\frac{t}{10},\qquad
A=H_t(2),\quad B=H_t(4),\quad C=H_t(6).
\]

Thus `A=2t/(1+t^2)`, `B=2A/(1+A^2)`, and all three are rational functions
of `t`. Define

\[
a_{11}=\tfrac53(A-2B),\quad a_{12}=C-\tfrac23 B,
\qquad a_{21}=A-6r,\quad a_{22}=2r-C,
\]
\[
b_1=r-\tfrac23B+\tfrac53Bd,
\qquad b_2=2r^3-r+4rd,\qquad
D=a_{11}a_{22}-a_{12}a_{21},
\]
\[
u=\frac{b_1a_{22}-a_{12}b_2}{D},\qquad
z=\frac{a_{11}b_2-b_1a_{21}}{D}.
\]

The six orbit masses are

\[
(\pi_0,\pi_1,\pi_2,\pi_3,\pi_4,\pi_5)
=\left(d,\ 4u,\ \tfrac32d,\ 1-\tfrac52d-5u-z,\ u,\ z\right).
\tag{SB4}
\]

These formulas impose full permutation symmetry among the six neighbors,
which is stronger than cubic symmetry and is allowed for a feasible
witness. The two equations solved for `u,z` are the requirements
`m_{0,e1}=r` and `T_A=T_B=0` under that stronger symmetry. Their
rational identities are checked exactly in the certificate.

The coefficient `D` and all reduced rational denominators stay nonzero
on the stated interval. The certificate checks this through strict
positivity of the signed denominator Bernstein coefficients. Every orbit
mass is positive there, and SB2 is positive because `|H_t(k)|<1` for
`0<t<1`.

## 4. Constraints certified on the entire interval

The standard-library checker uses exact rational polynomial arithmetic.
For each rational inequality `N(t)/Q(t)>=0`, it chooses the denominator
sign, maps the **whole** interval `[1/5,1/4]` to `[0,1]`, and expresses
both polynomials in the Bernstein basis. Nonnegative numerator
coefficients and strictly positive denominator coefficients prove the
inequality. Identically zero rational functions are tested algebraically.
No sampling, floating-point tolerance, or unverified SDP output enters
the final certificate.

| Constraint group | Number checked |
|---|---:|
| Orbit-mass positivity | 6 |
| Two explicit square-deletion inequalities | 2 |
| Star-deletion even-moment lower bounds | 63 |
| Griffiths first inequalities | 128 |
| Griffiths second inequalities | 8,256 |
| Covariances after the central plus pin | 21 |
| GHS triples after the central plus pin, with repetitions | 56 |
| All elementary FKG/MTP2 squares | 672 |
| Reflection-positivity principal minors and bond test | 217 |
| **Total** | **9,421** |

They reduce to 87 distinct rational functions. The largest numerator
degree is 36, the largest denominator degree is 30, and no interval
subdivision is required. The exact zero functions include the desired
budgets and structural zero determinants; positive margin is neither
claimed nor needed for those equalities.

The star-deletion bounds are `m_E >= t^{|E\setminus{0}|}` for nonempty
even `E subset S`. They follow by deleting all other edges and applying
GKS monotonicity to the retained star. The added square bounds are

\[
m_{0,e_1}\ge\frac{t+t^3}{1+t^4},\qquad
m_{e_1,e_2}\ge\frac{2t^2}{1+t^4}.
\tag{SB5}
\]

The right sides are the exact high-temperature-expansion two-point
functions on a single four-edge plaquette. Deleting other edges gives
valid lower bounds for the actual ferromagnet. A finite number of
plaquette inequalities thus removes the elementary free-star witness,
but not the family SB4.

The elementary FKG tests fix five spins and vary the remaining pair;
they check `p++ p-- - p+- p-+ >= 0`. For a positive binary distribution
these are the full lattice condition. Ferromagnetic Ising laws satisfy
it, and it is preserved under marginalization. See Fallat et al.,
*Total positivity in Markov structures*, arXiv:1510.01290,
Propositions 3.4--3.5, for closure and the pairwise characterization:
<https://arxiv.org/abs/1510.01290>.

## 5. Why the reflection check covers this support

For reflection in `x1=0`, fix the five spins on the plane. The reflection
kernel reduces to a symmetric 2-by-2 matrix for the pair `e1,-e1`.
There are 32 such blocks, and all three principal minors of each are
checked.

For reflection in `x1=x2`, the paired positive-side sites are `e1,-e2`,
whose images are `e2,-e1`; the fixed sites are `0,e3,-e3`. Each of the
eight fixed-plane records gives a 4-by-4 matrix, and all its 15 principal
minors are checked. Under full shell permutation symmetry, some rows
coincide; the resulting zero minors are exact.

A bond-plane reflection `x1=1/2` has only `0,e1` in the paired overlap of
`S` with its image. Its nonconstant positivity condition is `r>=0`.
Cubic symmetry covers all orientations. Translated planes with no
paired interior sites leave only fixed-site polynomials, whose positivity
is already supplied by the configuration probabilities. These are the
three lattice-reflection classes used in the primary hierarchy.

Likewise, the within-support translation equalities are respected.
Nonempty even subsets containing the center have a nearest-neighbor
edge, while subsets entirely in the shell have none, so lattice
isometries cannot mix those classes. The witness depends only on subset
size within each class by full shell permutation symmetry. Odd moments
all vanish. Thus equal geometric subsets have equal moments even when
their realizing lattice isometry includes a translation.

## 6. Reproduction and the exploratory LP

Run

```
UV_CACHE_DIR=/tmp/ising-uv uv run --no-project python \
  star_pinned_certificate.py --output star_pinned_certificate.json
```

The checker is self-contained and uses only Python's standard library.
The JSON report records the finite claim, interval, constraint counts,
maximum degrees, endpoint values for convenience, and the excluded
other-pin GHS constraint. Its endpoint values are illustrations, not the
interval proof.

The exploratory LP used six nonnegative orbit masses, normalization,
fixed `r`, all star-deletion bounds, the plaquette pair bound, all GKS
second inequalities with one factor an edge moment (linear once `r` is
fixed), central-pin covariance and GHS constraints, and dynamically
added rational-vector reflection cuts. Each reflection cut is
`v^T K(pi) v >= 0` and hence a true linear inequality. Floating-point
LP solves discovered the family; their tolerances are irrelevant to
SB4's later exact certificate. No floating-point optimum is claimed as
a theorem. The final certificate checks the full reflection matrices,
not just the cuts used during exploration.

## 7. A valid omitted pin constraint eliminates this witness

The final family is not claimed to satisfy GHS after every possible
plus pin. Let `q` be its common moment of two distinct leaves and `h`
its common moment of four distinct leaves. If one leaf is pinned plus
and three other distinct leaves are used as sources, the required
nonnegative pin budget would be

\[
T_{\mathrm{leaf}}=-h+3q^2-2q^3.
\tag{SB6}
\]

At `t=1/5`, the exact values are

\[
q=\frac{1548377}{8411250},\quad
h=\frac{3536288}{35046875},\quad
T_{\mathrm{leaf}}
=-\frac{1743153902974915879}{148772147699707031250}<0.
\tag{SB7}
\]

For example take pin `e1` and sources `-e1,e2,-e2`. The checker verifies
this negative rational value. It is a valid constraint for the actual
Ising marginal, so the witness is excluded once that constraint is
included. The value becomes positive at `t=1/4`; neither this fact nor
SB7 resolves feasibility after all-pin GHS over the full interval.
An exact endpoint enumeration of all 392 mixed triples over all seven pin choices finds 60 violations at `t=1/5` (the six leaf pins times ten triples of other leaves), all equal to SB7, and none at `t=1/4`. This endpoint probe is only a constraint diagnosis, not a continuous-interval proof for those omitted inequalities. No further optimization after adding all pin choices has been performed.

An earlier witness satisfying the same central objective failed FKG and
site-reflection positivity. Those failures led to the strengthened SB4
family rather than being hidden. SB7 is the remaining explicit failure
of the final family.

## 8. What remains open

The parent exploration has identified a stronger next constraint: apply
GHS after deleting one of the positive fields created by the pin. For a
neighbor `a` of pin `i`, exact removal of that pin edge yields the valid
inequality

\[
D_i(a,b,c)\ge
 \frac{2t}{1-t g_{ia}}
 (g_{ab}-g_{ia}g_{ib})(g_{ac}-g_{ia}g_{ic}).
\tag{SB8}
\]

The remaining fields stay nonnegative, so this uses ordinary GHS.
The full derivation and its finite-energy consequences are recorded in
[field-removal-pin-certificate.md](field-removal-pin-certificate.md). For SB4, `g_{ia}=r`, the two
covariances equal `q-r^2>0`, and the left side is zero. Thus this shifted
GHS constraint excludes the displayed family throughout the interval.
It is not among the original checker constraints; it identifies the
specific missing response information rather than requiring a larger
support by default.

One can also add every plus-pin GHS inequality, possibly using interval
partitions for nonlinear moment products, and ask whether a strict lower
bound for the distinct central budget is then possible. If it remains zero, produce a new feasible certificate;
if it becomes positive, produce a rational dual or polynomial
certificate. The field-removal note proves the actual-model local bound
`D_i(a,b,c) >= 1/72,900,000` for each three distinct neighbors on the
stated parameter interval. Its local translated contribution still
vanishes under continuum normalization; the scale-propagation issue
therefore remains. A second genuine interior site, with its full
conditional identities and shared marginal constraints, is another
concrete route.

Even success at a finite support would not give a scale-uniform budget.
The distinct-site reduction and the spatial-radius gate show why an
analytic scale-propagation estimate remains essential. This work proves
no noncollapse, full scaling limit, pure-power normalization, or special
conformal covariance for the three-dimensional critical model.
