# The retained even core: coefficientwise thermal domination and a centered thermal envelope

Date: 2026-10-28 (America/Los_Angeles). Fourth exploration batch, starting from
`main@64f94979ed2fff7b8623f0e20c02447b33f4c6db`.
The full session-9 `ENTRY.md` was reread. This is an author derivation,
without an independent review or a claim of literature priority.
Other units were read only.

**Fifth-batch continuation.** The [local-even Laplace bound](even-core-laplace-control.md)
upgrades the variance and one-even-insertion conclusions below to uniform
exponential moments and all fixed mixed moments of finitely many even
fields and magnetic fields. Its two budgets distinguish the bubble
variance from the local Green potential. Under target-power M0 with
$\Delta>1/2$, all finite moments of the $a^2$-normalized even fields vanish.
This supplies no signed thermal matching coefficient.

**Sixth-batch continuation.** The [retained-core contact calculation](retained-core-high-chaos.md)
extracts an explicit conditional degree-ten component from $D$. It gives
an extensive variance floor against every spatial thermal counterterm,
yet its raw magnetic response is $O(a^{56/3})$ at variance normalization
after adopting the reflected-current variance bound.
The first nonzero scaled-thermal contact is computed exactly and is of
order $a$. The normalized even-field subtraction vanishes, while the
signed long-distance component remains unidentified.

**Seventh-batch continuation.** [Growing contact replacement](growing-contact-replacement.md)
pays strong boundary replacement of any fixed $a^2$ even record for
$r=o(R^{1/2})$, with complete nonlinear experiments for $r\le CR^{1/3}$
inside the existing Laplace neighborhood. That growing-block argument uses
a $G$ envelope, without claiming a projected $G^2$ bound. Separately,
[nonlinear contact actions](nonlinear-contact-actions.md) shows why even
scalar centerings can acquire finite shifts under an actual contact tilt.
Neither result selects the signed thermal coefficient.

**Eleventh-batch continuation.** [Trace current avoidance](trace-current-avoidance.md)
uses this coefficientwise envelope to show that a specified
nearest-neighbor two-root current collision condition would make
every fixed centered local-even \(a^2\) field vanish, with all fixed
moments and joint sources. The original-current condition remains
unproved. Its axial version separately suffices for the actual
one-tensor linear mean-source comparison.

## 1. Outcome and exact scope

The remaining scalar core has an actual-model estimate. Every fixed
local spin-flip-even observable has a **coefficientwise nearest-neighbor
thermal envelope**: its covariance with any spin monomial is bounded
by a finite nonnegative combination of energy-bond covariances. The
same comparison therefore controls each mixed magnetic moment and
every complex-source derivative at the original Ising reference.

The construction extends the finite-path FK inverse in session 6's
[local even response note][local-even]. The extra step is to use the
increasing FK event representing an external spin monomial, rather
than discard its individual coefficients by first passing to a
positive magnetic field. This also permits the comparison to be
applied at both ends of a local-even covariance.

There are three concrete consequences for session 9.

1. With the original normalization and one-bump premise M0, the
   connected response of the full retained core is bounded by
   $C(1+|\kappa|)M^2a^3/b_a^2$ on each fixed complex magnetic source
   ball, with all fixed source derivatives controlled. At variance
   normalization this is $O((1+|\kappa|)R^2)$, on all large real $R$.
2. At the level of random observables, every fixed even local record
   satisfies a squared-correlation covariance bound. For a compact
   profile $h$,
   \[
   \operatorname{Var}\!\left[a^2\sum_xh(ax)(F_x-\mu F)\right]
   \le C_{F,h}\,a\,B_{C/a},\qquad
   B_L=\sum_{|x|_\infty\le L}G(x)^2.
   \tag{EC1}
   \]
   The actual infrared bound makes this uniformly bounded. Under M0
   at $b_a=c_\Phi a^{3-\Delta}$ with $\Delta>1/2$, it tends to zero
   on the same meshes, without a pointwise power assumption or
   bounds at intermediate meshes.
3. For the cubic core and a nonnegative $w\in C_c^4$, the thermal
   envelope can be centered at the **same anchored energy profile
   $E_w$**. It is $c_\kappa E_w$ plus an explicit $a^2$ energy
   curvature with uniformly bounded variance and a remainder whose
   centered $L^2$ norm is $O((1+|\kappa|)a^2)$. Thus, at variance
   normalization, every fixed magnetic response derivative is
   dominated by the same-profile thermal derivative plus $O(1)$.

These statements bound a first response at the original pair Ising
law. The companion [finite even perturbations](finite-even-perturbations.md)
constructs a finite-strength pair comparison for weak fixed finite-range
even interactions. Neither result identifies a thermal scaling operator,
chooses a compensating $\kappa$, or makes the unscaled core disappear.

## 2. Fixed objects and an exact density for the core

Throughout, $\mu$ is the critical, zero-field, nearest-neighbor,
unit-coupling infinite-volume free Ising state specified in the
problem. Write $G(x)=\mu(\sigma_0\sigma_x)$. In the finite-graph
arguments below, all used edges have strictly positive dimensionless
couplings $J_e$; the infinite-lattice specialization is $J_e=\beta_c$.

Use the exact records from
[retained scalar response][retained] and
[temperature compensation][temperature]:

\[
H_x=\sum_{y\sim x}\sigma_y,\quad
m_x=\tanh(\beta_cH_x),\quad q_x=1-m_x^2,
\]
\[
D_x=\sum_{\alpha=1}^2(L_\alpha m(x))^2
       +\frac16\sum_{y\sim x}q_y,
\quad
L_\alpha=\sum_{i=1}^3q_i^\alpha
                 \frac{\tau_{e_i}+\tau_{-e_i}}2,
\tag{EC2}
\]
where $q^1=(1,-1,0)/\sqrt2$ and
$q^2=(1,1,-2)/\sqrt6$. For $w_x=w(ax)$,

\[
E_w=\sum_{\{u,v\}:u\sim v}\frac{w_u+w_v}{2}\sigma_u\sigma_v,
\qquad
C_{E,w}=\frac14\sum_u\sum_{v\sim u}(w_u+w_v)m_u\sigma_v.
\tag{EC3}
\]

Reindexing the second weight gives an exact fixed-density version:

\[
T_x=\frac14\left[m_xH_x+\sigma_x\sum_{y\sim x}m_y\right],
\qquad
C_{E,w}=\sum_xw_xT_x.
\tag{EC4}
\]

No profile freezing or error has been used. Consequently the complete
retained core is

\[
\boxed{\mathcal C_{a,\kappa}=D_w+\kappa C_{E,w}
       =\sum_xw(ax)F_{\kappa,x},\qquad F_\kappa=D+\kappa T.}
\tag{EC5}
\]

Both $D$ and $T$ are bounded local even records, invariant under the
full cubic group about their center. Their spins lie in the fixed
graph-distance-two ball. For example, $D_x$ is the conditional mean
of $P_x$ given the parity class containing $x$, so $0\le D_x\le8/3$;
also $|T_x|\le3\tanh(6\beta_c)$. The following theorems do not require
these particular numerical bounds, only fixed locality and boundedness.

## 3. Coefficientwise thermal domination on a finite graph

### 3.1 The local inverse and the external cluster event

For a finite zero-field ferromagnetic Ising graph, let $\phi$ be its
free $q=2$ FK law. Set

\[
p_e=1-e^{-2J_e},\qquad
L_e(\omega)=\frac{2\omega_e}{p_e}-1,\qquad
c_e=\frac2{p_e}-1.
\tag{EC6}
\]

Conditional on spins, the ordinary edges are independent and
$\mathbb P(\omega_e=1\mid\sigma)=p_e\mathbf1_{\sigma_{e^-}=\sigma_{e^+}}$.
If an edge set $E_A$ has odd-degree boundary $A$, then

\[
L_A=\prod_{e\in E_A}L_e,
\qquad \mathbb E[L_A\mid\sigma]=\sigma_A.
\tag{EC7}
\]

This is precisely the finite-path inverse derived in [session 6][local-even].
For any finite even spin set $A$, $E_A$ can be chosen by joining
paired vertices using positive-coupling paths and keeping edges with
odd multiplicity. The empty spin set has the empty edge set.

For a second spin set $B$, define

\[
I_B(\omega)=\mathbf1\{\text{each FK cluster contains an even number
of vertices of }B\}.
\tag{EC8}
\]

Independent symmetric cluster colors give
$\mathbb E[\sigma_B\mid\omega]=I_B$. Moreover $I_B$ is increasing:
once every cluster has even $B$-parity, merging two clusters preserves
that property. When $|B|$ is odd the event is empty, consistently
with spin-flip symmetry. Therefore

\[
\operatorname{Cov}_\mu(\sigma_A,\sigma_B)
   =\operatorname{Cov}_\phi(L_A,I_B).
\tag{EC9}
\]

This equality uses both conditional expectations; it does not identify
$L_A$ with the usual conditional cluster-color expression for $\sigma_A$.

### 3.2 Association pays every external monomial

The coordinate oscillation of $L_A$ satisfies

\[
d_e(A):=\operatorname{osc}_eL_A
\le\frac2{p_e}\prod_{f\in E_A\setminus\{e\}}c_f,
\quad e\in E_A.
\tag{EC10}
\]

Both $\sum_ed_e(A)\omega_e+L_A$ and
$\sum_ed_e(A)\omega_e-L_A$ are increasing functions of the bonds.
FK association with the increasing $I_B$ implies

\[
|\operatorname{Cov}_\phi(L_A,I_B)|
\le\sum_{e\in E_A}d_e(A)
                         \operatorname{Cov}_\phi(\omega_e,I_B).
\tag{EC11}
\]

The edge/spin conditional law gives, exactly,

\[
\operatorname{Cov}_\phi(\omega_e,I_B)
  =\frac{p_e}{2}\operatorname{Cov}_\mu
               (\sigma_{e^-}\sigma_{e^+},\sigma_B).
\tag{EC12}
\]

Together with GKS, this proves

\[
\boxed{
0\le\operatorname{Cov}_\mu(\sigma_A,\sigma_B)
\le\sum_{e\in E_A}
 \left(\prod_{f\in E_A\setminus\{e\}}c_f\right)
 \operatorname{Cov}_\mu(\sigma_{e^-}\sigma_{e^+},\sigma_B).}
\tag{EC13}
\]

The right side retains the actual external monomial $\sigma_B$.
All repeated spin labels are reduced modulo two before defining
$A,B$. No separation of their supports is required. In particular,
external coincidences and overlaps with $E_A$ are included.

### 3.3 Arbitrary even local records

Let $F=\sum_{A\text{ even}}\widehat F_A\sigma_A$ be a fixed even
Walsh expansion, with one chosen $E_A$ for each nonempty $A$. Define
the nonnegative finite edge budget

\[
v_e(F)=\sum_{A:e\in E_A}|\widehat F_A|
                       \prod_{f\in E_A\setminus\{e\}}c_f,
\qquad
N(F)=\sum_ev_e(F).
\tag{EC14}
\]

Then, for every spin monomial,

\[
\boxed{|\operatorname{Cov}_\mu(F,\sigma_B)|
\le\sum_ev_e(F)\operatorname{Cov}_\mu(\sigma_e,\sigma_B),
\qquad \sigma_e=\sigma_{e^-}\sigma_{e^+}.}
\tag{EC15}
\]

For homogeneous nearest-neighbor couplings,
$c_e=\coth\beta_c$ and
$N(F)=\sum_{A\ne\varnothing}|\widehat F_A|\,|E_A|
(\coth\beta_c)^{|E_A|-1}$ is an admissible explicit constant.
Constants in $F$ contribute nothing. The budget is a chosen upper
bound, not a canonical coefficient or an identification of $F$ with
an energy operator.

For $U=\sum_xu_xF_x$, define

\[
v_e(U)=\sum_x|u_x|v_{e-x}(F),\qquad
\mathcal T_U=\sum_ev_e(U)\sigma_e.
\tag{EC16}
\]

Its total budget is at most $N(F)\sum_x|u_x|$. Equation (EC15) holds
with $F$ replaced by $U$ and its right side equal to
$\operatorname{Cov}(\mathcal T_U,\sigma_B)$.

All these finite-volume comparisons pass to increasing free boxes
with the fixed paths contained in the box. Fixed-mesh summable
weights pass by absolute convergence. This gives the statements in
the specified infinite critical free state; no FK infinite-cluster
assumption is needed for this passage.

## 4. Exact magnetic derivative envelope and its M0 scale

Let

\[
X_z=\sum_{j=1}^n z_j\Phi_a(f_j),\qquad
\Phi_a(f)=b_a\sum_xf(ax)\sigma_x,
\quad W_z(x)=|b_a|\sum_j|z_j||f_j(ax)|.
\tag{EC17}
\]

For multi-indices $\alpha$, write
$X_+^\alpha=\prod_j(|b_a|\sum_x|f_j(ax)|\sigma_x)^{\alpha_j}$.
Expanding all spin polynomials and exponentials, using GKS for every
coefficient, proves the exact comparison

\[
\boxed{
\left|\operatorname{Cov}\left(U,
  \prod_j\Phi_a(f_j)^{\alpha_j}e^{X_z}\right)\right|
\le\operatorname{Cov}\left(\mathcal T_U,
                  X_+^\alpha e^{\sum_xW_z(x)\sigma_x}\right).}
\tag{EC18}
\]

The right side is nonnegative term by term. For $z=0$ this is a
coefficientwise comparison of all fixed mixed moments. For general
$z$ it pays each source derivative at the same source ball. It is
not a monotonicity comparison of a signed-field or complex-field law.

For a useful quantitative bound, first set $\alpha=0$. Put
$Z(W)=\mu(e^{\sum W_x\sigma_x})$ and let $m_u(W)$ denote the
magnetization under the nonnegative magnetic tilt. The pair increment
derived by GHS in [session 6][local-even] is

\[
0\le\mu_W(\sigma_u\sigma_v)-G(v-u)
      \le m_u(W)m_v(W).
\tag{EC19}
\]

GHS also makes $t\mapsto m_u(tW)$ concave on $t\ge0$. Since
$m_u(0)=0$, its tangent at zero gives

\[
0\le m_u(W)\le\sum_yG(y-u)W_y.
\tag{EC20}
\]

Both facts first hold in finite free boxes and pass to summable
sources by the same limiting procedure. Thus (EC18) gives the
explicit spatial two-leg bound

\[
\boxed{
|\operatorname{Cov}(U,e^{X_z})|
\le Z(W_z)\sum_{e=\{u,v\}}v_e(U)
  \left(\sum_yG(y-u)W_z(y)\right)
  \left(\sum_tG(t-v)W_z(t)\right).}
\tag{EC21}
\]

Assume the same original one-bump premise

\[
\mu[\Phi_a(\rho)^2]\le M,
\tag{M0}
\]

on the mesh set in question, for one fixed nonzero nonnegative
$\rho\in C_c^\infty$. The translated-cube extension in
[retained scalar response][retained] gives, for every fixed $C$,

\[
\sup_v\sum_{|y-v|_\infty\le C/a}G(y)
   \le C_{\rho,C}M\frac{a^3}{b_a^2}.
\tag{EC22}
\]

The normalization is unchanged when the source or support changes.
For fixed Schwartz $f_j$, cube summation and the usual Ising Gaussian
envelope consequently give, uniformly for $\|z\|_1\le T$,

\[
\sup_u\sum_yG(y-u)W_z(y)
\le CMT\frac{a^3}{|b_a|},\qquad
Z(W_z)\le e^{CMT^2}.
\tag{EC23}
\]

These use only summable positive envelopes of the tests; absolute
values of the tests need not be differentiable. If
$\sum_x|u_x|\le C_ua^{-3}$, (EC21) yields

\[
\boxed{
\sup_{\|z\|_1\le T}|\operatorname{Cov}(U,e^{X_z})|
\le C N(F)C_u M^2T^2e^{CMT^2}\frac{a^3}{b_a^2}.}
\tag{EC24}
\]

It also has the correct quadratic vanishing at the zero magnetic
source. Each fixed-mesh numerator is entire. Cauchy's formula gives,
for every $r>0$,

\[
\sup_{\|z\|_1\le T}
\left|\partial_z^\alpha\operatorname{Cov}(U,e^{X_z})\right|
\le\alpha!r^{-|\alpha|}
 C N(F)C_uM^2(T+nr)^2e^{CM(T+nr)^2}\frac{a^3}{b_a^2}.
\tag{EC25}
\]

At $z=0$ this proves all fixed polynomial-response estimates, with
overlapping and repeated tests included. For real $z$ the real
generating-functional logarithmic tangent is bounded by the same
numerator bound because $\mu(e^{X_z})\ge1$.

Apply this with $F_\kappa=D+\kappa T$ and the budget
$v(F_\kappa)=v(D)+|\kappa|v(T)$. All constants grow at most as
$1+|\kappa|$. At the target normalization the scale in (EC24) is
$a^{2\Delta-3}$, assuming M0. At the fixed-bump variance normalization

\[
a=R^{-1},\quad V_R=\mu\!\left[\left(\sum_x\rho(x/R)\sigma_x\right)^2\right],
\quad b_R=V_R^{-1/2},
\tag{EC26}
\]

M0 equals one. The actual infrared bound gives $V_R\le C_\rho R^5$,
so (EC24)--(EC25) are $O((1+|\kappa|)R^2)$ on every fixed source
ball and for every fixed derivative. No pressure normalization has
been substituted.

## 5. Two even insertions and the bubble bound

Apply (EC13) first to a Walsh monomial of $F$ and then, by symmetry
of covariance, to one of another even local record $H$. This gives

\[
\boxed{
|\operatorname{Cov}(F_0,H_x)|
\le\sum_{e,f}v_e(F)v_f(H)
             \operatorname{Cov}(\sigma_e,\sigma_{x+f}).}
\tag{EC27}
\]

For bonds $e=\{u,v\}$ and $f=\{s,t\}$, the repeated-label Lebowitz
inequality gives

\[
0\le\operatorname{Cov}(\sigma_u\sigma_v,\sigma_s\sigma_t)
\le G(s-u)G(t-v)+G(t-u)G(s-v).
\tag{EC28}
\]

This follows by removing $G(v-u)G(t-s)$ from the four-spin Wick
upper bound. The repeated-label version is the same input used in
[scalar fusion response][fusion]. Applying $ab\le(a^2+b^2)/2$
to (EC28) proves, for a fixed finite offset set $\mathcal D$,

\[
\boxed{|\operatorname{Cov}(F_0,H_x)|
\le C_{F,H}\sum_{d\in\mathcal D}G(x+d)^2.}
\tag{EC29}
\]

There is no need to exclude collisions: $G(0)=1$ retains them.
Consequently, if $|u_{a,x}|\le\varepsilon_a$ and the support lies in
one fixed physical compact set,

\[
\operatorname{Var}\!\left[\sum_xu_{a,x}(F_x-\mu F)\right]
\le C_{F,K}\varepsilon_a^2a^{-3}B_{C_K/a}.
\tag{EC30}
\]

Indeed one sums the displacement kernel in (EC29) for each of the
$O(a^{-3})$ first sites; the fixed offsets are absorbed into the
radius. This proves (EC1).

### 5.1 Actual infrared control and same-mesh improvement

The actual critical bound $G(x)\le C/(1+|x|_\infty)$ implies
$B_L\le C(1+L)$. Hence the fields in (EC1) have bounded second
moments without a guessed critical exponent. Vanishing follows from
the explicit sufficient condition $B_L=o(L)$; that condition is not
claimed unconditionally.

A useful same-mesh consequence is stronger than this bare estimate.
Let $\chi_L=\sum_{|x|_\infty\le L}G(x)$. For $\ell\ge1$, split the
bubble sum at $\ell$. The infrared bound gives

\[
B_L\le C(1+\ell)+\frac C\ell\chi_L,
\qquad B_L\le C\sqrt{\chi_L},
\tag{EC31}
\]

where the second estimate uses $\ell=\sqrt{\chi_L}\ge1$; it is valid
also when this exceeds $L$. Combining (EC22), (EC30), and (EC31)
gives

\[
\boxed{
\operatorname{Var}\!\left[a^2\sum_xh(ax)(F_x-\mu F)\right]
\le C_{F,h,\rho}\sqrt M\frac{a^{5/2}}{|b_a|}.}
\tag{EC32}
\]

At $b_a=c_\Phi a^{3-\Delta}$ this becomes
$C\sqrt M\,c_\Phi^{-1}a^{\Delta-1/2}$, tending to zero whenever
$\Delta>1/2$. Only M0 at the displayed mesh is used: there is no
appeal to a bound at the optimizing intermediate radius $\ell$.
Thus it applies on an arbitrary original mesh set. The target's
strict inequality $\Delta>1/2$ pays this even-field suppression
without being converted into a pointwise two-point asymptotic.

### 5.2 What mixed limits this bound pays

For completeness, the infrared version of (EC29) also gives a fixed
Schwartz seminorm bound for
$\mathcal E_a(F,h)=a^2\sum_xh(ax)(F_x-\mu F)$.
For $s>3$, the inner sum of
$(1+|y-x+d|)^{-2}|h(ay)|$ is at most
$Ca^{-1}\sup_z(1+|z|)^s|h(z)|$: split at distance $a^{-1}$,
and use the supremum inside and $a^2\sum_y|h(ay)|$ outside.
The remaining $x$ sum is $O(a^{-3})$. Therefore

\[
\mathbb E|\mathcal E_a(F,h)|^2\le C_F p_s(h)^2.
\tag{EC33}
\]

The usual negative-Hermite-norm argument used in
[analytic scalar response][analytic] gives joint tightness in
$\mathcal S'$ for finitely many such even fields, jointly with
$\Phi_a$ under M0. This uses only a continuous second-moment
seminorm and the compact embeddings of the associated weighted
Hilbert spaces.

Along a joint subsequence, every mixed moment containing **one**
such even insertion and any fixed polynomial of the magnetic fields
passes to the limit. To see uniform integrability, combine its
uniform $L^2$ bound with the magnetic fields' uniform moments of
every fixed order: Holder gives a uniform $L^{1+\epsilon}$ bound
for any fixed $0<\epsilon<1$. The same argument with the inherited
magnetic Gaussian envelope treats entire magnetic sources on fixed
complex balls, and Cauchy treats their derivatives. This statement
does not claim all higher joint moments of the even fields themselves.

## 6. Centering the envelope at the actual thermal profile

This section assumes $w\ge0$ and $w\in C_c^4$. For signed $w$, the
exact theorem (EC18) uses $|w_x|$; all earlier estimates remain
valid, but the following smooth same-profile assertion is not made
with an arbitrary nonsmooth $|w|$.

### 6.1 Cubic symmetrization of the edge budget

For a cubic scalar $F$ in the infinite cubic state, every cubic
rotation/reflection of a valid budget in (EC15) is another valid
budget for the same $F$. Average the budget over this finite group.
It remains nonnegative and has the same total mass. For the core
use the separately symmetrized budgets of $D$ and $T$ and set
$v_\kappa=v(D)+|\kappa|v(T)$.

Write $v_i(r)$ for the resulting weight of the edge
$\{r,r+e_i\}$ relative to the record at zero. Its support is finite.
Let $c_r=r+e_i/2$ be its edge midpoint. Cubic symmetry gives

\[
v_i(r)=v_i(-r-e_i),\qquad
\sum_rv_i(r)=c,\qquad
\sum_rv_i(r)c_r=0,
\tag{EC34}
\]

where $3c=N(F)$ for this chosen budget. The second-moment matrix
has no off-diagonal entries and has the form

\[
\sum_rv_i(r)c_{r,j}c_{r,k}
=\begin{cases}
m_\parallel,&j=k=i,\\
m_\perp,&j=k\ne i,\\
0,&j\ne k.
\end{cases}
\tag{EC35}
\]

The two constants are independent of $i$. Since $c_{r,i}$ is a
half-integer, $m_\parallel\ge c/4$, while $m_\perp\ge0$.
All these constants grow at most as $1+|\kappa|$ for $F_\kappa$.

For $U=\sum_xw(ax)F_x$, its exact positive thermal envelope is

\[
\mathcal T_{a,w}
=\sum_{i=1}^3\sum_u V_i(u)\sigma_u\sigma_{u+e_i},
\quad
V_i(u)=\sum_rv_i(r)w\!\left(a(u-r)\right).
\tag{EC36}
\]

Thus (EC18) holds with $\mathcal T_U=\mathcal T_{a,w}$.

### 6.2 Exact anchoring, curvature, and remainder

Put $z_e=a(u+e_i/2)$ for $e=\{u,u+e_i\}$. Pair $c_r$ with
$-c_r$ in (EC36). Taylor's fourth-order remainder gives

\[
V_i(u)=cw(z_e)
 +\frac{a^2}{2}\left[m_\parallel\partial_i^2w(z_e)
       +m_\perp\sum_{j\ne i}\partial_j^2w(z_e)\right]
 +r_i(u),\qquad |r_i(u)|\le C_Fa^4\|w\|_{C^4}.
\tag{EC37}
\]

The remainder is supported in a fixed compact enlargement. The
anchored energy in (EC3), rather than a newly defined midpoint
energy, has coefficient

\[
\frac{w(au)+w(a(u+e_i))}{2}
=w(z_e)+\frac{a^2}{8}\partial_i^2w(z_e)+O(a^4).
\tag{EC38}
\]

Consequently there is an exact equality of observables

\[
\boxed{\mathcal T_{a,w}=cE_w+K_{a,w}+R_{a,w},}
\tag{EC39}
\]
\[
K_{a,w}=a^2\sum_{i,u}
 \left[A\partial_i^2w+B\sum_{j\ne i}\partial_j^2w\right](z_e)
 \sigma_u\sigma_{u+e_i},
\quad
A=\frac{m_\parallel}{2}-\frac c8\ge0,
\quad B=\frac{m_\perp}{2}\ge0.
\tag{EC40}
\]

Each coefficient of $R_{a,w}$ is bounded by $C_Fa^4$ on
$O(a^{-3})$ edges. Equation (EC30), or directly (EC28), therefore
gives

\[
\boxed{
\operatorname{Var}K_{a,w}\le C_{F,w}aB_{C/a},\qquad
\operatorname{Var}R_{a,w}\le C_{F,w}a^5B_{C/a}\le C_{F,w}a^4.}
\tag{EC41}
\]

The last step is the actual infrared bound. These are bounds on
centered observables; no claim about their uncentered means is
needed. Under M0, Cauchy--Schwarz and the magnetic Gaussian envelope
pay every fixed polynomial or analytic magnetic response of $K$
by $O(1)$ and that of $R$ by $O(a^2)$. The direct two-leg estimate
(EC21) gives the additional response bound
$O(M^2a^7/b_a^2)$ for $R$ on fixed source balls.

Combining (EC18) and (EC39), for every fixed $\alpha$ and source
ball, gives in particular

\[
\boxed{
\left|\operatorname{Cov}\left(\mathcal C_{a,\kappa},
 \prod_j\Phi_a(f_j)^{\alpha_j}e^{X_z}\right)\right|
\le c_\kappa\operatorname{Cov}\left(E_w,
     X_+^\alpha e^{\sum_xW_z(x)\sigma_x}\right)
 +C_{\alpha,T,w,f,M}(1+|\kappa|).}
\tag{EC42}
\]

The explicit curvature (EC40), not merely its bound, can be retained
on the right. Its source derivatives are paid with the same original
normalization. At fixed-bump variance normalization, (EC42) is
unconditional and uniform over all sufficiently large real $R$;
its omitted remainder is $O((1+|\kappa|)R^{-2})$. Under the target
power and M0 with $\Delta>1/2$, (EC32) makes the centered curvature
itself vanish in $L^2$, hence its fixed magnetic derivatives vanish
as well. No pointwise power law is used for this implication.

If only $w\in C_c^2$ is assumed, stopping before the curvature
identification still gives an $O(a^2)$ edge coefficient error and
a uniformly bounded centered error under the actual infrared bound.
The sharper displayed curvature/remainder separation uses $C^4$.

## 7. What has and has not been reduced

The exact core (EC5) is now controlled by a finite nonnegative
nearest-neighbor thermal budget, coefficient by coefficient in
magnetic sources. For its actual cubic form, centering that budget
produces the same temperature probe already used in the scalar
response identity, with an explicit bounded curvature correction.
This is an upper comparison, not an equality of leading critical
responses. Its constant $c_\kappa$ is an FK reconstruction budget
and has no asserted relation to the thermal matching coefficient.

In particular, neither (EC24) nor (EC42) implies that one value of
$\kappa$ cancels the response for all cylinders, that the response
has a nonzero limit after any chosen normalization, or that it is
rank one as a functional of magnetic sources. An observable can
have a small signed response while its positive envelope remains
large. Subtracting a vacuum constant changes none of these
covariances and yields no further gain. Centered *spatial*
differences do give the stated powers of $a$, because their
cancellation is carried by the smooth profile and retained
explicitly in (EC37)--(EC41).

The analytic and matched scalar identities in this unit can use
(EC24) for an unconditional upper bound and (EC42) for the remaining
thermal comparison. The even curvature is only bounded at actual
variance normalization unless an additional deficit such as
$B_L=o(L)$ is paid. Establishing a common thermal subtraction,
or obtaining a signed asymptotic for the retained even functional,
remains genuine critical input.

## Sources and derivation record

* [Session 6 local-even-response.md][local-even], read in full at the
  starting snapshot: finite-path Edwards--Sokal inverse, explicit
  path constants, FK/GKS/GHS conventions, and the positive-field
  local-even response. The coefficientwise external-cluster event,
  two-ended comparison, and same-profile budget centering above
  extend that construction; they are not attributed to a new
  published inequality.
* [Retained scalar response][retained] and
  [temperature compensation][temperature], read for their exact
  core, weight anchors, and same-normalization M0 premise. The
  fixed-density identity (EC4) is a reindexing of that source.
* [Scalar fusion response][fusion], read in full: repeated-label
  four-point/Lebowitz convention and the distinction between
  pair covariance, connected fusion, and internal hard-spin
  contacts. All repeated labels are retained in (EC28).
* [Analytic scalar response][analytic]: inherited magnetic
  exponential envelopes and the negative-Hermite tightness
  mechanism; no fixed-odd matching proof is repeated here.
* Duminil-Copin--Panis,
  [arXiv:2404.05700v2, equations (1.1)--(1.3), (1.6)](https://arxiv.org/html/2404.05700v2#S1.E6),
  opened directly: the original free-state convention and
  $G(x)\le C/(1+|x|)$ in dimension three. No critical exponent
  existence is imported from this source.

The derivations above do not rely on a numerical experiment or an
independent review.

[local-even]: https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/local-even-response.md
[retained]: https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/retained-scalar-response.md
[temperature]: https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/scalar-response-counterterms.md
[fusion]: https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/scalar-fusion-response.md
[analytic]: https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/analytic-scalar-response.md
