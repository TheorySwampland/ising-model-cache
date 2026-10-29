# Local compensation of mixed contact actions and bond-source normalization

Date: 2026-10-28 (America/Los_Angeles). Eighth exploration batch,
starting from `main@534333a2609094e7afb9df3a50a9d7817a4a6dd9`;
the preceding own-unit commit is
`d2b01c344bc5b29269ca702f402468db5e27ae32`.
The complete [ENTRY.md](../ENTRY.md) and repository guide were read.
These are author-level exploratory derivations, without independent
review, formal certification, or a literature-priority claim.

**Ninth-batch continuation.** [Fixed-strength contact transport](fixed-strength-contact-transport.md)
allows a small fixed microscopic strength by taking compensation degree
$O(\log(1/a))$, with a uniform exponential interaction norm and any prescribed
polynomial full-law accuracy. Even contacts then have a paid analytic magnetic
amplitude map, which can be nontrivial. This extends the vanishing-strength
construction below without claiming fixed-strength magnetic invisibility.
[Even contact-response range](even-contact-response-range.md) determines the
complete fixed-local range of the coefficient-$a$ scalar translations by an
explicit positive Gram matrix modulo constants and lattice differences.


## 1. What the compensation changes

The preceding [nonlinear contact note][nonlinear] identified an actual
obstruction to combining odd and even spin-flip contacts: their
conditional quadratic cross-cumulant produces an odd retained action
at coefficient $a^2$. Its explicit example is not tight in the
original critical state. This note removes that action by a specified
local counterterm. Compensating the complete conditional cumulant
polynomial through degree three gives a stronger result: the entire
modified Gibbs law is within $O(a)$ total variation and $O(a^2)$
relative entropy, in both directions, of the exactly normalized
conditional contact kernel. Degree $p\ge3$ improves these bounds to
$O(a^{p-2})$ and $O(a^{2p-4})$.

Under ordinary M0, these laws transport the complete joint
magnetic/local-even source experiment after an explicit deterministic
source translation. A concrete even contact prescribes arbitrary
finite translations of the three oriented bond-energy fields, including
their trace and diagonal anisotropy combinations, while leaving the
magnetic experiment unchanged up to $O(a)$. No target-power hypothesis
is needed for this compensated comparison.

The action coefficient is still $a$. An order-one microscopic bond or
metric deformation defining raw stress lies outside this theorem.
Finite contact compensation alone does not construct a stress
generating functional, identify its normalization, establish a Ward
identity, or prove conformal invariance.

The two lattice parities have different roles throughout: contacts
are centered for the conditional law on one parity, and all their
counterterms are functions of the other parity. Arbitrary **spin-flip**
parities may be combined. No simultaneous action on both lattice
parities or control of such a changed marginal is asserted.

## 2. Exact model, sources, and inherited inputs

Let $\mu$ be the original zero-field critical free nearest-neighbor
Ising state on $\mathbb Z^3$. Set

\[
I=\{x:x_1+x_2+x_3\text{ is even}\},\qquad
K=\mu[\,\cdot\mid\sigma_{I^c}],\qquad \mu=\nu K.
\tag{CC1}
\]

Under $K$ the spins in $I$ are independent, with

\[
m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\qquad
q_x=1-m_x^2\ge q_*:=\operatorname{sech}^2(6\beta_c)>0,
\qquad \xi_x=\sigma_x-m_x.
\tag{CC2}
\]

Choose finitely many fixed bounded real local records $N^\alpha_0$
with $KN^\alpha_0=0$. Their translates $N^\alpha_x$ have $x\in I$.
Neither disjoint supports nor homogeneous spin-flip parity is
required. Given real Schwartz profiles $w_\alpha$, put

\[
A_a(t)=a\sum_{\alpha,x\in I}
             t_\alpha w_\alpha(ax)N^\alpha_x.
\tag{CC3}
\]

Supports, the number of types, and all parameter balls are fixed
independently of $a$. Each sum converges absolutely at a fixed mesh.
Write $A=A_a(t)$ when the parameters are understood. Real parameters
define probability laws; complex parameters are used only for
analytic estimates and moment extraction.

For bounded local even records $F^k$ use

\[
\begin{split}
\Phi_a(f)&=b_a\sum_x f(ax)\sigma_x,\\
\mathcal E_a^{F}(h)&=a^2\sum_xh(ax)(F_x-\mu F),\\
X_a(z,s)&=\sum_jz_j\Phi_a(f_j)
                      +\sum_ks_k\mathcal E_a^{F^k}(h_k),\\
D_a(A,X)&=\mu[A X].
\end{split}
\tag{CC4}
\]

Fixed periodic masks are allowed. M0 means a uniform second-moment
bound for one fixed nonzero nonnegative magnetic bump. The adopted
same-mesh bounds [NA5][nonlinear] imply

\[
b_a\le C_Ma^2,\qquad b_a\le C_Ma^{13/6},\qquad
b_a/a^2=O(a^{1/6}).
\tag{CC5}
\]

The second estimate uses the reflected-current normalization input
already sourced in [MT3a][moderate]. We also use the original-state
odd oscillation and local-even exponential envelopes recorded in
[NA9--NA10 and the four-case table][nonlinear]. The original even
sources range over a fixed sufficiently small complex neighborhood;
magnetic sources may range over any fixed complex ball. Enough
reserve is kept for the fixed Hölder powers appearing below. All
bounds are uniform on bounded families of Schwartz seminorms and
over the finitely many periodic phases. These are original-state
inputs, not properties assumed for a contact-tilted measure.

For clarity, the conditional cumulant estimate used below is the
bounded dependency-graph estimate [NA6][nonlinear], imported there
from Féray--Méliot--Nikeghbali, [Theorem 9.8 and Section 9.4][cumulants].
The dependency graph joins contact labels whose supports in $I$
overlap. Its degree is bounded. Shared retained spins do not add
edges because their values are fixed under $K$. It gives

\[
\frac{|\kappa_k^K(A)|}{k!}
\le \frac{C_T^k k^{k-2}}{k!}a^{k-3},\qquad k\ge2.
\tag{CC6}
\]

This holds uniformly in the retained configuration and fixed complex
action-parameter balls. A connected fixed-order cumulant has only
finitely many relative offsets. It is consequently a sum of fixed
local retained records with coefficient $a^k$ and products of shifted
Schwartz profiles. Its range is at most a constant times $k$.

The cumulant series initially defines the conditional logarithm near
zero. CC6 extends that series over every fixed parameter ball for
small $a$; exponentiation and the identity theorem identify it with
$Ke^A$ there and prove its required conditional zero-free property.
The $\ell^1$ weighted version of the bound makes this reasoning
uniform in finite-support profile truncations. It therefore applies
to the stated Schwartz sums.

## 3. The dangerous odd term and a selective counterterm

Split $A=A^-+A^+$ into its odd and even spin-flip parts. Both satisfy
$KA^\pm=0$, since $K$ commutes with simultaneous spin flip. Then

\[
\frac12\kappa_2^K(A)
=Q_a+B_a,\qquad
Q_a=\frac12\kappa_2^K(A^-)+\frac12\kappa_2^K(A^+),\qquad
B_a=\kappa_2^K(A^-,A^+)=K(A^-A^+).
\tag{CC7}
\]

$Q_a$ is even; $B_a$ is an explicit odd retained action of coefficient
$a^2$. Let

\[
P_a=\mu Q_a=\tfrac12\mu A^2,\qquad
V_a=Q_a-P_a,\qquad C_a=\tfrac16\mu A^3.
\tag{CC8}
\]

The equality for $P_a$ uses spin-flip symmetry to give $\mu B_a=0$.
The even action $V_a$ is a finite sum of centered $a^2$ local-even
fields. The conditional cubic cumulant splits into odd and even
local records; its centered part is $O_{L^r}(a^{1/2})$, with the
exponential-weighted bounds of NA10. CC6 pays the remaining tail by
$O_\infty(a)$. Thus the selectively compensated law

\[
d\mu_a^{\rm odd\,comp}
=\frac{e^{A-B_a}}{\mu e^{A-B_a}}\,d\mu
\tag{CC9}
\]

satisfies, within a fixed small action-parameter neighborhood paying
the original even-action exponential budget,

\[
\begin{split}
e^{-P_a-C_a}\mu e^{A-B_a}
 &=\mu e^{V_a}+O(a^{1/2}),\\
\mu_a^{\rm odd\,comp}e^{X-D_a(A,X)}
 &=\frac{\mu e^{X+V_a}}{\mu e^{V_a}}+O(a^{1/2}).
\end{split}
\tag{CC10}
\]

The proof is the conditional expansion and original-state Hölder
argument of NA13--NA19, now with the odd quadratic term canceled
exactly. Fixed source derivatives have the same error. Under ordinary
M0, $V_a$ remains in CC10. Under target-power M0 it vanishes by the
already established budgets; that additional premise is not used in
the stronger compensation below.

## 4. Finite local compensation of the complete conditional pressure

For a fixed integer $p\ge3$ define

\[
\begin{split}
C_{a,\le p}(A)&=\sum_{k=2}^{p}\frac{\kappa_k^K(A)}{k!},\\
S_{a,p}(A)&=A-C_{a,\le p}(A),\\
d\mu_a^{[p]}&=\frac{e^{S_{a,p}(A)}}{\mu e^{S_{a,p}(A)}}\,d\mu,\\
R_{a,p}(A)&=\log Ke^A-C_{a,\le p}(A).
\end{split}
\tag{CC11}
\]

Each counterterm is a specified finite-range retained action. Its
definition involves the exact conditional product law, not unknown
continuum coefficients or an inverse generator. CC6 gives

\[
\|R_{a,p}(A)\|_\infty\le C_{p,T}a^{p-2}.
\tag{CC12}
\]

The restriction to a small action-parameter neighborhood is no longer
needed: every fixed real action ball is permitted for small mesh.

Define the exactly normalized nonlinear contact kernel and its full
spin law by

\[
K_A(d\sigma_I\mid\eta)
  =\frac{e^{A(\sigma_I,\eta)}}{Ke^A(\eta)}K(d\sigma_I\mid\eta),
\qquad \Lambda_a=\nu K_A.
\tag{CC13}
\]

Overlapping nonlinear contacts generally make $K_A$ nonproduct.
This is nevertheless an exact probability kernel; its retained
marginal is exactly $\nu$. It differs from the independent
single-site kernels of the [ordered-flow note][ordered].

### Theorem CC1: approximation of the complete spin law

For real action parameters in any fixed bounded set,

\[
\boxed{\quad
\frac{d\mu_a^{[p]}}{d\Lambda_a}
 =\frac{e^{R_{a,p}}}{\nu e^{R_{a,p}}},\qquad
\|\mu_a^{[p]}-\Lambda_a\|_{\rm TV}=O(a^{p-2}),\qquad
D(\mu_a^{[p]}\Vert\Lambda_a)
 +D(\Lambda_a\Vert\mu_a^{[p]})=O(a^{2p-4}).\quad}
\tag{CC14}
\]

Also $\log\mu e^{S_{a,p}}=O(a^{p-2})$. Total variation takes values
in $[0,1]$.

**Proof.** Conditioning gives $Ke^{S_{a,p}}=e^{R_{a,p}}$ exactly.
Both laws have conditional kernel $K_A$; their only difference is
the retained density displayed in CC14. If
$\delta=\|R_{a,p}\|_\infty$, that density lies between
$e^{-2\delta}$ and $e^{2\delta}$, proving the total-variation bound
and the pressure estimate. With
$\psi(s)=\log\nu e^{sR_{a,p}}$,
$\psi''(s)=\operatorname{Var}_{\nu_s}(R_{a,p})\le\delta^2$.
The two relative entropies equal
$\psi'(1)-\psi(1)$ and $\psi(1)-\psi'(0)$ respectively, because
$\psi(0)=0$. Integrating $\psi''$ bounds each by $\delta^2/2$.
The equality of conditional kernels makes these the entropies of
the entire spin laws, not merely their retained projections. ∎

This result controls a changed retained marginal explicitly. It
does not assume it agrees with the original marginal. The exact
kernel has that agreement by definition; the finite local Gibbs
action approximates it by CC14.

## 5. Complete source transport under ordinary M0

All pure-action cumulants cancel from the normalized conditional
source experiment. Expanding through total degree three gives

\[
\begin{split}
&\log Ke^{A+X}-\log Ke^A-\log Ke^X\\
&\qquad=\kappa_2^K(A,X)
 +\tfrac12\kappa_3^K(A,A,X)
 +\tfrac12\kappa_3^K(A,X,X)+O_\infty(a).
\end{split}
\tag{CC15}
\]

The remainder bound follows from the same conditional dependency
graph after the source records are added. Their coefficients are
$O(b_a+a^2)=O(a^2)$. Connected triples have finitely many offsets,
so the two mixed cubic terms have absolute bound

\[
C a^{-3}\{a^2(b_a+a^2)+a(b_a+a^2)^2\}=O(a).
\tag{CC16}
\]

Because $KA=0$, $\mu\kappa_2^K(A,X)=\mu AX=D_a(A,X)$.
After splitting every contact into its spin-flip parities, the
centered mixed quadratic term has the following original-state
bounds, including their fixed exponential-weighted versions:

| Contact part | Magnetic source | Local-even source |
| --- | --- | --- |
| Odd | $(b_a/a)$ times centered $a^2$ even fields: $O_{L^r}(b_a/a)=O_{L^r}(a)$ | $a^3$ local odd sums: $O_{L^r}(a^{1/2})$ |
| Even | $a$ times $b_a$-normalized local odd fields: $O_{L^r}(a)$ under M0 | $a$ times centered $a^2$ even fields: $O_{L^r}(a)$ |

The local records are exactly the conditional covariances at the
finitely many overlapping offsets. This is the four-case computation
of NA13--NA17 and does not require parity homogeneity of their sum.
Consequently

\[
\log Ke^{A+X}-\log Ke^A-\log Ke^X
  =D_a(A,X)+E_a(A,X),\qquad
\mu[|E_a|^r e^{c|E_a|}]=O(a^{r/2})
\tag{CC17}
\]

for each fixed $r,c$, uniformly on the declared complex balls. If
all contacts are even, or if $X$ contains only magnetic sources,
the right-hand rate improves to $O(a^r)$.

### Theorem CC2: source experiments and translations

For every fixed real action-parameter ball and the source domains
specified after CC5,

\[
\boxed{\quad
\Lambda_a e^{X-D_a(A,X)}=\mu e^X+O(a^{1/2}),\qquad
\mu_a^{[p]}e^{X-D_a(A,X)}
 =\mu e^X+O(a^{1/2}+a^{p-2}).\quad}
\tag{CC18}
\]

If all contacts are even, or if there are only magnetic sources,
$a^{1/2}$ can be replaced by $a$. The same estimates hold for every
fixed mixed source derivative on smaller complex balls. Fixed
action-parameter derivatives are allowed there as well.

**Proof.** CC17 gives the exact identity

\[
\Lambda_a e^{X-D_a(A,X)}
 =\nu\!\left[(Ke^X)e^{E_a(A,X)}\right].
\tag{CC19}
\]

Since $|Ke^X|\le Ke^{\operatorname{Re}X}$,
$|e^E-1|\le |E|e^{|E|}$, Hölder and CC17 pay the difference from
$\nu Ke^X=\mu e^X$ using only the original source envelopes.
For $\mu_a^{[p]}$, insert $e^{R_{a,p}}/\nu e^{R_{a,p}}$ into
CC19. Its uniform difference from one is $O(a^{p-2})$; the same
original-state estimate bounds the weighted source integral.
This directly proves the exponential-source comparison, rather
than applying total variation to an unbounded observable. The
conditional analytic continuation from CC6 and
$\nu e^{R_{a,p}}=1+O(a^{p-2})$ permit Cauchy estimates on slightly
larger balls, giving the stated derivatives. ∎

The deterministic translations have finite-range formulas. For an
odd contact, only its magnetic translation can be nonzero, and

\[
D_a(A^-,\Phi_a(f))
=\frac{b_a}{a^2}\left\{
\frac12\sum_{\alpha,r}t_\alpha\mu(N_0^{\alpha,-}\sigma_r)
                          \int w_\alpha f+O(a)\right\}
=O(a^{1/6}).
\tag{CC20}
\]

The sum over $r$ is finite by conditional centering. Even contacts
have zero magnetic translation. For an unmasked local-even field,

\[
D_a(A,\mathcal E_a^F(h))
=a^3\sum_{\alpha,x\in I,r}t_\alpha w_\alpha(ax)
               h(a(x+r))\mu(N_0^{\alpha,+}F_r)
\longrightarrow
\frac12\sum_\alpha t_\alpha c_{\alpha,F}\int w_\alpha h,
\quad c_{\alpha,F}=\sum_r\mu(N_0^{\alpha,+}F_r).
\tag{CC21}
\]

Periodic masks replace the half-lattice factor by the corresponding
finite-cell average. CC20--CC21 define the shifts at finite mesh;
no limiting coefficient is substituted prematurely. Magnetic
translations vanish, whereas scalar translations can survive. In
particular, an unshifted mixed-parity magnetic comparison has error
$O(a^{1/6}+a+a^{p-2})$; the $O(a)$ assertion for purely even
contacts needs no such shift.

The uniform Schwartz-seminorm estimates and fixed moment derivatives
give the same joint distribution-valued subsequential comparisons
by the negative-Hilbert argument already used for [contact noise][noise].
This transfers existing original-state subsequential limits, after
the deterministic scalar shifts. It establishes neither existence
of the requested unique non-Gaussian conformal limit nor its Ward
identities.

## 6. Explicit counterterms and actual bond-energy translations

Let $U,V_1,V_2,V_3$ be real Schwartz profiles and put

\[
r_x=U(ax)+q_x^{-1}\sum_{i=1}^3V_i(ax)\sigma_{x+e_i},\qquad
A=a\sum_{x\in I}\xi_x r_x.
\tag{CC22}
\]

This combines the odd contact $\xi_x$ with the even contacts
$N^i_x=\xi_x\sigma_{x+e_i}/q_x$. All are bounded and $K$-centered.
Given the retained spins, distinct summands in CC22 are independent.
Since $K\xi_x^2=q_x$ and $K\xi_x^3=-2m_xq_x$,

\[
\begin{split}
C_{a,2}&=\frac{a^2}{2}\sum_{x\in I}q_xr_x^2,\\
C_{a,3}&=-\frac{a^3}{3}\sum_{x\in I}m_xq_xr_x^3,\\
S_{a,3}&=a\sum_{x\in I}\xi_xr_x
 -\frac{a^2}{2}\sum_{x\in I}q_xr_x^2
 +\frac{a^3}{3}\sum_{x\in I}m_xq_xr_x^3.
\end{split}
\tag{CC23}
\]

Here $C_{a,k}=\kappa_k^K(A)/k!$. The odd quadratic counterterm is
exactly

\[
B_a=a^2\sum_{x\in I}U(ax)
                        \sum_iV_i(ax)\sigma_{x+e_i}.
\tag{CC24}
\]

Thus the obstruction from NA32 is canceled without a bounded-source
interpretation of that divergent odd field. The cubic compensation
then gives the full-law $O(a)$/$O(a^2)$ conclusions of CC14.

Write $G(x)=\mu(\sigma_0\sigma_x)$. First consider the oriented
bond-energy probes anchored on the chosen parity:

\[
\mathcal E_{a,I}^{j}(h)
 =a^2\sum_{x\in I}h(ax)
                  (\sigma_x\sigma_{x+e_j}-G(e_j)).
\tag{CC25}
\]

The exact conditional identity

\[
K\!\left[
  \frac{\xi_x\sigma_{x+e_i}}{q_x}
       \sigma_x\sigma_{x+e_j}\right]
=\sigma_{x+e_i}\sigma_{x+e_j}
\tag{CC26}
\]

and conditional centering at all other centers show that

\[
D_a(A,\mathcal E_{a,I}^{j}(h))
=a^3\sum_{x\in I}h(ax)\sum_i M_{ji}V_i(ax),\qquad
M_{ji}=G(e_i-e_j).
\tag{CC27}
\]

In particular, for a single $V_j$ contact the coefficient is exactly
one: its translation is $a^3\sum_I V_j(ax)h(ax)$, tending to
$\tfrac12\int V_jh$. The odd $U$ contact has zero bond translation.
Cubic symmetry gives
$M=(1-g_d)\mathbf1+g_d\boldsymbol{1}\boldsymbol{1}^{\mathsf T}$,
where $g_d=G(e_1-e_2)$, $\mathbf1$ denotes the identity matrix and
$\boldsymbol{1}=(1,1,1)^{\mathsf T}$.

For the full oriented bond sum, with **all** anchors,

\[
\mathcal E_a^{j}(h)
 =a^2\sum_{z\in\mathbb Z^3}h(az)
                   (\sigma_z\sigma_{z+e_j}-G(e_j)),
\tag{CC28}
\]

a contact at $x\in I$ hits both the bonds anchored at $x$ and at
$x-e_j$. Therefore the exact finite-mesh translation is

\[
\begin{split}
D_a(A,\mathcal E_a^{j}(h))
 &=a^3\sum_{x\in I,i} V_i(ax)
   \{h(ax)G(e_i-e_j)+h(a(x-e_j))G(e_i+e_j)\}\\
 &\longrightarrow\frac12\int h(r)(BV(r))_j\,dr,
\qquad B_{ji}=G(e_i-e_j)+G(e_i+e_j).
\end{split}
\tag{CC29}
\]

In coordinates $B$ has diagonal $1+g_2$ and off-diagonal $2g_d$,
where $g_2=G(2e_1)$. Both response matrices have a quantitative
positive lower bound. Indeed the six spins at $\{\pm e_i\}$ all
belong to $I^c$ and are independent conditional on $\sigma_I$,
with variances at least $q_*$. If
$Z_i=\sigma_{e_i}$ and $Y_i=\sigma_{e_i}+\sigma_{-e_i}$, then

\[
M=\mu ZZ^{\mathsf T}\succeq q_*\mathbf1,
\qquad B=\tfrac12\mu YY^{\mathsf T}
                      \succeq q_*\mathbf1.
\tag{CC30}
\]

The Gram identity for $B$ uses translation and inversion symmetry.
The inequalities follow by first taking conditional covariance,
which is at least $q_*\mathbf1$ for $Z$ and $2q_*\mathbf1$ for
$Y$, and then adding the positive conditional-mean Gram term.
Thus $\|M^{-1}\|,\|B^{-1}\|\le q_*^{-1}$.

Given any prescribed real Schwartz vector profile $\psi$, take
$U=0$ and

\[
V(r)=2B^{-1}\psi(r).
\tag{CC31}
\]

Then under the cubic-compensated law, the full three-component
bond-energy source experiment, after subtracting
$\int h\psi_j$, tends to the original joint source experiment;
the exact finite-mesh shifts in CC29 give error $O(a)$. Magnetic
sources have zero deterministic shift and error $O(a)$ under M0.
For the parity-anchored probes replace $B$ by $M$. The trace and
diagonal anisotropy response eigenvalues are respectively
$1+g_2+4g_d$ and $1+g_2-2g_d$, both at least $q_*$. The construction
therefore permits either kind of finite bond-source translation.

With $U\ne0$, the magnetic shift is exactly

\[
D_a(A,\Phi_a(f))
=ab_a\,\bar q\sum_{x\in I}U(ax)f(ax),\qquad
\bar q=\mu q_0,
\tag{CC32}
\]

and vanishes by CC5. The joint source error is then the general
$O(a^{1/2})$ after this shift. In neither case does CC31 identify
these $a^2$ bond probes with a continuum stress tensor. It proves a
specific normalization freedom of local scalar and diagonal
anisotropy observables under coefficient-$a$ contact changes.

## 7. Products require mixed counterterms

The local compensations cannot be multiplied independently without
paying their cross-cumulants. For two $K$-centered actions $A,B$,
the degree-three identity is exact:

\[
\begin{split}
e^{S_{a,3}(A)}e^{S_{a,3}(B)}
={}&e^{S_{a,3}(A+B)}\\
&\times\exp\!\left\{
\kappa_2^K(A,B)
+\tfrac12\kappa_3^K(A,A,B)
+\tfrac12\kappa_3^K(A,B,B)\right\}.
\end{split}
\tag{CC33}
\]

This follows by multilinearity of the quadratic and cubic
cumulants. In particular, multiplying an individually compensated
odd contact with an individually compensated even contact restores
precisely the dangerous odd quadratic term unless the displayed
mixed counterterm is subtracted. The combined compensation in CC11
automatically includes it. This is an exact local normalization
rule for these contact exponentials, not an asserted continuum
operator-product expansion.

## 8. Microscopic separation is compatible with source transport

Let
$P_a=\tfrac12\mu A^2$ and $C_a=\tfrac16\mu A^3$ as above.
Assume the chosen real action has positive summed covariance
intensity, stated quantitatively as

\[
P_a\sim p_*/a,\qquad p_*>0.
\tag{CC34}
\]

This excludes zero-intensity lattice differences. It holds for the
explicit example CC22 whenever $(U,V)$ is nonzero: conditional
independence gives
$\mu\kappa_2^K(A)=a^2\sum_I
\{\bar q U(ax)^2+V(ax)^{\mathsf T}HV(ax)\}$, where
$H_{ij}=\mu[\sigma_{e_i}\sigma_{e_j}/q_0]\succeq M\succeq
q_*\mathbf1$. The cross term vanishes by spin-flip symmetry.
The half-lattice Riemann sum then proves CC34.

For the exact kernel $\Lambda_a$, differentiating its conditional
cumulant series gives

\[
\begin{split}
\Lambda_a A&=2P_a+3C_a+O(a),\\
\nu\operatorname{Var}_{K_A}(A)&=2P_a+6C_a+O(a),\\
\operatorname{Var}_{\Lambda_a}(A)&=O(a^{-1}).
\end{split}
\tag{CC35}
\]

For the final bound, the conditional mean is
$\kappa_2^K(A)+\tfrac12\kappa_3^K(A)+O_\infty(a)$.
The centered even part of its quadratic term is $O_{L^2}(1)$;
the odd $a^2$ part is $O_{L^2}(a^{-1/2})$ by the original odd
envelope and infrared bound. The cubic term is uniformly bounded.
The total-variance identity now proves CC35. In the original law,
$\mu A=0$ and $\operatorname{Var}_\mu(A)=2P_a$ exactly. Applying
Chebyshev to $\{A>P_a\}$ under the two laws, and then CC14, gives

\[
\|\Lambda_a-\mu\|_{\rm TV}\ge1-Ca,\qquad
\|\mu_a^{[p]}-\mu\|_{\rm TV}\ge1-Ca
\quad(p\ge3).
\tag{CC36}
\]

There is also a separate exact-kernel entropy computation:

\[
D(\mu\Vert\Lambda_a)=P_a+C_a+O(a),\qquad
D(\Lambda_a\Vert\mu)=P_a+2C_a+O(a).
\tag{CC37}
\]

Indeed $\log(d\Lambda_a/d\mu)=A-\log Ke^A$. The retained
marginal equals $\nu$ under both laws; averaging the conditional
logarithm gives $P_a+C_a+O(a)$, and averaging its derivative gives
the first line of CC35. These establish CC37. We do not infer
relative-entropy comparison with $\mu$ merely from CC14's total
variation estimate.

Thus three comparisons are distinct: the finite compensated action
and exact kernel are close as **entire spin laws**; the exact kernel
and original law have divergent microscopic relative entropy; and
their slow source experiments agree after the translations of CC18.

## 9. Relation to other work and what remains open

Session 8's current [moderate quartic score transport][quartic]
(blob `b5851dcc10e00e7d122c8177e1565a8d8644a9c0`, read at the
starting `main`) uses exact additive translations for the actual
critical continuous quartic model. Its residual quadratic and linear
actions, and its stronger-than-contact-CLT source transport, are
related in purpose. That result is not a premise here: CC11 is a
finite-range conditional cumulant compensation for bounded Ising
contacts, with quantitative complete-law comparison to a nonlinear
conditional kernel. No quartic estimate is substituted for an Ising
estimate. The inherited cumulant input is identified in Section 2;
the source envelopes and M0 transfer are exactly the own-unit inputs
listed there.

The new result repairs the mixed-spin-parity obstruction by changing
the action explicitly. It does not remove the need for changed-marginal
control in an uncompensated mixed action, an action centered on both
lattice parities, or a composition evaluated after arbitrary previous
updates. It also does not lengthen the alternating-flow window in
[the preceding flow theorem][ordered]. The contact coefficient is
still vanishing at each microscopic site, even when the total
relative entropy diverges. A raw stress generating functional at
order-one microscopic bond strength, its trace compensation, and
the full conformal-limit quantifiers of ENTRY remain open.

[nonlinear]: nonlinear-contact-actions.md
[moderate]: moderate-contact-tilts.md
[ordered]: ordered-contact-flows.md
[noise]: contact-gaussian-sector.md
[quartic]: ../../critical-3d-ising-conformal-limit-phase-2-session-8/work/moderate-quartic-score-transport.md
[cumulants]: https://arxiv.org/abs/1304.2934
