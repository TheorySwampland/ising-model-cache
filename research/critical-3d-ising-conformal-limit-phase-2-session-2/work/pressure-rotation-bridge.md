# From actual pressure tangents to the regular hierarchy and rotations

Research date: 2026-10-27. Exploration result; no new independent review or proof-assistant verification is claimed. Frozen sources are adopted at the stated commit, not independently re-certified in this batch.

## 1. Outcome and exact dependency boundary

The hierarchy bridge can be paid for the actual pressure-normalized family. The useful fact is an exact normalization comparison, including its zero branch: **every nonzero pressure tangent is a deterministic scalar multiple of a fixed-bump, unit-variance tangent of the same original Ising state.** The frozen covariance and contact theorems explicitly apply to those tangents. Their actual-model conclusions, rather than an abstract conditional regular-hierarchy premise, supply the remaining inputs of [reflection-route.md](reflection-route.md).

Consequently, adopting the frozen proved statements listed in Section 8, every subsequential law obtained with

\[
\Phi_a(f)=P^{-1}(a^3)\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\tag{PB1}
\]

has an `O(3)`-invariant full law and moment hierarchy. Its regular separated moments are real analytic, its collision terms are Gaussian pair contacts, and its fixed-Gaussian-mollified connected angular four-point function is constant on `C*`. The zero law is allowed throughout.

There is no additional unresolved **model premise** in this implication beyond the adopted sources identified below. This is not a fresh proof or review of their entire predecessor chains. In particular the nontrivial frozen covariance-radiality theorem remains an explicit imported theorem; it is not replaced by the observation that the lattice is cubically invariant.

The full original problem remains open: no nonzero pressure tangent, unique tangent, matching pure-power normalization, prescribed two-point power, or special conformal covariance is obtained here. No claim of literature novelty is made. The basic normalization reduction also appears in the frozen lattice-hierarchy source; here it is made quantitative and connected to the new pressure family and planar cutoff theorem.

## 2. Exact one-bump comparison and the zero branch

Fix a nonnegative `psi in C_c^infinity(R^3)` with `psi>=1` on `[-2,2]^3`. Define

\[
\begin{aligned}
b_a&=P^{-1}(a^3),\\
V_a&=\mathbb E\left(\sum_x\sigma_x\psi(ax)\right)^2>0,\\
v_a&=\mathbb E\Phi_a(\psi)^2=b_a^2V_a,\\
X_a(f)&=V_a^{-1/2}\sum_x\sigma_xf(ax).
\end{aligned}
\tag{PB2}
\]

Positivity of `V_a` follows already from its diagonal spin terms and the nonnegative covariance. The exact field identity is

\[
\boxed{\Phi_a=\sqrt{v_a}\,X_a,\qquad
              \mathbb E X_a(\psi)^2=1.}
\tag{PB3}
\]

The source estimate in [source-growth.md](source-growth.md), SG20--SG21, gives a finite uniform upper bound on `v_a`. More importantly, the ferromagnetic block argument gives a bound **relative to this same variance**, with no asymptotics for `b_a`.

For `a<=1/2`, put `m_a=floor(1/a)` and partition the lattice into

\[
I_{a,k}=m_ak+\{0,\ldots,m_a-1\}^3,
\qquad k\in\mathbb Z^3.
\]

Their physical side length lies in `[1/2,1]`. Let

\[
Z_{a,k}=b_a\sum_{x\in I_{a,k}}\sigma_x,
\qquad w_{a,k}=\sup_{x\in I_{a,k}}|f(ax)|.
\]

Because `G(x-y)>=0`, comparison with the bump on the origin block and lattice stationarity give

\[
\mathbb E Z_{a,k}^2\le v_a,
\qquad |\mathbb E Z_{a,k}Z_{a,l}|\le v_a.
\tag{PB4}
\]

Comparison of the positive covariance sums, followed by the second bound, therefore gives for every `N>3`

\[
\begin{aligned}
\mathbb E\Phi_a(|f|)^2
 &\le v_a\left(\sum_k w_{a,k}\right)^2\\
 &\le C_Nv_aq_N(f)^2,
 \qquad q_N(f)=\sup_x(1+|x|)^N|f(x)|.
\end{aligned}
\tag{PB5}
\]

Here `Phi_a(|f|)` is the absolutely convergent lattice sum; a limiting distribution is not being applied to a nonsmooth absolute value. Geometry of the blocks gives
`w_(a,k)<=C_N q_N(f)(1+|k|)^(-N)` uniformly in `a`.

The actual Ising pairing inequality, valid with repeated lattice sites, then yields

\[
\mathbb E|\Phi_a(f)|^{2m}
 \le(2m-1)!!\,[C_Nv_aq_N(f)^2]^m.
\tag{PB6}
\]

This repeats the complete one-test argument of the frozen `compactness-route.md` with its variance constant retained instead of replaced by an unspecified upper bound.

Now let `a_l -> 0` be **any** sequence on which the pressure fields converge in law to `Phi`. The established mixed-moment convergence gives

\[
v_{a_l}\longrightarrow v:=\mathbb E\Phi(\psi)^2.
\tag{PB7}
\]

There are exactly two cases.

* If `v=0`, (PB5)--(PB6) make every Schwartz evaluation converge to zero in every finite even moment. Thus every evaluation of `Phi` is zero almost surely. A countable dense set of tests, followed by continuity of each tempered distribution, shows `Phi=0` almost surely. A zero variance for this one bump cannot conceal a nonzero field elsewhere.
* If `v>0`, divide (PB3) by `sqrt(v_a)`. On the **same mesh sequence**, without a new extraction,

  \[
  X_{a_l}\Rightarrow X:=v^{-1/2}\Phi,
  \qquad \mathbb E X(\psi)^2=1,
  \tag{PB8}
  \]

  with every mixed Schwartz moment converging as well. This follows from (PB3), (PB7), and continuous scalar multiplication; alternatively use tightness of the unit-variance family and identify every finite-dimensional limit. For the moments, simply divide the pressure moment by `v_a^(n/2)`.

Thus the nonzero branch is precisely an actual fixed-positive-smear tangent of the kind covered by the frozen covariance theorem. No comparison between pressure and susceptibility exponents, no lower bound for all `v_a`, and no regular variation of `P` is needed.

## 3. Explicit two-point estimates before importing radiality

The pressure source bound by itself pays useful local covariance budgets, but it does not by itself identify an off-origin density or eliminate cubic angular modes. It is useful to separate those conclusions.

### 3.1 A positive displacement measure and a short-distance mass bound

The limiting two-point distribution is a locally finite positive measure. One direct proof uses the positive atomic lattice measures

\[
b_a^2\sum_{x,y}G(x-y)\delta_{(ax,ay)}.
\]

Their mass on every compact product set is bounded by a two-point moment of a fixed nonnegative containing bump. Moment convergence on product tests and uniform local mass identify the limiting measure on all compact tests. Continuous stationarity then gives a positive Radon displacement measure `kappa` with

\[
\mathbb E\Phi(f)\Phi(g)
 =\int_{\mathbb R^3}\!dx\int\kappa(dz)f(x)g(x+z).
\tag{PB9}
\]

To justify the last representation, change variables from `(x,y)` to `(x,z=y-x)`. Invariance under every translation of `x` makes the `x` marginal at each relative-coordinate set a multiple of Haar measure. The resulting locally finite multipliers define `kappa`. This requires no assumed density.

Choose a smooth nonnegative `eta>=1` on the Euclidean ball of radius two, and put `eta_R(x)=eta(x/R)`. For `|z|<=R`, its autocorrelation is at least `vol(B_1)R^3`. The limiting version of SG20 at second order gives

\[
\begin{aligned}
\operatorname{vol}(B_1)R^3\kappa(B_R)
 &\le \mathbb E\Phi(\eta_R)^2\\
 &\le\left(R^3\|\eta\|_1
          +2\sqrt2 R^{3/2}\|\eta\|_2\right)^2.
\end{aligned}
\tag{PB10}
\]

In particular, with a fixed finite constant,

\[
\boxed{\kappa(B_R)\le C_\eta(1+R^3),\qquad R>0.}
\tag{PB11}
\]

This directly gives a finite ultraviolet covariance-mass budget. It does not exclude an atom at the origin or prove an off-origin density. Likewise a unit-integral mollifier at width `epsilon` has variance at most `C(1+epsilon^(-3))`; the divergent factor cannot simply be discarded when taking a point insertion. The additional exact-model input below is substantive.

### 3.2 A separated lattice envelope with the actual normalization

There is a more specific original-model estimate. Put `N_a=floor(1/a)` and `chi_N=sum_(|z|_infinity<=N)G(z)`. Since the chosen bump contains the physical image of `B_(2N_a)`, positivity gives

\[
v_a\ge b_a^2\operatorname{Var}(S_{B_{2N_a}})
 \ge b_a^2|B_{N_a}|\chi_{N_a}.
\tag{PB12}
\]

Hence `b_a^2 a^(-3) chi_(N_a)<=C v_a`.

Use the actual lattice estimates from the frozen covariance proof: the MMS comparison
`G(z)<=C chi_m/m^3`, `m=|z|_infinity`, and the sliding infrared inequality
`chi_L/L^2<=C chi_l/l^2` for `L>=l>=1`. The latter is the precise Aizenman--Duminil-Copin input recorded as equation (40) in that source, not a postulated critical exponent.

For `m<=N_a`, use `chi_m<=chi_(N_a)` in the MMS bound. For `m>=N_a`, use the sliding infrared bound. Together with (PB12), this gives, for every fixed `r>0` and all sufficiently small meshes,

\[
\boxed{\sup_{|az|\ge r}
     \left(\frac{b_a}{a^3}\right)^2G(z)
 \le C v_a(r^{-3}+r^{-1}).}
\tag{PB13}
\]

Changing Euclidean and maximum norms only changes `C`. The positive covariance bound covers all pairs farther apart than `r`, with no upper restriction on their separation. Wick pairing therefore gives separated bounds for every higher lattice correlation as well.

Equation (PB13) is a concrete connection from pressure compactness to the existing covariance regularity machinery. It still does not prove radiality merely by bounding the density.

## 4. The frozen covariance theorem applies to this precise family

The frozen source

[arbitrary-tangent-covariance.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md)

has an actual-model application, not just an abstract hypothesis: every susceptibility-normalized covariance tangent is radial, and its concluding fixed-positive-smear comparison explicitly covers arbitrary real meshes. Its proof supplies the form

\[
C_X=c_X\delta_0+C_{0,X}(z)\,dz,
\quad c_X\ge0,\quad C_{0,X}\ge0,
\tag{PB14}
\]

where `C_(0,X)` is locally integrable, continuous away from zero, radial, and bounded by `A_X/|z|` for `|z|>=1`. The proof obtains the structure and continuity before applying its finite-mirror spectral/radiality argument. No power law, scale covariance, or regular inner exponent is an input.

The nonzero pressure branch (PB8) is exactly a fixed-positive-smear field tangent in that statement. Therefore

\[
\boxed{C_\Phi=c\delta_0+C_0(z)\,dz,
\qquad c=vc_X,\quad C_0=vC_{0,X}.}
\tag{PB15}
\]

All the listed properties transfer, with `A_infinity=v A_X`. The zero branch has `c=C_0=0` and satisfies the same conclusion. This establishes radial covariance for **every actual pressure tangent** using a named frozen actual-model theorem. It does not treat the source's abstract radiality assumptions as already automatic from PT3.

Radial monotonicity also follows, rather than needing a new assumption. A single-point OS vector at positive time `r/2` is obtained by compact mollifier limits, using the already supplied off-origin covariance continuity. If it is `u_r`, then

\[
C_0(r+s)=\langle u_r,e^{-sH}u_r\rangle,
\qquad s\ge0.
\tag{PB16}
\]

The positive-time semigroup makes this nonincreasing in `s`. Vary `r>0`, then use radiality. Contact contributions vanish in these reflected point limits because the time separation is positive.

Combining (PB11) with (PB15) gives a finite, source-controlled inner integral

\[
A_0=\int_0^1 r^2C_0(r)\,dr
 =\frac1{4\pi}\int_{B_1}C_0(z)\,dz<\infty.
\tag{PB17}
\]

### 4.1 An additional bound on the contact intensity

The pressure source bound quantitatively limits the allowed atom:

\[
\boxed{0\le c\le2.}
\tag{PB18}
\]

This does not remove the atom. To prove it, take a nonzero real compact smooth `f` and
`f_epsilon(x)=epsilon^(-3/2)f(x/epsilon)`. Then
`||f_epsilon||_2=||f||_2` and `||f_epsilon||_1=epsilon^(3/2)||f||_1`.
The covariance representation (PB15), local integrability, and the compact autocorrelation of `f` give

\[
\mathbb E\Phi(f_\epsilon)^2\longrightarrow c\|f\|_2^2.
\tag{PB19}
\]

Spin flip and the elementary inequality `cosh u>=1+u^2/2` yield, for fixed `t>0`,

\[
1+\frac{t^2}{2}\mathbb E\Phi(f_\epsilon)^2
 \le\mathbb E e^{t\Phi(f_\epsilon)}
 \le e^{t\epsilon^{3/2}\|f\|_1+t^2\|f\|_2^2}.
\tag{PB20}
\]

First let `epsilon -> 0`, then `t -> 0`. The result is `c||f||_2^2<=2||f||_2^2`. No independent white-noise decomposition of the probability law is used. The constant is sharp for the class of laws satisfying PT3: white noise of covariance `2 delta_0` saturates its quadratic term, although no realization of that law as a tangent of this lattice family is asserted.

## 5. Paying the higher-hierarchy and contact inputs

### 5.1 The precise finite-mirror regularity theorem

The frozen [higher-point-analyticity.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md) assumes:

* a stationary random tempered distribution with finite continuous tempered moments;
* covariance `c delta_0+C_0 dz`, with `C_0>=0` continuous away from zero and `sup_(|z|>=r) C_0(z)<infinity` for every `r>0`;
* full polynomial RP and reflection invariance for the coordinate/diagonal normals;
* the nonnegative Ising Wick pairing bound on compact nonnegative test functions.

It proves a real-analytic representative of every moment and cumulant off all collisions. It does not assume rotations of higher moments or homogeneous scaling.

For the pressure tangent the first and third items are proved in [pressure-tangent.md](pressure-tangent.md); the second is now paid by (PB15). The fourth follows by passing the actual repeated-site lattice pairing inequality to the limiting mixed moments. Thus the theorem applies directly to `Phi`, including the contact-bearing case. There is no remaining separated-continuity assumption in this application.

### 5.2 Gaussian collision contractions, with the original order of limits

The setting of the frozen [contact-moment-decomposition.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md) explicitly includes every field tangent obtained by a fixed positive smear. It therefore applies through (PB8). Its proof can also be transferred directly; the essential steps are recorded here to make clear that no residual probability law is assumed.

At each mesh the GKS lower inequality and the random-current pairing recursion give inequalities of positive labelled moment measures

\[
0\le S_{n,a}-S_{2,a}^{12}\otimes S_{n-2,a}^{\widehat{12}}
 \le\sum_{j=3}^n S_{2,a}^{1j}\otimes
                   S_{n-2,a}^{\widehat{1j}}.
\tag{PB21}
\]

They hold with repeated sites. If label one repeats, its corresponding recursion term equals the full moment; otherwise remove repeated pairs among the other labels and apply the distinct-source recursion. Nonnegative discarded terms preserve the inequality.

Local moment-mass bounds follow from containing nonnegative bumps. Moment convergence and tensor-product convergence on disjoint coordinate blocks then pass (PB21) and the full Wick majorant to limiting Radon measures. Only **after this passage** restrict them to a diagonal `D_12={x_1=x_2}`. Every Wick term omitting the pair `{1,2}` gives that diagonal zero mass: the labels then lie in separate covariance factors, each having a diffuse Lebesgue anchor coordinate. The positive difference in (PB21) must consequently vanish on `D_12`, giving

\[
S_n\big|_{D_{12}}
 =c\,dx_1\delta_{x_1}(dx_2)\otimes
                   S_{n-2}^{\widehat{12}}.
\tag{PB22}
\]

The same diffuse-anchor argument rules out all triple collisions. Partition into exact equality strata and iterate (PB22). One obtains the Gaussian partial-contact formula

\[
\boxed{S_n=\sum_{\pi\text{ partial matching}}
              c^{|\pi|}\delta_\pi s_{R_\pi}.}
\tag{PB23}
\]

The unmatched regular densities are the analytic representatives from Section 5.1. Off the collision diagonals, the Wick measure bound becomes

\[
0\le s_{2m}(x_1,\ldots,x_{2m})
 \le\sum_{\pi\in\mathcal P_2(2m)}
              \prod_{\{i,j\}\in\pi}C_0(x_i-x_j).
\tag{PB24}
\]

Its right side is locally integrable on the full product space because each covariance factor uses a disjoint variable pair. This also supplies the regular hierarchy's continuity as a moment functional on compact smooth tests. Translation, cubic symmetry, and spin flip are inherited.

For strict-half-space polynomial tests the finite normal-order map

\[
W_c=\exp\!\left[-\frac c2\sum_{i,j}
       \left(\int f_if_j\right)\partial_i\partial_j\right]
\tag{PB25}
\]

has no cross-reflection contractions. Thus

\[
L_0((\Theta A)B)
 =L((\Theta W_cA)(W_cB)).
\tag{PB26}
\]

It is invertible on the polynomial algebra and intertwines translations and the separated raw point insertion. It therefore identifies the regular polynomial OS space with the full-law OS space. The full-polynomial **planar** spectral wedge from pressure-tangent transfers to the regular hierarchy. We do not use the contact source's separate reference to a full round cone.

Ordinary positivity of `L_0(A^*A)` for overlapping Euclidean tests is unnecessary. In particular the additional frozen Gibbs deconvolution theorem is not an input here. The source's warning about this distinction is retained.

All these conclusions also follow by scalar transfer: under `Phi=sqrt(v)X`, one has `s_(n,Phi)=v^(n/2)s_(n,X)` and `c_Phi=v c_X`; each term of (PB23) scales by `v^(n/2)`. The direct argument above makes the exact collision and OS hypotheses visible.

## 6. The actual chain row sum is now paid

The frozen [logarithmic-chain-insertions.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/logarithmic-chain-insertions.md), Sections 2--5, is an analytic construction from regular hierarchy inputs. They are now all established for this pressure tangent:

* nonnegative locally integrable Wick-majorized regular densities: (PB24);
* separated continuity: Section 5.1;
* stationary spin-flip hierarchy and polynomial OS positivity: (PB26);
* radial nonincreasing covariance with finite `A_0` and Coulomb tail: (PB15)--(PB17).

The theorem constructs the canonical self-adjoint point insertion on an invariant dense chain domain. It assumes no round cone and does not assert a bounded point operator. Thus its conditional analytic statement is being instantiated with paid inputs, not promoted by scalar normalization alone.

For completeness the numerical covariance budget entering that theorem is now an actual estimate for the supplied pressure hierarchy. For `0<t<=1`,

\[
\begin{aligned}
K_{t,N}
 &=2\sum_{j=1}^{2N}C_0(jt/2)\\
 &\le96A_0t^{-3}+4A_\infty t^{-1}H_{2N}\\
 &\le B(t)\log(e+N),\qquad
          B(t)\le B_*(1+t^{-3}).
\end{aligned}
\tag{PB27}
\]

For the inner terms use radial monotonicity to get
`C_0(r)<=3A_0 r^(-3)` for `0<r<=1`; for outer terms use `A_infinity/r`. The logarithm is retained. The pointwise inner comparison does not assert that `r^(-3)` is integrable.

The endpoint/chain hafnian argument then gives, for genuine real positive-time point vectors with fixed separation and boundary margins,

\[
\|A_t^N v(y)\|^2
 \le D_{k,\rho}(1+N)^{2k}
              [B(t)\log(e+N)]^N.
\tag{PB28}
\]

These are exactly the real-vector hypotheses used by the cutoff theorem. No new bounded-insertion assertion or exponential-source-to-operator shortcut is made. The full law could contain a contact term; (PB26) is the correct OS bridge to this regular point construction.

## 7. Actual rotation theorem and the fixed-mollifier consequence

Apply the planar chain rotation theorem of [reflection-route.md](reflection-route.md), Sections 4--6, with the actual inputs (PB24)--(PB28) and the planar wedges already established in pressure-tangent. At order two radiality is provided by (PB15). The two-middle-insertion induction gives

\[
|s_{2k+2}(R_{\alpha+ib}x)|
 \le C_x(1+|b|)e^{3|b|}
\tag{PB29}
\]

on its glued angular continuations. Cubic quarter-turn periodicity only permits frequencies `4l`; contour shifts in (PB29) eliminate every `l!=0` because `3<4`. This establishes rotations of every regular separated moment in each coordinate plane. Locally integrable Wick majorants extend the identities to regular moment distributions. Formula (PB23) restores all contact terms, each of which is rotation invariant.

The full pressure law is moment-determinate by pressure-tangent, Section 7. Hence its entire law, rather than only its two-point function, is `O(3)` invariant. The zero branch from Section 2 is immediate. If `C_0=0` but `c>0`, (PB24) makes all nonconstant regular moments zero and (PB23) is the Gaussian white-noise hierarchy; the same conclusion follows without a nonzero point insertion.

**Actual pressure-tangent rotation theorem.** For the original nearest-neighbor critical free state, every subsequential limit with normalization `b_a=P^(-1)(a^3)` is stationary, `O(3)` invariant and moment-determinate; its moments have the Gaussian partial-contact expansion and analytic separated regular densities described above. This is a consequence of the new pressure compactness/transfer lemmas, the adopted frozen actual-model covariance and finite-mirror hierarchy results, and the new planar cutoff implication. Nonzero limit existence is not asserted.

In particular retain any one `epsilon>0` in the frontier's Gaussian tests. Distributional rotations make

\[
H_\epsilon(w)
 =S_4(g_{\epsilon,R_\theta x_1},\ldots,
                  g_{\epsilon,R_\theta x_4}),\qquad w=e^{i\theta},
\tag{PB30}
\]

constant for `|w|=1`. Its established holomorphy on `C*` makes it constant everywhere there. The disconnected pair terms are separately constant, so the connected four-point function is constant too. Both required little-`o` estimates follow for the **same fixed mollifier**. This does not assume rotation in defining the field or change `epsilon` with `w`.

This conclusion should update the earlier pending-bridge status only at the scope just proved: pressure-normalized subsequential laws, with the named frozen dependencies adopted. It does not resolve normalization, full-sequence uniqueness or the non-Gaussian/conformal parts of the original conjunction.

## 8. Exact source ledger and unneeded assumptions

Every frozen source below is in `TheorySwampland/ising-model` at commit `ad44e35149b82033b1705c47aabe30227b469c73`. The source statements and the proof portions used here were read. No new independent review was assigned.

| Source statement | Exact scope read | Use here | Additional unresolved model premise? |
|---|---|---|---|
| `work/compactness-route.md`, one-test compactness and moment proof | Any deterministic normalization of the original stationary ferromagnetic state; nonnegative fixed bump; full repeated-site Wick bound | Complete block proof reproduced in (PB4)--(PB8) | None |
| `work/arbitrary-tangent-covariance.md`, analytic theorem plus actual-model application | Original critical free nearest-neighbor state; every susceptibility tangent; concluding fixed-positive-smear and arbitrary-real-mesh transfer | Supplies (PB14)--(PB15), including off-origin continuity, local integrability, Coulomb tail and radiality | None after (PB8); this nontrivial frozen theorem is explicitly adopted |
| `work/higher-point-analyticity.md`, statement and strict-cut/propagation proof | Random tempered law with the specific covariance structure and finite-mirror polynomial RP/Wick inputs, including contacts | Supplies separated analyticity after checking all four input groups in Section 5.1 | None after PT and (PB15) |
| `work/contact-moment-decomposition.md`, setting, recursion, diagonal-stratum proof, OS isometry | Every actual fixed-smear/susceptibility tangent; does not assume residual ordinary positivity | Supplies Gaussian contact expansion and regular OS form; key proof reproduced in (PB21)--(PB26) | None; Gibbs deconvolution is unneeded |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/logarithmic-chain-insertions.md`, Sections 2--5 and 7 | Conditional analytic theorem for precisely stated regular hierarchy, radial local-integrability and Coulomb-tail inputs | Canonical self-adjoint insertion and chain domain; all hypotheses checked in Section 6 | None after the preceding rows |
| Current `reflection-route.md`, planar cutoff/Gram/angular argument | Finite mirrors plus canonical chain input with exponent below four | (PB29) and all-order rotations | New derivation, not independently reviewed this batch |

In the table, paths beginning `work/` lie under frozen `research/critical-3d-ising-conformal-limit/`; the longer path lies under frozen `research/`. Current source-growth and pressure-tangent supply pressure compactness, moment convergence, affine finite mirrors, moment determinacy and full-polynomial planar spectra.

The frozen `lattice-higher-point-convergence.md` was also read: its statement explicitly permits arbitrary normalizations with law/moment convergence and already explains the positive-bump reduction of a nonzero limit. Its pointwise lattice convergence theorem is not needed for the rotation proof here, since higher-point-analyticity supplies the requisite separated representative directly.

Neither the frozen full-round-cone theorem nor the proposed RP1 global rotation theorem is used. No field-theoretic mass gap, critical exponent or conformal Ward identity is inferred. If one insists on deriving radiality directly from PT3 alone, the pressure estimate (PB11) is not that derivation: the off-origin covariance regularity and finite-mirror radiality theorem are the substantive paid import in this route.

The only edit outside this new note was the requested repair of the literal `quad` typo in PT3 of `pressure-tangent.md`, restoring `\quad`.
