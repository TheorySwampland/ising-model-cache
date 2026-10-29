# The complete finite local range of even contact-source translations

Date: 2026-10-28 (America/Los_Angeles). Ninth exploration batch,
starting from `main@cda7b232ea2e2dd6aaf430f2127e4e5f292209d8`;
the preceding own-unit publication is
`408db7da56a9264e8730ca37e3ccd45bbb1349ca`.
The complete unit entry and repository guide were reread. These are
author-level exploratory derivations, without independent certification
or a literature-priority claim.

**Tenth-batch continuation.** [Fixed-strength joint sources](fixed-strength-joint-sources.md),
FJ28--FJ38, records the scalar profile-gradient term attached to a
lattice-divergence representative at nonvanishing contact strength.
An explicit amplitude-one anisotropic curve has a positive even
response and a finite deterministic divergence shift. The coefficient-$a$
translation quotient proved here remains unchanged; its fixed-strength
use must keep that additional centering term.

## 1. Result and its limited implication for stress

The preceding [compensated-action construction][compensation] can
translate the three full oriented bond-energy fields while preserving
their joint magnetic source experiment. Here the finite-dimensional
range of that mechanism is determined for **every fixed finite family
of bounded local even records**.

The only linear relations that obstruct arbitrary prescribed
translations are exact constants and finite lattice differences. A
canonical contact for each probe gives a symmetric Gram response matrix.
Its kernel is exactly that algebraic relation space, independently of
the critical long-distance correlations. Finite energy gives a
quantitative lower bound on the quotient. Thus no search over an
unspecified contact dictionary is necessary for this response problem.

The result concerns deterministic translations of the centered
coefficient-$a^2$ fields under specified coefficient-$a$ changes of the
law. Their connected joint cumulants of order at least two are unchanged
in the limiting source comparison. It neither identifies a new thermal
scaling field nor shows that these altered laws solve the original
fixed-model problem. In particular, a raw order-one microscopic stress
deformation is a different scale and still requires its own analysis.

## 2. Original law and the finite translation derivative

Use the original zero-field critical nearest-neighbor free state $\mu$.
For the algebraic statements, any translation-invariant Gibbs state at
a finite nearest-neighbor coupling has the same conclusions. Write

\[
m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\quad
q_x=1-m_x^2\ge q_*:=\operatorname{sech}^2(6\beta_c),\quad
\xi_x=\sigma_x-m_x.
\tag{ER1}
\]

Let $(\tau_yF)(\sigma)=F((\sigma_{y+z})_z)$, and let $\partial_x$
be the half-difference in $\sigma_x$. For a fixed bounded local record
$F$, define the finite sum

\[
J_F:=\sum_{y\in\mathbb Z^3}\partial_0(\tau_yF).
\tag{ER2}
\]

Only translates whose support contains the origin contribute. In
particular, $J_F$ is a bounded local function independent of $\sigma_0$.
For even $F$, it is odd. The operator $J$ is linear and satisfies

\[
J_{\tau_vF}=J_F,\qquad J_c=0.
\tag{ER3}
\]

This is the derivative at one site of the formal translation sum of
the density. No infinite random sum is introduced in its definition.

### An exact algebraic kernel

Let $\mathcal D$ be the space of finite sums of lattice differences
$\tau_vG-G$, with fixed local $G$. Equivalently, one may use only the
three coordinate steps and enlarge the finitely many supports. Then

\[
\boxed{\quad J_F=0
\quad\Longleftrightarrow\quad F\in\mathbb R+\mathcal D.\quad}
\tag{ER4}
\]

The equality is an identity of local functions, not an almost-sure
statement under a selected law. In the even sector all $G$ may be chosen
even. Constants here cause no difficulty for centered fields: by
translation invariance, if $F=c+D$, then $\mu F=c$.

**Proof by finite Walsh expansion.** Write

\[
F=\sum_{S\subset\Lambda}\widehat F(S)\sigma_S,
\qquad \sigma_S=\prod_{x\in S}\sigma_x.
\tag{ER5}
\]

Choose one representative $Q$ for each translation orbit of nonempty
finite sets appearing in this expansion. Define its total coefficient

\[
a_Q(F)=\sum_{t:\,Q+t\subset\Lambda}\widehat F(Q+t),
\tag{ER6}
\]

where absent Walsh coefficients are zero. Translation invariance of
$J$ gives

\[
J_F=\sum_Q a_Q(F)
          \sum_{v\in Q}\sigma_{(Q-v)\setminus\{0\}}.
\tag{ER7}
\]

All the rooted monomials displayed in (ER7) are distinct. Indeed,
equality of two supports after removal of the origin implies equality
after adjoining the origin, hence that the original shapes are
translates. Within one shape, equality for roots $v,w$ would make a
nonempty finite set invariant under translation by $v-w$, so $v=w$.
Consequently $J_F=0$ if and only if every $a_Q(F)$ is zero.

For the reverse representation, the identity

\[
F=\widehat F(\varnothing)
 +\sum_Qa_Q(F)\sigma_Q
 +\sum_{Q,t}\widehat F(Q+t)(\tau_t\sigma_Q-\sigma_Q)
\tag{ER8}
\]

is exact. Thus zero orbit coefficients give a finite sum of differences.
Conversely each such difference is annihilated by (ER3). A finite
coordinate path from $0$ to $t$ telescopes each difference into
coordinate-step differences. Evenness restricts all nonconstant shapes
to even cardinality and preserves the parity of these primitives. ∎

Equation (ER4) is a finite algebraic statement. It is different from
the finite-contact quotient in [contact representatives][representatives]:
contacts will be **test directions** in the pairing below, not records
declared to vanish in that quotient.

## 3. Canonical even contacts and their response matrix

Fix $I=\{x:x_1+x_2+x_3\text{ is even}\}$ and
$K=\mu[\,\cdot\mid\sigma_{I^c}]$. For every even local probe $F$, put

\[
N_F=\frac{\xi_0}{q_0}J_F.
\tag{ER9}
\]

This is bounded, local, and spin-flip even. It is a valid $K$-centered
contact. Although $J_F$ may depend on other spins in $I$, it does not
depend on $\sigma_0$. Conditional on the retained spins, those other
integrated spins are independent of $\xi_0$, while $q_0$ is retained
measurable. Hence $KN_F=0$ exactly. Disjoint contact supports are not
needed.

For any other local probe $H$, the original one-site Boolean identity
gives

\[
\mu[N_F\tau_yH]
=\mu[J_F\partial_0(\tau_yH)].
\tag{ER10}
\]

The right side vanishes unless the support of $\tau_yH$ contains $0$.
Thus the complete spatial response sum is finite, and

\[
\boxed{\quad
\sum_y\mu[N_F\tau_yH]=\mu[J_FJ_H].\quad}
\tag{ER11}
\]

For a finite family $F^1,\ldots,F^d$ of even probes, write

\[
\Gamma_{\alpha\beta}:=\mu[J_{F^\alpha}J_{F^\beta}].
\tag{ER12}
\]

This is a positive semidefinite symmetric matrix. Its null space is

\[
\ker\Gamma
=\left\{c\in\mathbb R^d:
          \sum_\alpha c_\alpha F^\alpha\in\mathbb R+\mathcal D\right\}.
\tag{ER13}
\]

To justify the implication from zero norm to the algebraic identity,
every finite spin configuration has positive probability under $\mu$.
The next estimate makes that step quantitative.

### A finite-energy lower bound on the quotient

Let $S$ contain the supports of all $J_{F^\alpha}$ and let $m=|S|$.
Set $p_*=(1+e^{12\beta_c})^{-1}$. Every specified pattern on $S$ has
probability at least $p_*^m$: expose its spins one at a time and use
the one-site bound, which persists after averaging unobserved spins.
Let $\mathbb E_0$ denote independent uniform spins on $S$. Then

\[
\mu[J_F^2]\ge(2p_*)^m\mathbb E_0[J_F^2]
=(2p_*)^m\sum_Q|Q|\,a_Q(F)^2.
\tag{ER14}
\]

The last equality follows from the distinct rooted monomials in (ER7).
For the matrix $A$ with entries
$A_{Q\alpha}=\sqrt{|Q|}\,a_Q(F^\alpha)$, this gives

\[
\boxed{\quad \Gamma\succeq(2p_*)^m A^{\mathsf T}A.\quad}
\tag{ER15}
\]

All quantities on the right are finite and explicit from the local
Walsh coefficients. In particular, independent probe classes modulo
constants and differences give an invertible $\Gamma$, with
$\|\Gamma^{-1}\|\le(2p_*)^{-m}/\lambda_{\min}(A^{\mathsf T}A)$.
This is a coarse fixed-support bound, not a support-uniform inverse
for a growing family of operators.

### Completeness among local contact directions

For any fixed bounded $K$-centered local contact $N$, define

\[
c_N(F)=\sum_y\mu[N\tau_yF].
\tag{ER16}
\]

The sum is finite. Conditional on the retained spins, $N$ and
$\tau_yF$ depend on disjoint integrated-spin sets for sufficiently
large $|y|$, so their conditional product mean is zero. Telescoping
therefore shows that $c_N$ annihilates constants and $\mathcal D$.
Conversely, if $F$ is outside that space, (ER11) and (ER14) give
$c_{N_F}(F)>0$. Thus

\[
\boxed{\quad
c_N(F)=0\text{ for every fixed local }K\text{-centered }N
\quad\Longleftrightarrow\quad F\in\mathbb R+\mathcal D.
\quad}
\tag{ER17}
\]

The same conclusion holds if the test class is restricted to the
one-site contacts (ER9). This does not classify which local records
have small critical covariance. It classifies a finite-range contact
response pairing.

## 4. Exact finite-mesh shifts of the complete source experiment

Return to the original critical normalization under M0, with the
already adopted bound $b_a\le C_Ma^{13/6}$. Set

\[
\Phi_a(f)=b_a\sum_xf(ax)\sigma_x,\qquad
\mathcal E_a^F(h)=a^2\sum_yh(ay)(F_y-\mu F).
\tag{ER18}
\]

Use fixed Schwartz profiles and the joint complex source domain of
[CC4--CC5][compensation]: arbitrary fixed magnetic source balls and
a sufficiently small common neighborhood for the fixed local-even
probes, with the required Hölder reserve.

Given real Schwartz profiles $v_1,\ldots,v_d$, define

\[
A_a=a\sum_{x\in I,\alpha}v_\alpha(ax)(N_{F^\alpha})_x,
\qquad
S_{a,3}=A_a-\tfrac12\kappa_2^K(A_a)-\tfrac16\kappa_3^K(A_a),
\quad d\mu_a^v\propto e^{S_{a,3}}d\mu.
\tag{ER19}
\]

This has fixed finite contact support and an explicitly defined local
compensation. All contacts are even. Their magnetic covariance shifts
vanish by spin-flip symmetry. Their exact even shifts are

\[
\begin{split}
D_{a,\beta}(v,h)
&:=\mu[A_a\mathcal E_a^{F^\beta}(h)]\\
&=a^3\sum_{x\in I,\alpha,y}v_\alpha(ax)h(a(x+y))
                      \mu[N_{F^\alpha}\tau_yF^\beta].
\end{split}
\tag{ER20}
\]

The offsets $y$ are in a fixed finite set. A first-order profile
estimate and the half-lattice Riemann sum therefore give

\[
D_{a,\beta}(v,h)
=\frac12\int h(r)(\Gamma v(r))_\beta\,dr+O(a).
\tag{ER21}
\]

The error is uniform over bounded Schwartz seminorm families. In
particular the full spatial translate sum in (ER11), not a selected
set of incident bonds or anchors, is the response matrix.

For any fixed joint source
$X_a=\sum_jz_j\Phi_a(f_j)+\sum_\beta s_\beta
\mathcal E_a^{F^\beta}(h_\beta)$, CC18 now gives

\[
\boxed{\quad
\mu_a^v\exp\!\left{X_a-
  \sum_\beta s_\beta D_{a,\beta}(v,h_\beta)\right\}
=\mu e^{X_a}+O(a).
\quad}
\tag{ER22}
\]

Every fixed joint source derivative is included. Other fixed local-even
probes may be added to the experiment; their shifts are given by the
same formula with $J_H$ in (ER11). This is an application of the paid
complete-source theorem, not an inference from the full-law total
variation estimate alone.

### Arbitrary translations on the exact quotient

If the probe classes are independent, for a prescribed real Schwartz
vector $\psi$ set

\[
v=2\Gamma^{-1}\psi.
\tag{ER23}
\]

Then $D_{a,\beta}=\int h\psi_\beta+O(a)$, and (ER22) becomes

\[
\mu_a^v\exp\!\left{
\sum_jz_j\Phi_a(f_j)+
\sum_\beta s_\beta\left(\mathcal E_a^{F^\beta}(h_\beta)
                              -\int h_\beta\psi_\beta\right)
\right\}
=\mu e^{X_a}+O(a).
\tag{ER24}
\]

For a redundant family, the exact possible range is
$\operatorname{ran}\Gamma=(\ker A)^{\perp}$. Any Schwartz $\psi$
with values in that fixed subspace is obtained by the inverse on the
quotient, or by $v=2\Gamma^+\psi$ with the usual pseudoinverse. Every
local contact response annihilates $\ker A$ by (ER17), proving
necessity as well as sufficiency for these contact-induced shifts.

The finite-energy bound controls the fixed inverse. It does not prove
uniformly bounded profiles for a growing dictionary with nearly
dependent quotient classes.

## 5. Why lattice differences do not contribute at this scale

For $F=\tau_vG-G$, translation invariance gives $\mu F=0$, and the
exact profile reindexing is

\[
\mathcal E_a^F(h)
=a^2\sum_x\{h(a(x-v))-h(ax)\}(G_x-\mu G).
\tag{ER25}
\]

If $G$ is even, the difference divided by $a$ lies in a bounded
Schwartz family. The original local-even second-moment bound gives
$\|\mathcal E_a^F(h)\|_p=O(a)$ for every fixed finite $p$, with
the corresponding original source-pairing estimates. Finite sums
of differences have the same conclusion. Equation (ER22), enlarged
to include the finitely many $G$, gives the compatible assertion
under the compensated law. The covariance shifts of $G$ are bounded,
and the extra profile difference still contributes a factor $a$.

Thus the algebraic null space in (ER17) agrees with a paid
source-scale null space for these specific exact differences.
The converse statement that every vanishing critical field must be
a lattice difference is **not** asserted. Many other local records
may have a vanishing $a^2$ field in the original law, yet have a
nonzero contact response after the enhanced coefficient used here.

## 6. A sharp form of the enhanced thermal contact issue

The contact field

\[
\mathcal E_{a,I}^{N_F}(w)=a^2\sum_{x\in I}w(ax)(N_F)_x
\tag{ER26}
\]

has original variance $O(a)$. For instance, separated contact supports
have zero covariance by conditional centering and independence of the
integrated spins; bounded local support then gives the summable
finite-range covariance bound directly. Its unenhanced field therefore
vanishes in $L^2$.

Nevertheless, its enhanced response is exactly

\[
\mu\!\left[(a^{-1}\mathcal E_{a,I}^{N_F}(w))
                    \mathcal E_a^H(h)\right]
\longrightarrow\frac12\mu[J_FJ_H]\int wh.
\tag{ER27}
\]

For $H=F$ outside $\mathbb R+\mathcal D$ this limit is strictly
positive when $w=h\not\equiv0$. The lower bound in (ER14) applies.
The contact's vanishing unenhanced field thus cannot justify deleting
it from this enhanced thermal response. This extends the explicit
quadratic-contact example PC29 of [surface contact bounds][budget]
to every nontrivial finite local even density class.

The implication is precise: a finite dictionary of local-even probes
admits an enhanced contact that tests each nonzero quotient direction.
It does not say that every derivative-enhanced contact has a nonzero
response, or that an enhanced contact can be exponentiated without the
compensation and source-domain conditions of Section 4.

## 7. Examples and relation to the preceding bond construction

For the three bond densities $F^j=\sigma_0\sigma_{e_j}$,

\[
J_{F^j}=\sigma_{e_j}+\sigma_{-e_j},\qquad
N_{F^j}=\frac{\xi_0}{q_0}
                 (\sigma_{e_j}+\sigma_{-e_j}),
\qquad \Gamma=2B,
\tag{ER28}
\]

where $B$ is the full-bond matrix in CC29--CC30. The current contacts
sum the two endpoint-oriented choices. They recover the same full
translation range with a symmetric canonical Gram normalization.
Conditional independence of the six neighbor spins gives the sharper
bound $\Gamma\succeq2q_*\mathrm{Id}$ in this example.

For a plaquette density
$F=\sigma_0\sigma_{e_1}\sigma_{e_2}\sigma_{e_1+e_2}$, $J_F$
is the sum of the four rooted three-spin monomials. It lies in a
different translation orbit class from all bond densities. Hence the
three bonds together with this plaquette have a strictly positive
four-by-four Gram response matrix, without a critical correlation
calculation. Their four deterministic coefficient-$a^2$ source shifts
can be prescribed simultaneously. This does not imply four relevant
continuum fields.

By contrast, $F=\sigma_0\sigma_{e_1}-\sigma_{e_2}\sigma_{e_1+e_2}$
is one exact translation difference. Its two Walsh coefficients have
the same translation orbit and cancel in (ER6), so $J_F=0$ and every
local contact response sum vanishes. Its $a^2$ field has the profile
derivative estimate (ER25).

The algebraic criterion also applies to odd local records, but the
source conclusion in Section 4 used even contacts and the even-field
normalization. In [the stress-vector chain defect][vector], a specific
odd vector has an explicit nonzero orbit coefficient, obstructing a
pure lattice-difference representation. That calculation does not
follow merely from zero scalar magnetic amplitude, and a further
contact-plus-difference cancellation remains a different question.

## 8. Remaining distinctions

The new result determines a source-translation range and an enhanced
contact pairing at fixed local support. It uses the exact original
Boolean identity and the already paid CC source theorem. The finite
Walsh kernel and the quantitative Gram lower bound are supplied here.
It assumes no source-tilted ferromagnetic inequality, no critical
power law for even fields, and no uniform inverse over all operators.

The [fixed-strength continuation][strength] separately treats a small
order-one microscopic contact strength with growing compensation
degree. Such a deformation can change the magnetic field amplitude;
its source comparison is not (ER24) with $a$ removed. This distinction
is needed before using contact changes in a stress construction.

For the original problem, deterministic shifts under auxiliary
compensated laws cannot select the original thermal or stress
normalization. The signed retained stress, the nonlinear vector
response, the fixed pure power and the full conformal-limit
quantifiers remain open.

[compensation]: compensated-contact-actions.md
[representatives]: contact-representatives.md
[budget]: surface-poisson-contact-bounds.md
[vector]: stress-vector-chain-defect.md
[strength]: fixed-strength-contact-transport.md
