# A degree-ten contact sector inside the retained scalar core

Date: 2026-10-28 (America/Los_Angeles). Sixth exploration batch. Author derivation, without an
independent review or a claim of literature priority. The complete unit
entry was reread. The new session-7 [observable-projection note][op] and
[quadratic score-transport note][st] were read in full before choosing
this route; their calibration and projection constructions are not
repeated here.

## 1. Result and the three normalizations

The first parity reduction of the anisotropy Hessian leaves the explicit
even scalar $D+\kappa T$. This note identifies an additional contact
sector already present in $D$. Its coefficient is nonzero at every
finite positive coupling. No thermal counterterm removes its conditional
degree-ten component. This is a microscopic $L^2$ obstruction, together
with a constructive subtraction; it is not an obstruction to continuum
thermal matching.

For either lattice parity $I$, the extracted **raw sum** is

\[
N_I(w_a)=c_\beta\sum_{x\in I}\sum_{i=1}^3w(ax)Z_{x,i},
\qquad c_\beta=\frac{a_5(\beta)^2}{3}>0,
\tag{HC1}
\]

where the ten-spin conditional products $Z_{x,i}$ are defined below.
For a fixed nonzero profile, its variance has order $a^{-3}$. Its
**white-noise normalization** is $a^{3/2}N_I(w_a)$, with strictly
positive marginal intensity. Its contribution to an **$a^2$-scaled
even field** is $a^2N_I(w_a)$, which is $O_{L^p}(a^{1/2})$ for every
fixed $p<\infty$.

The raw sum has much smaller response to selected slow sources than its
variance would suggest. At the original magnetic normalization
$\Phi_a(f)=b_a\sum_x f(ax)\sigma_x$, its magnetic entire-source response
is $O(|b_a|^{10}a^{-3})$; every magnetic moment of degree below ten has
exactly zero response. At fixed-bump variance normalization this is

\[
\mu\!\left[N_I(w_a)e^{z\cdot\Phi_a}\right]=O(a^{56/3})
\tag{HC2}
\]

uniformly on every fixed complex magnetic-source compact. Adding

\[
Y_{T,a}(g)=a^2\bigl(T_{g_a}-\mu T_{g_a}\bigr)
\tag{HC3}
\]

as an even source gives an $O(a)$ response on its paid complex
neighborhood. That rate is sharp: for real smooth compactly supported $w,g$,

\[
\boxed{
\mu\!\left[N_I(w_a)Y_{T,a}(g)^2\right]
=9a_5(\beta_c)^4v_{10}\,a\int w(z)g(z)^2\,dz+o(a),
}
\tag{HC4}
\]

where $v_{10}>0$ is an explicit local original-model expectation.
Thus the contact is not discarded as a formal null product: its first
nonzero thermal contact is retained and paid.

All infinite-volume statements below concern the prescribed critical,
zero-field, free nearest-neighbor Ising state $\mu$ on $\mathbb Z^3$.
The algebra and conditional variance bound hold also at any
$0<\beta<\infty$, and in finite free volumes when the displayed
supports and their needed neighbor stars lie inside the volume.

## 2. The retained records and an exact polynomial identity

Write

\[
H_x=\sum_{y\sim x}\sigma_y,\qquad
m_x=\tanh(\beta H_x),\qquad q_x=1-m_x^2,\qquad
\xi_x=\sigma_x-m_x,
\qquad q_*=\operatorname{sech}^2(6\beta).
\tag{HC5}
\]

Thus $q_x\ge q_*>0$. The fixed diagonal traceless basis satisfies
$\sum_\alpha q_i^\alpha q_j^\alpha=\delta_{ij}-1/3$, and
$L_\alpha=\frac12\sum_iq_i^\alpha(\tau_{e_i}+\tau_{-e_i})$.
The established [retained-response identity][retained] uses

\[
D_x=\sum_{\alpha=1}^2(L_\alpha m(x))^2
       +\frac16\sum_{u\sim x}q_u,
\qquad
T_x=\frac14\left[m_xH_x+\sigma_x\sum_{y\sim x}m_y\right].
\tag{HC6}
\]

The diagonal squares cancel exactly against the $m_u^2$ terms in
$q_u$. Consequently

\[
\boxed{
D_x=1+\frac13\sum_{i=1}^3m_{x-e_i}m_{x+e_i}
-\frac16\sum_{i<j}\sum_{s,t=\pm1}
             m_{x+se_i}m_{x+te_j}.
}
\tag{HC7}
\]

Every spin appearing in $D_x$ has the same lattice parity as $x$.
Its ordinary multilinear spin polynomial has degree at most ten. The
corresponding degree of $T_x$ is at most six. These are statements
about the exact hard-spin records, not a truncation of an action.

For six signs the symmetric odd Walsh expansion of the conditional mean
has degrees one, three and five. The coefficient of each five-neighbor
monomial is the already identified [contact-sector coefficient][contact],
CN26,

\[
a_5(\beta)
=\frac{\tanh(6\beta)-4\tanh(4\beta)+5\tanh(2\beta)}{32}
=\frac{t^5}{2(1+t^2)(1+3t^2)},\qquad t=\tanh(2\beta).
\tag{HC8}
\]

In particular $a_5(\beta)>0$ for every $\beta>0$. No numerical value
of $\beta_c$ is used.

## 3. A unique degree-ten coefficient

Let $N(x)=\{y:y\sim x\}$. For a center $x$ and axis $i$, set

\[
S_{x,i}=
\bigl(N(x-e_i)\setminus\{x\}\bigr)
\cup
\bigl(N(x+e_i)\setminus\{x\}\bigr),
\qquad
Z_{x,i}=\prod_{u\in S_{x,i}}\xi_u,
\qquad Q_{x,i}=\prod_{u\in S_{x,i}}q_u.
\tag{HC9}
\]

The two five-element sets in $S_{x,i}$ are disjoint. All ten sites
have the parity of $x$. Explicitly, after translating $x$ to zero,

\[
S_{0,i}=\{-2e_i,2e_i\}
\cup\{se_i+te_j:s,t=\pm1,\ j\ne i\}.
\tag{HC10}
\]

In HC7, the monomial $\sigma_{S_{x,i}}$ occurs with coefficient
$c_\beta=a_5^2/3$: choose the degree-five monomial omitting $x$
from each of $m_{x-e_i}$ and $m_{x+e_i}$.

This coefficient cannot be supplied by another term of $D_y$. The
support has coordinate width four along axis $i$, containing both
$x-2e_i$ and $x+2e_i$. A product of conditional means at two
different-axis neighbors of a center has coordinate width at most
three in every direction. For an opposite-axis pair, width four fixes
both its axis and its midpoint. Finally, the product in HC9 has degree
ten, the maximal degree of $D$, so changing from spins to centered
spins cannot receive a contribution from any higher-degree monomial.
Thus in any finite weighted sum $D_w=\sum_xw_xD_x$, the coefficient
of $\prod_{u\in S_{x,i}}\xi_u$, after the opposite parity is fixed,
is exactly $c_\beta w_x$.

The same geometry shows that the sets $S_{x,i}$ are all distinct.
Conditional on one lattice parity, the other parity consists of
independent signs. Products of different subsets of centered signs are
orthogonal, even when the subsets overlap.

### 3.1 The exact conditional projection and variance floor

Fix a parity $I$, and condition on $I^c$. Let $K$ be a finite
observable whose polynomial in the $I$-spins has degree below ten
for every fixed exterior record. In particular, any weighted sum of
the $T_x$, any nearest-neighbor energy counterterm, and any even
spin polynomial of total degree at most eight is allowed. Define

\[
U=D_w+K,
\qquad N_I(w)=c_\beta\sum_{x\in I}\sum_iw_xZ_{x,i}.
\tag{HC11}
\]

The component of $U$ on the designated conditional degree-ten
products is exactly $N_I(w)$. Therefore

\[
\begin{split}
\mu[N_I(w)\mid I^c]&=0,\\
\mu[N_I(w)^2\mid I^c]
 &=c_\beta^2\sum_{x\in I,i}w_x^2Q_{x,i},\\
\mu[N_I(w)(U-N_I(w))\mid I^c]&=0.
\end{split}
\tag{HC12}
\]

This is a conditional orthogonal projection, not just a variance
estimate. It identifies exactly which component is being subtracted.
It also proves $\mu[N_I(w)K]=0$.

In the homogeneous infinite state, translation and cubic invariance
give

\[
v_{10}=\mu Q_{0,1}\in[q_*^{10},1],\qquad
\operatorname{Var}N_I(w)=3c_\beta^2v_{10}\sum_{x\in I}w_x^2.
\tag{HC13}
\]

If $K$ has conditional degree below ten for either choice of parity,
apply HC12 on the parity carrying at least half of the squared weight:

\[
\boxed{
\operatorname{Var}(D_w+K)
\ge\frac32c_\beta^2v_{10}\sum_xw_x^2.
}
\tag{HC14}
\]

The finite-volume uniform version replaces $v_{10}$ by
$q_*^{10}$. In particular, HC14 holds for
$D_w+\sum_xk_xT_x$, with arbitrary real coefficients $k_x$, not
only a common $\kappa$. Its coefficient is independent of those
counterterms. This does not say that a source-calibrated thermal
residual has a nonzero macroscopic limit: HC14 is an extensive
microscopic variance statement.

For later use, HC12 also gives the exact cross formula

\[
\mu[N_I(g)D_w]
=3c_\beta^2v_{10}\sum_{x\in I}g_xw_x.
\tag{HC15}
\]

## 4. Exact weak response and all magnetic derivatives

For a finite set $A$ of sites of one parity, define the product of
coordinate half-differences

\[
\partial_A^B=\prod_{u\in A}\partial_u^B,\qquad
\partial_u^B F=\frac{F(\sigma^{u,+})-F(\sigma^{u,-})}{2}.
\tag{HC16}
\]

The product notation means composition of the commuting linear
operators. Conditional independence gives

\[
\mu\!\left[\Bigl(\prod_{u\in A}\xi_u\Bigr)F\right]
=\mu\!\left[\Bigl(\prod_{u\in A}q_u\Bigr)\partial_A^B F\right].
\tag{HC17}
\]

For a magnetic source $X_h=\sum_uh_u\sigma_u$, including complex
coefficients, this is the exact identity

\[
\boxed{
\mu[Z_{x,i}e^{X_h}]
=\left(\prod_{u\in S_{x,i}}\sinh h_u\right)
  \mu\!\left[Q_{x,i}
       e^{\sum_{u\notin S_{x,i}}h_u\sigma_u}\right].
}
\tag{HC18}
\]

No complex conditional denominator is introduced. All collisions and
local source contacts are kept by the finite differences.

Assume the original one-bump M0 bound, with the same $b_a$ throughout:
for one fixed nonzero $\rho\ge0$ in $C_c^\infty(\mathbb R^3)$ and the
original mesh set $\mathcal A$,

\[
\sup_{a\in\mathcal A}
\mu\!\left[\left(b_a\sum_x\rho(ax)\sigma_x\right)^2\right]\le M<\infty.
\tag{HC18a}
\]

The previously paid translated-cube extension and magnetic Gaussian
envelope control every fixed Schwartz source. For fixed Schwartz
$w,f_1,\ldots,f_n$, HC18, $\mu Q_{x,i}\le1$, and
$|\sinh z|\le |z|e^{|z|}$ give, uniformly on $\|z\|_1\le R$,

\[
\boxed{
\left|\mu\!\left[N_I(w_a)
          e^{\sum_jz_j\Phi_a(f_j)}\right]\right|
\le C_R |b_a|^{10}a^{-3}.
}
\tag{HC19}
\]

The constants depend on the fixed profiles, M0, and the source compact.
Compact support is unnecessary: the sum of the absolute Schwartz
weights is $O(a^{-3})$, and the common magnetic envelope bounds the
remaining expectation uniformly in the translated ten-site set.

Every fixed magnetic derivative obeys HC19 on a smaller source compact,
by Cauchy's formula. More precisely, if $F$ is any spin polynomial of
total degree below ten, $\partial_{S_{x,i}}^B F=0$, so

\[
\mu[N_I(w)F]=0.
\tag{HC20}
\]

For ten linear fields the first nonzero derivative is also explicit:

\[
\mu\!\left[N_I(w_a)\prod_{j=1}^{10}\Phi_a(f_j)\right]
=c_\beta b_a^{10}v_{10}
\sum_{x\in I,i}w(ax)
\sum_{\pi:\{1,\ldots,10\}\simeq S_{x,i}}
          \prod_{j=1}^{10}f_j(a\pi(j)).
\tag{HC21}
\]

At the original fixed-positive-bump variance normalization
$b_a=\mu[(\sum_x\rho(ax)\sigma_x)^2]^{-1/2}$, the older critical
lower two-point estimate already gives $b_a\le Ca^2$ and the rate
$O(a^{17})$. During integration we adopted the stronger original-state
[reflected-current variance bound][boundary], BL5--BL11, which gives
$V(B_R)\ge cR^{13/3}$ without a pressure premise. Positivity and an
interior cube where $\rho$ is bounded below transfer this to every
sufficiently small real mesh. Thus $b_a\le Ca^{13/6}$ and HC19 improves
to the displayed $O(a^{56/3})$. The source and the positive-bump transfer
are also recorded in [moderate contact tilts](moderate-contact-tilts.md),
MT3a. This rate concerns the raw sum $N_I$. Multiplying it by $a^{3/2}$
or $a^2$ multiplies the response by that additional power. No exponent
existence or thermal projection is assumed.

## 5. Joint magnetic and thermal sources: a sharp $O(a)$ raw response

Let $Y_{T,a}(g)$ be HC3. The [local-even Laplace theorem][laplace]
supplies a common complex neighborhood for any fixed finite vector of
such centered thermal fields, jointly with magnetic-source compacts.
This source scope is essential: a raw unscaled extensive thermal
Laplace variable is not included.

For $X_a=z\cdot\Phi_a$ and a finite vector of thermal sources, write

\[
L_a=X_a+\sum_\ell s_\ell Y_{T,a}(g_\ell).
\tag{HC22}
\]

Take $\|z\|_1\le R$ and $\|s\|_1\le r$, with $r>0$ inside
the paid even-source neighborhood. Then

\[
\boxed{
|\mu[N_I(w_a)e^{L_a}]|
\le C_{R,r}a^{-3}
       \bigl(|b_a|^{10}+a^2|b_a|^4+a^4\bigr).
}
\tag{HC23}
\]

Every fixed mixed derivative obeys the same bound on smaller parameter
sets. At variance normalization the right side is $O(a)$.

Here is the finite local calculation. Fix $A=S_{x,i}$, and separate
the exponent as

\[
L_a=L_{A^c}+\sum_{u\in A}h_u\sigma_u+V_A,
\tag{HC24}
\]

where $L_{A^c}$ is independent of the $A$-spins. Put into $V_A$
only thermal records whose fixed local supports meet $A$. There are
boundedly many such translates. Thus $\|V_A\|_\infty\le Cra^2$,
and as a polynomial in the $A$-spins its degree is at most six.
Also $\max_{u\in A}|h_u|\le C_R|b_a|$.

Expand

\[
e^{V_A}=1+V_A+\mathcal R_A,
\qquad \|\mathcal R_A\|_\infty\le C_r a^4.
\tag{HC25}
\]

The tenfold difference of the first term has ten factors $\sinh h_u$.
For the linear term expand $V_A$ in Walsh monomials on $A$. A
monomial of degree at most six leaves at least four factors $\sinh h_u$, while its other factors are $\cosh h_u$. The sum
of its finitely many coefficient absolute values is at most
$2^{10}\|V_A\|_\infty$. The remainder is bounded directly because
$\partial_A^B$ has sup-norm operator bound one. Consequently

\[
\left|\partial_A^B
       e^{\sum_{u\in A}h_u\sigma_u+V_A}\right|
\le C_{R,r}\bigl(|b_a|^{10}+a^2|b_a|^4+a^4\bigr).
\tag{HC26}
\]

The common magnetic/even Laplace envelope bounds
$\mu e^{\operatorname{Re}L_{A^c}}$ uniformly: removing the bounded
local exponent in HC24 changes it by at most a fixed factor. Apply
HC17 and sum the absolute weights to prove HC23. This argument never
uses GHS for a multispin tilted state.

### 5.1 Exact thermal-square contact and its leading coefficient

For arbitrary finite weights $g_x$, regroup the exact thermal density
as

\[
T_g=\frac14\sum_y m_y
                 \sum_{v\sim y}(g_y+g_v)\sigma_v.
\tag{HC27}
\]

Each summand is an even polynomial on the six-neighbor star $N(y)$.
Its degree-six coefficient, multiplying $\sigma_{N(y)}$, is

\[
\theta_y(g)=\frac{a_5}{4}
                     \left(6g_y+\sum_{v\sim y}g_v\right).
\tag{HC28}
\]

Indeed each degree-five monomial in $m_y$ can make degree six only
by multiplying the missing neighbor spin.

The following elementary geometry makes the next calculation exact.
For $p=x-e_i$, $q=x+e_i$, the set $A=S_{x,i}$ has five sites in
each of $N(p)$ and $N(q)$. Every other nearest-neighbor star meets $A$ in at most two sites. To see the latter assertion, distinct
stars intersect only when their centers are at lattice distance two;
the intersection then has one or two sites. A third center at distance
two from both $p$ and $q$ must be $x\pm e_j$, $j\ne i$.
Its two intersections both contain the removed site $x$, leaving
only two sites of $A$ in total. Therefore the only two stars whose
union covers all ten sites of $A$ are $N(p)$ and $N(q)$.

For their product to depend on all five nonshared sites on each side,
each even star polynomial must use its degree-six term. Their shared
spin $\sigma_x$ cancels, leaving exactly $\sigma_A$. All other
products are killed by $\partial_A^B$. Thus for any $g,h$,

\[
\boxed{
\mu\!\left[Z_{x,i}
      (T_g-\mu T_g)(T_h-\mu T_h)\right]
=v_{10}\bigl[
\theta_{x-e_i}(g)\theta_{x+e_i}(h)
+\theta_{x+e_i}(g)\theta_{x-e_i}(h)\bigr].
}
\tag{HC29}
\]

The centering does not alter the answer because the one-thermal
response is exactly zero. This argument also excludes contributions
from degree-twelve products: if their two stars covered $A$, they
would have to be the just identified pair, whose shared spin reduces
the relevant product to degree ten.

For $g_a(y)=g(ay)$, smoothness gives

\[
\theta_y(g_a)=3a_5g(ay)+O(a^2),
\quad
\theta_{x-e_i}(g_a)\theta_{x+e_i}(g_a)
=9a_5^2g(ax)^2+O(a^2),
\tag{HC30}
\]

with a fixed summable envelope for Schwartz profiles. The exact
parity density is one half. Multiplying HC29 by $c_\beta a^4w(ax)$
and summing $x\in I$, $i=1,2,3$, proves HC4, since

\[
2c_\beta\cdot9a_5^2\cdot\frac32
=9a_5^4.
\tag{HC31}
\]

More generally the same coefficient multiplies
$a\int wgh$ for two distinct thermal tests. If $w\ge0$ and
$\int wg^2>0$, HC4 is a strictly positive leading contact. Hence
the $O(a)$ rate for the raw sum in HC23 cannot be improved uniformly
over its full thermal-source derivative family without an additional
contact correction.

### 5.2 Why the raw-response scope cannot be enlarged indiscriminately

The degree-ten core itself behaves differently from the degree-six
thermal source. Define

\[
Y_{D,a}(w)=a^2(D_{w_a}-\mu D_{w_a}).
\tag{HC32}
\]

HC15 gives exactly

\[
\mu[N_I(w_a)Y_{D,a}(w)]
=3c_\beta^2v_{10}a^2\sum_{x\in I}w(ax)^2
\sim\frac32c_\beta^2v_{10}a^{-1}\int w^2.
\tag{HC33}
\]

Thus HC23 is not a raw-sum null-response theorem against arbitrary
even-core sources. The source degree matters. This is compatible with
$a^2N_I\to0$: after the same $a^2$ factor is also applied to the
noise insertion, HC33 becomes $O(a)$.

## 6. Exact covariance support and the contact-noise law

The finite block $S_{x,i}$ is an independent set. Since $m_u$ is
measurable outside that block and its spins are conditionally
independent,

\[
\mu[Z_{x,i}\mid\sigma_{S_{x,i}^c}]=0.
\tag{HC34}
\]

Thus these are fixed bounded block contacts, to which the existing
[joint contact-Gaussian theorem][contact] applies. We identify their
covariance rather than rederive that theorem.

Same-center-parity orthogonality has already shown

\[
\mu[Z_{0,i}Z_{z,j}]=0
\quad\text{for even-parity }z\text{ unless }z=0,\ i=j,
\qquad \mu Z_{0,i}^2=v_{10}.
\tag{HC35}
\]

For opposite center parities, a covariance can be nonzero only if

\[
S_{0,i}\subset N(S_{z,j}),\qquad
S_{z,j}\subset N(S_{0,i}).
\tag{HC36}
\]

For example, condition on the parity opposite $S_{0,i}$. If a site
of $S_{0,i}$ is outside $N(S_{z,j})$, the second record is
independent of that spin, and its centered factor integrates to zero.
Exchange the two records for the other inclusion.

HC36 forces $i=j$ and $z$ to be a nearest-neighbor vector. Here
are the two elementary steps.

If $i=j$, put $A=S_{0,i}$, so $S_{z,i}=A+z$. The inclusion
$A+z\subset N(A)$ implies for every vector $v$

\[
h_A(v)+z\cdot v\le h_A(v)+\|v\|_\infty.
\tag{HC37}
\]

The support function identity for the neighbor set is exact. Taking
the supremum over $\|v\|_\infty\le1$ gives $\|z\|_1\le1$.
Opposite parity excludes zero.

If $i\ne j$, the extrema $\pm2e_i\in S_{0,i}$ and the width two
of $S_{z,j}$ along coordinate $i$ force $z_i=0$. A neighbor of $2e_i$ in $S_{z,j}$ must then be exactly $e_i$. From HC10 this
forces $z=\pm e_j$. But $S_{z,j}$ then contains $\pm3e_j$,
which has no nearest neighbor in $S_{0,i}$, whose coordinate-
$j$ range is $[-1,1]$. This contradicts the reverse inclusion.

Define the two finite original-model expectations

\[
c_\parallel=\mu[Z_{0,1}Z_{e_1,1}],\qquad
c_\perp=\mu[Z_{0,1}Z_{e_2,1}].
\tag{HC38}
\]

Cubic symmetry identifies the other allowed values. These constants
have the exact finite conditional formula

\[
\mu[Z_{0,i}Z_{e_k,i}]
=\mu[Q_{0,i}\,\partial_{S_{0,i}}^BZ_{e_k,i}],
\tag{HC39}
\]

where the difference on the right is an explicit average over the
$2^{10}$ assignments of those ten spins. This retains the cross
covariances; no independence or sign is asserted for them.

Let $\mathcal N_x=c_\beta\sum_iZ_{x,i}$, so HC1 is its parity
sum. Its covariance kernel is exactly

\[
\mu[\mathcal N_0\mathcal N_z]=
\begin{cases}
v_0=3c_\beta^2v_{10},&z=0,\\
v_1=c_\beta^2(c_\parallel+2c_\perp),&|z|_1=1,\\
0,&\text{otherwise}.
\end{cases}
\tag{HC40}
\]

The two parity white-noise fields $a^{3/2}N_I$ therefore have
intensity matrix

\[
\boxed{
\gamma=\frac12
\begin{pmatrix}
v_0&6v_1\\
6v_1&v_0
\end{pmatrix}.
}
\tag{HC41}
\]

Each marginal intensity $v_0/2$ is strictly positive. Positive
semidefiniteness gives $6|v_1|\le v_0$. The total unmasked noise has
intensity $v_0+6v_1\ge0$; strict positivity of this particular sum
and the sign of $v_1$ are not claimed here.

By the cited contact theorem, the two noise fields converge on all
small real meshes as tempered distributions, with their complete
joint analytic source functions and every fixed mixed moment. They
are asymptotically independent of any joint magnetic/even-core
subsequential limit in the paid source neighborhood. All these contacts
are even under global spin reversal, so the comparison error supplied
by that theorem is

\[
O\!\left(a+a^{1/2}+|b_a|a^{-3/2}\right)
\tag{HC42}
\]

when $a^2$-scaled local-even fields and magnetic fields are included.
At variance normalization this is $O(a^{1/2})$. HC42 concerns the
normalized white-noise source, and should not be substituted for the
sharper raw-insertion bounds HC19 and HC23.

## 7. Constructive subtraction and its precise boundary

For one chosen parity set

\[
R_I(w)=D_w-N_I(w).
\tag{HC43}
\]

HC12 makes this the exact removal of the designated degree-ten
conditional component. It leaves every coefficient of $T$ untouched
and is orthogonal to $N_I(w)$ under the original law. It is not an
assertion that all degree-ten terms of $D_w$ have been removed.

The existing contact concentration bound gives, for fixed Schwartz
profiles and every finite $p$,

\[
\|a^2N_I(w_a)\|_p\le C_{p,w}a^{1/2},\qquad
\mu e^{t a^2N_I(w_a)}\le e^{C_wt^2a}.
\tag{HC44}
\]

Hence replacing $D$'s $a^2$-scaled field by HC43 changes every
fixed joint magnetic/even source function, and every fixed mixed
derivative on a smaller paid neighborhood, by $O(a^{1/2})$.
One proof uses the exponential difference formula, Hölder, HC44,
and the original magnetic/even source envelope. No independence
approximation is needed for this replacement.

One may instead subtract both parity sums to obtain a translation-
covariant local record $D_x-\mathcal N_x$. The same weak magnetic,
thermal-source, and $a^2$-field replacement bounds follow by the
triangle inequality. The two subtractions are not mutually orthogonal;
HC40–HC41 specify their cross term. In particular, simultaneous
subtraction is not described as two commuting conditional projections.

The exact construction establishes an additional Gaussian contact
sector inside the already retained core. It explains why even a
successful magnetic response reduction can leave an extensive
microscopic Fisher residual, and it identifies a positive second
thermal contact that must not be silently dropped. After this
subtraction the signed long-distance component of $D+\kappa T$
remains unidentified. No common thermal matching coefficient,
critical-manifold differentiability, stress Ward identity, fixed-power
limit, or full conformal conclusion follows from these bounds.

## Sources and scope

* [Retained scalar response][retained] and [even-core thermal envelope][core]
  supply the exact $D,T$ records and their first-response setting.
  The polynomial cancellation HC7 and the specified degree-ten sector
  are derived here.
* [Contact Gaussian sector][contact], CN2–CN11 and CN26, supplies the
  general block-contact theorem and the already computed positive
  degree-five coefficient. Its quadratic-noise application is a
  different, earlier sector. No general contact limit theorem is
  claimed anew here.
* [Even-core Laplace control][laplace], EA26–EA27, supplies the joint
  local-even/magnetic exponential neighborhood used in HC23 and
  HC44. It is not a fixed neighborhood in an unscaled bulk score.
* The new session-7 [observable projection by heatbath energy][op]
  works under the actual quartic sign law and gives block/Poisson
  certificates; [score transport][st] reduces the physical hardening
  insertion exactly to quadratic mass/energy responses. Those results
  do not identify the signed thermal component considered here, and
  their conditional projection criteria are not assumed to converge.

[retained]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/retained-scalar-response.md
[core]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/even-core-thermal-envelope.md
[contact]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/contact-gaussian-sector.md
[laplace]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/even-core-laplace-control.md
[op]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/observable-projection-energy.md
[st]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/score-transport-identities.md
[boundary]: https://github.com/TheorySwampland/ising-model-cache/blob/1ea8efde0e28fa41e1b2ce3ea51363e964b1cf6c/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md
