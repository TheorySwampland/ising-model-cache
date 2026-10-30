# Reflected current escape and the full grazing-slab budget

Date: 2026-10-29 (America/Los_Angeles). Thirteenth exploration batch,
starting from main@2b532354e5aa6f78bc9cc850e06634421e28062e.
The complete unit entry and problem were read. These are author-level
exploratory derivations, not independently reviewed or formally
certified results. No literature-priority claim is made.

**Fourteenth-batch continuation.** [Plane spectral response](plane-spectral-response.md),
PS2 and PS12--PS16b, identifies the previously unresolved atom:
\(\vartheta(\{1\})=0\) is equivalent to \(\chi(R)=o(R^2)\)
and to \(\sum_{|x|\le R}G(x)^2=o(R)\). The atom's sign remains
unproved. Zero atom supplies the existing local-even field and
trace-deficit consequences. PS24--PS35 gives a signed
\(L^2(\vartheta)\) density for the complete plane response,
fixed-height-shift stability of the row masses, and convergence
of the averaged dipole ratio when the atom is positive. The
atomless averaged response needs its stated spectral endpoint
condition. The pointwise normal-height ratio RB19 remains open.

## 1. Advance and scope

The positive dipole kernel in [DP] has finite, uniformly bounded
mass on every plane parallel to its reflection plane. More precisely,
write \(y=(n,z)\in\mathbb Z\times\mathbb Z^2\), with the first coordinate
denoting the selected direction \(j\), and set

\[
 k(n,z)=\frac{G(n-1,z)-G(n+1,z)}2,\qquad
 S_n=\sum_{z\in\mathbb Z^2}k(n,z),\quad n\ge1.
 \tag{RB1}
\]

There is a finite positive measure \(\vartheta\) on \([0,1]\) such that

\[
 \boxed{
 S_n=\int_{[0,1]}t^{n-1}\,d\vartheta(t),\qquad
 0\le S_{n+1}\le S_n\le C_\nabla/2<\infty.
 }
 \tag{RB2}
\]

Here \(C_\nabla\) is a constant in the original nearest-neighbor
gradient infrared inequality, specified below. The proof combines
the elementary positive transfer matrix with that inequality and
positive lateral averaging. It does not differentiate a pointwise
bound for \(G\).

Consequently, for the enhanced one-spin response of [DP], the
**entire slab** \(0<|y_j-u_j|\le L\), including arbitrarily distant
transverse endpoints, costs

\[
 \boxed{
 |\mathscr B_{R,\mathrm{slab}(L)}^\eta(O;g,f)|
 \le C\frac{L^2}{\chi(R)}
 \le C L^2R^{-4/3}.
 }
 \tag{RB3}
\]

This is stronger geometrically than removing a ball of radius \(L\).
It weakens the still-unproved relative dipole limit to a limit as
the endpoint's **normal height** tends to infinity, uniform in its
transverse coordinates. It does not prove that limit, a full
magnetic-source theorem, or a signed Ward cancellation.

## 2. The dipole is a reflected-current escape weight

Let \(\theta\) reflect the \(j\)-coordinate and let \(B\) be its
site plane. In a symmetric finite free box, Aizenman's folding
identity [A, Theorem D.2 and Eq. (E.2)] gives, for \(x,y\) on
the positive side,

\[
 2K_\Lambda(x,y)
 =G_\Lambda(x,y)\,
   \mathsf P_\Lambda^{\{x,y\}}
   \{x\not\leftrightarrow B
          \text{ in }n+\theta n\},
 \qquad
 K_\Lambda(x,y)=
 \frac{G_\Lambda(x,y)-G_\Lambda(\theta x,y)}2.
 \tag{RB4}
\]

This is one original current paired with its own reflection.
There is no additional independent vacuum current. The identity
is a published input, not a new result of this unit.
Coincident source occurrences are parity reduced, so \(x=y\)
means a sourceless current.

For fixed \(x,y\), define \(q(x,y)\) as the limit of the finite-box
probability in RB4. That limit exists directly from its spin
correlation ratio and \(G(y-x)>0\). Thus

\[
 2K(x,y)=G(y-x)q(x,y),\qquad
 2k(n,z)=G(n-1,z)q(e_j,(n,z)).
 \tag{RB5}
\]

This convention suffices below and avoids exchanging a local
current limit with an unbounded connection event. In particular,
RB2 proves the integrated escape estimate

\[
 \sum_{z\in\mathbb Z^2}
 G(n-1,z)\,q(e_j,(n,z))=2S_n\le C_\nabla.
 \tag{RB6}
\]

No pointwise decay rate for \(q\) follows from this estimate.
An ordinary rooted-current error controlled relative to \(G\)
still need not be controlled relative to \(Gq=2k\).

There is also an exact finite-volume boundary interpretation.
Conditional on \(\sigma_B\), the two open half-boxes are
independent reflected copies with the boundary fields induced
by those plane spins. If \(\mu_{\Lambda,+}^{\sigma_B}\) denotes
that conditional law, then

\[
 K_\Lambda(x,y)
 =\frac12\,
 \mathbb E_{\mu_\Lambda}
 \operatorname{Cov}_{\mu_{\Lambda,+}^{\sigma_B}}
                 (\sigma_x,\sigma_y).
 \tag{RB7}
\]

Indeed the cross-plane correlation is the average of the product
of the two conditional means, whereas the same-side correlation
contains that product plus the conditional covariance. The boundary
in RB7 is random and can have both signs. This identity does not
replace it by the free half-space state.

## 3. Positive transfer in the normal coordinate

First use a finite transverse box \(Q\subset\mathbb Z^2\), free
boundary in its transverse directions, and an infinite cylinder
\(\mathbb Z\times Q\). Let \(s,s'\in\{-1,1\}^Q\) be two layers and
let \(H_Q(s)\) be the sum of \(s_zs_w\) over transverse nearest-neighbor
edges. The layer transfer matrix is

\[
 T_Q(s,s')=
 \exp\left\{\frac{\beta_c}2H_Q(s)
       +\beta_c\sum_{z\in Q}s_zs'_z
       +\frac{\beta_c}2H_Q(s')\right\}.
 \tag{RB8}
\]

It is the diagonal conjugate of a tensor product of the matrices
\(\bigl(\begin{smallmatrix}e^{\beta_c}&e^{-\beta_c}\\
e^{-\beta_c}&e^{\beta_c}\end{smallmatrix}\bigr)\).
Both eigenvalues of each factor are strictly positive. Therefore
\(T_Q\) is positive definite. If \(\lambda_Q\) is its largest
eigenvalue and \(\psi_Q\) its normalized positive eigenvector, then
\(P_Q=T_Q/\lambda_Q\) has spectrum in \((0,1]\).

For a real finite layer weight \(w\), define
\(X_n(w)=\sum_z w(z)\sigma_{(n,z)}\). The cylinder two-point
function has the spectral representation

\[
 \mu_Q[X_0(w)X_n(w)]
 =\langle X(w)\psi_Q,P_Q^nX(w)\psi_Q\rangle
 =\int_{[0,1]}t^n\,d\rho_{Q,w}(t),\qquad n\ge0.
 \tag{RB9}
\]

This is ordinary finite-dimensional spectral theory. Taking first
the longitudinal free-volume limit yields the cylinder law in RB9.
Exhausting the transverse boxes then gives the original free state:
the even spin correlations increase to their free-volume limits
by GKS, and the odd correlations are zero. For each fixed \(w\),
\(\rho_{Q,w}([0,1])\le\|w\|_1^2\). Compactness therefore gives a
finite positive limiting measure \(\rho_w\), with

\[
 C_w(n):=\mu[X_0(w)X_n(w)]
 =\int_{[0,1]}t^n\,d\rho_w(t),\qquad n\ge0.
 \tag{RB10}
\]

This passage concerns finitely supported spin observables and
bounded spectral moments. It requires no rate of mixing in a
growing cylinder.

## 4. Lateral averaging and the gradient infrared estimate

Let \(Q_m=[-m,m]^2\cap\mathbb Z^2\) and
\(w_m=|Q_m|^{-1/2}\mathbf1_{Q_m}\). Its autocorrelation is

\[
 a_m(z)=\sum_xw_m(x)w_m(x+z)
       =\prod_{i=1}^2
           \left(1-\frac{|z_i|}{2m+1}\right)_+.
 \tag{RB11}
\]

For every fixed \(z\), \(a_m(z)\uparrow1\). Translation invariance
and RB10 give

\[
 \begin{split}
 S_{n,m}
 &:=
 \frac{C_{w_m}(n-1)-C_{w_m}(n+1)}2\\
 &=\sum_z a_m(z)k(n,z)
   =\int_{[0,1]}t^{n-1}\frac{1-t^2}{2}\,d\rho_{w_m}(t).
 \end{split}
 \tag{RB12}
\]

The positivity \(k(n,z)\ge0\) is DP9. The last expression proves
\(0\le S_{n+1,m}\le S_{n,m}\le S_{1,m}\).

Use the standard quadratic-form gradient infrared inequality
for the original nearest-neighbor Ising model:

\[
 \mu\left[
  \left(\sum_{e=(x_e,y_e)}h_e
                    (\sigma_{x_e}-\sigma_{y_e})\right)^2
       \right]
 \le C_\nabla\sum_e h_e^2
 \tag{RB13}
\]

for finitely supported real oriented-edge coefficients. This is
the gradient form of Gaussian domination [FSS, Section 2,
Theorems 2.1--2.3]. It holds first in periodic boxes; critical
uniqueness [ADCS] identifies their limit with the prescribed free
state. The finite constant is all that is needed here. This
quadratic-form input is stronger in its use of signs than a
pointwise estimate \(G(x)\le C/(1+|x|)\).

Now

\[
 S_{1,m}
 =\mu\left[\left(\frac{X_1(w_m)-X_{-1}(w_m)}2\right)^2\right].
 \tag{RB14}
\]

Represent each difference \(\sigma_{(1,z)}-\sigma_{(-1,z)}\)
by its two adjacent normal bonds. The coefficient on each is
\(w_m(z)/2\), so their squared coefficient sum is \(1/2\).
RB13 proves \(S_{1,m}\le C_\nabla/2\), uniformly in \(m\).

By monotone convergence in RB12, \(S_{n,m}\uparrow S_n\).
This proves the finite bound and monotonicity in RB2. Moreover
the measures
\(d\vartheta_m=(1-t^2)d\rho_{w_m}(t)/2\) have bounded mass.
A weakly convergent subsequence has a limit \(\vartheta\);
all polynomial moments converge to \(S_n\), proving the
representation in RB2. In particular the sequence is completely
monotone:

\[
 (-1)^r\Delta^r S_n
 =\int t^{n-1}(1-t)^r\,d\vartheta(t)\ge0,\qquad r\ge0.
 \tag{RB15}
\]

An atom of \(\vartheta\) at \(1\) has not been excluded.
Although every \(\vartheta_m\) vanishes at that point, the
unbounded masses of \(\rho_{w_m}\) can concentrate nearby.
Thus \(S_n\to\vartheta(\{1\})\) is proved, but \(S_n\to0\)
is not. This distinction matters if a later argument needs a
strict improvement over Gaussian susceptibility growth.

The inherited critical susceptibility divergence and DP33 also
give the exact extended-value identity

\[
 2\sum_{n\ge1}nS_n=\sum_{x\in\mathbb Z^3}G(x)=\infty,
 \qquad
 \int_{[0,1]}\frac{d\vartheta(t)}{(1-t)^2}=\infty.
 \tag{RB16}
\]

This is compatible with RB2 and does not decide whether the
measure has an atom at \(1\).

## 5. Removing all endpoints of small normal height

Let \(O\) be any fixed reflection-odd local polynomial as in DP1;
the actual vector \(\mathcal A_j\) is included. Use DP18--DP19:

\[
 \mathscr B_R^\eta(O;g,f)
 =Rb_R^2\sum_{u,y}\eta_{R,u}g(u/R)f(y/R)
                          \mu(O_u\sigma_y),\qquad
 |\eta_{R,u}|\le1,\qquad
 b_R^2R^3\chi(R)\le C_M.
 \tag{RB17}
\]

Restrict the sum to \(0<|y_j-u_j|\le L\), with no restriction
on the other coordinates. Reflection around \(u\) turns the
inner sum into

\[
 \sum_{n=1}^{L}\sum_{z\in\mathbb Z^2}
 \left[
 f\left(\frac{u+(n,z)}R\right)
 -f\left(\frac{u+(-n,z)}R\right)
 \right]\mu(O\sigma_{(n,z)}).
 \tag{RB18}
\]

The test difference is at most \(2n\|\partial_j f\|_\infty/R\).
DP1 and RB2 therefore bound the absolute value of RB18 by
\(C R^{-1}\sum_{n\le L}nS_n\le CL^2/R\), uniformly in \(u\).
Since \(\sum_u|g(u/R)|\le C_gR^3\), this proves RB3.
All sums are justified by this absolute bound after reflection.
The plane itself contributes zero by reflection oddness.

For \(L=\lfloor R^\gamma\rfloor\), \(0<\gamma<2/3\),
the slab error is \(O(R^{2\gamma-4/3})\). In particular,
\(L=\lfloor R^{1/2}\rfloor\) costs \(O(R^{-1/3})\).
The estimates are uniform for bounded masks and fixed bounded
sets of the displayed test norms. No transverse cutoff or
assumption about grazing directions is needed.

## 6. A weaker sufficient dipole limit

DP1 makes \(\rho_O(y)=\mu(O\sigma_y)/k_j(y)\) bounded on
\(y_j>0\). Replace the all-direction condition DP27 by

\[
 \boxed{
 \epsilon_O^\perp(L):=
 \sup_{y_j>L}|\rho_O(y)-d_O|\longrightarrow0.
 }
 \tag{RB19}
\]

This requires convergence uniformly in the transverse location
as normal height increases. It imposes no convergence on a
sequence with bounded positive height and transverse coordinate
tending to infinity. DP27 implies RB19; the converse is not
used or asserted.

Outside the slab, apply the positive-kernel summation estimate
DP23 to the multiplier \(\rho_O-d_O\), bounded there by
\(\epsilon_O^\perp(L)\). Inside, apply RB3 to
\(O-d_OD_j\sigma_0\). This gives

\[
 \left|
 \mathscr B_R^\eta(O;g,f)
 -d_O\mathscr B_R^\eta(D_j\sigma_0;g,f)
 \right|
 \le C\left\{\epsilon_O^\perp(L)+\frac{L^2}{\chi(R)}\right\}.
 \tag{RB20}
\]

Taking \(R\to\infty\) and then \(L\to\infty\) proves the
one-spin descendant relation under RB19. Equivalently one
may take any fixed \(L=R^\gamma\), \(0<\gamma<2/3\).
The qualitative error is never multiplied by \(R\).
For the checkerboard mask \(I\), the already established
exact reindexing and unamplified parity matching give

\[
 \mathscr B_R^I(O;g,f)
 =-\frac{d_O}{2}
    \mu[\Phi_R(\partial_jg)\Phi_R(f)]+o(1).
 \tag{RB21}
\]

The factor \(1/2\) is the checkerboard density, not an
additional normal-direction approximation.

RB19 remains unproved for the actual vector. The current
escape weight RB5 and the positive marked disagreement
experiment DP31 identify two relevant representations, but
ordinary local IIC convergence alone supplies neither their
relative normalization nor their normal-height limit.
The limited reflection-even source extension is treated
separately in [FH]; no arbitrary-source conclusion follows
from the present plane-row argument.

## Inputs and provenance

- [DP], DP1, DP18--DP25 and DP29--DP33: positive dipole
  domination, M0, exact test reindexing, and the one-spin
  normalization. RB3 and RB19--RB21 strengthen the geometry
  of that estimate without changing its source scope.
- [A]: Michael Aizenman, *Geometric analysis of Ising models,
  part III*, arXiv:2509.02850v3, Appendices D--E. Only its
  reflected single-current identity is imported here.
- [FSS]: Jürg Fröhlich, Barry Simon and Thomas Spencer,
  *Infrared bounds, phase transitions and continuous symmetry
  breaking*, Commun. Math. Phys. 50 (1976), Section 2.
  The gradient Gaussian-domination inequality is a published
  input. The finite-cylinder and lateral-moment calculation
  above records how it is used.
- [ADCS]: Michael Aizenman, Hugo Duminil-Copin and Vladas
  Sidoravicius, *Random currents and continuity of Ising
  model's spontaneous magnetization*, Commun. Math. Phys.
  334 (2015), 719--742. Vanishing critical magnetization
  gives uniqueness and identifies the periodic/free
  infinite-volume state used in RB13.

[DP]: rooted-dipole-response.md
[FH]: folded-source-hierarchy.md
[A]: https://arxiv.org/html/2509.02850v3
[FSS]: https://math.caltech.edu/SimonPapers/65.pdf
[ADCS]: https://arxiv.org/abs/1311.1937

## Fifteenth-batch continuation: long cylinders and transverse screening

[Transverse spectral transport](transverse-spectral-transport.md),
TS3--TS15, adds the positive transverse spectral family, its
off-zero-momentum screening, and the pointwise estimate
\(k(n,z)\le k(n,0)\le Cn^{-2}\). An entire normal cylinder
of transverse radius \(L\), with no normal-height cutoff,
therefore costs
\(CL^2[1+\log(R/L)]/\chi(R)\) in the enhanced one-spin pairing.
Together with RB3's slab, this permits TS16's weaker sufficient
ratio hypothesis: convergence only when both normal height and
transverse distance tend to infinity. That hypothesis remains
unproved for the actual vector.

TS19--TS28 gives complex response densities at every transverse
momentum and a distinct uniform small-momentum endpoint
condition that pays all Schwartz transverse profiles. Neither
that endpoint condition nor the zero-momentum atom's sign is
settled. Screening away from zero momentum does not remove the
remaining zero-momentum question, and these one-spin estimates
do not imply complete magnetic-source control or Ward cancellation.
