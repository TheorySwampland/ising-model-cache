# A certified 56-mass replica-star experiment: useful cuts and a remaining boundary-correlation gap

Date: 2026-10-28 (America/Los_Angeles). Session-10 continuation from
`TheorySwampland/ising-model-cache@f6a4090f4d374749c4c7fc8757a9da56e3d029e4`.
The root `AGENTS.md` and complete unit `ENTRY.md` were reread. Other units
remain read-only. This note develops the proposed finite experiment in
[replica-bootstrap-lift.md](replica-bootstrap-lift.md), rather than rerunning
an unchanged certificate.

## 1. Exact outcomes

The three-copy seven-site star has a useful, small probability-positive
representation with **56 nonnegative orbit masses**. We constructed that
model, imposed complete mixed central DLR by parametrization, and obtained
rational feasible laws and an explicit rational LP dual.

The principal benchmark fixes the **entire one-copy marginal** to a specified
finite ferromagnet `p_0`. Thus the effect under study is dependence between
replica boundary records; the one-copy marginal itself satisfies the ordinary
ferromagnetic positivity and pin inequalities. The benchmark is a finite
relaxation experiment, not an identification of `p_0` with the cubic-lattice
critical marginal.

For a type-A triple of leaves, write `K_A(p_0)` for the ordinary single-copy
pinned response and `\widehat K_A(Q)` for its linear three-copy lift. They
coincide at the independent product `Q=p_0^{\otimes3}`. They need not coincide
at a correlated finite-level candidate with the same one-copy marginal.

At the exact parameters

\[
 t=\tanh\beta=\frac15,\qquad
 \tau=\tanh\lambda=\frac6{77},
\tag{RS1}
\]

the certified comparison is:

| Feasible set / additional information | Certified value or interval for its minimum lifted response |
| --- | --- |
| Fixed full marginal `p_0`; the 171-row base system | `min K̂_A = 0` |
| Same full marginal; 2,412 rows after global GKS1 and localized GKS2 cuts | `9/10000 ≤ min K̂_A < 1/1000` |
| Independent copies of the same marginal | `K_A(p_0) > 7/500` |
| Strengthened 2,412-row system, fixing only `r=3/10` | `min K̂_A = 0` |

The strengthened fixed-marginal system therefore has a strictly positive
certified minimum, but its minimum remains more than `13/1000` below the
independent-copy response. This gives both an actual strengthening and a
quantified remaining relaxation gap. The numerical optimization was used
only to discover the certificates.

The positive dual uses 35 nonzero inequality multipliers: 23 localized GKS2
rows, seven global GKS1 rows, three field-removal GHS rows, and two ordinary
GHS rows. All are rational. The feasible certificates have respectively
11, 41, and 35 nonzero orbit masses for the three LP cases in the table.

**Known-marginal repair.** The remaining gap is not unavoidable when `p_0`
is fully known. Three explicit, known-coefficient factorization equalities
already restore the exact value of this objective; full conditional-marginal
rows force the entire product law. Section 6 gives these rows. For an unknown
physical marginal their coefficients are unknown moment products, so that
repair is not a generic free linearization of replica independence.

## 2. The 56-variable model, with complete mixed central DLR

### 2.1 One-copy shell orbits

Use sites `0,e_1,-e_1,e_2,-e_2,e_3,-e_3`, with the center in bit position
zero in the checker. For a shell configuration `\eta\in\{-1,+1\}^6`,
let `a,b,c` count antipodal `++`, `--`, and mixed pairs. Cubic symmetry and
spin flip identify `a,b` in either order. The six shell orbits are:

| label | `(max(a,b),min(a,b),c)` | orbit size `d_j` |
| --- | --- | ---: |
| 0 | `(0,0,3)` | 8 |
| 1 | `(1,0,2)` | 24 |
| 2 | `(1,1,1)` | 12 |
| 3 | `(2,0,1)` | 12 |
| 4 | `(2,1,0)` | 6 |
| 5 | `(3,0,0)` | 2 |

The central heat-bath factor is

\[
 h_t(s_0\mid\eta)
 =\frac{1+s_0H_t(\sum_j\eta_j)}2,\qquad
 H_t(k)=\frac{(1+t)^k-(1-t)^k}{(1+t)^k+(1-t)^k}\quad(k\ge0),
\tag{RS2}
\]

with `H_t(-k)=-H_t(k)`. For a spin monomial `\sigma_A`, denote its
conditional orbit average, including this central factor, by `m_A(j)`.
All these averages are rational at (RS1).

### 2.2 Arbitrary symmetric joint shell records

Let `Q_{ijk}` be the probability of the unordered triple of shell-orbit
labels `i\le j\le k`. There are `binomial(8,3)=56` such triples. Require
only `Q_{ijk}\ge0` and `\sum Q_{ijk}=1` before adding the moment rows.
If `M_{ijk}` is the number of distinct permutations of the label triple,
then an ordered three-copy configuration with those labels has probability

\[
 \frac{Q_{ijk}}{M_{ijk}d_id_jd_k}
 \prod_{r=1}^3 h_t(s_0^{(r)}\mid\eta^{(r)}).
\tag{RS3}
\]

This is a full nonnegative probability law on 21 spins. It is invariant
under independent cubic transformations and independent spin flips in each
copy, and under copy permutations. Conditional on all three shells, the
three centers follow the product of their exact heat-bath kernels.
Consequently **every mixed central DLR equation** holds, including tests
depending on spins in the other copies. This is an exact parametrization,
not a truncation to a few central moment identities.

The boundary records may still be correlated. In particular, an arbitrary
`Q` is not required to be the product of its one-copy orbit marginal.
This is precisely the finite-boundary freedom identified in RL9 of
[replica-bootstrap-lift.md](replica-bootstrap-lift.md).

For a moment product of degree at most three, its lifted coefficient on a
column `(i,j,k)` is the average over copy permutations of the product of
the corresponding `m_A(i),m_B(j),m_C(k)`, using the constant one for an
unused copy. The checker constructs all coefficients by exact orbit
enumeration. There are eleven distinct one-copy moment vectors, including
the constant-one and constant-zero vectors.

## 3. Constraints and the fixed full marginal

### 3.1 Base rows

The 171 distinct base rows are the symmetry-reduced linear lifts of:

* The previously used free-star moment lower bounds, nearest-neighbor and
  perpendicular plaquette bounds, and `q_p-q_o\ge0` site-reflection row.
* Every one-copy GKS2 inequality
  `m_{A\triangle B}-m_A m_B\ge0`, for subsets of the seven-site support.
* Ordinary GHS after any one of the seven possible plus pins, for all
  triples of the six remaining source sites, including repetitions.
  There are 392 such specified triples before symmetry reduction.
* Field-removal GHS for all twelve oriented center-leaf edges and all
  repeated or distinct pairs of remaining source indices. There are 252
  such specified rows before symmetry reduction.

The field-removal rows use the degree-three cancellation in RL3, so they
are genuine linear functionals of `Q`. Their validity for the true product
state comes from the original-model edge-deletion operation in
[field-removal-pin-certificate.md](field-removal-pin-certificate.md).
No one-copy nonlinear moment expression is treated as a linear expression
in the one-copy marginal.

### 3.2 Additional GKS cuts

If `g_{A,B}=m_{A\triangle B}-m_A m_B`, add

\[
 \mathcal L(m_Cg_{A,B})\ge0,
 \qquad
 \mathcal L((1-m_C)g_{A,B})\ge0,
\tag{RS4}
\]

in expectation, for each distinct nonconstant, nonzero one-copy moment
class `m_C`. These are valid because GKS1 and the spin bound give
`0\le m_C\le1`, while GKS2 gives `g_{A,B}\ge0` in the actual one-copy
ferromagnet. Their moment degree is at most three.

Also add every degree-at-most-three product

\[
 E_Q\mathcal L(m_A m_B m_C)\ge0.
\tag{RS5}
\]

These are exactly the available global GKS1 monomial-positivity rows for
the independently symmetric three-copy representation. Products involving
an odd monomial in a copy vanish by the independent spin-flip symmetry.
The constant-one factor includes products of fewer than three moments.

After exact coefficient deduplication, the strengthened system contains
2,412 rows in all. We do **not** call this all of global GKS2: generic
GKS2 inequalities for arbitrary multi-copy observables can have higher
moment degree than three. Nor do these linear cuts impose full global
MTP2; that distinction matters in Section 7.

### 3.3 A marginal with a specified ferromagnetic construction

Fix the one-copy law

\[
 p_0(\sigma)\ \propto\
 \prod_{j=1}^6(1+t\sigma_0\sigma_j)
 \prod_{1\le j<k\le6}(1+\tau\sigma_j\sigma_k)
\tag{RS6}
\]

at (RS1). Equivalently, its pair couplings are `\beta` on center-leaf
edges and `\lambda\ge0` on every leaf-leaf edge. This is the auxiliary
ferromagnet used for feasibility in BC20 of
[bootstrap-field-cuts.md](bootstrap-field-cuts.md), with parameters now
fully specified and rational in high-temperature coordinates.

It satisfies exact central DLR, full shell permutation symmetry, ordinary
GKS and MTP2, ordinary GHS after any plus pin, and all the center-leaf
field-removal inequalities. Its supported axis and diagonal site-reflection
classes and the two-site bond reflection are those proved for this family
in that companion note. The plaquette bounds are checked as rational
inequalities at the chosen parameters.

The shell marginal `\pi_0` is computed by the 128 positive terms in (RS6).
Fixing the six one-copy orbit masses to `\pi_0` fixes the **entire** one-copy
law in (RS3), since the central conditional law is already specified.
The checker gives

\[
 r_0=\frac{306129143824885001455}{1021568827421764268891}
 \in(299/1000,301/1000),
\tag{RS7}
\]

and, for orientation only,

\[
 r_0\simeq0.299665706,\quad
 q_o=q_p\simeq0.179346876,\quad
 u_A=u_B\simeq0.093358953.
\]

The displayed decimals are not certificate inputs. The exact independent
response is

\[
 K_A(p_0)=K_B(p_0)
 =r_0(q_o+2q_p)-u_A-2r_0^3
 >\frac7{500},
\tag{RS8}
\]

with its full rational value in the JSON certificate; numerically it is
about `0.0140536887`.

Removing these benchmark marginal equalities leaves a valid outer system
for the actual product lattice state. Keeping them does not establish
that the actual lattice marginal is feasible: the auxiliary leaf edges
are not cubic-lattice nearest-neighbor edges, and no physical enclosure
of the true marginal has been proved.

## 4. Feasible certificates and a positive rational dual

Write the strengthened LP in the form

\[
 Q\ge0,\quad BQ=b,\quad CQ\ge0,
 \qquad \widehat K_A(Q)=c^TQ,
\tag{RS9}
\]

where `B` consists of normalization and five independent one-copy orbit
marginal equations. The sixth follows from normalization.

The JSON contains an exact 11-mass feasible law for the base system with
`c^TQ=0`. Since `c^TQ\ge0` is itself the ordinary central-pin GHS row,
this proves the base minimum is exactly zero. No approximate feasibility
or approximate equality is used.

For the strengthened system, it contains an exact 41-mass feasible law
with

\[
 0.0009508994653408\ldots=c^TQ<\frac1{1000}.
\tag{RS10}
\]

The decimal here only locates the exact rational upper certificate.
The lower certificate consists of rational `y`, nonnegative rational
`\ell`, and a 56-entry residual vector `s` satisfying

\[
 c=B^Ty+C^T\ell+s,\qquad
 b^Ty=\frac9{10000},\qquad
 \ell\ge0,\qquad
 \min_j s_j>\frac{49}{10^6}>0.
\tag{RS11}
\]

It follows that `c^TQ\ge9/10000` for every feasible law. The certificate
actually has unused positive residual; the simple stated lower bound was
chosen without optimizing its last digits. Only 35 components of `\ell`
are nonzero. The checker recomputes the entire identity and signs using
`Fraction`, rather than accepting the solver's dual residuals.

For the mean-only control, replace the five shell-marginal equations by
`E_Q\mathcal L(r)=3/10`. The same 2,412 inequality rows admit the exact
35-mass law in the JSON with `\widehat K_A=0`. Again the objective's GHS
row certifies the matching zero lower bound. This control fixes only the
mean and the stated linear rows; it does not assert all nonlinear
positivity properties of its resulting one-copy marginal.

## 5. What the additional cuts detect

The base zero law violates 640 of the added strengthening rows. One simple
example is

\[
 E_Q\mathcal L(r^2q_o)<-\frac1{100}.
\tag{RS12}
\]

For independent copies this expectation equals `r_0^2q_o\ge0`. More
directly, before copy symmetrization it is the expectation of the global
spin monomial

\[
 (\sigma_0\sigma_{e_1})^{(1)}
 (\sigma_0\sigma_{e_1})^{(2)}
 (\sigma_{e_1}\sigma_{-e_1})^{(3)},
\]

which is nonnegative by GKS1 for a product of ferromagnets. The exact
negative value is stored in the certificate. Thus the omitted global
positivity is an identifiable defect, and the positive dual shows that
adding these available cuts does more than exclude one convenient witness.

Even after all the specified strengthening rows are added, the exact
feasible upper certificate and (RS8) give

\[
 K_A(p_0)-\min_Q\widehat K_A(Q)>\frac{13}{1000}.
\tag{RS13}
\]

The independent value is more than fourteen times the strengthened LP
minimum. This is a dependence gap for this finite representation and these
listed rows; it is not an error in the one-copy marginal or a claim about
the physical Ising fourth cumulant.

The discrepancy has an exact decomposition. With the same fixed marginal,
put

\[
\begin{aligned}
 d_o&=E_Q\mathcal L(rq_o)-r_0q_o,\\
 d_p&=E_Q\mathcal L(rq_p)-r_0q_p,\\
 d_3&=E_Q\mathcal L(r^3)-r_0^3.
\end{aligned}
\]

Then

\[
 \widehat K_A(Q)-K_A(p_0)=d_o+2d_p-2d_3.
\tag{RS14}
\]

The one-copy four-point term cancels because that marginal is fixed. The
checker verifies (RS14) exactly at the zero witness and records all three
errors. They describe correlations among the finite boundary-orbit records
under the disintegration (RS3).

## 6. A linear repair when the marginal is known

For this objective, add the three equations

\[
\begin{aligned}
 E_Q\mathcal L(rq_o)&=r_0q_o,\\
 E_Q\mathcal L(rq_p)&=r_0q_p,\\
 E_Q\mathcal L(r^3)&=r_0^3.
\end{aligned}
\tag{RS15}
\]

Their right sides are known rational constants for the benchmark. Equation
(RS14) then proves `\widehat K_A=K_A(p_0)` exactly. The same equations
give `\widehat K_B=K_B(p_0)`, because
`K_B=3rq_p-u_B-2r^3`. This is an objective-specific linear repair, not a
proof that the entire joint law has become independent. The checker verifies
the coefficient identity and its independent-product values directly.

To force the entire product, write `\widetilde Q(i,j,k)` for the ordered
orbit law. Full conditional-marginal rows have the form

\[
 \widetilde Q(i,j,k)
 =\pi_0(i)\sum_{i'}\widetilde Q(i',j,k),
\tag{RS16}
\]

with the corresponding equations for each copy. These are linear because
`\pi_0` is known. They state that a copy's orbit marginal remains `\pi_0`
after conditioning on the other copies. Applying them successively gives
`\widetilde Q=\pi_0^{\otimes3}`. With (RS3), this is exactly
`p_0^{\otimes3}`. Equivalently, one localizes each known marginal equality
against every function of the other copies.

The experiment deliberately omitted (RS15)--(RS16), so its gap measures what
the mixed-DLR and positivity rows alone leave unresolved. When the actual
one-copy marginal is unknown, replacing `\pi_0` by the optimized marginal
in (RS16) is bilinear. The right sides of (RS15) likewise become unknown
moment products. Additional justified lifts or envelopes are then required;
the fixed-known-marginal repair does not supply generic finite LP
factorization for free.

## 7. Full global MTP2 would force independence

The following structural observation specifies a stronger omitted property.
Here **MTP2 means the full lattice condition**, not merely positive
association or the GKS rows above.

**Lemma.** A strictly positive law on finitely many replica spin blocks
that is invariant under flipping each entire block independently and is
MTP2 on all spins factors into the product of its block marginals.

**Proof.** Choose spins `a,b` in different blocks and fix all other spins.
MTP2 says the elementary mixed log difference

\[
 \Delta_{ab}\log p
 =\log p_{++}+\log p_{--}-\log p_{+-}-\log p_{-+}
\]

is nonnegative. Flip the whole block containing `a`. The independent-flip
invariance identifies the corresponding mixed log difference at the
flipped exterior record with `-\Delta_{ab}\log p`. MTP2 at that record
therefore forces `\Delta_{ab}\log p=0`. This holds for every cross-block
pair and every exterior record. Expanding `\log p` in the finite Walsh
basis, every term involving spins from two blocks has a nonzero mixed
difference for some such pair unless its coefficient is zero. Thus
`\log p` is a sum of functions of individual blocks plus a constant.
Normalization factors this density into independent block laws. `\square`

The true finite marginal of independent zero-field ferromagnets is
strictly positive and has these symmetries. Its full MTP2 condition can be
seen by fixing all represented spins except a pair: the underlying
conditional model still has ferromagnetic pair couplings, even if some
fields have become negative, so FKG gives the required nonnegative binary
conditional covariance. Finite energy gives strict positivity. These facts
pass to the prescribed finite marginal of the infinite-volume free state.

For the exact base zero witness, there is a particularly small explicit
failure of full global MTP2. In each of copies 1 and 2, leave the `e_1`
spin variable and set the other five leaves plus. The shell is then in orbit
5 when that variable is plus and orbit 3 when it is minus. Set the third
shell to the mixed configuration `(+,-,+,-,+,-)`, which belongs to orbit 0.
The witness has

\[
 Q_{033}=0,\qquad Q_{035}>0.
\]

After dividing by the permutation and orbit multiplicities, the two
off-diagonal shell probabilities are both `Q_{035}/1152`. Hence the
cross-copy elementary determinant is

\[
 W_{++}W_{--}-W_{+-}W_{-+}
 =-\left(\frac{Q_{035}}{1152}\right)^2<0.
\tag{RS17}
\]

One may fix all three centers plus as well. The corresponding full
21-spin determinant is (RS17) times the strictly positive factor
`[h_t(+\mid S=6)h_t(+\mid S=4)h_t(+\mid S=0)]^2`.
Thus this is an actual elementary MTP2 violation, not an inference from a
failure of an unrelated covariance inequality. The checker verifies the
exact determinant sign from the saved masses.

Full global MTP2 is therefore capable of removing the replica dependence,
but its determinant constraints are nonlinear. Adding it does not preserve
the claimed LP architecture for an unknown marginal. The distinction
between these nonlinear constraints and useful linear global GKS cuts is
now explicit on a finite example.

## 8. Scope, missing equations, and reproducible certificate

Only the three centers have complete mixed DLR equations. Each physical
leaf still has five unrepresented lattice neighbors. Incorporating all of
them requires the twenty-five-site radius-two `\ell^1` ball in each copy,
with the appropriate mixed test functions. The current 56-variable system
does not pretend to supply those equations. Its full joint reflection
positivity and full joint MTP2 constraints are also not imposed; the fixed
benchmark marginal supplies the ordinary one-copy positivity properties.

All displayed certificates are at the exact rational point `t=1/5`.
They do not certify the critical parameter, a continuous interval containing
it, or a physical enclosure of `r`. The response is a fixed-neighborhood
quantity. The scale-propagation obstacle in
[finite-scale-gates.md](finite-scale-gates.md) remains, and the general
replica convergence theorem does not give a critical scale-uniform rate.

The methodological result is nevertheless stronger than the earlier
architecture: this is an executed finite replica LP with exact feasible
laws, a positive rational dual from valid added cuts, an explicit remaining
gap, and both a known-marginal linear repair and a nonlinear global property
that explain how that gap can disappear.

[replica-star-gap.py](replica-star-gap.py) uses only the Python standard
library. [replica-star-gap.json](replica-star-gap.json) contains the rational
data, including all three feasible laws, the 35 nonzero dual multipliers,
the equality multipliers, and the exact auxiliary marginal. Run:

```bash
UV_CACHE_DIR=/tmp/session10-uv-cache uv run --no-project python replica-star-gap.py
```

The checker rebuilds the six orbit moment vectors and the 56-column rows,
checks every listed feasibility inequality and equality, checks the entire
dual identity and residual signs, verifies the independent-product value
and factorization-error identity, and checks the explicit global GKS1 and
MTP2 violations. Its verification uses no optimizer and no floating-point
acceptance tolerance; decimals in its report are display values only.

It does not prove the GKS, GHS, or FKG theorems, verify every omitted
constraint, or identify the benchmark with a lattice state. Their model
uses are stated above. The finite calculations are new to this continuation;
the GHS edge-removal input, degree-three lift, auxiliary ferromagnet, and
first-support orbit framework are credited to their companion notes. No
literature-priority claim is made for polynomial localization, rational LP
duals, or the elementary MTP2 factorization argument.
