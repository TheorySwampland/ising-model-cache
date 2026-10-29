# Pressure-corrected retained sources for the actual stress insertion

Date: 2026-10-28 (America/Los_Angeles). Ninth exploration batch,
starting from `main@cda7b232ea2e2dd6aaf430f2127e4e5f292209d8`.
The preceding own-unit publication is
`408db7da56a9264e8730ca37e3ccd45bbb1349ca`.
The complete [ENTRY.md](../ENTRY.md) and root repository guide were read.
These are exploratory author derivations, without independent review,
formal certification, or a literature-priority claim.

**Tenth-batch continuation.** [Joint retained stress sources](joint-retained-stress-source.md)
extends the source analysis to the fixed local-even Laplace neighborhood,
with explicit conditional covariance terms and the trace response kept.
[FK colors in the retained source](fk-color-retained-source.md) now pays
the potentially nonlocal color projections in the same mean source.
Its magnetic fifth-color deletion and its joint-source transfer have
different stated scopes.

**Eleventh-batch continuation.** [The retained hierarchy](retained-stress-hierarchy.md)
adds normalized auxiliary tensor sources and differentiates a
centered conditional-cumulant approximation. Source degree \(N+1\)
pays \(N\) actual raw tensor insertions at \(O(a^2)\), and degree
\(N+2\) pays one original residual with \(N\) tensors, retaining
the next scalar degree and every conditional collision. The tensor
count and tests are fixed, and the signed Ward estimate remains open.

## 1. The source approximation now has a paid stress weight

The [linear stress reduction][linear] retained the complete induced
source $K_Ie^{X_a}$ in the actual decimated law. Replacing that source
by $e^{K_IX_a}$ was not justified against its large retained core.
This note pays the replacement for one actual tensor insertion and
for the retained score. A scalar conditional pressure must first be
kept explicitly.

Write $Y_a=K_IX_a$, $\nu=\mu|_{I^c}$, and

\[
c_a=\nu[\log K_Ie^{X_a}-Y_a],\qquad
\delta_a=b_a^2a^{-2}.
\]

For the centered one-parity retained tensor
$\widehat{\mathcal T}_a^I(h)=K_I\mathcal T_a^0(h)-\mu\mathcal T_a^0(h)$,
the new estimate is

\[
e^{-c_a}\mu[\widehat{\mathcal T}_a^I(h)e^{X_a}]
-\nu[\widehat{\mathcal T}_a^I(h)e^{Y_a}]
=O(b_a^2a^{-4}).
\]

For the retained translation score $\mathscr S_a^I(v)=K_I\mathcal P_a^{\rm e}(v)$,
exact Boolean integration by parts gives the corresponding error
$O(b_a^2a^{-4}+b_a^3a^{-6})$. The adopted M0 consequence
$b_a\le C_Ma^{13/6}$ makes both estimates $O(a^{1/3})$.
All fixed magnetic source derivatives are included.

Consequently the original residual gate has a formulation wholly in
the actual retained spins, with the finite-range conditional-mean
source $Y_a$. The enhanced vector still appears and still needs its
own signed estimate. This is a controlled change of source, not a
proof of that estimate or a construction of the continuum tensor.

The score comparison is uniform for the existing conformal-cutoff
family. The tensor comparison has a stated cutoff cost: for a degree
$m\le2$ conformal vector cutoff at radius $L$, the error is at most
$C L^{m+1}b_a^2a^{-4}$. In particular an SCT cutoff may grow as
$L=o(a^{-1/9})$ under M0. Arbitrary cutoff schedules are not asserted
for this new tensor-weighted source replacement.

## 2. Original law and the exact induced source

Keep the original critical zero-field free nearest-neighbor Ising
state $\mu$. Fix one checkerboard parity $I$, put $J=I^c$, and let
$K=K_I=\mu[\,\cdot\mid\sigma_J]$. Under $K$ the spins in $I$ are
independent, with

\[
m_u=\tanh\!\left(\beta_c\sum_{x\sim u}\sigma_x\right),\qquad
q_u=1-m_u^2,\qquad \bar q=\mu q_0.
\tag{DS1}
\]

For fixed real Schwartz profiles $f_\ell$, put

\[
H_z=\sum_{\ell=1}^n z_\ell f_\ell,\qquad
t_x=b_a H_z(ax),\qquad X_a(z)=\sum_x t_x\sigma_x,
\qquad Y_a(z)=KX_a(z)
=\sum_{x\in J}t_x\sigma_x+\sum_{u\in I}t_um_u.
\tag{DS2}
\]

The source variables range over any fixed compact complex set.
We use the original magnetic exponential envelope and the already
adopted M0 normalization bounds

\[
b_a\le C_Ma^{13/6},\qquad b_a^2a^{-3}=O(a^{4/3}),
\qquad \delta_a=b_a^2a^{-2}=O(a^{7/3}).
\tag{DS3}
\]

No target pure power is assumed. The local-even Laplace input is
the original-state theorem [EA2--EA4 and Sections 6--7][even]: every
fixed centered $a^2$ local-even field has bounded moments of all
fixed orders and a uniform small exponential neighborhood. Fixed
periodic masks and the finitely many actual grid shifts are included
by the same coefficient budget. All functions of retained spins
below are regarded as actual local functions in the original state
when that input is used.

The exact conditional transform is

\[
F_a(z):=Ke^{X_a(z)}
=\exp\!\left(\sum_{x\in J}t_x\sigma_x\right)
\prod_{u\in I}(\cosh t_u+m_u\sinh t_u).
\tag{DS4}
\]

At each fixed mesh the Schwartz sums converge absolutely. For small
$a$, uniformly on the chosen source compact, every $t_u$ is in a
fixed neighborhood of zero where all the factors in (DS4) are
nonzero. Use the logarithm continued from $t=0$, and define

\[
\ell(t,m)=\log(\cosh t+m\sinh t)-tm,
\qquad V_a=\log F_a,
\qquad V_a-Y_a=\sum_{u\in I}\ell(t_u,m_u).
\tag{DS5}
\]

Thus $Y_a$ is a specified finite-range local odd source for the
decimated model: it contains the actual retained spins and the
six-neighbor conditional means. No replacement of the retained law
by a new ferromagnetic reference is made.

## 3. Separate the scalar pressure from the centered source defect

Set

\[
c_a(z)=\nu(V_a-Y_a),\qquad
W_a(z)=V_a-Y_a-c_a(z).
\tag{DS6}
\]

The scalar $c_a$ is essential for a large insertion. Uniformly for
$|m|\le1$ and small complex $t$,

\[
\ell(t,m)=\tfrac12(1-m^2)t^2+O(|t|^3).
\tag{DS7}
\]

Spin-flip symmetry sends $m$ to $-m$ and
$\ell(t,-m)=\ell(-t,m)$. Its original expectation is therefore even
in $t$. Consequently

\[
c_a(z)=P_{a,2}(z)+O(b_a^4a^{-3}),\qquad
P_{a,2}(z)=\frac{\bar q b_a^2}{2}
               \sum_{u\in I}H_z(au)^2,
\qquad |c_a(z)|\le C_Kb_a^2a^{-3}.
\tag{DS8}
\]

The half-lattice factor has not been replaced by an integral in
(DS8). In particular, $P_{a,2}$ is an exact finite-mesh quadratic
pressure. For real sources $c_a\ge0$, by conditional Jensen.

The centered remainder has a smaller scale than that scalar:

\[
W_a=\frac{b_a^2}{2}\sum_{u\in I}H_z(au)^2(q_u-\bar q)
       +R_a-\nu R_a,
\qquad \|R_a\|_\infty\le C_Kb_a^3a^{-3}.
\tag{DS9}
\]

The first term is $\delta_a/2$ times a fixed-family centered $a^2$
local-even field. The last bound is smaller than $C\delta_a$, since
$b_a/a\to0$. The even-field exponential input therefore gives,
for every fixed $p\ge1$ and $r\ge0$,

\[
\nu[|W_a|^p e^{r|W_a|}]
\le C_{p,r,K}\delta_a^p.
\tag{DS10}
\]

This statement also holds for complex sources: expand $H_z^2$ in
the finitely many real profiles $f_\ell f_k$, and use their common
small exponential neighborhood. The coefficient $\delta_a$ tends
to zero, so every fixed exponential weight $r$ is permitted for
sufficiently small mesh.

The conditional-mean source keeps the original exponential budget:

\[
\nu e^{s\operatorname{Re}Y_a}
\le\mu e^{s\operatorname{Re}X_a},\qquad s\in\mathbb R.
\tag{DS11}
\]

This is conditional Jensen, since $Y_a=KX_a$. Combining (DS10) and
(DS11) by Hölder also pays their mixed exponential weights. No
correlation inequality for a measure tilted by $Y_a$ is invoked.

### Local Boolean derivatives are smaller still

For $x\in J$, the scalar $c_a$ has zero spin derivative. Only the six
means $m_u$ with $u\sim x$ depend on $\sigma_x$. Thus

\[
\partial_xY_a=t_x+\sum_{u\sim x}t_u\partial_xm_u,
\qquad
\partial_xW_a=\sum_{u\sim x}\partial_x\ell(t_u,m_u).
\tag{DS12}
\]

With
$h_{1,x}=|H_z(ax)|+\sum_{u\sim x}|H_z(au)|$ and
$h_{2,x}=\sum_{u\sim x}|H_z(au)|^2$, the uniform expansion (DS7)
gives the deterministic bounds

\[
|\partial_xY_a|\le C_Kb_a h_{1,x},\qquad
|\partial_xW_a|\le C_Kb_a^2h_{2,x}.
\tag{DS13}
\]

These are Boolean derivatives at fixed retained configuration. They
are not derivatives of an infinite-volume Gibbs expectation.

## 4. A general retained insertion, and the actual tensor

Let $A_a$ be any retained-measurable insertion with
$\|A_a\|_{L^4(\nu)}\le M_a$. It may depend analytically on a fixed
finite set of source variables, provided this bound is uniform on
the enlarged compact sets used below. Equations (DS6) and (DS4)
give the exact difference

\[
e^{-c_a}\mu[A_ae^{X_a}]-\nu[A_ae^{Y_a}]
=\nu[A_ae^{Y_a}(e^{W_a}-1)].
\tag{DS14}
\]

Use $|e^w-1|\le |w|e^{|w|}$, Hölder, and (DS10)--(DS11). Then

\[
\boxed{
\left|e^{-c_a}\mu[A_ae^{X_a}]-\nu[A_ae^{Y_a}]\right|
\le C_K M_a\delta_a.}
\tag{DS15}
\]

In particular the pressure-corrected partition functions differ by
$O(\delta_a)$. The statement is uniform on arbitrary fixed compact
complex magnetic-source sets, and Cauchy's formula gives every
fixed source derivative.

For a fixed compact smooth tensor test $h$, write

\[
\widehat{\mathcal T}_a^I(h)
=K\mathcal T_a^0(h)-\mu\mathcal T_a^0(h).
\tag{DS16}
\]

The actual tensor is the one in SP2--SP3 and SL14. Its retained
version replaces only pairs whose endpoints are in $I$ by $m_um_w$.
After subtracting its deterministic mean, $a^2\widehat{\mathcal T}_a^I(h)$
is a finite sum of original local-even fields, with parity masks and
the actual vertex/plaquette profiles. Hence

\[
\|\widehat{\mathcal T}_a^I(h)\|_{L^p(\nu)}
\le C_{p,h}a^{-2}
\tag{DS17}
\]

for every fixed $p$. The same conclusion holds for fixed Schwartz
$h$. Applying (DS15) proves

\[
\boxed{
e^{-c_a}\mu[\widehat{\mathcal T}_a^I(h)e^{X_a}]
-\nu[\widehat{\mathcal T}_a^I(h)e^{Y_a}]
=O_h(b_a^2a^{-4})=O_h(a^{1/3}).}
\tag{DS18}
\]

This is one large tensor insertion, with arbitrary fixed magnetic
source derivatives. It does not exponentiate the raw tensor or
control arbitrary products of raw tensor insertions.

For $h=\mathcal S_a(v)$, the tensor has exactly zero original mean.
Its offdiagonal means cancel by coordinate reflection, and its
diagonal mean is a constant times the summed discrete divergence,
which telescopes for compact $v$. Thus centering in (DS16) changes
nothing for the actual strain insertion.

The scalar pressure cannot simply be removed from this proof.
The available size is $c_a=O(b_a^2a^{-3})$, whereas the raw tensor
has moment scale $a^{-2}$. Their product is only bounded by
$Cb_a^2a^{-5}$, which need not tend to zero under (DS3). Centering
the source defect reduces its scale to $\delta_a$, giving the paid
error (DS18). This is why small unweighted source-law error was
insufficient for the earlier retained-core step.

## 5. The retained score pays the replacement by integration by parts

Use the exact decimated score from SL17--SL18:

\[
\Pi_{xj}=KP_j(x)
=\frac{\sigma_x-M_x}{Q_x^\nu}d_{xj},\qquad
d_{xj}=\nu_x\!\left[\frac{m_{x+e_j}-m_{x-e_j}}2\right],
\qquad |d_{xj}|\le1.
\tag{DS19}
\]

Here $M_x,Q_x^\nu$ are the actual one-site conditional mean and
variance in $\nu$, and $d_{xj}$ is independent of $\sigma_x$.
For every retained local function $F$,
$\nu[\Pi_{xj}F]=\nu[d_{xj}\partial_xF]$ exactly. Define

\[
\mathscr S_a^I(v)
=K\mathcal P_a^{\rm e}(v)
=\frac1a\sum_{x\in J,j}\bar v_{j,a}(ax)\Pi_{xj}.
\tag{DS20}
\]

The raw score need not satisfy the $a^{-2}$ tensor moment budget.
Apply its exact integration-by-parts identity directly to
$G_a=e^{Y_a}(e^{W_a}-1)$. For any two complex functions $Y,W$ of
one spin, their two values give

\[
|\partial_x[e^Y(e^W-1)]|
\le C e^{\operatorname{Re}Y+|W|}
\bigl(|\partial_xY|\,|W|+|\partial_xW|\bigr),
\tag{DS21}
\]

whenever $|\partial_xY|+|\partial_xW|$ has a fixed bound; the
constant depends only on that bound. To verify it, split the
difference into $(e^{Y^+}-e^{Y^-})(e^{W^+}-1)$ and
$e^{Y^-}(e^{W^+}-e^{W^-})$, and compare each one-spin value with
the actual configuration. The elementary bounds on exponential
differences give (DS21). Here (DS13) makes that constant uniform.

Taking expectations and using the weighted form of (DS10) yields

\[
\nu|\partial_xG_a|
\le C_K\bigl(b_a h_{1,x}\delta_a+b_a^2h_{2,x}\bigr).
\tag{DS22}
\]

The deterministic profiles in the right side are Schwartz. Summing
against $a^{-1}|\bar v_{j,a}|$ costs $O(a^{-4})$ for each fixed
$v$. Therefore

\[
\boxed{
e^{-c_a}\mu[\mathscr S_a^I(v)e^{X_a}]
-\nu[\mathscr S_a^I(v)e^{Y_a}]
=O_v(b_a^2a^{-4}+b_a^3a^{-6})=O_v(a^{1/3}).}
\tag{DS23}
\]

Every fixed source derivative follows on enlarged complex compacts.
The proof uses only the original score identity and original source
envelopes. A change-of-measure correlation estimate for $\nu$ is
unnecessary.

The mean-source score response is itself explicit. Put

\[
\theta_x(z)=\partial_xY_a
=b_a\left[H_z(ax)+\sum_{u\sim x}H_z(au)\partial_xm_u\right].
\]

Then, exactly,

\[
\nu[\mathscr S_a^I(v)e^{Y_a}]
=\frac1a\sum_{x\in J,j}\bar v_{j,a}(ax)
\nu[d_{xj}e^{Y_a-\sigma_x\theta_x}\sinh\theta_x].
\tag{DS24}
\]

Replacing $e^{-\sigma_x\theta_x}\sinh\theta_x$ by $\theta_x$
has error $O(b_a^2a^{-4})$. Thus the large retained score has a
fully specified local odd-vector response in the mean-source
experiment. It has not been declared small: its leading insertion
still has the enhanced factor $b_a/a$.

## 6. Source normalization, the enhanced vector, and magnetic targets

For real magnetic source parameters, define

\[
\mu_z(A)=\frac{\mu[Ae^{X_a(z)}]}{\mu e^{X_a(z)}},\qquad
\nu_z^Y(A)=\frac{\nu[Ae^{Y_a(z)}]}{\nu e^{Y_a(z)}}.
\tag{DS25}
\]

Both denominators are at least one by spin-flip symmetry and Jensen.
Equations (DS15), (DS18), and (DS23) then give their normalized
counterparts with the same errors. For the score, the additional
denominator-error term is bounded using (DS24): its unnormalized
mean-source pairing is $O(b_aa^{-4})$, so that term is
$O(b_aa^{-4}\delta_a)=O(b_a^3a^{-6})$.

All fixed derivatives are uniform on any fixed real source compact.
Indeed the exponential envelopes bound first derivatives of both
partition functions on a slightly larger compact. Since each real
denominator is at least one, a common small complex neighborhood of
that compact has denominators bounded away from zero. Cauchy
estimates apply there. No normalized analytic statement is asserted
across possible partition-function zeros on arbitrary complex
source balls; the pressure-corrected unnormalized statements above
do hold on every fixed complex compact.

The enhanced vector in SL24 is retained-measurable:

\[
\Xi_a^I(v,H_z)=\frac{b_a}{a}
\sum_{u\in I,j}v_j(au)H_z(au)U_j(u).
\tag{DS26}
\]

The inherited odd moment comparison gives
$\|\Xi_a^I\|_{L^p(\nu)}\le C_{p,K,v}a^{-1}$ for every fixed $p$.
Thus (DS15) pays its source replacement by

\[
e^{-c_a}\mu[\Xi_a^Ie^{X_a}]-\nu[\Xi_a^Ie^{Y_a}]
=O(b_a^2a^{-3})=O(a^{4/3}).
\tag{DS27}
\]

The same holds for normalized sources and every fixed source
derivative. This comparison does not assert that $\Xi_a^I$ vanishes.

For a magnetic target field, put $Y_a(g)=K\Phi_a(g)$ and let
$c_{a,g}(z)$ be the directional source derivative of $c_a$ when
$H_z$ is replaced by $H_z+s g$. Differentiating the partition
version of (DS15) gives

\[
\begin{split}
e^{-c_a}\mu[\Phi_a(g)e^{X_a}]
={}&\nu[Y_a(g)e^{Y_a}]
   +c_{a,g}(z)\nu e^{Y_a}+O(\delta_a),\\
c_{a,g}(z)
={}&\bar q b_a^2\sum_{u\in I}H_z(au)g(au)
   +O(b_a^4a^{-3})=O(b_a^2a^{-3}).
\end{split}
\tag{DS28}
\]

The analogous normalized identity is
$\mu_z\Phi_a(g)=\nu_z^Y Y_a(g)+c_{a,g}(z)+O(\delta_a)$.
The formula also applies when $g$ is a fixed finite analytic linear
combination of source-dependent profiles: first add an auxiliary
source in each fixed profile direction. All quantities in (DS28)
are finite-mesh quantities. The small pressure derivative is paid
before it is omitted from a limiting identity.

## 7. A wholly retained version of the actual residual gate

Let $\alpha_{\rm ax}=\lambda_{q_0m_{2e_1}}$ and
$\omega=\lambda_{W_{11}}$ be the same two finite contact amplitudes
as in SL23--SL28. Define

\[
g_{v,z}=v\cdot\nabla H_z+
(1-\omega-\beta_c\alpha_{\rm ax})H_z\operatorname{div}v,
\qquad
C_a^I(v)=\mathscr S_a^I(v)-K\mathcal T_a^0(\mathcal S_a(v)).
\tag{DS29}
\]

The tensor's mean is zero for this strain. Apply (DS18), (DS23),
(DS27), and (DS28) to the already established SL26 identity. For
each fixed compact smooth $v$,

\[
\boxed{
\begin{split}
e^{-c_a(z)}\mu[\mathcal R_a^0(v)e^{X_{a,z}}]
={}&\nu\!\left[
\left(C_a^I(v)+\Xi_a^I(v,H_z)
-\tfrac12Y_a(g_{v,z})-\tfrac12c_{a,g_{v,z}}(z)\right)e^{Y_a(z)}
\right]\\
&+o(1)+O(a^{1/3}).
\end{split}}
\tag{DS30}
\]

This includes every fixed magnetic source derivative on every fixed
complex compact. The qualitative $o(1)$ is exactly the unamplified
fixed-record matching remainder already identified in SL26. No
derivative-scale qualitative error has been discarded. All terms
inside the expectation on the right are functions of the retained
spins, apart from the explicitly displayed scalar pressure
derivative.

Since $c_a\to0$ uniformly, the zero-response condition for the
original residual is equivalent to vanishing of the right-hand
retained response. The pressure derivative is $O(a^{4/3})$ and can
then be omitted. Equation (DS30) supplies a source-linearized form
of the earlier gate; it does not prove its vanishing. In particular,
the enhanced local vector has not been replaced by zero. Returning
to the boundary formulation in SL28 still requires its explicitly
paid logarithmic-radius contact replacement and still leaves its
boundary response unestimated.

The concurrent [vector chain-defect reduction][vector] can be used
inside this new mean-source experiment as well. For an original
finite contact $\xi_xg_x$, with $g_x$ independent of $\sigma_x$,
Boolean integration by parts applies to $e^{Y_a}$. For retained
$x$ use (DS12), and for eliminated $x$ the source derivative is
zero. Equations (DS11)--(DS13) consequently pay an enhanced fixed
contact insertion by $O(b_a^2a^{-4})$. The contact algebra does not
need to be re-proved under a new ferromagnetic measure.

## 8. Conformal cutoffs: the uniform score and the tensor radius cost

Let $v$ be a homogeneous polynomial conformal vector field of degree
$m\le2$, and set $v_L(y)=\chi(y/L)v(y)$, $L\ge1$, with a fixed
compact smooth cutoff $\chi$. The source-weighted products
$v_LH_z$, $v_L\nabla H_z$, and $(\operatorname{div}v_L)H_z$
belong to bounded Schwartz families, uniformly in $L$.

Accordingly (DS22)--(DS24), (DS27), and (DS28) are uniform in
$L$, including arbitrary radius schedules. Their lattice sums
contain the local source weights. There is no growing unsupported
raw volume factor in the score estimate.

For the tensor, a different norm is being used. Write
$v_L(y)=L^m V(y/L)$, $V=\chi v$. The actual discrete strain obeys
the exact scaling relation

\[
\mathcal S_a(v_L)(y)
=L^{m-1}\mathcal S_{a/L}(V)(y/L).
\]

With $\alpha=a/L$, the centered even-field bound (DS17) applied
at mesh $\alpha$ gives

\[
\|a^2\widehat{\mathcal T}_a^I(\mathcal S_a(v_L))\|_{L^p}
\le C_p L^{m+1}.
\tag{DS31}
\]

Only the unconditional original even-field bound is used at mesh
$a/L$; no M0 assumption at a second mesh is needed. All actual
vertex/plaquette shifts scale with the mesh, so this step does not
change the tensor sampling. Consequently the
tensor-weighted source error is

\[
O\!\left(L^{m+1}b_a^2a^{-4}\right),
\tag{DS32}
\]

whereas the retained-score error remains
$O(b_a^2a^{-4}+b_a^3a^{-6})$ uniformly in $L$.
Thus (DS30) holds along any schedule satisfying

\[
L^{m+1}b_a^2a^{-4}\longrightarrow0.
\tag{DS33}
\]

The sufficient M0-only windows are $L=o(a^{-1/3})$ for cutoff
translations, $L=o(a^{-1/6})$ for degree-one fields, and
$L=o(a^{-1/9})$ for SCT fields. The theorem also preserves the
ordered limit with fixed $L$ first and $L\to\infty$ afterward.
It does not transfer the earlier arbitrary-schedule uniformity to
this new large tensor-weighted source replacement.

## 9. Pressure truncation and the remaining mathematical limit

The exact scalar $c_a$ can be replaced by the explicit quadratic
$P_{a,2}$ from (DS8) throughout (DS18), (DS23), and (DS30), without
changing their leading rates. For the tensor the additional error
is at most $C_hb_a^4a^{-5}$. For the score, (DS24) and its exact
induced-source version bound its pairing by $C_vb_aa^{-4}$, so the
additional error is $C_vb_a^5a^{-7}$. Both are smaller than the
displayed errors under (DS3). At a growing cutoff, the tensor
term carries the same $L^{m+1}$ factor and is still smaller in the
window (DS33).

These results are limited to magnetic source families. A fixed
local-even source has microscopic coefficient $a^2$; its conditional
quadratic fluctuations need not be negligible against the same raw
tensor scale. No joint thermal-source extension is obtained by
changing the source symbol in this proof.

The construction also treats one large retained insertion. It
does not supply an exponential neighborhood for a raw stress
source, or a complete family of raw stress moments. The exact
source $K e^{X_a}$, the finite-range linear mean source $Y_a$, and
the pressure-corrected comparison are distinct objects throughout.

The new input for the stress program is a rigorously paid natural
source on the actual decimated state. The remaining difficulty is
the signed response of its retained tensor and enhanced odd vector,
with the two contact amplitudes fixed as in (DS29). No critical
boundary decay rate, continuum descendant coefficient, non-Gaussian
limit, or conformal Ward identity is inferred.

## 10. Inputs and provenance

- [Full linear stress reduction][linear], SL14--SL18 and SL24--SL28:
  actual retained tensor and canonical decimated score, enhanced
  vector, and the previously paid source identity.
- [Stress contact projection][projection], SP2--SP3: actual
  vertex/plaquette tensor and its deterministic mean.
- [Even-field Laplace control][even], EA2--EA4 and Sections 6--7:
  original centered local-even moment and exponential bounds.
- [Quasilocal odd matching][matching], QM5--QM6 and QM14--QM19:
  original masked odd moment bounds and the already recorded
  unamplified matching remainder.
- [Moderate contact tilts][moderate], MT3a: the adopted one-bump
  normalization consequence $b_a\le C_Ma^{13/6}$.
- [Vector chain-defect reduction][vector]: the concurrent exact
  original-contact algebra, used only at the scope stated above.

The weighted retained-source estimates and their cutoff costs are
the derivations of this note. No unchanged numerical certificate or
historical proof family was retested.

[linear]: stress-linear-reduction.md
[projection]: stress-contact-projection.md
[even]: even-core-laplace-control.md
[matching]: quasilocal-odd-matching.md
[moderate]: moderate-contact-tilts.md
[vector]: stress-vector-chain-defect.md
