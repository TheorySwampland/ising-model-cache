# Conditional spectral moments as finite response certificates

Date: 2026-10-28 (America/Los_Angeles). Exploration continued from main
`f6a4090f4d374749c4c7fc8757a9da56e3d029e4`. The root guide and this
unit's complete `ENTRY.md` were reread. Other units are read-only.
This is a forward derivation, not an independent audit or a
literature-priority claim. No new scale-uniform cubic-Ising spectral
regularity theorem is asserted.

## 1. Result and the missing quantitative input

The preceding response-code note recovers the conditional Hessian on
its represented source space. It does not show that this space contains
the strong directions of the full Hessian. This note supplies a finite
observable that would certify that missing implication.

For a positive covariance matrix `C`, an orthogonal low projection `P`,
and `Q=I-P`, the whole ordered spectrum differs from the low compressed
spectrum, with zeros appended, by at most `||QCQ||`. Therefore an upper
certificate for `tr((QCQ)^r)` controls the full spectrum. The weighted
moment `tr(W_s^2 C^r)` additionally bounds the actual source norm of
every vector in a strong spectral subspace. Eigenvectors need not be
selected in advance.

These moments have exact `2r`-replica polynomial representations.
The replicas share one exterior record and are independent only
**conditional on that record**. Full mixed interior DLR equations give
the product kernel. They do not remove its conditional denominators or
permit independent full-state replicas in its place. The replica-LP
framework is inherited; the new observable is the covariance cycle
and its weighted spectral consequence.

The additional interfaces are explicit: low covariance decoding plus
a tail-moment certificate controls the full strong spectrum; averaged
moments give finite-information selectors; higher distributional
moments pay for a record-dependent source resolution. A finite collar
has a stated error, and two physical scales can be placed in one
linear relaxation to formulate an actual induction target.

The observable is small on the already certified massive conditional
class, a calibration using inherited mass. An exact ferromagnetic
star example shows that unweighted mode counts and scalar Schur
bounds alone do not control source norms. The star is not the cubic
model. A useful weighted or discarded moment bound for the original
critical cube-interior kernel remains unproved.

Fourth-batch continuation:
[response-spectral-shell.md](response-spectral-shell.md) applies the
inherited conditional-film mechanism to the actual cube's one-layer
vertex shell. It approximates the full boundary covariance by that of
local nonlinear core predictors with `O(1/n)` operator error and
transfers strong spectral source norms with a vanishing weighted
error for `1/2<s<1`. The core predictor law is retained; the source
regularity target remains an estimate to prove on that law. The new
[collar-moment-stability.md](collar-moment-stability.md) also removes
the logarithm for each fixed polynomial cycle with its signed-probe
envelope costs retained, without paying the sum over a growing face
space automatically.

## 2. Finite covariance and the spectral bridge

Use the CH convention: `n=2^N`, `I_n={1,...,n}^3`, and the six outward
face coordinates give a vector `B` of length `d_n=6n^2`, with
`B_u=beta_c sigma_(x(u))`. A physical spin appearing in several
coordinates is the same spin in each occurrence. Set

\[
 Z=n^{-1/2}B,\qquad
 C_G=\operatorname{Cov}(Z\mid G)=n^{-1}H_G .
 \tag{SP1}
\]

Initially the law is the original critical state `mu`, and `G` is
the exterior-spin sigma-field. The cube kernel depends only on its
finite adjacent record `S`. Errors below concern `H/n`; multiply
by `n` for the unnormalized physical Hessian.

All algebra also applies to another law `nu`, using its **own**
conditional covariance. The ordinary-pair kernel has the inherited
BM37--BM38 bound

\[
 0\preceq C_G\preceq C_0 I
 \quad\text{uniformly in records and real linear fields}.
 \tag{SP2}
\]

An exterior reweighting `w(G)`, with a fixed linear interior source
if desired, remains in this class. An arbitrary nonlinear full-spin
tilt need not; (SP2) must then be supplied separately. The universal
finite bound `||C_G^nu||<=beta_c^2 d_n/n` always holds for these
bounded coordinates but is not independent of `n`.

Let `C` be any finite positive semidefinite matrix, `P` an orthogonal
projection of rank `k`, and write

\[
 A=PCP\big|_{\operatorname{ran}P},\quad D=QCQ,
 \quad\delta=\|D\|_{\rm op},\qquad Q=I-P.
 \tag{SP3}
\]

Append zeros to the eigenvalues of `A`. For every index,

\[
 \boxed{\quad
 0\le\lambda_j(C)-\lambda_j(A\oplus0)\le\delta .\quad}
 \tag{SP4}
\]

**Proof.** Decompose
`C=C^(1/2)PC^(1/2)+C^(1/2)QC^(1/2)`. The first summand has the
nonzero spectrum of `A`; the second is positive with norm `||QCQ||`.
The variational characterization of eigenvalues gives (SP4). This
avoids charging the off-diagonal block by its square-root norm.
In particular `lambda_(k+1)(C)<=delta`.

For an integer `r>=1`, define

\[
 T_{r,P}(G)=\operatorname{tr}[(QC_GQ)^r].
 \tag{SP5}
\]

Positivity gives `delta_G<=T_(r,P)(G)^(1/r)`. A uniform certificate
`T<=delta^r` therefore gives error `delta`. An averaged certificate
`E_nu T<=b` gives

\[
 E_\nu\left|
 \lambda_j(C_G)-\lambda_j(PC_GP\oplus0)\right|\le b^{1/r}.
 \tag{SP6}
\]

There is also a whole-subspace statement. For
`E_tau=1_[tau,infinity)(C)`, positivity gives `C>=tau E_tau` and

\[
 \boxed{\quad
 \|QE_\tau\|_{\rm op}^2\le\min\{1,\delta/\tau\}.\quad}
 \tag{SP7}
\]

Indeed `QCQ>=tau QE_tau Q` and
`||QE_tau||^2=||QE_tau Q||`. This does not identify individual
eigenvectors inside a repeated eigenvalue.

## 3. A source-weighted spectral certificate

Let `P_j` be the nested BM polynomial-source projections, with
`P_N=I`, `rank P_j<=6 r_p4^j`, and `R_j=P_(j+1)-P_j`.
Here `p` is the fixed polynomial degree and
`r_p=(p+1)(p+2)/2`; it is unrelated to the moment order `r`.
For `s>1/2`, use rational dyadic weights

\[
 W_s^2=P_0+\sum_{j=0}^{N-1}2^{\lceil2sj\rceil}R_j .
 \tag{SP8}
\]

This squared norm is between the squared BM source norm and twice
that norm. The ceiling allows rational coefficients when projections
are expressed in the rational polynomial-coordinate basis. Also

\[
 W_s^2\succeq I,\qquad W_s^2\succeq2^{2sJ}Q_J,\qquad
 \operatorname{tr}W_s^2\le12n^{2+2s},\quad Q_J=I-P_J.
 \tag{SP9}
\]

Define

\[
 \Phi_{r,s}(G)=\operatorname{tr}(W_s^2C_G^r)\ge0.
 \tag{SP10}
\]

Since `C^r>=tau^r E_tau`,

\[
 \boxed{\quad
 \operatorname{tr}(W_s^2E_\tau)\le\tau^{-r}\Phi_{r,s}.\quad}
 \tag{SP11}
\]

For every unit vector `u` in the strong spectral subspace,

\[
 \|W_su\|_2^2\le\tau^{-r}\Phi_{r,s},\qquad
 \|Q_JE_\tau\|_{\rm op}^2
 \le2^{-2sJ}\tau^{-r}\Phi_{r,s}.
 \tag{SP12}
\]

Use `uu^T<=E_tau` for the first inequality and the trace bound on
`Q_J E_tau` for the second. These statements address the missing
source-norm assumption in CH31--CH33.

The weighted moment also bounds the discarded moment:

\[
 \operatorname{tr}[(Q_JC_GQ_J)^r]
 \le\operatorname{tr}(Q_JC_G^rQ_J)
 \le2^{-2sJ}\Phi_{r,s}(G).
 \tag{SP13}
\]

For the first inequality, take eigenvectors of the compression and
sum the scalar spectral Jensen inequality
`(u^TCu)^r<=u^TC^ru`. No operator-monotonicity assertion about
`C -> C^r` is used. An averaged bound `E Phi<=B` consequently
gives the full-spectrum error

\[
 \varepsilon_J=B^{1/r}2^{-2sJ/r}.
 \tag{SP14}
\]

A strong-eigenvalue-only comparison is sharper. If
`lambda=lambda_1(C)>=tau`, let `u` be a unit top eigenvector.
Since `C>=lambda uu^T`, the Rayleigh quotient of
`P_Ju/||P_Ju||` is at least `lambda ||P_Ju||^2`. Equation (SP12)
therefore gives

\[
 \lambda_1(P_JCP_J)
 \ge\lambda-2^{-2sJ}\Phi_{r,s}\lambda^{1-r},
 \qquad\lambda\ge\tau .
 \tag{SP15}
\]

If `P_Ju=0`, the right side is nonpositive and the inequality still
holds. Uniform `Phi<=B` thus detects a top eigenvalue above `tau`
at error at most `B2^(-2sJ)tau^(1-r)`. A rank of order
`[B/(epsilon tau^(r-1))]^(1/s)` is sufficient for this specified
threshold. This is conditional on the weighted certificate, not
an established Ising regularity bound.

The moment order has a useful calibration: a microscopic sector
of operator norm `O(1/n)` contributes at most
`O(n^(2+2s-r))` to (SP10). Choosing `r>2+2s` suppresses that
sector. In particular `1/2<s<1,r=4` is compatible with the
existing source requirement and gives an eight-replica target.
The entire critical covariance is not assumed to be such a sector.

## 4. Exact common-record replicas and the linear feasible set

### 4.1 The law and the cycle observable

Let `eta` be the actual adjacent-record distribution and `K_S`
the finite interior Gibbs kernel. The required joint law is

\[
 \Pi_{2r}(dS,d\sigma^{(1)}\cdots d\sigma^{(2r)})
 =\eta(dS)\prod_{a=1}^{2r}K_S(d\sigma^{(a)}).
 \tag{SP16}
\]

Its density contains
`eta(S) prod_a exp(H(sigma^(a);S))/Z(S)^(2r)`.
Those conditional normalizers remain. Independent full-state
replicas would use independent exterior records and compute a
different moment.

Put `D_j=Z^(2j-1)-Z^(2j)`, `1<=j<=r`. Given `S`, the differences
are independent and

\[
 E[D_jD_j^{\mathsf T}\mid S]=2C_S.
 \tag{SP17}
\]

For a deterministic matrix `A`, matrix multiplication gives

\[
 \boxed{\quad
 \operatorname{tr}(AC_S^r)
 =2^{-r}E\left[(D_r^{\mathsf T}AD_1)
       \prod_{j=1}^{r-1}(D_j^{\mathsf T}D_{j+1})\mid S\right].
 \quad}
 \tag{SP18}
\]

Take `A=W_s^2` for (SP10). For (SP5), replace all differences by
`QD_j`, putting `Q` on every cycle edge. For a fixed high sector
`Q_L C Q_L`, first replace them by `Q_LD_j`.

Products of `q` cycles on disjoint replica groups represent `Phi^q`
with `2rq` copies, for integer `q>=1`. In original spin coordinates
the scalar prefactor is `[beta_c^2/(2n)]^(rq)`. Repeated physical
spins within a copy are reduced by `sigma_x^2=1`. The polynomial
coefficients can have either sign. Only its conditional expectation,
not its value on each configuration, is asserted nonnegative.

The `2r` count is necessary for a universal fixed-statistic lift
over arbitrary uncentered kernels: for one Bernoulli sign of mean
`m`, the target `(1-m^2)^r` has degree `2r` in `m`, whereas an
expectation of a fixed statistic of `k` independent copies has
degree at most `k`. A specialized conditional symmetry can reduce
a specialized count, but no such symmetry is assumed here.

### 4.2 Full mixed interior DLR and the record marginal

Use nonnegative atom probabilities on one common record and all
replica spins, with total mass one. For each interior site `x`
and copy `a`, impose

\[
 E_\Pi\left[
 \left(\sigma_x^{(a)}-
 \tanh\!\left\{h_x+\beta_c\sum_{y\sim x}
                                      \sigma_y^{(a)}\right\}\right)F
 \right]=0,
 \tag{SP19}
\]

where exterior neighbors come from the common record, and `F`
ranges over functions of that record and every spin except
`sigma_x^(a)`. These are linear equations in atom probabilities.
The actual law (SP16) satisfies them. Keeping a subset enlarges
the feasible set and retains valid upper bounds on the objective.

With all mixed rows, conditional on each record of positive mass,
every coordinate has the heat-bath probability of the product Gibbs
interior. The finite positive heat-bath chain has a unique invariant
law, namely that product. Thus the full feasible set is exactly
`eta(dS) prod_a K_S`, with arbitrary `eta` unless further marginal
conditions are imposed. This is the inherited RL9 mechanism.
Equal one-copy marginals or replica symmetry alone would not suffice.

A dual upper bound over this set is therefore **uniform in the
record**, a stronger assertion than an actual-state average. A
relaxation allowing arbitrary record weights cannot exploit a
claimed rarity of bad records without additional constraints.

### 4.3 Actual-state averages require the physical marginal

For a finite original free box `Lambda` around the cube, retain an
additional physical configuration `omega`; it defines `S(omega)`.
Attach the auxiliary interiors through `K_(S(omega))`. Impose
original finite-box DLR on the **physical marginal**, tested only
against functions of `omega`, and mixed interior DLR on each
auxiliary copy. At full finite resolution this forces

\[
 \mu_\Lambda^{\rm free}(d\omega)
       \prod_{a=1}^{2rq}K_{S(\omega)}(d\sigma^{(a)}).
 \tag{SP20}
\]

One must not impose the original heat-bath rule on an exterior
physical spin conditional on all auxiliary copies: those copies
change its posterior by the kernels and their normalizers. Such
invalid rows can exclude (SP20). The auxiliary mixed rows are
valid because their record is fixed by `omega`.

The legitimate marginal-only physical rows and mixed auxiliary
rows give the desired finite-box average of the cycle. Partial
relaxations contain it. Conditional denominators are retained
through the kernels rather than erased algebraically.

For beta in a certified interval, heat-bath coefficients are
rational in `t=tanh beta` with positive denominators. A dual
bound must hold throughout that interval, including the explicit
positive prefactor in (SP18). Sampled beta values are insufficient.

## 5. From the spectral moment to the existing response code

Suppose a code supplies a symmetric low matrix `Ahat_T` with
`||PC_GP-Ahat_T||<=e` for every record. CH8--CH10 supplies this
on the represented source space; CH26 gives the covariance-only
re-encoding, including the exceptional branch. By (SP4), ordered
eigenvalues of `Ahat_T` with zeros appended approximate the full
spectrum at error `e+delta_G`. If `u_T` maximizes its Rayleigh
quotient on the low space,

\[
 \boxed{\quad
 \lambda_1(C_G)\le u_T^{\mathsf T}C_Gu_T+2e+\delta_G .\quad}
 \tag{SP21}
\]

For a direction alone, use a fixed Euclidean `rho`-net on the
unit sphere of `ran P`, of cardinality at most `(1+2/rho)^k`.
This follows by disjoint radius-`rho/2` balls around a maximal
separated set. Select the point maximizing the true low Rayleigh
quotient. Under (SP2),

\[
 \lambda_1(C_G)\le u_T^{\mathsf T}C_Gu_T+2C_0\rho+\delta_G,
 \qquad H_\nu(T)\le k\log(1+2/\rho).
 \tag{SP22}
\]

Selection from the approximate matrix adds `2e`. Tie rules and
nets are fixed in advance. This is a finite certificate/existence
interface, not an efficient conditional-partition algorithm.

Fix `L<J` and target the high sector
`C_G^[L]=Q_L C_G^nu Q_L`. Its represented band is `P_J-P_L`.
Band vectors have zero mean on the level-`L` patches, so the BM
neutral-source bound applies at `ell=n2^(-L)`. Put

\[
 B_{r,s,L}=E_\nu\operatorname{tr}
                  [W_s^2(C_G^{[L]})^r].
 \tag{SP23}
\]

The inherited selector-information bound ES24a--ES24f, (SP13),
and (SP22) give

\[
 \begin{split}
 E_\nu\lambda_1(C_G^{[L]})\le{}&4c_\beta2^{-L}
 \left[D(\nu\Vert\mu)+k_{L,J}\log(1+2/\rho)
                                  +\tfrac12\log2\right]\\
 &+2C_0\rho+B_{r,s,L}^{1/r}2^{-2sJ/r},
 \quad k_{L,J}=\operatorname{rank}(P_J-P_L),
 \end{split}
 \tag{SP24}
\]

where `c_beta=5 beta_c/4` is inherited from BM. For decoded-matrix
selection add `2e`. The covariance and averaging law are `nu`'s
own throughout. Finite information is paid by the selector label;
it is not assigned to an arbitrary continuous eigenvector.

The terms need not be simultaneously small: `k_(L,J)` can grow
as `4^J`, while the neutral coefficient is only `2^(-L)`.
Microscopic tile size cannot be chosen independently of the
represented band. Equation (SP24) is an explicit test for a
proposed encoder, not a strict contraction theorem.

## 6. Adaptive resolution and its information threshold

The fixed projection above requires only a first moment. Higher
distributional control pays for a different certified resolution
on each record. Assume (SP2) and

\[
 E_\nu[\Phi_{r,s}^{\,q}]\le M_q,\qquad q>0,
 \tag{SP25}
\]

and set `b=M_q^(1/q)>0` (the zero case has `C_G=0` almost surely).
For a target discarded norm `delta>0`,
choose an integer `J_0>=0` with
`b2^(-2sJ_0)<=delta^r`. Define

\[
 K(G)=\left\lceil\frac{
       \log_2(\max\{1,\Phi_{r,s}(G)/b\})}{2s}\right\rceil,
 \qquad J(G)=\min\{N,J_0+K(G)\}.
 \tag{SP26}
\]

If `J_0>=N`, take `J=N` directly. Equation (SP13) implies
`||Q_J C_G Q_J||<=delta` on every record. The cap causes no
problem because `Q_N=0`. Markov gives

\[
 \nu\{K\ge k\}\le a^{k-1},\qquad k\ge1,
 \qquad a=2^{-2sq}.
 \tag{SP27}
\]

For `1<=t<1/a`, tail summation yields

\[
 E t^K\le\frac{t(1-a)}{1-ta},\qquad
 E[Kt^K]\le\frac{t(1-a)}{(1-ta)^2},\qquad
 H(K)\le\left(1+\frac1{1-a}\right)\log2.
 \tag{SP28}
\]

The last inequality compares the law of `K` with the geometric
reference `2^(-k-1)` and uses `E K<=1/(1-a)`. It is a bound on
ordinary discrete entropy, not on differential entropy.

Encode the selected resolution and the maximizing point of a
fixed `rho`-net at that resolution. Since
`k_J<=6r_p4^(J_0+K)`, (SP22) supplies a uniform near-top error
`delta+2C_0 rho`, and

\[
 \boxed{\quad
 H_\nu(T)\le
 \left(1+\frac1{1-a}\right)\log2
 +6r_p4^{J_0}\frac{4(1-a)}{1-4a}\log(1+2/\rho),
 \qquad q>1/s .\quad}
 \tag{SP29}
\]

The alphabet can grow with the rare selected resolution, but this
expected information bound is independent of microscopic `n`
when the displayed inputs are fixed. The level label is included.

For the entire covariance matrix, round each symmetric entry on
the level-`J` space to mesh `2e/k_J`. Its operator error is at
most `e`, with log alphabet bounded by

\[
 \frac{k_J(k_J+1)}2\log(3+C_0 k_J/e).
 \tag{SP30}
\]

Its expectation is bounded independently of `n` when `q>2/s`:
use (SP28) at `t=16` and
`log(3+C_0 k_J/e)<=log(3+6r_p C_0 4^J_0/e)+K log4`.
For example, with `K_*=6r_p4^J_0` and
`L_*=log(3+C_0K_*/e)`, a valid upper bound on the matrix-label
entropy conditional on `J` is

\[
 K_*^2\left[
 L_*\frac{16(1-a)}{1-16a}
 + (\log4)\frac{16(1-a)}{(1-16a)^2}\right].
 \tag{SP30a}
\]

Add the level entropy in (SP28). The sufficient moment thresholds
differ because a direction net has log size linear in dimension,
whereas the full matrix net has log size quadratic in dimension.
No claim that these generic thresholds are optimal is made.

For the high-sector version of (SP24), choose `J_0>=L+1` and use
nets of `ran(P_J-P_L)` (with `L<N`). The tail term becomes
`delta`, and the fixed-dimensional entropy is replaced by (SP29).
The neutral coefficient remains `2^(-L)`; the growth of `4^J_0`
has not disappeared.

For integer `q`, (SP25) is the linear `2rq`-replica target of
Section 4. For example `s=3/4,r=4` uses eight copies for the
first weighted moment, sixteen for the `q=2` adaptive direction
bound, and twenty-four for the `q=3` matrix-code bound. These
describe the general conditional-polynomial method, not numerical
sizes already reached by the current star LP.

### Tilt scope

For an exterior-only reweighting with
`||dnu/dmu||_(L^2(mu))<=A`, the conditional kernel is unchanged,
and Cauchy--Schwarz gives
`E_nu Phi^q<=A (E_mu Phi^(2q))^(1/2)`.
A relative-entropy bound alone does not transfer a finite power
moment this way. An exponential-moment certificate would be needed
for the corresponding entropy variational argument. For an
arbitrary full-spin tilt the covariance itself changes, so even
this record-law transfer is unavailable without a kernel comparison.
The selector-information inequality still concerns the tilt's own
covariance; it does not provide its missing weighted-moment bound.

## 7. Finite collar accuracy and an actual two-scale target

### 7.1 A conservative explicit collar cost

Let `eta_Lambda` be the adjacent-record marginal in a finite
zero-field free box. Suppose every point of `S` is at least
distance `R` from its exterior, and let `m_R^+` be a finite
plus-boundary magnetization upper bound for a centered box of
that radius. Monotone plus/minus coupling gives

\[
 \|\eta-\eta_\Lambda\|_{\rm TV}\le |S|m_R^+,
 \tag{SP31}
\]

where `eta` is the actual critical record marginal. Both laws
are bracketed by the same extremal boundary kernels. A discrepancy
at a site costs at most its plus magnetization, and a union bound
over `S` proves (SP31). Critical uniqueness gives convergence as
`R` grows; no scale-uniform rate in `n` is assumed.

For a supplied all-record operator bound `Cbar_n`,

\[
 0\le\Phi_{r,s}^q\le F_{n,r,s,q}
 :=[\bar C_n^r\operatorname{tr}W_s^2]^q .
 \tag{SP32}
\]

One can always take `Cbar_n=beta_bar^2 d_n/n` for a certified
upper bound `beta_bar` on `beta_c`. The uniform `C_0` is better
when a usable numerical enclosure has been supplied. Thus a
finite-box LP upper bound `U_(Lambda,q)` obtained from (SP20)
certifies

\[
 \boxed{\quad
 E_\mu\Phi_{r,s}^q
 \le U_{\Lambda,q}+F_{n,r,s,q}|S|m_R^+ .\quad}
 \tag{SP33}
\]

For additive moment error `zeta`, the declared collar condition is
`|S|m_R^+<=zeta/F_(n,r,s,q)`. For `q=1` its effect on the
averaged spectral error is at most `zeta^(1/r)`; the sharper
weighted version retains the factor `2^(-2sJ/r)`. For adaptive
resolution it enters through
`b=(U_(Lambda,q)+zeta)^(1/q)` and hence `J_0`. These formulas
pay physical collar, source resolution and information separately.

This can be expensive. It is a safe finite interface, not a sharp
collar claim. The companion `replica-collar-width.md` controls
normalized source fourth moments through conditional concentration;
its bounds are not automatically assigned to this signed cycle.

### 7.2 A linear comparison of two physical scales

For nested cubes of sides `n` and `2n`, keep **one** physical
configuration in a surrounding free box. Its two adjacent records
may be strongly dependent. Attach separate auxiliary replica
families to the two records through their correct Gibbs kernels.
Use marginal-only physical DLR and mixed auxiliary rows as in
Section 4.3.

Both `E Phi_n^q` and `E Phi_(2n)^q` are linear objectives of
this feasible joint law. A dual certificate for

\[
 E\Phi_{2n}^{\,q}-a E\Phi_n^{\,q}\le b_n,
 \qquad0\le a<1,
 \tag{SP34}
\]

with the two explicit collar errors added in absolute value,
would give a legitimate finite induction step. The separate
families are independent conditional on the physical configuration;
their physical records are not made independent. Both conditional
normalizers remain in the represented law.

A certificate family valid at every dyadic scale, with bounded
`b_n`, would imply
`sup M_q<=max{M_(q,n0),sup b_n/(1-a)}` by iteration of
`M_(q,2n)<=aM_(q,n)+b_n`. At `a=1`, summable positive errors
would suffice. Finitely many numerical scales do not prove that
family. No successful critical-cube certificate for (SP34) has
been constructed here.

## 8. Calibration on the already massive conditional object

Session 2's BCL2 conditions on **all open-cell interior spins**
and integrates the remaining separator pair graph. Its adopted
row bound is `chi=105`, uniform over ordinary records, real
fields and weakened bonds. If a surface vector samples these
separator spins with coordinate multiplicity at most `m_*`,

\[
 \|C_G^{\rm sep}\|\le\frac{\beta_c^2m_*\chi}{n}.
 \tag{SP35}
\]

Therefore (SP9) gives

\[
 \boxed{\quad
 \Phi_{r,s}^{\rm sep}(G)
 \le12(\beta_c^2m_*\chi)^r n^{2+2s-r}.\quad}
 \tag{SP36}
\]

For `s=3/4,r=4` this is a uniform `O(n^(-1/2))` weighted
moment. The weak checkerboard conditional class adopted in
session 8's NF4 has the analogous consequence using its constant
covariance bound. These are direct calibrations against inherited
mass or weak-influence estimates.

The conditional covariance in (SP35) is **not** (SP1): the
conditioned and integrated spins have exchanged roles. The strong
critical interior marginal remains in BCL3. Substituting (SP35)
for the cube-interior covariance would remove the unresolved
response by changing the problem; no such substitution is made.

## 9. Unweighted spectral counts do not pay the source norm

This exact example concerns a different graph. It tests what
scalar covariance inequalities imply, not the cubic Ising model.

Let `n>=2` be dyadic, with `n^2` observed spin labels on an
`n` by `n` square. Let `epsilon_i` alternate in a checkerboard
pattern. Introduce one uniform latent sign `Y`. Given `Y`,
take the observed signs independent with

\[
 E[\sigma_i\mid Y]=a_iY,\qquad
 a_i=\frac1{2\sqrt n}(1+\tfrac12\epsilon_i).
 \tag{SP37}
\]

This is exactly a zero-field ferromagnetic star with couplings
`J_i=atanh(a_i)`. Its observed covariance and normalized form are

\[
 H=\operatorname{diag}(1-a_i^2)+aa^{\mathsf T},\qquad C=H/n.
 \tag{SP38}
\]

Each observed leaf has a uniformly nondegenerate one-site
conditional. For arbitrary real fields on the star, its conditional
mean given `Y` is `u_i+b_iY`, where
`0<=b_i=[tanh(h_i+J_i)-tanh(h_i-J_i)]/2<=a_i`.
Off-diagonal covariances are `b_i b_j Var(Y)<=a_i a_j`, and
diagonal variances are at most one. Hence the same all-field
Schur bound holds:

\[
 \|C\|\le n^{-1}+3/8\le7/8.
 \tag{SP39}
\]

At zero field `H_ij<=9/(16n)` off the diagonal, so on the
square it also satisfies
`H_ij<=(9/8)/(1+dist_1(i,j))`. These are the same types of
positivity, entrywise upper envelope and normalized scalar
curvature used in generic mode-count estimates. They do not
encode the cubic graph's local geometry.

Set `e_i=1/n` and `f_i=epsilon_i/n`; these are orthonormal.
Their span is invariant, and the normalized matrix on it is

\[
 C\big|_{\langle e,f\rangle}=
 \begin{pmatrix}
  \tfrac14+d_n&\tfrac18(1-2/n^2)\\
  \tfrac18(1-2/n^2)&\tfrac1{16}+d_n
 \end{pmatrix},\qquad d_n=\frac1n-\frac5{16n^2}.
 \tag{SP40}
\]

The remaining invariant subspace has eigenvalues at most `1/n`,
whereas the first diagonal entry in (SP40) is larger than `1/n`.
Thus the full top eigenvalue is in this two-dimensional span and
is at least `1/4`. Write the unit top
eigenvector as `cos(theta)e+sin(theta)f`, with
`0<theta<pi/4`. Then
`tan(2theta)=(4/3)(1-2/n^2)>=2/3`, so
`sin^2(theta)>1/16`, since `3/sqrt(13)<7/8`.

For the degree-zero dyadic frame, `f` lies in the finest detail
space and `e` in the coarsest constant space. Thus

\[
 \|W_su_{\rm top}\|^2\ge\frac1{16}(n/2)^{2s}.
 \tag{SP41}
\]

On the other hand the normalized rank-one term in (SP38) has
norm `5/16`, and the remaining diagonal matrix is bounded by
`I/n`. All eigenvalues except the first are at most `1/n`.
For every integer `r>=2`,

\[
 \operatorname{tr}(C^r)\le1+(n^2-1)n^{-r}\le2.
 \tag{SP42}
\]

The unweighted spectral moments and number of strong modes stay
bounded, but the strongest direction has a source norm diverging
as a power of `n`. Its weighted moment (SP10) correspondingly
diverges. Spatial weighting or a discarded projection must
therefore enter the desired observable. The example has one
high-degree latent vertex and nonlocal labeled edges. It is not
the nearest-neighbor cubic model and refutes no Ising-specific
locality statement or prospective certificate (SP34).

## 10. Sources, ownership and the next certificate

The spectral inequalities, covariance cycle, adaptive information
thresholds and star calculation are derived above. They expose a
checkable missing input, not a new primary correlation theorem.

Inherited interfaces:

* [response-code-hessian.md](response-code-hessian.md), CH8--CH15,
  CH26--CH33: low covariance decoding, hard-code mean mixing,
  covariance-only alphabet, and the source-space gap.
* [entropy-controlled-boundary-stencils.md](entropy-controlled-boundary-stencils.md),
  ES24a--ES24f: the neutral-probe selector-information inequality.
* [replica-bootstrap-lift.md](replica-bootstrap-lift.md), RL8--RL9,
  RL20: probability positivity, mixed-DLR product kernels, and
  continuous-parameter dual scope. Section 4 specializes this prior
  framework to a common record and the covariance cycle.
* [replica-collar-width.md](replica-collar-width.md), CW3--CW17:
  source-weighted collar widths for fourth moments and normalized
  responses. These are different objectives from (SP18).
* [Session 2, balaban-boundary-mode.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md),
  BM5--BM18 and BM37--BM44: neutral-flow MGF, source frame and
  all-real-background scalar Schur bound.
  [balaban-response-code.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-response-code.md),
  BRQ4--BRQ13: existing moment labels and represented source class.

New-source scope checked at the starting main above:

* [Session 2, balaban-core-localization.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-core-localization.md),
  blob `a74a82d74f87a14250726da3ca7ccb5c8c8b834b`, BCL2--BCL3:
  massive separator kernel conditional on all interiors, with
  the strong interior marginal retained. It supplies only the
  reversed-conditioning calibration (SP35)--(SP36).
* [Session 5, spatial-information-localization.md](../../critical-3d-ising-conformal-limit-phase-2-session-5/work/spatial-information-localization.md),
  blob `4d6428bf6f42a3f80abec200d97ba471347ff973`, SI23--SI32:
  Gaussian conditional information-to-score comparison. This does
  not supply the weighted covariance moments in (SP10).
* [Session 5, gaussian-block-renormalization.md](../../critical-3d-ising-conformal-limit-phase-2-session-5/work/gaussian-block-renormalization.md),
  blob `e173d99511355d678bc3d3405374b66f421bd07a`, GF32--GF35:
  surviving physical magnetic information and the distinction
  between natural observation and corrected source generation.
* [Session 8, observable-channel-flow.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/observable-channel-flow.md),
  blob `167b57acea2fb76c56aad5b07a799cca05412e64`, OC23--OC24:
  a finite-rank Fisher obstruction for declared macroscopic even
  scores, distinct from the covariance source-space target here.
  Information reduction alone is not retained-law contraction.
* [Session 8, nonlinear-fiber-comparison.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/nonlinear-fiber-comparison.md),
  blob `11285aa00d6eb14ce79b5f81f6f59b53879ac722`, NF3--NF4:
  a controlled nonlinear conditional kernel and its all-real-source
  curvature bound with the retained Ising marginal held fixed.
  It gives a weak-kernel calibration, not control of that marginal.

The next useful computation is an upper dual bound for (SP5) on
a specified physical cube and discarded projection, or for (SP10)
with `1/2<s<1,r=4`, using the actual common-record feasible set.
A source-weighted two-scale inequality (SP34) would turn finite
facts into the uniform regularity missing from CH. This note
provides no successful critical-scale dual bound, strict
retained-law contraction, or conformal-limit theorem.

### Publication-time posterior-chart scope

A bounded source-scope reading at main
`7300a134db0c6fc3c7d7b07a017978fdd36007eb` included session 2's
[posterior chart](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-posterior-chart.md)
(blob `97c1a82210ca9ffb0fb7397dcf97abe4bc1f9cbc`, BPC2, BPC11--BPC12,
BPC23--BPC26),
[adaptive reveal](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-adaptive-reveal.md)
(blob `187c02df8b82c3c81cc5a937090c21afc6f7e127`, BAR27--BAR28),
[local decoder](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-local-decoder.md)
(blob `0644f26c8c7d61fa3f3d474629a382b74dad4928`, BLD2, BLD23), and
[conditional polymers](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-conditional-polymers.md)
(blob `1e9160fcf8e0011577b41b29defd6ddb8694d56a`, BCP1--BCP6,
BCP43--BCP45 and Section 10). These supply uniform conditional
exceptional-event and nonlinear positive-insertion budgets on a
retained-good chart, predictable raw-spin reveals with ordinary
residual pair kernels, and normalized finite-window local decoding.
In particular, the nonlinear scope is not limited to linear fields:
specified nonnegative bounded exceptional insertions have a separate
controlled construction. That result retains the strong interior
marginal and concerns the separator kernel conditional on interiors.
It does not provide (SP10)/(SP25) for the opposite, cube-interior
conditional covariance. The source qualifications here remain:
BPC23--BPC26 distinguish global event reweighting from a conditional
Laplace factor, BAR28 requires an actual linear-spin posterior, and
the positive-insertion construction does not assign the scalar
curvature bound (SP2) to arbitrary nonlinear hidden tilts. No proof
or earlier certificate was rechecked in this publication-time reading.
