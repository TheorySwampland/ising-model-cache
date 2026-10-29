# A magnetic thermal modulus and a homogeneous critical hardening bridge

Date: 2026-10-28, America/Los_Angeles. Continuation from main
`82d9df67e7ada7d8c56190158f78e12aea6f51d0`. The complete unit entry
was reread. Other units were used read-only. These are author
derivations, without an independent review or a literature-priority claim.

## 1. Results and the new interface

Write beta_I for the critical nearest-neighbor Ising inverse temperature,
and use the exact infinite-volume free states throughout. Let

\[
 P(h)=p_{\beta_I}(h)-p_{\beta_I}(0),\qquad
 M(h)=P'(h),\qquad q(h)=P(h)/h,\qquad
 Q(t)=q(P^{-1}(t))=t/P^{-1}(t).
 \tag{MT1}
\]

Critical continuity gives M(0+)=0. Convexity and GHS give
q(h)<=M(h)<=2q(h). Both P and q are continuous and strictly increasing
on positive arguments, and q(h) decreases to zero at zero.

The first result is a spatially uniform, two-sided thermal modulus:
for all sufficiently small delta>0 and every pair x,y in Z^3,

\[
 \boxed{
 0\le G_{\beta_I+\delta}(x,y)-G_{\beta_I-\delta}(x,y)
       \le100\,Q(\delta)^2.}
 \tag{MT2}
\]

Here G_beta is the **untruncated zero-field correlation in the free
state**. The upper comparison state is allowed to be ordered.
The estimate does not assume a zero-field susceptibility bound, decay
of the ordered contribution, or approximation by a free box at the
observation scale.

The second ingredient is an explicit coloring coupling for ordered FK
partitions. It converts the difference of two positive-envelope
variances into a squared Hilbert-space field distance. It does not
sum over all spin subsets or pay a finite-record Fourier factor.

Apply these two ingredients to session 7's exact FK hardening
sandwich and O(1/g) critical shift. Let mu_g be the actual homogeneous
infinite-volume free quartic state at its own beta_c(g), with potential
g(phi^2-1)^2. For a fixed constant C_0 from that sandwich, put

\[
 b(a)=P^{-1}(a^3),\qquad
 \mathcal R(a,g)=\frac{Q(C_0/g)}{Q(a^3)}.
 \tag{MT3}
\]

There is a coupling of the two complete critical fields, at every
fixed a,g, for which

\[
 \boxed{
 \left\|b(a)\sum_x(\phi_x-\sigma_x)\delta_{ax}
             \right\|_{L^2(\mathcal E)}
       \le C\mathcal R(a,g),}
 \quad
 \mathcal E=\{T:(1+|z|^2)^{-3}T\in H^{-2}(\mathbb R^3)\}.
 \tag{MT4}
\]

Consequently R(a,g(a))->0 gives comparison of the actual homogeneous
critical fields in law and of every fixed mixed Schwartz moment.
Section 6 makes the quantifiers and moment bounds precise. This
replaces the previous unknown growing-region total-variation modulus
by one function of the original scalar critical pressure.

In particular, if the **actual** P is regularly varying at zero with
index p>1, then the sufficient window becomes

\[
 \boxed{g(a)a^3\longrightarrow\infty.}
 \tag{MT5}
\]

Regular variation is a hypothesis here. It is weaker than a fixed
pressure amplitude and is not proved by this note. Without that
hypothesis, MT3 remains a valid pressure-dependent criterion and
Section 7 gives one common pressure-quantile band for every trial
pure-power normalization in the original question.

**Publication synchronization.** Concurrent session-7 work, read at
`25ae21286e9a5065ea943f6226ae63ccbe300daf` after this derivation,
proves a stronger hardening window using a separate uniform
quartic boundary-capture theorem: a^2 g(a)->infinity suffices at
variance normalization, with the fixed-power transfer premises
specified there. It also gives an explicit faster band without a
target-variance premise. MT5 is therefore a separate pressure-only
route, not the strongest currently recorded hardening window.
Section 8 records the exact distinction and concurrent coloring
result. None of those new boundary results is an input to MT2.

## 2. A bounded-observable covariance inequality from FKG

For a function F of finitely many Ising spins, let osc_x F be its
maximum change when only sigma_x is flipped. Define

\[
 A_F(\sigma)=\frac12\sum_x\operatorname{osc}_x(F)\,\sigma_x.
 \tag{MT6}
\]

Both A_F+F and A_F-F are increasing coordinatewise. For any other
local G, apply FKG association to the four choices
(A_F+/-F,A_G+/-G). Adding the two equal-sign inequalities and then
the two opposite-sign inequalities proves

\[
 \boxed{
 |\operatorname{Cov}(F,G)|
 \le\frac14\sum_{x,y}\operatorname{osc}_x(F)
          \operatorname{osc}_y(G)
          \operatorname{Cov}(\sigma_x,\sigma_y).}
 \tag{MT7}
\]

No disjointness of the supports is needed. We use the finite-volume
inequality at a positive homogeneous magnetic field; all sums below
are then finite before limits are taken.

Let U=sum_{nearest-neighbor edges}sigma_u sigma_v, with unordered
edges counted once. In dimension three, osc_z U<=12. For
F=sigma_x sigma_y with x!=y, MT7 therefore gives

\[
 0\le\partial_\beta\langle\sigma_x\sigma_y\rangle_{\beta,h}
 \le6\sum_z\big[C_{\beta,h}(x,z)+C_{\beta,h}(y,z)\big],
 \tag{MT8}
\]

where C denotes the truncated covariance. Positivity on the left
is GKS. For a finite free graph with all site fields equal to h,
GHS makes m_x(h) concave, and m_x(0)=0. Hence

\[
 \sum_z C_{\beta,h}(x,z)=m_x'(h)
                  \le m_x(h)/h\le M_\beta(h)/h.
 \tag{MT9}
\]

The final inequality is ferromagnetic monotonicity into the
infinite-volume positive-field state. Thus

\[
 0\le\partial_\beta\langle\sigma_x\sigma_y\rangle_{\beta,h}
                  \le12 M_\beta(h)/h.
 \tag{MT10}
\]

The x=y case has zero derivative and satisfies the same bound.
Integrating MT10 in finite volume and then taking free-box limits
avoids an assumption about differentiating an infinite zero-field
correlation. At h>0, the usual unique positive-field state identifies
the limits.

## 3. Magnetic regularization pays the homogeneous thermal sum

### 3.1 Controlling the regulator's magnetization

Work first on a finite translation-invariant torus. Let M_beta,N(h)
and chi_beta,N(h) be its one-site magnetization and susceptibility.
For each edge uv, the GHS third-cumulant sign gives

\[
 \operatorname{Cov}(\sigma_x,\sigma_u\sigma_v)
 \le m_u C(x,v)+m_v C(x,u).
\]

Summing the edges and using translation invariance yields

\[
 \partial_\beta M_{\beta,N}(h)
       \le6M_{\beta,N}(h)\chi_{\beta,N}(h)
       \le6M_{\beta,N}(h)^2/h.
 \tag{MT11}
\]

The second inequality is again concavity in h. Integrate the
inequality for 1/M at fixed h and pass to the positive-field
thermodynamic limit. If

\[
 \tau=6\delta M(h)/h<1,
\]

then

\[
 M_{\beta_I+\delta}(h)\le\frac{M(h)}{1-\tau}.
 \tag{MT12}
\]

The derivation only uses positive-field quantities. In particular it
does not replace the upper zero-field free state by a critical state.

### 3.2 Removing the regulator at the lower comparison temperature

For a finite free Ising graph at any beta, differentiation in the
common source and GHS give

\[
 0\le\langle\sigma_x\sigma_y\rangle_{\beta,h}
       -\langle\sigma_x\sigma_y\rangle_{\beta,0}
       \le m_x(h)m_y(h).
 \tag{MT13}
\]

Indeed, the derivative of the pair expectation is its third
cumulant plus the derivative of m_x m_y; the cumulant is
nonpositive. At zero field the two finite-volume means vanish.
Taking free-box limits proves MT13 with the same prescribed free
zero-field law, also above beta_I. This is the pair case already
used in local-even-response.md, LE9; its constant is independent of
the separation of x and y.

Let beta_+=beta_I+delta and beta_-=beta_I-delta. By monotonicity in
the field,

\[
\begin{aligned}
 G_{\beta_+}(x,y)-G_{\beta_-}(x,y)
 &\le G_{\beta_+,h}(x,y)-G_{\beta_-,h}(x,y)\\
 &\qquad+G_{\beta_-,h}(x,y)-G_{\beta_-,0}(x,y)\\
 &\le\frac{24\delta M(h)}{h(1-\tau)}+M(h)^2.
\end{aligned}
 \tag{MT14}
\]

The first term uses MT10 across an interval of length 2delta and
MT12; the second uses MT13 and M_beta_-(h)<=M(h).

This is the useful regulator estimate before optimization. The
cruder choice M_beta<=1 would yield M(h)^2+24delta/h and discard
an essential small factor.

Now take h=P^{-1}(delta). Then delta=P(h) and

\[
 \tau\le12q(h)^2.
\]

For all sufficiently small delta, q(h)^2<=1/24 and tau<=1/2.
Using M(h)<=2q(h) in MT14 gives

\[
 G_{\beta_+}(x,y)-G_{\beta_-}(x,y)
 \le4q(h)^2+96\delta q(h)/h=100q(h)^2,
 \tag{MT15}
\]

which proves MT2. More generally the same estimate holds whenever
delta<=P(h) and q(h)^2<=1/24.

This proof explains why the divergent absolute zero-field bubble
sum is not an obstruction to this particular continuity estimate.
The positive field is retained while the homogeneous perturbation
is integrated. Its removal is paid at a lower temperature by MT13.
The resulting estimate is a continuity modulus; it is not a finite
zero-field thermal derivative or a cancellation theorem for a
compensated critical score.

## 4. A partition-color coupling controlled by variance loss

This section is a finite-graph statement. Let two zero-field FK
partition laws admit a coupling in which every lower cluster is
contained in an upper cluster. Conditional on their partitions,
the signs of different clusters are independent fair signs.
Let a_x>=0 be summable envelope weights, and let v_x lie in a real
Hilbert space H with ||v_x||_H<=C_H a_x.

Fix one upper cluster and enumerate its lower children by i. Put

\[
 m_i=\sum_{x\in C_i}a_x,\quad
 v_i=\sum_{x\in C_i}v_x,\quad
 A=\sum_i m_i.
 \tag{MT16}
\]

First give the lower clusters independent fair signs epsilon_i.
If A>0, independently choose J with probability m_j/A and give
the upper cluster sign epsilon_J. If A=0, use an independent fair
upper sign. Perform this construction independently in each
upper cluster. The upper signs are still independent and fair,
so both colored configurations have the correct marginal laws.

For A>0, conditional on J=j, the difference of the two H-valued
cluster sums is

\[
 D_j=\sum_{i\ne j}v_i\epsilon_i
                     -\left(\sum_{i\ne j}v_i\right)\epsilon_j.
\]

Its mean is zero and

\[
\begin{aligned}
 \mathbb E\|D_j\|_H^2
 &=\sum_{i\ne j}\|v_i\|_H^2
                       +\left\|\sum_{i\ne j}v_i\right\|_H^2\\
 &\le C_H^2\left[\sum_{i\ne j}m_i^2+(A-m_j)^2\right].
\end{aligned}
 \tag{MT17}
\]

Averaging m_j/A cancels the cubic sums exactly:

\[
 \sum_j\frac{m_j}{A}
   \left[\sum_{i\ne j}m_i^2+(A-m_j)^2\right]
       =A^2-\sum_i m_i^2.
 \tag{MT18}
\]

Errors in distinct upper clusters have zero cross expectation.
Writing V_+(a),V_-(a) for the two variances of the positive envelope
sum, conditional coloring gives

\[
 \boxed{
 \mathbb E\left\|\sum_xv_x(\sigma_x^+-\sigma_x^-)\right\|_H^2
       \le C_H^2\,[V_+(a)-V_-(a)].}
 \tag{MT19}
\]

There is equality for the positive scalar envelope itself. For a
signed scalar source dominated by a_x, take v_x to be that signed
coefficient and C_H=1. Thus signed sources require no signed
ferromagnetic comparison.

Two middle partition laws each between the same lower and upper
FK laws can be compared by coupling each to the lower law and
gluing the two couplings along that common colored lower marginal.
The triangle inequality in L2 then gives

\[
 \left\|\sum_xv_x(\sigma_x^{(1)}-\sigma_x^{(2)})\right\|_{L^2(H)}
       \le2C_H\sqrt{V_+(a)-V_-(a)}.
 \tag{MT20}
\]

No joint ordering of the two middle laws is assumed. The glued
coupling need not be canonical or consistent at different meshes.

## 5. Applying the coupling to the full homogeneous critical states

The model-specific input from session 7 is the following. At its
own critical beta_c(g), the quartic model's zero-field FK edge
marginal is bracketed by ordinary Ising FK measures whose
homogeneous couplings are in
[beta_I-C_0/g,beta_I+C_0/g], for fixed C_0 and large g. The constant
is independent of volume and the observed spin set. This is BC1--BC4
of critical-boundary-comparison.md, including its O(1/g) critical
shift. The corresponding sign marginal has the ordinary fair
cluster coloring representation. The original critical Ising FK
law lies between the same two comparison laws.

For a nonnegative summable envelope w on Z^3, MT2 gives

\[
 0\le V_+(w)-V_-(w)
 \le100 Q(C_0/g)^2\left(\sum_xw_x\right)^2.
 \tag{MT21}
\]

We apply the finite-graph coupling and then take free-box limits.
This avoids imposing an additional convention about colors of
infinite clusters. For each fixed finite source and finite set of
coordinates, the joint spin/radial laws are tight; the hard spins
are bounded and the soft single-site moments are uniformly bounded.
Subsequential joint limits preserve the two specified free-state
marginals and the squared-distance inequality by truncation and
Fatou. For a summable source, weighted tails vanish at fixed a,
using bounded hard spins and the same soft single-site moment bound.
The ordinary comparison correlations converge to the actual G_+
and G_- in MT21. Thus no free box at a fixed observation-to-box
ratio is substituted for either infinite-volume state.

Take rho(z)=(1+|z|^2)^(-3), H=H^(-2)(R^3),
w_x=b(a)rho(ax), and v_x=b(a)rho(ax)delta_ax. In three dimensions,
||delta_z||_(H^-2)=C_H<infinity, independently of z. Also

\[
 \sum_x\rho(ax)\le C a^{-3}\qquad(0<a\le1).
 \tag{MT22}
\]

MT20--MT22 show that the **sign** fields have an L2(E) coupling
distance at most

\[
 C b(a)a^{-3}Q(C_0/g)
       =C\frac{Q(C_0/g)}{Q(a^3)}.
 \tag{MT23}
\]

Multiplication by rho identifies E with H^-2. For every Schwartz f,

\[
 |T(f)|\le\|T\|_{\mathcal E}
                   \|(1+|z|^2)^3f\|_{H^2}.
 \tag{MT24}
\]

This also proves the continuous embedding E into S', including
uniformity on bounded subsets of Schwartz space.

For the physical soft field, retain its actual conditional radial
law given its signs in the coupling. Session 7's uniform radial
estimate gives, for every fixed finite r>=1,

\[
 \sup_x\||\phi_x|-1\|_{L^r}\le C_r g^{-1/2}.
 \tag{MT25}
\]

Minkowski and MT22 bound the physical-minus-sign contribution by
C_r b(a)a^-3 g^-1/2 in Lr(E). This is absorbed by MT23: GKS gives
P(h)>=log cosh h>=c h^2 for small h, so

\[
 Q(t)=t/P^{-1}(t)\ge c'\sqrt t
 \quad(t\hbox{ small}).
 \tag{MT26}
\]

Thus g^-1/2<=C Q(C_0/g). This proves MT4.

The same derivation works for any deterministic normalization
c_a>0, with the right side of MT4 replaced by
C c_a a^-3 Q(C_0/g). It does not change either critical coupling.

## 6. Every fixed mixed moment and the regular-variation corollary

### 6.1 Uniform moment control at pressure normalization

Suppose R(a,g(a)) is bounded. For any real Schwartz f, choose a
constant A_f with |f|<=A_f rho. The original arbitrary-source
pressure bound gives, for fixed t,

\[
 \log\mathbb E_I\exp\left(t b(a)\sum_x\rho(ax)\sigma_x\right)
 \le\sum_xP(|t|b(a)\rho(ax))\le C_t.
 \tag{MT27}
\]

The last step uses rho<=1, convexity P(u h)<=uP(h) for 0<=u<=1,
the GHS bound P(th)<=max(|t|,t^2)P(h), and MT22.
The summable polynomial envelope is allowed by finite-source
truncation; it need not itself be Schwartz. In particular the
critical envelope variance is uniformly bounded.

MT21 implies a uniform variance bound for the upper Ising envelope
as well. The order-two physical monomial comparison BC3 gives

\[
 \operatorname{Var}_{\mu_g}\left(b(a)\sum_x\rho(ax)\phi_x\right)
 \le e^{C_2/g} V_+(b(a)\rho(a\cdot))\le C.
 \tag{MT28}
\]

The actual quartic measure belongs to the Griffiths--Simon class.
Its GHS inequality makes every nonnegative linear source
sub-Gaussian relative to its zero-source variance, first in finite
volume and then by passage to the prescribed free state. Therefore
MT28 gives uniform moments of every fixed order. Signed even
moments are bounded by expanding and replacing coefficients by
their absolute values: all zero-field spin/soft-spin monomials
are nonnegative. The same conclusions hold for the original
critical field. This use of GHS is for the actual quartic model,
not its generated sign interaction.

For a fixed list f_1,...,f_k, telescope the difference of the two
products under the MT4 coupling. Cauchy--Schwarz bounds the one
difference factor in L2 by C_f R; Holder bounds the product of the
other factors by the uniform moments just established. Thus

\[
 \boxed{
 \left|\mathbb E_{\mu_g}\prod_{j=1}^k\Psi_{a,g}(f_j)
        -\mathbb E_I\prod_{j=1}^k\Psi_{a,I}(f_j)\right|
 \le C_{k,f_1,\ldots,f_k}\mathcal R(a,g),}
 \tag{MT29}
\]

when R is bounded; the constant may depend on that fixed bound.
Here both fields use the same b(a).

If R->0, MT4 gives vanishing differences of characteristic
functionals and a coupling distance tending to zero in E. Hence
any full or subsequential S' limit of one family is also the limit
of the other; equivalently use the tempered-distribution Levy
continuity theorem already used by session 7. MT29 transfers every
fixed mixed moment and any limiting identities already established
for them. It does not construct such a limit or prove non-Gaussianity.

### 6.2 A simple window conditional on scalar regular variation

If P is regularly varying with index p>1, monotone inversion gives that Q
is regularly varying with index

\[
 \alpha=1-1/p>0.
 \tag{MT30}
\]

The inverse statement follows directly by bracketing
P^{-1}(t s)/P^{-1}(s) between fixed numbers just below and above
t^(1/p), then applying P(c h)/P(h)->c^p and monotonicity.

For completeness, the needed consequence with a varying scale
ratio uses monotonicity. If t_a/u_a->0 and u_a->0, then for each
fixed epsilon>0, eventually
Q(t_a)/Q(u_a)<=Q(epsilon u_a)/Q(u_a). Taking the limsup and then
epsilon down to zero gives zero because epsilon^alpha->0.
Set t_a=C_0/g(a), u_a=a^3. This proves MT5 without imposing an
amplitude limit or a rate of regular variation.

If the stronger P(h)~A h^p holds, then

\[
 \mathcal R(a,g)
       \sim\left(\frac{C_0}{g a^3}\right)^{(p-1)/p}.
 \tag{MT31}
\]

Since b(a)~A^(-1/p)a^(3/p), the same comparison then holds with
either field normalized by the same fixed c a^(3/p), for every
c>0. The corresponding trial dimension is Delta=3-3/p.
The finite nonzero amplitude A, the exponent p, and the target
range of Delta remain separate unproved inputs.

Thus the conditional full infinite-volume window g>>a^-3 is
different from session 7's unconditional free-box window g>>R^2.
The former uses a scalar regular-variation hypothesis and compares
the prescribed homogeneous infinite-volume critical states. The
latter has no pressure-exponent hypothesis and compares finite
free graphs. Neither statement subsumes the other's hypotheses.

## 7. An unconditional common band specified by pressure quantiles

The preceding result gives more than a conditional polynomial
window. Let L(a)=log(1/a), for sufficiently small a, and define

\[
 u(a)=a e^{-L(a)^2},\qquad
 h_a=q^{-1}(u(a)),\qquad
 \Gamma_P(a)=\max\{g_0,C_0/P(h_a)\}.
 \tag{MT32}
\]

The inverse exists because q is continuous, strictly increasing,
and q(0+)=0. Increase g_0 to include every fixed base threshold
used in the critical FK comparison. For any g(a)>=Gamma_P(a),

\[
 Q(C_0/g(a))\le Q(P(h_a))=u(a).
 \tag{MT33}
\]

Use c_a=c a^(3-Delta), with any fixed c>0 and any
1/2<Delta<1. MT4 in its general-normalization form gives

\[
 \left\|\Phi_{a,g(a)}-\Phi_{a,I}\right\|_{L^2(\mathcal E)}
       \le C_c a^{-\Delta}u(a)
       \le C_c e^{-L(a)^2}.
 \tag{MT34}
\]

The hard sign-field difference in this coupling has the
deterministic E-norm bound C_c a^-Delta. Interpolating this bound
with the sign part of MT34 gives an error smaller than every power of a in each
fixed Lr(E), r>=2; r<2 follows from L2. The physical radial error
has the same conclusion for every fixed r by MT25--MT26.
Consequently

\[
 \boxed{
 \|\Phi_{a,g(a)}-\Phi_{a,I}\|_{L^r(\mathcal E)}=o(a^N)
 \quad\hbox{for every fixed }r\ge1,\ N>0.}
 \tag{MT35}
\]

One band works for all real meshes, all test functions, all fixed
moment orders, c>0, and Delta in the stated interval. No mesh
subsequence or source-dependent threshold is selected. Raw
single-field moments have the elementary polynomial bound
C_{r,c,f}a^-Delta; MT35 therefore also pays for telescoping every
mixed moment without assuming prior target-scale tightness.

This strengthens the specification of session 7's existence band:
Gamma_P depends on a single scalar critical pressure quantile,
rather than on unknown total-variation thresholds for growing
finite spin records. It is **not a closed polynomial estimate**.
No quantitative upper decay rate for q has been proved here, so
the band can still be faster than a separately admissible soft
infrared regime. The advantage is an explicit scalar interface
which can be fed by the scaling-rigidity work in this unit.

## 8. Scope, remaining issue, and source ledger

The estimate MT2 is unconditional for the actual nearest-neighbor
critical Ising model, given the standard FKG/GKS/GHS framework and
critical continuity. The hardening consequences additionally use
session 7's complete author derivation of its uniform FK sandwich,
critical shift, fixed-order physical monomial bound, and radial
moments. The whole homogeneous critical soft model is compared;
there is no finite softened region or unspecified boundary law.

The method is deliberately sensitive only to a uniform pair
continuity modulus and the positivity of cluster envelope weights.
It does not establish the pressure's regular variation, remove a
slowly varying factor, or control a derivative along beta_c(g).
The pressure-quantile band has not been matched to a proved soft
infrared construction. The prescribed full fixed-power,
non-Gaussian conformal limit remains open.

### Publication-time synchronization with session 7

After the present derivations, the remote main snapshot
`25ae21286e9a5065ea943f6226ae63ccbe300daf` added the following
concurrent results. Their relevant proof scopes were read for
integration; they are not initial dependencies of this note.

* [quartic-boundary-capture.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-boundary-capture.md),
  blob `a8e149ebb2f755967b6f66a17b592396b695ddf9`, QB3--QB5 and
  QB23: for nonnegative sources supported in Lambda_N, the actual
  homogeneous critical quartic variance captured in a fresh free
  box D_L has relative deficit at most A N/(L-N), uniformly for
  large g. The proof passes the stated degree-independent finite
  reflected-Ising screening inequality through GS approximation
  at fixed physical volume, then uses critical uniqueness, MMS,
  and uniform sliding-scale infrared regularity. It does not
  claim a quartic current-component identity. Its source ownership
  and primary-input scope are stated in that note.
* [homogeneous-hardening-window.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/homogeneous-hardening-window.md),
  blob `7c911b5122ce37b7ac884f49103160949d84bfbe`, HW-A--HW-D:
  combining that capture estimate with its finite-box hardening
  comparison gives a^2 g(a)->infinity for the full fields at one
  common original-Ising variance normalization, without assuming
  pressure regular variation. At the exact fixed c,Delta
  normalization, the same window transfers convergence in law
  and all moments **if either family already has that convergence**;
  its bounded second moment then pays the change of normalization.
  Without any target-variance premise, its explicit band
  g(a)>=g_* exp(10 log(1/a)^2) gives the superalgebraic Hilbert
  coupling and all-moment comparison. These statements are stronger
  hardening conclusions than MT5 and the implicit band MT32 when
  the additional boundary-capture inputs are adopted.
* [thermal-modulus.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/thermal-modulus.md),
  blob `f70aec2b3f5f86190dc051b68758a75f2216ac7b`, TM4 and TM9:
  a quadratic pair-count local-sign comparison and a Hilbert
  coloring bound with the same constant one as MT19. Its
  deterministic maximal-child coloring differs from the random
  mass-weighted child choice in MT16--MT18. The variance-loss
  coupling conclusion was obtained concurrently; no exclusive
  priority is claimed here. MT2 supplies a pressure-dependent
  bound for the previously unevaluated two-point thermal
  increments in its TM4, namely an upper bound
  100 binomial(|Lambda|,2) Q(C_0/g)^2 for that finite-record
  comparison, capped at one.

The uniform magnetic thermal modulus MT2 remains a separate result
about the ordinary Ising family across both sides of criticality.
It applies without the new critical quartic boundary-capture
argument and is also an interface for other weak interactions
that can be bracketed by ordinary pair measures. Neither this
note nor the concurrent hardening theorem establishes the missing
critical soft infrared limit or the required fixed amplitude.

Sources actually used, pinned at the starting main snapshot:

* Session 7, [critical-boundary-comparison.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-boundary-comparison.md),
  BC1--BC4, BC-R, and its free-state passage. Blob
  `d447d83d8160bc2b2e0b742ee85af91e8e20acfe`. The exact FK and
  monomial sandwiches, O(1/g) critical shift, and uniform radial
  moment bounds are imported at their stated volume/order scopes.
* Session 7, [infinite-volume-diagonal.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/infinite-volume-diagonal.md),
  ID1--ID15d and the Hilbert-space construction. Blob
  `2b5b770949ef4c8ca7d66a03e877c2b53d3c10ae`. This identifies the
  earlier growing-record modulus and the prescribed free-state
  coupling problem. MT2 and MT16--MT35 above are new derivations.
* [local-even-response.md](local-even-response.md), LE9, and
  [pair-interaction-pressure.md](pair-interaction-pressure.md),
  PI30: the finite-volume pair field increment and the actual
  quartic Griffiths--Simon/GHS scope, with primary references.
* Session 2, [pressure-scaling.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-scaling.md),
  PS1--PS2 and PS18--PS20; and its companion source-growth.md:
  the original arbitrary-source pressure comparison and pressure
  normalization. Only their actual-model inequalities are used.
* Aizenman--Duminil-Copin--Sidoravicius,
  [arXiv:1311.1937](https://arxiv.org/abs/1311.1937): critical
  continuity, already adopted throughout this unit. No critical
  exponent or quantitative upper magnetization rate is imported.

The external literature search in this continuation did not supply
an extra quantitative magnetization hypothesis. All new estimates
and the coloring construction are derived above, so the conclusion
does not rest on a claimed three-dimensional exponent value.
