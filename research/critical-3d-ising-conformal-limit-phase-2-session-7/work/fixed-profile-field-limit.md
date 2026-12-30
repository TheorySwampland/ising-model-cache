# A unique fixed-profile soft state and its complete infrared field comparison

Date: 2026-10-29 (UTC). Status: author exploration with complete
derivations and identified inputs; not independently reviewed.
The complete unit ENTRY and current status were read before this
continuation. The original conformal-limit proposition remains open.

This note makes four additions to
[inhomogeneous-hardening.md](inhomogeneous-hardening.md).

1. A sufficiently small spatial Green-potential perturbation of critical
   Ising has a unique Gibbs state. The proof controls positive boundary
   magnetization, not just the free two-point function.
2. For the fixed profile
   $g_x=L(1+|x|_\infty)^\alpha$, $\alpha>2$, with sufficiently large
   fixed $L$, the soft free state is the unique Gibbs law in the explicit
   polynomial-growth configuration class given below. The unbounded
   boundary amplitudes are included in the FK estimate.
3. The fixed soft state and original critical Ising have matching full
   $\mathcal S'$ field laws and all mixed Schwartz moments at one common
   original-Ising variance normalization. In fact they admit
   vanishing-error couplings in a fixed negative oscillator Hilbert
   space, in every fixed $L^p$.
4. Every common subsequential field law is translation invariant,
   reflection positive and mixing; its smeared moments cluster.
   At a fixed-power normalization, a law-convergence premise alone
   suffices for transfer of the full law and all moments. The same
   law-only improvement applies to the already established homogeneous
   hardening window.

These conclusions concern one spatially inhomogeneous microscopic law.
They do not construct a homogeneous Wilson–Fisher theory, identify a
critical exponent, prove non-Gaussianity, or prove uniqueness of the
possible continuum laws.

## 1. Setup and the exact inputs retained from the previous note

Let $J^0_{xy}=\beta_I\mathbf1_{\{x\sim y\}}$, and let $\mu_I$ be the
prescribed infinite-volume free critical nearest-neighbor Ising law.
Write $G(x,y)=E_{\mu_I}\sigma_x\sigma_y$ and $V_I(w)=w^TGw$.

The soft model has the same pair couplings $J^0$ and one-site laws
proportional to $e^{-g_x(\phi^2-1)^2}\,d\phi$; a hard site may instead
have the symmetric law on $\{-1,1\}$. Set

\[
 \tau_x=g_x^{-1},\qquad
 a_x=\tau_x+\sum_{y\sim x}\tau_y,\qquad
 \mathcal K=\sup_z\sum_xG(z,x)a_x,
\]
\[
 \mathcal K_{>A}=\sup_z\sum_{|x|_\infty>A}G(z,x)a_x.
 \tag{FP1}
\]

The full-field statements assume the fixed degree-two threshold and
smallness condition of IH6, with constants enlarged where needed, and

\[
 \mathcal K_{>A}\longrightarrow0.
 \tag{FP2}
\]

Here and below IH labels refer to the previous inhomogeneous note.
Its constructed canonical free Gibbs law is denoted $\mu_\tau^{\rm f}$.
The inputs used without repeating their proofs are:

- IH8: uniform local moments of every order for the canonical free law.
- IH11: GHS for unequal quartic priors, and the resulting Gaussian
  moment bounds for nonnegative linear sources.
- IH18–IH20: the exact spatial FK and physical-monomial comparisons.
- IH25 and IH39: matching broad-source moments and finite-dimensional
  laws, with the common positive-envelope variance prescribed there.
- SP6–SP20 of [spatial-response.md](spatial-response.md): the positive
  covariance resolvent and its quadratic-form and weighted row bounds.

The new uniqueness proof uses the published fact that the original
critical Ising plus magnetization vanishes. Theorem 1.2 and Corollary
1.4 of Aizenman–Duminil-Copin–Sidoravicius [ADCS] imply this for the
nearest-neighbor three-dimensional model. No corresponding result is
assumed for the new inhomogeneous model.

## 2. Ising uniqueness under a small spatial perturbation

The following theorem is useful independently of the soft-spin
construction.

**Theorem FP-U.** Let $D_{xy}=D_{yx}\ge0$ be nearest-neighbor coupling
increments. Define

\[
 d_x=\sum_yD_{xy},\qquad
 \kappa=\sup_z\sum_xG(z,x)d_x.
 \tag{FP3}
\]

If $2\kappa<1$, the Ising model with pair interaction $J^0+D$ has one
Gibbs state. More generally, any ferromagnetic pair model lying
coordinatewise between $J^0$ and $J^0+D$ has one Gibbs state.
Vanishing tails of the potential in FP3 are not required.

### 2.1 A bounded positive operator controlling boundary propagation

Put $T=D+\operatorname{diag}d$ and define the nonnegative kernel

\[
 C=\sum_{n\ge0}(GT)^nG.
 \tag{FP4}
\]

This is the same covariance envelope as SP6 at $t=1$. Since
$T\mathbf1=2d$,

\[
 \|GT\|_{\ell^\infty\to\ell^\infty}\le2\kappa.
 \tag{FP5}
\]

Every column of $G$ is bounded by one. Thus FP4 converges entrywise,
and

\[
 Cd=\sum_{n\ge0}(GT)^nGd
       \le\frac{\kappa}{1-2\kappa}\,\mathbf1.
 \tag{FP6}
\]

In every finite free graph $\Lambda$, the zero-field covariance along
$J^0+tD$, $0\le t\le1$, is bounded entrywise by $C$. Indeed, the
finite reference covariance is bounded by $G$, and the nonnegative
Neumann series for its envelope is bounded term by term by FP4.

Define

\[
 Q=CD,\qquad
 \|Q\|_{\infty\to\infty}
       \le\frac{\kappa}{1-2\kappa}.
 \tag{FP7}
\]

Each row of $Q$, and hence each row of
$e^Q=\sum_{n\ge0}Q^n/n!$, is summable. This row summability is the
boundary-passage input; the ordinary critical susceptibility is still
infinite.

### 2.2 Magnetization interpolation with the boundary field retained

In a finite graph fix an arbitrary nonnegative external field $h$.
It may be concentrated on the boundary. Let
$m_{t,x}=\langle\sigma_x\rangle_{J^0+tD,h}$ and let
$G^h_t$ denote the truncated covariance at that field.

For an edge $uv$, the exact third-cumulant identity and GHS give

\[
 \begin{aligned}
 \partial_{J_{uv}}m_x
 &=U_3(x,u,v)+m_uG^h(x,v)+m_vG^h(x,u)\\
 &\le m_uG^h(x,v)+m_vG^h(x,u).
 \end{aligned}
 \tag{FP8}
\]

GHS also gives $G^h\le G^0$ entrywise, by integrating the nonpositive
field derivatives of the truncated covariance from zero to $h$.
Consequently

\[
 0\le m_t'\le G^0_tD\,m_t\le Qm_t.
 \tag{FP9}
\]

Extend finite-volume vectors by zero off $\Lambda$. The positivity of
$Q$ and iteration of the integral inequality imply

\[
 m_{1,\Lambda,h}\le e^Qm_{0,\Lambda,h}.
 \tag{FP10}
\]

One can obtain FP10 directly by iterating Duhamel's inequality; the
remainder after $n$ iterations is bounded by
$\|Q\|^n/n!$, since Ising magnetizations lie in $[0,1]$.
There is therefore no issue with an infinite-matrix differential
equation. Fields equal to $+\infty$ at selected boundary vertices are
included by taking a monotone finite-field limit; summable rows allow
the right-hand side of FP10 to pass to that limit.

### 2.3 Removal of the boundary and uniqueness

Take growing cubes and fix their inner boundary spins to $+1$.
Equivalently, use nonnegative fields on that boundary and let them
increase to infinity. For each fixed vertex $x$, the baseline
$m_{0,\Lambda,h}(x)$ tends to zero by the critical Ising uniqueness
input [ADCS]. Boundary vertices themselves cause no problem: every
fixed vertex eventually lies in the interior, and all magnetizations
are bounded by one.

The summable rows of $e^Q$ and dominated convergence in FP10 show that
the perturbed wired-boundary magnetization also tends to zero at
every fixed vertex. In particular the usual plus magnetization is
zero. By spin-flip symmetry the minus magnetization is zero as well.

The plus and minus Ising states exist by the usual monotone
finite-volume construction. They can be coupled in coordinatewise
order; the expected coordinate differences are twice the plus
magnetizations, hence zero. They coincide. Every Ising Gibbs state
lies between them, by applying finite-volume ferromagnetic boundary
monotonicity in its DLR equation. This proves FP-U, including its
statement for intermediate pair interactions.

The conclusion does not follow merely from decay of a free two-point
function. FP8–FP10 explicitly control the positive boundary state.

## 3. Radial control when boundary amplitudes grow

This section pays the extra step needed to use FP-U for soft Gibbs
states. A bounded-field assumption is not imposed on arbitrary soft
boundary configurations.

### 3.1 A one-site estimate with a growing linear tilt

For fixed integers $k,m$ in a bounded range, consider

\[
 \nu_{g,k,b}(du)\propto
 (1+u)^k e^{-g[(1+u)^2-1]^2+bu}
             \mathbf1_{\{u>-1\}}\,du.
 \tag{FP11}
\]

Suppose $g\ge g_*$ and $|b|/\sqrt g\le B_0$, for a fixed $B_0$.
For each fixed $n$ and fixed quadratic weight $A$,

\[
 E|u|^ne^{Au^2}\le C_n g^{-n/2},
 \qquad
 |Eu|\le C\,\frac{1+|b|}{g}.
 \tag{FP12}
\]

For the first bound use $u^2(2+u)^2\ge u^2$ on $u\ge-1$,
rescale $v=\sqrt g\,u$, and dominate the fixed polynomial factor
against $e^{-c v^2+B_0|v|}$. A fixed interval around $v=0$ supplies
a uniform positive lower bound on the rescaled normalizer.
For the signed first moment, integration of the derivative of
$(1+u)^{k+1}e^{-g[(1+u)^2-1]^2+bu}$ gives

\[
 (8g-b)Eu
 =k+1+b-20gEu^2-16gEu^3-4gEu^4.
 \tag{FP13}
\]

The first part of FP12 bounds the right-hand side by $C(1+|b|)$,
and $|8g-b|\ge4g$ once the fixed threshold is increased. This
proves the second part. No inverse-radius boundary term occurs.

Expanding $(1+u)^m$ and using FP12 now gives

\[
 \left|\log E(1+u)^m\right|
       \le C_m\frac{1+|b|}{g}.
 \tag{FP14}
\]

Only fixed degrees one and two will be needed below.

### 3.2 Radial interactions and an FK ghost

In a finite soft graph let $H_x\ge0$ be arbitrary external fields
satisfying

\[
 H_x/\sqrt{g_x}\le1.
 \tag{FP15}
\]

Represent these fields by edges to one hard ghost spin of radius one
and sign $+1$. On fixing an FK record, the identity
$2\sinh(H_xr_x)=H_xr_x\int_{-1}^1e^{H_xtr_x}\,dt$
shows that the one-site tilts satisfy
$|b_x|\le DB+H_x$ and the prefactor degrees satisfy $k_x\le D+1$.
The hard ghost has no radial fluctuation, so its possibly unbounded
graph degree creates no amplitude-polymer edge. Soft–soft residual
couplings remain bounded by the original $B$.

Set

\[
 \theta_x=\frac{1+H_x}{g_x}.
 \tag{FP16}
\]

Provided $\sup_x\theta_x$ is sufficiently small, the weighted proof
IH14–IH17, with FP12 in place of the old bounded-tilt estimate,
gives

\[
 \left|\log E_{\rm radial}\prod_xr_x^{m_x}\right|
       \le C_p\sum_xm_x\theta_x,\qquad \sum_xm_x\le p.
 \tag{FP17}
\]

Here is the precise change in that proof. At a degree-one vertex
whose Mayer edge is taken linearly, integrate $u_x$ before taking
absolute values; FP12 gives $C\theta_x$. Every other vertex has at
least two powers of $u_x$, bounded by
$C_n g_x^{-n/2}\le C_n\theta_x^{n/2}$.
For a connected $m$-edge set the total inverse-parameter exponent is
at least $m$, with exponent at least one at each vertex.
A marked vertex therefore retains a factor $\theta_x$, and the
remaining factors are controlled by
$\theta_{\max}^{m-1}$. The one-edge activity has the improved bound
$C\theta_x\theta_y$. The same bounded-degree connected-edge count
and cluster criterion give a rooted cluster sum
$C\theta_x\theta_{\max}$.
Clusters avoiding an inserted site cancel in logarithmic ratios.
Adding FP14 proves FP17. This also explains why an external field on
the boundary does not produce an unaccounted volume factor in an
interior radial moment.

The all-record partition-ratio proof of IH18–IH20 now applies, with
interior comparison edges

\[
 J^+_{xy}(H)
   =J^0_{xy}\exp\{C(\theta_x+\theta_y)\}.
 \tag{FP18}
\]

It also bounds the ghost couplings by $H_xe^{C\theta_x}$.
For magnetization it is enough to open all ghost edges touching
$S_H=\{x:H_x>0\}$. Thus

\[
 0\le E_{\Lambda,H}\phi_x
 \le e^{C\theta_x}
       \left\langle\sigma_x\right\rangle_{
            \Lambda,J^+(H),\,S_H\ {\rm fixed}\ +}.
 \tag{FP19}
\]

Indeed, given radii and the record, the conditional sign expectation
is exactly the indicator that $x$ connects to the ghost. FP17 at
degree one bounds the radial factor. The all-record FK domination
then bounds this increasing connection event, and wiring $S_H$
only increases it. This proof keeps the boundary amplitudes in the
radial law throughout.

## 4. Uniqueness of the fixed soft profile in a specified growth class

Take

\[
 g_x=L(1+|x|_\infty)^\alpha,\qquad \alpha>2,
 \tag{FP20}
\]

with $L$ fixed and sufficiently large for the degree-two comparison,
including the one extra ghost prefactor in Section 3. Fix

\[
 0<q<\min\{\alpha-2,\alpha/2\}
 \tag{FP21}
\]

and define the configuration class

\[
 \Omega_q=
 \left\{\eta:\ \exists A<\infty,\
       |\eta_x|\le A(1+|x|_\infty)^q
       \text{ for every }x\right\}.
 \tag{FP22}
\]

**Theorem FP-S.** The canonical free law for FP20 is the unique DLR
Gibbs probability measure supported on $\Omega_q$.
For every deterministic $\eta\in\Omega_q$, finite-volume measures
in growing cubes with exterior values $\eta$ converge locally to
that free law. This holds for every $q$ in FP21.

No uniqueness claim is made here for a broader definition of
tempered configurations.

### 4.1 Same-sign domination retains the exterior amplitudes

Let $\Lambda_R=[-R,R]^3\cap\mathbb Z^3$. A deterministic exterior
configuration $\eta\in\Omega_q$ gives local fields

\[
 h_x^\eta=\beta_I
      \sum_{y\notin\Lambda_R:\,y\sim x}\eta_y,\qquad
 H_x=\beta_I
      \sum_{y\notin\Lambda_R:\,y\sim x}|\eta_y|.
 \tag{FP23}
\]

Thus $-H\le h^\eta\le H$. The real-spin density is log-supermodular:
the cross-coordinate terms are the nonnegative pair couplings and
the individual site potentials cancel in the lattice condition.
Ferromagnetic boundary monotonicity therefore gives

\[
 \mu_{\Lambda_R,-H}\preceq
 \mu_{\Lambda_R,h^\eta}\preceq
 \mu_{\Lambda_R,H}.
 \tag{FP24}
\]

The zero-field free law lies between the same extremes. The two
extremes are spin-flip images.

The field $H$ is supported on the inner boundary shell, and
$H_x\le C A(R+1)^q$ there. Since $g_x\ge cL(R+1)^\alpha$ on that
shell,

\[
 \max_x H_x/\sqrt{g_x}
       \le C A L^{-1/2}(R+1)^{q-\alpha/2}\longrightarrow0.
 \tag{FP25}
\]

FP15 therefore holds for all sufficiently large $R$, depending on
the actual boundary envelope constant $A$. Also
$\theta_{\max}$ is small: off the shell it equals $\tau_x$, while
on the shell its extra term is $O(A L^{-1}R^{q-\alpha})$.

### 4.2 One fixed Ising envelope dominates all sufficiently distant shells

Let $J^+_{\rm base}=\beta_Ie^{C(\tau_x+\tau_y)}$ on nearest-neighbor
edges, with the constant from FP18. Increase $L$ once so that its
increment over $J^0$ has Green potential below $1/8$.

For all sufficiently large $R$, FP18 differs from $J^+_{\rm base}$
only on edges meeting the shell. The mean-value bound for the
exponential, using small $\theta_{\max}$, gives an upper bound by
the edge increment

\[
 C'A\left[
  (1+|x|_\infty)^q\tau_x
          \mathbf1_{\{|x|_\infty>A_0\}}
 +(1+|y|_\infty)^q\tau_y
          \mathbf1_{\{|y|_\infty>A_0\}}\right].
 \tag{FP26}
\]

Here $A_0$ is a fixed large cutoff, chosen after the boundary
envelope $A$, and $R>A_0+2$. This is a dominating tail interaction,
not a claim that the true shell error occurs everywhere.

The infrared kernel estimate used in IH41, applied with exponent
$\alpha-q>2$, bounds the Green potential of FP26's row sum by

\[
 C_{\alpha,q}A L^{-1}(A_0+1)^{2+q-\alpha}.
 \tag{FP27}
\]

Choose $A_0$ so that this is below $1/8$. Adding FP26 to
$J^+_{\rm base}$ produces one fixed nearest-neighbor interaction
$\overline J\ge J^+(H)$ for every sufficiently large $R$.
Its increment over $J^0$ has $\kappa<1/4$.
Theorem FP-U therefore gives uniqueness of its Ising Gibbs state
and vanishing wired-shell magnetization.

For fixed $x$, FP19 consequently gives

\[
 0\le E_{\Lambda_R,H}\phi_x
 \le e^{C\tau_x}
       \left\langle\sigma_x\right\rangle_{
          \Lambda_R,\overline J,\partial_{\rm in}\Lambda_R\ {\rm fixed}\ +}
 \longrightarrow0.
 \tag{FP28}
\]

At a fixed interior vertex $H_x=0$ for all sufficiently large $R$,
which explains the displayed prefactor.
This proves that the exterior amplitudes have no residual influence
on a fixed interior magnetization. The two restrictions in FP21
have separate roles: $q<\alpha/2$ pays the growing one-site tilt,
and $q<\alpha-2$ pays the potential of its propagating edge errors.

### 4.3 Local laws, the DLR passage, and inclusion of the free state

For a finite set $B$ of observed sites, monotone couplings and FP24
bound the $1$-Wasserstein distance of its conditional marginal to
the free marginal by, for example,

\[
 W_{1,\ell^1(B)}
 \left((\mu_{\Lambda_R,h^\eta})_B,
       (\mu_{\Lambda_R,0})_B\right)
 \le3\sum_{x\in B}E_{\Lambda_R,H}\phi_x.
 \tag{FP29}
\]

To see the constant, couple each marginal to the common upper law.
For the free marginal the expected coordinate gap is the upper
mean; for the other marginal it is at most twice the upper mean,
by the lower comparison. All finite-volume first moments exist
because of the quartic tails. The triangle inequality gives FP29.
Thus FP28 implies local convergence to the canonical free state,
for each fixed admissible boundary configuration.

If $\nu$ is any Gibbs law supported on $\Omega_q$, apply its DLR
identity to a bounded Lipschitz local test. Its conditional
expectation tends pointwise on $\Omega_q$ to the free expectation,
by FP29. Bounded dominated convergence identifies $\nu$ with the
free law. No integrability of the random envelope constant $A$
is required.

Finally the uniform local moment bound IH8 implies that the free
state is supported on $\Omega_q$. Choose an integer $p>3/q$ and
sum

\[
 \sum_x\mu_\tau^{\rm f}
     \bigl(|\phi_x|>(1+|x|_\infty)^q\bigr)
 \le C_p\sum_x(1+|x|_\infty)^{-pq}<\infty.
 \tag{FP30}
\]

Borel–Cantelli leaves only finitely many exceptions; their values
can be absorbed into a finite random $A$. In particular the free
state lies almost surely in every positive polynomial-growth
class. This completes the existence and uniqueness assertion in
the precisely stated class.

## 5. One common normalization and full distribution-valued transfer

The field statements in this section require only FP1–FP2 and the
degree-two threshold, not the explicit power profile or Theorem
FP-S.

Fix $f_0\in C_c^\infty(\mathbb R^3)$, nonnegative and at least one
on $[-2,2]^3$. Set

\[
 v_a=V_I(f_0(a\,\cdot)),\qquad
 \Psi_{a,I}(f)=v_a^{-1/2}\sum_x\sigma_x f(ax),\qquad
 \Psi_{a,\tau}(f)=v_a^{-1/2}\sum_x\phi_x f(ax).
 \tag{FP31}
\]

The laws of the two spins are fixed as $a$ varies. The same scalar
$v_a$ normalizes every test function in both fields.

**Theorem FP-F.** As $a\downarrow0$ through all real meshes:

1. Both families in FP31 are tight in $\mathcal S'(\mathbb R^3)$.
2. Every fixed mixed Schwartz moment differs between the two
   families by $o(1)$.
3. There are couplings of their full fields such that, for every
   fixed $p<\infty$,
   \[
    \|\Psi_{a,\tau}-\Psi_{a,I}\|_{L^p(\mathscr H_{-6})}
           \longrightarrow0.
    \tag{FP32}
   \]
   A single choice of coupling at each mesh works for all fixed
   $p$.
4. Along every mesh subsequence on which either family converges
   in law, the other has the same limit and every mixed Schwartz
   moment converges. Each common limit has variance one at $f_0$.

The Hilbert spaces are specified below. This theorem does not
assert convergence without subsequence extraction.

### 5.1 Uniform Schwartz control despite microscopic inhomogeneity

Let $G_\tau(x,y)=E_{\mu_\tau^{\rm f}}\phi_x\phi_y$.
The degree-two physical sandwich and the spatial covariance
envelope imply, for $u\ge0$,

\[
 u^TG_\tau u\le A\,u^TCu
       \le A'\,V_I(u),
 \tag{FP33}
\]

where $A,A'$ are fixed finite constants. Only nonnegative
coefficient vectors enter the first comparison.
The second is the established quadratic-form bound for the
explicit resolvent $C$; no stronger covariance-matrix order is
asserted.

Use the continuous Schwartz seminorm

\[
 P(f)=\sum_{z\in\mathbb Z^3}
                  \sup_{u\in z+[0,1]^3}|f(u)|.
 \tag{FP34}
\]

For $a\le1$, the sampled sites of any physical unit cube fit in an
integer translate of a region where $f_0(a\,\cdot)\ge1$.
The reference Ising covariance is translation invariant and
nonnegative, so that cube's Ising variance is at most $v_a$.
Equation FP33 gives the same bound with a fixed multiplier for
the soft cube.

GHS bounds the $L^p$ norm of a positive cube source by
$C\sqrt p$ times its standard deviation. To handle signed
coefficients, take an even moment and replace coefficients by
absolute values in the monomial expansion; first GKS makes this
an upper bound. Then use Minkowski over the physical cubes.
Consequently, for every real Schwartz $f$ and every $p\ge2$,

\[
 \|\Psi_{a,I}(f)\|_p+
 \|\Psi_{a,\tau}(f)\|_p
       \le C\sqrt p\,P(f).
 \tag{FP35}
\]

The constants do not depend on the mesh or the cube's location.
This is where the inhomogeneous model's source-independent
covariance envelope replaces microscopic translation invariance.
Lower positive moment orders follow from the $p=2$ bound.

For any fixed finite family of test functions, choose a nonnegative
Schwartz envelope $F$ dominating their absolute values. The cube
argument gives
$V_I(F(a\,\cdot))/v_a\le C P(F)^2$.
Multiplying the moment differences in IH39 by the corresponding
bounded powers of this variance ratio proves assertion 2 of FP-F.
There is no separate variance normalization for each signed test.

### 5.2 Tightness and uniform Hilbert moments

Let $e_\ell$, $\ell\in\mathbb N^3$, be the normalized Hermite basis,
and define

\[
 \|T\|_{\mathscr H_{-s}}^2
     =\sum_\ell(1+|\ell|)^{-2s}|T(e_\ell)|^2.
 \tag{FP36}
\]

The elementary Hermite estimate used in HW17 is
$P(e_\ell)\le C(1+|\ell|)^3$:
Sobolev embedding for $(1+|u|^2)^2e_\ell$ uses at most six
coordinate/derivative operators, each with coefficients
$O((1+|\ell|)^{1/2})$.
There are $O((n+1)^2)$ indices at $|\ell|=n$.
Minkowski in $L^{p/2}$ and FP35 therefore give

\[
 \sup_{0<a\le a_0}
 \left(
 E\|\Psi_{a,I}\|_{\mathscr H_{-5}}^p+
 E\|\Psi_{a,\tau}\|_{\mathscr H_{-5}}^p
 \right)<\infty
 \quad\text{for every fixed }p<\infty.
 \tag{FP37}
\]

For $p\ge2$, the square root of the relevant sum of squared
$L^p$ norms is finite because its summands by Hermite level are
$O((n+1)^{-2})$; smaller $p$ follow from $p=2$.
The fields coincide with these Hermite expansions as tempered
distributions, by the continuous Schwartz bounds and the usual
Schwartz convergence of Hermite expansions.

The embedding $\mathscr H_{-5}\hookrightarrow\mathscr H_{-6}$ is
compact: its diagonal singular values tend to zero. Markov's
inequality and FP37 prove tightness in the separable Hilbert
space $\mathscr H_{-6}$, hence in $\mathcal S'$.
Gaussian moment bounds for every fixed real linear combination
of tests make all finite-dimensional limiting laws moment
determinate. Assertion 2 and tightness now identify every common
subsequential law, with uniform integrability of all mixed
moments. The variance conclusion follows from the definition of
$v_a$ and the degree-two comparison.

### 5.3 A full-field coupling

Let $\Pi_N$ retain Hermite coordinates $|\ell|\le N$.
Equation FP37 gives

\[
 E\|(I-\Pi_N)\Psi_{a,\cdot}\|_{\mathscr H_{-6}}^2
       \le C(N+1)^{-2}.
 \tag{FP38}
\]

For each fixed $N$, the two projected laws have matching moments
up to $o(1)$, uniform moments of all orders, and the same possible
subsequential limits. Their $2$-Wasserstein distance tends to
zero: otherwise take a subsequence on which both converge,
use moment determinacy to identify the limit, and use the
uniform higher moments to pass second moments in finite
dimension.
The triangle inequality and FP38 yield

\[
 W_{2,\mathscr H_{-6}}
   \bigl({\cal L}(\Psi_{a,\tau}),{\cal L}(\Psi_{a,I})\bigr)
       \longrightarrow0.
 \tag{FP39}
\]

Choose an optimal coupling, or one within $a$ of its optimal
cost, at each mesh. Optimal couplings exist here by tightness
of couplings with fixed marginals and lower semicontinuity of
the squared Hilbert distance. The chosen coupling gives FP32
for $p=2$. Its two marginals satisfy FP37, so its difference
has uniformly bounded $L^{2p}$ norm for every fixed $p$.
Interpolation proves FP32 for $p>2$; $p<2$ follows directly.
Thus no moment-dependent choice of coupling is needed.

## 6. Stationarity, reflection positivity, and clustering of every limit

The results of this section are properties of every original-Ising
variance-normalized subsequential field law. By FP-F they also
hold for every fixed-profile soft limit. They require no
microscopic translation invariance of the soft profile.

### 6.1 Emergent translation invariance

For $b\in\mathbb R^3$, choose $k_a\in\mathbb Z^3$ with
$|ak_a-b|_\infty\le a/2$. Translation invariance of $\mu_I$
identifies the law of a translated sampled source with one
whose physical translation is the residual $b-ak_a$.
For each fixed Schwartz test,

\[
 P\bigl(f(\,\cdot-b+ak_a)-f\bigr)\le C_f a.
 \tag{FP40}
\]

FP35 makes this difference tend to zero in every $L^p$.
Hence every subsequential field law is invariant under the
translation by $b$. The argument applies jointly to any finite
test family and every real mesh.

The original lattice fields are exactly invariant under the
cubic point group and global spin flip, so their limits have
these symmetries as well. This does not prove invariance under
all rotations.

### 6.2 Reflection positivity and moment regularity

The nearest-neighbor Ising measures are reflection positive
across a coordinate plane through lattice vertices. In a
symmetric finite box, condition on the plane spins; the two
halves are independent mirror copies. The reflection-positive
form is then an average of a squared conditional expectation.
Pass to the free limit and then to the field limit for bounded
continuous cylinder functions supported in the corresponding
positive half-space.

Uniform moments in FP35 allow polynomial cylinder functions
as well, by truncation. Thus the common limits satisfy the
scalar reflection-positive forms for coordinate reflections.
Translations move these planes to arbitrary locations; the
cubic group supplies the other coordinate directions.
Full Euclidean rotation invariance remains a separate issue.

If $\Psi$ is a common limit, Hölder and FP35 also give

\[
 \left|E\prod_{j=1}^n\Psi(f_j)\right|
       \le (C\sqrt n)^n\prod_{j=1}^nP(f_j).
 \tag{FP41}
\]

The moments are symmetric tempered multilinear forms, with
this explicit regularity bound. These statements do not by
themselves supply the complete OS axioms.

### 6.3 Relative decay of separated source covariance

Write $\chi_R=\sum_{|x|_\infty\le R}G(0,x)$ and
$\gamma(s)=G(0,s e_1)$. The published MMS and sliding-scale
infrared bounds [ADC, Proposition 5.1 and Theorem 5.6] imply

\[
 \chi_s\le K(s/R)^2\chi_R,\qquad
 \gamma(s)\le C\chi_s/s^3
       \le C\chi_R/(sR^2),
 \quad s\ge R\ge1.
 \tag{FP42}
\]

This is precisely the Ising specialization of QB14–QB16.
It is a relative bound: an absolute $C/s$ infrared estimate
alone would not give the following normalized conclusion.

Take fixed nonnegative compactly supported profiles $u,v$,
and set $v_b(t)=v(t-b)$. Put $R=1/a$. Their sampled masses
are $O(R^3)$. For $|b|_\infty$ sufficiently larger than the
fixed support radii, every cross-pair distance is at least
$c|b|_\infty R$. MMS and FP42 therefore give

\[
 \frac1{v_a}
 \sum_{x,y}u(ax)G(x,y)v(ay-b)
       \le\frac{C_{u,v}}{|b|_\infty}.
 \tag{FP43}
\]

Here the denominator uses the already established bound
$v_a\ge cR^3\chi_R$ from IH26. Thus the numerator is at most
$C R^6\chi_R/(|b|_\infty R^3)$, and its ratio to the
denominator is bounded by FP43. The constant depends on
the fixed profiles and their support sizes, and is uniform
in all sufficiently small real meshes.

### 6.4 Association converts covariance decay into mixing

We give the elementary inequality needed for nonlinear
observables. Let an associated random vector $X$ have finite
second moments. Suppose changing coordinate $i$ changes a
real function $F$ by at most $c_i$ times the coordinate
increment, and similarly $G$ with coefficients $d_i$.
Let $L_c=\sum_i c_iX_i$ and $L_d=\sum_i d_iX_i$.
Then $L_c\pm F$ and $L_d\pm G$ are increasing.
Association, first with equal and then opposite sign choices,
gives

\[
 \operatorname{Cov}(L_c,L_d)
       +\operatorname{Cov}(F,G)\ge0,\qquad
 \operatorname{Cov}(L_c,L_d)
       -\operatorname{Cov}(F,G)\ge0.
\]

Therefore

\[
 |\operatorname{Cov}(F,G)|
       \le\sum_{i,j}c_id_j\operatorname{Cov}(X_i,X_j).
 \tag{FP44}
\]

For Ising variables use coordinate half-oscillations, so that
the same monotonicity statement holds for a spin flip.
The first displayed inequality is obtained by adding the
association inequalities for $(L_c+F,L_d+G)$ and
$(L_c-F,L_d-G)$; the second uses opposite signs. No
monotonicity of $F$ or $G$ is required.

Let $F$ and $H$ be bounded Lipschitz real functions of finite
vectors of field observables with fixed compactly supported
Schwartz profiles. Their spin-coordinate half-oscillations
are bounded by the sums of the absolute source coefficients
times their respective Lipschitz constants. Apply FP44 to
critical Ising, then FP43 to positive compact envelopes.
Passing to any common field limit gives

\[
 \left|
 \operatorname{Cov}\left(
   F(\Psi(f_1),\ldots,\Psi(f_m)),
   H(\Psi(g_1(\cdot-b)),\ldots,\Psi(g_n(\cdot-b)))
                    \right)\right|
       \le\frac{C_{F,H,f,g}}{|b|_\infty}.
 \tag{FP45}
\]

The constant retains the fixed support and Lipschitz
dependence. Complex observables follow by separating real
and imaginary parts.

Approximate Schwartz profiles by compact smooth cutoffs.
FP35 bounds the resulting errors in every $L^p$, and
stationarity makes the error for a translated observable
independent of the translation. Thus the covariance tends
to zero for all bounded Lipschitz Schwartz cylinder
functions.
These cylinders are dense in $L^2$ of the field law,
because the law is supported on a separable negative
oscillator space and its Borel sigma field is generated
by a countable family of Schwartz coordinates.
Stationarity and Cauchy–Schwarz extend the conclusion to
all $L^2$ observables. Every common limit is therefore
mixing under spatial translations.

In particular, truncate polynomial cylinder observables
by bounded Lipschitz cutoffs, use FP41 to remove the
truncations in $L^2$, and obtain the smeared moment
clustering statement

\[
 \begin{aligned}
 &E\left[\prod_{i=1}^m\Psi(f_i)
           \prod_{j=1}^n\Psi(g_j(\cdot-b))\right]\\
 &\qquad-
 E\prod_{i=1}^m\Psi(f_i)\,
 E\prod_{j=1}^n\Psi(g_j)
 \longrightarrow0,\qquad |b|\to\infty.
 \end{aligned}
 \tag{FP46}
\]

Clustering here is a proved structural property of every
possible field limit. It is not uniqueness of the limit
as the mesh tends to zero.

## 7. A law-only premise at the original fixed-power normalization

Let $c>0$, $1/2<\Delta<1$, and define

\[
 \Phi_{a,I}=c\,a^{3-\Delta}\sum_x\sigma_x\delta_{ax},
 \qquad
 \Phi_{a,\tau}=c\,a^{3-\Delta}\sum_x\phi_x\delta_{ax}.
 \tag{FP47}
\]

Write

\[
 d_a=c\,a^{3-\Delta}\sqrt{v_a},\qquad
 \Phi_{a,\cdot}=d_a\Psi_{a,\cdot}.
 \tag{FP48}
\]

**Theorem FP-L.** If either family in FP47 is tight in
$\mathcal S'$ along a given real-mesh family, then $d_a$
is bounded along that family, both field families are
tight, and their full-field coupled difference tends
to zero in every fixed $L^p(\mathscr H_{-6})$.
If either family converges in law along that family,
the other has the identical law limit and all mixed
Schwartz moments of both families converge to that limit.

The hypothesis does not assume convergence or boundedness
of moments.

### 7.1 Why law tightness forces the variance scale to be bounded

At $f_0$ the original normalized variable $X_a$ has
$E X_a^2=1$ and $E X_a^4\le3$ by GHS. The matching
soft variable $Y_a$ satisfies, for all sufficiently
small meshes,

\[
 E Y_a^2\ge\tfrac12,\qquad E Y_a^4\le4.
 \tag{FP49}
\]

Paley–Zygmund applied to the square gives, for both
$Z_a=X_a$ and $Z_a=Y_a$,

\[
 \mathbb P(|Z_a|\ge\tfrac12)\ge\frac1{64}.
 \tag{FP50}
\]

For $Y_a$, use the event
$Y_a^2\ge(EY_a^2)/2$, whose probability is at least
$(EY_a^2)^2/(4EY_a^4)\ge1/64$.
For $X_a$ the direct bound is stronger.

If $d_a$ were unbounded along a subsequence, FP50
would contradict tightness of the scalar marginal
$d_aZ_a=\Phi_{a,\cdot}(f_0)$: for arbitrarily large
$d_a$, a fixed positive mass would lie beyond any
fixed compact interval. Thus the field-law tightness
premise implies $\sup_a d_a<\infty$ along the stated
mesh family.

### 7.2 Law and moment transfer

Multiply FP32 by the now bounded $d_a$. This proves
the coupled full-field difference assertion. Equation
FP37 supplies tightness of both scaled field families
and uniform moments of every order in $\mathscr H_{-5}$.

Whenever either family has a law limit, every mixed
Schwartz polynomial is uniformly integrable, by these
higher moments. Hence its expectations converge to
the moments of that law. The coupled difference and
Hölder identify the same moments and cylinder law
for the other family. Hilbert tightness then identifies
the full field law. This proves FP-L.

Every such fixed-power limit also has the structural
properties in Section 6, including mixing and
clustering. One way to see this directly is to note
that the bounded factor $d_a$ preserves FP40 and
only multiplies the covariance bound FP43 by a bounded
constant. The same association and truncation proof
therefore applies.

If a full fixed-power limit is nonzero, its second
moment at $f_0$ is strictly positive: along any
subsequence with $d_a\to0$, FP37 would force the
whole field to converge to zero.
Moreover, automatic second-moment convergence gives

\[
 c^2a^{2(3-\Delta)}v_a
       \longrightarrow E\Phi(f_0)^2.
 \tag{FP51}
\]

This is a consequence of an assumed nonzero law limit,
not a proof that a suitable $\Delta,c$ or limit exists.

### 7.3 The same improvement for the actual homogeneous critical bridge

**Corollary FP-H.** In the homogeneous setting of
[homogeneous-hardening-window.md](homogeneous-hardening-window.md),
assume $a^2g(a)\to\infty$ and use each model at its own
critical coupling, exactly as in HW12–HW20.
If either of the two fixed-power field families is
tight, the deterministic factor $d_a$ is bounded.
If either converges in law, the other has the same
law limit, and both converge with every mixed
Schwartz moment.

Indeed, HW-B supplies tightness and all normalized
moments, and HW-A gives the variance and fourth-moment
comparison needed for FP49. The proof FP50 followed
by the bounded-factor argument applies verbatim.
The full-field equality may use HW-B's matching
cylinder laws and Hilbert tightness rather than
FP32's fixed-profile coupling; its existing uniform
Hilbert moment bounds also give a vanishing
Wasserstein coupling by the finite-Hermite argument
of Section 5.3.

This sharpens HW-C's earlier law-with-all-moments
premise to a law-only premise. The model, critical
state prescription and sufficient hardening window
are unchanged. The common limits inherit the
stationarity, reflection positivity and clustering
proved above from the original Ising side.

At synchronization, the concurrent session-8
[quantitative-full-law-coupling.md, Section 8.3, at 339bf7da](https://github.com/TheorySwampland/ising-model-cache/blob/339bf7da1f8b61daac12acbd0fdc34834f2660bb/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quantitative-full-law-coupling.md)
was read and independently records the same Paley–Zygmund
law-only upgrade. That note also proves a quantitative
weighted-Hilbert coupling for the homogeneous bridge.
It is credited as concurrent author work; neither that
coupling nor its proof is an input to the fixed-profile
arguments above.

## 8. Exact scope relative to the target

For FP20 there is now one fixed, rigorously constructed
soft Gibbs law, unique in the explicitly stated
growth class, whose variance-normalized infrared
field has exactly the same possible full laws and
all moments as original critical Ising.
At any proposed fixed-power normalization,
constructing a nonzero field law on this fixed soft
side would therefore suffice for law and all-moment
existence on the original Ising side.

The profile is spatially inhomogeneous and grows
unboundedly stiff at infinity. The uniqueness theorem
is not a homogeneous critical uniqueness theorem,
and it does not cover arbitrary faster-growing
tempered boundary conditions. The full-field
comparison does not by itself select one
subsequential continuum law.

The results now pay translation invariance,
coordinate reflection positivity, tempered moment
regularity and clustering for every possible common
field limit. Full rotation invariance, a nonzero
pure-power scaling law with the prescribed exponent
range, non-Gaussianity, off-diagonal smoothness and
the complete Möbius identities remain unproved.
The complete original problem is neither established
nor refuted.

## Sources and dependency scope

- **[ADCS]** M. Aizenman, H. Duminil-Copin and
  V. Sidoravicius, *Random Currents and Continuity
  of Ising Model's Spontaneous Magnetization*,
  [author-hosted primary paper](https://www.unige.ch/~duminil/publi/Ising3d.pdf),
  [arXiv:1311.1937](https://arxiv.org/abs/1311.1937).
  Theorem 1.2 and Corollary 1.4 provide the original
  three-dimensional critical Ising zero plus
  magnetization and uniqueness. FP-U derives
  the new nontranslation-invariant perturbation
  statement rather than attributing it to that
  theorem.
- **[ADC]** M. Aizenman and H. Duminil-Copin,
  *Marginal triviality of the scaling limits of
  critical 4D Ising and $\phi^4_4$ models*,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Proposition 5.1 and Theorem 5.6. Their MMS and
  sliding-scale infrared bounds apply in $d>2$;
  only that scope is used in FP42. No
  four-dimensional Gaussian conclusion is
  imported into dimension three.
- B. Simon and R. B. Griffiths, *The $(\phi^4)_2$
  field theory as a classical Ising model*,
  [primary paper](https://math.caltech.edu/SimonPapers/47.pdf),
  [DOI](https://doi.org/10.1007/BF01645626),
  Theorems 1–2. The unequal-site GHS scope was
  identified in IH Section 2.4; it is retained
  here as an input. The growing boundary-tilt
  estimate FP12–FP17 is derived in this note.
- [inhomogeneous-hardening.md](inhomogeneous-hardening.md):
  canonical free state, local moments, spatial FK
  sandwich and finite-source infrared comparison.
- [spatial-response.md](spatial-response.md):
  positive covariance envelope and its weighted
  potential bounds. The boundary magnetization
  interpolation FP8–FP10 is new here.
- [quartic-boundary-capture.md](quartic-boundary-capture.md),
  QB14–QB16: the recorded relative infrared
  inequality used in the clustering application.
- [homogeneous-hardening-window.md](homogeneous-hardening-window.md),
  HW-B and HW-C: the existing homogeneous bridge
  and Hilbert-space implementation. FP-H records
  the new law-only implication without changing
  their model or hardening window.

All new arguments above are author derivations.
No novelty or independent-certification claim is made.
