# Nonlinear capture flow and an executed cubic generator certificate

Date: 2026-10-29 (UTC). Read baseline:
`main@1b06ccbc400418ef9e568767ae95ea48c3e18d9f`.
The repository guide, complete unit ENTRY, exact problem, and the
BP/LR capture notes were read. This is a new author derivation and
new finite computation. No unchanged certificate was rerun, no
other unit was edited, and no independent review is claimed.

## 1. Outcome

The linear-residual obstruction in
[local-residual-capture.md](local-residual-capture.md) (LR) does not
make the one-copy capture method empty. This note executes an
explicit **cubic generator trial** on an original finite cubic
prism, proves that it crosses a capture threshold unavailable to
the entire linear-residual family on that same graph, and describes
a source-specific dynamical/moment hierarchy for growing domains.

Let H be the free `2 x 2 x 3` nearest-neighbor prism. Let S be the
sum of the four spins in its first face, let D consist of its first
two layers, and retain the actual four-spin record in its last
layer. Put

\[
 s=E_H S^2,\qquad
 q=E_H\{E_H(S\mid\sigma_{H\setminus D})^2\}.
 \tag{NF1}
\]

There is an explicit degree-three spin polynomial `U_t`, whose
coefficients are rational quadratic polynomials in `t=tanh beta`,
such that `F_t=-L_D U_t` obeys, throughout
`101/500 <= t <= 1/4`,

\[
 \boxed{
 E_H(2SF_t-F_t^2)
   >\left(\frac{35}{36}+\frac1{2000}\right)s,
 \qquad
 \frac qs<\frac{491}{18000}<\frac1{36}.}
 \tag{NF2}
\]

Every kernel and average here belongs to that same finite physical
law. The new exact checker uses all 4096 spin configurations and a
degree-40 Bernstein certificate on the whole interval. It does not
replace the original exterior distribution by a chosen record.

At `t=1/4`, the optimum over **all eight** linear single-site
residual coefficients leaves an uncertified variance fraction
greater than `1/36`. The following decimals are only displays of
exact fractions saved in the report:

| Quantity at `t=1/4` | Fraction of the source variance |
|---|---:|
| Smallest residual bound from the full linear-residual family | `0.0296058041551714` |
| Residual bound from the fixed cubic trial | `0.0269686636027620` |
| Actual predictable fraction `q/s` | `0.0261485420978481` |

The cubic directions therefore supply a strict, executed gain,
including a threshold crossing. This is a finite free-prism result;
it is **not** the infinite critical-state BP capture premise on a
growing cube or on the earlier 32-spin merge.

There is also an exact restriction on a constructive nonlinear
route. If all sites in an arbitrary finite collar are updated at
unit heat-bath rates and the trial is obtained by evolving the
source for time `u`, then capture of a fraction `1-rho` requires

\[
 \boxed{
 u\ge \frac{(1-\rho)s}{2\sum_i w_i^2 a_i},
 \qquad
 a_i=E\operatorname{Var}(\sigma_i\mid\sigma_{\{i\}^c})\le1.}
 \tag{NF3}
\]

For a growing equal-spin block at criticality, `s/|B| -> infinity`,
so a fixed evolution time cannot work, even with an arbitrarily
large collar. The evolved trial is generally nonlinear; NF3 is
not confined to LR's linear trial space. A block-update version
below quantifies the corresponding time-versus-block-size tradeoff.
Neither restriction rules out the true capture inequality.

## 2. A self-adjoint flow in the original conditional experiment

Work either in the specified infinite critical free state or first
in a finite ambient free graph. Let Lambda be a finite update
domain containing the support of
`S=sum_i w_i sigma_i`. The weights may have either sign in this
section. All expectations use the original physical law mu at a
fixed coupling. Write

\[
 m=E_\mu(S\mid\sigma_{\Lambda^c}),\qquad
 s=E_\mu S^2,\qquad q_\Lambda=E_\mu m^2.
 \tag{NF4}
\]

As in LR, `P_i` is the conditional-expectation operator that
resamples just sigma_i with every other physical spin fixed. Set

\[
 A=-\mathcal L_\Lambda
    =\sum_{i\in\Lambda}(I-P_i),\qquad
 T_u=e^{-uA},\quad u\ge0.
 \tag{NF5}
\]

Each `P_i` is an orthogonal projection on `L^2(mu)`. Consequently
A is self-adjoint and

\[
              0\preceq A\preceq |\Lambda|I.
 \tag{NF6}
\]

This is an operator statement about conditional-expectation
updates, not a Loewner assertion about Ising covariance matrices.
Every fixed exterior record gives a finite, full-support Ising
kernel. A function fixed by all single-site updates in Lambda is
constant as a function of its interior spins. Thus `ker A` is
exactly the space of exterior-measurable functions, and the
orthogonal projection onto it sends S to m.

The trial

\[
                    F_u=(I-T_u)S
 \tag{NF7}
\]

has zero conditional mean given the exterior. Both terms in NF7
use the same record, and each conditional kernel is stationary
for the evolution. Expanding its LR objective and using
self-adjointness gives the exact capture identity

\[
 \begin{split}
 \mathcal C_u
  &:=2E(SF_u)-EF_u^2\\
  &=s-\langle S,T_{2u}S\rangle.
 \end{split}
 \tag{NF8}
\]

Let `nu_S` be the finite spectral measure of A seen by S:
`<S,f(A)S>=integral f(lambda) nu_S(dlambda)`.
Its total mass is s and its atom at zero is exactly `q_Lambda`.
Therefore

\[
 \boxed{
 \mathcal C_u=\int(1-e^{-2u\lambda})\,\nu_S(d\lambda),
 \qquad
 s-q_\Lambda-\mathcal C_u
   =\int_{(0,|\Lambda|]}e^{-2u\lambda}\,\nu_S(d\lambda).}
 \tag{NF9}
\]

In particular, the capture increases monotonically to the exact
conditional variance as `u -> infinity`, and

\[
 \frac{d}{du}\mathcal C_u
   =2\langle T_uS,A T_uS\rangle\ge0.
 \tag{NF10}
\]

In the stationary conditional heat-bath process, NF8 is equivalently
`s-E[S(0)S(2u)]`. Its initial law is mu and the exterior is held
fixed along the process. Replacing that process by independently
sampled full states would destroy the plateau `q_Lambda`.

NF9 is a useful constructive organization, rather than a supplied
mixing bound. The needed low-frequency source mass and its decay
at a time compatible with the growing collar remain unknown.

## 3. Finite polynomial filters are affine one-copy certificates

For a fixed polynomial

\[
 p(\lambda)=\sum_{j=1}^r\alpha_j\lambda^j,
 \qquad F=p(A)S,
 \tag{NF11}
\]

the condition `p(0)=0` makes F conditionally centered. Define the
source moments

\[
 \mu_k=\langle S,A^kS\rangle,\qquad
 c_j=\mu_j,\qquad H_{jk}=\mu_{j+k},
       \quad 1\le j,k\le r.
 \tag{NF12}
\]

Then

\[
 \boxed{
 2E(SF)-EF^2=2\alpha^T c-\alpha^T H\alpha,
 \qquad
 q_\Lambda\le s-2\alpha^Tc+\alpha^TH\alpha.}
 \tag{NF13}
\]

H is a Gram matrix, and c is in its range: if `z^T H z=0`,
then `sum_j z_j A^j S=0` in `L^2(mu)`, hence `z^T c=0`.
At exact known moments, the optimum is consequently

\[
 \sup_\alpha\{2\alpha^Tc-\alpha^TH\alpha\}
       =c^T H^\dagger c,
 \qquad
 \inf_{r_0(0)=1,\,\deg r_0\le r}
        \int r_0(\lambda)^2\,\nu_S(d\lambda)
       =s-c^T H^\dagger c.
 \tag{NF14}
\]

The right side is an upper bound on the spectral atom at zero,
with a completely specified finite moment objective. This is a
Krylov moment construction; it does not assert that truncated
physical moment constraints determine the moments in NF12.

For rigorous bootstrap use, fix the coefficients alpha first.
The row

\[
 E\{2S p(A)S-[p(A)S]^2-(1-\rho)S^2\}\ge0
 \tag{NF15}
\]

is then affine in the physical one-copy probabilities. The
heat-bath coefficients are explicit rational functions of
`t=tanh beta`. Their denominators are positive on the adopted
compact interval. One must certify their parameter dependence;
optimizing alpha and unknown physical moments jointly is not an LP.

This hierarchy also has a direct spatial meaning. A heat-bath
update at a site on which an observable does not depend contributes
zero. Applying A once enlarges the support of a spin polynomial
by at most one nearest-neighbor layer. Thus `A^r S` is supported
within the r-neighborhood of the original source. If Lambda
contains its `(r-1)`-neighborhood, the expression is independent
of any additional collar sites. The last application may depend
on the adjacent exterior spins through its exact heat-bath
coefficients, as LR allows. This gives a finite local construction
without tabulating the entire conditional Poisson solution.

### A stable source-specific filter

The moments can also be organized with a declared spectral cutoff.
Write `L=|Lambda|`, choose `0<gamma<L`, and let `T_r` be the
degree-r Chebyshev polynomial. Define

\[
 a=\frac{L+\gamma}{L-\gamma},\qquad
 R_r(\lambda)=
 \frac{T_r((L+\gamma-2\lambda)/(L-\gamma))}{T_r(a)},
 \qquad p_r=1-R_r.
 \tag{NF16}
\]

Here `R_r(0)=1`. On `0<=lambda<=gamma`, its argument lies
between 1 and a, so `0<=R_r<=1`. On `gamma<=lambda<=L`,
its absolute value is at most

\[
 \epsilon_r=\frac1{T_r(a)}
   \le 2\exp[-2r\sqrt{\gamma/L}].
 \tag{NF17}
\]

Indeed `T_r(a)=cosh(r arcosh a)` and
`arcosh a=2 atanh sqrt(gamma/L)>=2 sqrt(gamma/L)`.
These explicit formulas prove the bound without a mixing theorem.
The associated residual error satisfies

\[
 \boxed{
 0\le \|R_r(A)S\|_{L^2(\mu)}^2-q_\Lambda
  \le\nu_S((0,\gamma))
       +\epsilon_r^2\nu_S([\gamma,L]).}
 \tag{NF18}
\]

Thus the relevant spectral input is the small-eigenvalue mass of
this source, rather than a uniform gap for every interior
observable and every exterior record. NF18 does not estimate that
mass; it states precisely what a finite moment filter can leave
unresolved. The crude norm L also pays for the number of update
sites and need not give an efficient large-domain degree.

## 4. A necessary time scale, including nonlinear block updates

Since `1-e^{-2u lambda}<=2u lambda`, NF9 gives

\[
 \mathcal C_u\le2u\mu_1,
 \qquad
 \mu_1=\langle S,AS\rangle
       =\sum_{i\in\Lambda}
          E\operatorname{Var}(S\mid\sigma_{\{i\}^c})
       =\sum_i w_i^2 a_i.
 \tag{NF19}
\]

This proves NF3. All updates outside the source have zero initial
Dirichlet contribution. Increasing the collar therefore does not
increase the rightmost quantity in NF19. The evolution itself
can involve arbitrarily many nonlinear spin functions; NF19 is
not a claim that it stays in the linear residual space.

For `S_R=sum_{i in B_R}sigma_i`, let
`chi_R=s_R/|B_R|`. At the stipulated critical point LR26 records
the inherited susceptibility divergence `chi_R -> infinity`.
Since `a_i<=1`, any time for which
`C_u>=(1-rho)s_R` must obey

\[
 \boxed{u\ge\frac{1-\rho}{2}\chi_R\longrightarrow\infty.}
 \tag{NF20}
\]

This lower bound uses no critical exponent and no dynamical
scaling ansatz. It does not estimate the sufficient time, nor
does it imply that `q_Lambda/s_R` is large.

The same argument applies to conditional resampling of entire
blocks. If a partition of Lambda into finite blocks B is updated
at rate one per block, set

\[
 A_{\rm bl}=\sum_B(I-P_B),
 \qquad
 \mu_1^{\rm bl}
       =\sum_B E\operatorname{Var}(S_B\mid\sigma_{B^c}),
 \quad S_B=\sum_{i\in B}w_i\sigma_i.
 \tag{NF21}
\]

The finite full-support block chain has the same exterior kernel,
so NF8--NF10 and NF19 hold with `A_bl`. For nonnegative weights,
the inherited arbitrary-field covariance comparison used in BP5
gives

\[
 \mu_1^{\rm bl}\le
        \sum_B\operatorname{Var}^{\rm f}_B(S_B).
 \tag{NF22}
\]

Suppose the equal-spin source block is exactly tiled by k congruent
ell-cubes; additional update blocks outside the source contribute
zero. Put
`chi_ell^f=Var^f_{I_ell}(sum sigma)/ell^3`.
Then `|B_R|=k ell^3` and

\[
 \boxed{
 \mathcal C_u^{\rm bl}
    \le2u\,|B_R|\chi_\ell^{\rm f},
 \qquad
 u\ge\frac{1-\rho}{2}
             \frac{\chi_R}{\chi_\ell^{\rm f}}
       \quad\hbox{if }\mathcal C_u^{\rm bl}\ge(1-\rho)s_R.}
 \tag{NF23}
\]

The update rate in NF23 is explicitly one per block. For fixed
ell, the free finite-block susceptibility is finite, so bounded
time still cannot capture a fixed fraction at all scales. Growing
blocks can increase this initial response budget. No comparison
between their growth and the required sufficient time is supplied.
The inequality is necessary for this flow, not a general upper
bound on every nonlinear trial or on the true conditional variance.

## 5. The executed cubic prism trial

### Geometry and fixed coefficients

Use zero-based coordinates with vertex number

\[
        i=x+2y+4z,\qquad x,y\in\{0,1\},\quad z\in\{0,1,2\}.
 \tag{NF24}
\]

Every distance-one pair inside the prism has the original coupling
beta, and there are no other edges. There are 12 original spins
and 20 bonds. The update domain is `D={0,...,7}`, the source is
`S=sigma_0+...+sigma_3`, and the exterior record is
`(sigma_8,...,sigma_11)`.

Let O_A be the orbit of a subset A of D under reflections in the
two square coordinates and their exchange, without changing z.
For the following twelve representatives, define

\[
 U_t(\sigma)=\frac1{2000000}
        \sum_A b_A(t)\sum_{B\in O_A}\prod_{i\in B}\sigma_i.
 \tag{NF25}
\]

The exact polynomials `b_A(t)=b_0+b_1 t+b_2 t^2` are:

| Representative A | Orbit size | `b_0` | `b_1` | `b_2` |
|---|---:|---:|---:|---:|
| `{0}` | 4 | 2782474 | -5631640 | 44964800 |
| `{4}` | 4 | 789886 | -7773960 | 43934400 |
| `{0,1,2}` | 4 | -12788 | 144560 | -438400 |
| `{0,1,4}` | 8 | -15132 | 169080 | -504000 |
| `{0,1,6}` | 8 | -25486 | 279800 | -811200 |
| `{0,3,4}` | 4 | -28000 | 311320 | -923200 |
| `{0,3,5}` | 4 | -83218 | 963720 | -3179200 |
| `{0,4,5}` | 8 | -19060 | 207920 | -592000 |
| `{0,4,7}` | 4 | -20522 | 221640 | -622400 |
| `{0,5,6}` | 4 | -59944 | 664760 | -1956800 |
| `{0,5,7}` | 8 | -25668 | 280400 | -806400 |
| `{4,5,6}` | 4 | -20276 | 220880 | -627200 |

These numbers define a trial; no floating-point optimum is an
assumption of the proof. They were selected by a small exploratory
search and then fixed before exact certification.

For a monomial `sigma_B=prod_(i in B) sigma_i`, the exact generator
action is

\[
 A\sigma_B
     =|B|\sigma_B
       -\sum_{i\in B}\sigma_{B\setminus\{i\}}
           \tanh\left(\beta\sum_{j\sim_H i}\sigma_j\right).
 \tag{NF26}
\]

The neighbors in this formula are the actual prism neighbors.
First-layer sites have degree three and second-layer sites degree
four. The latter include the actual exterior spins in layer three.
No fictitious cubic neighbors are added to a free boundary.

The trial is `F_t=A U_t`, so it is conditionally centered for every
exterior record. LR5 therefore turns its computed objective into
an upper bound on the actual q in NF1.

### Whole-interval exact arithmetic

For a spin configuration sigma define the unnormalized physical
polynomial weight

\[
 W_\sigma(t)=\prod_{\{i,j\}\in E(H)}(1+t\sigma_i\sigma_j),
 \qquad Z(t)=\sum_\sigma W_\sigma(t).
 \tag{NF27}
\]

All omitted `cosh(beta)` factors cancel in expectations. Introduce
the strictly positive common heat-bath denominator

\[
 D(t)=(1+t^2)(1+3t^2)(1+6t^2+t^4).
 \tag{NF28}
\]

For integer local fields `|h|<=4`, the polynomial
`N_h(t)=D(t) tanh(h atanh t)` is exact. The checker verifies this
identity against
`[(1+t)^h-(1-t)^h]/[(1+t)^h+(1-t)^h]` for each positive h,
and uses oddness for negative h. Let
`B=2000000` and `J_sigma(t)=B D(t) F_t(sigma)`.
Then the following are explicit integer polynomials:

\[
 \begin{split}
 P(t)&=\sum_\sigma W_\sigma(t)
    \{72BD(t)S(\sigma)J_\sigma(t)
       -36J_\sigma(t)^2-35B^2D(t)^2S(\sigma)^2\},\\
 Q(t)&=36B^2D(t)^2
             \sum_\sigma W_\sigma(t)S(\sigma)^2.
 \end{split}
 \tag{NF29}
\]

Their ratio has the exact interpretation

\[
 \frac{P(t)}{Q(t)}
   =\frac{E_H(2SF_t-F_t^2)}s-\frac{35}{36}.
 \tag{NF30}
\]

The new checker expands `P-Q/2000` in the Bernstein basis on
`[101/500,1/4]`. Its degree is 40 and **all 41 coefficients are
strictly positive rational numbers**. Q is positive on this
interval. Therefore NF30 proves NF2 over the entire coupling
enclosure; endpoint sampling is not the acceptance argument.

The report records the full numerator P, denominator Q, partition
and second-moment polynomials, every trial orbit, and all 41
Bernstein coefficients. It additionally records a positive
normalized margin beyond `1/2000`, obtained by comparing the
Bernstein coefficients with those of Q at the same degree.

### Exact separation from every linear-residual trial

At `t=1/4`, consider the full family
`F=sum_(i in D) f_i r_i`, where
`r_i=sigma_i-tanh(beta sum_(j~H i) sigma_j)` and f is an arbitrary
deterministic (record-independent) coefficient vector.
Average f over the square symmetry group. The cross term `E(SF)`
is unchanged, and convexity of the squared norm gives
`E(F_averaged^2)<=E(F^2)`. Thus an optimum exists with one common
coefficient on each of the two layers. It is enough to use

\[
 R_0=\sum_{i=0}^3r_i,\qquad
 R_1=\sum_{i=4}^7r_i,\qquad
 H_{ab}=E(R_aR_b),\qquad c_a=E(SR_a).
 \tag{NF31}
\]

The exact two-by-two H is positive definite. Completing the square
proves that the optimum captured fraction is `c^T H^{-1}c/s`.
The checker saves its integer numerators and determinant, and
verifies directly

\[
 \boxed{
 1-\frac{c^TH^{-1}c}{s}>
       \frac{29}{1000}>\frac1{36},
 \qquad t=\frac14.}
 \tag{NF32}
\]

There are no unoptimized linear coefficients hidden by the
symmetry reduction. This finite separation is distinct from LR's
large-scale linear obstruction, and requires none of its extremely
small finite-energy constants.

For comparison, the checker also groups the full physical weights
by the actual exterior record zeta. If
`Z_zeta=sum_(sigma_D) W` and
`M_zeta=sum_(sigma_D) W S`, the exact endpoint value is

\[
 \frac qs=
       \frac{\sum_\zeta M_\zeta^2/Z_\zeta}
            {\sum_\sigma W_\sigma S(\sigma)^2}.
 \tag{NF33}
\]

These are the weights of the unchanged physical marginal, not
uniformly distributed exterior records. Their exact fractions
give the three displayed values in Section 1. In particular,
the cubic trial leaves a positive approximation error above the
true conditional predictor, as the LR identity requires.

## 6. Scope, reproducibility and next target

The new [checker](nonlinear-capture-certificate.py) and
[complete exact report](nonlinear-capture-certificate.json) passed.
From this unit, the reproduction command is

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/nonlinear-capture-certificate.py
```

The script uses only the standard library and exact integer or
rational arithmetic for acceptance. It runs a new 12-spin physical
sum and verifies a new signed polynomial. It does not rerun any
earlier BP, DG, LR or Perron computation.

NF2 makes nonlinear improvement concrete on a genuinely cubic
graph with a two-layer interior. It does not transfer q to the
infinite critical state by GKS or covariance domination: q is a
conditional-prediction observable, and the infinite state has a
different marginal and additional neighboring exterior records.
The same displayed trial could instead be formed with the actual
six-neighbor kernels in a larger original-state relaxation, but
its expectation would then need a new certificate.

For growing sources, NF13--NF18 provide a local moment hierarchy
whose trial coefficients remain fixed during physical moment
optimization. NF20 and NF23 show that merely running a bounded
amount of local or fixed-block dynamics cannot pay a fixed
capture fraction. A viable next calculation must therefore add
spatially growing blocks, increasing flow depth/time, or another
explicit nonlinear trial with a quantitative error estimate.
The scale dependence of this cost, together with the compatible
free merge gate, is still unproved.

The full conformal-limit proposition, all-scale Binder floor,
critical exponent and fixed normalization remain open.

### Sources and attribution

- [boundary-predictability-transfer.md](boundary-predictability-transfer.md),
  BP1--BP11: the original common-record observable and its
  correct physical law. BP5 supplies the inherited arbitrary-field
  covariance comparison used in NF22.
- [local-residual-capture.md](local-residual-capture.md), LR4--LR9:
  conditional centering, the exact variational capture identity
  and generator validity. LR26 records the critical susceptibility
  divergence used only for NF20 and the fixed-block consequence.
- NF5--NF23 are derived here from orthogonal conditional
  expectations, finite positive heat-bath kernels, and the
  explicitly displayed spectral-polynomial identities. No new
  dynamical gap or external mixing theorem is imported.
- NF24--NF33 are proved by the new exact spin sum and the saved
  rational polynomial certificate. The finite numerical values
  are not assumed as asymptotic physical evidence.
