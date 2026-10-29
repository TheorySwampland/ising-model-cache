# Exceptional deletion as a complete normalized source experiment

Date: 2026-10-29 (UTC). Forward continuation from
cda7b232ea2e2dd6aaf430f2127e4e5f292209d8. The complete ENTRY was
reread. The original flag and raw-cut inputs are adopted from
BPC, BRL and BDA; this note develops their source interpolation
and reconstruction consequences.

## 1. What is added to field deletion

BDA proves small exceptional-field moments for compact tests
under actual signed reweighting and physical real sources. A
small field difference alone does not justify replacing a
normalized source experiment, its retained source marginal,
or its conditional reconstruction kernel.

Here the deleted source is itself inserted as a complete local
energy. The raw cut controls the actual laws all along this
interpolation. This gives a quantitative two-sided relative
entropy comparison between the full and deleted source
experiments, on a growing real-source cube. The statement needs
no moment bound on the undeleted critical field.

There are two deletion rules. Deleting the original composite
exceptional cells gives a power error. Deleting entire dense
macroblocks gives errors smaller than every power, including
all fixed Schwartz mixed moments and real-source jets. A weighted
block estimate treats Schwartz tails directly, without a union
bound over their infinite support.

The exact zero-added-source decoder can then replace the sourced
decoder of the deleted region. Its actual hard constraints and
the common strong retained law are kept. No ordinary-pair
comparison is assigned to that hard posterior.

## 2. Original chart, background law and the two fixed masks

Use BDA's fixed original zero-source flags b_x,c_x and
d_x=c_x vee b_x. Set m=n+1. All these flags have raw support
inside the ownership union C_(N_R0(x)), for fixed R0>=1.
The background energies are complete local functions satisfying
|F_x|<=U b_x on the same support, with U fixed.

For each microscopic spacing a, let P_a be any compatible
Gibbs state of the original critical nearest-neighbor
interaction plus the F_x. Finite tilted original states
are included. The factor collection and its total far
volume are unrestricted. No uniqueness of P_a is assumed.

Fix a proposed field exponent 0<=Delta<1, finitely many real
Schwartz tests f_1,...,f_k and a fixed normalization c_*>0.
Choose the BDA power schedule
\[
 \begin{gathered}
 n\asymp a^{-\zeta}\quad\hbox{dyadic},\qquad
 K_n=\kappa\log n+O(1),\qquad p_c=\kappa/1024,\\
 d=\Delta+\vartheta,\qquad \vartheta>0,\qquad
 \zeta p_c>d,\qquad 3\zeta+d<1,\\
 2\zeta+d<\lambda<1-\zeta,\qquad
 L=\lceil a^{-\lambda}\rceil,\quad b=a^d,\quad
 \ell=amL\longrightarrow0.
 \end{gathered}
 \tag{BEX1}
\]
The original composite color parameter satisfies
r_d=a^(zeta p_c+o(1)), and the signed local normalizer cost
is c_2^pm=O_U(r_d^2).

Tile the old coarse lattice by A_z=Lz+{0,...,L-1}^3. Put
Omega_z=C_(N_R0(A_z)) and
\[
 E_z=\left\{\sum_{x\in A_z}d_x\ge bL^3\right\}.
 \tag{BEX2}
\]
The masks used below are fixed functions of the original spins:
\[
 \chi_i^{\rm cell}=d_x\quad(i\in C_x),\qquad
 \chi_i^{\rm block}={\bf1}_{E_z}
       \quad(i\in C_{A_z}).
 \tag{BEX3}
\]
They are not redefined after a source or an interpolation.
The block mask removes all spins in a dense macroblock.
It does not remove every old exceptional cell outside such blocks.

For eta equal to cell or block define
\[
 \begin{split}
 \Phi_a(f)&=c_*a^{3-\Delta}\sum_i\sigma_i f(ai),\\
 \Phi_a^\eta(f)&=
     c_*a^{3-\Delta}\sum_i(1-\chi_i^\eta)\sigma_i f(ai),\\
 X_s&=\sum_{j=1}^k s_j\Phi_a(f_j),\\
 Y_s^\eta&=\sum_{j=1}^k s_j
                [\Phi_a(f_j)-\Phi_a^\eta(f_j)].
 \end{split}
 \tag{BEX4}
\]
All sums converge absolutely, uniformly in the spin
configuration, at each fixed a and finite s. In particular
every source tilt in this note is a normalized probability.

Let g=sum_j|f_j| and introduce the nonnegative mask envelope
\[
 G_a^\eta=c_*a^{3-\Delta}
                   \sum_i\chi_i^\eta g(ai),\qquad
 |Y_s^\eta|\le\|s\|_\infty G_a^\eta.
 \tag{BEX5}
\]
The function g need not be smooth; its boundedness and
Schwartz decay suffice for these estimates.

## 3. The actual interpolation preserves the local chart

For real s,u and 0<=t<=1 consider the exact law
\[
 P_{a;s,t,u}^{\eta}(d\sigma)
 =\frac{\exp\{X_s-tY_s^\eta+uG_a^\eta\}}
        {P_a\exp\{X_s-tY_s^\eta+uG_a^\eta\}}\,
       P_a(d\sigma).
 \tag{BEX6}
\]
The coefficient u is used for exponential moments; u=0
contains the full-to-deleted source path.

The new energies are local. For the cell mask, a masked
source term centered at x has support in C_(N_R0(x)).
For the block mask, each masked term on A_z has support
in Omega_z. Its old-cell range grows as L, but only
neighboring buffered macroblocks can meet one Omega_z.
In either case the exact raw conditional cut can be used
directly, before any coarse or hard-posterior integration.

Here is an explicit uniform oscillation budget. Put
H_f=c_* sum_j ||f_j||_infinity and assume
||s||_infinity<=R, |u|<=R, R>=1 and L>=2R0. In a target
Omega_z, the full linear source contributes at most
2 R H_f a^(3-Delta) m^3(L+2R0)^3.

For the cell mask, at most (L+4R0)^3 masked-source centers
can meet Omega_z. Each term has modulus at most
R H_f a^(3-Delta)m^3. There are two such terms, tY_s
and uG. For the block mask, each of those two terms can
meet Omega_z from at most 27 buffered macroblocks; each
has modulus at most R H_f a^(3-Delta)m^3L^3. Since
L+2R0<=2L and L+4R0<=3L, both cases are bounded by
\[
 {\cal S}_{a,R}
 =124 H_f R\,a^{3-\Delta}m^3L^3.
 \tag{BEX7}
\]
This is the oscillation of every additional energy that
can vary on the target raw fiber. All other source terms
cancel exactly. Absolute summability of the Schwartz
coefficients justifies the cancellation also for the
infinite family of source terms.

Write, as in BDA,
\[
 \begin{split}
 B_{L,n,0}^{\pm}
 &=24\beta_c m^2(L+2R_0)^2+
       2U[(L+4R_0)^3-L^3],\\
 J_\pm(b)&=D(b\Vert r_d)/16-c_2^\pm/2.
 \end{split}
 \tag{BEX8}
\]
The raw comparison with the same local interior weight,
followed by the original count bound, now gives
\[
 \gamma_{\Omega_z;F,s,t,u}^{\xi}(E_z)
 \le\min\{1,\exp[B_{L,n,0}^{\pm}
                        +{\cal S}_{a,R}-L^3J_\pm(b)]\}
 \tag{BEX9}
\]
for every raw exterior xi. This is an actual-law estimate
on the entire interpolation, including its nonlinear
mask energies. It is not an estimate inferred by
differentiating the original density bound.

Set
\[
 \gamma_{\rm src}=3-\Delta-3\zeta-d,\qquad
 0\le\gamma<\gamma_{\rm src},\qquad R_a=a^{-\gamma},
 \qquad \omega=3\lambda-d>0.
 \tag{BEX10}
\]
BEX1 gives gamma_src>2-Delta>0. The ratio of the new
source cost to L^3 b log(1/a) is
O(a^(gamma_src-gamma)/log(1/a)), and tends to zero.
The original surface costs were already paid in BDA.
Thus for some c>0 and every small enough a,
\[
 \boxed{\quad
 P_{a;s,t,u}^{\eta}(E_z)\le
 p_a:=\exp[-c a^{-\omega}\log(1/a)]
 \quad}
 \tag{BEX11}
\]
uniformly in z, eta, all allowed backgrounds and compatible
states, ||s||_infinity<=R_a, |u|<=R_a and 0<=t<=1.
The statement remains true conditional on every raw
Omega_z exterior. Conditional parity iteration also
retains the joint bound p_a^(ceil(|D|/8)) for any finite
set D of macroblocks.

Consequently BDA's complete conditional dense-component
activity estimates remain available along these masked
source interpolations. This observation uses the common
actual conditional denominator; it does not change their
scope into an unconditioned polymer representation.

## 4. A weighted estimate for every Schwartz test

Let Q_z be the physical closed cube of side ell containing
all sites ai with i in C_(A_z), and set
\[
 W_z=\ell^3\sup_{y\in Q_z}g(y),\qquad
 W=\sum_zW_z,\qquad A_a=c_*a^{-\Delta}W.
 \tag{BEX12}
\]
For ell<=1, Schwartz decay gives W<=C_f uniformly in a
and in the translation of the block grid. For example a
bound by (1+|y|)^(-M), M>3, makes the upper Riemann sum
summable uniformly. Hence A_a<=C_f a^(-Delta).
If W=0 every source is zero and all statements are immediate.

Otherwise let T=sum_z(W_z/W) 1_(E_z). Then 0<=T<=1 and,
under every law in BEX11, E T<=p_a. The ownership partition
and the definition of a nondense block give
\[
 G_a^{\rm cell}\le A_a[b+(1-b)T],\qquad
 G_a^{\rm block}\le A_aT.
 \tag{BEX13}
\]
No independence is used. The countable sum is justified
by its positive summable weights. This replaces a finite
observation-box union bound.

For uniform notation put beta_cell=b and beta_block=0.
Convexity on the interval 0<=T<=1 proves, for every real
j>=1,
\[
 \boxed{\quad
 {\mathbb E}_{a;s,t,u}^{\eta}(G_a^\eta)^j
 \le A_a^j
       [\beta_\eta^j+(1-\beta_\eta^j)p_a].
 \quad}
 \tag{BEX14}
\]
Indeed the chord of
[beta+(1-beta)T]^j has endpoint values beta^j and one.
This single estimate controls all Schwartz tails and
needs only the uniform one-block marginal in BEX11.

There is also a uniform exponential moment on the paid
source interval. Vary u between zero and v, where
0<=v<=R_a. Differentiating the normalized finite,
absolutely convergent source integral and using BEX14
with j=1 gives
\[
 \boxed{\quad
 \log {\mathbb E}_{a;s,t,0}^{\eta}e^{vG_a^\eta}
 \le v A_a[\beta_\eta+(1-\beta_\eta)p_a].
 \quad}
 \tag{BEX15}
\]
All constants are uniform on the source cube of BEX11.
The proof follows the actual positive envelope tilt.
A bound only at u=0 would not suffice for this step.

For the cell mask, the right side is
O(a^(vartheta-gamma)) when v<=R_a and gamma<vartheta.
For the block mask it is smaller than every power of a
for every gamma<gamma_src. This larger block-mask source
range does not require comparing p_a with exp(-R_a A_a):
the conditional chart has already been paid all along
the envelope tilt.

## 5. Normalizers, two-sided entropy and the full experiments

Define
\[
 \begin{split}
 Z_a(s)&=P_a(e^{X_s}),&
 P_a^s&=e^{X_s}P_a/Z_a(s),\\
 Z_a^\eta(s)&=P_a(e^{X_s-Y_s^\eta}),&
 \widetilde P_a^{\eta,s}
       &=e^{X_s-Y_s^\eta}P_a/Z_a^\eta(s).
 \end{split}
 \tag{BEX16}
\]
The second line is the exactly normalized experiment
using the deleted field, on the same baseline law.

Let f(t)=log P_a exp(X_s-tY_s^eta).
Its first two derivatives are
f'(t)=-E_(a;s,t,0)Y_s and
f''(t)=Var_(a;s,t,0)(Y_s). The first moment in BEX14
therefore proves
\[
 \boxed{\quad
 |\log Z_a(s)-\log Z_a^\eta(s)|
 \le\|s\|_\infty A_a
          [\beta_\eta+(1-\beta_\eta)p_a].
 \quad}
 \tag{BEX17}
\]
The two directed relative entropies are the integrals of
f'' against 1-t and t. By BEX5 and BEX14,
\[
 \boxed{\quad
 \begin{split}
 D(P_a^s\Vert\widetilde P_a^{\eta,s}),\quad
 D(\widetilde P_a^{\eta,s}\Vert P_a^s)
 &\le {\cal E}_a^\eta(s),\\
 {\cal E}_a^\eta(s)
 &=\frac{\|s\|_\infty^2 A_a^2}{2}
           [\beta_\eta^2+(1-\beta_\eta^2)p_a].
 \end{split}
 \quad}
 \tag{BEX18}
\]
This is quadratic in the small ordinary exceptional-source
budget, not merely a linear bound from total variation.
Pinsker gives total variation at most sqrt(E_a^eta(s)/2),
with TV equal to one half of the variation norm.

For the cell mask, choose 0<=gamma<vartheta. This also
satisfies gamma<gamma_src, since BEX1 implies
gamma_src-vartheta>1+3zeta. Uniformly on
||s||_infinity<=a^(-gamma),
\[
 \begin{split}
 |\log Z_a-\log Z_a^{\rm cell}|
       &=O(a^{\vartheta-\gamma}),\\
 D(P_a^s\Vert\widetilde P_a^{{\rm cell},s}),\quad
 D(\widetilde P_a^{{\rm cell},s}\Vert P_a^s)
       &=O(a^{2(\vartheta-\gamma)}).
 \end{split}
 \tag{BEX19}
\]
For the block mask and every gamma<gamma_src, both
quantities are smaller than every power:
\[
 |\log Z_a-\log Z_a^{\rm block}|
       +D(P_a^s\Vert\widetilde P_a^{{\rm block},s})
       +D(\widetilde P_a^{{\rm block},s}\Vert P_a^s)
       =O_{f,M}(a^M)\quad\hbox{for every fixed }M.
 \tag{BEX20}
\]
No moment or normalization limit of the full critical field
is required. In particular these statements do not presume
that its Laplace functions stay bounded as a tends to zero.

## 6. A zero-added-source decoder with the exact strong record

For either mask retain the record
\[
 {\cal R}_a^\eta(\sigma)
 =\bigl((\chi_i^\eta)_i,\,
        (\sigma_i:\chi_i^\eta=0)_i\bigr).
 \tag{BEX21}
\]
Equivalently, put an erased symbol at masked sites and
retain the mask. This is a measurable local map at each
fixed scale. Its range and all compatibility restrictions
are the actual ones induced by the original spins.

Let nu_a^0 be its true marginal under P_a, and let
K_a^0 be one regular conditional reconstruction kernel.
It can have hard constraints and a strong interaction.
The source X_s-Y_s is measurable in the record, as is
G_a^eta. Denote this visible source by V_s(R). Then
\[
 \begin{split}
 \widetilde\nu_a^{\eta,s}(dR)
   &=\frac{e^{V_s(R)}}{\nu_a^0(e^{V_s})}\nu_a^0(dR),\\
 \widetilde P_a^{\eta,s}
   &=\widetilde\nu_a^{\eta,s}K_a^0.
 \end{split}
 \tag{BEX22}
\]
Thus BEX18 compares the full source experiment to an
ordinary source tilt of its one true zero-added-source
record law, followed by the same normalized decoder for
every source parameter. It does not initialize from a
product record measure or multiply component decoders.

The actual full-source record marginal nu_a^s also obeys
both entropy bounds in BEX18 relative to
tilde nu_a^(eta,s), by data processing. There is a second
useful reconstruction which keeps that exact marginal:
\[
 P_a^{\eta,s,0}:=\nu_a^s K_a^0.
 \tag{BEX23}
\]
It too approximates the full law in both entropy directions:
\[
 \boxed{\quad
 D(P_a^s\Vert P_a^{\eta,s,0}),\quad
 D(P_a^{\eta,s,0}\Vert P_a^s)
       \le{\cal E}_a^\eta(s).
 \quad}
 \tag{BEX24}
\]

To prove this, condition on the record R. The full sourced
kernel is exactly K_a^0 tilted by Y_s; the visible V_s
cancels from its conditional normalizer. On that fiber,
|Y_s|<=||s||_infinity G_a^eta(R). The log tilt ranges
over an interval of length at most
2||s||_infinity G_a^eta(R). Its tilted variances are at
most ||s||_infinity^2 G_a^eta(R)^2, so either conditional
entropy is at most half this number. Both joint laws in
BEX24 have marginal nu_a^s. Average under that actual
marginal and use BEX14 at t=u=0.

This argument uses only the bounded conditional source.
It requires neither DSS on the hard fiber, a rare
conditional event denominator, nor an independent law for
separate bad components. Infinite components are not
excluded or assigned an unproved product disintegration.

The result is asymptotic sufficiency of this retained
experiment for the stated physical sources. It does not
provide an efficient sampler for nu_a^0 or K_a^0, nor an
explicit local action for this new masked record. The
separate stopping-record Gibbs construction has its own
unrestricted-fiber hypotheses.

## 7. Complex numerator control with a real positive majorant

For complex z define Z_a(z)=P_a exp(sum_j z_j Phi_a(f_j))
and similarly Z_a^eta(z). These finite-a functions are
entire because all fields are bounded at fixed a.
When ||Re z||_infinity<=R_a and ||z||_infinity<=R_a,
\[
 \begin{split}
 \frac{|Z_a(z)-Z_a^\eta(z)|}{Z_a(\operatorname{Re}z)}
 &\le
 {\mathbb E}_{P_a^{\operatorname{Re}z}}
       [e^{\|z\|_\infty G_a^\eta}-1]\\
 &\le
 \exp\!\left\{\|z\|_\infty A_a
          [\beta_\eta+(1-\beta_\eta)p_a]\right\}-1 .
 \end{split}
 \tag{BEX25}
\]
The first step writes the difference as
P_a[e^(X_z)(1-e^(-Y_z))] and takes its modulus.
The second is BEX15 at the real full-source law.

For the cell mask this is O(a^(vartheta-gamma)) on the
cube of BEX19. For the block mask it is smaller than
every power on the domain of BEX20. The denominator is
the positive real majorant Z_a(Re z), not the possibly
zero complex value Z_a(z). No zero-free disk or complex
logarithm of the full critical partition function is
asserted.

At a fixed bounded complex source cube, the block-mask
comparison also holds absolutely with a faster-than-any-
power error: Z_a(Re z)<=exp(C_f a^(-Delta)), whereas
p_a=exp[-c a^(-omega)log(1/a)] and BEX1 gives
omega>2d>Delta. More generally the same absolute
conclusion holds on a growing cube when
Delta+gamma<omega, in addition to gamma<gamma_src.
The comparison does not imply that either entire
function separately converges.

## 8. Full Schwartz moment and source-jet transfer for dense-block deletion

Let F_j=Phi_a(f_j) and F_j^block=Phi_a^block(f_j).
Both vectors have sum of coordinate moduli at most A_a.
For a fixed product of j coordinates, telescoping the
product and using its deleted-source envelope yields
\[
 \left|\prod_{\ell=1}^j F_{i_\ell}
          -\prod_{\ell=1}^j F_{i_\ell}^{\rm block}\right|
 \le j A_a^{j-1}G_a^{\rm block}.
 \tag{BEX26}
\]
Consequently, under any actual interpolation law in
BEX11,
\[
 {\mathbb E}\left|
       \prod_{\ell=1}^j F_{i_\ell}
          -\prod_{\ell=1}^j F_{i_\ell}^{\rm block}\right|
 \le j A_a^j p_a
       =O_{f,j,M}(a^M)
 \quad\hbox{for every fixed }M.
 \tag{BEX27}
\]
This absolute comparison does not assume uniformly
bounded full-field moments. The moments on either side
may separately grow; their difference still vanishes.

The corresponding comparison between the two differently
normalized experiments also holds. Insert and subtract
the deleted observable under P_a^s, then use BEX27 and
the TV consequence of BEX18. The remaining term is at
most 2 A_a^j sqrt(E_a^block(s)/2), which is again smaller
than every power, uniformly on the source cube.

All fixed real derivatives of log Z_a and
log Z_a^block are finite cumulants of their respective
source observables. A cumulant of fixed order is a
finite polynomial in mixed moments. The preceding
moment comparisons have faster-than-any-power errors,
and all individual moments have deterministic
polynomial bounds in A_a. Therefore for every fixed
multi-index alpha,
\[
 \sup_{\|s\|_\infty\le a^{-\gamma}}
 \left|\partial_s^\alpha
       [\log Z_a(s)-\log Z_a^{\rm block}(s)]\right|
 =O_{f,\alpha,M}(a^M)
 \quad\hbox{for every }M,\qquad
 \gamma<\gamma_{\rm src}.
 \tag{BEX28}
\]
Order zero is already BEX20. The source cone can be
taken with a slightly larger fixed coefficient cap to
justify derivatives at the edge of a displayed cube;
all exponent inequalities remain strict.

For deleting every old composite exceptional cell, the
same telescoping argument contains the ordinary term
A_a^j b. It need not vanish at every moment order.
BEX19's normalized-experiment comparison is nevertheless
valid. Full moment transfer for that cell deletion still
requires additional moment information or a stronger
error schedule; it is not inferred from small entropy.

## 9. Scope and next use

The new result restores complete normalized source
experiments after exceptional deletion, including a
zero-added-source reconstruction kernel and actual
Schwartz tests. It remains uniform over arbitrary far
bounded signed local backgrounds and every compatible
baseline Gibbs state. Hard zero background factors are
outside the BDA raw-cut hypothesis.

The block deletion has especially strong source and
moment errors, but leaves sparse old-cell exceptional
paths in the retained object. The cell deletion removes
those source contributions while retaining its stronger
record and exact hard-fiber kernel. Neither statement
localizes that record's entire critical interaction or
proves a thin-component tail.

No nonzero nonlinear amplitude, critical exponent,
full-sequence limit or conformal covariance is supplied
by these comparisons. The original problem remains open.

## Sources and derivation record

* [balaban-dense-activity.md](balaban-dense-activity.md),
  BDA3--BDA12 and BDA22--BDA29: signed local normalizer,
  exact raw cut, conditional density law and power schedule.
* [balaban-retained-locality.md](balaban-retained-locality.md),
  BRL5--BRL14: full raw support, far-factor cancellation
  and conditional parity iteration.
* [balaban-posterior-chart.md](balaban-posterior-chart.md):
  the original fixed zero-source flags and their raw
  locality. Their definitions are unchanged here.
* [balaban-reference-measure.md](balaban-reference-measure.md)
  and [balaban-local-correction.md](balaban-local-correction.md):
  the bounded-range tilt identity used for the separate
  conditional entropy calculation.

The masked-source oscillation budget, weighted Schwartz
envelope, growing-source exponential moments, normalized
experiment and decoder comparisons, complex positive-
majorant estimate and dense-block moment/source-jet
transfer are derived in this note.
