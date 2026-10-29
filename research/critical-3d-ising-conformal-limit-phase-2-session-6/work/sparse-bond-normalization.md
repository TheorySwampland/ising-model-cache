# Sparse bond changes preserve the magnetic normalization

Date: 2026-10-29, America/Los_Angeles. Thirteenth exploration batch.
Starting main: 2b532354e5aa6f78bc9cc850e06634421e28062e.
The research lead read the root guide and the complete unit entry.
Other units remain read-only. These are exploratory author derivations,
without independent certification or a literature-priority claim.

## 1. A spatially weighted criterion

Let \(\mu_0\) be the prescribed critical free nearest-neighbor
Ising state on \(\mathbb Z^3\), with coupling \(\beta_I\). Use
the original normalizer throughout the comparison:
\[
 \begin{gathered}
 G(x-y)=\mu_0(\sigma_x\sigma_y),\qquad
 \chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
 g(u)=e^{-|u|^2/2},\\
 M_R(f)=\sum_x f(x/R)\sigma_x,\qquad
 V_R=\mu_0M_R(g)^2,\qquad
 \Phi_R=V_R^{-1/2}\sum_x\sigma_x\delta_{x/R}.
 \end{gathered}
 \tag{SB1}
\]
All radii are real. No magnetic exponent or fixed amplitude is assumed.

Change the nearest-neighbor bonds to arbitrary nonnegative values
\(J_e\). This may be a fixed infinite inhomogeneous interaction or
an \(R\)-dependent family. Write
\[
 k_e=(J_e-\beta_I)_+,\quad h_e=(\beta_I-J_e)_+,\quad
 D_x^+=\sum_{e\ni x}k_e,\quad D_x^-=\sum_{e\ni x}h_e.
 \tag{SB2}
\]
The comparison permits arbitrary weakening, including deleted bonds.
For the positive part impose the explicit condition
\[
 \alpha:=\sup_x\sum_yG(x-y)D_y^+<1.
 \tag{SB3}
\]
When there are no enhancements, \(\alpha=0\). For a family of
interactions, its \(\alpha\)'s must have a common upper bound below one.

Set
\[
 u(v)=\langle v\rangle^{-4}=(1+|v|_2^2)^{-2},\qquad
 c_R(x)=\sum_yu(y/R)G(y-x),
 \tag{SB4}
\]
\[
 E_R^\pm=\sum_xD_x^\pm c_R(x)^2,\qquad
 \varepsilon_R=
       \frac{E_R^-+(1-\alpha)^{-1}E_R^+}{V_R}.
 \tag{SB5}
\]
The positive envelope \(u\) is summable on each rescaled lattice;
it need not be a Schwartz function. Infinite sums in (SB3)--(SB5)
have their literal nonnegative meaning.

**Whole-field and finite-source conclusion.** Let \(\mu_J\) be the
free zero-field state of the changed interaction, and let
\(\Phi_R^J\) denote its field normalized by the same \(V_R\).
There is a coupling such that
\[
 \boxed{\quad
   \bigl(E\|\Phi_R^J-\Phi_R\|_{-6}^2\bigr)^{1/2}
                       \le C\sqrt{\varepsilon_R}.
 \quad}
 \tag{SB6}
\]
Here \(H_{-6}\) is the fixed Hermite distribution space in ND5.
For every finite list of Schwartz functions and every compact
\(K\subset\mathbb C^m\),
\[
 \sup_{z\in K}\left|
  \mu_J e^{\sum_j z_j\Phi_R^J(f_j)}
      -\mu_0 e^{\sum_j z_j\Phi_R(f_j)}\right|
            \le C_{K,\mathbf f,\alpha}\varepsilon_R.
 \tag{SB7}
\]
Every fixed mixed moment has the same linear error. In particular,
\(\varepsilon_R\to0\) preserves every actual distribution-field
scaling limit, together with these moments and finite complex sources.
It does not assert existence or uniqueness of the original limit.

For an arbitrary set of \(N_R\) weakened bonds, (SB5) gives
\[
 \varepsilon_R\le C\frac{N_R\chi_R}{R^3}
                    \le C\frac{N_R}{R}.
 \tag{SB8}
\]
Thus \(N_R=o(R)\) is sufficient, with arbitrary locations and
weakening strengths. This improves the \(o(\sqrt R)\) sufficient
support size for completely arbitrary spin likelihoods in ND.
The improvement uses ferromagnetic pair interactions at every
point of the interpolation. It is not a conclusion for arbitrary
local priors of the same cardinality.

## 2. The adopted spatial and color-coupling inputs

We use the original-model inputs already established and used in
ND2--ND5 and HR6--HR11:
\[
 \begin{gathered}
 cR^{4/3}\le\chi_R\le CR^2,\qquad
 \chi_L\le C(L/R)^2\chi_R\quad(L\ge R),\qquad
 V_R\asymp R^3\chi_R,\\
 G(z)\le C/(1+|z|_\infty),\qquad
 G(z)\le C\chi_R/(R^2|z|_\infty)\quad(|z|_\infty\ge R),\\
 c_R(x)\le C\chi_R,\qquad
 \mu_0M_R(u)^2\le CV_R,\qquad
 \|\delta_v\|_{-6}\le C u(v).
 \end{gathered}
 \tag{SB9}
\]
The row and variance estimates extend from the ND proof directly
to the displayed summable envelope. We also use zero-field GKS,
GHS for nonnegative fields, and the Ising Wick upper bound.
These are applied to ferromagnetic pair models, never to a
generated signed multispin action.

The ordered-FK Hilbert-space coupling is an existing result of
this unit, MT16--MT20. If two free FK partitions are ordered,
and \(\|v_x\|_H\le C_H a_x\) with \(a_x\ge0\), then their
fair cluster colors admit a coupling with
\[
 E\left\|\sum_xv_x(\sigma_x^+-\sigma_x^-)\right\|_H^2
      \le C_H^2\bigl[\operatorname{Var}_+X_a
                             -\operatorname{Var}_-X_a\bigr].
 \tag{SB10}
\]
For two intermediate laws bracketed by the same FK laws,
gluing through one colored marginal gives an extra factor two
in the square-root bound. We adopt that proof and do not claim
a new color coupling here. The new work is a spatially weighted
bound for its variance loss, including a resolvent criterion
for sparse enhancements.

## 3. Two-leg response and arbitrary weakening

In any finite zero-field ferromagnetic pair model, differentiating
one bond \(e=\{a,b\}\) gives
\[
 \begin{split}
 0\le\partial_{J_e}G_J(x,y)
 &=\operatorname{Cov}_J(\sigma_x\sigma_y,\sigma_a\sigma_b)\\
 &\le G_J(x,a)G_J(y,b)+G_J(x,b)G_J(y,a).
 \end{split}
 \tag{SB11}
\]
The lower bound is GKS. For the upper bound, GHS says that
the third field derivative is nonpositive on the positive
field orthant; it vanishes at zero by spin flip. Its right
derivative in any positive coordinate is therefore nonpositive
at zero. This is the fourth truncated correlation inequality.
Expanding that cumulant gives (SB11), including repeated sites.

For a nonnegative summable source \(a\), put
\(c_J^a(x)=\sum_y a_yG_J(x,y)\). It follows that
\[
 0\le\partial_{J_e}\operatorname{Var}_JX_a
                              \le2c_J^a(a)c_J^a(b).
 \tag{SB12}
\]
Along the path from \(\beta_I\) to \(J^-_e=\beta_I-h_e\),
GKS bounds every row by the original row. Hence
\[
 \begin{split}
 0\le\operatorname{Var}_0M_R(u)
       -\operatorname{Var}_{J^-}M_R(u)
 &\le2\sum_{e=\{a,b\}}h_e c_R(a)c_R(b)\\
 &\le\sum_xD_x^-c_R(x)^2=E_R^-.
 \end{split}
 \tag{SB13}
\]
No lower bound on a weakened coupling and no smallness of
\(\sum h_e\) is used. Combining (SB10), (SB13), and the last
bound in (SB9) proves (SB6) for weakening alone. The uniform
row estimate and \(\sum_xD_x^-\le2\beta_I N_R\) prove (SB8).

## 4. An explicit condition for enhancements

Here all matrices are first on a finite free graph. Let \(K\)
be the symmetric adjacency matrix with entries \(K_{ab}=k_e\),
let \(D\) be the diagonal matrix with entries \(D_x^+\), and let
\(G_0\) denote its original free two-point matrix. It is
entrywise bounded by the infinite original \(G\).
For \(G_t\), the two-point matrix at couplings
\(\beta_I+tk_e\), (SB11) says entrywise that
\[
                 \dot G_t\le G_tKG_t.
 \tag{SB14}
\]
Moreover
\[
 \|G_0K\|_{\infty\to\infty}
    =\sup_x\sum_yG_0(x,y)D_y^+\le\alpha<1.
 \tag{SB15}
\]
The nonnegative matrix series
\[
 H_t=(I-tG_0K)^{-1}G_0
       =\sum_{n\ge0}t^n(G_0K)^nG_0
 \tag{SB16}
\]
therefore exists for \(0\le t\le1\), satisfies
\(\dot H_t=H_tKH_t\), and starts at \(G_0\).
The vector field \(A\mapsto AKA\) is increasing entrywise
on nonnegative matrices. The usual first-crossing comparison
for this finite system (or its integral inequality with an
arbitrarily small positive initial perturbation) yields
\[
                         G_t\le H_t
                      \quad\hbox{entrywise}.
 \tag{SB17}
\]
Only entrywise order is asserted here; a positive-semidefinite
order between \(G_t\) and \(H_t\) is not needed.

There is a useful weighted energy estimate for this resolvent.
On the support of \(D\), set
\[
 B=D^{1/2}G_0D^{1/2},\qquad
 S=D^{-1/2}KD^{-1/2}.
 \tag{SB18}
\]
The Schur test with weights \(\sqrt{D_x^+}\), using (SB3),
gives \(\|B\|_{2\to2}\le\alpha\). Also
\(-D\le K\le D\) as quadratic forms: each edge contributes
the nonnegative forms \(k_e(v_a-v_b)^2\) and
\(k_e(v_a+v_b)^2\), respectively. Thus \(\|S\|\le1\).
Zero-degree coordinates can be omitted.

For \(a\ge0\), put \(d=D^{1/2}G_0a\). The series in (SB16)
gives
\[
 D^{1/2}H_ta=(I-tBS)^{-1}d,
 \qquad
 \|D^{1/2}G_ta\|_2\le\frac{\|d\|_2}{1-t\alpha}.
 \tag{SB19}
\]
For the quadratic form, the same series starts with
\(d^{\mathsf T}Sd\), then \(d^{\mathsf T}SBSd\), and so on.
Consequently
\[
 0\le a^{\mathsf T}(G_1-G_0)a
                    \le\frac{\|d\|_2^2}{1-\alpha}.
 \tag{SB20}
\]
This argument bounds the absolute value of each scalar term
by its operator norm; its entrywise origin also ensures the
nonnegative total. In addition,
\[
 \|d\|_2^2\le\alpha\,a^{\mathsf T}G_0a,
 \qquad
 a^{\mathsf T}G_1a\le\frac{a^{\mathsf T}G_0a}{1-\alpha}.
 \tag{SB21}
\]
For the first inequality, the nonzero eigenvalues of
\(G_0^{1/2}DG_0^{1/2}\) equal those of \(B\).
No inverse of \(G_0\) is required.

In particular, with \(a_x=u(x/R)\),
\[
 \operatorname{Var}_{J^+}M_R(u)
      -\operatorname{Var}_{J^-}M_R(u)
              \le E_R^-+\frac{E_R^+}{1-\alpha},
 \qquad J_e^+=\beta_I+k_e.
 \tag{SB22}
\]
Both \(\mu_0\) and \(\mu_J\) lie between these FK laws.
(SB10) and the MT20 gluing bound prove (SB6) in full.
This is a condition on the actual original Green kernel,
not on an unknown perturbed critical exponent.

## 5. Entire finite-source comparison at linear cost

We use the already-paid local even-response argument
LE3 and LE9--LE11, in its ferromagnetic pair setting.
For a nonnegative source \(a\), a zero-field reference
\(\nu\), and \(X_a=\sum_xa_x\sigma_x\), it says
\[
 0\le\frac{\operatorname{Cov}_\nu
                    (\sigma_b\sigma_c,e^{X_a})}
                       {\nu e^{X_a}}
       =\nu_a(\sigma_b\sigma_c)-\nu(\sigma_b\sigma_c)
       \le c_\nu^a(b)c_\nu^a(c).
 \tag{SB23}
\]
Indeed the field-induced pair increment is bounded by the
product of the two means, and GHS bounds those means by
their zero-field linear responses. GHS also gives
\(\nu e^{X_a}\le\exp(\nu X_a^2/2)\).

For complex coefficients, set
\[
 Z=\sum_jz_j V_R^{-1/2}M_R(f_j),\qquad
 a_x=V_R^{-1/2}\sum_j|z_j|\,|f_j(x/R)|.
 \tag{SB24}
\]
Coefficientwise GKS at zero field implies
\[
 |\operatorname{Cov}_\nu(\sigma_b\sigma_c,e^Z)|
       \le\operatorname{Cov}_\nu(\sigma_b\sigma_c,e^{X_a})
       \le e^{\nu X_a^2/2}c_\nu^a(b)c_\nu^a(c).
 \tag{SB25}
\]
For finite graphs this follows by absolutely convergent Taylor
series: the covariance of each spin monomial with a pair is
nonnegative. The extension to the summable sources follows
by truncation and the same exponential bound.

On a compact set of \(z\)'s, \(a_x\le C u(x/R)/\sqrt{V_R}\).
Integrate first from \(\beta_I\) to \(J^-\), then from
\(J^-\) to \(J\). On the first path, (SB13) bounds the
integrated product of rows by \(CE_R^-/V_R\). On the
second, the comparison in (SB17) is still valid with the
larger initial matrix \(G_0\); hence (SB19) yields
\[
 \begin{split}
 \int_0^1\sum_{e=\{b,c\}}k_e
                       c_t^a(b)c_t^a(c)\,dt
 &\le\frac12\int_0^1\|D^{1/2}G_ta\|_2^2\,dt\\
 &\le\frac{\|D^{1/2}G_0a\|_2^2}{2(1-\alpha)}.
 \end{split}
 \tag{SB26}
\]
We used \(\int_0^1(1-t\alpha)^{-2}dt=(1-\alpha)^{-1}\),
with the continuous interpretation at zero. The exponential
factor in (SB25) is uniformly bounded by (SB9), (SB21),
and the source envelope. This proves (SB7). Cauchy's
formula on a slightly larger compact polydisc gives the
claimed mixed-moment errors.

There is also convergence in every fixed Wasserstein
order on \(H_{-6}\). Wick and (SB21), followed by the
convergent Hermite sum in ND5, give
\[
 \|\,\|\Phi_R^J\|_{-6}\,\|_{L^p}
       +\|\,\|\Phi_R\|_{-6}\,\|_{L^p}
                            \le C_\alpha\sqrt p\quad(p\ge2).
 \tag{SB27}
\]
For \(0<\varepsilon_R\le1/2\), splitting the coupled
norm at \(C\sqrt{\log(e/\varepsilon_R)}\) gives
\[
 W_p(\Phi_R^J,\Phi_R)\le
 \begin{cases}
 C_\alpha\sqrt{\varepsilon_R},&1\le p\le2,\\
 C_{p,\alpha}\varepsilon_R^{1/p}
 [\log(e/\varepsilon_R)]^{(p-2)/(2p)},&p>2.
 \end{cases}
 \tag{SB28}
\]
The finite-source error (SB7) is stronger than what this
generic coupling interpolation alone gives.

All proofs so far were finite-volume proofs uniform in the
outer free graph. Exhaust free boxes, first truncate each
summable source, and then remove its truncation using the
row and moment envelopes. Finite-dimensional coupled spin
marginals have subsequential limits; Fatou on finite Hermite
sums and then on the full sum preserves (SB6). This defines
the stated free-state comparison also for infinitely many
changed bonds with finite budgets. It needs no global
Radon--Nikodym density, no uniqueness claim for the changed
Gibbs interaction, and no convention about independently
coloring an infinite FK cluster.

## 6. Fixed interactions and normalization drift

In this section \(J\) is fixed as \(R\) changes. Write
\[
 V_R^J=\mu_JM_R(g)^2,\qquad b_R=V_R^{-1/2},\quad
 b_R^J=(V_R^J)^{-1/2},\qquad \mathcal D=R\partial_R.
 \tag{SB29}
\]
Spin flip makes these variances centered. Every fixed
\(\mathcal D^jg(x/R)\) is a polynomial times the Gaussian
and is bounded in absolute value by \(C_j u(x/R)\).
Also \(\mu_J(\sigma_x\sigma_y)\) and
\(G(x-y)\) both lie between the pair correlations of
\(J^-\) and \(J^+\). Applying the positive quadratic-form
gap (SB22) to the absolute source envelopes gives
\[
 |\mathcal D^j(V_R^J-V_R)|
                  \le C_jV_R\varepsilon_R,
             \qquad j=0,1,2,\ldots .
 \tag{SB30}
\]
The constants may depend on the fixed order and on the
common enhancement margin. Differentiation acts only on
the two source profiles. Infinite sums are justified by
the same absolute envelopes.

The original bounds \(|\mathcal D^jV_R|\le C_jV_R\)
are ND23. Quotient and logarithm differentiation therefore
give, whenever \(\varepsilon_R\to0\),
\[
 \left|\mathcal D^j\left(\frac{V_R^J}{V_R}-1\right)\right|
       +\left|\mathcal D^j\log\frac{V_R^J}{V_R}\right|
                 \le C_j\varepsilon_R
 \quad\hbox{for all sufficiently large }R.
 \tag{SB31}
\]
In particular,
\[
 \frac{b_R^J}{b_R}\longrightarrow1,
 \qquad
 R^q b_R\longrightarrow\lambda\in(0,\infty)
 \quad\Longleftrightarrow\quad
 R^q b_R^J\longrightarrow\lambda.
 \tag{SB32}
\]
The amplitude multiplier is exactly one. Self-normalizing
\(\Phi_R^J\) by \(b_R^J\) also leaves the comparison limit
unchanged, by (SB27) and (SB31).

If the spatial budget is integrable, there is the stronger
absolute drift estimate
\[
 \int_{R_0}^{\infty}
 \left|\mathcal D\log b_R^J-\mathcal D\log b_R\right|
               \frac{dR}{R}
       \le C\int_{R_0}^{\infty}\varepsilon_R\frac{dR}{R}.
 \tag{SB33}
\]
Without this integrability, (SB32) still pays convergence
of the signed drift integral. It does not pay absolute
convergence. This distinction is the same one retained
in ND and in the new Gaussian renewal note.

Let \(c_R^J\) and \(c_R^0\) be the correlations of
\(M_R(g)\) and \(M_{2R}(g)\) in the respective states.
Both profiles are bounded by \(C u(x/R)\), and
\(V_{2R}\asymp V_R\) by (SB9). The same covariance gap
and denominator comparison give
\[
 |c_R^J-c_R^0|+|\log c_R^J-\log c_R^0|
                                   \le C\varepsilon_R.
 \tag{SB34}
\]
For the logarithm use the positive lower bound for
\(c_R^0\) from FG16, and then \(\varepsilon_R\to0\).
Thus an integrable budget also pays replacement in GC's
signed correlation integral. A power-decaying budget
pays absolute replacement of FG's weighted sampled series.
As in ND28, the finite correction to the numerical series
must be retained in any amplitude formula. Translation-
invariant radial-mass identities are not asserted directly
for the inhomogeneous state.

## 7. Fixed infinite sparse defect sets

The location-sensitive form of the original row bound is
\[
 \boxed{\quad
 c_R(x)\le C\chi_R
               \min\left\{1,\frac{R}{1+|x|_\infty}\right\}.
 \quad}
 \tag{SB35}
\]
For \(L=|x|_\infty\ge4R\), split the convolution into
\(|y|_\infty\le L/2\), \(|y-x|_\infty\le L/2\),
and their complement. The first part is at most
\(C\chi_R(R^2L)^{-1}\sum_yu(y/R)
 \le CR\chi_R/L\).
In the second, \(u(y/R)\le C(R/L)^4\), and the
susceptibility comparison bounds its sum by
\(C\chi_R(R/L)^2\). In the remaining annulus
\(L/2\le|y|_\infty\le2L\), use the same source bound
and \(G(y-x)\le C\chi_R/(R^2L)\); its contribution is
again at most \(C\chi_R(R/L)^2\). Finally the shells
\(|y|_\infty\asymp2^nL\), \(n\ge1\), contribute at
most \(C\chi_R(R/(2^nL))^2\), a summable sequence.
For smaller \(L\), the uniform bound in (SB9) suffices.

Let \(D_x=D_x^-+D_x^+\). Equations (SB5), (SB9),
and (SB35) imply
\[
 \varepsilon_R\le C_\alpha\frac{\chi_R}{R^3}
   \sum_xD_x\min\left\{1,\frac{R^2}{(1+|x|_\infty)^2}\right\}.
 \tag{SB36}
\]
Suppose the fixed weighted defect set has the growth bound
\[
             \sum_{|x|_\infty\le L}D_x\le C(1+L)^d,
                  \qquad 0\le d<2.
 \tag{SB37}
\]
The inner ball contributes \(O(R^d)\); the outer
dyadic shells contribute \(O(R^d2^{(d-2)n})\).
Consequently
\[
            \varepsilon_R\le C_\alpha\chi_RR^{d-3}
                                  \le C_\alpha R^{d-1}.
 \tag{SB38}
\]
This has several concrete consequences.

* Every fixed infinite set of arbitrarily weakened bonds
  satisfying (SB37) with \(d<1\) preserves all actual
  magnetic limits and their fixed amplitudes. Its absolute
  normalizer-drift tail is \(O(R_0^{d-1})\). Such a change
  need not be a finite-spin likelihood.
* Enhancements can be included if their weighted growth is
  uniformly sparse around every center:
  \[
   \sup_z\sum_{|x-z|_\infty\le L}D_x^+
                 \le\lambda C(1+L)^d,\qquad d<1.
   \tag{SB39}
  \]
  The infrared bound \(G(x)\le C/(1+|x|)\) and dyadic
  summation give \(\alpha\le C_d\lambda\). A sufficiently
  small fixed \(\lambda\) therefore pays (SB3). Weakening
  still has no strength restriction beyond \(J_e\ge0\).
* At the borderline \(d=1\), the budget is
  \(C\chi_R/R^2\). If the original cubic correlation sum
  \(b_3=\sum_xG(x)^3\) is finite, HR8 gives
  \[
   \varepsilon_R\le C[\log(2+R)]^{-1/3}\longrightarrow0.
   \tag{SB40}
  \]
  Thus this additional original-model premise makes an
  infinite line-type weakening preserve the field limits
  and normalization amplitude. More generally
  \(B_{3,R}=o(\log R)\) suffices. Neither premise is proved
  here, and this logarithmic bound does not pay absolute
  drift. Enhancements still require (SB3).
* Under actual radial mass regular variation of index
  \(\rho\), cube/ball inclusion and Potter bounds give
  \(\chi_R\le C_\eta R^{\rho+\eta}\) for each \(\eta>0\).
  Thus \(d<\min\{2,3-\rho\}\) pays a power-decaying
  budget and absolute drift. The regular-variation premise
  is the original one from RM/PI; it is not inferred from
  the presence of sparse defects.

For example, a bounded-strength sequence of bonds located
at exponentially separated distances has growth below
every positive power. Arbitrary weakening of that fixed
infinite sequence is covered unconditionally. A full
two-dimensional boundary, a positive-density interaction
change, and a general homogeneous critical hardening are
not covered by (SB38).

## 8. What remains and source ledger

The new conclusions are the weighted two-leg budget,
its control of complete finite sources, the enhancement
resolvent, and the fixed infinite-support consequences.
They extend the local-defect scope of ND and make useful
use of HR's cubic Hardy estimate. They neither identify
the original magnetic amplitude nor prove a Binder floor,
scale-law uniqueness, or conformal invariance.

The following unchanged inputs are adopted at the starting
snapshot, without a new independent audit:

* [Local normalization drift](local-normalization-drift.md),
  ND2--ND5 and ND23--ND28, blob
  `cdae24c17aa9b16aa81be1f31589aa7a7e696dd0`: original
  susceptibility, row, Hermite, and fixed-profile derivative
  bounds; distinction between signed and absolute drift.
* [Magnetic--thermal modulus](magnetic-thermal-modulus.md),
  MT16--MT20: the exact variance-loss coloring coupling,
  including gluing for two intermediate laws. Its finite
  free-graph formulation is retained.
* [Local even response](local-even-response.md), LE3 and
  LE9--LE11: positive-field pair response and coefficientwise
  GKS domination for complex sources at a pair reference.
* [Higher replica normalization](higher-replica-normalization.md),
  HR6--HR11, blob `14b6febead047b874e90bf83ecf7589920b34584`:
  sliding infrared control and the original cubic Hardy bound.
* [Gaussian correlation rigidity](gaussian-correlation-rigidity.md)
  and [finite certificates](finite-gaussian-correlation-certificates.md):
  the existing amplitude and signed-series criteria, used only
  after the original observables are replaced at the displayed cost.
* Session 4, `work/thermal-source-comparison.md`, blob
  `93a3e4288461074a02456928e7649cf52ec72b08`, TU1--TU5:
  the separate thermal comparison for an ordinary wired
  screening observable. The present zero-field two-leg
  estimate does not replace that wired response or its
  ordinary boundary-mean obligation.

For the underlying FK representation and order, a primary
reference is G. Grimmett, *The Random-Cluster Model* (2006),
[author material](https://www.statslab.cam.ac.uk/~grg1000/books/rcm1-1.pdf),
DOI [10.1007/978-3-540-32891-9](https://doi.org/10.1007/978-3-540-32891-9).
The new matrix and spatial estimates above are given in full;
no external sparse-universality theorem is imported.
