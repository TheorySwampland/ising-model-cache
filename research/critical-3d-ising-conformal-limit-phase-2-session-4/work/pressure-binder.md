# A finite pressure--Binder comparison on the same record scale

Date: 2026-10-28 (America/Los_Angeles). Research baseline:
`56d8b6748f6528c962bb6f63b45124b61c485f04`.
The full unit ENTRY and current status were reread before this continuation.
Status: exploratory author derivation; no independent review or novelty
claim. Other units are read-only sources.
Concurrent session-6 notes were subsequently read in full at main
`019237b81ace44cb09e2da689831736680094289`, including their commit
`b5775d1ec486153a2fba37a7ec23cbb7b6e922b5`; their overlapping scope is
credited below without changing the derivation's research baseline.

## 1. Outcome

Let \(f\ge0\) be a fixed nonzero compact smooth function. At a field \(h>0\)
put
\[
R=P(h)^{-1/3},\quad
M_R(f)=\sum_x f(x/R)\sigma_x,\quad
V_R=\operatorname{Var}_{\mu}(M_R(f)),
\]
\[
z_R=h^2V_R,\qquad
B_R=\frac{-\kappa_4(M_R(f))}{V_R^2},\qquad
X_R(g)=h\sum_xg(x/R)\sigma_x.
\tag{PB1}
\]
Here \(\mu\) is the original critical infinite-volume free state.
The variance \(V_R\) in this note is the variance of the fixed smooth
reference test; it is not a plus-boundary variance. It differs by fixed
comparison constants from the block variance used in the unit status.

Suppose this same field has a subquadratic pressure-record envelope
\[
\frac{P(sh)}{P(h)}\le C_{\rm rec}s^p,\qquad
1\le s\le h_0/h,\qquad 1<p<2.
\tag{PB2}
\]
Then, uniformly over sufficiently large such \(R\),
\[
\boxed{
z_R\le C_{f,p,h_0,C_{\rm rec}}\,
          B_R^{(2-p)/p}.
}
\tag{PB3}
\]
This is a finite-scale inequality. It does not first assume a field
tangent or a positive lower variance.

Combining PB3 with session 3's variance-normalized field bounds gives,
for each \(q\ge1\) and a fixed Schwartz seminorm \(q_N\),
\[
\boxed{
\|X_R(g)\|_q
 \le C_{q,f,p}\,
 B_R^{(2-p)/(2p)}q_N(g).
}
\tag{PB4}
\]
In particular, Gaussianization of the variance-normalized reference
marginal forces the **whole pressure-normalized field** to collapse on
these same record scales, with a rate in its Binder deficit. The
direction is important: pressure collapse alone does not force Binder
vanishing.

The new finite-scale ingredient is a lower bound
\(B_RV_R\ge c_f>0\) from repeated formal source marks. It permits a
source growing with the scale inside the actual record's finite field
window. Without that step, applying a limit-only all-source envelope
at a scale-dependent source would not be justified.

The spatial escape of pressure response and the obstruction to capturing
pressure in a small finite window are already established in concurrent
session 6's [susceptibility-escape.md](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/susceptibility-escape.md),
SE10--SE15 and SE26--SE27. Section 7 below supplies consequences of PB3
in terms of the actual reference Binder deficit: arbitrary finite-source
charge, bounded-amplitude source radius, separation of the laws of one
compact observable, and a free-box pressure bound. The general escape
mechanism is not a new conclusion of this note. Likewise, the boundary
bridge used in Section 6 predates this continuation; the additional
step there is its combination with the finite Binder estimate.

For exact \(p=4/3\) records, PB3 reads
\[
z_R\le C\sqrt{B_R}.
\tag{PB5}
\]
Its validity at every such record is part of the finite theorem.
No unbounded set or positive density of exact endpoint records is
asserted here. The unconditional record-existence input used in this
note is the classical one for each fixed \(p>4/3\).

## 2. Source interface and normalization

The finite inequality uses the following previously established inputs
at their actual-model scope.

* The arbitrary nonnegative-source pressure comparison SG1 from
  [session 2/source-growth.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md).
* The Lee--Yang lower Taylor inequality RS16 from
  [session 2/pressure-record-selection.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-record-selection.md):
  for every finite nonnegative spin source \(Y\),
  \[
  \log\mathbb E e^{tY}
  \ge \frac12\operatorname{Var}(Y)t^2
               +\frac1{24}\kappa_4(Y)t^4,\qquad t\in\mathbb R.
  \tag{PB6}
  \]
  It follows from the finite-source Lee--Yang product and
  \(\log(1+x)\ge x-x^2/2\). The infinite-volume statement is obtained
  with the compact source support fixed before free exhaustion.
* Positivity of \(D_4=-U_4\), including repeated formal marks, and
  GKS nonnegative correlations. The repeated-mark identity used below
  is derived explicitly rather than inferred from a four-distinct-point
  formula.
* Session 3's
  [field-interface.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md),
  FI2--FI7: one fixed nonnegative smooth test provides variance-normalized
  moment and sub-Gaussian bounds for every Schwartz test at the same
  scale. These require only block comparison, stationarity, GKS and GHS.
* Session 3's
  [source-separation.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/source-separation.md),
  SS18: the exact native-current comparison with a uniform cubic
  near-diagonal error.

The source envelope PB2 holds at all continuous \(p\)-records, with
\(C_{\rm rec}=1\); at magnetic dyadic records with \(C_{\rm rec}=2^p\);
and at spatial dyadic records with \(C_{\rm rec}=8\). The latter two
claims are PS9 and PS20 of [pressure-scale.md](pressure-scale.md).
For any \(p>4/3\) there are arbitrarily large such records by the
actual magnetic lower bound. No boundary screening assumption is
used to obtain those records.

For all \(R\) sufficiently large, \(0<B_R\le2\). The upper bound is
\(3-\mathbb E(M_R(f)/\sqrt{V_R})^4\le2\), and positivity follows from
the repeated-mark estimate below. Every field in PB1 has precisely
the pressure normalization because \(P(h)=R^{-3}\).

## 3. A repeated-source lower bound pays the growing source window

There exists \(c_f>0\), independent of sufficiently large real \(R\),
such that
\[
\boxed{
-\kappa_4(M_R(f))\ge c_fV_R,
\qquad B_RV_R\ge c_f.
}
\tag{PB7}
\]

Choose a fixed cube on which \(f\ge a_f>0\). At scale \(R\), it contains
an integer cube \(A_R\) of side comparable to \(R\). Write
\[
A_R^{(2)}=\operatorname{Var}_{\mu}
                  \left(\sum_{x\in A_R}\sigma_x\right).
\]
The same finite tiling and \(L^2\) triangle inequality used in FI2 give
\[
V_R\le C_f A_R^{(2)}.
\tag{PB8}
\]
One can cover the fixed physical support of \(f\) by a fixed number
of translates of \(A_R\), use the upper bound on \(f\), and apply
translation invariance. The constants depend on \(f\), not on \(R\).
No correlation power law is required.

For every pair of lattice vertices, including \(x=y\),
\[
D_4(x,x,x,y)=
3\mu(\sigma_x^2)\mu(\sigma_x\sigma_y)
-\mu(\sigma_x^3\sigma_y)
=2G(x,y).
\tag{PB9}
\]
In the full nonnegative four-source sum for
\(-\kappa_4(M_R(f))\), retain only ordered tuples with the first
three marks equal. Retain further \(x,y\in A_R\). All discarded
terms are nonnegative, so
\[
\begin{aligned}
-\kappa_4(M_R(f))
&\ge2\sum_{x,y} f(x/R)^3f(y/R)G(x,y)\\
&\ge2a_f^4 A_R^{(2)}
\ge \frac{2a_f^4}{C_f}V_R.
\end{aligned}
\]
This proves PB7. The coefficient is deliberately not optimized.

The sum retains only one ordered repeated-mark pattern; it does
not multiply by a coincidence multiplicity. In particular there is
no overcount at \(x=y\).

## 4. Finite-scale proof of the pressure--Binder bound

Let
\[
A_f\ge\sup_{R\ge R_0}R^{-3}\sum_x f(x/R),\qquad
J_{f,p}\ge\sup_{R\ge R_0}R^{-3}\sum_x f(x/R)^p.
\tag{PB10}
\]
These constants are finite because \(f\) is fixed, bounded and compactly
supported. Choose a fixed \(\delta>0\) such that
\[
\delta\le\sqrt6,\qquad
\frac{\delta\|f\|_\infty}{\sqrt{c_f}}\le h_0.
\tag{PB11}
\]
At a record field put
\[
T_R=\frac{\delta}{\sqrt{B_Rz_R}}
=\frac{\delta}{h\sqrt{B_RV_R}}.
\tag{PB12}
\]
The source can depend on \(R\), but PB7 pays its required field range:
\[
hT_R\|f\|_\infty\le h_0.
\tag{PB13}
\]
This is a finite-model estimate, before any field limit.

For source arguments below one, convexity gives
\(P(sh)\le sP(h)\); for larger ones PB2 applies. By SG1 and
\(P(h)=R^{-3}\),
\[
\log\mathbb E e^{T_RX_R(f)}
 \le A_fT_R+C_{\rm rec}J_{f,p}T_R^p.
\tag{PB14}
\]
This uses PB13 at every site. It remains valid when \(T_R<1\).

On the other hand PB6, PB11 and
\(\kappa_4(X_R(f))=-B_Rz_R^2\) give
\[
\begin{aligned}
\log\mathbb E e^{T_RX_R(f)}
&\ge \frac12z_RT_R^2-\frac1{24}B_Rz_R^2T_R^4\\
&=\frac{\delta^2/2-\delta^4/24}{B_R}
\ge\frac{\delta^2}{4B_R}.
\end{aligned}
\tag{PB15}
\]
Combining PB14--PB15 and multiplying by \(B_R\) gives the exact
dimensionless inequality
\[
\frac{\delta^2}{4}
\le A_f\delta\sqrt{\frac{B_R}{z_R}}
 +C_{\rm rec}J_{f,p}\delta^p
       B_R^{1-p/2}z_R^{-p/2}.
\tag{PB16}
\]
At least one term on the right is at least \(\delta^2/8\). Therefore
\[
z_R\le
\max\left\{
 \left(\frac{8A_f}{\delta}\right)^2 B_R,\ 
 \left(8C_{\rm rec}J_{f,p}\delta^{p-2}\right)^{2/p}
         B_R^{(2-p)/p}
\right\}.
\tag{PB17}
\]
Since \(0<B_R\le2\) and \(a=(2-p)/p\in(0,1)\),
\(B_R\le2^{1-a}B_R^a\). This proves PB3, with explicit constants
readable from PB17.

This derivation improves the usable quantifier of the earlier
limit-level RS16--RS18 calculation. Its source \(T_R\) grows if the
variance-normalized deficit becomes small; PB7 is what allows the
record envelope to be used at this source. A claim based only on
pointwise convergence of fixed-source Laplace transforms would
not justify that substitution.

The constants can be chosen uniformly for \(p\) in any fixed compact
subinterval of \((1,2)\), provided \(C_{\rm rec}\) is uniformly bounded.
Thus the calculation also applies to diagonal record sequences
\(p_n\downarrow4/3\). Without exact endpoint records, one should keep
the exponent \((2-p_n)/p_n\), or use any fixed exponent smaller than
\(1/2\) eventually; replacing it uniformly by \(1/2\) is not automatic
when \(B_R\) is very small.

## 5. Whole-field collapse and native-current amplitude

Set
\[
\Psi_R(g)=V_R^{-1/2}M_R(g).
\]
Session 3's FI6--FI7 give, with \(N>3\) fixed,
\[
\log\mathbb E e^{t\Psi_R(g)}
 \le C_{f,N}t^2q_N(g)^2/2,\qquad
\|\Psi_R(g)\|_q\le C_{q,f,N}q_N(g).
\tag{PB18}
\]
Since \(X_R(g)=\sqrt{z_R}\,\Psi_R(g)\), PB3 immediately yields
\[
\boxed{
\log\mathbb E e^{tX_R(g)}
\le C_{f,p,N}t^2 B_R^{(2-p)/p}q_N(g)^2/2.
}
\tag{PB19}
\]
PB4 follows as well. For each \(n\) and real Schwartz tests,
\[
\left|\mathbb E\prod_{i=1}^nX_R(g_i)\right|
\le C_{n,f,p,N}B_R^{n(2-p)/(2p)}
                    \prod_{i=1}^nq_N(g_i).
\tag{PB20}
\]
For odd \(n\) the left side is exactly zero by spin flip, but the bound
does not need that observation.

The same Hermite summation used in FI8 gives a fixed negative Hermite
Hilbert norm, depending only on the reference test and the chosen
seminorm, for which
\[
\mathbb E\|X_R\|_{-s}^2
\le C_{f,p,s} B_R^{(2-p)/p}.
\tag{PB21}
\]
Here \(s\) is taken large enough to make the Hermite sum finite.
Thus \(B_R\to0\) along a fixed-\(p\) record sequence forces convergence
to the zero field in \(L^2\) of this Hilbert space, hence in probability
in \(\mathcal S'\), without extracting another subsequence.
All fixed mixed moments vanish by PB20.

If the variance-normalized marginal \(\Psi_R(f)\) converges to a
standard Gaussian on such a sequence, FI7 supplies fourth-moment
uniform integrability, so \(B_R\to0\). This is a sufficient mechanism
for the collapse just proved. No assertion is made that Gaussianity
of this one marginal forces every variance-normalized field tangent
to be Gaussian.

For the unchanged original two-current quantity \(Q_R(\varepsilon)\)
defined in session 3's SS17, SS18 gives
\[
0\le B_R-2Q_R(\varepsilon)
  \le C_f(\varepsilon+R^{-1})^3.
\tag{PB22}
\]
Inverting PB3 and then applying PB22 gives the quantitative estimate
\[
\boxed{
Q_R(\varepsilon)
 \ge c_{f,p}z_R^{p/(2-p)}
               -C_f'(\varepsilon+R^{-1})^3.
}
\tag{PB23}
\]
Equivalently,
\[
z_R\le C_{f,p}
  \left[2Q_R(\varepsilon)
         +C_f(\varepsilon+R^{-1})^3\right]^{(2-p)/p}.
\tag{PB24}
\]
These use the same field, scale, source normalization and free current
prescription. No independent current law, augmentation or conditional
cluster-independence assumption enters.

A pressure variance floor therefore pays a separated current floor
on a sufficiently small fixed macroscopic window. Conversely, collapse
of the current witness in the ordered limit
\(\lim_{\varepsilon\downarrow0}\limsup_R Q_R(\varepsilon)=0\)
on a record sequence forces full pressure-field collapse.
At a single fixed positive \(\varepsilon\), the explicit
\(O(\varepsilon^3)\) error remains.

## 6. Quantitative boundary consequence

Use the fixed bump \(\psi\) of PS15 in
[pressure-scale.md](pressure-scale.md), and the corresponding
\(L=\lfloor R\rfloor\), \(r=\lfloor L/3\rfloor\).
Concurrent session 6's
[pressure-boundary-scaling.md](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/pressure-boundary-scaling.md),
BS3--BS5, already develops this boundary comparison for the Gaussian
reference test, including an all-field pressure window and a
pressure-normalized variance lower bound. The following compact-bump
form is the earlier PS14--PS15 input; no new boundary control is
claimed here.
The actual scalar pressure bridge gives
\[
z_R\ge
8\left(
\sqrt{C_{\rm SB}^2u_r^2+\frac14}-C_{\rm SB}u_r
\right)^2
\ge\frac{c}{(1+u_r)^2}.
\tag{PB25}
\]
The second inequality follows by rationalizing the square root.
Combining with PB3 yields
\[
\boxed{
B_R\ge c_p(1+u_r)^{-2p/(2-p)}.
}
\tag{PB26}
\]
Thus variance-normalized Gaussianization on pressure records requires
quantitatively diverging boundary influence:
\[
1+u_r\ge c_p B_R^{-(2-p)/(2p)}.
\tag{PB27}
\]
Combining PB26 with PB22 also gives
\[
Q_R(\varepsilon)\ge
c_p(1+u_r)^{-2p/(2-p)}
-C_\psi(\varepsilon+R^{-1})^3.
\tag{PB28}
\]

For \(p=4/3\), these exponents become
\(B_R\gtrsim(1+u_r)^{-4}\) and
\(1+u_r\gtrsim B_R^{-1/4}\).
A growing \(u_r\) is not ruled out. PB26 quantifies the cost of the
Gaussian branch; it does not prove a positive Binder floor.

The all-scale boundary hypothesis is not an input to PB3 or PB19.
It appears here only when the pressure bridge is used to substitute
an actual boundary quantity for \(z_R\).

## 7. Quantitative finite-source localization obstruction

The qualitative local-versus-homogeneous distinction is already in
session 2's magnetic-scale.md, Section 8. Concurrent session 6's
[susceptibility-escape.md](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/susceptibility-escape.md)
goes further: SE10--SE15 give an actual integrated covariance-response
budget and a necessary diameter for finite retained-spin windows to
capture a fixed fraction of pressure. SE26--SE27 express the resulting
spatial escape in pressure-normalized coordinates. These conclusions
are credited as existing concurrent results.

The addition here is to use the actual reference variance \(z_R\) and
PB3 to measure several finite experiments by \(B_R\), including the
law of a single compact observation. Only nonnegative-observation GHS
is needed below; no signed Loewner covariance assertion, decimation
estimate, pointwise susceptibility floor, regular-variation premise,
or boundary-cost bound is used.

For a finite nonnegative source \(H=(H_y)\), let \(\mu_H\) be the
finite-source tilt of the original \(\mu\), and define its pressure-scale
source charge by
\[
\mathcal A_R(H)=\frac{\|H\|_1}{hR^3}.
\tag{PB30}
\]
The source can have arbitrary finite support and need not be spatially
uniform. Let \(\mu_h^{\rm hom}\) be the positive homogeneous-field Gibbs
state at field \(h\). This state is used as a response diagnostic, not
as the zero-field scaling family of the original problem.

For the same reference test \(f\), there is \(C_f<\infty\) such that
\[
\boxed{
0\le\mu_H(X_R(f))
 \le C_f z_R\mathcal A_R(H),\qquad
\operatorname{Var}_{\mu_H}(X_R(f))\le z_R.
}
\tag{PB31}
\]
The covariance row bound behind this statement is
\[
b_y^{(f)}:=\operatorname{Cov}_\mu(M_R(f),\sigma_y)
\le C_f V_R/R^3\qquad(y\in\mathbb Z^3).
\tag{PB32}
\]
To prove it, enclose the support of \(f(x/R)\) in a box of side
comparable to \(R\), dominate the coefficients by \(\|f\|_\infty\),
and use the all-location block row bound NC1 of
[cut-compensation.md](cut-compensation.md). Its block variance is
at most \(C_fV_R\) by the same finite tiling used in PB8. Thus PB32
holds also when \(y\) is far outside the observed region.

Differentiate the finite-source tilt along \(tH\). GHS decreases
each covariance from its zero-source value, so
\[
\begin{aligned}
\mu_H(X_R(f))
&=h\int_0^1\sum_y H_y
      \operatorname{Cov}_{\mu_{tH}}(M_R(f),\sigma_y)\,dt\\
&\le h\sum_y H_y b_y^{(f)}
\le C_f hV_RR^{-3}\|H\|_1
=C_f z_R\mathcal A_R(H).
\end{aligned}
\]
The same GHS comparison gives the variance assertion in PB31.
Free exhaustion pays both statements with the compact observation
and finite source fixed.

For the homogeneous experiment,
\[
\mu_h^{\rm hom}(X_R(f))
=\frac{hM(h)}{P(h)}
       \left(R^{-3}\sum_x f(x/R)\right)
\ge R^{-3}\sum_x f(x/R),
\tag{PB33}
\]
because \(hM(h)\ge P(h)\). Its observation variance is likewise
at most \(z_R\), by the nonnegative-field covariance comparison and
the ordinary homogeneous thermodynamic limit.
If \(A_f^\infty=\int f>0\), the right side in PB33 is eventually
at least \(A_f^\infty/2\).

Consequently, for every fixed fraction \(\eta\in(0,1)\), any finite
source satisfying
\[
\mu_H(X_R(f))
\ge\eta\,\mu_h^{\rm hom}(X_R(f))
\]
must pay
\[
\boxed{
\mathcal A_R(H)\ge\frac{c_f\eta}{z_R}
 \ge c_{f,p}\eta B_R^{-(2-p)/p}
}
\tag{PB34}
\]
on the pressure-record scales of the theorem. This lower bound allows
either growing support or growing source strength. If in addition
\(0\le H_y\le A h\) and the support is in a ball of radius \(L_RR\),
with \(L_R\ge1\), then
\[
\boxed{
L_R\ge c_{f,p,\eta,A}
 B_R^{-(2-p)/(3p)}.
}
\tag{PB35}
\]
The radius is measured in the physical coordinates \(x/R\).
Thus a Gaussianizing variance-normalized record family forces a
diverging physical source radius if the source amplitude is kept at
a fixed multiple of the homogeneous field.

There is also a quantitative separation of the two laws of this
single compactly smeared observable. Let
\[
\mathcal L_{R,H}=\mathcal L_{\mu_H}(X_R(f)),\qquad
\mathcal L_{R,\rm hom}=\mathcal L_{\mu_h^{\rm hom}}(X_R(f)).
\]
If \(C_f z_R\mathcal A_R(H)\le A_f^\infty/4\), their means differ by
at least \(A_f^\infty/4\), and both variances are at most \(z_R\).
Threshold testing at the midpoint of the two means and Cantelli
therefore give
\[
\boxed{
1-\|\mathcal L_{R,H}-\mathcal L_{R,\rm hom}\|_{\rm TV}
\le C_f' z_R
\le C_{f,p}' B_R^{(2-p)/p}.
}
\tag{PB36}
\]
In particular PB36 applies eventually to every uniformly bounded
source-charge family when \(B_R\to0\).
At exact \(p=4/3\) records, the source charge lower bound is
of order \(B_R^{-1/2}\), the radius lower bound of order \(B_R^{-1/6}\),
and the scalar overlap upper bound of order \(\sqrt{B_R}\).

This identifies what a bounded-region localization theorem would
have to contradict on a Gaussianizing family. It does not supply
such a localization theorem. The homogeneous field still acts on
the entire lattice before the scaling limit, while \(H\) is an
explicit finite perturbation.

### A finite free-box pressure deficit

Let \(L\ge R\), and define the actual free-box pressure increment
\[
P_L^{\rm f}(h)=\frac1{|B_L|}
 \log\frac{Z_{B_L}^{\rm f}(h)}{Z_{B_L}^{\rm f}(0)}.
\]
A cube of radius \(L\) is covered by at most \(C(L/R)^3\) translates
of the reference cube used in PB8. Stationarity, covariance positivity
and the \(L^2\) triangle inequality imply
\[
\operatorname{Var}_\mu(S_{B_L})
\le C_f (L/R)^6 V_R.
\]
GKS comparison of free-box positive-source moments with the infinite
free state, followed by GHS, therefore gives
\[
\log\frac{Z_{B_L}^{\rm f}(h)}{Z_{B_L}^{\rm f}(0)}
\le\log\mu(e^{hS_{B_L}})
\le \frac12h^2\operatorname{Var}_\mu(S_{B_L})
\le C_f z_R(L/R)^6.
\]
Since \(P(h)=R^{-3}\) and \(|B_L|\ge cL^3\), one obtains
\[
\boxed{
\frac{P_L^{\rm f}(h)}{P(h)}
\le \min\{1,\ C_f z_R(L/R)^3\}
\le \min\{1,\ C_{f,p}B_R^{(2-p)/p}(L/R)^3\}.
}
\tag{PB37}
\]
The upper bound \(1\) follows independently from SG1 and the same
free-to-infinite GKS comparison.

If a free box captures a fixed fraction \(\eta>0\) of the homogeneous
magnetic pressure, PB37 forces
\[
\boxed{
\frac LR\ge c_{f,p,\eta}B_R^{-(2-p)/(3p)}.
}
\tag{PB38}
\]
Thus near-Gaussianity at variance normalization makes a fixed physical
free box capture a vanishing fraction of the thermodynamic pressure
on pressure-record scales. The necessary enlargement is quantified.
This is directly compatible with the finite-component pressure route:
a uniform bound on the required enlargement would exclude Binder
vanishing. PB37 does not supply that uniform enlargement.
Periodic or plus-boundary finite-box pressures are not substituted
for \(P_L^{\rm f}\).

For comparison, session 6's SE14--SE15 concern finite-source
expectations in the original retained-spin marginal, and their
infrared estimate yields the original-lattice scale
\(\ell_P(h)=\sqrt{P(h)}/h\). PB37 instead concerns the ordinary
finite free-box partition function and uses actual variance comparison
followed by PB3. The distinction in finite-volume prescription and
the explicit Binder dependence are retained. No ordering between the
two necessary radius bounds, and no sharp correlation length, is
asserted. In particular, the extra single-field susceptibility
hypothesis in session 6's SE24 is not part of PB30--PB38.

## 8. What remains unpaid

The finite theorem proves
\[
B_R\hbox{ small on pressure records}
\quad\Longrightarrow\quad
\hbox{the entire pressure field is quantitatively small}.
\]
It does not prove the reverse implication. A vanishing pressure
amplitude can still multiply a non-Gaussian variance-normalized
tangent. Neither the source upper bound nor the Lee--Yang lower
Taylor bound rules that out.

Likewise, a positive Binder floor at variance normalization alone
does not supply a pressure variance floor: PB3 has the opposite
direction. Session 3's variance normalization provides nonzero
field tangents independently, but changing the normalization does
not identify the actual pressure amplitude.

The useful remaining target is a positive lower bound for one side
of PB23/PB25, or an actual-model argument excluding the simultaneous
scenario of Binder decay and the boundary growth required by PB27.
The averaged boundary estimate from the preceding batch remains
unproved. No fixed pure-power normalization, all-scale law,
rotation theorem, smooth Schwinger hierarchy or special conformal
covariance is inferred.

## Source ledger

* Session 2, source-growth.md, SG1: arbitrary-source pressure bound.
* Session 2, pressure-record-selection.md, RS16--RS18: finite-source
  Lee--Yang lower Taylor inequality and its earlier limit-level
  non-Gaussian use. The finite-scale growing-source step PB7--PB17
  is the addition here.
* Session 3, field-interface.md, FI2--FI8, at baseline 56d8b67:
  variance-normalized test comparison, exponential bound,
  moment bound and Hermite tightness. These inputs require no
  conjectured covariance exponent or nonzero pressure amplitude.
* Session 3, source-separation.md, SS4 and SS18:
  nonnegative four-point deficit, including repeated marks, and
  the same-scale original-current comparison with cubic error.
* This unit, pressure-scale.md, PS9, PS14--PS15 and PS20:
  discrete-record source interpolation and original boundary bridge.
* This unit, cut-compensation.md, NC1--NC8:
  all-location block covariance profile and nonlinear positive-source
  response. PB32 extends its block statement to the fixed smooth
  reference test by finite tiling.
* Session 2, magnetic-scale.md, Section 8:
  the earlier qualitative distinction between a collapsed zero-field
  pressure family and a nonzero homogeneous-field mean. PB34--PB36
  quantify the source cost, physical localization radius and scalar
  overlap on record families; they use only positive-source GHS.
* Concurrent session 6,
  [susceptibility-escape.md](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/susceptibility-escape.md),
  read in full at `019237b81ace44cb09e2da689831736680094289`:
  SE10--SE15 already establish the spatial integrated-pressure response
  budget and finite-window pressure obstruction; SE26--SE27 give their
  physical-coordinate interpretation. The Binder-controlled rates in
  PB34--PB38 and the compact-observable law comparison are the
  additional consequences derived here. The decimation comparison,
  conditional single-field susceptibility floor and regularly varying
  interpretation from that note are not hypotheses of this one.
* Concurrent session 6,
  [pressure-boundary-scaling.md](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/pressure-boundary-scaling.md),
  read in full at the same snapshot: BS3--BS5 prove the all-field
  Gaussian-reference boundary window and normalization comparison;
  BS7 and BS31--BS37 control finite-prefix and selected-block
  normalization mismatch under their explicitly unpaid boundary-cost
  premises. PB25 uses the already established compact-bump bridge;
  PB26--PB28 add its consequence through PB3. No averaged premise
  from that note is adopted in the finite Binder theorem.

PB7, PB16--PB17, PB19--PB21, PB23--PB28 and PB34--PB38 are derived above with all
scale, source-window and normalization factors retained. No experiment
or simulation is used.

