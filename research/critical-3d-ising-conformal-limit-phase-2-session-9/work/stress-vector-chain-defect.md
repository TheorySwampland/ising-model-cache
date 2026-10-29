# The stress vector is a Boolean translation derivative modulo paid contacts

Date: 2026-10-28 (America/Los_Angeles). Ninth exploration batch,
starting from `main@cda7b232ea2e2dd6aaf430f2127e4e5f292209d8`;
the preceding own-unit publication is
`408db7da56a9264e8730ca37e3ccd45bbb1349ca`.
The complete unit entry and repository guide were read. These are
exploratory author derivations, without independent certification or
a literature-priority claim.

**Tenth-batch continuation.** [The retained color bridge](fk-color-retained-source.md)
uses the exact identity below to pay the actual first-color source
transfer, after controlling the higher-color covariances. The resulting
magnetic stress gate has one retained mean source and two remaining
colors. [The color-charge calculation](stress-vector-color-charge.md)
rules out universal spatial-divergence identities for those sectors;
it does not exclude signed cancellation after critical averaging.

**Eleventh-batch continuation.** [The current-dipole and chain-rule note](stress-vector-current-dipole.md)
represents the actual polynomial by a local current count mark and
removes its enhanced source-collision collar at \(O(R^{-1/6})\).
It also decomposes the Boolean derivative into a lattice divergence
and explicit three/five-difference products. The divergence is matched
only after averaging the two original parity formulas and summing by
parts; the remaining signed critical response is still open.

## 1. Reduction of the specified vector

The vector $U_j$ in [the linear stress reduction][linear], SL21,
is a retained function involving several conditional means. Its
magnetic insertion has an extra factor $a^{-1}$, so its zero scalar
magnetic amplitude does not remove it. This note gives an exact
finite-contact reduction to a substantially smaller polynomial:

\[
\boxed{U_j(u)=-\mathsf T_jm_u+\mathcal C_j(u),\qquad
\mathsf T_jF=\sum_xD_j\sigma_x\,\partial_xF,
\qquad D_j\sigma_x=\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2.}
\tag{VD1}
\]

Here $\mathcal C_j$ is a specified sum of original one-site contacts,
with a fixed support and an explicit coefficient bound. In an
enhanced magnetic insertion it costs $O(a^{1/3})$ under the recorded
M0 normalization consequence. The nonlinear part of $\mathsf T_jm_u$
is a radius-two cubic/quintic spin polynomial. Its linear part can
be reindexed exactly before applying any qualitative matching.

The nonlinear polynomial is not a pure finite lattice divergence,
at any positive coupling. A single cubic translation orbit has a
nonzero coefficient. This obstruction is only to a pure-difference
identity for this representative. It does not exclude a further
contact-plus-difference decomposition, determine its critical
descendant coefficient, or estimate its derivative-scale response.

## 2. Exact original contacts and their coefficient budget

For the algebra in this section, take any fixed finite $\beta>0$ in
the original zero-field nearest-neighbor specification. At the
critical application set $\beta=\beta_c$ and use the prescribed free
state. Fix one lattice parity $I$ and set $J=I^c$. Write

\[
m_x=\tanh\!\left(\beta\sum_{y\sim x}\sigma_y\right),\quad
q_x=1-m_x^2\ge q_*:=\operatorname{sech}^2(6\beta),\quad
\xi_x=\sigma_x-m_x,\quad
P_x=\mu[\,\cdot\mid\sigma_{x^c}],\quad
K_I=\mu[\,\cdot\mid\sigma_J].
\tag{VD2}
\]

For any spin function use the Boolean half-difference
$\partial_xF=(F|_{\sigma_x=1}-F|_{\sigma_x=-1})/2$.
The basic identities are

\[
(1-P_x)F=\xi_x\partial_xF,
\qquad
\xi_x F=\xi_xP_x^\sharp F+q_x\partial_xF,
\qquad P_x^\sharp F=P_xF-2m_x\partial_xF.
\tag{VD3}
\]

They follow by writing $F=F_0+\sigma_xF_1$, with $F_0,F_1$
independent of $\sigma_x$. Here $P_x^\sharp F=F_0-m_xF_1$ is the
average of the two spin values with the conditional probabilities
reversed; it is independent of $\sigma_x$ and contracts the supremum
norm. The ordinary average $P_xF$ cannot replace $P_x^\sharp F$ in
the second identity, because $\xi_x^2=q_x-2m_x\xi_x$.
A contact means exactly $\xi_xg$ with
$\partial_xg=0$; arbitrary multiplication by a center-dependent
function is not permitted.

Keep the original score

\[
P_j(x)=\frac{\xi_x}{q_x}D_j\sigma_x,
\qquad
U_j(u)=q_u\sum_{x\sim u}K_I\partial_uP_j(x),\qquad u\in I.
\tag{VD4}
\]

For each $x\sim u$, set $F_{u,x}=\xi_uP_j(x)$. Conditional
integration at $u$ gives

\[
K_IF_{u,x}=q_uK_I\partial_uP_j(x).
\tag{VD5}
\]

The only integrated spins in $F_{u,x}$ lie in the six-site set
$N(x)$. Choose any fixed order $v_1,\ldots,v_6$ of that set and
put $P_{<\ell}=P_{v_1}\cdots P_{v_{\ell-1}}$. The $P_v$ commute
on this parity: their means are functions of the retained spins.
Telescoping the six conditional projections gives the exact formula

\[
F_{u,x}-K_IF_{u,x}
=\sum_{\ell=1}^6\xi_{v_\ell}
                    \partial_{v_\ell}P_{<\ell}F_{u,x}.
\tag{VD6}
\]

Each multiplier is independent of its contact center. Its support
can include the neighbors introduced when a preceding $P_v$ is
applied, but those remain within lattice distance three of $u$.

Next move the score at $x\in J$ past $\xi_u$ using VD3. Both
$D_j\sigma_x$ and $q_x$ are independent of $\sigma_x$, and
$\partial_x\xi_u=-\partial_xm_u$. Therefore

\[
F_{u,x}
=\xi_x\frac{D_j\sigma_x}{q_x}P_x^\sharp\xi_u
       -D_j\sigma_x\partial_xm_u.
\tag{VD7}
\]

Summing VD5--VD7 proves VD1, with the completely specified contact
sum

\[
\begin{split}
\mathcal C_j(u)
={}&\sum_{x\sim u}\xi_x
             \frac{D_j\sigma_x}{q_x}P_x^\sharp\xi_u\\
&-\sum_{x\sim u}\sum_{\ell=1}^6
 \xi_{v_\ell}\partial_{v_\ell}P_{<\ell}F_{u,x}.
\end{split}
\tag{VD8}
\]

The contact centers lie within distance two of $u$, their multiplier
supports within distance three, and there are at most $6+36=42$
terms. Since $\|\xi_x\|_\infty\le2$,
$\|P_j(x)\|_\infty\le2/q_*$, and conditional expectation
contracts the supremum norm,

\[
\left\|\frac{D_j\sigma_x}{q_x}P_x^\sharp\xi_u\right\|_\infty
\le\frac2{q_*},\qquad
\|\partial_{v_\ell}P_{<\ell}F_{u,x}\|_\infty
\le\frac4{q_*}.
\]

Consequently this representation has the explicit budget

\[
\boxed{\sum_\ell\|g_\ell\|_\infty\le\frac{156}{q_*},
\qquad
\sum_\ell\|\sqrt{q_{x_\ell}}g_\ell\|_2
\le\frac{156}{q_*}.}
\tag{VD9}
\]

Signs can be included in the multipliers. Since $U_j$ and
$\mathsf T_jm$ are spin-flip odd, the displayed contact multipliers
are spin-flip even. No inverse generator, growing block, or
changed retained law appears in VD8.

## 3. The enhanced contact error is paid directly

Now use the original critical state and the inherited M0 setup:

\[
\Phi_a(f)=b_a\sum_xf(ax)\sigma_x,\qquad
b_a\le C_Ma^{13/6}.
\tag{VD10}
\]

Let $X_a$ be a fixed magnetic source family, optionally with fixed
local-even fields of coefficient $a^2$ in their established small
complex Laplace neighborhood. The magnetic variables range over
any fixed compact complex set. These are precisely the original
source envelopes of [surface Poisson contact bounds][budget],
PC13--PC16; no correlation bound is assumed under a changed law.

For a Schwartz test $g$ define the one-insertion response of an odd
record $F$ by

\[
\mathscr I_a^I(F,g;X_a)
=\mu\!\left[\frac{b_a}{a}
               \sum_{u\in I}g(au)F_u\,e^{X_a}\right].
\tag{VD11}
\]

Apply the one-site Boolean source estimate PC16 to every term of
VD8 and use VD9. Its general coefficient form gives

\[
\boxed{
|\mathscr I_a^I(U_j,g;X_a)
 +\mathscr I_a^I(\mathsf T_jm,g;X_a)|
\le C_K b_a a^{-4}(b_a+a^2).}
\tag{VD12}
\]

For purely magnetic sources omit the $a^2$ term. Thus the error is
$O(a^{1/3})$ for magnetic sources and $O(a^{1/6})$ for the joint
magnetic/local-even source domain. All fixed source derivatives have
the same bounds by Cauchy's formula on an enlarged fixed source set.
The parity mask is allowed directly; no averaging of the mask is
used to pay this error.

The statement concerns one enhanced insertion. It does not say that
the contact field converges strongly or that its enhanced
exponential can be added to the source family. In the stress
application $g=v_jH_z$ depends linearly on source parameters. Uniform
source-weighted Schwartz bounds pay that dependence, including the
conformal cutoff family of SL8 and SL28.

## 4. The smaller cubic/quintic polynomial

Let $N=\{\pm e_1,\pm e_2,\pm e_3\}$ and

\[
E_k(u)=\sum_{\substack{A\subset N\\|A|=k}}
                         \prod_{v\in A}\sigma_{u+v},
\qquad V_{j,k}(u)=\mathsf T_jE_k(u),\qquad k=1,3,5.
\tag{VD13}
\]

Permutation symmetry of the six neighbors and spin-flip oddness
give the exact Walsh expansion

\[
m_u=a_1E_1(u)+a_3E_3(u)+a_5E_5(u),
\tag{VD14}
\]

where, with $t_h=\tanh(h\beta)$,

\[
a_1=\frac{5t_2+4t_4+t_6}{32},\qquad
a_3=\frac{t_6-3t_2}{32},\qquad
a_5=\frac{5t_2-4t_4+t_6}{32}.
\tag{VD15}
\]

For completeness, the coefficient for a fixed $k$-subset is
$2^{-6}\sum_{\eta\in\{\pm1\}^6}
\tanh(\beta\sum_i\eta_i)\prod_{i=1}^k\eta_i$.
Grouping the 64 terms by their spin sum gives VD15. Even subset
sizes vanish by spin flip, and neighbor permutations make each odd
subset size have a single coefficient. Thus no truncation of the
conditional mean has been taken.

Writing $t=\tanh(2\beta)$ gives useful exact signs and ratios:

\[
\begin{split}
a_1&=\frac{t(1+3t^2+t^4)}{2(1+t^2)(1+3t^2)},\\
a_3&=-\frac{t^3}{4(1+3t^2)}<0,\qquad
a_5=\frac{t^5}{2(1+t^2)(1+3t^2)}>0,\\
\kappa_\beta&=\frac{a_5}{-a_3}
                 =\frac{2t^2}{1+t^2}\in(0,1).
\end{split}
\tag{VD16}
\]

The translation derivative is explicit:

\[
V_{j,k}(u)
=\frac12\sum_{\substack{A\subset N\\|A|=k}}
  \sum_{v\in A}
 (\sigma_{u+v+e_j}-\sigma_{u+v-e_j})
 \prod_{w\in A\setminus\{v\}}\sigma_{u+w}.
\tag{VD17}
\]

All undifferentiated factors lie in $J$, whereas the moved spin lies
in $I$. They never coincide, so VD17 is genuinely of Walsh degree
$k$. Its support has radius two. Put

\[
\mathcal A_j=V_{j,3}-\kappa_\beta V_{j,5},\qquad
c_\beta=-a_3>0.
\tag{VD18}
\]

Then the exact contact reduction is

\[
\boxed{U_j=-a_1V_{j,1}+c_\beta\mathcal A_j+\mathcal C_j.}
\tag{VD19}
\]

The nonlinear record $\mathcal A_j$ is a fixed cubic/quintic vector,
with no conditional means or denominators in its spin polynomial.
It is spin-flip odd and changes sign under reflection in the $j$
coordinate. Its ordinary scalar magnetic amplitude is therefore
zero by the inherited covariance of the amplitude functional. That
statement is not a derivative-scale estimate.

## 5. The linear term is reindexed before matching

For a smooth test $g$ write

\[
D_{j,a}g(y)=\frac{g(y+ae_j)-g(y-ae_j)}{2a},\qquad
\mathscr D_{j,a}g(y)=\sum_{v\in N}D_{j,a}g(y-av),\qquad
\Phi_a^I(g)=b_a\sum_{u\in I}g(au)\sigma_u.
\tag{VD20}
\]

Since $V_{j,1}(u)=\sum_{v\in N}D_j\sigma_{u+v}$, and both
$v+e_j$ and $v-e_j$ preserve parity, exact reindexing gives

\[
\frac{b_a}{a}\sum_{u\in I}g(au)V_{j,1}(u)
=-\Phi_a^I(\mathscr D_{j,a}g).
\tag{VD21}
\]

The symmetric neighbor sum and centered difference yield
$\mathscr D_{j,a}g=6\partial_jg+O(a^2)$ in the required
Schwartz seminorms. M0 and the original source envelopes pay this
error as $O(a^2)$. Only now use the unamplified parity fraction from
[quasilocal odd matching][matching]. Combining VD12 and VD19--VD21,

\[
\begin{split}
\mathscr I_a^I(U_j,g;X_a)
={}&a_1\mu[\Phi_a^I(\mathscr D_{j,a}g)e^{X_a}]
        +c_\beta\mathscr I_a^I(\mathcal A_j,g;X_a)
        +\operatorname{Err}_a\\
={}&3a_1\mu[\Phi_a(\partial_jg)e^{X_a}]
        +c_\beta\mathscr I_a^I(\mathcal A_j,g;X_a)
        +o(1)+\operatorname{Err}_a,
\end{split}
\tag{VD22}
\]

where $\operatorname{Err}_a=O(a^{1/3})$ for magnetic sources and
$O(a^{1/6})$ for the declared joint sources. Every fixed source
derivative is included. The $o(1)$ is solely an unamplified parity
matching error. The first line retains the exact finite-mesh linear
term and therefore avoids that qualitative error entirely.

The number $3a_1$ is the contribution of the explicit linear Walsh
sector, not the total descendant coefficient of $U_j$. The
cubic/quintic sector can still carry an enhanced derivative response.
Assigning it zero from its reflection parity would repeat the gap
that SL24 kept explicit.

## 6. A pure-divergence obstruction at every positive coupling

For a finite spin polynomial $F=\sum_A\widehat F(A)\sigma_A$ and
a nonempty finite shape $Q$, define its translation-orbit sum

\[
\mathfrak s_Q(F)=\sum_{A\in\{Q+x:x\in\mathbb Z^3\}}
                                      \widehat F(A).
\tag{VD23}
\]

Only finitely many summands are nonzero. Translation permutes that
orbit, so $\mathfrak s_Q(\tau_vF-F)=0$. The functional therefore
annihilates every finite sum of local translation differences,
including sums with arbitrary finite shifts. The same conclusion
holds if only parity-preserving shifts are allowed.

Fix $k\ne j$ and choose the cubic shape

\[
Q_{jk}=\{0,-3e_j,-2e_j-e_k\}.
\tag{VD24}
\]

In every monomial of $V_{j,3}(0)$ there is exactly one even-parity
vertex, the moved spin, and two odd-parity vertices. In a monomial
translated from $Q_{jk}$, the moved spin must thus correspond to
the vertex $0$. To obtain the displacement $-3e_j$ from that
vertex, the moved spin must be at $2e_j$: it lies in $N+\{\pm e_j\}$,
and the other vertex lies in $N$. This forces the differentiated
neighbor to be $e_j$ and its displacement to be $+e_j$. The last
vertex is then $-e_k$. Thus the only contributing term is the
$+\frac12$ term obtained by differentiating the star triple
$\{e_j,-e_j,-e_k\}$ toward $2e_j$. Hence

\[
\boxed{\mathfrak s_{Q_{jk}}(V_{j,3})=\frac12,\qquad
\mathfrak s_{Q_{jk}}(\mathcal A_j)=\frac12,\qquad
\mathfrak s_{Q_{jk}}(\mathsf T_jm)
=\frac{a_3}{2}
=-\frac{t^3}{8(1+3t^2)}\ne0.}
\tag{VD25}
\]

The linear and quintic terms cannot enter a cubic Walsh coefficient.
Consequently neither $\mathcal A_j$ nor $\mathsf T_jm$ is a finite
sum of pure lattice differences at any $\beta>0$, including the
actual critical coupling. In particular the tempting replacement
$\mathsf T_jm=D_jm$ modulo pure differences is false: $D_jm$ itself
is a translation difference, while VD25 remains nonzero.

This has no algebraic exceptional-coupling qualification. It is also
strictly narrower than a contact-plus-divergence obstruction. The
functional $\mathfrak s_Q$ does not annihilate original Gibbs
contacts, so VD25 cannot be used to prove that $U_j$ or
$\mathcal A_j$ survives after a further contact subtraction. It does
not imply nonzero magnetic response or a new relevant continuum
vector.

## 7. The resulting stress interface

For the magnetic sources of SL26 let

\[
\mathcal Y_a^I(v,H_z)
=\frac{b_a}{a}\sum_{u\in I,j}v_j(au)H_z(au)\mathcal A_j(u).
\tag{VD26}
\]

Using the notation of the preceding stress note,
$\alpha_{\rm ax}=\lambda_{q_0m_{2e_1}}$ and
$\omega=\lambda_{W_{11}}$, substitution of VD22 gives

\[
\begin{split}
\mu[\mathcal R_a^0(v)e^{X_{a,z}}]
={}&\mu[(C_a^I(v)+c_{\beta_c}\mathcal Y_a^I(v,H_z))e^{X_{a,z}}]\\
&+\left(3a_1-\frac12\right)
       \mu[\Phi_a(\operatorname{div}(vH_z))e^{X_{a,z}}]\\
&+\frac{\omega+\beta_c\alpha_{\rm ax}}2
       \mu[\Phi_a(H_z\operatorname{div}v)e^{X_{a,z}}]
       +o(1)+O(a^{1/3}).
\end{split}
\tag{VD27}
\]

All coefficients in this formula use $\beta=\beta_c$. The
equivalent remaining zero-response target is

\[
\begin{split}
&\mu[(C_a^I+c_{\beta_c}\mathcal Y_a^I)e^{X_{a,z}}]\\
&\quad-\mu\!\left[\Phi_a\!\left(
\left(\frac12-3a_1\right)\operatorname{div}(vH_z)
-\frac{\omega+\beta_c\alpha_{\rm ax}}2H_z\operatorname{div}v
\right)e^{X_{a,z}}\right]\longrightarrow0.
\end{split}
\tag{VD28}
\]

This is a local polynomial alternative to SL28's growing-boundary
interface. It uses no new mixing rate. Its enhanced unknown has
been reduced to the explicit radius-two record $\mathcal A_j$,
while the actual retained tensor and score in $C_a^I$ are unchanged.
The growing-boundary replacement can also be applied to this smaller
record, with its stated coefficient cost; doing so does not estimate
the remaining boundary response.

The exact contact identity, its fixed coefficient budget, the paid
linear descendant, and the all-positive-coupling pure-difference
obstruction are the advances here. A contact-plus-divergence
representation of $\mathcal A_j$, a quantitative descendant theorem
for its enhanced insertion, the retained signed stress estimate,
and the full conformal-limit target remain open.

## Inputs and provenance

- [Linear stress reduction][linear], SL2--SL4, SL21--SL28: the actual
  vector, retained core, source domains, trace amplitude, and initial
  derivative-scale obligation.
- [Surface Poisson contact bounds][budget], PC15--PC16: the original
  one-contact source estimate. Only its fixed-support form is needed
  for VD12; no block inverse is imported into VD8.
- [Quasilocal odd matching][matching], QM14--QM19: the unamplified
  parity fraction and reflection covariance of fixed local amplitudes.
- [Moderate contact tilts][moderate], MT3a: the previously adopted
  M0 normalization consequence $b_a\le C_Ma^{13/6}$.

The 64-configuration Walsh coefficients and the displayed orbit
witness are finite algebraic derivations. No numerical critical
coupling or unproved critical decay rate is used.

[linear]: stress-linear-reduction.md
[budget]: surface-poisson-contact-bounds.md
[matching]: quasilocal-odd-matching.md
[moderate]: moderate-contact-tilts.md
