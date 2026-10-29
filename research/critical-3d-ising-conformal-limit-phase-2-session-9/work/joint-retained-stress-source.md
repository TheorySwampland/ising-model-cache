# Joint retained stress sources: the anisotropic bound and the scalar variance test

Date: 2026-10-28 (America/Los_Angeles). Tenth exploration batch,
starting from `main@0b0279a3e709174b94e363dde490f7096df736fb`.
The complete [ENTRY.md](../ENTRY.md) and repository guide were read.
These are exploratory author derivations, without independent
certification, formal verification, or a literature-priority claim.

**Eleventh-batch continuation.** [The retained tensor hierarchy](retained-stress-hierarchy.md)
pays every fixed number of actual tensor insertions, with complete
conditional covariance/collision terms and \(O(a^2)\) source errors.
[Trace current avoidance](trace-current-avoidance.md) converts JW30a's
scalar deficit into an exact original-current weighted avoidance
criterion, and gives a two-root local-limit sufficient condition.
That collision condition remains unproved; the quadratic formula here
does not require it.

## 1. What is now controlled

The preceding [retained-source theorem][source] treated magnetic
sources and one large retained stress insertion. Here fixed
local-even sources are included in their established Laplace
neighborhood. There are two distinct conclusions.

First, the **actual tracefree tensor** has a signed-array $L^2$
bound at the $a^{-3/2}$ scale. Conditional expectation preserves
that bound. A scalar-pressure-corrected replacement of the complete
induced source by its conditional mean therefore costs only
$O(a^{1/2})$ against one tracefree retained tensor. This is a
joint-source estimate, not merely a raw-noise statement.

The trace has a different obstruction. An explicit bounded even
contact can make the second derivative of that source-replacement
error equal the variance of an actual $a^2$ trace field, up to
$O(a)$. Vanishing of this test on all real meshes is equivalent to
a precise axial-pair susceptibility deficit. That deficit remains
unproved under ordinary M0.

Second, retaining the **full conditional quadratic source action**
repairs the comparison for the full tensor and canonical retained
score. The source is then a specified finite-range quadratic
polynomial in the magnetic and even source parameters. A scalar
cubic pressure is kept separately. Both large-insertion errors are
$O(a^2)$. The full original stress residual has a corresponding
finite conditional response formula through source degree two,
also with $O(a^2)$ error. The quadratic Boolean collision in the
score is explicit and cannot in general be dropped with even
sources.

These conclusions reduce the source problem to finite local
objects. They do not prove a signed stress response vanishes,
identify a continuum stress tensor, or prove the conformal limit.

## 2. Fixed original law, conditional product kernel, and sources

Let $\mu$ be the prescribed critical zero-field nearest-neighbor
free Ising state. Fix one checkerboard parity $I$, put $J=I^c$,
and write $\mu=\nu K$, where
$K=\mu[\,\cdot\mid\sigma_J]$. As before,

\[
m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\qquad
q_x=1-m_x^2\ge q_*:=\operatorname{sech}^2(6\beta_c),\qquad
\xi_x=\sigma_x-m_x.
\tag{JW1}
\]

For finitely many fixed bounded local even records $F^\alpha$ and
fixed Schwartz profiles, take

\[
\begin{split}
X_a(z,s)&=\Phi_a(H_z)
 +\sum_\alpha s_\alpha\mathcal E_a^{F^\alpha}(h_\alpha),\\
\Phi_a(H)&=b_a\sum_xH(ax)\sigma_x,\qquad
\mathcal E_a^F(h)=a^2\sum_xh(ax)(F_x-\mu F),\\
Y_a&=KX_a,\qquad V_a=\log Ke^{X_a}.
\end{split}
\tag{JW2}
\]

Fixed periodic masks are allowed. Magnetic parameters range over
arbitrary fixed complex compacts. Even parameters remain in a
fixed sufficiently small complex neighborhood, with reserve for
the Hölder powers used below. All source records, supports and
parameter dimensions are fixed as $a\to0$.

We use the previously adopted original-state inputs: M0 and its
consequence $b_a\le C_Ma^{13/6}$; the original odd moment and
exponential comparison; and the centered local-even exponential
bound [EA2--EA4][even]. In particular

\[
\lambda_a:=b_a+a^2\le C_Ma^2.
\tag{JW3}
\]

No assertion about ferromagnetism or a covariance inequality under
the nonlinear retained source is made. Conditional Jensen gives
the needed original-state envelope directly:

\[
\nu e^{r\operatorname{Re}Y_a}
\le\mu e^{r\operatorname{Re}X_a}
\tag{JW4}
\]

for every fixed real $r$ permitted by the reserved source domain.

## 3. A signed $L^2$ bound for the complete tracefree tensor

Keep the actual tensor and its actual grids from SP2--SP3:

\[
Q_{ii}^0(ax)=\frac{\beta_c}{2}
 (1-\sigma_{x-e_i}\sigma_{x+e_i}),\qquad
Q_{ij}^0\!\left(a(x+(e_i+e_j)/2)\right)
=\frac{\beta_c}{2}
 (\sigma_{x+e_i}\sigma_{x+e_j}-\sigma_x\sigma_{x+e_i+e_j}).
\tag{JW5}
\]

Let $h$ be a finite symmetric tensor array, diagonals on vertices
and offdiagonals on their plaquettes, with
$\sum_i h_{ii}(ax)=0$ at every vertex. Then

\[
\boxed{
\operatorname{Var}_\mu\mathcal T_a^0(h)
\le C_{\beta_c}\!\left(
\sum_{x,i}|h_{ii}(ax)|^2+
\sum_{x,i<j}|h_{ij}(a(x+(e_i+e_j)/2))|^2\right).}
\tag{JW6}
\]

There is no positivity restriction on the arrays.

### Axial orientation differences

Set $A_i(x)=\sigma_{x-e_i}\sigma_{x+e_i}$ and
$D_{ij}(x)=A_i(x)-A_j(x)$. The diagonal-plane slicing argument
recorded for face-diagonal differences in B4.13--B4.16 of
[the curvature note][curvature] applies to these specified axial
records as well. Its needed hypotheses can be checked directly:

- Reflection interchanging coordinates $i,j$ sends $D_{ij}$ to
  its negative at the reflected anchor.
- In the normal coordinate $x_i-x_j$, every spin in the record
  lies within one unit of its anchor.
- $D_{ij}=D_{ik}-D_{jk}$ holds pointwise.
- The original Lebowitz/infrared bound gives
  $|\mu[D_{ij}(0)D_{ij}(n(1,1,1))]|\le C(1+|n|)^{-2}$.

For completeness, in one parity of the normal coordinate collect
arbitrary finite tangential profiles into a layer vector $X_n$.
Its covariance matrices $C_n=\mu[X_0X_n^{\mathsf T}]$ obey
$C_{-n}=C_n=C_n^{\mathsf T}$ and
$-C_0\preceq C_1\preceq C_0$. Reflection positivity gives
$A_n=-C_n\succeq0$ for $n\ge2$: all constituent spins then lie
strictly on the appropriate side of the reflecting plane.
Positivity of the covariance of consecutive-layer averages yields
$\sum_{n\ge2}A_n\preceq3C_0/2$. The ordinary matrix Fourier
density is consequently between zero and $6C_0$.

Matrix Parseval and the two normal parity classes bound the full
variance by twelve times the sum of same-layer variances. Apply
this to $D_{ik}$ and $D_{jk}$ in the identity for $D_{ij}$. The
second slicing leaves lines parallel to $(1,1,1)$; the displayed
summable covariance kernel and one-dimensional Schur give

\[
\operatorname{Var}\sum_x u_xD_{ij}(x)
\le C\sum_x|u_x|^2.
\tag{JW7}
\]

The argument uses ordinary covariance forms between slicing steps,
not a product of different reflection-positive forms. All short
lags, overlaps and repeated spins remain in the finite constants.

### Assemble the actual tensor

The inherited actual-plaquette shear bound B4.11 supplies the same
signed estimate for each offdiagonal component of (JW5). For the
diagonal part, pointwise tracefreeness gives

\[
\sum_i h_{ii}A_i
=\frac13\sum_{i<j}(h_{ii}-h_{jj})(A_i-A_j).
\tag{JW8}
\]

Use (JW7), the shear estimate, and the finite-sum Cauchy inequality.
This proves (JW6). The tensor's mean is zero by cubic symmetry.
Conditional expectation contracts $L^2$, so for a fixed smooth
compact or Schwartz tracefree test,

\[
\|K\mathcal T_a^0(h)\|_2
\le\|\mathcal T_a^0(h)\|_2\le C_h a^{-3/2}.
\tag{JW9}
\]

Only an $L^2$ estimate is asserted here. No higher-moment analogue
of (JW6) is needed in the source argument. Together with SP8 this
identifies the raw tracefree variance scale, but its use below is
the stronger weighted-source consequence.

## 4. The centered conditional source defects

Use the explicit conditional cumulants

\[
A_{a,2}=\tfrac12\kappa_2^K(X_a),\qquad
A_{a,3}=\tfrac16\kappa_3^K(X_a),\qquad
P_{a,3}=\nu A_{a,3},\qquad Z_a=Y_a+A_{a,2}.
\tag{JW10}
\]

These are finite-range retained functions, polynomial of the stated
degree in $(z,s)$. They include all cross-cumulants. For example,
write $X_a=\sum_\ell c_\ell B_\ell$, with each $B_\ell$ a magnetic
spin or an even local source record. Then

\[
A_{a,2}=\frac12\sum_{\ell,m}
c_\ell c_m\,\kappa_2^K(B_\ell,B_m).
\tag{JW11}
\]

Only pairs whose supports in the independent $I$ spins overlap
contribute. Conditional averaging adds only the fixed neighboring
retained spins. The analogous connected-triple formula defines
$A_{a,3}$. These are complete local actions, not unspecified
continuum counterterms.

### The conditional series and its local derivative

The joint-cumulant tree inequality already adopted in FS5--FS9 of
[fixed-strength transport][strength] applies uniformly to this
conditional product law. The dependency graph joins overlapping
$I$ supports; retained spins are fixed parameters. Rooting one
label and using its Schwartz $\ell^1$ weight gives

\[
\left\|\sum_{k\ge p}\frac{\kappa_k^K(X_a)}{k!}\right\|_\infty
\le C_p\lambda_a^pa^{-3},\qquad p\ge2.
\tag{JW12}
\]

For small $a$ the series converges on every declared compact.
It initially equals the conditional logarithm near zero;
exponentiation and analytic continuation identify it with
$Ke^{X_a}$ and establish its conditional zero-freeness there.
The first-label $\ell^1$ bound permits Schwartz truncations to pass
to the limit.

For a retained Boolean derivative at $x$, a connected term can
depend on $\sigma_x$ only if one of its source labels is within a
fixed distance of $x$. Root a tree at such a label. The extra
choice of that label contributes only a polynomial factor in the
order, absorbed by the convergent geometric bound. Consequently,
for a fixed rapidly decaying envelope $p_x$ formed from finite
shifts of the absolute source profiles,

\[
|\partial_xY_a|\le C\lambda_ap_x,\quad
|\partial_x A_{a,2}|\le C\lambda_a^2p_x,\quad
|\partial_x(V_a-Y_a-A_{a,2})|
\le C\lambda_a^3p_x.
\tag{JW13}
\]

This follows from the absolute connected-tuple bound before terms
are combined. It requires no derivative of a critical Gibbs state.

### First centered defect: mean source

Put

\[
c_a=\nu(V_a-Y_a),\qquad W_a=V_a-Y_a-c_a.
\tag{JW14}
\]

The centered quadratic cumulant has the following original-state
moment budgets:

| Quadratic source type | Centered record and coefficient | Size |
| --- | --- | --- |
| magnetic--magnetic | $b_a^2/a^2$ times a centered $a^2$ even field | $O(b_a^2a^{-2})$ |
| magnetic--even | $a^2$ times a $b_a$-normalized odd field | $O(a^2)$ |
| even--even | $a^2$ times a centered $a^2$ even field | $O(a^2)$ |

Each assertion follows by expanding the finite overlapping offsets
in (JW11); spin-flip parity identifies the appropriate inherited
envelope. The $k\ge3$ conditional tail is $O_\infty(a^3)$ by
(JW12). Therefore, for every fixed $p,r$ in the declared source
domain,

\[
\boxed{
|c_a|\le Ca,\qquad
\nu[|W_a|^p e^{r|W_a|}]\le C_{p,r}a^{2p}.}
\tag{JW15}
\]

Hölder with (JW4) also pays fixed mixed exponential weights in
$Y_a$. This is the weighted joint-source fact needed below.

### Second centered defect: quadratic retained source

There is a stronger remainder after retaining $A_{a,2}$ and its
scalar cubic pressure:

\[
R_{a,3}=V_a-Y_a-A_{a,2}-P_{a,3}.
\tag{JW16}
\]

The centered cubic term has the following budgets according to its
number of magnetic factors:

| Magnetic factors | Spin parity | Centered scale |
| --- | --- | --- |
| 3 | odd | $b_a^2$ times a $b_a$-normalized odd field |
| 2 | even | $b_a^2$ times a centered $a^2$ even field |
| 1 | odd | $a^4$ times a $b_a$-normalized odd field |
| 0 | even | $a^4$ times a centered $a^2$ even field |

The original odd/even envelopes and $b_a\le Ca^2$ pay all four
rows. The $k\ge4$ tail is $O_\infty(a^5)$. Hence

\[
\boxed{
|P_{a,3}|\le Ca^3,\qquad
\nu[|R_{a,3}|^p e^{r|R_{a,3}|}]
\le C_{p,r}a^{4p},\qquad
|\partial_xR_{a,3}|\le Ca^6p_x.}
\tag{JW17}
\]

The retained source $Z_a$ has the same required exponential
envelopes: $A_{a,2}$ has scalar mean $O(a)$ and centered weighted
moments $O(a^2)$. Applying Hölder to (JW4) and that small centered
field proves the claim. All bounds above are uniform on enlarged
source compacts with the stated even-source reserve.

## 5. Tracefree source replacement and an exact trace test

For any retained insertion $B_a$, the exact difference is

\[
e^{-c_a}\mu[B_ae^{X_a}]-\nu[B_ae^{Y_a}]
=\nu[B_ae^{Y_a}(e^{W_a}-1)].
\tag{JW18}
\]

Cauchy--Schwarz uses only $\|B_a\|_2$. The weighted form of
(JW15) bounds the other factor by $Ca^2$. Thus

\[
\left|e^{-c_a}\mu[B_ae^{X_a}]-\nu[B_ae^{Y_a}]\right|
\le C a^2\|B_a\|_2.
\tag{JW19}
\]

For the actual tracefree retained tensor, (JW9) proves

\[
\boxed{
e^{-c_a}\mu[(K\mathcal T_a^0(h))e^{X_a}]
-\nu[(K\mathcal T_a^0(h))e^{Y_a}]
=O_h(a^{1/2}),\qquad \operatorname{tr}h=0.}
\tag{JW20}
\]

Every fixed joint source derivative is included by Cauchy's
formula. For a general centered tensor the available $L^2$ scale
is $a^{-2}$, leaving only an $O(1)$ bound in (JW19). The following
exact calculation identifies a real scalar obstruction behind that
difference.

### A contact whose conditional variance is a prescribed retained density

Let $F_u$ be any fixed bounded retained even record translated over
$u\in I$. Choose $c>\|F_0\|_\infty$, and set

\[
N_u=\xi_u\sigma_{u+e_1}
          \sqrt{\frac{c+F_u}{q_u}}.
\tag{JW21}
\]

This is a bounded local even contact. Its multiplier is independent
of $\sigma_u$, $KN_u=0$, and

\[
K(N_uN_v)=0\quad(u\ne v),\qquad KN_u^2=c+F_u.
\tag{JW22}
\]

The conditional independence is exact even when retained supports
overlap. Put

\[
B_a^F(h)=\sum_{u\in I}h(au)(F_u-\nu F_u),\qquad
E_a^F(h)=a^2B_a^F(h),\qquad
X_a(t)=t a^2\sum_{u\in I}w(au)N_u.
\tag{JW23}
\]

Here $Y_a(t)=0$ exactly. If $c_a(t)=\nu\log Ke^{X_a(t)}$, then

\[
\boxed{
\left.\frac{d^2}{dt^2}
\left\{e^{-c_a(t)}\mu[B_a^F(h)e^{X_a(t)}]
       -\nu[B_a^F(h)e^{Y_a(t)}]\right\}\right|_{t=0}
=\operatorname{Cov}_\nu(E_a^F(h),E_a^F(w^2)).}
\tag{JW24}
\]

The same identity holds for normalized source expectations. To
prove it, conditional centering eliminates the first derivative;
the exact conditional second moment is
$a^4\sum_Iw(au)^2(c+F_u)$. Since the insertion is centered,
its deterministic pressure part cancels and leaves precisely the
displayed covariance. Thus this is a scalar response of the actual
source experiment, not an inference from a divergent microscopic
variance. Choosing $h=w^2$ makes it nonnegative.

### The actual trace density and its susceptibility criterion

Let

\[
\tau_x=\sum_iQ_{ii}^0(ax)
=\frac{\beta_c}{2}\sum_i(1-\sigma_{x-e_i}\sigma_{x+e_i}),
\qquad F_u=\tau_u+K\tau_{u+e_1},\quad u\in I.
\tag{JW25}
\]

This $F_u$ is a specified retained even density, with
$0\le F_u\le6\beta_c$. The first summand is already retained;
the second replaces its same-$I$ pairs by products of conditional
means. The two terms allocate every trace anchor once. For fixed
smooth $h$, profile reindexing gives

\[
\left\|E_a^F(h)-a^2K\bigl(\mathcal T_a^0(h\mathrm{Id})
-\mu\mathcal T_a^0(h\mathrm{Id})\bigr)\right\|_2
\le C_h a.
\tag{JW26}
\]

Indeed the only difference is $h(a(u+e_1))-h(au)$ on the second
term. It is $a$ times a bounded smooth profile family; the original
$a^2$ local-even moment bound pays it. Also

\[
\mu\operatorname{Var}_K\mathcal T_a^0(h\mathrm{Id})
\le C_h a^{-3}.
\tag{JW27}
\]

Conditional on $J$, the trace is a sum of bounded functions of
independent $I$ spins with a fixed overlap degree, proving (JW27)
by summing the conditional covariance support. Hence its
$a^2$-normalized variance differs from that of its retained
projection by $O(a)$.

Use the contact (JW21) with the $F$ of (JW25), and test the centered
actual retained trace at $h=w^2$. The second-derivative source error
then equals

\[
\operatorname{Var}_\mu\!\left[
a^2\bigl(\mathcal T_a^0(w^2\mathrm{Id})
-\mu\mathcal T_a^0(w^2\mathrm{Id})\bigr)\right]+O_w(a).
\tag{JW28}
\]

Both (JW26) and the orthogonal conditional-variance identity are
used here; no covariance inequality for the decimated law is needed.

Define the actual trace covariance and susceptibility

\[
C_\tau(y)=\operatorname{Cov}_\mu(\tau_0,\tau_y)\ge0,
\qquad \chi_\tau(R)=\sum_{|y|_\infty\le R}C_\tau(y).
\tag{JW29}
\]

Nonnegativity follows from the original GKS inequality applied to
the axial pair sums in (JW25); the two minus signs cancel.
Lebowitz and the infrared bound give $\chi_\tau(R)\le CR$.
As for the earlier scalar-curvature criterion, positivity yields
the exact all-real-scale equivalence

\[
\boxed{
\chi_\tau(R)=o(R)
\quad\Longleftrightarrow\quad
\operatorname{Var}\!\left[a^2\sum_x h(ax)(\tau_x-\mu\tau)\right]
\longrightarrow0\quad\hbox{for every compact smooth }h.}
\tag{JW30}
\]

The upper implication uses the overlap count
$a^4 O(a^{-3})\chi_\tau(C/a)$. For the converse, choose one
nonnegative $w$ equal to one on a fixed cube and put $h=w^2$.
The pairs of sites well inside that cube give a lower bound
$c\chi_\tau(R)/R$ at $a=R^{-1}$. Floors change only fixed
constants. Consequently vanishing of the actual test (JW28) for
this one contact and positive bump already requires (JW30).

This identifies the remaining scalar issue for a linear mean-source
replacement of the trace. It does not prove the deficit, and it
does not claim that it is necessary for a quadratic retained-source
formulation. Target-power M0 with $\Delta_\sigma>1/2$ would supply
vanishing through the existing even-field estimate, but that
additional premise is not used here.

There is a sharp formulation for the entire one-insertion mean-source
comparison. On the original source domains above, the following
statements are equivalent:

\[
\begin{split}
&\chi_\tau(R)=o(R);\\
&e^{-c_a}\mu[\widehat{\mathcal T}_a^I(h)e^{X_a}]
 -\nu[\widehat{\mathcal T}_a^I(h)e^{Y_a}]\longrightarrow0
\quad\text{for every fixed tensor test and fixed joint source family},
\end{split}
\tag{JW30a}
\]

where the second statement is locally uniform in the stated source
parameters and includes all fixed source derivatives. For sufficiency,
split the actual tensor into its tracefree part and a scalar trace
test. JW20 pays the first part; JW30 gives
$a^2\|\widehat{\mathcal T}_a^I(h\mathrm{Id})\|_2\to0$ for the
second, so JW19 pays it as well. Uniform complex bounds give the
derivative assertions. For necessity, apply the second statement to
the single bounded local even contact constructed in JW21/JW25 and
the positive bump in JW28; its second derivative forces JW30.
This equivalence concerns the mean source $Y_a$ and one insertion.
The quadratic-source comparison below does not assume this deficit.

## 6. Quadratic retained sources pay the full tensor and score

For any retained insertion $B_a$,

\[
e^{-P_{a,3}}\mu[B_ae^{X_a}]-\nu[B_ae^{Z_a}]
=\nu[B_ae^{Z_a}(e^{R_{a,3}}-1)].
\tag{JW31}
\]

The weighted bound (JW17), Cauchy--Schwarz and the $Z_a$ envelope
give error at most $Ca^4\|B_a\|_2$. Therefore the full centered
retained tensor satisfies

\[
\boxed{
e^{-P_{a,3}}\mu[\widehat{\mathcal T}_a^I(h)e^{X_a}]
-\nu[\widehat{\mathcal T}_a^I(h)e^{Z_a}]
=O_h(a^2),\qquad
\widehat{\mathcal T}_a^I=K\mathcal T_a^0-\mu\mathcal T_a^0.}
\tag{JW32}
\]

For tracefree $h$ the error improves to $O_h(a^{5/2})$.

For the canonical retained score, keep SL17--SL18:

\[
\mathscr S_a^I(v)=\frac1a\sum_{x\in J,j}\bar v_{j,a}(ax)\Pi_{xj},
\qquad \nu[\Pi_{xj}G]=\nu[d_{xj}\partial_xG],\qquad |d_{xj}|\le1.
\tag{JW33}
\]

Apply this exact identity to
$G=e^{Z_a}(e^{R_{a,3}}-1)$. The one-spin exponential difference
bound used in DS21, together with (JW13) and (JW17), gives a
local expectation bounded by
$C(\lambda_a a^4+\lambda_a^3)p_x=O(a^6)p_x$.
Its sum against $a^{-1}\bar v$ is $O(a^2)$. Thus

\[
\boxed{
e^{-P_{a,3}}\mu[\mathscr S_a^I(v)e^{X_a}]
-\nu[\mathscr S_a^I(v)e^{Z_a}]=O_v(a^2).}
\tag{JW34}
\]

This comparison keeps the full conditional covariance action
$A_{a,2}$, including mixed magnetic/even terms, and the scalar
cubic pressure $P_{a,3}$. Small unweighted pressure errors are not
multiplied by an uncontrolled raw stress.

### The retained Ward score has a finite quadratic source expression

Set $\theta_x=\partial_xZ_a$. The exact Boolean identity gives

\[
\nu[\mathscr S_a^I(v)e^{Z_a}]
=\frac1a\sum_{x\in J,j}\bar v_{j,a}(ax)
\nu[d_{xj}e^{Z_a-\sigma_x\theta_x}\sinh\theta_x].
\tag{JW35}
\]

Since $\theta_x=O(\lambda_a)$ with local source weights,
$e^{-\sigma_x\theta_x}\sinh\theta_x
=\theta_x-\sigma_x\theta_x^2+O(|\theta_x|^3)$.
Replacing $\theta_x^2$ by $(\partial_xY_a)^2$ costs the same
third-order bound. Hence define the explicit local retained field

\[
\mathcal J_a^{[2]}(v;X_a)=\frac1a\sum_{x\in J,j}\bar v_{j,a}(ax)d_{xj}
\left\{\partial_xY_a+\partial_xA_{a,2}
-\sigma_x(\partial_xY_a)^2\right\}.
\tag{JW36}
\]

Then

\[
e^{-P_{a,3}}\mu[\mathscr S_a^I(v)e^{X_a}]
=\nu[\mathcal J_a^{[2]}(v;X_a)e^{Z_a}]+O_v(a^2).
\tag{JW37}
\]

All three terms in braces are specified by finite conditional
averages. For purely magnetic sources the quadratic terms have
the previously paid $O(b_a^2a^{-4})$ bound. With local-even sources
their deterministic summation bound is only $O(1)$. The signed
Boolean collision and the derivative of conditional covariance
must therefore be kept together; neither is silently discarded.

## 7. A finite quadratic retained response for the original residual

Let $\mathcal R_a^0(v)$ be exactly the unchanged raw residual of
SL4 and B6.23, with its actual tensor grids. Define

\[
\begin{split}
B_{a,1}(v;X_a)&=\kappa_2^K(\mathcal R_a^0(v),X_a),\\
B_{a,2}(v;X_a)&=\tfrac12\kappa_3^K(\mathcal R_a^0(v),X_a,X_a).
\end{split}
\tag{JW38}
\]

These definitions are finite local formulas: expand the original
residual into its fixed local score/tensor records, then keep the
overlapping pairs and connected triples under the product kernel
$K$. All coefficients retain their signs and their actual test
locations. No long-range conditional expectation appears inside
these cumulants.

Rooting the conditional cumulant tree at a residual record gives

\[
\frac{K[\mathcal R_a^0(v)e^{X_a}]}{Ke^{X_a}}
=K\mathcal R_a^0(v)+B_{a,1}+B_{a,2}+E_{a,3},
\qquad \|E_{a,3}\|_\infty\le C_v\lambda_a^3a^{-4}=O_v(a^2).
\tag{JW39}
\]

The $a^{-4}$ cost is the raw score's $a^{-1}$ times its lattice
volume; the tensor part has the smaller $a^{-3}$ cost. The same
rooted count gives $\|B_{a,1}\|_\infty\le C\lambda_aa^{-4}$ and
$\|B_{a,2}\|_\infty\le C\lambda_a^2a^{-4}$. Pairing them with
the remainder in (JW17) therefore costs at most $O(a^2)$.

For a compact strain, $\mu\mathcal T_a^0(\mathcal S_a(v))=0$
exactly: offdiagonal means cancel by reflection, and the diagonal
mean is a constant times a telescoping discrete divergence.
Combine (JW32), (JW37), and (JW39) to obtain the paid joint-source
identity

\[
\boxed{
\begin{split}
e^{-P_{a,3}}\mu[\mathcal R_a^0(v)e^{X_a}]
={}&\nu\!\left[
\left\{\mathcal J_a^{[2]}(v;X_a)
-K\mathcal T_a^0(\mathcal S_a(v))
+B_{a,1}(v;X_a)+B_{a,2}(v;X_a)\right\}e^{Z_a}\right]\\
&+O_v(a^2).
\end{split}}
\tag{JW40}
\]

Every fixed magnetic and local-even source derivative is included,
including two magnetic derivatives at any fixed thermal parameter
inside the declared box. The source action is exactly the finite
quadratic $Z_a=Y_a+A_{a,2}$; the displayed insertion is a finite
polynomial of source degree at most two plus the actual retained
tensor. The infinite conditional source hierarchy has been paid.

This is a response reduction, not a vanishing theorem. In particular
the remaining expectation can contain large signed terms. For a
joint even source the second conditional response $B_{a,2}$ and
the quadratic score collision are generally of order one and are
part of the target. A magnetic-only degree-one formula cannot be
used in their place. No continuum transformation law for the even
fields is assigned by (JW40).

## 8. Exact two-source tensor contacts

There is also an exact zero-source specialization useful for
checking magnetic collisions before any limiting estimate. Write
the tensor pair array as in SP3, and let
$T=\mathcal T_a^0(h)$, $T_I=KT-\mu T$,
$Y_f=K\Phi_a(f)$, and

\[
V_{fg}=\kappa_2^K(\Phi_a(f),\Phi_a(g))
=b_a^2\sum_{u\in I}f(au)g(au)q_u.
\tag{JW41}
\]

With $l_u=K\partial_uT=\sum_{v:\{u,v\}\subset I}c_{uv}^hm_v$,
put

\[
L_f=b_a\sum_{u\in I}f(au)q_ul_u,
\]
\[
\begin{split}
C_{fg}={}&-2b_a^2\sum_{u\in I}f(au)g(au)m_uq_ul_u\\
&+b_a^2\sum_{\{u,v\}\subset I}c_{uv}^hq_uq_v
       \{f(au)g(av)+f(av)g(au)\}.
\end{split}
\tag{JW42}
\]

The exact conditional product expansion gives

\[
\boxed{
\operatorname{Cov}_\mu(T,\Phi_a(f)\Phi_a(g))
=\nu[T_IY_fY_g]+\operatorname{Cov}_\nu(KT,V_{fg})
 +\nu[L_fY_g+L_gY_f+C_{fg}].}
\tag{JW43}
\]

The first term in $C_{fg}$ is the same-site third centered moment
$K\xi_u^3=-2m_uq_u$; the second comes from the degree-two
conditional tensor. Repeated external labels are allowed, and no
term has been deleted when $f=g$ or their supports overlap.

For fixed smooth $h,f,g$, $|\nu C_{fg}|\le Cb_a^2a^{-3}$.
The centered conditional-variance term is bounded by
$Cb_a^2a^{-4}$ for general $h$, and by
$Cb_a^2a^{-7/2}$ for tracefree $h$ using (JW9).
The signed linear contacts $L_f,L_g$ remain explicit. Their
previous fixed-local trace matching is not reinterpreted as a
quantitative rate or multiplied by an inverse power of the mesh.

Together with the exact original two-magnetic-source score identity
B6.17, (JW43) gives a fully signed retained two-source Ward
interface. The unpaid object is the displayed retained tensor
covariance and its specified linear contacts; no new noise
obstruction is substituted for that response.

## 9. Cutoff costs and remaining scope

For a homogeneous conformal vector field of degree $m\le2$ with
cutoff radius $L$, the actual strain scales as
$L^{m-1}$ times the same bounded profile at mesh $a/L$.
Consequently (JW6) gives a tracefree tensor norm cost
$L^{m+1/2}a^{-3/2}$, whereas the full centered tensor costs
$L^{m+1}a^{-2}$. The joint linear-mean comparison (JW20) therefore
has error $CL^{m+1/2}a^{1/2}$ on the tracefree component. The full
quadratic-source comparison has error $CL^{m+1}a^2$.

The score and rooted conditional-response errors have source
profiles at their marked centers and remain uniform in $L$ as in
DS22--DS23. Thus (JW40) admits schedules satisfying
$L^{m+1}a^2\to0$, including the sufficient SCT window
$L=o(a^{-2/3})$. The tracefree linear-mean comparison alone admits
the SCT window $L=o(a^{-1/5})$. These are different source actions
and different estimates; neither window is claimed for a missing
signed response bound.

Only unconditional original even-field estimates are used at the
rescaled mesh $a/L$, so no M0 assumption at a second mesh is needed.
All pressure-corrected identities are unnormalized and hold on the
declared complex source domains. Normalized versions and their
derivatives follow on fixed real compacts and common zero-free
complex neighborhoods, as in DS25. No normalized statement is
asserted through partition-function zeros.

The main remaining mathematical limit is still the signed retained
stress response. This batch supplies its complete quadratic joint
source action and exposes the scalar trace test that obstructs a
blanket linear-mean replacement. It does not establish the trace
susceptibility deficit, eliminate the enhanced first-color vector,
prove raw stress tightness, or resolve any missing quantifier of
the original conformal-limit problem.

## 10. Inputs and provenance

- [Retained-source linearization][source]: canonical-score
  integration by parts, the magnetic-only weighted-source interface,
  and the distinction between scalar pressure and centered defect.
- [Stress contact projection][stress], SP2--SP3: actual pair
  coefficients and grids; SL17--SL18 in [linear stress reduction][linear]:
  the exact decimated score.
- [Curvature scalar reduction][curvature], B4.9--B4.16: original
  pair covariance, actual shear bound, and the signed matrix slicing
  proof adapted here to axial orientation differences.
- [Even-field Laplace control][even] and
  [quasilocal odd matching][odd]: original even and odd moment/source
  envelopes. No changed-law correlation theorem is used.
- [Fixed-strength contact transport][strength], FS5--FS9: the
  already identified conditional joint-cumulant tree bound and its
  rooted spatial budget.
- [Translation contact transport][transport], B6.17 and B6.19--B6.24:
  exact two-source score action and the unchanged actual residual.

The signed tracefree source comparison, calibrated trace variance
test, and quadratic joint retained-stress response above are the
derivations of this note. No unchanged numerical certificate or
historical proof family was retested.

[source]: retained-source-linearization.md
[stress]: stress-contact-projection.md
[linear]: stress-linear-reduction.md
[curvature]: curvature-scalar-reduction.md
[even]: even-core-laplace-control.md
[odd]: quasilocal-odd-matching.md
[strength]: fixed-strength-contact-transport.md
[transport]: translation-contact-transport.md
