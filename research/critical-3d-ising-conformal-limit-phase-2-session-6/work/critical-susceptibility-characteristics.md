# A susceptibility characteristic gives an explicit actual critical secant

Date: 2026-10-29, America/Los_Angeles. Fifteenth exploration batch.
Starting main: `6a41cfee1244e2ca767db896370cc0484056e14f`.
The complete unit entry was read. Other units remain read-only.
These are exploratory author derivations from the named inputs,
without independent certification or a literature-priority claim.

## 1. The endpoint coefficient now controls the actual critical curve

Retain the complete ordinary pair family of CF and CT,

\[
 \mu_{a,q}\propto\exp(aE_1+qP_2),\qquad
 P_2=\sum_x\sum_{\{y,z\}\subset N(x)}\sigma_y\sigma_z,
 \qquad \beta_I=a_c(0).
 \tag{SC1}
\]

The range-two pair multiplicity is one for an axial displacement
and two for a face diagonal. The previous CT28 comparison
\(\partial_qV\ge\coth(a)\partial_aV-6\coth^2(a)V\)
was proved only at \(q=0\). Its endpoint variance-calibration
slopes could not therefore be substituted for actual critical
secants.

There are finite constants \(\Lambda,B\) and \(q_*>0\) such that

\[
 \boxed{\quad
 a_c(q)\le A(q):=
 \operatorname{arcosh}\!\left[
       \cosh(\beta_I)e^{-q+\Lambda q^2/2}\right],
 \qquad 0\le q\le q_*.
 \quad}
 \tag{SC2}
\]

The constants have the finite local-current specification below;
their numerical size is not optimized. In particular,

\[
 \boxed{\qquad
 a_c(q)\le\beta_I-\coth(\beta_I)q+Cq^2.
 \qquad}
 \tag{SC3}
\]

This is a bound on the actual critical threshold. It is obtained
by transporting correlations and divergent susceptibility along
a finite-volume characteristic, not by interchanging a finite
calibration derivative with a thermodynamic limit.

Combining SC3 with CT19 and the complete soft-to-pair reduction
CF8 gives, for the actual quartic critical coupling and small
\(\tau>0\),

\[
 \boxed{\begin{aligned}
 \frac{3\beta_I}{8}
   -\frac{10\beta_I^2}{8}\coth(2\beta_I)-C\tau
 &\le\frac{\beta_c(1/\tau)-\beta_I}{\tau}\\
 &\le\frac{3\beta_I}{8}
   -\frac{\beta_I^2}{8}\coth(\beta_I)+C\tau.
 \end{aligned}}
 \tag{SC4}
\]

The upper endpoint is now specified in terms of \(\beta_I\)
alone. The older Aizenman--Grimmett bound with an unspecified
positive \(c_*\) remains available; if a separately quantified
\(c_*\) were larger than \(\coth\beta_I\), one could take the
better upper endpoint. No such comparison of those constants is
assumed here. Neither SC2 nor SC4 proves that the critical secants
converge. The original non-Gaussian conformal-limit problem remains
open.

## 2. Finite periodic volumes keep the boundary response exact

Let \(\mathbb T_L=(\mathbb Z/L\mathbb Z)^3\), with \(L\)
larger than all fixed local radii used below. Use its full periodic
nearest-neighbor action and the full periodic star action in SC1.
The finite measure has zero field. Write

\[
 G_L(z,w)=\langle\sigma_z\sigma_w\rangle_{L,a,q},\qquad
 K_L(x,y;z,w)=\operatorname{Cov}_{L,a,q}
                (\sigma_x\sigma_y,\sigma_z\sigma_w).
 \tag{SC5}
\]

All \(K_L\)'s are nonnegative by GKS. Every parameter derivative
below is an ordinary finite sum. The use of periodic volumes is
only a finite calculation device. Section 6 passes to the
prescribed original free state through fixed-box comparison and
passes to a perturbed state only under a subcritical contradiction
assumption. No critical periodic-state identification is required.

Choose once and for all

\[
 a_-=\beta_I/2,\quad a_+=2\beta_I,\quad
 a\in[a_-,a_+],\quad 0\le q\le1,\quad t_-:=\tanh a_->0.
 \tag{SC6}
\]

Only a sufficiently small part of this rectangle will be used by
the final characteristic. Its purpose is to make all local constants
uniform, including at the face \(q=0\).

## 3. Finite-range covariance response costs a nearest-neighbor response

### 3.1 The local current input and its zero-coupling uniformity

We adopt the local geometric assertion in Aizenman--Grimmett,
printed p. 834 immediately before (4.6), in the precise separately
sourced, complete-avoidance form used in session 9's AC8--AC10.
It moves two local current roots between fixed distinct locations
inside a fixed box, preserves their disconnection, and leaves the
exterior unchanged. Deletions may use all bounded-range bonds;
insertions use only a positive spanning backbone. The algorithm
depends only on the local currents. Here that backbone is the
nearest-neighbor lattice.

For the application, the input currents have range two and the
root displacements have length at most three. Choose the assertion's
range parameter at least three. There is a common box \(B_K\),
enlarged if necessary, for the finite collection of displacements
needed below and the target displacement \(e_1\). Its finite set
of potentially modified edges is denoted by \(F\), \(|F|=m\).

The following weight accounting extends AC5--AC6 uniformly to
the present \(q\)-family. For an edge of count parameter \(J\),
the summed weights of zero, positive even and odd counts are

\[
                    1,\quad \cosh J-1,\quad \sinh J.
 \tag{SC7}
\]

On nearest-neighbor edges the three weights are bounded below by
\(q_-:=\min\{1,\cosh a_--1,\sinh a_-\}>0\).
All edge weights are bounded above by a finite \(q_+\), uniformly
for SC6; for example use the maximum of the three expressions in
SC7 over \(0\le J\le\max\{a_+,2\}\).

For either current, a non-nearest-neighbor class which is left
unchanged cancels from the weight ratio. A deleted such class is
replaced by the zero class of weight one and costs at most \(q_+\).
No insertion takes place on those possibly vanishing couplings.
Nearest-neighbor changes cost at most \(q_+/q_-\). There are at
most \(3^{2m}\) local class pairs. Thus one may use

\[
                  C_*=3^{2m}(q_+/q_-)^{2m}<\infty.
 \tag{SC8}
\]

This argument sums all integer-count preimages before comparison.
It neither assumes a bounded number of integer-count preimages
nor divides by \(q\). Source parity and the complete support union
depend only on these three classes, so the local mapping and its
avoidance property survive this summation.

### 3.2 Why the same local assertion applies on a large torus

Here is the localization detail needed for periodic volumes.
Cut a current pair along the fixed surgery box, with the bounded
edge-range collar included in the exterior record. For the effect
of a change inside the box, the exterior enters only through its
union-connectivity partition on the finitely many interface
vertices and its two parity-flux records. Retain the remote source
labels as terminals of that record.

Such a finite record can be realized outside the same box in
\(\mathbb Z^3\). For each component, take a finite tree joining
its prescribed interface vertices and remote terminals. Route
different components by disjoint lattice channels in three
dimensions; finite subdivisions and separate heights suffice.
Keep the original bounded-range interface stubs, and use
nearest-neighbor channels beyond their finite collar. On each
tree edge, assign in each current the parity prescribed by the
terminals on one side. These assignments have even parity at
every new internal vertex. A branch with both parities zero may
be given an even count two in one current when needed to preserve
the required union connection. This realizes both parity records
and exactly the stated union partition, with no added sources.

Apply the adopted geometric assertion to this realization. Its
local algorithm sees precisely the original local current pair.
The resulting local pair therefore also works with the original
torus exterior, because union separation and source parity depend
only on the same interface record. This is an existence argument
for the local output; the auxiliary exterior has no statistical
weight in the actual comparison. The real torus exterior is held
fixed when SC7--SC8 are applied. Take \(L\) larger than the
fixed box and collars so no short periodic identification occurs
inside them. The constants are independent of \(L\).

### 3.3 The finite covariance comparison and its source core

The exact two-current switching formula writes each \(K_L\) as
the sum of its two crossed, separately sourced avoidance weights,
divided by the same sourceless partition function squared.
Apply the local map and SC8 to each crossed pairing. Uniformly in
SC6 and sufficiently large \(L\), for the finite displacement
set \(\mathcal D\subset\{d:1\le|d|_1\le3\}\) used below,

\[
 K_L(x,x+d;z,w)
       \le C_*K_L(x,x+e_1;z,w),
 \qquad z,w\notin x+B_K,\quad d\in\mathcal D.
 \tag{SC9}
\]

The statement includes coincident magnetic labels: both sides
then vanish. It does not assert SC9 when a magnetic label lies
inside the surgery box.

That finite source core has a direct GKS payment. The edge-removal
identity CT10, iterated along nearest-neighbor paths, gives
\(\langle\sigma_U\sigma_x\rangle
 \le t_-^{-|x-y|_1}\langle\sigma_U\sigma_y\rangle\).
Repeated labels are cancelled in the monomial \(\sigma_U\).
If \(x\in z+B_K\) and \(|d|_1\le3\), then

\[
 \begin{split}
 0\le K_L(x,x+d;z,w)
 &\le\langle\sigma_x\sigma_{x+d}\sigma_z\sigma_w\rangle\\
 &\le t_-^{-|x-z|_1-|x+d-z|_1}G_L(z,w)\\
 &\le t_-^{-(6K+3)}G_L(z,w).
 \end{split}
 \tag{SC10}
\]

The same bound holds when \(x\) lies in \(w+B_K\).
At most \(2|B_K|\) anchors are in the two cores. Positivity permits
enlarging the remaining nearest-neighbor sum. Consequently

\[
 \boxed{\quad
 \sum_xK_L(x,x+d;z,w)
 \le C_*\partial_aG_L(z,w)+C_KG_L(z,w),\qquad
 C_K=2|B_K|t_-^{-(6K+3)}.
 \quad}
 \tag{SC11}
\]

The derivative \(\partial_a\) contains all three unoriented
nearest-neighbor directions, so it contains the \(e_1\) sum
on the right of SC9. This is a finite, source-contact-aware
comparison, not a limiting IIC assertion.

## 4. Root deletion at positive range-two coupling

The finite-current deletion used in CG20--CG21 and CT25 has the
following general-coupling form on the finite torus:

\[
 K_L(x,y;z,w)
 \le\sum_u\tanh(J_{xu})K_L(u,y;z,w),
 \qquad x\notin\{z,w\}.
 \tag{SC12}
\]

To see the only change from CT25, in each crossed avoidance term
the current sourced at \(x\) has odd degree there. Delete one
incident odd parity edge. Its exact parity weight is
\(\tanh J_{xu}\); the current source moves to \(u\), and deletion
cannot create a union connection. Sum over possible incident
edges. The two crossed source partition factors cancel against
their unnormalized current weights exactly as in CG20. This works
on any finite graph, including a torus, and zero couplings simply
give zero terms.

In the present model, \(J_{xu}=a\) for nearest neighbors and
\(J_{xu}=q\,m(u-x)\) for range-two neighbors. Put \(t=\tanh a\).
For the source contact \(x=z\), CT26 remains valid at positive
\(q\):

\[
 0\le K_L(z,y;z,w)
  \le G_L(y,w)\le t^{-1}G_L(z,w),\qquad y\sim z.
 \tag{SC13}
\]

There are at most twelve oriented nearest-neighbor pairs rooted
at one of \(z,w\). Sum SC12 over oriented nearest-neighbor
\((x,y)\), and pay those omitted pairs by SC13. The nearest-neighbor
terms on the right produce exactly twice the full star response.
Using \(\tanh(mq)\le mq\), one obtains

\[
 2\partial_aG_L
 \le2t\,\partial_qG_L+12t^{-1}G_L+q\,\mathcal S_{3,L},
 \qquad
 \mathcal S_{3,L}:=
   \sum_x\sum_{y\sim x}\sum_u m(u-x)K_L(u,y;z,w).
 \tag{SC14}
\]

No derivative at \(q=0\) has been substituted for a response at
positive \(q\). The added term in SC14 is precisely the one which
was absent in CT27.

For its complete multiplicity count, write \(x=y+v\), with
\(v\) a nearest-neighbor displacement, and \(u=x+r\), with
\(m(r)>0\). Then \(d=u-y=v+r\) is nonzero and has length at
most three. Define

\[
 n_d=\sum_{|v|_1=1}m(d-v),\qquad
 \sum_d n_d=6\sum_r m(r)=6(6+2\cdot12)=180,
 \qquad
 \mathcal S_{3,L}=\sum_d n_d\sum_yK_L(y,y+d;z,w).
 \tag{SC15}
\]

Thus \(\mathcal D=\{d:n_d>0\}\) is the finite set used in
Section 3. Applying SC11 gives

\[
             \mathcal S_{3,L}
                \le180C_*\partial_aG_L+180C_KG_L.
 \tag{SC16}
\]

Let

\[
 \Lambda=90C_*,\qquad
 B=6t_-^{-2}+90C_Kt_-^{-1}.
 \tag{SC17}
\]

Since \(q\le1\), rearranging SC14--SC16 proves

\[
 \boxed{\quad
 \partial_qG_L(z,w)
 \ge\coth(a)(1-\Lambda q)\partial_aG_L(z,w)
          -B G_L(z,w).
 \quad}
 \tag{SC18}
\]

The constants are uniform in \(L,z,w\). Summing against any
nonnegative finite weights \(w_zw_w\) gives the identical
inequality for the variance \(V_L(w;a,q)\). The additive term
is proportional to that same source covariance or variance,
not to a boundary volume or to the square of the total source mass.

## 5. The integrated characteristic

Set

\[
 q_*:=\min\left\{1,\frac1{2\Lambda},
       \log\frac{\cosh\beta_I}{\cosh a_-}\right\}>0.
 \tag{SC19}
\]

The function \(A\) in SC2 is real and lies in \([a_-,\beta_I]\)
on this interval. Direct differentiation gives

\[
 A(0)=\beta_I,\qquad
 A'(q)=-\coth A(q)(1-\Lambda q),\qquad
 \frac d{dq}\log\cosh A(q)=-1+\Lambda q.
 \tag{SC20}
\]

By SC18,
\(dG_L(z,w;A(q),q)/dq\ge-BG_L(z,w;A(q),q)\).
Therefore

\[
 \boxed{\qquad
 G_L(z,w;A(q),q)
       \ge e^{-Bq}G_L(z,w;\beta_I,0),
 \qquad 0\le q\le q_*.
 \qquad}
 \tag{SC21}
\]

Every nonnegative finite-source variance has the same multiplicative
comparison. The source-contact term is retained and integrated.
It does not need to vanish relative to a thermal derivative.

## 6. Susceptibility transports this bound to the critical threshold

### 6.1 Strictly below the fixed-q threshold really is subcritical

We first make precise the use of sharpness when only the
nearest-neighbor coordinate varies. Suppose \(a<a_c(q)\), with
the parameters in a sufficiently small compact neighborhood of
\((\beta_I,0)\). The unchanged CT17 inequality implies

\[
 a_c(\lambda q)\ge\frac12\operatorname{arcosh}
       \left[e^{-20(\lambda-1)q}\cosh(2a_c(q))\right].
 \tag{SC22}
\]

At \(\lambda=1\) the right side is \(a_c(q)>a\).
Continuity of this explicit expression lets us choose a fixed
\(\lambda>1\), close enough to one, for which
\(\lambda a<a_c(\lambda q)\). The uniformly scaled interaction
\(\lambda(aE_1+qP_2)\) therefore still has zero spontaneous
magnetization. For the homothetic temperature family with fixed
couplings \((a,q)\), the critical inverse temperature is at least
\(\lambda>1\).

Duminil-Copin--Tassion, Theorem 2.1(2), applies to these
translation-invariant finite-range nonnegative couplings. It gives

\[
                 \chi(a,q):=\sum_zG^{\rm f}_{a,q}(0,z)<\infty.
 \tag{SC23}
\]

The plus magnetization is zero. The monotone plus/minus Gibbs
coupling consequently has zero spin disagreement at each site,
so the two extremal measures coincide. This proves uniqueness.
Every subsequential local limit of the zero-field periodic laws
is a Gibbs measure for these finite-range couplings, hence the
periodic laws converge locally to that unique free state.
This passage uses CT17 and the primary sharpness theorem; it does
not assume the new conclusion SC2 or a new continuity theorem
for the critical surface.

### 6.2 A subcritical endpoint contradicts the original susceptibility

Fix \(0<q\le q_*\), and suppose for contradiction that
\(A(q)<a_c(q)\). By Section 6.1, the left side of SC21 converges,
for each fixed pair \(z,w\), to \(G^{\rm f}_{A(q),q}(z,w)\).
For any fixed free box \(B_N\) containing that pair, GKS gives

\[
 G_L(z,w;\beta_I,0)
       \ge G_{B_N}^{\rm f}(z,w;\beta_I,0)
 \qquad\text{once }B_N\text{ embeds in }\mathbb T_L.
 \tag{SC24}
\]

Indeed, start with the free box and isolated remaining vertices
on the torus, and add the other ferromagnetic edges. Thus no
critical torus limit needs to be identified. First send
\(L\to\infty\) in SC21 and then \(N\to\infty\) in SC24:

\[
 G^{\rm f}_{A(q),q}(z,w)
             \ge e^{-Bq}G^{\rm f}_{\beta_I,0}(z,w).
 \tag{SC25}
\]

Now set \(z=0\) and sum over \(w\). The original critical free
susceptibility is infinite, the unchanged input used in TP22
and CT31. Equation SC25 contradicts SC23. Hence
\(A(q)\ge a_c(q)\), proving SC2.

The order of this argument is finite differentiation, finite
integration, target-state thermodynamic limit under a subcritical
assumption, original free-box exhaustion, and finally the
nonnegative susceptibility sum. There is no exchange of a
critical derivative with any infinite-volume limit. In particular,
the nonsummable IIC contact theorem used in CT29 is not needed for
this new phase-boundary passage.

## 7. Complete hardening consequence and remaining tangent problem

Taylor expansion of SC2 gives

\[
 A(q)=\beta_I-\coth(\beta_I)q+O(q^2).
 \tag{SC26}
\]

The upper response estimate CT19 supplies the opposite bound.
Together,

\[
 \boxed{\qquad
 \coth\beta_I-Cq
 \le\frac{\beta_I-a_c(q)}q
 \le10\coth(2\beta_I)+Cq,
 \qquad 0<q\le q_*.
 \qquad}
 \tag{SC27}
\]

The complete soft-to-pair formula remains exactly

\[
 \beta_c(1/\tau)-\beta_I
 =\frac{3\beta_I}{8}\tau
   +a_c\!\left(\frac{\beta_I^2\tau}{8}\right)-\beta_I
   +O(\tau^2).
 \tag{SC28}
\]

It includes the whole even-interaction remainder from CF7--CF8.
Substitution of SC27 proves SC4. The explicit upper endpoint
which CT35 previously established only for endpoint variance
calibrations is therefore also valid for actual critical secants,
but by the new positive-q characteristic proof above.

The remaining scalar question is still whether
\((\beta_I-a_c(q))/q\) converges as \(q\downarrow0\).
SC27 supplies a compact explicit interval, not a unique limit.
The response-average criterion CF22--CF28 keeps its specified
limit order. Its stabilization, the original magnetic fixed
amplitude and the full conformal-limit proposition remain open.

## 8. Source record and what is new

- Own [critical-tangent-geometry.md](critical-tangent-geometry.md),
  blob `7ee2690b190a215ce97112de7c67ecceaf141515`: CT10 is the
  exact finite GKS edge transfer; CT17 is the already established
  nonlinear critical lower comparison; CT25--CT28 provide the
  zero-added-coupling root-deletion calculation and its source
  contacts. CT29's IIC thermal divergence is not used here.
- Own [critical-curve-first-shift.md](critical-curve-first-shift.md),
  starting blob `6cc611ca8dd772895eaf673b74d5df701f736448`:
  CF4--CF8 fix the complete pair multiplicities and the full
  soft-to-pair error; CF22--CF28 retain the unresolved response
  criterion. No effective-action term is dropped.
- Session 9 [axial-contact-response.md][AC],
  blob `60a98a49c7267b620c75f460e44c6d5a80711e87`:
  AC4--AC10 supply the three-class summed-current framework and
  the exact two-crossed-source covariance application. The new
  steps here make its constants uniform for vanishing added
  couplings, justify periodic localization, and pay all source
  cores in a summed derivative inequality.
- Aizenman--Grimmett, *Strict monotonicity for critical points in
  percolation and ferromagnetic models*, J. Stat. Phys. 63 (1991),
  817--835, [primary PDF][AG], DOI 10.1007/BF01029985. The local
  geometric assertion on printed p. 834 before (4.6) was read
  directly, together with pp. 833--834. Its geometric existence
  statement is adopted rather than re-proved.
- Duminil-Copin--Tassion, [arXiv:1502.03050v3][DCT], general
  coupling convention and Theorem 2.1(2): subcritical susceptibility
  finiteness for the fixed finite-range homothetic family. Its
  theorem statement was read directly. The original critical-free
  susceptibility divergence is the unchanged TP22/CT31 input.

No numerical fit, assumed exponent, or finite variance-calibration
limit is used. The central new work is the uniform positive-q
root-deletion payment, its multiplicative correlation characteristic,
and the susceptibility contradiction which turns the endpoint
coefficient into an actual critical-curve bound.

[AC]: ../../critical-3d-ising-conformal-limit-phase-2-session-9/work/axial-contact-response.md
[AG]: https://www.statslab.cam.ac.uk/~grg1000/papers/jsp63-817.pdf
[DCT]: https://arxiv.org/html/1502.03050v3
