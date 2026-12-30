# A mixed current budget for deletion loss and source avoidance

Date: 2026-10-29. Eighth exploration batch, starting from
`main@32083393201365103a4f30769edec0cf21c25e83`.
The unit ENTRY was read in full. These are author derivations from the
specified finite current identity, without an independent review or a
literature-priority claim. The critical non-Gaussian conformal-limit
problem remains open.

## 1. The original experiment and the new budget

Let H be a finite free ferromagnetic pair Ising graph at zero field.
Fix a nonzero source with nonnegative coefficients. Write

\[
 X=\sum_iw_i\sigma_i,\qquad
 v=\mu_HX^2>0,\qquad K=-\kappa_{4,H}(X),\qquad
 c_i=\mu_H(X\sigma_i),\quad
 u_i=-\kappa_{4,H}(X,X,X,\sigma_i).
 \tag{MC1}
\]

Thus `sum_i w_i c_i=v` and `sum_i w_i u_i=K`.
No variance normalization is imposed in the finite calculation.

The law Q first chooses ordered marks (a,b) with probability
`w_a w_b G_H(a,b)/v`, then the original independent currents with
boundaries `a triangle b` and the empty set. Let C be their complete
union component containing the marked vertex a, and put D=H minus C.
A repeated pair retains its marked vertex. All unused exterior
components have their original summed weights. The induced free graph
D keeps the original internal couplings and the restricted source.

Extend retained quantities by zero outside D, and set

\[
 \begin{split}
 v_D&=\mu_DX_D^2,\qquad \delta_C=v-v_D,\\
 c_i^D&=\mathbf1_{\{i\in D\}}\mu_D(X_D\sigma_i),\qquad
 r_i(C)=c_i-c_i^D,\qquad I_i(C)=\mathbf1_{\{i\in C\}},\\
 s_C&=\sum_{i\in C}w_i,\qquad
 M=\max_{w_i>0}c_i,\qquad \bar\delta=E_Q\delta_C=\frac K{2v}.
 \end{split}
 \tag{MC2}
\]

GKS gives `r_i>=0`, `delta_C>=0`, and
`delta_C=sum_i w_i r_i(C)`. The last equality for the mean loss is the
quadratic coefficient of the original component identity
[GG7--GG8][GG], also used in [RR1--RR6](relative-complement-response.md).

The new exact one-site mixed identity is

\[
 \boxed{
 E_Q r_i=\frac{u_i}{2v},\qquad
 E_Q r_i^2+E_Q[\delta_C I_i]=\frac{c_i u_i}{v}.}
 \tag{MC3}
\]

In particular every term on the left is nonnegative. Contracting
with the original source proves the budget

\[
 \boxed{
 E_Q\sum_iw_i r_i^2+E_Q[\delta_C s_C]
 =\frac1v\sum_iw_i c_i u_i
 \le\frac{MK}{v}=2M\bar\delta.}
 \tag{MC4}
\]

The bound controls source mass under the *variance-loss selected*
original component law. It is stronger for that purpose than an
unweighted bound on the probability of pinning C. In particular it
does not require `M=o(K)`.

## 2. Two field variables in the exact component identity

For a fixed site i introduce the finite analytic pressures

\[
 \begin{split}
 F_H(h,z)&=\log\mu_H e^{hX+z\sigma_i},\\
 F_D(h,z)&=\log\mu_D
   e^{hX_D+z\mathbf1_{\{i\in D\}}\sigma_i},\qquad
 \Delta_C(h,z)=F_H(h,z)-F_D(h,z).
 \end{split}
 \tag{MC5}
\]

Here the second term in the exponent of F_D is zero when i is
removed. At nonnegative h,z, attach one ghost with couplings
`h w_j+z 1_{j=i}`. The switching proof of GG7 applies to these
nonuniform nonnegative fields without changing the two source marks.
On the event that their complete union component avoids the ghost,
its internal current weight is the original zero-field weight; its
complete exterior keeps precisely the field restricted to D. Summing
the two marked source weights therefore gives

\[
 \boxed{
 \frac{\partial_h^2 F_H(h,z)}v
   =E_Q\exp[-2\Delta_C(h,z)].}
 \tag{MC6}
\]

This is a direct two-variable extension of GG8, with the same original
Q on the right. It is not a comparison of two different component
laws. Both sides are analytic near (0,0), and equality on a positive
real rectangle determines all Taylor coefficients there. No
positive-field fourth-cumulant sign is needed.

The quadratic part of Delta is

\[
 \Delta_C(h,z)
 =\tfrac12\delta_C h^2+r_i h z+\tfrac12 I_i z^2
    +\text{terms of total degree at least four}.
 \tag{MC7}
\]

The coefficient of h z on the left of MC6 is `-u_i/v`, and on the
right it is `-2 E_Q r_i`. This proves the first identity in MC3.
It also supplies `u_i>=0` directly from the same-source row loss;
an additional higher-cumulant monotonicity input is unnecessary.

## 3. The repeated spin closes the sixth-order coefficient

For a zero-field graph and any linear spin source Y, the identity
`sigma_i^2=1` gives

\[
 \kappa_4(Y,Y,\sigma_i,\sigma_i)
 =-2\mu(Y\sigma_i)^2.
 \tag{MC8}
\]

Consequently the coefficient of `h^2 z^2` in Delta is
`-(c_i^2-(c_i^D)^2)/2`. This formula includes i outside D, since all
derivatives in the missing spin direction are then zero.

The mixed sixth cumulant is also explicit. Under the hX tilt put
`m_i(h)=mu_(hX) sigma_i`. Global spin symmetry and MC1 give

\[
 m_i(h)=c_i h-\frac{u_i}{6}h^3+O(h^5),\qquad
 \partial_z^2 F_H(h,0)=1-m_i(h)^2.
 \tag{MC9}
\]

Taking four derivatives in h proves

\[
 \kappa_6(X,X,X,X,\sigma_i,\sigma_i)=8c_i u_i.
 \tag{MC10}
\]

The coefficient of `h^2 z^2` in the left side of MC6 is therefore
`2c_i u_i/v`. In the right side, the fourth-order term of the
exponent contributes `c_i^2-(c_i^D)^2`, while the square of its
quadratic term contributes `2r_i^2+delta_C I_i`. Thus

\[
 \frac{2c_i u_i}{v}
 =E_Q\{2r_i^2+\delta_C I_i+c_i^2-(c_i^D)^2\}.
 \tag{MC11}
\]

Use `c_i^2-(c_i^D)^2=2c_i r_i-r_i^2` and the already proved first
identity in MC3. This yields its second identity exactly. Summing
with w_i proves MC4. All sums and derivatives are finite, and the
argument permits repeated source marks throughout.

The inherited visit identity `Q(i in C)=c_i^2/v` also permits the
more resolved nonnegative decomposition

\[
 E_Q[\mathbf1_{\{i\in D\}}r_i^2]
 +E_Q[\delta_C I_i]+\frac{c_i^4}{v}
 =\frac{c_i u_i}{v}.
 \tag{MC12}
\]

This records rather than discards the fully removed-site contribution.

## 4. The relative cost of excluding direct pin hits

For K>0 define the original variance-loss selected probability
`Q_delta(dC)=delta_C Q(dC)/bar delta`. The source can be nonzero only
on finitely many sites here, and the usual repeated-source fourth
terms give K>0. MC4 implies

\[
 E_{Q_\delta}s_C\le2M.
 \tag{MC13}
\]

Let ordinary independent Poisson pin clocks have rates w_i. At time
t, conditional on C, their probability of avoiding C is `e^{-t s_C}`.
Hence for every t>=0,

\[
 \begin{split}
 E_Q[\delta_C(1-e^{-t s_C})]&\le2tM\bar\delta,\\
 E_Q[\delta_C e^{-t s_C}]&\ge e^{-2tM}\bar\delta.
 \end{split}
 \tag{MC14}
\]

The second estimate uses Jensen under Q_delta, not an independence
assumption between the component loss and its source mass.
For every original-record label 0<=a(C)<=1, the lost labelled mass
is bounded by the first right side as well. This is an absolute
error relative to the *total* variance-loss mass; no relative bound
on an arbitrarily small labelled subevent is asserted.

Let W=sum_i w_i, and instead take N ordinary iid visits with site law
`w_i/W`, retaining repeated visits but pinning their support. Conditional
on C, avoidance has probability `(1-s_C/W)^N`. Bernoulli's inequality
and MC4 give

\[
 E_Q\left[\delta_C
     \left\{1-(1-s_C/W)^N\right\}\right]
 \le \frac{2NM}{W}\bar\delta.
 \tag{MC15}
\]

This is the needed direct-hit payment for an actual prefix of
`N=O(W)` iid visits. Using only `E_Q s_C<=M` and a bounded feedback
would instead produce an O(M) absolute error, which can exceed K.
The weighting by the actual deletion loss is essential.

For the prescribed critical source normalized by v=1, the existing
bounds give M_R->0, `bar delta_R=B_R/2`, and `M_R^2/B_R->0`.
Thus MC14--MC15 cost only `o(B_R)` for fixed t or `N=O(W_R)`.
They apply even along a sequence with `B_R->0`. Their use with the
new monotone pin comparison is developed in
[relative-pin-transport.md](relative-pin-transport.md).

## 5. What the identity does not improve by itself

For retained vertices define the pure interaction row

\[
 \rho_i(C)=\mathbf1_{\{i\in D\}}
   \sum_{j\in D}w_j\{G_H(i,j)-G_D(i,j)\}.
 \tag{MC16}
\]

One has `0<=rho_i<=r_i` and `rho_i<=M` on the source support.
The exact MC4 budget therefore controls its source-weighted square,
but by itself gives only the scale `O(MK/v)`. The simpler bound
`sum_i w_i rho_i^2<=M sum_i w_i rho_i<=M delta_C` gives the same
scale with a smaller constant. In particular, the mixed identity
does not turn the shared-pin square-root error
`O(sqrt(M B))` in [RR40--RR41](relative-complement-response.md)
into `o(B)` without another input.

The useful new consequence is MC13--MC15: the source-avoidance error
is small relative to the original response mass. The separate
monotone comparison in relative-pin-transport.md does not require
the stronger full labelled L1 approximation that encountered the
shared-pin obstruction.

No positive lower bound on B, fixed pure-power amplitude, continuum
uniqueness, or conformal covariance is proved here.

## 6. Exhaustion and provenance

For each fixed lattice scale the compact smooth source has finite
support. Apply the identities first in a finite free outer graph with
the prescribed nearest-neighbor couplings. All spin derivatives in
MC1 and MC8--MC10 converge under free exhaustion. The source-weighted
rows and losses are bounded by finite powers of W, uniformly in the
outer graph. Thus the identities and inequalities can be retained as
ordered finite-volume expectations, and the bounds MC14--MC15 pass
to any limiting original current experiment. No infinite ghost
partition or simultaneous unproved limit is required. The critical
scale limit is taken after that outer exhaustion.

* [GG7--GG8][GG], frozen at commit
  `ad44e35149b82033b1705c47aabe30227b469c73`, blob
  `9e5ec48820dd6140f3dfc435b22e4e8b6488d24b`: the complete-component
  switching identity, including repeated marks and the squared
  exterior partition function. The full source was read previously;
  its finite proof was reread for the two-variable extension here.
* [RR](relative-complement-response.md), published in
  `f76b3397dc11a6b3e66f22441d6054db5b4dd5e0`: the original
  variance-loss selected law, soft-feedback comparison, and the
  shared-pin L1 limitation. No relative hard-pin result is imported
  from that earlier note.
* [CD](current-deletion-flow.md) and [SS](source-separation.md): the
  original visit law, critical source normalization, and small row
  bounds used only in the critical specialization.

The two-field coefficient calculation MC3--MC12 and its weighted
avoidance consequence are derived in this note.

[GG]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md
