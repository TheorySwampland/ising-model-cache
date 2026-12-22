# Source-cone curvature and a mixed-moment aggregation certificate

Date: 2026-10-29 (UTC). Session-10 seventh exploration batch, starting from
TheorySwampland/ising-model-cache at
32083393201365103a4f30769edec0cf21c25e83. The root instructions and the
complete current unit ENTRY were reread before this work. These are new
author derivations and an exact algebraic/analytic certificate, not an
independent review. No older checker or partition enumeration was run.

**Eighth-batch continuation.**
[disagreement-aggregation-gate.md](disagreement-aggregation-gate.md)
executes the reduced gate on a homogeneous free 32-spin prism and
pays its curvature budget throughout the rigorous coupling interval.
[finite-volume-aggregation-transfer.md](finite-volume-aggregation-transfer.md)
extends the convex multiplier range to \([0,6]\), supplies physical
boundary-error and robust-threshold formulas, and strengthens the
original finite Binder base. A uniform growing-source mixed gate
and compatible boundary-variance control are still required.

## 1. What the new mechanism provides

The connected-gain condition in
[source-aggregation-gate.md](source-aggregation-gate.md), SA21--SA31,
can be reduced to a sufficient objective involving the mixed fourth
moment \(E[X^2Y^2]\), without \(E[X^3Y]\). Its dependence on the two
unknown second moments is a positive definite quadratic form. Every
known rational center therefore gives a globally valid, one-copy
affine lower objective. A physical moment cell of relative halfwidth
\(h\) loses at most \(48h^2\) in a fixed squared-variance unit. This
supplies an explicit finite-program interface for the actual merge.

The reason that this interface is useful, and the additional physical
input it needs, can be stated sharply. The complete restriction of the
adopted fixed-pair cumulant positivity to two reflection-related
sources is a three-parameter cone. Within that cone the loss of fourth
defect under reflection averaging lies between five and seven times
one particular nonnegative curvature:
\[
 J=-\operatorname{Cov}\big((X-Y)^2,(X+Y)^2\big).
\]
An invariant Binder merge requires a sufficiently small value of this
curvature, or equivalently sufficiently large mixed \(2+2\) defect.
Positivity supplies its sign, not the needed size.

A connected finite nearest-neighbor ferromagnet shows that this is a
real missing premise. In a completely specified \(2\times4\times5\)
prism, both 20-spin halves have Binder ratio strictly above \(1/10\),
while their union has ratio strictly below \(1/10\). The law has
positive couplings, full physical ferromagnetic inequalities,
Lee--Yang, and reflection positivity. Its two source variances can be
arbitrarily close to perfectly correlated. The couplings are
inhomogeneous: this is an obstruction to a universal moment-cone
argument, not a counterexample in the uniform critical infinite
cubic model.

## 2. Exact two-source positivity cone

### 2.1 Model and inherited input

Work in one zero-field ferromagnetic Ising law. Finite-volume free laws
suffice below; the formulas also pass to reflection-invariant
infinite-volume limits for finite sources. Let \(X,Y\) be nonnegative
linear sources exchanged by a measure-preserving reflection.
“Nonnegative” describes their spin coefficients, not their realized
magnetizations. Write
\[
\begin{gathered}
 v=EX^2=EY^2>0,\qquad c=EXY,\qquad 0\le c\le v,\\
 d=D(X,X,X,X),\quad
 e=D(X,X,X,Y)=D(X,Y,Y,Y),\quad
 f=D(X,X,Y,Y),\\
 D(Z_1,Z_2,Z_3,Z_4)=-\kappa_4(Z_1,Z_2,Z_3,Z_4),\qquad
 B_X=d/v^2.
\end{gathered}
\tag{SC1}
\]
In particular
\[
 V_{X+Y}=2(v+c),\qquad D_{X+Y}=2d+8e+6f.
\tag{SC2}
\]

The adopted fixed-pair theorem is
\(D(Z,Z,A,B)\ge0\) for an arbitrary signed linear source \(Z\) and
nonnegative linear sources \(A,B\). Its provenance is the frozen
3.3.2 manuscript identified in Section 7, Sections 1 and 7. The recent
session-1
[overlap-projection-20.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-projection-20.md),
SD26--SD29, applies that inherited theorem to positive linear
conditional projections. Neither the theorem nor positive-source
convexity is claimed as new here.

### 2.2 Complete restriction to this span

Apply the theorem with \(Z=\alpha X+\beta Y\) and last pair \(XX\),
\(XY\), or \(YY\). It gives
\[
 \begin{pmatrix}d&e\\e&f\end{pmatrix}\succeq0,\qquad
 \begin{pmatrix}e&f\\f&e\end{pmatrix}\succeq0,\qquad
 \begin{pmatrix}f&e\\e&d\end{pmatrix}\succeq0.
\tag{SC3}
\]
These three conditions are exactly equivalent to
\[
 \boxed{d\ge0,\qquad 0\le f\le e,\qquad e^2\le df.}
\tag{SC4}
\]
Indeed the outside matrices give nonnegative \(d,f\) and their
determinant condition; the middle matrix gives \(e\ge |f|\).
Conversely (SC4) makes all three matrices positive semidefinite.
For last slots \(A=pX+qY\), \(B=rX+sY\), with all four coefficients
nonnegative, the corresponding quadratic form is the nonnegative
combination \(pr\,XX+(ps+qr)\,XY+qs\,YY\). Thus no further inequality
comes from this fixed-pair theorem within the stated span.

This is completeness of the restricted theorem, not a characterization
of all physical two-source Ising moments. It also gives \(f\le d\).
When \(f>0\), this follows from \(f^2\le e^2\le df\); when \(f=0\),
the determinant condition forces \(e=0\).

Combining (SC2) with (SC4) yields the useful two-sided estimate
\[
 \boxed{
  2d+14f\ \le D_{X+Y}\ \le 2d+8\sqrt{df}+6f.
 }
\tag{SC5}
\]
The lower endpoint uses \(e=f\); the upper endpoint uses
\(e=\sqrt{df}\). Both are sharp in the restricted cone.
The upper boundary is realized by the physical matched-pair laws
below. For a physical example on the lower boundary, independent fair
spins with sources \(X=a\sigma_0+b\sigma_1\) and
\(Y=a\sigma_0+b\sigma_2\) have
\(d=2(a^4+b^4)\), \(e=f=2a^4\). The overlap in that example is used
only to demonstrate sharpness of the general source cone.

### 2.3 The mixed defect must beat squared covariance retention

For \(d>0\), put \(\rho=c/v\), \(\chi=f/d\). Then
\[
 \frac{B_X(2+14\chi)}{4(1+\rho)^2}
 \ \le B_{X+Y}\ \le
 \frac{B_X(2+8\sqrt\chi+6\chi)}{4(1+\rho)^2}.
\tag{SC6}
\]
Fix a desired threshold \(0<b\le B_X\), and set
\(\zeta=b/B_X\). A necessary condition for the parent threshold, and
a sufficient condition respectively, are
\[
\begin{aligned}
 \chi&\ge
 \left[
 \max\!\left\{0,\frac{\sqrt{1+6\zeta(1+\rho)^2}-2}{3}\right\}
 \right]^2,
 &&\text{necessary},\\
 \chi&\ge
 \max\!\left\{0,\frac{2\zeta(1+\rho)^2-1}{7}\right\},
 &&\text{sufficient}.
\end{aligned}
\tag{SC7}
\]
The first is obtained by solving the quadratic inequality in
\(\sqrt\chi\) from the upper bound in (SC6); the second follows from
the lower bound. They are not asserted to coincide.

At the invariant boundary \(B_X=b\), every \(0\le\rho<1\) requires
\(\chi>\rho^2\). Indeed, putting \(\chi=\rho^2\) into the largest
allowed parent defect leaves the strictly positive deficit
\[
 4(1+\rho)^2-(2+8\rho+6\rho^2)=2(1-\rho^2).
\]
For \(\rho=1-\delta\), the two thresholds in (SC7) are
\[
 \chi_{\rm necessary}
   =1-\frac85\delta+O(\delta^2),\qquad
 \chi_{\rm sufficient}
   =1-\frac87\delta+\frac27\delta^2.
\tag{SC8}
\]
Thus merely retaining mixed defect in proportion to the square of
the covariance cannot preserve a Binder threshold at its boundary.
This identifies a quantitative physical mixed-defect property that a
critical rectangle argument would have to supply.

## 3. A single positive curvature measures the averaging loss

Set \(U=X-Y\), \(S=X+Y\), \(u=EU^2=2(v-c)\), and
\(s=ES^2=2(v+c)\). Reflection makes \(EUS=0\) and every joint
moment odd in \(U\) vanish. Define
\[
\begin{aligned}
 J&=D(U,U,S,S)
   =us-E[U^2S^2]\\
  &=-\operatorname{Cov}(U^2,S^2)
   =2(d-f),\qquad 0\le J\le us.
\end{aligned}
\tag{SC9}
\]
The lower bound is fixed-pair positivity with positive last source
\(S\). The upper bound uses only \(U^2S^2\ge0\).
The joint observable \(U^2S^2=(X^2-Y^2)^2\) is a square, although
the contrast \(U\) itself has signed source coefficients.

Two nonnegative pieces are
\[
\begin{gathered}
 Q=D(U,U,X,X)=d-2e+f\ge0,\qquad
 R=D(U,U,X,Y)=2(e-f)\ge0,\\
 J=2(Q+R),\qquad \kappa_4(U)=2(R-Q).
\end{gathered}
\tag{SC10}
\]
Expanding the cumulants gives the exact averaging-loss identity
\[
 \boxed{
 16d-D_S=6J-\kappa_4(U)=14Q+10R.
 }
\tag{SC11}
\]
Consequently
\[
 \boxed{
 5J\le16d-D_S\le7J.
 }
\tag{SC12}
\]
Both constants are sharp even within physical ferromagnetic laws,
as the matched-pair calculation below shows. The determinant part of
(SC4) strengthens the lower bound to
\(16d-D_S\ge5J+4(\sqrt d-\sqrt f)^2\): substitute
\(e\le\sqrt{df}\) and subtract \(5J=10(d-f)\).

Reflection averaging is a positive linear conditional projection:
if \(\mathcal F\) is the sigma-field of reflection-invariant events,
then \(E[X\mid\mathcal F]=(X+Y)/2\). Thus the nonnegative loss in
(SC11), divided by 16, is a specialization of the physical projection
loss in session-1 SD27. The coefficient comparison and the resulting
aggregation test here use the extra reflection symmetry. This
conditional record is global; it does not supply a local retained-spin
RG map or the linearity of a general block conditional mean.

Let \(a=d-bv^2\) be the inherited child slack. The exact parent slack is
\[
 \boxed{
 D_S-bs^2=16a+b\,u(u+2s)-(6J-\kappa_4(U)).
 }
\tag{SC13}
\]
Thus a sufficient and a necessary curvature-budget condition are
\[
\begin{array}{ll}
 7J\le16a+b\,u(u+2s),&\text{sufficient},\\
 5J\le16a+b\,u(u+2s),&\text{necessary}.
\end{array}
\tag{SC14}
\]
At the invariant boundary \(a=0\), with \(u>0\), put
\(\tau=u/s\in(0,1]\) and \(\eta=J/(us)\in[0,1]\).
If \(J>0\), let \(\ell=(6J-\kappa_4(U))/J\in[5,7]\). Then
\[
 B_S=B_X(1+\tau)^2-\ell\eta\tau,\qquad
 \eta\le\frac{b(2+\tau)}7\ \text{is sufficient},\qquad
 \eta\le\frac{b(2+\tau)}5\ \text{is necessary}.
\tag{SC15}
\]
For \(J=0\), the exact formula has zero loss by (SC12).

The elementary upper bound \(J\le us\) does not close this test.
Using it in the sufficient condition at \(a=0\) would require
\(7\le b(2+\tau)\), whereas \(b\le2\) and \(\tau\le1\) give an upper
bound of 6. The needed improvement is a quantitative lower bound on
\(E[U^2S^2]\) relative to \(us\), or an equivalent mixed-defect
statement. It is not another use of the sign of \(J\).

## 4. Actual affine interfaces for the finite hierarchy

### 4.1 Eliminate the \(3+1\) mixed moment in a sufficient gate

The connected gate \(H_b\) in SA21 satisfies
\[
\begin{aligned}
 H_b&=T_b+8(e-f),\\
 T_b&:=14f-b(2v^2+8vc+4c^2)\\
    &=(14-2b)v^2-8bvc+(28-4b)c^2-14EX^2Y^2.
\end{aligned}
\tag{SC16}
\]
Therefore \(T_b\ge0\), together with \(d-bv^2\ge0\), proves the
parent Binder threshold. No \(EX^3Y\) is needed in this sufficient
objective. A direct parent test using the available child slack is
\[
\begin{aligned}
 \mathcal R_b&:=2(d-bv^2)+T_b\\
   &=16a+b\,u(u+2s)-7J\\
   &=(20-4b)v^2-8bvc+(28-4b)c^2
       -2EX^4-14EX^2Y^2.
\end{aligned}
\tag{SC17}
\]
Its nonnegativity is the sufficient condition in (SC14).

More generally, for a known \(0\le\lambda\le2\), put
\[
\begin{aligned}
 G_{b,\lambda}
  &:=(2-\lambda)d+14f
       -b\big[(4-\lambda)v^2+8vc+4c^2\big]\\
  &=K_{b,\lambda}-8(e-f)\\
  &=A_\lambda v^2-8bvc+C_b c^2
       +(\lambda-2)EX^4-14EX^2Y^2,\\
 A_\lambda&=20-4b-\lambda(3-b),\qquad C_b=28-4b.
\end{aligned}
\tag{SC18}
\]
Here \(G_{b,0}=\mathcal R_b\) and \(G_{b,2}=T_b\).
For any \(\lambda\ge0\), a proved nonnegative \(G_{b,\lambda}\)
preserves the child threshold, because
\(K_{b,\lambda}=G_{b,\lambda}+8(e-f)\).
The interval \([0,2]\) is used next to obtain a uniform convex
one-copy implementation; it is not a restriction on SA24 itself.

### 4.2 A one-copy tangent certificate with a quadratic error

For \(0\le b\le2\), the quadratic matrix is
\[
\begin{aligned}
 M_{b,\lambda}
 &=\begin{pmatrix}A_\lambda&-4b\\-4b&C_b\end{pmatrix}\\
 &=\begin{pmatrix}14-2b&-4b\\-4b&28-4b\end{pmatrix}
    +(2-\lambda)(3-b)
      \begin{pmatrix}1&0\\0&0\end{pmatrix}\succ0,\\
 \det M_{b,2}
 &=136+8(2-b)(b+16)\ge136.
\end{aligned}
\tag{SC19}
\]
Its first diagonal entry is at least 10 and its second at least 20.
Fix a known rational center \(z_0=(v_0,c_0)^T\), not an optimized
unknown physical moment, and write \(z=(v,c)^T\). The affine
one-copy objective
\[
\begin{aligned}
 L_{b,\lambda,z_0}
 &=2z_0^TM_{b,\lambda}z-z_0^TM_{b,\lambda}z_0\\
 &\quad+(\lambda-2)EX^4-14EX^2Y^2,\\
 G_{b,\lambda}-L_{b,\lambda,z_0}
 &=(z-z_0)^TM_{b,\lambda}(z-z_0)\ge0
\end{aligned}
\tag{SC20}
\]
is a global lower bound. It is affine in the ordinary probabilities
of one common original-law spin table. In particular, the
\(\lambda=2\) objective uses only \(EX^2\), \(EXY\), and \(EX^2Y^2\).
The center need not be correct for validity; it affects sharpness.

On a physical moment cell
\(|v-v_0|\le\varepsilon_v\),
\(|c-c_0|\le\varepsilon_c\), the exact nonnegative remainder is at
most
\[
\begin{aligned}
 E_{\rm cell}
  &=A_\lambda\varepsilon_v^2+
          8b\varepsilon_v\varepsilon_c+C_b\varepsilon_c^2,\\
 \varepsilon_v,\varepsilon_c\le hL
  &\quad\Longrightarrow\quad
 E_{\rm cell}\le[48-\lambda(3-b)]h^2L^2
             \le48h^2L^2.
\end{aligned}
\tag{SC21}
\]
Here \(L>0\) is a known variance unit, fixed before solving the
program; it is not the unknown physical \(v\). For \(T_b\) alone the
coefficient is \(42+2b\le46\). A strict objective margin
\(\gamma L^2\), if established by the physical inputs, is resolved
at the objective level by \(48h^2<\gamma\).

Thus rational affine tangent objectives can replace a product
objective in each SG physical-moment cell, with an explicit
support-size-independent error after fixed normalization. Cells
restrict possible values of physical moments; they do not condition
the Gibbs spin law on a moment value. This is the same disjunctive
scope as SG8--SG14 in
[replica-scale-gate.md](replica-scale-gate.md).

To certify a scale step one must prove a nonnegative lower bound for
these objectives over a valid outer relaxation containing the actual
common-law target. If finite DLR equations are used, all neighbors
needed by their interior equations must be represented. The child
threshold is the established induction premise, not a new universal
boundary condition. No positivity of the unknown \(T_b\), no moment
enclosure, and no strict margin is assumed merely because its
objective now has a small affine representation.

### 4.3 Two-replica form and product-state scope

For two independent copies of the original law \(\mu\), the same
objective is exactly
\[
\begin{aligned}
 G_{b,\lambda}
 =E_{\mu^{\otimes2}}\big[
 &A_\lambda X_1^2X_2^2-8bX_1^2X_2Y_2
    +C_bX_1Y_1X_2Y_2\\
 &+(\lambda-2)X_1^4-14X_1^2Y_1^2\big].
\end{aligned}
\tag{SC22}
\]
The integrand may be symmetrized between copies without changing its
physical value. The curvature itself is the affine objective
\[
 \boxed{
 J=E_{\mu^{\otimes2}}
       [U_1^2S_2^2-U_1^2S_1^2].
 }
\tag{SC23}
\]
The sign of this row is a target-valid consequence of fixed-pair
positivity; an upper bound strong enough for (SC14) remains to be
proved. It must not be inserted as an unexplained feasible-set cut.

In a correlated-boundary mixed-DLR relaxation, these rows are linear
statistics of the joint replica law. They need not equal the same
polynomial evaluated at its averaged one-copy marginal. The physical
product law is a feasible target; a rigorous lower bound for the
linear objective on a valid outer relaxation therefore remains a
certificate. This is the product-target scope of
[replica-bootstrap-lift.md](replica-bootstrap-lift.md).
The one-copy tangent alternative (SC20) avoids factorization for
this sufficient objective, with the explicit approximation cost
already given. Neither alternative identifies a physical marginal
by assuming independence of arbitrary boundary records.

## 5. A connected physical obstruction to automatic preservation

### 5.1 Exact matched pairs explain the failure

First take \(N\) independent zero-field ferromagnetic pairs
\((\sigma_i,\tau_i)\), each of correlation \(t\in(0,1)\), and
\(X=\sum_i\sigma_i\), \(Y=\sum_i\tau_i\). Cumulants add over
independent pairs. The exact moments and slacks are
\[
\begin{gathered}
 v=N,\quad c=Nt,\quad d=2N,\quad e=2Nt,\quad f=2Nt^2,\\
 B_X=\frac2N,\qquad B_{X+Y}=\frac{1+3t}{N(1+t)}<\frac2N,\\
 \left.D_{X+Y}-bV_{X+Y}^2\right|_{b=2/N}
       =-4N(1-t^2),\qquad d-bv^2=0,\\
 J=4N(1-t^2),\qquad
 \frac{16d-D_{X+Y}}J=\frac{7+3t}{1+t}.
\end{gathered}
\tag{SC24}
\]
This realizes \(\chi=\rho^2=t^2\) and \(e^2=df\).
The ratio in the last line approaches 7 as \(t\downarrow0\), and 5
as \(t\uparrow1\), establishing sharpness in (SC12).
The Binder loss is present even when the covariance ratio approaches
one. The next construction removes both the disconnectedness and
the equality of the child to the threshold.

### 5.2 A strictly connected, strictly above-threshold child

Use all 40 vertices of
\(\{0,1\}\times\{0,1,2,3\}\times\{0,1,2,3,4\}\).
Let \(X,Y\) be the equal-spin sources on the two 20-site layers.
Each normal bond has transmission \(t\), hence coupling
\(\operatorname{atanh}t\). Every in-plane nearest-neighbor bond in
both layers has coupling \(\epsilon>0\). Reflection exchanges the
layers. Put
\[
\begin{gathered}
 N=20,\quad b=\frac1{10}=\frac2N,\quad
 E_{\rm plane}=3\cdot5+4\cdot4=31,\\
 H=\sum_{\text{in-plane bonds in both layers}}\sigma_i\sigma_j,
 \qquad \|H\|_\infty\le M=62,\\
 \mu_\epsilon\propto e^{\epsilon H}\mu_0.
\end{gathered}
\tag{SC25}
\]
Here \(\mu_0\) is the matched-pair law. All degrees are at most five;
the graph is an actual nearest-neighbor rectangular subgraph of
\(\mathbb Z^3\).

For a completely specified family with rational transmissions when
\(t\) is rational, choose
\[
\begin{gathered}
 C=10^{12},\quad \delta=1-t^2,\quad
 q(t)=\frac{t^2\delta^2}{2C},\quad
 \epsilon(t)=\operatorname{atanh}q(t),\\
 0<\epsilon(t)\le2q(t)=\frac{t^2\delta^2}{C}
                       \le\frac1C.
\end{gathered}
\tag{SC26}
\]
The elementary inequality follows from
\(\operatorname{atanh}q=\int_0^q(1-x^2)^{-1}dx\le2q\) for
\(0\le q\le1/2\). Thus every edge is strictly ferromagnetic and the
graph is connected.

Let \(A_Z(\epsilon)=D_Z(\epsilon)-bV_Z(\epsilon)^2\).
At \(\epsilon=0\), the \(X\)-spins are independent and
\(E[\tau_i\tau_j\mid\sigma]=t^2\sigma_i\sigma_j\) for \(i\ne j\).
The coefficient of \(\sigma_i\sigma_j\) in \(X^2\) is 2, and in
\(X^4\) it is
\(8+12(N-2)=12N-16\). Therefore
\[
\begin{aligned}
 V_X'(0)&=2E_{\rm plane}(1+t^2),\\
 (EX^4)'(0)&=E_{\rm plane}(12N-16)(1+t^2),\\
 D_X'(0)&=16E_{\rm plane}(1+t^2),\\
 A_X'(0)&=8E_{\rm plane}(1+t^2)\ge248.
\end{aligned}
\tag{SC27}
\]
The child slack initially increases, whereas the parent starts at
\(-80\delta\).

The remainder is controlled without evaluating the partition
function. For every bounded observable \(F\) in an exponential tilt
by \(H\),
\[
\begin{gathered}
 \left|\frac d{d\epsilon}E_\epsilon F\right|
       \le2\|F\|_\infty M,\qquad
 \left|\frac {d^2}{d\epsilon^2}E_\epsilon F\right|
       \le6\|F\|_\infty M^2,\\
 |A_X''(\epsilon)|\le66N^4M^2=40592640000,\\
 |A_{X+Y}'(\epsilon)|\le224N^4M=2222080000.
\end{gathered}
\tag{SC28}
\]
For the second derivative, expand the third joint cumulant of
\((F,H,H)\); the absolute sum of its five coefficients is six.
For the child, use \(A_X=(3-b)V_X^2-EX^4\),
\(V_X\le N^2\), the first two derivative bounds for \(X^2\), and
the second derivative bound for \(X^4\). This gives
\(3(8+12)N^4M^2+6N^4M^2=66N^4M^2\).
For the parent, \(|X+Y|\le2N\) gives
\((192+32)N^4M=224N^4M\). These are uniform bounds along the tilt,
not asymptotic expansions with an unspecified remainder.

Taylor's formula and (SC26) now give
\[
\begin{aligned}
 A_X(\epsilon)
 &\ge\epsilon\left[248-\frac{33N^4M^2}{C}\right]
   =\epsilon\,\frac{387468287}{1562500}>0,\\
 A_{X+Y}(\epsilon)
 &\le-\delta\left[80-\frac{224N^4M}{C}\right]
   =-\delta\,\frac{31249132}{390625}<0.
\end{aligned}
\tag{SC29}
\]
In the parent bound, \(\epsilon\le t^2\delta^2/C\le\delta/C\).
Thus the exact connected physical law satisfies
\(B_X>1/10\) and \(B_{X+Y}<1/10\) for every \(t\in(0,1)\).
Every nonnegative slack multiplier fails on it:
\(K_{b,\lambda}=A_{X+Y}-\lambda A_X<0\) for all \(\lambda\ge0\).

For example, the rational transmissions
\[
\begin{gathered}
 t=\frac15,\qquad q=\frac9{488281250000000},\\
 A_X\ge
   \frac{3487214583}{762939453125000000000}>0,\qquad
 A_{X+Y}\le-\frac{749979168}{9765625}<0
\end{gathered}
\tag{SC30}
\]
follow directly from the same bounds and \(\epsilon\ge q\).
The unperturbed parent Binder is \(1/15\). The displayed perturbed
slacks are rigorous bounds, not claimed exact moment values.

### 5.3 Small contrast and reflection positivity do not remove it

The first derivative estimate for \(X^2\) and \(XY\) gives
\[
 |v_\epsilon-N|,\ |c_\epsilon-Nt|
      \le2N^2M\epsilon,\qquad
 \left|\frac{c_\epsilon}{v_\epsilon}-t\right|
      \le4NM\epsilon\longrightarrow0
       \quad(t\uparrow1).
\tag{SC31}
\]
Here \(v_\epsilon\ge N\) by GKS. Since
\(\epsilon=O((1-t^2)^2)\), the covariance ratio tends to one while
the two strict conclusions in (SC29) continue to hold.
It is strictly below one at finite \(t\), since the positive
finite-coupling law gives positive probability to \(X-Y\ne0\).
Thus no fixed condition \(\rho\ge\rho_0<1\), together with merely
strict child positivity, can make the universal implication valid.
The comparison must account for the size of the child slack or for
the stronger mixed-defect retention.

Reflection positivity also holds. Write
\(h(\sigma)=\sum_{\text{one-layer bonds}}\sigma_i\sigma_j\) and
\(\sigma_A=\prod_{i\in A}\sigma_i\). Expanding the normal-bond
factors \(1+t\sigma_i\tau_i\), for every real function \(F\) on a
layer one obtains
\[
 E[F(\sigma)F(\tau)]
 =
 \frac{\displaystyle\sum_{A\subseteq[N]}t^{|A|}
       \left(\sum_\sigma F(\sigma)e^{\epsilon h(\sigma)}
                                      \sigma_A\right)^2}
      {\displaystyle\sum_{A\subseteq[N]}t^{|A|}
       \left(\sum_\sigma e^{\epsilon h(\sigma)}
                                      \sigma_A\right)^2}
 \ge0.
\tag{SC32}
\]
The law is an ordinary zero-field finite ferromagnetic pair model,
so its original moments also satisfy the physical GKS/GHS,
Lee--Yang, and fixed-pair inequalities used elsewhere in the unit.
Adding any other inequality valid for every such model cannot
exclude this example. It is not an artificial correlated-replica
law or a construction that violates physical positivity.

The limitation is equally precise. The couplings depend on edge
direction, the law is finite and free, and the source halves have
shape \(1\times4\times5\). It is not the critical infinite uniform
cubic law or the prescribed sequence of dyadic critical boxes.
The full original-model DLR constraints, criticality, and quantitative
geometry can therefore supply further inputs. The example proves
that those inputs cannot be replaced solely by the universal
source-cone/Lee--Yang inequalities and a qualitative small contrast.

## 6. Remaining physical scale input and related new work

For an actual reflection merge of growing critical rectangles, the
new positive route is specific: establish \(T_b\ge0\), or a
nonnegative \(G_{b,\lambda}\) with its known child premise, using the
one common original law. Equivalently, control the positive
square-anticorrelation curvature relative to the budget in (SC14).
The affine objectives and quadratic resolution in (SC18)--(SC23)
are finite certificate machinery for doing this. They do not prove
the missing physical estimate at any uncomputed scale.

This advances the interface beyond the scalar anchor limitation
SA20. It does not enlarge a collar or spend an assumed multiplicative
Binder loss at every step. The earlier actual 8-, 16-, 32-, and
64-spin certificates in SA1 remain unchanged.

The concurrent companion
[collective-response-flow.md](collective-response-flow.md)
studies a different possible way to obtain the missing comparison:
varying physical cut couplings. Its CR18--CR19 obtain one-coordinate convexity
for the connected gate and concavity for the curvature \(J\) in
the exact binary-tilt coordinate, and isolates a new simultaneous
edge channel. Its CR25--CR28 homogeneous six-edge rectangular-cycle obstruction
is a physical subgraph at the exact critical coupling. It is
distinct from the inhomogeneous, fully connected source-merge
counterexample here; neither is asserted to be a counterexample in
the full critical infinite-volume state.

## 7. Evidence, source boundaries, and attribution

The new [exact script](source-cone-propagation.py) and
[report](source-cone-propagation.json) use only standard-library
rational arithmetic. One run passed 23 polynomial identities and
five strict rational bounds. It checks the curvature/slack
decompositions, affine tangent remainder and determinant
certificate, exact matched-pair formulas, and the explicit
connected-prism remainder constants. The continuum-in-\(t\)
conclusion follows from the nonnegative factors and uniform bounds
proved above. No 40-site partition sum, numerical optimization,
or unchanged certificate was run.

Reproduction from this directory:

    UV_CACHE_DIR=/tmp/session10-uv-cache uv run --no-project python \
      source-cone-propagation.py --output source-cone-propagation.json

The report certifies the stated algebra and rational inequalities.
It does not independently verify the adopted physical cumulant
theorem, establish a general Lee--Yang theorem, or prove the
critical all-scale gate.

Source boundaries are as follows.

- The fixed-pair PSD theorem and positive-source convexity are
  inherited from
  [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md),
  Sections 1 and 7, blob
  0737ca3d32e3fbb2078b86e61830b2560bdb92c7. The exact
  two-source restriction, sharp curvature comparison, explicit
  affine gate, and connected strict counterexample above are
  applications and deductions, not claims to originate that theorem.
- Session 1
  [overlap-projection-20.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-projection-20.md),
  SD26--SD29, supplies the recent physical projection applications
  used to interpret reflection averaging. Its general linear
  conditional-mean hypothesis is retained. The finite-core
  response controls in
  [retained-response-20.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-20.md)
  require their stated graph, attachment, core-moment, and
  observation-budget assumptions; they do not already prove the
  growing critical rectangle estimate required here.
- Session-10 SA21--SA31 supplies the \(H_b/K_{b,\lambda}\) induction
  framework. SG8--SG14 and
  [replica-bootstrap-lift.md](replica-bootstrap-lift.md) supply the
  physical-cell and replica-product scope. Their older checkers and
  previously obtained numerical values were not rerun.
- [lee-yang-source-gates.md](lee-yang-source-gates.md) records the
  adopted physical Lee--Yang source restrictions. The present
  obstruction is an actual ferromagnetic law, hence is compatible
  with those restrictions; no additional root-location calculation
  is needed to establish this scope.

All other units were used read-only. No shared status, old note, or
remote repository file was modified by this contribution.
