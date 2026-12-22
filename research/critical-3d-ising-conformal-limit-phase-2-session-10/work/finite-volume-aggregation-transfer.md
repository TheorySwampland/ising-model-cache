# Finite-volume aggregation: paid boundary errors and a stronger original base

Date: 2026-10-28 (America/Los_Angeles). Eighth exploration batch.
Read baseline: TheorySwampland/ising-model-cache at
cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
The repository guide, complete unit entry, problem and direction were
read. These are author derivations and new acceptance arithmetic, not
an independent review. Other research units are read-only.

## 1. Outcome

The new exact free 32-spin calculation in
[disagreement-aggregation-gate.md](disagreement-aggregation-gate.md)
has two distinct original-model consequences.

First, its lower-endpoint fourth-defect anchor, combined with the
already proved SA scalar inequality, strengthens the actual critical
infinite-volume bounds to
\[
 \boxed{
 B(4\times4\times2)>\frac{123}{500}=0.246,\qquad
 B(4\times4\times4)>\frac{123}{1000}=0.123.
 }
 \tag{AT1}
\]
These are unconditional statements about the prescribed critical free
state. They do not require a new boundary-variance estimate. The earlier
eight- and sixteen-spin bounds remain unchanged.

Second, the free calculation proves a threshold-preserving mixed-source
gate with a strict normalized margin on the full rigorous coupling
interval. This note supplies its exact boundary-error budget. A
free/wired parent-variance ratio at most \(11/10\) would transfer its
threshold \(1/5\) to the original source merge; a ratio at most \(3/2\)
would transfer threshold \(1/10\). Those variance-ratio conditions have
not been certified here. The finite free merge is therefore not silently
identified with an original infinite-volume merge.

There are also two analytic additions. The one-copy convex gate extends
from the previously used multiplier interval \([0,2]\) to \([0,6]\).
For multipliers above two, the negative child-cumulant coefficient
has an explicit variance-increment cost. A normalized slack recursion
then gives an invariant Binder floor under bounded errors; summability
of those errors is unnecessary in its stated contraction range.

## 2. One common source pair in ordered physical laws

Let \(X,Y\) be fixed nonnegative linear sources exchanged by a
reflection. In each reflection-invariant zero-field law write
\[
\begin{gathered}
 v=EX^2=EY^2,\qquad c=EXY,\qquad s=E(X+Y)^2=2(v+c),\\
 d=-\kappa_4(X),\quad e=-\kappa_4(X,X,X,Y),\quad
 f=-\kappa_4(X,X,Y,Y),\\
 A_b=d-bv^2,\qquad
 Q_\lambda=s^2-\lambda v^2,\\
 K_{b,\lambda}=D(X+Y)-bs^2-\lambda A_b,\\
 G_{b,\lambda}=(2-\lambda)d+14f-bQ_\lambda .
\end{gathered}
\tag{AT2}
\]
Here \(s\) is a variance, so \(s^2\) has fourth-moment units.
The source coefficients are unchanged between all laws.

The inherited fixed-pair positivity gives \(e\ge f\). The SA/SC
identities therefore read
\[
 \boxed{
 K_{b,\lambda}=G_{b,\lambda}+8(e-f),\qquad
 D(X+Y)-bs^2=\lambda A_b+G_{b,\lambda}+8(e-f).
 }
 \tag{AT3}
\]
For any known \(\lambda\ge0\), \(A_b\ge0\) and
\(G_{b,\lambda}\ge0\) preserve the Binder threshold. This is an
implication to be certified, not a new universal sign assumption.

For comparison, law 0 is a finite free reference and law 1 is a
larger ferromagnetic zero-field law at larger or equal couplings.
The latter can tend to the original infinite free state. Adjoin
isolated vertices and increase the missing couplings to realize
domain enlargement on a common graph. The physical GKS and
Camia--Jiang--Newman monotonicity inputs, with nonnegative source
coefficients, give
\[
 \Delta v,\Delta c,\Delta s,\Delta d,\Delta e,\Delta f\ge0.
 \tag{AT4}
\]
Raw fourth moments increase as well. In particular,
\[
 0\le\Delta d\le3(v_1^2-v_0^2),\qquad
 0\le v_1^2-v_0^2\le\frac{s_1^2-s_0^2}{4}.
 \tag{AT5}
\]
The first inequality follows from
\(\Delta d=3\Delta(v^2)-\Delta EX^4\); the second follows by
expanding \(s^2=4(v+c)^2\) and using the nonnegative increments
of \(v,c\). These are the specialized PA7/FC11 increment
comparisons, not a new coupling-monotonicity theorem.

A finite symmetrized-wired law supplies \(s_1\le s_{\rm w}\).
It is represented by an unconditioned free ghost, with all original
boundary-edge multiplicities retained. Its even moments are those
of the plus-boundary law. The centered plus fourth cumulant is
not substituted for its zero-mean fourth deficit.

## 3. A larger convex one-copy multiplier family

In ordinary moment coordinates the reduced gate is
\[
\begin{split}
 G_{b,\lambda}
 &=A_\lambda v^2-8bvc+C_b c^2
       +(\lambda-2)EX^4-14EX^2Y^2,\\
 A_\lambda&=20-4b-\lambda(3-b),\qquad C_b=28-4b .
\end{split}
\tag{AT6}
\]
SC19 proved positive definiteness on \(0\le\lambda\le2\).
In fact, for \(0\le b\le2\) and \(0\le\lambda\le6\),
\[
\begin{split}
 M_{b,\lambda}
 &=\begin{pmatrix}A_\lambda&-4b\\-4b&C_b\end{pmatrix}\\
 &=\underbrace{\begin{pmatrix}2+2b&-4b\\-4b&28-4b\end{pmatrix}}_
                  {M_{b,6}}
    +(6-\lambda)(3-b)
                 \begin{pmatrix}1&0\\0&0\end{pmatrix}\succ0,\\
 \det M_{b,6}&=56+24b(2-b)\ge56.
\end{split}
\tag{AT7}
\]
Thus every known rational center \(z_0=(v_0,c_0)\) still gives
the global affine lower objective
\[
 2z_0^TM_{b,\lambda}z-z_0^TM_{b,\lambda}z_0
       +(\lambda-2)EX^4-14EX^2Y^2.
\]
Its exact remainder is
\((z-z_0)^TM_{b,\lambda}(z-z_0)\ge0\).
At halfwidths at most \(hL\), with known variance unit \(L\),
the remainder is at most
\([48-\lambda(3-b)]h^2L^2\le48h^2L^2\).
The physical product-state and common-table scope of SC20--SC23
is unchanged.

For completeness, the exact positive-definiteness endpoint is
\[
 \lambda<
 \lambda_*(b):=
 \frac{20-4b-16b^2/(28-4b)}{3-b}.
 \tag{AT8}
\]
The interval through six is a convenient uniform subinterval,
not an assertion that larger multipliers are useless.
Convexity of the raw-moment objective does not make its physical
cumulant part monotone when \(\lambda>2\); that distinction
requires the next error payment.

## 4. Exact physical transfer, including multipliers above two

Put \(q_v=v_1^2-v_0^2\), \(q_s=s_1^2-s_0^2\).
For \(0\le\lambda\le2\), the cumulant part
\((2-\lambda)d+14f\) increases, so
\[
 G_{b,\lambda}^{(1)}-G_{b,\lambda}^{(0)}
       \ge-bq_s+b\lambda q_v .
\]
For \(\lambda>2\), AT5 instead gives
\[
 G_{b,\lambda}^{(1)}-G_{b,\lambda}^{(0)}
       \ge-bq_s+\{6-\lambda(3-b)\}q_v.
\]
The same two statements hold for \(K_{b,\lambda}\), directly
from its cumulant part \((2-\lambda)d+8e+6f\).
No monotonicity of \(e-f\) is needed or claimed.

Using \(0\le q_v\le q_s/4\) proves the uniform transfer:
\[
 \boxed{
 \begin{aligned}
 G_{b,\lambda}^{(1)}
 &\ge G_{b,\lambda}^{(0)}
             -C_{b,\lambda}(s_{\rm w}^2-s_0^2),\\
 K_{b,\lambda}^{(1)}
 &\ge K_{b,\lambda}^{(0)}
             -C_{b,\lambda}(s_{\rm w}^2-s_0^2),\\
 C_{b,\lambda}
 &=b+\frac{[\lambda(3-b)-6]_+}{4}.
 \end{aligned}}
 \tag{AT9}
\]
Here \(b\in[0,2]\), \(\lambda\ge0\), and \([x]_+=\max(x,0)\).
In particular the coefficient remains exactly \(b\) throughout
\[
 0\le\lambda\le\frac6{3-b}.
 \tag{AT10}
\]
The multiplier may therefore exceed two without an additional
parent-variance cost in this smaller range. For example
\(\lambda=3\) costs \(b\) for \(b\ge1\), and
\((3+b)/4\) for \(0\le b\le1\).

For \(\lambda\le2\), if the individual wired child variance is
also used, the sharper familiar interval certificate is
\[
 G_{b,\lambda}^{(1)}
 \ge (2-\lambda)d_0+14f_0
                 -b(s_{\rm w}^2-\lambda v_{\rm w}^2).
 \tag{AT11}
\]
Indeed \(Q_\lambda=(4-\lambda)v^2+8vc+4c^2\) is increasing
in both nonnegative coordinates. This is the reduced mixed
\(2+2\) specialization of SA26. AT9 packages its parent-only
cost and extends the allowable multiplier scope.

Write the certified relative variance gap as
\[
 \zeta=\frac{s_{\rm w}-s_0}{s_0}\ge0.
\]
If a finite reference proves
\(G_{b,\lambda}^{(0)}\ge\gamma s_0^2\), then AT9 gives
\[
 \boxed{
 G_{b,\lambda}^{(1)}
 \ge s_0^2\{\gamma-C_{b,\lambda}(2\zeta+\zeta^2)\}.
 }
 \tag{AT12}
\]
For \(\lambda\le2\) and \(b>0\), the same threshold transfers
whenever
\(\zeta\le\sqrt{1+\gamma/b}-1\). All coefficients are known
certificate data; the unknown original variance is not used
as an optimization coefficient.

The boundary ratio also has a scalar upper certificate. Let
\(m=E_\Lambda^+(X+Y)\). The already adopted covariance
comparison CM5, or positive-field GHS, gives
\[
 s_{\rm w}
 =\operatorname{Var}_\Lambda^+(X+Y)+m^2
 \le s_0+m^2,\qquad
 \zeta\le u^2,\quad u=m/\sqrt{s_0}.
 \tag{AT13}
\]
Thus a proved upper bound on the actual standardized plus
response can pay AT12. No such uniform growing-source bound
is inferred from the finite merge calculation.

## 5. Uniform errors can preserve a lower threshold

### 5.1 Direct threshold lowering with a finite variance ratio

Suppose \(0\le\lambda\le2\), a finite reference proves
\[
 G_{b,\lambda}^{(0)}\ge\gamma s_0^2,
 \qquad s_{\rm w}/s_0\le1+\zeta .
\]
Choose a desired \(0<b'\le b\). The same cumulant part yields
\[
\begin{split}
 G_{b',\lambda}^{(1)}
 &\ge (b-b')Q_\lambda^{(0)}
           +\gamma s_0^2-b'(s_{\rm w}^2-s_0^2)\\
 &\ge s_0^2\left[
 (b-b')\left(1-\frac\lambda4\right)
        +\gamma-b'(2\zeta+\zeta^2)\right].
\end{split}
\tag{AT14}
\]
The first line uses cumulant monotonicity and
\(Q_\lambda^{(1)}-Q_\lambda^{(0)}
\le s_{\rm w}^2-s_0^2\); the second uses \(s_0\ge2v_0\).
A sufficient invariant threshold is consequently
\[
 \boxed{
 b'\le
 \min\left\{b,\,
 \frac{b(1-\lambda/4)+\gamma}
      {1-\lambda/4+2\zeta+\zeta^2}\right\}.
 }
 \tag{AT15}
\]
This permits a fixed, nonvanishing boundary-variance gap.
The free reference must satisfy its stated gate and the
variance-capture condition at every scale used. Neither
hypothesis is supplied by a single microscopic example.

### 5.2 Normalized slack recursion

The physical endpoint identity gives
\[
 B_{\rm parent}-b
 =r_\lambda(B_{\rm child}-b)
       +\frac{K_{b,\lambda}}{s^2},
 \qquad
 r_\lambda=\frac{\lambda v^2}{s^2}
           =\frac{\lambda}{4(1+c/v)^2}.
 \tag{AT16}
\]
For \(0\le\lambda\le\bar\lambda<4\),
\(r_\lambda\le\bar\lambda/4<1\). If all physical steps have
\(K_{b,\lambda}/s^2\ge-\epsilon\), and a starting source
satisfies \(B\ge b-\eta\), then the same floor persists provided
\[
 \eta\ge\frac{\epsilon}{1-\bar\lambda/4},
 \qquad b-\eta>0.
 \tag{AT17}
\]
This follows by inserting \(B_{\rm child}-b\ge-\eta\) in AT16.
It is a contraction of possible normalized deficits; there is
no product of Binder loss factors. For unequal errors one may
iterate the actual coefficients, or use
\[
 \text{deficit at step }n
 \le(\bar\lambda/4)^n\eta_0+
       \sum_{j<n}(\bar\lambda/4)^{n-1-j}\epsilon_j .
 \tag{AT18}
\]
A bounded error sequence can therefore suffice. This elementary
robustness statement does not manufacture the physical signed-gate
bound. If \(\lambda\ge4\), a paid positive covariance ratio may
still give \(r_\lambda<1\), but the uniform bound used in AT17
no longer follows merely from nonnegative covariance.

## 6. What the new 32-spin certificate pays

The companion calculation uses the free homogeneous
\(4\times4\times2\) prism, split into two reflected 16-spin
sources, throughout
\[
 101/500\le t=\tanh\beta\le1/4.
\]
Its exact transfer polynomials and positive Bernstein
coefficients prove
\[
 A_{1/5}>0,\qquad
 G_{1/5,1}>\frac{s_0^2}{20}.
 \tag{AT19}
\]
They also control every positive relative weighting of the two
halves. The computations use the same actual finite Gibbs law
for every mixed moment. They do not independently maximize
covariance endpoints.

Two convenient rational physical acceptance rules now follow.

* If \(s_{\rm w}/s_0\le11/10\), AT12 gives
  \[
   G_{1/5,1}^{\rm original}>
    s_0^2\left[\frac1{20}-\frac15\frac{21}{100}\right]
       =\frac{s_0^2}{125}.
  \]
  Together with the original child bound \(B\ge1/5\), this
  preserves threshold \(1/5\).
* If \(s_{\rm w}/s_0\le3/2\), AT14 gives
  \[
   G_{1/10,1}^{\rm original}>
   s_0^2\left[
       \frac1{10}\frac34+\frac1{20}
                         -\frac1{10}\frac54\right]=0.
  \]
  It preserves threshold \(1/10\) with the corresponding
  original child premise.

The original 16-spin bound \(B>2/5\) supplies either child
premise at this microscopic step. The variance-ratio premises
have not been executed here, so these are acceptance rules,
not additional claims that the original mixed gates passed.
The stronger original parent Binder statement AT1 is proved
separately below.

A parameter enclosure can be used without inserting a fitted
critical value. If the free gate is certified on the entire
interval, and the ratio of a wired upper-endpoint variance to
a free lower-endpoint variance is at most the displayed bound,
then the same bound holds at the unknown exact critical
parameter. This pays coupling and boundary uncertainty together.
Shrinking that interval or computing the wired reference is
additional work; it was not hidden in AT19.

## 7. The stronger original 32/64-spin base

The new exact lower-endpoint free defect is
\[
 d_{32}^{\rm new}
 =3937.007284807647\ldots .
 \tag{AT20}
\]
The complete rational fraction is in
[disagreement-aggregation-gate.json](disagreement-aggregation-gate.json),
under endpoint_values.critical_lower_t.total_defect.
CJN monotonicity and the certified lower critical endpoint give
\(D_{\rm original}(4\times4\times2)\ge d_{32}^{\rm new}\).

The already established pinned-GHS regression and SA variance
elimination state
\[
 D\ge d,\qquad D\ge2V^3/W^2
 \quad\Longrightarrow\quad
 B\ge(4d/W^4)^{1/3}.
 \tag{AT21}
\]
For \(W=32\) and \(b=123/500\), the new rational acceptance
margin is
\[
 d_{32}^{\rm new}-\frac{32^4}{4}
                         \left(\frac{123}{500}\right)^3
 =34.486334023647\ldots>0.
 \tag{AT22}
\]
For the 64-spin cube, tile by two translated 32-spin rectangles
in the same original state. Entrywise nonnegative mixed
fourth-defect kernels give \(D_{64}\ge2d_{32}^{\rm new}\);
no independence between the rectangles is assumed.
The threshold \(123/1000\) has exactly twice the positive
margin AT22. This proves AT1.

The accompanying
[acceptance arithmetic](finite-volume-aggregation-transfer.py)
and [report](finite-volume-aggregation-transfer.json) use the
new saved fraction without rerunning its transfer or Bernstein
certificate. They also record the convex-matrix identity and
the two exact variance-gap budgets above. The inherited
eight- and sixteen-spin partition sums were not rerun.

As SA20 already proves, this scalar anchor engine cannot
maintain a fixed Binder floor on unbounded source sizes,
even with perfect defect anchors. AT1 strengthens the finite
base. The mixed-gate and boundary-capture conditions are the
separate route to a repeatable step.

## 8. Fixed-support termination and continuation

At an exactly stipulated critical coupling, fix the source
support and exhaust it by reflection-invariant free/wired
boxes. The adopted critical uniqueness makes the free and
wired finite-source moments converge to the original moments.
For \(0\le\lambda\le2\), the lower certificate in AT11 increases
under nested exhaustion: its free cumulant part increases and
its wired \(Q_\lambda\) decreases. Its limit is the original
\(G_{b,\lambda}\). Thus a strictly positive original reduced
gate is detected at some finite support enlargement.

For the extended multipliers, AT9 gives convergence to the
same strict target without the nested-monotonicity assertion.
This is a fixed-support mathematical stopping rule. It supplies
neither a uniform aspect ratio nor a uniform computational cost
for growing sources, and does not itself produce arbitrarily
precise certified enclosures of \(\beta_c\).

The next physical tasks are therefore explicit: prove a
uniform normalized finite-free gate on the actual growing
rectangle sequence, and pay a compatible fixed bound on its
boundary variance ratio or standardized plus response.
The source-cone comparison prism from the preceding batch
still prevents replacing those hypotheses by universal
positivity. The exact folded identities and newly executed
homogeneous prism give more focused targets, not a completed
all-scale argument.

### Attribution

* [source-cone-propagation.md](source-cone-propagation.md),
  SC16--SC23: the reduced gate, raw-moment convexity on the
  earlier multiplier range, and one-/two-copy interfaces.
* [source-aggregation-gate.md](source-aggregation-gate.md),
  SA4--SA8, SA17--SA26: scalar variance elimination,
  same-state tiling, induction identities and separate-anchor
  transfer. AT9, AT14--AT18 and the larger convex range refine
  those existing interfaces.
* [physical-defect-anchors.md](physical-defect-anchors.md),
  PA2--PA8, and
  [free-volume-source-coupling.md](free-volume-source-coupling.md),
  FC11: physical free/wired and fourth-increment comparisons.
  The mixed monotonicity is Camia--Jiang--Newman,
  [Theorem 1](https://arxiv.org/html/2207.12247v2), including
  repeated marks and nonnegative source contractions.
* [collar-moment-stability.md](collar-moment-stability.md),
  CM5--CM6: the actual nonnegative-source covariance comparison
  used in AT13. The strict fixed-support stopping mechanism
  retains the same critical uniqueness input as LS21a--LS21b.
* [disagreement-aggregation-gate.md](disagreement-aggregation-gate.md):
  the concurrent new finite-law theorem and exact 32-spin
  partition-polynomial data. They are used as author results;
  no independent rerun or review is claimed.
