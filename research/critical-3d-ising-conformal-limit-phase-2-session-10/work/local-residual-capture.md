# One-copy residual certificates and a strict local-noise obstruction

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@2b532354e5aa6f78bc9cc850e06634421e28062e`.
The repository guide, complete unit ENTRY and inputs were reread.
This is a new author derivation continuing
[boundary-predictability-transfer.md](boundary-predictability-transfer.md)
(BP). It is not an independent review of BP or a proof of an all-scale
capture estimate. Other units were consulted read-only.

## 1. Outcome

There is a one-copy alternative to BP's conditional two-replica table.
For any explicitly chosen observable F with zero conditional mean given
the exterior of a finite domain Lambda,

\[
 q_\Lambda\le s-2E(SF)+E F^2,
 \qquad s=E S^2,\qquad
 q_\Lambda=E\{E(S\mid\sigma_{\Lambda^c})^2\}.
 \tag{LR1}
\]

Consequently
`E[2SF-F^2-(1-rho)S^2]>=0` is a valid affine one-copy moment
certificate for `q_Lambda<=rho s`. Local heat-bath residuals provide
such F with entirely explicit coefficients. At fixed F, no unknown
variance or conditional normalization is an optimization coefficient.

The simplest residual family can be analyzed completely. Put

\[
 r_i=\sigma_i-\tanh\!\left(\beta\sum_{j\sim i}\sigma_j\right).
\]

In the original translation- and cubic-invariant state its Gram matrix
is exactly `H=a I-b A_nn`, where `a=E r_0^2`, `b=-E r_0 r_e>=0`,
and `A_nn` is nearest-neighbor adjacency. A new finite-energy argument
proves the strict uniform mass

\[
 \boxed{
 a-6b\ge\kappa_*:=\frac{p_*^{19}(1-p_*)}{108}>0,
 \qquad p_*=\frac{729}{16354},
 \quad\frac15\le\tanh\beta\le\frac14.}
 \tag{LR2}
\]

The exact rational constant is about `1.90431785872e-28`; its size is
unimportant for the asymptotic consequence. For every finite collar
Lambda and every source supported inside it, the best certificate in
the entire family `F=sum_{i in Lambda} f_i r_i` obeys

\[
 \boxed{
 \sup_f\{2E(SF)-EF^2\}
 \le\frac{a^2}{\kappa_*}\sum_i w_i^2,
 \qquad S=\sum_iw_i\sigma_i.}
 \tag{LR3}
\]

At criticality, the block variance divided by the number of sites
diverges. Hence LR3 is a vanishing fraction of the variance of an
equal-spin growing block, even if the collar and all coefficients f
are allowed to grow arbitrarily. This rules out the *single-site
linear residual family* as an all-scale capture mechanism. It does
not rule out BP's actual capture inequality, a nonlinear generator
test, or a growing block-residual family.

The positive part of this result is an explicit one-copy moment
interface, with a finite-domain completeness theorem for its full
generator version. The negative part identifies which cheap trial
space must be enlarged before investing in a large LP.

## 2. A variational capture identity in the actual law

Let mu be the stipulated critical infinite-volume free state. The
same arguments hold first in finite ambient free boxes, with sources
and the update domain fixed. Write

\[
 m=E(S\mid\sigma_{\Lambda^c}),\qquad R=S-m.
\]

The zero-field mean of S is zero. Conditional expectation is an
orthogonal projection, so `ER^2=s-q_Lambda`. If F is any finite
square-integrable observable satisfying

\[
 E(F\mid\sigma_{\Lambda^c})=0,
 \tag{LR4}
\]

then `E(mF)=0` and

\[
 \boxed{
 (s-q_\Lambda)-\{2E(SF)-EF^2\}=E(R-F)^2\ge0.}
 \tag{LR5}
\]

This proves LR1 and records its exact approximation error. There is
no change of exterior marginal and no replacement by a wired record.
F may have signed coefficients and may depend on the finite adjacent
exterior spins; only LR4 is required.

For known source weights, a known `rho<1`, and a fixed explicit F,

\[
 \boxed{\quad E\big[2SF-F^2-(1-\rho)S^2\big]\ge0\quad}
 \tag{LR6}
\]

is linear in the original one-copy atom probabilities or moments.
If it is certified, BP's transfer rules apply unchanged. For example
`rho=1/9` pays BP24's strict `s_0^2/5120` margin for the existing
DG merge and its stated child premise. No such new cubic LR6
certificate is executed in this note.

## 3. Heat-bath generators produce explicit valid trial functions

For an interior site i, let P_i be conditional expectation over just
sigma_i with all other physical spins fixed. The actual single-site
Gibbs equation is

\[
 P_i\sigma_i=g_i,
 \qquad
 g_i=\tanh\!\left(\beta\sum_{j\sim i}\sigma_j\right).
 \tag{LR7}
\]

All six neighbors are the original ones, including neighbors outside
Lambda when i is on its boundary. Define the finite update generator

\[
 \mathcal L_\Lambda=\sum_{i\in\Lambda}(P_i-I).
 \tag{LR8}
\]

For every finite observable U, the explicitly computable function
`F=-L_Lambda U` satisfies LR4. Indeed each conditional Ising kernel
in Lambda is stationary for every update P_i. This reasoning is
pointwise in the actual exterior record, so its average retains the
correct original law.

For a polynomial U with fixed rational coefficients, F and F^2 are
finite functions of the original spins. The six-neighbor values of
tanh have finite spin-polynomial expansions. With `t=tanh beta`,
their coefficients are rational functions of t whose denominators
are strictly positive on the adopted compact interval. Thus LR6
is a usual one-copy bootstrap objective, with probability positivity
and all used physical Gibbs equations retained. A continuous parameter
certificate must pay those coefficients on the whole interval.

If U is optimized from floating-point moments, first fix a rational
trial U and then certify LR6. Jointly treating unknown coefficients
of U and unknown physical moments as one LP would be invalid.

### Completeness at a fixed finite domain

At complete finite resolution the generator trial family loses no
conditional variance. For each adjacent exterior record tau, the
positive finite heat-bath chain has only constants in its kernel.
Its range is the mean-zero subspace of the finite conditional law.
Therefore the Poisson equation

\[
 -\mathcal L_\Lambda U_\tau=S-K_\tau S
 \tag{LR9}
\]

has a solution, unique after requiring `K_tau U_tau=0`. Combining
the finitely many solutions into one function
`U(tau,sigma)=U_tau(sigma)` gives
`F=S-K_tau S=R`, and equality holds in LR5. No exterior probability
is needed to construct the recordwise equation.

This is a finite-dimensional completeness statement, not a bound on
the support, degree, coefficient size, or cost of a useful trial U.
The full table may be as costly as computing the conditional means
themselves. The value of LR6 is that a small explicit trial can be
certified before constructing that table. The next section shows a
real limit of the most elementary such trial class.

## 4. Exact sparse Gram matrix for linear single-site residuals

Take `U=sum_i f_i sigma_i`, with f supported in Lambda. Then

\[
 F=\sum_{i\in\Lambda}f_i r_i,\qquad r_i=\sigma_i-g_i.
 \tag{LR10}
\]

Conditional centering at i proves

\[
 E(\sigma_jr_i)=0\quad(j\ne i),\qquad
 E(\sigma_ir_i)=Er_i^2=E(1-g_i^2)=:a_i>0.
 \tag{LR11}
\]

If distinct sites i,j are not neighbors, r_j is measurable with
respect to all spins except sigma_i. Consequently

\[
 E(r_ir_j)=0\qquad(i\ne j,\ i\not\sim j).
 \tag{LR12}
\]

For neighbors, condition on every other spin. The remaining two-spin
law is a ferromagnetic pair law with its original bond beta and the
actual two induced fields. Let its means be m_i,m_j, variances d_i,d_j,
and covariance c. Full support gives `d_i,d_j>0` and
`c^2<d_i d_j`; pair ferromagnetism gives `c>=0`. Binary regression
has exact slopes `c/d_j` and `c/d_i`, hence

\[
 \begin{split}
 r_i&=(\sigma_i-m_i)-\frac{c}{d_j}(\sigma_j-m_j),\\
 r_j&=(\sigma_j-m_j)-\frac{c}{d_i}(\sigma_i-m_i).
 \end{split}
\]

Taking their conditional product yields

\[
 \boxed{
 E(r_ir_j\mid\sigma_{\{i,j\}^c})
 =-c\left(1-\frac{c^2}{d_id_j}\right)\le0.}
 \tag{LR13}
\]

Thus the original translation- and cubic-invariant law has constants

\[
 a=Er_0^2,\qquad b=-Er_0r_e\ge0,
 \qquad
 H_\Lambda=(Er_ir_j)_{i,j\in\Lambda}=aI-bA_\Lambda.
 \tag{LR14}
\]

This is a Gram matrix of heat-bath residuals, not the original spin
covariance and not the Glauber generator's spectral-gap matrix.
It being massive does not assert dynamical mixing at criticality.

For `S=sum w_i sigma_i`, LR11 gives `E(SF)=a sum f_iw_i`.
Hence the trial's captured variance is exactly

\[
 \mathcal C_\Lambda(f)=2a\,w^{\mathsf T}f-f^{\mathsf T}H_\Lambda f.
 \tag{LR15}
\]

Only the one-copy local moments a,b and the original source variance
s occur. For fixed f this remains affine in those moments. The
off-diagonal expression can also be evaluated as
`b=G(0,e)-E(g_0g_e)`; its support is the union of two adjacent
closed stars. No exterior prediction table is part of this calculation.

## 5. A strictly positive residual mass from one local pattern

The proof of LR2 uses only bounded original couplings and the cubic
conditional structure. Work throughout

\[
 \frac15\le t=\tanh\beta\le\frac14.
 \tag{LR16}
\]

This includes the inherited critical enclosure. For either spin sign,
the conditional probability given all other spins is at least

\[
 p_*:=\frac1{1+e^{12\operatorname{arctanh}(1/4)}}
      =\frac{729}{16354}.
 \tag{LR17}
\]

Partial conditioning preserves this lower bound by conditional
expectation. Therefore any specified pattern on k spins has probability
at least `p_*^k`. Every single-spin conditional variance is at least
`4p_*(1-p_*)`.

Let `I_n={1,...,n}^3` and `T_n=sum_{i in I_n}r_i`. Select
`A_n=3Z^3 intersect {2,...,n-1}^3`. Any two selected sites are at
graph distance at least three. Conditional on all spins outside A_n,
their original spins are independent, because there is no bond
between them. In addition, each nearest-neighbor star contains at
most one selected site. Consequently T_n is affine in the remaining
selected spins:

\[
 T_n=T_0+\sum_{i\in A_n}D_i\sigma_i,
 \qquad
 D_i=1-\sum_{j\sim i}b_{ji},
 \tag{LR18}
\]

where T_0,D_i are measurable outside A_n and

\[
 b_{ji}=\frac12\left[
 \tanh\!\left(\beta\left[1+
             \sum_{k\sim j,\ k\ne i}\sigma_k\right]\right)
 -\tanh\!\left(\beta\left[-1+
             \sum_{k\sim j,\ k\ne i}\sigma_k\right]\right)
 \right].
 \tag{LR19}
\]

The selected centers lie one lattice layer inside I_n, so all six
terms in LR18 are present. Their own g_i has no selected neighbor
and contributes no extra coefficient of sigma_i.

The union of the other five neighbors of each j~i is precisely the
18 sites at lattice distance two from i. None belongs to A_n. Let
E_i be the event that all these sites are plus. Then

\[
 D_i=1-3\{\tanh(6\beta)-\tanh(4\beta)\}
       \quad\hbox{on }E_i.
 \tag{LR20}
\]

The signs at the six nearest neighbors of i are unrestricted. Simple
endpoint bounds, valid here by monotonicity of the individual tanh
functions, give the uniform rational margin

\[
 \begin{split}
 D_i&\ge1-3\left\{
       \frac{7448}{8177}-\frac{65}{97}\right\}
       =\frac{220316}{793169}>\frac14,\\
 \mu(E_i)&\ge p_*^{18}.
 \end{split}
 \tag{LR21}
\]

The two fractions are exactly
`tanh(6 atanh(1/4))` and `tanh(4 atanh(1/5))`. No extremum of the
difference of tanh functions is assumed.

Use conditional independence in LR18 and then total variance:

\[
 \begin{split}
 \operatorname{Var}(T_n)
 &\ge E\operatorname{Var}(T_n\mid\sigma_{A_n^c})\\
 &\ge4p_*(1-p_*)\sum_{i\in A_n}ED_i^2\\
 &\ge4p_*(1-p_*)\frac1{16}p_*^{18}|A_n|.
 \end{split}
 \tag{LR22}
\]

This bound does not require independence of the events E_i. Only
their individual finite-energy probabilities were used.

On the other hand the exact sparse Gram matrix gives

\[
 \operatorname{Var}(T_n)
 =a n^3-6b n^2(n-1)
 =(a-6b)n^3+6bn^2.
 \tag{LR23}
\]

Since `|A_n|/n^3 -> 1/27`, divide LR22--LR23 by n^3 and let
n grow. This proves LR2 with
`kappa_*=4p_*(1-p_*)p_*^18/(16*27)=p_*^19(1-p_*)/108`.
The argument remains in the original infinite-volume state; every
conditional step is a finite DLR calculation.

## 6. An arbitrarily large collar does not repair this trial family

Every finite nearest-neighbor adjacency matrix obeys
`||A_Lambda||op<=6`. Equations LR2 and LR14 therefore imply

\[
 H_\Lambda\succeq(a-6b)I\succeq\kappa_* I.
 \tag{LR24}
\]

Completing the square in LR15 gives its exact optimum and a uniform
ceiling:

\[
 \boxed{
 \sup_f\mathcal C_\Lambda(f)
 =a^2w^{\mathsf T}H_\Lambda^{-1}w
 \le\frac{a^2}{\kappa_*}\|w\|_2^2.}
 \tag{LR25}
\]

The same bound holds when the support of f ranges over any larger
finite collar. It does not depend on its volume, and coefficients
outside the source are fully included in the optimization.

Now take `S_R=sum_{x in B_R}sigma_x`, with B_R a growing cubic box.
At the original critical point the susceptibility is infinite,
`sum_z G(z)=infinity`. Positivity and translation invariance give
directly

\[
 \frac{s_R}{|B_R|}
 =\sum_zG(z)\frac{|B_R\cap(B_R-z)|}{|B_R|}
 \longrightarrow\infty.
 \tag{LR26}
\]

For a proof, fix any finite set of shifts, let R grow so that each
overlap fraction tends to one, and then increase that finite set.
This uses neither a critical exponent nor a pure-power normalization.
The standard critical divergence is the only additional asymptotic
input here; the prescribed critical free and plus states agree by
the already adopted critical continuity/uniqueness result.

Since `||w_R||_2^2=|B_R|`, LR25--LR26 yield

\[
 \boxed{
 \sup_{\Lambda\supset B_R}\sup_f
 \frac{\mathcal C_\Lambda(f)}{s_R}\longrightarrow0.}
 \tag{LR27}
\]

Thus this family cannot establish LR6 at any fixed rho<1 for all
large R. This remains true with exact local moments and an exact
optimization: improving numerical precision, enlarging the collar,
or changing only the linear coefficients cannot close the gap.

LR27 is a ceiling on a variational lower certificate for `s-q`,
not an upper bound on `s-q` itself and not a lower bound on q/s.
The true conditional variance can be much larger. The full Poisson
family LR9 still reaches it at every fixed finite domain.

## 7. What a growing residual hierarchy must add

Nonlinear functions U give new residual directions. More generally,
for a finite block B contained in Lambda and an explicit local
observable V, `V-P_B V` has zero conditional mean outside Lambda.
Any finite linear combination can replace F in LR6. Its recordwise
conditional kernel is exact; no finite-range approximation of the
original retained action is needed.

If residual basis functions F_1,...,F_m are fixed, set

\[
 c_j=E(SF_j),\qquad H_{jk}=E(F_jF_k).
 \tag{LR28}
\]

The captured variance is `2z^Tc-z^THz`. Adding basis functions never
decreases its supremum. When a block is added to an invertible old
Gram matrix, the usual Schur complement gives the exact extra gain.
Writing

\[
 H=\begin{pmatrix}H_0&B\\B^T&H_1\end{pmatrix},\qquad
 c=\binom{c_0}{c_1},\qquad
 Q=H_1-B^TH_0^{-1}B,\qquad
 r=c_1-B^TH_0^{-1}c_0,
\]

the increment is `r^T Q^{-1}r` when Q is invertible; on redundant
directions use the pseudoinverse on the support. This is an exact
same-law Gram calculation, not multiplication of independently
optimized capture factors. For certification one may instead retain
fixed rational coefficients and use the affine LR6 directly.

Nested physical collars also have the exact projection identity

\[
 q_\Lambda-q_\Gamma
 =E\{E(S\mid\sigma_{\Lambda^c})
       -E(S\mid\sigma_{\Gamma^c})\}^2\ge0,
 \qquad \Lambda\subset\Gamma.
 \tag{LR29}
\]

It identifies the outward prediction that a new layer must remove.
Neither LR29 nor the Schur complement supplies a uniform fraction
of that loss. LR27 says that a useful all-scale hierarchy must add
genuinely new nonlinear or block directions; extending only the
single-spin linear residual grid cannot do so.

## 8. Exact finite record, sources and next target

The new [checker](local-residual-capture-certificate.py) and
[report](local-residual-capture-certificate.json) certify the rational
finite-energy constants, the 18-site distance-two pattern, the
3-spaced geometry, and the positive mass lower bound. They do not
independently verify the conditional-variance or infinite-volume
arguments. The checker passed; no earlier certificate was rerun.

From this unit:

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/local-residual-capture-certificate.py
```

The first new finite target should use an explicitly nonlinear U or
a block residual that has a chance to retain a nonlocal fraction of
the source variance. A rational LR6 certificate would then pay BP's
actual capture premise. The quantitative gain and its propagation
are not established by the present note.

Sources and attribution:

- [BP](boundary-predictability-transfer.md), BP1--BP11 and BP24:
  the original boundary-predictability target, exact replica law,
  physical marginal constraints and existing merge margins. LR1--LR9
  provide a new one-copy variational interface to that same target.
- The DLR single-site equation is the original input direction's B1.
  The sparse Gram formula, strict residual mass, and optimized
  certificate obstruction are derived above without a new external
  correlation theorem.
- Duminil-Copin and Tassion,
  [A new proof of the sharpness of the phase transition for Bernoulli
  percolation and the Ising model](https://arxiv.org/html/1502.03050v3),
  Proposition 2.2, gives divergence of the critical plus-state
  susceptibility. That primary statement was read. Its application
  to the prescribed critical free state uses the critical uniqueness
  input already adopted by AT Section 8; no new uniqueness proof is
  claimed here.
- The current session-3 and session-4 status documents were checked
  read-only at the declared baseline. Their improved current exposure,
  marked-law, and screening estimates do not themselves bound this
  exterior projection. No such transfer is assumed.

The full conformal-limit proposition and all-scale Binder floor
remain open.
