# Complete retained actions and source laws at growing decimation depth

Date: 2026-10-28 (America/Los_Angeles). Fifth session-8 exploration
batch, from main `1f531937af2adc23b6327716f3c21a77b242da7f`.
The root guide and this unit's complete ENTRY were read. This is a
forward author derivation, conditional on the explicitly adopted
repository inputs, not an independent review.

## 1. Outcome and division of credit

There is an admissible **growing-depth, complete nonlinear comparison**
of the actual critical hardening law and the original critical Ising
law. The retained action, the conditional observable, and the actual
retained source laws can be controlled together. Its depth schedule
depends on the finite-period hidden-mass constants; no efficient
period-versus-mesh rate is asserted.

The new action statement is stronger than repeating a conditional
kernel estimate. For every terminal period, a small complete
microscopic perturbation induces a complete retained interaction
difference with a quantitative exponential-diameter norm. The proof
constructs the relative interaction from the exact marginal's
one-site log odds. It retains every shell term and does not iterate
the exponent loss of an intermediate interaction expansion.

The source statement compares the **two actual retained priors**,
with their own exact conditional sources. A projected full-field
coupling supplies source-independent Bayes channels in both
directions. The conditional predictor and its source can be made
local on a physical radius tending to zero. Exact terminal
composition makes the estimates independent of the number of
intermediate decimations.

Inputs, with their original scopes:

- [HF13--HF19][HF] already prove original-pair hidden mass at every
  fixed period, exact finite-depth decimation, and a qualitative
  growing-period predictor diagonal. That diagonal is credited;
  it is not newly discovered here. HF's current-surgery and periodic
  sharpness dependencies remain adopted exploratory inputs.
- [RT1--RT30][RT] give the finite complete multispin neighborhood,
  all-record hidden uniqueness, pin response, conditional Hessians,
  and finite source transport. The period constants are explicit
  functions of the adopted HF constants.
- [CT26--CT28][CT] and session 7's complete sign action give the
  actual critical hardening perturbation, including its entire
  remainder and critical-temperature shift.
- [QF4--QF6][QF] give the actual full-field coupling and Gaussian
  envelopes in the window `a^2 g -> infinity`. [TE4--TE11][TE]
  give the corresponding source-experiment comparison argument.
- [NF5--NF22][NF], crediting session 7's convex comparison, pay a
  small odd quasilocal mean change under the original retained law.

These ingredients do not compare different physical meshes of one
critical model. A small relative local action is not used as a
substitute for the separate full-law coupling.

## 2. One microscopic interaction, all terminal levels

Fix an exponent `kappa>0` for the complete hardening action. Use
dimensionless log weights, so positive pair couplings enter with a
plus sign. Let

\[
 H_I(\sigma)=\beta_I\sum_{\langle xy\rangle}\sigma_x\sigma_y,
 \qquad H_g^{\mathrm s}=H_I+\Phi_g,
 \qquad \|\Phi_g\|_{\kappa,\mathrm{diam}}\le C_0/g.
 \tag{GP1}
\]

Here `H_g^s` is the **complete** sign interaction for the homogeneous
quartic model at its own critical coupling. The physical law and
its own signs are those of QF. GP1 follows from the complete
connected-support bound and `|beta_c(g)-beta_I|=O(1/g)` already
used in CT; connected diameter is at most support cardinality.
No first-order truncation is made. The straight path

\[
 H_t=H_I+t\Phi_g,\qquad 0\le t\le1
 \tag{GP2}
\]

need not be critical at intermediate `t`. Only its conditional
kernels are used.

Let `P` contain `L Z^3`. Set all constants below using RT's
**diameter-norm** construction at period `2L`. Write

\[
 \epsilon_L=\varepsilon_*^{\mathrm{diam}}(2L,\kappa),
 \quad \alpha_L,H_L,A_L,B_L,C_{3,L}
 \tag{GP3}
\]

for its threshold, spatial exponent, source-Hessian bound, mean
and mean-oscillation constants, and score-Hessian constant.
Take the RT constants uniformly for perturbation norms at most
`epsilon_L`; thus they do not depend on `g` once

\[
 \varepsilon:=C_0/g\le\min(1,\epsilon_L).
 \tag{GP4}
\]

The factor two allows a retained spin to vary. For any `y in P`,
the set `P\{y}` contains one translate of `2L Z^3`: among the
eight such cosets inside `L Z^3`, choose one not containing `y`.
The same observation allows any two specified retained sites to
vary. The RT estimates are invariant under this lattice shift.

For an arbitrary nested finite sequence

\[
 \mathbb Z^3=P_0\supset P_1\supset\cdots\supset P_n=P,
 \tag{GP5}
\]

the exact marginal on `P` and its full conditional source depend
only on `P`. In finite volume this is ordinary summation of the
same positive spin density. RT uniqueness gives uniform local
limits of the terminal conditional kernels. Consequently the
finite-volume composition identity extends to their all-record
versions. For an absolutely summable source it extends by
uniform source truncation.

This uses GP2 directly on the original lattice. There is no
application of RT to successively weaker interaction exponents,
and no product of intermediate norm constants. It is a
recanonicalization of exact terminal marginals, not an assertion
that arbitrary independently perturbed coarse actions follow
the same trajectory.

## 3. Small relative log odds for the actual retained marginals

Write `nu_{I,P}` and `nu_{g,P}` for the two actual zero-source
retained sign laws. Their one-site conditional log odds have
continuous versions for every exterior retained record:

\[
 q_{j,y}(\eta)=
 \log\frac{\nu_{j,P}(\sigma_y=+1\mid\sigma_{P\setminus\{y\}}=\eta)}
               {\nu_{j,P}(\sigma_y=-1\mid\sigma_{P\setminus\{y\}}=\eta)},
 \qquad j\in\{I,g\}.
 \tag{GP6}
\]

Indeed, integrate the unique hidden kernel after fixing
`P\{y}`. Its conditional mean `m_{j,y}` obeys
`q_{j,y}=2 atanh(m_{j,y})`. These versions agree with the actual
marginal conditionals almost surely by DLR; positivity and
continuity extend their compatibility identities to every record.

Put `d_y=m_{g,y}-m_{I,y}`. RT27--RT29, now with `y` free, give

\[
 \|d_y\|_\infty\le A_L\varepsilon,
 \qquad \operatorname{osc}_z d_y
       \le B_L\varepsilon e^{-c_L|y-z|_1},
 \qquad c_L=\alpha_L/4.
 \tag{GP7}
\]

The reference mean has the pin bound
`osc_z m_{I,y} <= 2H_L exp(-alpha_L |y-z|_1)` from RT's
weighted pin comparison. This remains valid when `z` belongs
to the retained grid; the pin-forcing matrix in RT18--RT21
already includes such external pins.

There is a period-independent finite-energy reserve. Every
microscopic one-spin conditional field along GP2 has magnitude
at most `M=6 beta_I+1`. Integrating other spins preserves
`|m_{j,y}|<=tanh M`. Define

\[
 D_1=2\cosh^2 M,\qquad D_2=4\cosh^4 M,
 \quad a_L=D_1A_L,
 \quad b_L=D_1B_L+D_2A_L(2H_L+B_L).
 \tag{GP8}
\]

For the actual relative log odds
`r_y=q_{g,y}-q_{I,y}`, the fundamental theorem of calculus for
`F(m)=2 atanh(m)` proves

\[
 \boxed{
 \|r_y\|_\infty\le a_L\varepsilon,
 \qquad
 \operatorname{osc}_z r_y
    \le b_L\varepsilon e^{-c_L|y-z|_1}.
 }
 \tag{GP9}
\]

For the second bound write
`r=d integral_0^1 F'(m_I+s d) ds`. A record change costs at
most `D_1 osc d + D_2 ||d|| (osc m_I + osc d)`.
GP7 and `epsilon<=1` give GP8--GP9. This is a nonlinear finite
difference, not a derivative evaluated only at the Ising law.

## 4. A complete relative retained interaction

Fix the lexicographic order on the original lattice and use the
all-plus configuration as a vacuum. For `r>=0` an integer, let

\[
 r_y^{(r)}(\eta)=r_y(
       \eta\text{ on }\{z\in P:z<y,\ |z-y|_\infty\le r\},
       +\text{ elsewhere}),
 \qquad A_y^{(r)}=-\mathbf1_{\{\eta_y=-1\}}r_y^{(r)}.
 \tag{GP10}
\]

The radius-zero term uses no other spins. Define all the local
functions

\[
 \Psi_{y,0}=A_y^{(0)},\qquad
 \Psi_{y,r}=A_y^{(r)}-A_y^{(r-1)}\quad(r\ge1).
 \tag{GP11}
\]

Their permitted supports are
`C_{y,r}={y} union {z in P:z<y, |z-y|_infinity<=r}`.
Repeated labels are retained; merging equal supports only
improves the norm. No shell is discarded.

Changing just the radius-`r` shell in GP10 and using GP9 gives

\[
 \|\Psi_{y,0}\|_\infty\le a_L\varepsilon,\qquad
 \|\Psi_{y,r}\|_\infty
  \le b_L\varepsilon(24r^2+2)e^{-c_Lr},\quad r\ge1.
 \tag{GP12}
\]

There are at most `(2r+1)^3` possible anchors `y` whose support
contains a given retained site, and `diam_infinity C_{y,r}<=2r`.
Therefore, with

\[
 \lambda_L=c_L/4=\alpha_L/16,
 \qquad
 D_L=a_L+b_L\sum_{r\ge1}
       (2r+1)^3(24r^2+2)e^{-c_Lr/2}<\infty,
 \tag{GP13}
\]

the **complete** relative interaction satisfies

\[
 \boxed{
 \|\Psi_{g,P}\|_{\lambda_L,\mathrm{diam};P}
 :=\sup_{x\in P}\sum_{C\ni x}
       e^{\lambda_L\operatorname{diam}_\infty C}
                                  \|\Psi_{g,P,C}\|_\infty
 \le D_L C_0/g.
 }
 \tag{GP14}
\]

The series in GP13 has an explicit elementary bound of order
`1+c_L^{-6}` for `0<c_L<=1`, with its displayed coefficient
`b_L`. No uniformity in `L` is inferred.

### Why this is the exact relative action

For a configuration differing from the plus vacuum on a finite
set, successively flipping those sites in lexicographic order
gives the sum of `A_y^(infinity)` as its relative log weight.
This follows from compatibility of the two conditional
specifications, separately, and then subtracting their log
weights. GP11 telescopes to that same sum.

For an arbitrary configuration, approximate it by its restriction
to increasing boxes with plus exterior. Absolute summability in
GP14 passes the local energy differences to the limit; GP9
passes the corresponding one-site log odds to the limit.
Thus adding `Psi_{g,P}` to any exact Ising retained interaction
produces exactly the soft-sign retained specification.

Both specifications are spin-flip symmetric. Replacing each
`Psi_C` by `(Psi_C(eta)+Psi_C(-eta))/2` preserves their relative
local energy differences and does not increase GP14. Hence the
relative interaction may be chosen even. When `P` is a
sublattice, the lexicographic construction is covariant under
its translations.

This statement concerns compatible Gibbs specifications and the
two actual specified states. It does not assert uniqueness of
the strong retained Gibbs law, or replace its actual marginal
by a vacuum state. In particular, GP14 alone is not a bound on
critical source response.

For `P=A Z^3`, relabeling by `z -> A z` gives a complete coarse
interaction at exponent

\[
 \lambda_L/\|A^{-1}\|_{\infty\to\infty},
 \tag{GP15}
\]

with the same norm bound. For `P=L Z^3`, this exponent is
`L lambda_L`. No loss is multiplied by the number of previous
decimations. The strong reference action is the exact Ising
marginal, in the scope already established by HF15--HF16.

## 5. The conditional observable and exact source at the same level

Set `b_a=P_I^{-1}(a^3)` and use the source Hilbert space

\[
 \mathcal H=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\}.
 \tag{GP16}
\]

Write `Phi_{a,j}` for the actual Ising or own-sign field and
`K_{j,P}` for its unique hidden kernel. Define its conditional
mean field and complete conditional source by

\[
 M_{a,j,P}=E_j[\Phi_{a,j}\mid\sigma_P],\qquad
 \Gamma_{a,j,P}(f)=\log K_{j,P}e^{\Phi_{a,j}(f)}.
 \tag{GP17}
\]

The retained part of the field is included in both quantities.
For every real `f`, RT's all-field Hessian bound gives

\[
 \Gamma_{a,j,P}(f)=M_{a,j,P}(f)+R_{a,j,P}(f),
 \qquad
 0\le R_{a,j,P}(f)
       \le C H_L\,b_a^2a^{-3}\|f\|_{\mathcal H}^2.
 \tag{GP18}
\]

The upper bound is conditional and uniform over all retained
records. Its lower bound is conditional Jensen. Both hold for
the actual sign law even though its complete action is not a
pair interaction; RT supplies this extension.

The same conditional covariance operator and the point-evaluation
norm `||delta_{ax}||_{H*}<=C<ax>^{-4}` give

\[
 \boxed{
 \|\Phi_{a,j}-M_{a,j,P}\|_{L^p(\mathcal H^*)}
       \le C_p\sqrt{H_L}\,b_a a^{-3/2},
 \qquad 1\le p<\infty.
 }
 \tag{GP19}
\]

For `p=2`, apply the conditional covariance operator bound to
finite-dimensional Hilbert projections and sum their squared
coefficient norms. For `p>=2`, the scalar conditional Gaussian
bound and Minkowski in `L^(p/2)` give the same result, and
`p<2` follows by Jensen. Passage to the full space uses the
finite point-evaluation trace. This is a single field estimate,
not a separate coupling chosen for each test function.

The mean fields inherit QF's uniform Gaussian Hilbert-norm
envelope by conditional Jensen. At fixed `a,g`, their exact
nested composition is a reverse martingale:

\[
 E_j[M_{a,j,P_k}\mid\sigma_{P_{k+1}}]
       =M_{a,j,P_{k+1}},
 \qquad
 e^{\Gamma_{a,j,P_{k+1}}}
       =E_j[e^{\Gamma_{a,j,P_k}}\mid\sigma_{P_{k+1}}].
 \tag{GP20}
\]

Thus the source representation is consistent along the actual
finite trajectory. GP19 is charged once at its terminal level,
not once for each intermediate conditional expectation.

### Local versions and a coarse density

For each hidden point, retain its record inside an original
radius `r`, replace the exterior record by plus, and take the
odd part of this conditional mean as a function of the local
record. Denote the resulting local function by `m_{j,x}^{[r]}`.
The weighted pin comparison in RT gives

\[
 \sup_\eta|m_{j,x}^{[r]}(\eta)-m_{j,x}(\eta)|
       \le C H_L e^{-\alpha_L r}.
 \tag{GP21}
\]

Telescoping the exterior pins proves the bound, first for finite
changes and then by uniform locality. Taking the odd part changes
only the harmless constant. This is a local function of retained
spins, defined through the exact kernel; no finite running-time
claim is made.

Its full-field replacement error, deterministically, is at most

\[
 C b_a a^{-3}H_L e^{-\alpha_L r}
 \quad\text{in }\mathcal H^*.
 \tag{GP22}
\]

For the scalar sublattice `P=L Z^3`, partition the fine lattice
into the cells `z+{0,...,L-1}^3`, `z in P`, and put
`Z_{j,z}=sum_{x in cell(z)}m_{j,x}`, including the retained
spin itself. For any fixed Schwartz `f` and finite `p`, if
`aL<=1`,

\[
 \left\|M_{a,j,P}(f)-b_a\sum_{z\in P}f(az)Z_{j,z}\right\|_p
       \le C_{p,f}aL.
 \tag{GP23}
\]

Indeed the left difference is the conditional expectation of
the fine source with coefficients
`b_a[f(ax)-f(az(x))]`. Their absolute values are bounded by
`C_f aL b_a w(ax)` for a fixed positive smooth rapidly decaying
envelope `w`. Association, spin flip, convex domination, and
the original/own-sign source envelopes bound that source's
`L^p` norm by `C_{p,f}aL`; conditional expectation contracts it.
This uses the actual law, rather than a bound by the number of
fine spins.

At coarse mesh `bar a=aL`, the observable density is exactly
`(b_a/b_{bar a}) Z_{j,Lz}` if the coarse source is written with
normalizer `b_{bar a}`. The ratio is retained explicitly. GP23
does not identify this nonlinear density with a scalar spin
times a fixed amplitude, or prove a scale-independent observable
class.

## 6. Two-way comparison of the actual retained source experiments

Assume `tau=a^2 g>=tau_0` as well as GP4. Take the source-independent
QF coupling of the two actual full sign configurations and
project it to their retained records. Call the resulting joint
prior `rho_P`. Its marginals are exactly `nu_{I,P}` and
`nu_{g,P}`.

Under this coupling, QF and GP19 imply

\[
 \|M_{a,g,P}-M_{a,I,P}\|_{L^2(\rho_P;\mathcal H^*)}
       \le C\left[\tau^{-1/6}
               +\sqrt{H_L}\,b_a a^{-3/2}\right]=:e_{a,g,L}.
 \tag{GP24}
\]

There is no assertion that the original QF coupling itself
respects conditional independence. GP24 simply subtracts each
field's own conditional mean and uses its correct marginal
GP19 bound.

The actual retained source experiments are

\[
 d\nu_{j,P}^{f}
  =\frac{e^{\Gamma_{a,j,P}(f)}}
         {\nu_{j,P}e^{\Gamma_{a,j,P}(f)}}d\nu_{j,P}.
 \tag{GP25}
\]

Disintegrate `rho_P` into Bayes kernels `B_{I->g}` and `B_{g->I}`.
They are selected before `f`. For every fixed source-ball radius
`r`, put

\[
 t_{a,g,L}=\tau^{-1/6}
     +\sqrt{H_L}\,b_a a^{-3/2}
     +H_L b_a^2a^{-3}.
 \tag{GP26}
\]

For `t_{a,g,L}<=1/2`,

\[
 \boxed{
 \begin{aligned}
 \sup_{\|f\|_{\mathcal H}\le r}
 \bigl[\|\nu_{I,P}^{f}B_{I\to g}-\nu_{g,P}^{f}\|_{\rm TV}
       +\|\nu_{g,P}^{f}B_{g\to I}-\nu_{I,P}^{f}\|_{\rm TV}\bigr]
       &\le C_r t_{a,g,L},\\
 \sup_{\|f\|_{\mathcal H}\le r}
 \bigl[D_{\rm sym}(\nu_{I,P}^{f}B_{I\to g},\nu_{g,P}^{f})
       +D_{\rm sym}(\nu_{g,P}^{f}B_{g\to I},\nu_{I,P}^{f})\bigr]
       &\le C_r t_{a,g,L}^2
          e^{C_r\sqrt{\log(e/t_{a,g,L})}}.
 \end{aligned}}
 \tag{GP27}
\]

Here is the application of TE's proof to these nonlinear sources.
On `rho_P`, tilt by `X=Gamma_{a,I,P}(f)` or
`Y=Gamma_{a,g,P}(f)`. GP18 and GP24 bound
`||X-Y||_2<=C_r t`. Each mean field has a Gaussian norm envelope;
the nonnegative remainder in GP18 is at most `C_r t^2` once
`sqrt(H_L) b_a a^(-3/2)<=t`. Hence `X,Y` have uniform
quadratic exponential envelopes. Their mean is nonnegative, so
all interpolated normalizers are at least one.

The exponential difference inequality gives joint TV `O_r(t)`.
For entropy use the exact identity

\[
 D_{\rm sym}(\rho_P^X,\rho_P^Y)
       =\int_0^1\operatorname{Var}_{\rho_P^{(1-s)X+sY}}(Y-X)\,ds.
 \tag{GP28}
\]

A split of `|X|+|Y|` at a constant times
`sqrt(log(e/t))`, precisely as in TE8--TE10, gives the second
bound. Data processing under either coordinate projection
gives GP27. No triangle inequality for relative entropy is used.

GP27 compares two actual retained-law source families. It says
nothing about small zero-source TV between their microscopic
priors: at zero source the Bayes channels reproduce their target
priors exactly, and retain those priors in their construction.
No uniformly local description of these cross-model Bayes
kernels is claimed.

## 7. The common-source retained bracket at every terminal depth

There is also a direct extension of the former NF32 bracket.
Keep `Gamma_g=Gamma_{a,g,P}(f)` as one common function on
the retained record space and define

\[
 B_{a,g,P}(f)
  =\log\nu_{g,P}e^{\Gamma_g}
       -\log\nu_{I,P}e^{\Gamma_g}.
 \tag{GP29}
\]

RT30 gives
`Gamma_g-Gamma_I=sum_x h_x d_x+R`, with
`||R||_infinity <= (C_{3,L}/2) epsilon ||h||_2^2` and the
small odd record oscillations GP7 (using `P`, without freeing
an additional spin). The NF convex comparison under the actual
original retained law pays the odd term with scale

\[
 J_L\varepsilon,
 \qquad J_L=\tfrac12 B_L\sum_{z\in\mathbb Z^3}e^{-c_L|z|_1}.
 \tag{GP30}
\]

Thus, if `(J_L+C_{3,L}) epsilon<=1`, the same interpolation
as NF18--NF21 gives the hybrid estimate

\[
 \sup_{\|f\|_{\mathcal H}\le r}
 |\log\nu_{I,P}e^{\Gamma_g}
             -\log\nu_{I,P}e^{\Gamma_I}|
       \le C_r(J_L+C_{3,L})C_0/g.
 \tag{GP31}
\]

The actual sign fields in QF have log-MGF difference
`O_r(tau^(-1/6))`, by the exponential difference inequality
and their Gaussian envelopes. Subtracting GP31 from that
actual-law difference proves

\[
 \boxed{
 \sup_{\|f\|_{\mathcal H}\le r}|B_{a,g,P}(f)|
    \le C_r\left[\tau^{-1/6}
               +(J_L+C_{3,L})C_0/g\right].
 }
 \tag{GP32}
\]

This retains both true marginals at arbitrary terminal depth.
The physical/own-sign source change can be included with the
QF radial `O_r(g^(-1/2))` bound, which is smaller than the
displayed hardening-window error. GP32 is not a response bound
for arbitrary extensive perturbations of the retained law.

## 8. A full-real-mesh growing-depth schedule

The constants are finite at each period, so an explicit schedule
**in those constants** can now be selected. This extends HF's
earlier unperturbed predictor diagonal by including the complete
nonlinear action, the actual hardening law, and its retained
source experiments.

Take `L_j=2^j`, `j>=1`. Define a nondecreasing finite envelope
`W_j>=2^j` containing, for every `k<=j`,

\[
 1+C_0+\epsilon_{L_k}^{-1}+H_{L_k}
 +\alpha_{L_k}^{-1}+\lambda_{L_k}^{-1}
 +C_0[D_{L_k}+J_{L_k}+C_{3,L_k}].
 \tag{GP33}
\]

Increasing this envelope by any fixed constants in the displayed
bounds is harmless. Set, for all sufficiently small real `a`,

\[
 g(a)=a^{-3},\qquad
 j(a)=\max\{j\ge1:W_j\le a^{-1/4}\},\qquad
 L(a)=2^{j(a)}.
 \tag{GP34}
\]

The maximum is finite because `W_j>=2^j`, and it exists for
small enough `a`. Every fixed `j` is eventually admissible,
so `j(a),L(a)->infinity` on the entire real mesh parameter.
Also `aL(a)<=a^(3/4)`. GP4 holds simultaneously at all levels
`k<=j(a)` once `a` is small.

The resulting estimates, uniformly through the exact finite
trajectory to its terminal level, are

\[
 \begin{aligned}
 \|\Psi_{g(a),P_{j(a)}}\|_{\lambda_{L(a)},\mathrm{diam}}
      &\le C a^{11/4},\\
 \|\Phi_{a,j}-M_{a,j,P_{j(a)}}\|_{L^p(\mathcal H^*)}
      &\le C_p a^{5/8},\qquad j\in\{I,g(a)\},\\
 \sup_{\|f\|_{\mathcal H}\le r}|B_{a,g(a),P_{j(a)}}(f)|
      &\le C_r a^{1/6},\\
 \text{sum of the two source-experiment TV errors in GP27}
      &\le C_r a^{1/6},\\
 \text{sum of the two symmetric KL errors in GP27}
      &\le C_r a^{1/3}e^{C_r\sqrt{\log(1/a)}}.
 \end{aligned}
 \tag{GP35}
\]

The noise exponent uses the inherited pressure estimate
`b_a<=C a^(9/4)`: `sqrt(H_L)b_a a^(-3/2)<=C a^(5/8)`.
The actual-model comparison uses `a^2g(a)=a^(-1)`, so its
QF error is `a^(1/6)`. GP35 is independent of the number
`j(a)` of intermediate exact conditional integrations.

Choose the original local-predictor radius

\[
 r(a)=\left\lceil4\alpha_{L(a)}^{-1}\log(1/a)\right\rceil.
 \tag{GP36}
\]

Then `a r(a)=O(a^(3/4) log(1/a))->0`, and GP22 costs at
most `C a^3`. Replacing the conditional field by these local
record functions therefore preserves GP35's field accuracy.
Regrouping into the coarse density of GP23 costs
`O_{p,f}(aL(a))=O_{p,f}(a^(3/4))` for each fixed smooth
source. Both local physical ranges vanish.

All complete action terms are retained. Their common original
diameter exponent may be reduced to the minimum among the
finitely many used levels; GP33 bounds its reciprocal by
`a^(-1/4)`. This is a mesh-dependent locality class. It is not
a fixed microscopic or fixed rescaled interaction norm.

The schedule is constructive once admissible HF constants have
been supplied, but not a numerical algorithm for those constants.
HF12 gives a period-dependent critical-temperature gap; HF
explicitly does not turn that gap into a correlation-length
bound. Therefore GP34 cannot presently be replaced here by a
declared formula such as `L(a)=c log(1/a)`.

## 9. The remaining strong-law problem

The construction closes a specific moving comparison trajectory:
the complete critical sign action at `g(a)=a^(-3)`, its exact
increasing-depth marginals, their local nonlinear predictors,
and the two actual source experiments. It gives an admissible
infinite-depth limit along the continuum parameter, whereas RT
alone stopped at each separately fixed terminal period.

It does **not** show that one fixed nonzero microscopic
perturbation stays inside the neighborhoods at every depth.
The perturbation tends to zero while the allowed depth grows.
Nor does it prove that the sequence of strong Ising retained
actions has a compact scale-independent invariant class.

The exact composition and reverse-martingale identities remove
an artificial accumulation of representation errors. They do
not make the Ising fields at two different physical meshes
close. GP27 is a model-comparison statement at one mesh, and
its Bayes channels retain the true priors. GP14 is a complete
action statement with period-dependent constants. Neither is
the strict transverse contraction O1.

The next missing input is control of the strong rescaled
retained law and its genuine critical observable projection,
uniformly over growing periods, or a direct same-model
scale-Cauchy estimate. Fixed pure-power normalization,
non-Gaussianity, and the full conformal-limit proposition remain
unproved.

[HF]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md
[RT]: robust-terminal-kernels.md
[CT]: compensated-thermal-score.md
[QF]: quantitative-full-law-coupling.md
[TE]: true-law-source-experiments.md
[NF]: nonlinear-fiber-comparison.md
