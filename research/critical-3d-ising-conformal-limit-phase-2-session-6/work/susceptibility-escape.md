# Where the pressure-preserving susceptibility response must live

Date: 2026-10-28, America/Los_Angeles. Direction 6 continuation from
main 56d8b6748f6528c962bb6f63b45124b61c485f04. The complete unit
ENTRY.md was reread. Session 5 was consulted read-only at that snapshot.
This note develops new consequences of the adopted inequalities; it does
not independently re-review their proofs or claim literature priority.

## 0. Result and scope

The exact scalar decimation has an increasingly weak local law, but its
singular magnetic pressure is preserved in a shrinking source window.
The present result identifies a spatial lower scale for the response
carrying that pressure.

Write $P(h)$ for the original critical magnetic pressure and use
decimation period $L$, retained-site field $H=L^3h$, and

\[
 \varepsilon=\frac{h^2L^3}{P(h)},\qquad
 \ell_P(h)=\frac{\sqrt{P(h)}}h,\qquad
 \varepsilon=\frac{L^3}{\ell_P(h)^2}.
 \tag{SE1}
\]

The length $\ell_P$ in this notation is measured in **original lattice
sites**. For a pressure-normalized continuum mesh $a$, its physical
length is $a\ell_P(b(a))$, not $\ell_P(b(a))$ itself.

The main result is an actual-model, finite-volume inequality. Normalize
the positive covariances in the pressure identity
$p_L(H)=\int_0^H(H-u)\chi_L(u)\,du$ into a probability measure,
with the finite-volume construction given below. The fraction contributed
by coarse separations at most $R$ is, in the thermodynamic limit, at most

\[
 \boxed{
 \frac{\varepsilon}{2}
       \left(1+\frac{26C_{\rm IR}R^2}{L}\right)
 =\frac{\varepsilon}{2}
       +13C_{\rm IR}\left(\frac{LR}{\ell_P(h)}\right)^2.
 }
 \tag{SE2}
\]

In the proven pressure-preserving window $\varepsilon\to0$, essentially
all of this response therefore lies beyond every original-lattice radius
$o(\ell_P(h))$. A fixed positive pressure fraction requires a window of
original-lattice diameter at least a constant times $\ell_P(h)$.
Since $\ell_P/L^{3/2}=\varepsilon^{-1/2}\to\infty$, this is a longer
required window than the $L^{3/2}$ original-lattice scale in session 5's
zero-field influence obstruction.

The result also has two complementary versions:

* The marginal distribution of the rescaled response field $u/H$ is
  stable under exact decimation, with uniform CDF error
  $O(\varepsilon^{1/4})$.
* A susceptibility posterior at the single field $H$ has the same spatial
  escape once the original dimensionless susceptibility is bounded below.
  That lower bound is an additional hypothesis; the integrated-pressure
  result (SE2) does not need it.

This is a lower spatial budget. It does not locate an actual crossover,
identify a correlation length, prove noncollapse of the zero-field
pressure-normalized field, or establish an exponent or fixed amplitude.

## 1. Exact objects and adopted input

Let $\mu$ be the prescribed critical free nearest-neighbor Ising state,
$\eta_z=\sigma_{Lz}$, and $\nu_L$ its exact retained-spin marginal.
For a finite coarse cube $A$, $N=|A|$, define

\[
 F_{L,A}(u)=\frac1N\log\mathbb E_{\nu_L}
       \exp\!\left(u\sum_{z\in A}\eta_z\right),\qquad
 p_L(u)=\lim_{A\uparrow\mathbb Z^3}F_{L,A}(u).
 \tag{SE3}
\]

The pressure limit and its identification with the exact marginal are
adopted from session 2's decimation-pressure estimate, also used in
[session 5, CS2--CS3][window]. In original source and volume units put

\[
 Q_L(h)=L^{-3}p_L(L^3h),\qquad
 D_L(h)=K\sqrt{\varepsilon},\qquad
 K=\sqrt{\frac{29}{2\beta_c}}.
\]

The established comparison is

\[
 P(h)\le Q_L(h)\le P(h)(1+D_L(h))^2.
 \tag{SE4}
\]

Thus $\varepsilon\to0$ is a sufficient window in which
$p_L(H)\sim L^3P(h)$. No critical exponent is inserted in this window.

Write $\nu_{L,A}^{\,u}$ for the finite tilt in (SE3), and

\[
 C_{L,A,u}(z,w)=
 \operatorname{Cov}_{\nu_{L,A}^{\,u}}(\eta_z,\eta_w).
\]

The precise covariance inputs are

\[
 0\le C_{L,A,u}(z,w)\le G(L(z-w)),\qquad
 G(x)=\mathbb E_\mu\sigma_0\sigma_x,\qquad G(0)=1,
\]
\[
 G(x)\le \frac{C_{\rm IR}}{|x|_\infty}\quad(x\ne0).
 \tag{SE5}
\]

Nonnegativity is FKG in the original ferromagnetic pair model. The upper
covariance comparison is the Ding--Song--Sun arbitrary-field inequality
at the scope recorded in [session 5, GE2--GE5][influence]. It applies
before taking the retained marginal: approximate the original state in
free boxes, put the finite field on the anchors in $A$, and pass to
the limit of this bounded finite-source tilt. The zero-field
finite-box covariance is bounded by $G$ through GKS. No covariance
inequality for a generated many-spin Hamiltonian is assumed.
The pointwise infrared bound is the adopted original-model bound
recorded in GE3 and CS26.

The response-transfer estimates from
[decimation-susceptibility, DS5 and DS20][susceptibility] will be used
only where stated:

\[
 \frac{h|Q_L'(h)-P'(h)|}{P(h)}\le13\sqrt{D_L(h)},\qquad
 \frac{h^2|Q_L''(h)-P''(h)|}{P(h)}
       \le37\sqrt{D_L(h)}
 \tag{SE6}
\]

when $D_L(h)\le1/16$. The same notes give positive-field smoothness
and the uniform Lee--Yang derivative hierarchy.

## 2. A finite-volume probability measure for the pressure response

The field in (SE3) is a bounded finite sum of spins. It is centered at
zero source by spin reversal. Consequently, without interchanging any
thermodynamic limit and covariance sum,

\[
 F_{L,A}(H)=\int_0^H(H-u)F_{L,A}''(u)\,du
 =\frac1N\int_0^H(H-u)
      \sum_{z,w\in A}C_{L,A,u}(z,w)\,du.
 \tag{SE7}
\]

All summands are nonnegative. For $H>0$ the denominator below is positive,
so (SE7) defines a probability measure on
$[0,1]\times\mathbb Z^3$:

\[
 \Pi_{L,A,H}(B)=
 \frac{1}{N F_{L,A}(H)}
 \int_0^H(H-u)\sum_{z,w\in A}
 C_{L,A,u}(z,w)
 \mathbf1_{\{(u/H,z-w)\in B\}}\,du.
 \tag{SE8}
\]

Pairs are ordered; the factor $1/2$ for a constant susceptibility is
already supplied by the field integral, so no further factor is
inserted. This is a covariance-response measure, not the law of a
random-current connection or of an FK cluster.

For an integer $R\ge0$, (SE5) gives, uniformly in $z,A,u$,

\[
 \sum_{\substack{w\in A\\|z-w|_\infty\le R}}
       C_{L,A,u}(z,w)
 \le1+\frac{C_{\rm IR}}L
       \sum_{r=1}^R\frac{24r^2+2}{r}
 \le1+\frac{26C_{\rm IR}R^2}{L}.
 \tag{SE9}
\]

The displayed shell bound for $R\ge1$ follows from
$12R(R+1)+2\sum_{r=1}^Rr^{-1}\le26R^2$; $R=0$ is the diagonal.
Integrating (SE9) in (SE8) proves the exact finite-volume inequality

\[
 \boxed{
 \Pi_{L,A,H}\{|z-w|_\infty\le R\}
 \le
 \frac{H^2}{2F_{L,A}(H)}
       \left(1+\frac{26C_{\rm IR}R^2}{L}\right).
 }
 \tag{SE10}
\]

At fixed $h>0,L,R$, let the cubes $A$ increase. By (SE3)--(SE4),

\[
 \boxed{
 \limsup_{A\uparrow\mathbb Z^3}
 \Pi_{L,A,L^3h}\{|z-w|_\infty\le R\}
 \le \frac{\varepsilon}{2}
       +13C_{\rm IR}\left(\frac{LR}{\ell_P(h)}\right)^2.
 }
 \tag{SE11}
\]

This formulation does not assume that a susceptibility measure on the
infinite spatial lattice has already been constructed or that its total
mass equals a differentiated infinite-volume pressure. The exact finite
probabilities and their bounds are sufficient. A joint growing-volume
version follows whenever the chosen volumes satisfy
$F_{L,A}(H)/p_L(H)\to1$; the right side is then multiplied by $1+o(1)$.

For a schedule $\varepsilon\to0$, taking
$R=\lfloor c\ell_P(h)/L\rfloor$ gives

\[
 \liminf \Pi\{|z-w|_\infty>R\}
       \ge1-13C_{\rm IR}c^2,
 \tag{SE12}
\]

where the thermodynamic limit is taken first as in (SE11).
For example $c=(52C_{\rm IR})^{-1/2}$ leaves a limiting tail fraction
at least $3/4$. More generally, if $LR=o(\ell_P(h))$, that tail
fraction tends to one. The scale $\ell_P/L$ is much larger than
$\sqrt L$ throughout the preserving window:

\[
 \frac{\ell_P/L}{\sqrt L}=\varepsilon^{-1/2}\longrightarrow\infty.
 \tag{SE13}
\]

Session 5 proves a Gaussian regime on windows $R=o(\sqrt L)$.
The present conclusion applies to pressure capture on a larger range
of windows. It makes no assertion of a Gaussian law on the intermediate
windows $\sqrt L\ll R\ll\ell_P/L$.

## 3. A necessary window size for capturing singular pressure

Let $A$ have coarse diameter at most $R$. Every pair in (SE7) is then
counted in (SE9), so

\[
 F_{L,A}(H)\le
 \frac{H^2}{2}\left(1+\frac{26C_{\rm IR}R^2}{L}\right).
 \tag{SE14}
\]

Fix $0<\theta<1$. Suppose this finite window captures a fraction
$\theta$ of the thermodynamic pressure:
$F_{L,A}(H)\ge\theta p_L(H)$. Equations (SE4) and (SE14) imply

\[
 \boxed{
 (LR)^2\ge
 \frac{2\theta-\varepsilon}{26C_{\rm IR}}\,
       \ell_P(h)^2
 \qquad(\varepsilon<2\theta).
 }
 \tag{SE15}
\]

Thus any finite retained-spin description that captures a fixed leading
pressure fraction must include an original-lattice diameter comparable
to $\ell_P(h)$. This conclusion uses the actual finite-source
expectation of the original state; it is not a lower bound deduced from
a proposed effective interaction representation.

For cubes $A_n=\{0,\ldots,n-1\}^3$, their pressure converges to $p_L(H)$,
so such windows exist. Equation (SE15) is a lower bound on their
necessary size, not an upper estimate for how soon that convergence
occurs. In particular it does not identify a sharp crossover.

## 4. The response-field marginal is stable under decimation

For the critical pressure $F=P$ or $F=Q_L$, one has

\[
 F(0)=0,\qquad F'(0+)=0.
 \tag{SE16}
\]

For $P$, the second assertion is critical magnetization continuity.
For every fixed $L$, the magnetic lower bound makes $D_L(h)\to0$,
and (SE4), together with $P(h)=o(h)$, gives $Q_L(h)=o(h)$.
Convexity then gives $Q_L'(0+)=0$ as well.

Accordingly,

\[
 \rho_F^h(ds)=
 \frac{h^2(1-s)F''(sh)}{F(h)}\,ds,\qquad 0<s<1,
 \tag{SE17}
\]

is a probability measure. Its CDF is the exact expression

\[
 \boxed{
 {\cal C}_F^h(s)
 =\frac{F(sh)+(1-s)hF'(sh)}{F(h)},\quad 0<s\le1;
 \qquad {\cal C}_F^h(0)=0.
 }
 \tag{SE18}
\]

This follows by integrating $(h-u)F''(u)$ from $0$ to $sh$.
The vanishing zero-field derivative is essential. For a pressure with
$F'(0+)>0$, (SE17) has mass
$1-hF'(0+)/F(h)$, and the missing linear contribution must be retained
separately; it cannot be treated as covariance response by the present
definition.

The finite-volume version of (SE18) is precisely the field marginal of
(SE8). The adopted positive-field derivative hierarchy identifies its
thermodynamic limit with (SE17). Since $Q_L(h)=L^{-3}p_L(L^3h)$,
$\rho_{Q_L}^h$ is the retained response distribution of $u/H$ at $H=L^3h$.

Here there is a useful uniform transfer, including fields close to zero.
Let $D=D_L(h)\le1/16$. The function $D_L$ is nondecreasing, by the
pressure elasticity bound $hP'/P\le2$. For $0<s\le1$, (SE4), (SE6),
and convexity $P(sh)\le sP(h)$ give

\[
 0\le Q_L(sh)-P(sh)\le3D\,P(sh),
\]
\[
 (1-s)h|Q_L'(sh)-P'(sh)|
 \le13(1-s)\sqrt D\,\frac{P(sh)}s
 \le13\sqrt D\,P(h).
 \tag{SE19}
\]

The apparent $1/s$ derivative loss is canceled by the convexity bound.
Also $Q_L(h)/P(h)-1\le3D$, and the CDF numerator for $P$ lies
between zero and $P(h)$. Comparing the two quotients in (SE18) therefore
proves

\[
 \boxed{
 \sup_{0\le s\le1}
 |{\cal C}_{Q_L}^h(s)-{\cal C}_{P}^h(s)|
 \le13\sqrt D+6D\le15\sqrt D
 =15\sqrt K\,\varepsilon^{1/4}.
 }
 \tag{SE20}
\]

The CDF estimate is a Kolmogorov-distance bound; no total-variation
comparison is claimed. It is an actual preservation statement for a
normalized susceptibility observable, while (SE11) locates the spatial
response that the locally weak retained law must still carry.

As a conditional interpretation only, if $P$ is regularly varying with
index $p>1$, the existing monotone derivative argument gives
$hP'(h)/P(h)\to p$. Equation (SE18) then yields

\[
 {\cal C}_{P}^h(s)\longrightarrow
       p\,s^{p-1}-(p-1)s^p,\qquad
 \rho_P^h\Longrightarrow
       p(p-1)s^{p-2}(1-s)\,ds.
 \tag{SE21}
\]

This is the $\operatorname{Beta}(p-1,2)$ law. A slowly varying pressure
amplitude cancels from the CDF, so even this selected response shape
would not fix that amplitude. Neither regular variation nor its index
is proved here.

## 5. A single-field susceptibility version with an explicit premise

For $H>0$, the finite-source pressure in (SE3) has

\[
 \chi_{L,A}(H)=F_{L,A}''(H)
 =\frac1N\sum_{z,w\in A}C_{L,A,H}(z,w).
\]

The Lee--Yang derivative hierarchy and the convergence of $F_{L,A}$
give $\chi_{L,A}(H)\to p_L''(H)$ on positive-field compact intervals,
by the same compactness and differentiation argument as DS4--DS12.
This does not require identifying that limit with a sum of
infinite-volume spatial covariances.

Define the original dimensionless susceptibility

\[
 S_P(h)=\frac{h^2P''(h)}{P(h)}
       =E_P(h)\,r_P(h),\qquad
 E_P(h)=\frac{hP'(h)}{P(h)},\quad
 r_P(h)=\frac{hP''(h)}{P'(h)}.
 \tag{SE22}
\]

Because $Q_L''(h)=L^3p_L''(H)$, (SE6) gives

\[
 \boxed{
 |\varepsilon\,p_L''(H)-S_P(h)|
       \le37\sqrt{D_L(h)}.
 }
 \tag{SE23}
\]

At finite volume normalize the covariances at $H$ by
$N\chi_{L,A}(H)$ to obtain a spatial probability measure
$\Sigma_{L,A,H}$. If $S_P(h)>37\sqrt{D_L(h)}$, equations
(SE9) and (SE23) imply

\[
 \boxed{
 \limsup_{A\uparrow\mathbb Z^3}
 \Sigma_{L,A,H}\{|z-w|_\infty\le R\}
 \le
 \frac{\displaystyle\varepsilon+
       26C_{\rm IR}(LR/\ell_P(h))^2}
      {\displaystyle S_P(h)-37\sqrt{D_L(h)}}.
 }
 \tag{SE24}
\]

In particular, if $S_P(h)\ge s_0>0$ along a schedule
$\varepsilon\to0$, then $p_L''(H)$ is at least
$(s_0+o(1))/\varepsilon$, and the normalized single-field response
escapes every original radius $o(\ell_P(h))$. A hypothesis
$r_P(h)\ge r_0>0$ implies this with $s_0=r_0$, since $E_P\ge1$.

There is no such pointwise susceptibility floor among the inputs used
here. A large integrated pressure response can be concentrated at
fields much smaller than $H$. Thus (SE23) must not be converted into a
relative susceptibility estimate when $S_P$ may approach zero.
The unconditional theorem is the pressure-integrated statement (SE11).

## 6. The scale in pressure-normalized physical units

For $h=b(a)=P^{-1}(a^3)$, define

\[
 \rho_P(a)=a\,\ell_P(b(a))
          =\frac{a^{5/2}}{b(a)},\qquad
 \varepsilon_a=\frac{b(a)^2L^3}{a^3}.
 \tag{SE25}
\]

The retained mesh is $aL$. Since $P(h)\le h$ implies $b(a)\ge a^3$,
$\varepsilon_a\ge(aL)^3$. Hence $\varepsilon_a\to0$ already ensures
that this retained physical mesh vanishes.

For a physical separation threshold $r\ge0$, use
$R=\lfloor r/(aL)\rfloor$ in (SE11). The resulting bound is

\[
 \boxed{
 \limsup_{A\uparrow\mathbb Z^3}
 \Pi_{L,A,L^3b(a)}
       \{|aL(z-w)|_\infty\le r\}
 \le\frac{\varepsilon_a}{2}
       +13C_{\rm IR}\left(\frac r{\rho_P(a)}\right)^2.
 }
 \tag{SE26}
\]

Thus the proved spatial lower scale for leading pressure response is
$\rho_P(a)$ in continuum coordinates. The known magnetic bound
$P(h)\ge A h^{4/3}$ gives
$\ell_P(h)\ge\sqrt A\,h^{-1/3}$ and
$\rho_P(a)\ge A^{3/4}a^{1/4}$; these lower bounds do not select its
asymptotic behavior.

The same scale explains the previously recorded zero-field collapse
criterion. The adopted infrared variance estimate
[source-growth, SG34][source-growth] reads

\[
 \operatorname{Var}\Psi_a(f)
       \le C_f\,b(a)^2a^{-5}
       =C_f\,\rho_P(a)^{-2}
 \tag{SE27}
\]

for each fixed Schwartz test. Consequently, if $\rho_P(a)\to\infty$,
these zero-field observables collapse, while (SE26) says that the
homogeneous pressure response lies beyond every fixed physical radius.
This interpretation does not prove that this regime occurs. Conversely,
a positive same-normalization variance lower bound forces $\rho_P$
to stay bounded along that sequence, but does not determine a pressure
amplitude.

If the desired pure-power behavior eventually holds,
$b(a)=a^{3-\Delta_\sigma}{\cal L}(a)$ with
$\mathcal L(a)\to\mathcal L_*>0$ and $\Delta_\sigma>1/2$, then

\[
 \rho_P(a)=\frac{a^{\Delta_\sigma-1/2}}{{\cal L}(a)}
          \longrightarrow0.
 \tag{SE28}
\]

Accordingly, the present infrared-based lower scale can be a vanishing
fraction of a macroscopic continuum distance. It cannot by itself
establish noncollapse or identify the true field correlation length.
An improved actual spatial covariance estimate would sharpen (SE9);
the exact local budget in (SE10) can also be written with
$\sum_{|z|_\infty\le R}G(Lz)$ in place of the infrared upper bound.

### Relation to the thermal pressure window

The complementary [thermal pressure note](thermal-pressure-window.md)
uses the parameter $|\delta\beta|\ell_P(h)^2$ for pressure stability,
whereas exact decimation here uses $L^3/\ell_P(h)^2$.
Their product is $|\delta\beta|L^3$. Thus the same rigorously defined
pressure scale enters two different error budgets. Algebraically the
balanced choice $\ell_P(h)^2=\sqrt{L^3/|\delta\beta|}$ makes both
parameters equal to $\sqrt{|\delta\beta|L^3}$.
The thermal note's (TP23) instead balances the proved pressure errors,
which involve the square root of the decimation parameter; that gives
its different power $A^{1/3}$ for $A=12|\delta\beta|L^3$.
This comparison is about the displayed pressure bounds; it does not
identify a sharp thermal exponent or an actual correlation length.
The response-probability normalization in (SE16)--(SE18) remains
restricted to pressures with vanishing zero-field derivative.

## 7. What this requires of an amplitude mechanism

The exact retained description preserves the susceptibility primitive
with an integrable error, as proved in DS24--DS30. The current result
specifies where the pressure-relevant response must be sought in that
description. Local product convergence, finite coarse neighborhoods,
and even growing windows of size $o(\ell_P/L)$ cannot account for a
fixed fraction of the singular pressure in the preserving window.

A proposed retained-variable stability mechanism should therefore
control response on windows at least of this scale, or explicitly
retain the missing distant covariance response. This is a necessary
spatial budget, not the summable susceptibility-drift estimate itself.
The field-posterior transfer (SE20) preserves a normalized shape and
likewise does not select the pressure amplitude.

The remaining targets are still actual convergence or summability of
$r_P(h)-(p-1)$ for some $p>1$, a same-normalization nonzero field,
full-law uniqueness, and the OS and conformal conclusions. The present
note adds an actual lower spatial budget and a stable normalized
response observable to those interfaces.

## Sources and provenance

* Session-5 [scalar-pressure-window.md][window], read at
  56d8b6748f6528c962bb6f63b45124b61c485f04, blob
  f124a46a2efaa2ec96d0f8e8ad65d2bfdd061da9: exact pressure definition
  and source-preserving window, local product/entropy results, and
  the distinct sufficient Gaussian regime.
* Session-5 [scalar-influence-escape.md][influence], same snapshot,
  blob 35ad77d88af3a67b2eba00cd53d602171e48e7c4: adopted precise
  original-model scopes of Ding--Song--Sun covariance domination,
  pointwise infrared decay, and critical continuity. Its influence
  lower budget is a different observable from (SE8).
* [decimation-drift-transfer.md](decimation-drift-transfer.md),
  DT2--DT5 and DT12: pressure comparison, magnetic lower-bound
  provenance, elementary pressure inequalities, and first-derivative
  transfer.
* [decimation-susceptibility.md][susceptibility], DS4--DS5,
  DS12, and DS24--DS30: positive-field derivative regularity and
  susceptibility transfer, with their stated Lee--Yang provenance.
* [source-growth.md][source-growth], SG34: adopted zero-field
  infrared variance bound used only for interpretation in (SE27).
* (SE7)--(SE28), except explicitly adopted inputs, are deductions in
  this note. In particular the spatial-pressure response bound,
  finite-window pressure obstruction, and response-CDF transfer are
  not claimed as existing session-5 conclusions.

[window]: ../../critical-3d-ising-conformal-limit-phase-2-session-5/work/scalar-pressure-window.md
[influence]: ../../critical-3d-ising-conformal-limit-phase-2-session-5/work/scalar-influence-escape.md
[susceptibility]: decimation-susceptibility.md
[source-growth]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md
