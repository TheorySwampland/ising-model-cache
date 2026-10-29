# Fixed-strength joint sources, scalar gradients, and an amplitude-one curve

Date: 2026-10-28 (America/Los_Angeles). Tenth exploration batch,
starting from `main@0b0279a3e709174b94e363dde490f7096df736fb`;
the preceding own-unit publication is `b2c4eaf1` (abbreviated).
The complete unit entry and repository guide were reread. These are
author-level exploratory derivations, without independent review,
formal certification, or a literature-priority claim.

## 1. Result and the geometric issue it resolves

The [fixed-strength theorem][fixed], FS14--FS28, realizes a small
fixed microscopic contact deformation by a growing finite local
compensation. Its magnetic experiment has multiplier $Z(u)$, but
that result deliberately does not preserve arbitrary local-even
sources. This note supplies their actual transformed records and
their complete deterministic centering.

For every fixed finite family of bounded local even probes, the
changed joint magnetic/even experiment is represented under the
**original** retained marginal. A probe $F$ acquires an explicit
centered quasilocal record $R_F(u)$, a local mean of order $a^{-1}$,
and a finite scalar term involving first spatial derivatives of the
contact profile. All nonlinear and source errors are paid. The
even records are retained as records; they are not declared to be
multiples of an unknown thermal field.

The key new estimate is an even-source exponential bound for
connected conditional cumulant expansions. A term of order $k$
has a connected carrier with $O(k)$ lattice edges. Its exact
Walsh/FK inverse costs only $C^k$, which a smaller fixed contact
box absorbs. Exponential locality in radius alone would not supply
this estimate; the size of the connected carrier matters.

There are two concrete consequences for field geometry. Successive
changes of the same conditional checkerboard have an exact density
cocycle, and their joint source maps compose by a magnetic ratio
$Z(v)/Z(u)$ and additive differences of the specified retained
even records. Also, an explicit anisotropic contact curve has
$Z\equiv1$ while a local-even mean changes at first order with a
strictly positive coefficient. Even a lattice divergence then
acquires a finite deterministic profile-gradient term. The magnetic
normalization by itself therefore does not fix those scalar terms.

## 2. Model, fields, and the small parameter box

Use the original critical hard-spin free state and the notation
of FS1--FS4:

\[
\mu=\nu K,\qquad I=\{x:x_1+x_2+x_3=0\pmod2\},\quad J=I^c,
\]
\[
h_x=\beta_c\sum_{y\sim x}\sigma_y,\qquad
m_x=\tanh h_x,\quad q_x=1-m_x^2\ge q_*>0,
\quad \xi_x=\sigma_x-m_x,\qquad x\in I.
\tag{FJ1}
\]

The dictionary $N^\alpha_x$, $x\in I$, is fixed, bounded, local,
spin-flip even, and satisfies $KN^\alpha_x=0$. Integrated supports
may overlap. The profile vector $u$ ranges over a fixed bounded
Schwartz family in a sufficiently small real sup-norm box. Its
complex extension is considered on a slightly larger box. Set

\[
A_a(u)=\sum_{\alpha,x\in I}u^\alpha(ax)N_x^\alpha,
\qquad K_{a,u}=\frac{e^{A_a(u)}K}{Ke^{A_a(u)}},
\qquad \Lambda_{a,u}=\nu K_{a,u}.
\tag{FJ2}
\]

Thus the retained marginal is exactly $\nu$. All original-state
Laplace and magnetic matching estimates below are applied to
$\mu$ or $\nu$, never to an unproved comparison for a newly tilted
retained law.

The magnetic normalization satisfies the recorded original M0
budgets, in particular $b_a\le C a^{13/6}$. For fixed local even
$F$ and Schwartz $h$, write

\[
\Phi_a(f)=b_a\sum_x f(ax)\sigma_x,
\qquad
\mathcal E_a^F(h)=a^2\sum_xh(ax)(F_x-\mu F).
\tag{FJ3}
\]

There is no assumption of a limiting thermal field or a thermal
matching coefficient. All statements below use finitely many
fixed probes and fixed Schwartz seminorm budgets. Parity-anchored
probes follow by retaining their one phase rather than averaging
the two phases.

## 3. An even carrier norm that pays the inverse FK channel

Put

\[
p_\beta=1-e^{-2\beta_c},\qquad
c_\beta=2/p_\beta-1\ge1.
\]

Suppose an even record anchored at the origin has a representation
$O=\sum_\Gamma O_\Gamma$, where $O_\Gamma$ is even and supported
in the vertices of a finite nearest-neighbor tree $T_\Gamma$
containing the origin. Let $n_\Gamma=|E(T_\Gamma)|$. For a fixed
$\gamma>0$, use the representation cost

\[
\mathfrak C_\gamma(O;\{O_\Gamma,T_\Gamma\})
=\sum_\Gamma (n_\Gamma+1)e^{\gamma n_\Gamma}
                   (2c_\beta)^{n_\Gamma+1}
                   \|O_\Gamma\|_\infty.
\tag{FJ4}
\]

The infimum over such representations may be used as a norm.
For a family of records, the stronger common-envelope convention
is used: take the supremum of each summand's norm over the family
**inside** this sum. This gives one common spatial oscillation
majorant, rather than just separate bounds at each parameter.

Here is the finite inverse and its cost. Expand an even function
$V$ supported in the vertices of a tree $T$ in its Walsh basis.
For each even vertex subset $B$, let $E_B\subset E(T)$ be the
unique edge subset whose odd boundary is $B$, and define

\[
\mathcal I_TV(\omega)
=\sum_{B\text{ even}}\widehat V(B)
       \prod_{e\in E_B}\left(\frac{2\omega_e}{p_\beta}-1\right).
\tag{FJ5}
\]

Under the original Edwards--Sokal coupling, conditional bond
independence gives
$\mathbb E[\mathcal I_TV\mid\sigma]=V$. If $n=|E(T)|$, then
$|V(T)|=n+1$, every Walsh coefficient has absolute value at most
$\|V\|_\infty$, and every edge inverse has norm $c_\beta$.
Consequently

\[
\|\mathcal I_TV\|_\infty
\le 2^{n+1}c_\beta^n\|V\|_\infty,
\qquad
\sum_e e^{\gamma\operatorname{dist}(e,0)}
        \operatorname{osc}_e(\mathcal I_TV)
\le C(n+1)e^{\gamma n}(2c_\beta)^{n+1}\|V\|_\infty.
\tag{FJ6}
\]

Here $\operatorname{osc}_e$ is the full coordinate difference;
$\operatorname{dist}(e,0)$ can be either endpoint distance, with
a harmless fixed constant. Summing FJ5 over $\Gamma$ converges
uniformly when FJ4 is finite. It supplies an exact inverse lift
$L_O$ with an exponentially summable bond-oscillation budget.
No product of inverse factors on shared edges is used: this is a
**linear** inverse of the observable, as in EA8--EA11 of the
[even Laplace theorem][laplace].

### Spatially varying and masked records

Let $O_{a,x}$ be arbitrary translates of records from a common
FJ4 family; the selection may depend on $a,x$. It may include
either checkerboard mask. For a Schwartz profile $h$, define the
centered original-state field

\[
Y_a=a^2\sum_xh(ax)\{O_{a,x}-\mu O_{a,x}\}.
\tag{FJ7}
\]

The common inverse lifts give a nonnegative exponentially
summable edge kernel $v$. A valid full oscillation budget is
$d_e\le a^2\sum_x|h(ax)|v(e-x)$. Hence, for a fixed rapidly
decreasing envelope $W$,

\[
r_y:=\sum_{e\ni y}d_e\le C a^2W(ay).
\tag{FJ8}
\]

This follows from
$(1+|ay|)^s\le(1+|ax|)^s(1+|y-x|)^s$ and the exponential
summability of $v$. The original pair/FK argument in
EA23--EA29c therefore applies without a growing-support loss:

\[
q_a\le C a^2\chi_{C/a},\qquad
v_a\le C a B_{C/a},\qquad
\log\mu e^{tY_a}\le\frac{v_at^2}{1-q_a|t|},
\quad q_a|t|<1.
\tag{FJ9}
\]

The $q_a,v_a$ here are the parameters of EA1--EA2, not spin
conditional variances. If the FJ4 cost is multiplied by $L$,
the first budget is multiplied by $L$ and the second by $L^2$.
FJ9 is stated for real records and real $t$. Complex parameter
families use their real and imaginary parts and the same common
carrier envelope when bounding the real part of a source.
Finite truncations of the record sum, the lattice weights, and
the containing volume justify each application; uniform
convergence at fixed mesh and the common budgets pass to the
limits. The critical infrared estimates make both budgets
bounded. The refined same-mesh M0 budgets of EA29 are inherited
as well whenever that additional estimate is used.

In particular, any fixed finite vector of FJ7 fields has a common
small exponential neighborhood. Combining this with the original
odd Gaussian envelope by Holder gives the same joint domain as
EA26--EA27: arbitrary fixed magnetic-source compacts and a
sufficiently small even-source neighborhood. Take this neighborhood
with a fixed Holder reserve, for example one eighth of a valid
real exponential radius. It then also pays complex sources,
exponential-weighted $L^p$ errors, and every fixed source derivative
on smaller neighborhoods.

This extension concerns records with a paid connected-carrier
decomposition. It does not infer an FK inverse bound from an
arbitrary radius-based quasilocal oscillation bound.

## 4. Conditional local records belong to this class

Use the anchored cumulant tree estimate FS5. A fixed local probe
$F$ is the root. Each contact has a fixed nearest-neighbor tree
containing its support, its anchor, and the retained neighbors of
every integrated spin in that support. Choose a similar root tree
for $F$. In a connected cumulant tuple these trees intersect along
the integrated dependency edges. Their union is connected, and
a spanning tree has at most

\[
L(k+1)
\tag{FJ10}
\]

edges at contact order $k$, for a fixed dictionary/probe constant
$L$. Conditional expectations introduce no retained sites outside
these augmented trees. The actual number of carrier vertices is
thus $O(k)$, even though the radius-$O(k)$ enclosing cube has
$O(k^3)$ vertices.

The rooted tree summation of FS9, with the marked local probe
instead of the marked spin, gives constants $C,C_0,d$ such that

\[
\sum_{\Gamma:\,|\Gamma|=k}\|O_\Gamma(c)\|_\infty
\le C(k+1)^d(C_0\epsilon)^k,
\qquad \|c\|_\infty\le\epsilon.
\tag{FJ11}
\]

The same bound holds with spatially varying contact coefficients
and the supremum taken term by term. It also holds for any fixed
number of parameter derivatives or marked covariance records,
with an additional fixed polynomial in $k$. Spatial moments of
the marked offsets add only further fixed powers of $k$, by
FJ10. To see this directly, label a spanning tree from its fixed
root, choose each further contact from the bounded integrated
dependency neighborhood, sum its absolute coefficient, and use
$(k+j+1)^{k+j-1}/k!\le C_j e^k(k+1)^{d_j}$ for a fixed number
$j$ of additional marks. This is the same factorial/tree budget
as FS9 and FS12, with no critical mixing input.

Choose an outer contact box so that, in addition to the FS
smallness requirement,

\[
\boxed{\quad
\vartheta:=C_0\epsilon_*(2c_\beta e^\gamma)^L<1/8.
\quad}
\tag{FJ12}
\]

Increase the fixed constants or $L$ to include the finite probe
list. Work on a smaller inner box for differentiated assertions.
FJ4 and FJ10--FJ12 now give a summable geometric majorant, even
after any fixed number of derivatives and spatial moments. All
fixed-strength conditional probe expectations, their changes
from $K$, and the spatial-moment covariance records below are
analytic in a common FJ4 family. The original conditional limits
are the unique boundary-independent limits supplied by the
anchored expansions in FS8--FS13.

For use with conditional fluctuations, the same statement applies
to the integrated covariance density

\[
Q_c(\eta)=\sum_{y\in I}
       \operatorname{Cov}_{K_c}(\sigma_0,\sigma_y).
\tag{FJ13}
\]

This record is even. The summed-two-root estimate in FS12 gives
FJ11 with one additional marked spin and a carrier of size
$L(k+2)$. Its zeroth-order term is $q_0$. Thus FJ13 and its
spatial moments have bounded common carrier costs in FJ12.
The same is true for inhomogeneous coefficients and their local
freezing differences. This is an original-state even-record
bound; it asserts no mixing of the retained critical law.

The companion [fixed-strength contact noise](fixed-strength-contact-noise.md)
uses this specific covariance record to prove an interacting conditional
white-noise limit, its rate-$a$ conditional transform comparison, and
joint independence from the centered slow source experiment.

## 5. Exact retained representatives and the first spatial derivative

There are two anchor phases. Write
$I_p=\{y:y_1+y_2+y_3=p\pmod2\}$. Relative to an anchor of
phase $p$, let $K_c^{(p)}$ integrate $I_p$ with constant contact
coefficient vector $c$. Thus translating this relative kernel
back to an absolute anchor $x$ of parity $p$ always integrates
the original absolute set $I$. Define

\[
P_{F,p}(c)=K_c^{(p)}F_0,\qquad
R_{F,p}(c)=P_{F,p}(c)-K^{(p)}F_0,
\tag{FJ14}
\]

and the first spatial-moment response record

\[
B_{F,p;\alpha i}(c)
=\sum_{z\in I_p}z_i
       \operatorname{Cov}_{K_c^{(p)}}(F_0,N_z^\alpha).
\tag{FJ15}
\]

These are specified analytic retained even records in the carrier
class. In particular all sums in FJ15 are absolutely convergent
in that class. Also

\[
\partial_{c_\alpha}P_{F,p}(c)
=\sum_{z\in I_p}\operatorname{Cov}_{K_c^{(p)}}(F_0,N_z^\alpha).
\tag{FJ16}
\]

Let $c_x=u(ax)$ and $p$ be the parity of $x$. The inhomogeneous
conditional expectation has the paid spatial expansion

\[
\boxed{\quad
K_{a,u}F_x
=\tau_xP_{F,p}(c_x)
 +a\sum_{\alpha,i}\partial_i u^\alpha(ax)
                \tau_xB_{F,p;\alpha i}(c_x)
 +\mathcal T_{a,x},\qquad
\mathfrak C_\gamma(\mathcal T_{a,x})\le C a^2.
\quad}
\tag{FJ17}
\]

The common-envelope form is meant in the last inequality. One
proof is to telescope the contact coefficients in the anchored
series and use
$u^\alpha(a(x+z))=c_x^\alpha+
a z\cdot\nabla u^\alpha(ax)+O(a^2|z|^2)$.
The terms with two coefficient changes are controlled by the
twice-marked series. FJ11--FJ12 pay all offset moments. Equivalently,
interpolate the full site coefficient array from the constant
$c_x$ to the actual profile, use the conditional covariance as
its first derivative and the three-point conditional cumulant as
its second derivative, and apply the same weighted marked-tree
sums. The constant depends on fixed bounds for
$\nabla u,D^2u$; a possible quadratic factor in $\|\nabla u\|$
is included in it. These estimates are uniform even for the
distant sites: the global Lipschitz bound supplies
$|u(a(x+z))-u(ax)|\le Ca|z|$, and the connected series sums that
moment.

Define the exact finite-mesh even mean shift

\[
D_{a,u}^F(h)
=a^2\sum_xh(ax)\mu[(K_{a,u}-K)F_x]
=\Lambda_{a,u}\mathcal E_a^F(h).
\tag{FJ18}
\]

Let its homogeneous and gradient coefficients be

\[
m_F(c)=\tfrac12\sum_{p=0}^1\mu R_{F,p}(c),\qquad
\mathfrak b_{F;\alpha i}(c)
=\tfrac12\sum_{p=0}^1\mu B_{F,p;\alpha i}(c).
\tag{FJ19}
\]

Then the complete divergent and finite deterministic terms are

\[
\boxed{\quad
D_{a,u}^F(h)
=\frac1a\int h(r)m_F(u(r))\,dr
 +\int h(r)\sum_{\alpha,i}
        \mathfrak b_{F;\alpha i}(u(r))
                    \partial_i u^\alpha(r)\,dr
 +O(a).
\quad}
\tag{FJ20}
\]

Indeed, FJ17 has an $O(a^2)$ pointwise remainder, costing $O(a)$
after the $a^2$ lattice sum. A centered fundamental cell of each
checkerboard lattice gives a second-order Riemann-sum error for
smooth rapidly decreasing functions; their first cell moments
vanish. Thus replacing $a^3\sum_{x\in I_p}$ by one half of the
integral costs $O(a^2)$. Even after the leading factor $a^{-1}$,
that error is $O(a)$. No $O(1)$ lattice-sum term has been omitted.

The exact centering FJ18 is used before exponential estimates.
Replacing it afterwards by the two displayed terms in FJ20
changes a centered generating function by $O(a)$ uniformly on
the declared source domain. A bare additive error for the
uncentered transform, which may grow as $e^{C/a}$, is not claimed.

## 6. The complete joint source transformation

The centered retained correction field is

\[
\mathcal R_a^F(u,h)
=a^2\sum_{p=0}^1\sum_{x\in I_p}h(ax)
 \{\tau_xR_{F,p}(u(ax))-\mu R_{F,p}(u(ax))\}.
\tag{FJ21}
\]

It is measurable with respect to the one fixed absolute retained
set $J$. Its original expectation, and its expectation under
every exact $\Lambda_{a,v}$, are zero. Equations FJ9--FJ12 give
a common local-even exponential neighborhood for these fields.
They need not vanish at fixed strength.

Let $Z(c)=1+\lambda_{d_c}/2$ be the analytic magnetic multiplier
of FS22--FS25, with $1/2<Z(c)<3/2$ on the real box, and set
$Z_u(r)=Z(u(r))$. For any fixed finite probe/source family,

\[
\boxed{
\begin{split}
&\Lambda_{a,u}\exp\!\left\{
       \Phi_a(H_z)+\sum_\beta s_\beta
       [\mathcal E_a^{F_\beta}(h_\beta)
                    -D_{a,u}^{F_\beta}(h_\beta)]\right\}\\
&\quad=\mu\exp\!\left\{
       \Phi_a(Z_uH_z)+\sum_\beta s_\beta
       [\mathcal E_a^{F_\beta}(h_\beta)
                    +\mathcal R_a^{F_\beta}(u,h_\beta)]\right\}
       +\rho_a+O(a),\qquad \rho_a\longrightarrow0.
\end{split}}
\tag{FJ22}
\]

The error notation means a bound in absolute value. It is uniform
on the fixed small action box, arbitrary fixed complex magnetic
source compacts, and a sufficiently small complex even-source
neighborhood with the fixed Holder reserve of Section 3. All
fixed mixed source derivatives are included. Fixed action
derivatives are included on smaller analytic parameter boxes.
The modulus $\rho_a$ is the original qualitative odd-matching
modulus; it is never multiplied by a divergent factor.

Here is the nonlinear/source error passage. Augment the original
conditional dependency graph by the finitely many types of local
probe labels. The two-marked tree argument of FS12, expanded
about the product kernel, bounds the conditional source Hessian
uniformly. For $X=\Phi_a(H)+\sum s_\beta\mathcal E_a^{F_\beta}
(h_\beta)$ it gives

\[
\log K_{a,u}e^X-K_{a,u}X
=O_\infty(b_a^2a^{-3}+a)=O_\infty(a),
\qquad
\log Ke^X-KX=O_\infty(a).
\tag{FJ23}
\]

The constants in the fields do not affect these remainders.
The microscopic source coefficients are $b_aH(ax)$ and
$a^2s_\beta h_\beta(ax)$; their squared sums are bounded by the
displayed expression. The conditional analytic domain therefore
contains every fixed source compact at small mesh. The even
source restriction in FJ22 comes from the original retained-law
envelope, not from an artificially small conditional source box.

For the even conditional means, subtract FJ18 first. FJ17 then
leaves

\[
K\mathcal E_a^F(h)+\mathcal R_a^F(u,h)
\tag{FJ24}
\]

up to an exponential-weighted $O(a)$ error: the first-gradient
piece is $a$ times centered FJ7 fields, and the remaining
centered error has carrier cost $O(a^2)$. All are controlled
under the original $\nu$ by FJ9.

There is a useful improvement for the magnetic profile error.
The proof of FS24 can be carried out in its weighted odd
oscillation norm, because support counting adds only polynomial
factors to the connected series. Thus
$m_x^{a,u}-\tau_xm_0^{u(ax)}$ is an odd family with common
oscillation budget $Ca e^{-\gamma|y-x|}$. The original odd
coordinate-oscillation comparison and M0 then give

\[
\left\|b_a\sum_{x\in I}H(ax)
  [m_x^{a,u}-\tau_xm_0^{u(ax)}]\right\|_{L^p(\mu)}
\le C_p a
\tag{FJ25}
\]

and its exponential-weighted version. This uses the source norm,
rather than the weaker pointwise $b_a a^{-2}$ estimate in FS28.
For completeness, the global odd sum has coordinate oscillation
at $y$ bounded by
$C|b_a|a\sum_x|H(ax)|e^{-\gamma|y-x|}$, which is dominated by
$C|b_a|aW(ay)$ with a fixed Schwartz envelope. The original odd
comparison pays exactly that bound.

Apply the parameter-uniform masked odd matching FS26 to the
remaining frozen magnetic correction. Its $L^p$ error goes to
zero; FJ9 and Holder pay the simultaneously present even sources.
The same original conditional-log comparison as in FJ23 then
interchanges the original conditional source mean with the full
original source at $Z_uH$. This proves FJ22. Analytic envelopes
on larger compact sets and Cauchy's formula give the derivative
statements. This argument does not apply an Ising correlation
inequality to $\Lambda_{a,u}$.

The finite compensated law $\mu_{a,u}^{[p_a]}$ of FS14--FS18
satisfies exactly the same formula, with the additional error
$O(\delta_{a,p_a})=O(a^q)$ for any prescribed $q>0$. Insert its
uniform retained density ratio $1+O(\delta_{a,p_a})$ before the
original-state exponential estimate. Total variation alone is
not being used to compare unbounded source exponentials.

If a stronger chosen normalization makes the original budgets
$q_a,v_a$ in FJ9 vanish, the retained correction fields and the
original $a^2$ even fields vanish in this source topology as
well. That is a conditional corollary about this particular
$a^2$ scale. It neither proves such vanishing at an arbitrary
running variance normalization nor identifies a thermal primary.

## 7. The same-parity density and source cocycles

For two small Schwartz profiles $u,v$, put
$\mathcal P_a(u)=\log Ke^{A_a(u)}$, using the anchored analytic
branch. The exact complete-law density is

\[
T_{u\to v}
=\frac{d\Lambda_{a,v}}{d\Lambda_{a,u}}
=\exp\{A_a(v)-A_a(u)-\mathcal P_a(v)+\mathcal P_a(u)\}.
\tag{FJ26}
\]

It is conditionally normalized, and
$T_{u\to v}T_{v\to w}=T_{u\to w}$ exactly. This identity uses
the same integrated set $I$ and the same retained $\nu$ throughout.
It makes no assertion for alternating changes that first alter
the other parity's marginal. Also, the increment contacts need
not be centered under $K_{a,u}$; the complete pressure difference
in FJ26, including any first conditional cumulant, is retained.

The source transformation has the corresponding explicit
composition rule. Define $W_{u,v}=Z_v/Z_u$. In the source domain
of FJ22,

\[
\begin{split}
&\Lambda_{a,v}\exp\!\left\{\Phi_a(H)+\sum_\beta s_\beta
     [\mathcal E_a^{F_\beta}(h_\beta)-D_{a,v}^{F_\beta}(h_\beta)]
                                  \right\}\\
&\quad=\Lambda_{a,u}\exp\!\left\{\Phi_a(W_{u,v}H)
 +\sum_\beta s_\beta\big[
      \mathcal E_a^{F_\beta}(h_\beta)-D_{a,u}^{F_\beta}(h_\beta)
      +\mathcal R_a^{F_\beta}(v,h_\beta)
      -\mathcal R_a^{F_\beta}(u,h_\beta)\big]\right\}
 +o(1).
\end{split}
\tag{FJ27}
\]

Indeed, the extra correction is retained measurable and has the
common FJ9 envelope, so it can be carried through the proof of
FJ22 without a new conditional expansion. Both sides reduce to
the same original-state exponent. The magnetic ratios multiply
and the retained corrections add by differences when composing
three profiles. The scalar centers are the exact FJ18 centers,
or their full two-term FJ20 expansions. The same statement holds
for the finite compensated laws with their individual uniform
density errors. Thus the finite transformation is closed in the
space of magnetic fields and the specified retained even
representatives, without assuming thermal closure.

## 8. Lattice divergences retain a finite scalar gradient

The gradient coefficient keeps track of the choice of local
density representative. For a fixed lattice vector $v$, the
phase-averaged coefficients satisfy

\[
m_{\tau_vF}(c)=m_F(c),\qquad
\mathfrak b_{\tau_vF;\alpha i}(c)
=\mathfrak b_{F;\alpha i}(c)+v_i\partial_{c_\alpha}m_F(c).
\tag{FJ28}
\]

To verify the second identity, translate the covariance in FJ15
by $-v$ and replace its contact anchor $z$ by $z-v$. The offset
is $z_i=(z-v)_i+v_i$; the extra sum is FJ16. A possible swap of
the two anchor phases disappears in the phase average. This
argument also verifies the first identity.

For the exact lattice divergence $F=\tau_vG-G$, it follows that

\[
m_F=0,\qquad
D_{a,u}^F(h)
=\int h(r)\,v\cdot\nabla[m_G(u(r))]\,dr+O(a).
\tag{FJ29}
\]

Its centered fluctuations still vanish. There is an exact
summation identity

\[
\mathcal E_a^F(h)-D_{a,u}^F(h)
=a\{\mathcal E_a^G(g_a)-D_{a,u}^G(g_a)\},
\qquad g_a(r)=\frac{h(r-av)-h(r)}a.
\tag{FJ30}
\]

The $g_a$ form a bounded Schwartz family. FJ22 and its underlying
envelope therefore give $O(a)$ for FJ30 in every fixed $L^p$
and with the allowed joint exponential weights. At the original
law its mean is zero. Under a fixed inhomogeneous contact kernel
its mean need not tend to zero, by FJ29.

This is compatible with the exact constants-plus-divergences
kernel in [ER4][range]. ER concerns a coefficient-$a$ action and
its limiting scalar translation; the present profile-gradient
term is suppressed at that vanishing strength. At fixed strength
the finite gradient is necessary even for a density whose
homogeneous translation sum is algebraically zero. Discarding
the density modulo divergences before retaining that scalar
term would change the finite inhomogeneous experiment.

## 9. An explicit amplitude-one deformation with positive even response

The following two contacts have a conditionally product kernel,
so the example does not depend on an implicit interacting-kernel
construction. Put

\[
S_0=\sum_{|e|=1}\sigma_e,\qquad
J_0=\sigma_{e_1}+\sigma_{-e_1}
                   -\sigma_{e_2}-\sigma_{-e_2},
\]
\[
N_0^{\rm amp}=\frac{\xi_0 S_0}{6q_0},\qquad
N_0^{\rm aniso}=\frac{\xi_0 J_0}{q_0}.
\tag{FJ31}
\]

Both are local, even, and $K$-centered. With homogeneous
coefficients $(r,s)$ the exact conditional mean is

\[
m_0^{r,s}=\tanh\!\left(h_0+
                  \frac{rS_0/6+sJ_0}{q_0}\right).
\tag{FJ32}
\]

The magnetic-amplitude functional sends each translated spin to
one. Differentiating FJ32 therefore gives

\[
\partial_rZ(0,0)=\tfrac12,\qquad
\partial_sZ(0,0)=0.
\tag{FJ33}
\]

The coordinate interchange $1\leftrightarrow2$ preserves the
original law, the retained checkerboard, and $N^{\rm amp}$,
while sending $N^{\rm aniso}$ to its negative. The same symmetry
of the original odd matching coefficient gives
$Z(r,s)=Z(r,-s)$. The analytic implicit-function theorem now
provides a unique small real analytic even function $r=r_*(s)$
such that

\[
r_*(0)=r_*'(0)=0,\qquad r_*(s)=O(s^2),\qquad
\boxed{Z(r_*(s),s)=1.}
\tag{FJ34}
\]

For a small Schwartz scalar profile $s=w(r)$, the profile vector
$u(r)=(r_*(w(r)),w(r))$ is again Schwartz and remains in the
declared box. Its complete magnetic experiment is the original
one, without an additional test-function rescaling, by FJ22.
The same is true for its growing-degree finite compensated law.
At actual bump-variance normalization this is a nonvanishing
magnetic experiment; M0 alone is not used to assert nondegeneracy.

Consider the local anisotropic bond record

\[
G_0=\sigma_0\sigma_{e_1}-\sigma_0\sigma_{e_2}.
\tag{FJ35}
\]

Its formal translation-sum derivative is exactly $J_G=J_0$ of
FJ31. Since $r_*'(0)=0$, the original conditional response and
the Gram identity ER10--ER11 give

\[
\left.\frac d{ds}m_G(r_*(s),s)\right|_{s=0}
=\frac12\sum_x\mu[N_0^{\rm aniso}G_x]
=\frac12\mu[J_0^2]=:\Gamma>0.
\tag{FJ36}
\]

The half factor is the integrated checkerboard density. Positivity
has a direct finite-energy bound. With
$\delta_\beta=(1+e^{12\beta_c})^{-1}$, the four-neighbor pattern
$\sigma_{\pm e_1}=1$, $\sigma_{\pm e_2}=-1$ has probability at
least $\delta_\beta^4$. On it $J_0=4$, so
$\Gamma\ge8\delta_\beta^4>0$. No long-distance critical
inequality enters this lower bound.

Coordinate interchange also makes
$m_G(r_*(s),s)$ odd in $s$, hence

\[
m_G(r_*(s),s)=\Gamma s+O(s^3).
\tag{FJ37}
\]

Thus preserving the complete magnetic amplitude at fixed small
strength leaves an actual order-$a^{-1}$ even mean for this
record. Its centered retained fluctuations are exactly the
ones specified by FJ14 and FJ21; no claim that they are preserved
is needed or made.

There is an especially clean finite scalar example. Take any
nonzero compact smooth $w$, let $s(r)=\varepsilon w(r)$ with
fixed small $\varepsilon$, and keep the amplitude-one curve.
For $F=\tau_vG-G$, FJ29 and FJ37 give

\[
D_{a,u}^F(h)
=\Gamma\varepsilon\int h\,v\cdot\nabla w
       +O(\varepsilon^3)+O(a).
\tag{FJ38}
\]

Choose $v$ and $w$ with $v\cdot\nabla w\not\equiv0$, and
$h=v\cdot\nabla w$. The limiting shift is strictly nonzero for
sufficiently small positive $\varepsilon$. Meanwhile FJ30 makes
the centered divergence field $O(a)$ and FJ34 preserves the
magnetic experiment. Consequently this fixed-strength local
conditional deformation translates a divergence probe by a
specified finite scalar while preserving the magnetic field.
For this single divergence probe its complex source may range
over any fixed compact set: FJ30 multiplies a uniformly controlled
even field by $a$, so its required source lies inside the small
even neighborhood for all sufficiently small meshes.

## 10. Scope and provenance

FS5--FS19 supply the conditional cumulant expansion, fixed-strength
finite compensation, and uniform retained density comparison.
FS22--FS27 and [QM14--QM19][matching] supply the odd amplitude
and parameter-uniform matching. This note adds the connected-
carrier FK inverse budget, its uniform original-even Laplace
consequence, the complete retained even representatives, and the
spatial mean expansion. FJ25 is a stronger source-norm consequence
of the same connected expansion, not an assumption of a new
critical rate.

The exact finite inverse and the original-state exponential
comparison are EA8--EA29c of [even-core Laplace control][laplace].
The broader positive interaction lift discussed in
[finite even perturbations][finite-even] concerns perturbed Gibbs
laws; no such positive interaction lift or comparison of the
changed full law is needed here. The construction uses a linear
inverse of retained observables under the original law.
[Even contact response range][range] supplies the finite Gram
identity used in the explicit anisotropic example. The fixed-
strength mean gradient explains why its constants/divergences
quotient must be accompanied by a scalar term when the profile
has finite nonvanishing strength.

The contacts remain in an explicitly small dictionary-dependent
box, and all kernels retain the same original $\nu$. The
magnetic sector is closed by its established amplitude functional;
the even sector is closed here only by retaining the specified
quasilocal records. No arbitrary thermal matching, changed-
retained-law inequality, raw stress identification, signed
stress/Mobius cancellation, or conformal-limit conclusion follows.
What is now concrete is the full local field redefinition and
scalar centering that any such further identification must use.

[fixed]: fixed-strength-contact-transport.md
[laplace]: even-core-laplace-control.md
[matching]: quasilocal-odd-matching.md
[range]: even-contact-response-range.md
[finite-even]: finite-even-perturbations.md
