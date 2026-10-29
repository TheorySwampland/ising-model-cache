# Executed nonlinear cube gluing and a stronger subcritical enclosure

Date: 2026-10-29 (UTC). Read baseline:
`main@1b06ccbc400418ef9e568767ae95ea48c3e18d9f`.
The complete unit ENTRY was reread. This is a new author derivation
and exact finite execution of
[nonlinear-surface-gluing.md](nonlinear-surface-gluing.md) (NG),
using its explicitly inherited fixed-pair PSD theorem. No independent
review of that input is claimed. Only this research unit is modified.

## 1. Results and their precise scope

Let `Gamma_n(t)` be the zero-field free n-cube covariance on its six
face-occurrence frames, retaining all edge and corner repetitions.
Put

\[
 c_n(t)=\frac{\operatorname{atanh}(t)^2}{n}
                 \lambda_{\max}(\Gamma_n(t)).
 \tag{PG1}
\]

The new calculation uses only the **256 states of a free eight-spin
child cube**, a two-child interface identity, and rational matrices
of order at most four. It proves the genuine finite propagation step

\[
 \boxed{\quad
 c_4(t)\le\frac{31}{32}c_2(t)
       \quad\text{for every }\frac{101}{500}\le t\le\frac14.
 \quad}
 \tag{PG2}
\]

The proof retains nonlinear cut damping and the complete inner-to-outer
matrix. It does not use the previously computed 64-spin covariance as
an input. In contrast, at `t=1/4` the original Gaussian gluing feedback
is strictly larger than `1.0827`, so that earlier resolvent test does
not reach the endpoint. The repeated-mark precision correction alone
passes the positivity test; the additional interface return bound
then supplies the contraction.

The same return bound embeds in arbitrarily large tilings by two-cubes.
It gives the stronger certified lower enclosure

\[
 \boxed{\qquad
 \frac{2043}{10000}<\tanh\beta_c<\frac14.
 \qquad}
 \tag{PG3}
\]

The upper endpoint is the inherited enclosure. The new strict lower
endpoint follows from a finite-susceptibility criterion and continuity,
not from a numerical estimate of the critical coupling. Like NG, this
deduction uses the fixed-pair PSD theorem adopted in SC Section 2.1.
The earlier interval certificates on `[101/500,1/4]` remain valid;
they need not be recomputed on the smaller interval.

There is also a propagated absolute bound `c_4<2231/10000` throughout
the critical enclosure. The saved direct 64-spin certificate
`c_4<1697/10000` is numerically stronger and remains unchanged. The
new contribution is a rigorous gluing step from the small child data,
and the strengthened subcritical criterion, rather than a better
standalone 64-spin number.

PG2 is one step, from side two to side four. No mechanism here iterates
it to arbitrary dyadic scales. The all-scale surface bound, Binder
floor, and full conformal-limit proposition remain open.

## 2. Retain a complete two-child interface

Start with eight independent two-cubes, each with internal coupling
`beta`, and increase all their cut bonds simultaneously from zero to
`J=beta`. Write `t=tanh beta` and `u=tanh J` along the interpolation.
Fix a particular cut bond e. Keep its two children, all internal
child bonds, and the four bonds across their common face; delete
all other couplings. This is a lower graph of the actual intermediate
model at every J.

Let `g_d(t)` be the two-cube spin correlation at Hamming distance
`d=0,1,2,3`; here `g_0=1`. Let h be the four-spin moment on one child
face. Define

\[
 \alpha(t)=2g_1(t)^2+g_2(t)^2,\qquad B(t)=h(t)^2\ge0.
 \tag{PG4}
\]

First remove e from this two-child graph, keeping the other three
cut bonds at J. The correlation of the two endpoints of e is exactly

\[
 \boxed{\quad
 r_0(u;t)=\frac{\alpha(t)u+B(t)u^3}{1+\alpha(t)u^2}.
 \quad}
 \tag{PG5}
\]

To see this, expand the three factors `1+u sigma_i tau_i` in the
product of the two free child laws. In the denominator only the empty
set and the three two-element sets survive the independent global
spin flips. The latter contribute the squared two-point moments:
two adjacent-face pairs and one diagonal pair. Their sum is alpha.
In the numerator with the endpoint product inserted, only the three
singletons and the three-element set survive. They give alpha and
the squared four-point moment B respectively. The omitted `cosh J`
factors cancel. All quantities are moments of these specified free
children; there is no assumption of independence inside a face.

Restore e by the exact binary tilt. Its correlation in the lower
two-child graph is

\[
 r(u;t)=\frac{u+r_0(u;t)}{1+u r_0(u;t)}
       =\tanh\{J+\operatorname{atanh}r_0(u;t)\}.
 \tag{PG6}
\]

GKS therefore gives `G_J(e_-,e_+)>=r(u;t)` in the actual parent
interpolation. The construction works for every cut bond, including
those near several central cuts: the other children and cuts are
simply deleted for this lower bound. It also works for every existing
interface in any rectangular tiling by two-cubes.

NG26 now bounds the negative precision contribution in the endpoint
sum direction by

\[
 k_{\rm patch}(t)
  =\int_0^t\frac1{(1+u)^2}
       \frac{1-r_0(u;t)}{1+r_0(u;t)}\,du.
 \tag{PG7}
\]

The endpoint difference direction has a nonnegative precision gain.
PG7 pays actual loop return during the interpolation. Substituting
only a final-law endpoint correlation in this integral would not be
valid.

## 3. A rational bound on the complete parameter interval

For any cell `[a,b]` inside `[101/500,1/4]`, keep the actual t in
that cell and put `alpha_a=alpha(a)`. GKS makes both child two-point
moments nondecreasing, hence `alpha(t)>=alpha_a`. Using `B>=0`,
for `0<=u<=t<=b` we obtain

\[
 r_0(u;t)\ge\frac{\alpha_a u}{1+\alpha_a u^2}
          \ge c u,\qquad
 c=\frac{\alpha_a}{1+\alpha_a b^2}.
 \tag{PG8}
\]

Since `alpha_a<=3` and `b<=1/4`, `0<=cb<1`. Therefore

\[
 \frac{1-r_0}{1+r_0}
 \le\frac{1-cu}{1+cu}
 =1-\frac{2cu}{1+cu}
 \le1-\frac{2cu}{1+cb}.
 \tag{PG9}
\]

The last expression is positive on `[0,b]`, allowing the integration
endpoint to increase from t to b. The elementary integral is

\[
 \int_0^b\frac{u}{(1+u)^2}\,du
   =\log(1+b)-\frac b{1+b}.
 \tag{PG10}
\]

Use the even alternating partial sum

\[
 L_8(b)=\sum_{j=1}^{8}\frac{(-1)^{j+1}}j b^j
       \le\log(1+b).
 \tag{PG11}
\]

The difference `L_8(b)-b/(1+b)` is positive: already the lower
sum `b-b^2/2` gives `b^2(1-b)/(2(1+b))>0`, and the subsequent
paired terms are positive. We have the completely rational bound

\[
 \boxed{\quad
 k_{\rm patch}(t)\le K(a,b):=
 \frac b{1+b}
 -\frac{2\alpha_a}{1+\alpha_a b^2+\alpha_a b}
          \left(L_8(b)-\frac b{1+b}\right),
 \quad a\le t\le b.
 \quad}
 \tag{PG12}
\]

No sign of `k_patch'(t)` is assumed. Both the varying child coupling
and varying interpolation endpoint have been paid separately. The
certificate does not evaluate a numerical quadrature or substitute
an approximate logarithm. Its eighth partial sum is an analytic
lower bound with the required direction.

## 4. The finite matrix implication

Orient local child coordinates so that each inner face points toward
the parent central cut. Let `G(t)` be the physical eight-by-eight
child covariance and `D_I` the diagonal number of its inner-face
occurrences at each site. The all-even reflection sector of NG12
has precision at least

\[
                  G(t)^{-1}-k_{\rm patch}(t)D_I.
 \tag{PG13}
\]

One may either retain the positive odd-sector coefficients in the
full precision comparison, or restrict the actual precision to its
all-even sector. The actual parent covariance commutes with central
reflections, and the positive Perron eigenvector of its boundary
matrix is all-even. Consequently, whenever

\[
             \rho(K(a,b)G(b)D_I)<1,
 \tag{PG14}
\]

NG24 and its nonnegative Neumann series give

\[
 \lambda_{\max}(\Gamma_4(t))
 \le\lambda_{\max}\left[
 P_O(I-K(a,b)G(b)D_I)^{-1}G(b)P_O^{\mathsf T}\right].
 \tag{PG15}
\]

Here `P_O` is the map to the three outer child faces. First replace
the actual loss by K, then replace each nonnegative free correlation
entry by its upper-endpoint value. Every term of this series increases
entrywise under those replacements. Perron comparison then applies.
This does not assume Loewner monotonicity of `G(t)` in temperature,
nor arbitrary-field Loewner covariance domination.

### Reduction to four physical orbits

The permutations of the three coordinate axes have four child orbits,
labeled by the number `k=0,1,2,3` of outer coordinates. They have
sizes `binomial(3,k)`. For a radial matrix with entries `v_d`, its
row-sum quotient is

\[
 \overline V_{k\ell}
 =\sum_{\substack{0\le r\le k,\ 0\le s\le3-k\\k-r+s=\ell}}
       {k\choose r}{3-k\choose s}v_{r+s}.
 \tag{PG16}
\]

The inner multiplicity in orbit k is `3-k`, and the outer
multiplicity is k. The exact resolvent quotient and boundary quotient
in PG15 are thus

\[
 \overline C=
   (I-K\overline G\,\operatorname{diag}(3,2,1,0))^{-1}
          \overline G,
 \qquad
 Q_{k\ell}=\ell\,\overline C_{k\ell},\quad 1\le k,\ell\le3.
 \tag{PG17}
\]

The three-by-three Q is a quotient of the occurrence matrix, not a
replacement that discards corner repetitions. Its Perron root equals
that of the full occurrence matrix: this matrix is strictly positive
and permutation-invariant, so its unique positive Perron vector is
constant on the three occurrence orbits. Rows belonging to repeated
occurrences of one physical spin are identical.

The checker certifies PG14 by an exact positive vector z on the four
physical orbits with

\[
       (I-K\overline G\operatorname{diag}(3,2,1,0))z=\mathbf1.
 \tag{PG18}
\]

Lifting z gives the same strictly positive slack at every physical
site. This is a Perron certificate for spectral radius less than one;
invertibility alone would not suffice.

Every site in a two-cube has exactly three full-face occurrences,
and the physical correlation matrix has constant row sum. Hence

\[
 \lambda_{\max}(\Gamma_2(t))
       =3\{1+3g_1(t)+3g_2(t)+g_3(t)\}.
 \tag{PG19}
\]

## 5. Executed whole-interval contraction

The sixteen rational cells are

\[
 [a_i,b_i]=
 \left[\frac{101}{500}+\frac{3i}{1000},
       \frac{101}{500}+\frac{3(i+1)}{1000}\right],
 \quad i=0,\ldots,15.
 \tag{PG20}
\]

At each cell the new checker enumerates no additional spin graph.
It evaluates the saved eight-spin integer count polynomials at the
two rational endpoints, constructs K and Q, and fixes a positive
integer vector v with denominator convention `10^6`. Floating point
is used only to select v. Every acceptance decision is the exact
rational row inequality

\[
 \boxed{\quad
 Qv<2\frac{31}{32}\lambda_{\max}(\Gamma_2(a_i))\,v.
 \quad}
 \tag{PG21}
\]

All 48 row slacks are strictly positive. Combined with PG15 and
GKS monotonicity of PG19, this gives

\[
 \lambda_{\max}(\Gamma_4(t))
  <2\frac{31}{32}\lambda_{\max}(\Gamma_2(a_i))
  \le2\frac{31}{32}\lambda_{\max}(\Gamma_2(t)),
 \tag{PG22}
\]

which proves PG2 after multiplication by `atanh(t)^2/4`.
The largest exact Collatz ratio, divided by the lower child norm,
is approximately `0.9664491968`, below `31/32=0.96875`. This decimal
is descriptive; the report retains the full fractions and slacks.
No monotonicity of the parent-to-child ratio is assumed.

### Endpoint comparison with the Gaussian and repeated-mark bounds

At `t=1/4`, the exact new child moments are

\[
 g_1=\frac{4531}{15844},\quad
 g_2=\frac{586}{3961},\quad
 g_3=\frac{13201}{134674},\quad
 h=\frac{76321}{538696}.
 \tag{PG23}
\]

The positive vector `(438602,662244,1000000)` gives

\[
 4.33097610<\lambda_{\max}(\Gamma_2^{(3)})<4.33098064.
 \tag{PG24}
\]

These decimals enclose the exact saved row fractions. In particular
the root is strictly between 4 and 5. Since `beta=atanh(1/4)>1/4`,
the old Gaussian feedback exceeds `1.0827440` and fails. The
repeated-mark coefficient `t/(1+t)=1/5` gives feedback below
`0.8661962` and passes. The full outer bound is then below
`16629/1000`.

The interface payment gives

\[
 K(1/4,1/4)<0.19188635,\qquad
 \lambda_{\max}(\Gamma_4(1/4))<\frac{3419}{250}=13.676.
 \tag{PG25}
\]

The exact rational row bound is about `13.67557966`. A twelve-term
atanh sum with its geometric tail bounds the beta prefactor and
proves `c_4(1/4)<2231/10000`. GKS for the original free parent,
followed by FR's conditional spectral envelope, transfers that
absolute number to every original exterior record and finite real
additional one-spin field at the exact critical coupling.

This last transfer uses the parent spectral norm's monotonicity,
not monotonicity of K or of the ratio in PG2. The unchanged direct
Perron execution remains the stronger absolute finite estimate.

## 6. A strict subcritical certificate at t = 2043/10000

Take

\[
 t_0=\frac{2043}{10000},\qquad
 K_0=K(t_0,t_0),\qquad
 \lambda_0=\lambda_{\max}(\Gamma_2(t_0)).
 \tag{PG26}
\]

The same eight-spin count data give the exact inequalities

\[
 \boxed{\quad K_0\lambda_0<\frac{1999}{2000}<1,\qquad
 \frac{\lambda_0/3}{1-K_0\lambda_0}<4000.
 \quad}
 \tag{PG27}
\]

For orientation, the exact feedback is about `0.9993908731`;
the resulting susceptibility bound is about `3290.4685`. These
figures are not estimates of `tanh beta_c`.

Tile larger free boxes by two-cubes and turn on all inter-cube bonds
simultaneously. For each cut bond, the two-child lower graph of
Section 2 is present in the original tiling. Therefore every edge
precision correction has smallest eigenvalue at least `-K_0`.
The sum of its endpoint-occurrence diagonals is at most three per
physical site, including at the outer box boundary. With G_0 the
block-diagonal child covariance, NG29 gives

\[
 G_{\rm box}^{-1}\succeq G_0^{-1}-3K_0 I
        \succeq(1-K_0\lambda_0)G_0^{-1}.
 \tag{PG28}
\]

The free physical child norm is `lambda_0/3`. Inverting PG28
therefore bounds `||G_box||op` by the second quantity in PG27,
independently of the number of children. Free exhaustion and the
nonnegative correlation overlap formula give finite infinite free
susceptibility at `beta_0=atanh t_0`.

The finite data and K are continuous in t, and PG27 has strict
slack. The same tiling argument holds on an open interval above
`beta_0`. As in SG19--SG21, arbitrary-field covariance domination
or positive-field GHS then bounds magnetization by `h chi^f`;
letting the positive field h decrease to zero gives zero spontaneous
magnetization on that interval. The definition of the original
critical point consequently yields `beta_0<beta_c`, proving the new
part of PG3. No critical exponent, scaling limit, or susceptibility
asymptotic was assumed in this implication.

The bound is a consequence of the unit's adopted fixed-pair PSD
input and the exact calculation. It is not claimed as the best
known rigorous critical bound, and its derivation should not be
recast as an independent verification of that inherited theorem.

## 7. Exact data and the remaining scale question

The new [checker](precision-gluing-certificate.py) and
[complete report](precision-gluing-certificate.json) contain:

* The 256-state integer counts by the number of disagreeing bonds,
  with all two-point distance classes and the face four-point moment.
* All sixteen endpoint cells, rational loop payments, feedback
  vectors, positive parent Perron vectors, and strict row slacks.
* The failed Gaussian and passed precision tests at `t=1/4`.
* The strict tiling feedback and susceptibility bound at t_0.

The eight-spin count polynomial is evaluated at different rational
endpoints; no spin sum is repeated per cell. The code uses the
standard library. From the unit directory:

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/precision-gluing-certificate.py
```

The new certificate passed. No earlier checker or 64-spin transfer
was rerun. The new graph is small because the nonlinear comparison
and symmetry reduction do the propagation; neither is a claim that
the full growing critical problem has become finite-dimensional.

The next scale must supply comparable inner-to-outer matrix control
for larger children, or retain a quantitative part of the PSD
pinned-covariance remainder in NG6 and NG13. PG2 cannot be inserted
as an induction hypothesis at a new child size without such an
estimate. NG32--NG33 still exclude the coarse scalar contraction
at criticality, including for uniformly loop-corrected coefficients.
The present full-matrix finite contraction is consistent with that
obstruction.

### Sources and dependencies

* [NG](nonlinear-surface-gluing.md), NG1--NG13: the inherited fixed-pair
  PSD scope, repeated-mark Schur payment, and exact precision identity.
  NG22--NG26 provide reflection reduction and the all-even outer bound.
  NG29--NG33 provide the finite tiling criterion and its critical limit.
* [SG](surface-gluing-obstruction.md), SG19--SG22: free exhaustion,
  susceptibility, and the original critical prescription used above.
* [FR](free-surface-response-gate.md), FR1--FR7: exact transfer from
  free-cube spectral norms to every original conditional covariance.
* [PE](free-cube-perron-execution.md): the previous stronger absolute
  64-spin bound is cited for comparison only, not used to accept PG2.

All new constants in this note are generated by the linked exact
report. The original conformal-limit proposition remains open.
