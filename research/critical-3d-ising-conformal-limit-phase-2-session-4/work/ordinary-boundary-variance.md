# Ordinary boundary variance loss on a positive density of scales

Date: 2026-10-29 UTC. Research baseline:
`25ae21286e9a5065ea943f6226ae63ccbe300daf`. The complete unit ENTRY
was reread for this continuation. This is an exploratory author
derivation, without an independent-review or literature-priority claim.

## 1. Outcome and inherited comparison

Let `mu` be the prescribed infinite-volume critical free nearest-neighbor
Ising state on `Z^3`, and use

\[
B_R=[-R,R]^3\cap\mathbb Z^3,\quad
F_R=S_R=\sum_{x\in B_R}\sigma_x,\quad
V_R=\operatorname{Var}_\mu S_R,
\]
\[
M_R=E_{B_{2R},+}S_R,\qquad u_R=M_R/\sqrt{V_R},\qquad
V_R^+=\operatorname{Var}_{B_{2R},+}S_R.
\tag{OB1}
\]

The plus law has only the ordinary physical exterior boundary of
`B_(2R)`. The normalization remains the original infinite free `V_R`.

The main spatial conclusion is that, on the positive lower density of
radii already constructed in [annular-variance.md](annular-variance.md),

\[
\boxed{V_R-V_R^+\ge\delta_K V_R,\qquad
\delta_K=\big((2K-1)^3-27\big)^{-2}>0,\quad K=67.}
\tag{OB2}
\]

A finite field on the actual exterior neighbor layer realizes at least
half this loss for all sufficiently large such radii. One explicit
sufficient strength per boundary spin is `3 log(R+2)`. This is an actual
exterior-source variance loss, but its variance-normalized source time
diverges. No fixed normalized-time response floor is proved.

The universal comparison used here is **inherited**, not new. Phase 1's
[field-envelope-posterior-slack.md, Sections 1--2](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/field-envelope-posterior-slack.md)
already proves that all-plus pinning minimizes the covariance matrix
among all patterns of any fixed observed set, and proves the associated
nonlinear posterior and Gaussian-Schur comparisons. Its full proof was
read for this continuation. The separate complete derivation in
[fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)
was also read. Both derive the comparison from Ding--Song--Sun's
arbitrary-real-field covariance theorem by a Hessian and a two-ghost
Schur complement. Ordinary GHS alone is not being used to compare
arbitrary mixed boundary patterns.

The addition here is the application to the ordinary domain boundary,
the paid annular positive-density criterion, and explicit finite-source
costs. The finite-annulus variant in Section 6 likewise reuses the
Phase-1 inverse-covariance comparison with full prior credit.

## 2. The finite comparison and its exact domain

On a finite pair-ferromagnetic graph, let `C_h` be the connected spin
covariance at real field `h`. The inherited field-envelope theorem is

\[
H_i\ge |h_i|\quad\hbox{for all }i
\quad\Longrightarrow\quad C_H\preceq C_h.
\tag{OB3}
\]

The matrix order tests every signed linear probe. It does not assert
`C_h <= C_0` in Loewner order for arbitrary signed `h`.

For clarity, the short mechanism paying OB3 is retained. DSS Corollary
1.3 gives the scalar bound
`Cov_h(sigma_a,sigma_b) <= Cov_0(sigma_a,sigma_b)` for every signed
field. The Hessian of this scalar covariance at zero is therefore
negative semidefinite, so

\[
D^{ab}_{ij}=-\kappa_4(\sigma_a,\sigma_b,\sigma_i,\sigma_j)
\succeq0.
\tag{OB4}
\]

This is differentiation of a scalar maximum in arbitrary directions,
not an entrywise-to-Loewner promotion. Add two zero-field ghosts `a,b`
with couplings `(H_i+h_i)/2` and `(H_i-h_i)/2` to site `i`, and a
positive finite ghost-to-ghost coupling. All couplings are nonnegative.
With `g=E sigma_a sigma_b`, finite energy and the direct ghost edge give
`0<g<1`. The `{a,b}` block of OB4 is
`2g [[1,g],[g,1]]`. If `p_i=E sigma_i sigma_a` and
`q_i=E sigma_i sigma_b`, its off-diagonal columns are `2gp,2gq`.
The Schur complement on the original sites is

\[
\mathcal S=D^{ab}_{II}
-\frac{2g}{1-g^2}
 (pp^{\mathsf T}+qq^{\mathsf T}
       -gpq^{\mathsf T}-gqp^{\mathsf T})\succeq0.
\]

The exact conditional means and second moments in the aligned and
opposite ghost sectors give

\[
C_h-C_H=\frac{2}{1-g^2}\mathcal S\succeq0.
\tag{OB5}
\]

The aligned sector generates `H`, and the opposite sector generates
`h`. Ghost-edge weights cancel within each normalized sector. This
reconstructs the prior proof and fixes the field and matrix conventions.

Now let `Lambda` be any finite lattice domain, and let

\[
T=\partial^{\rm ext}\Lambda
=\{y\notin\Lambda:y\sim x\text{ for some }x\in\Lambda\}
\]

be its actual exterior neighbor set. Conditional on `sigma_T=tau`, the
field at an interior site is

\[
h_x^\tau=\beta_c\sum_{y\in T:y\sim x}\tau_y,
\qquad
H_x=\beta_c\#\{y\in T:y\sim x\},
\qquad |h_x^\tau|\le H_x.
\tag{OB6}
\]

Thus, on the entire interior covariance matrix,

\[
\boxed{C_{\Lambda,+}\preceq C_{\Lambda,\tau}
       \quad\hbox{for every boundary pattern }\tau.}
\tag{OB7}
\]

No internal separator is imposed. The field `H` in OB6 is exactly the
ordinary plus boundary field, with its ordinary number of outgoing
nearest-neighbor bonds.

## 3. DLR projection onto the physical boundary

Let `F` be any real linear spin observable supported in `Lambda`, and
let `G` be any square-integrable observable measurable outside `Lambda`,
with `Var_mu G>0`. Define

\[
m_T=E_\mu[F\mid\sigma_T],\qquad
V=\operatorname{Var}_\mu F,\qquad
V^+=\operatorname{Var}_{\Lambda,+}F.
\]

Then the original state satisfies

\[
\boxed{
V-V^+\ge\operatorname{Var}_\mu m_T
\ge\frac{\operatorname{Cov}_\mu(F,G)^2}
          {\operatorname{Var}_\mu G}.}
\tag{OB8}
\]

**Proof.** The nearest-neighbor DLR specification gives
`E[F | sigma_(Lambda^c)]=m_T`. Averaging that specification over the
unobserved exterior also shows that, conditional only on `sigma_T`, the
inside law is the finite Ising law with field OB6. Consequently

\[
V=E_\mu\operatorname{Var}_\mu(F\mid\sigma_T)
  +\operatorname{Var}_\mu m_T
\ge V^++\operatorname{Var}_\mu m_T,
\tag{OB9}
\]

by OB7. Since `G` is exterior measurable,

\[
\operatorname{Cov}_\mu(F,G)
=\operatorname{Cov}_\mu(m_T,G).
\]

Cauchy--Schwarz proves the second inequality. This proof does not
replace the nonlinear posterior `m_T` by its best linear regression.
It works for signed coefficients of `F` because OB7 is a matrix order.
The softening estimate below will use nonnegative coefficients.

Every conditional boundary pattern has positive probability by finite
energy. No infinite covariance inverse occurs. Alternatively, for
finite-support `F,G`, one can first use free outer boxes, hold all
supports and fields fixed while exhausting, and then pass their finite
marginal moments. The given infinite free state is the resulting state;
the scale is increased only afterward. For a general square-integrable
exterior `G`, the DLR and conditional-expectation proof above already
applies directly.

OB8 is compatible with Gaussian regression. It pays a boundary-induced
variance loss; it does not lower-bound the excess over the Gaussian
Schur loss or any zero-field fourth cumulant.

## 4. The annular criterion pays a positive-density endpoint

Use the exact sets and constants of AV4--AV13 in
[annular-variance.md](annular-variance.md):

\[
k=64,\quad K=k+3=67,\quad \ell_R=2R+1,
\]
\[
D_R=\bigcup_{2\le|d|_\infty\le K-1}(B_R+\ell_Rd),
\quad G_R=\sum_{x\in D_R}\sigma_x,
\quad C_R=\operatorname{Cov}_\mu(S_R,G_R).
\tag{OB10}
\]

There are

\[
N_K=(2K-1)^3-27
\tag{OB11}
\]

disjoint tiles in this annulus. It is entirely exterior to `B_(2R)`
and its adjacent exterior layer. Translation invariance and the `L^2`
triangle inequality give

\[
\operatorname{Var}_\mu G_R\le N_K^2 V_R.
\tag{OB12}
\]

For completeness, the paid scale quantifier is the following. Let
`R_0>=k` and choose any integer grid satisfying

\[
kR_j\le R_{j+1}\le kR_j+k.
\]

With the actual lower variance `V_R>=c_v R^(13/3)` adopted and derived
in AV3, set

\[
a=\log28,\quad b=3\log K,\quad
\lambda=\tfrac{13}{3}\log k-3\log K,
\quad \theta=\frac{\lambda-a}{b-a}>0,
\quad D_0=\log\frac{V_{R_0}}{c_vR_0^{13/3}}.
\tag{OB13}
\]

The actual annular theorem proves

\[
\#\{0\le j<N:C_{R_j}>V_{R_j}\}
\ge\theta N-\frac{D_0}{b-a}.
\tag{OB14}
\]

Here `theta>0.22`. The proof is the finite tiling bound
`V_(R_(j+1)) <= K^3(27V_(R_j)+C_(R_j))`, its companion
`V_(R_(j+1)) <= K^6 V_(R_j)`, and logarithmic summation against AV3.
No bounded boundary mean is a premise.

Apply OB8 with `Lambda=B_(2R)`, `F=S_R`, and this actual exterior
`G_R`. Equations OB12--OB14 give OB2 at every good index. Therefore

\[
\#\{0\le j<N:V_{R_j}^+\le(1-\delta_K)V_{R_j}\}
\ge\theta N-\frac{D_0}{b-a}.
\tag{OB15}
\]

This is a positive lower density on the stated geometric grid, not an
all-radius assertion. A finite change of the initial index preserves
the lower density. The denominator in every loss fraction is the
original infinite critical free variance.

## 5. Quantitative softening on the actual exterior layer

For an integer `R>=1`, put

\[
T_R=\partial^{\rm ext}B_{2R},\qquad
|T_R|=6(4R+1)^2,\qquad H_R=\sum_{y\in T_R}\sigma_y.
\]

The exterior layer consists of the six adjacent faces; no edge or
corner site that fails to neighbor the domain is needed. Consider the
finite-support tilt of the original state

\[
\frac{d\mu_{R,s}}{d\mu}
=\frac{e^{sH_R}}{\mu(e^{sH_R})},\qquad s\ge0.
\tag{OB16}
\]

Every field in this definition is finite at fixed `R,s`. The conditional
inside specification given `sigma_(T_R)` is unchanged. On the event
`A_R={sigma_(T_R)=+}`, its inside law is exactly the ordinary plus law
on `B_(2R)`.

Nonnegative-field monotonicity and the exact single-site tilt give

\[
\mu_{R,s}(\sigma_y)\ge\tanh s\quad(y\in T_R),
\qquad
\mu_{R,s}(A_R^c)\le |T_R|e^{-2s}=:\varepsilon_{R,s}.
\tag{OB17}
\]

For the single-site comparison, spin-flip symmetry at zero field gives
`mu_(s sigma_y)(sigma_y)=tanh s`; adding the other nonnegative fields
can only increase that mean. Thus OB17 is a union bound and does not
assume independence of the boundary spins.

Let `m_tau` and `v_tau` be the mean and variance of `S_R` in the domain
conditional on `sigma_(T_R)=tau`. FKG boundary monotonicity and spin
flip give

\[
-M_R\le m_\tau\le M_R,\qquad m_+=M_R.
\tag{OB18}
\]

The inherited envelope comparison and DSS give respectively

\[
V_R^+\le v_\tau\le V_R.
\tag{OB19}
\]

For the upper inequality, apply DSS entrywise on the finite interior
graph with its possibly signed field OB6 and use the nonnegative
coefficients of `S_R`. Its zero-field free-domain covariances are at
most the original infinite free covariances, by ferromagnetic volume
monotonicity. This accounts for the exact normalizer in OB19.

Total variance under the boundary tilt, with its actual nonuniform
pattern probabilities, now proves

\[
\boxed{
0\le\operatorname{Var}_{\mu_{R,s}}S_R-V_R^+
\le |T_R|e^{-2s}(V_R+4M_R^2).}
\tag{OB20}
\]

Indeed, the average of `v_tau-V_R^+` is zero on `A_R` and at most
`V_R` elsewhere. Also
`Var(m_tau) <= E[(m_tau-M_R)^2] <= 4M_R^2 mu_(R,s)(A_R^c)`.
This proves both terms of OB20. It simultaneously proves convergence
to the ordinary plus endpoint as `s` tends to infinity at each fixed
`R`, without exchanging the field and scale limits.

An explicit scale-dependent choice needs no estimate on `u_R`. Since
zero-field correlations are nonnegative,

\[
V_R\ge|B_R|=(2R+1)^3,\qquad M_R\le|B_R|,
\qquad u_R^2\le(2R+1)^3.
\]

Choose

\[
s_R=3\log(R+2),\qquad
e_R=6(4R+1)^2\frac{1+4(2R+1)^3}{(R+2)^6}=O(R^{-1}).
\tag{OB21}
\]

Then OB20 gives, at every radius,

\[
0\le\frac{\operatorname{Var}_{\mu_{R,s_R}}S_R-V_R^+}{V_R}
\le e_R\longrightarrow0.
\tag{OB22}
\]

In particular, at every sufficiently large good radius from OB14,

\[
\boxed{\operatorname{Var}_{\mu_{R,s_R}}S_R
       \le(1-\delta_K/2)V_R.}
\tag{OB23}
\]

The scale-dependent lower bound is also an exact positive temporal
response budget. Finite-source differentiation and GHS give

\[
\mathcal K_R(s)=-\kappa_{3,\mu_{R,s}}(S_R,S_R,H_R)\ge0,
\]
\[
\int_0^{s_R}\mathcal K_R(s)\,ds
=V_R-\operatorname{Var}_{\mu_{R,s_R}}S_R
\ge\tfrac12\delta_K V_R
\tag{OB24}
\]

at those good radii, and the integral through infinity equals
`V_R-V_R^+`. All sources here are at the ordinary exterior neighbor
layer. For differentiation, the source and the target are bounded at
fixed `R`; finite-volume GHS passes by free exhaustion before `R`
varies.

The normalized-time qualification is essential. Write

\[
W_R^T=\operatorname{Var}_\mu H_R,\qquad
\widetilde H_R=H_R/\sqrt{W_R^T},\qquad
t_R=s_R\sqrt{W_R^T}.
\tag{OB25}
\]

Then the same tilt is `exp(t_R tilde H_R)`, and
`W_R^T>=|T_R|` implies `t_R>=c R log R`, hence `t_R` diverges.
OB23--OB24 do not provide a floor for a fixed normalized source time.

## 6. A credited finite-annulus budget calibration

Phase 1's
[schur-pinning-capacity.md, equations (5)--(11)](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/schur-pinning-capacity.md)
already proves the finite-field inverse-covariance comparison. For any
finite observed set `I` containing `D`, let `C` be its zero-field
covariance. Its consequence for a field `h>0` on `D` is

\[
C_{h1_D}\preceq C-C_{I,D}
  [C_{D,D}+\sinh^{-2}h\,\mathrm{Id}_D]^{-1}C_{D,I},
\tag{OB26}
\]

where `Id_D` is the identity matrix. All inverses are finite
marginal inverses, including when hidden lattice sites are retained.
The complete prior proof was read; it differentiates the inverse
covariance after the DSS-Hessian ghost Schur bound. At fixed sets and
field, free exhaustion and finite-energy positivity pass OB26 to the
specified infinite free state. This is an adopted theorem, not a new
claim that the Ising posterior is Gaussian.

For the exact annulus OB10 set `d_R=|D_R|=N_K(2R+1)^3` and
`W_R^D=Var_mu G_R`. The trial charge `1_D` in OB26 gives

\[
V_R-\operatorname{Var}_{\mu_{hG_R}}S_R
\ge\frac{C_R^2}{W_R^D+d_R\sinh^{-2}h}.
\tag{OB27}
\]

Here `mu_(hG_R)` denotes the original state's finite tilt by `hG_R`,
with no deleted vertices. Choose

\[
h_R=\operatorname{arsinh}\sqrt{d_R/V_R}.
\tag{OB28}
\]

At every good radius, OB12 and `C_R>V_R` imply

\[
\boxed{\operatorname{Var}_{\mu_{h_RG_R}}S_R
\le\left(1-\frac1{N_K^2+1}\right)V_R.}
\tag{OB29}
\]

This source is supported in the displayed genuine exterior annulus,
which has radius of order `R`. The per-site field tends to zero:
`h_R <= sqrt(d_R/V_R) <= C R^(-2/3)` by the adopted lower variance.
Its normalized source time nevertheless obeys

\[
\tau_R=h_R\sqrt{W_R^D}\asymp_K\sqrt{d_R}
\asymp_K R^{3/2}
\quad\hbox{along the good radii}.
\tag{OB30}
\]

Indeed, Cauchy--Schwarz and OB12 give
`V_R < W_R^D <= N_K^2 V_R` there, while
`arsinh(sqrt(d_R/V_R))/sqrt(d_R/V_R) -> 1`.

This construction also lies outside the proved small-selection
window of [pin-selection.md](pin-selection.md). For its unnormalized
source `X_R=h_RG_R`, the selection parameter satisfies

\[
M_{X_R}:=\max_{i\in D_R}\operatorname{Cov}_\mu(X_R,\sigma_i)
\ge\frac{h_RW_R^D}{d_R}
\ge\frac{h_RV_R}{d_R}
\asymp\sqrt{V_R/d_R}\longrightarrow\infty
\tag{OB31}
\]

on those radii. Thus at source time one, the sufficient condition
`t M_(X_R)<1` is not met. This is a limitation of this paid source
budget, not a proof that a smaller source cannot produce the loss.

## 7. What is paid and what remains open

OB15 proves an ordinary physical plus-boundary variance deficit on a
positive lower density of scales. OB23 realizes it by finite fields
on the actual adjacent exterior layer, and OB29 gives a separate
finite-annulus realization with a vanishing per-site field. The latter
is a direct, credited application of the old Gaussian inverse-covariance
comparator; the spatial annulus and paid scale criterion are the new
combination.

All these source realizations have diverging variance-normalized time.
They do not pay an exterior variance deficit in the fixed-time or
small-selection window needed for the existing nonlinear response
transfer. They also do not give a positive excess over the Gaussian
regression comparator. The exact star examples in the cited Phase-1
pinning-capacity note already show why substantial pin-induced variance
loss can coexist with Gaussianization; no lattice counterexample is
being asserted here.

Consequently no boundary-mean bound, Binder floor, fixed-power
normalization, full-sequence uniqueness, or conformal covariance is
deduced. A useful next input would locate a positive fraction of this
ordinary exterior response inside the controlled source window, or
separate a positive nonlinear surplus from its Gaussian-compatible
projection loss. Neither implication is supplied by OB8 alone.

## Sources and adoption record

- Ding--Song--Sun,
  [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3),
  Corollary 1.3, equation (1.4): arbitrary-real-field entrywise
  covariance comparison. The primary theorem was read; the matrix
  consequence is the inherited Hessian/Schur derivation, not the literal
  statement of DSS.
- The two exact fixed-commit Phase-1 field-envelope proofs linked in
  Sections 1--2: adopted all-pattern covariance minimum and posterior
  comparison. Full source files were read before adoption.
- [annular-variance.md](annular-variance.md), AV3 and AV9--AV14:
  the adopted original-state lower variance, exterior annulus, and
  finite-prefix positive-density criterion. Its cited
  Duminil-Copin--Panis input and its exact quantifiers are retained.
- The exact fixed-commit Phase-1 pinning-capacity proof linked in
  Section 6: adopted finite-field inverse-covariance theorem. The old
  all-scale dilute interior pin construction is not relabeled as new.
- OB8--OB25 record the physical-boundary projection and its annular
  and finite-field consequences; OB27--OB31 record the matched costs of
  the credited finite-annulus application. No independent audit,
  computer-assisted universal proof, or complete-history novelty
  certification is claimed.
