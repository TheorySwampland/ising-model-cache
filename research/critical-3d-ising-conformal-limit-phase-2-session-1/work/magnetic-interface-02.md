# Terminal-field localization and the actual current clock of a reflection cut

Date: 2026-10-27 (America/Los_Angeles). Ninth exploration batch, starting from main c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9. The root guide, complete unit ENTRY.md, and both input documents were reread. Other units and frozen Phase 1 are read-only. These are forward author derivations; the original conformal-limit problem remains open.

## 1. What is paid in this note

[magnetic-interface-01.md](magnetic-interface-01.md) paid the explicit magnetic-resolvent part of the pressure boundary cost on a sequence of actual reflection cuts. Its remaining current criterion (RC42) asked for an integral over every field between zero and the terminal field h, after replacing a susceptibility-weighted current average by a spatial supremum and applying GHS to the field derivative.

The present note removes two of those demands from a sufficient noncollapse criterion.

* The whole early-field interval can be paid without any current estimate. Its contribution is at most P(lambda h), hence at most lambda P(h), for every fixed 0<lambda<1. Only the terminal interval [lambda h,h] needs a new spatial estimate. All pressure lengths on that interval are comparable.
* On a reflected bridge, the far response has an exact probability representation with the clock d(m_e(t)^2). The insertion site is sampled with its actual connected susceptibility weight. There is no supremum over insertion sites and no replacement of the clock by dt/t. The resulting integral is finite before any further estimate is assumed.

We also construct the joint field-and-dyadic-scale pressure production law. Its field marginal is exactly P(uh)/P(h), whereas its scale marginal is the probability already constructed in (RC32). Thus the field coordinate has uniformly bounded density and cannot be an escape direction if pressure-normalized fields collapse. Finally, the old large-box tail pays a finite truncation of the current criterion, with an explicit maximum box size.

These are completed reductions and paid error estimates. No upper bound on the remaining terminal-field, susceptibility-weighted deletion survival is proved. In particular this note does not establish pressure noncollapse, a positive limiting fourth defect, or a conformal field.

Concurrent-work attribution. While this draft was being developed, main advanced to 6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434. Its session-2 *interface-allocation.md* and *interface-survival.md* were then read in full. The latter independently pays scale-dependent small-field intervals, weak couplings, a strip near complete restoration, and large scales, and retains the covariance-weighted current sum in a finite middle region. The weighted-current choice and the endpoint/scale truncations therefore overlap with that concurrent result and are recorded as such. The distinctive refinements here are the joint probability (TF5), its uniform pressure-field marginal, the fixed terminal field-ratio window, and the exact magnetization-square clock (TF23)--(TF27). Section 9 explicitly adopts the concurrent weak-coupling payment. No priority claim is made for the overlapping reductions.

## 2. Actual graphs, pressure, and a positive field derivative

Retain the notation of the preceding note. The original critical infinite free state has pressure increment P(t), magnetization M(t)=P'(t), and zero-field covariance
\[
0\le G(x)\le C(1+|x|)^{-1}.
\tag{TF1}
\]
The already adopted critical continuity gives M(0)=0. At positive field the pressure is differentiable. GKS and GHS give increasing, concave M on the nonnegative axis.

For an integer L>=1, put
\[
f_L(t)=L^{-3}\{\log Z_{[1,L]^3}^{\rm f}(t)
                         -\log Z_{[1,L]^3}^{\rm f}(0)\},
\qquad \ell_j=2^jL.
\]
At each scale j, cut the free cube of side ell_j successively in the three coordinate directions. There are 1, 2, and 4 copies of rectangles with side lengths
\[
(\ell_j,\ell_j,\ell_j),\quad
(\ell_j/2,\ell_j,\ell_j),\quad
(\ell_j/2,\ell_j/2,\ell_j).
\]
Every individual cut restores only its middle bridge plane, with bridge coupling s beta_c, 0<=s<=1. Write D_(j,a,s) for this actual finite graph, F_(j,a) for its set of bridges, and n_a=(1,2,4). The total crossing area, with multiplicities, is 3 ell_j^2. All remaining bonds have their original critical coupling and the exterior boundary is free.

For a bridge e={x,y}, define
\[
E_e(s,t)=\langle\sigma_x\sigma_y\rangle_{D,s,t}
              -\langle\sigma_x\sigma_y\rangle_{D,s,0}.
\]
The complete one-scale increment is
\[
\begin{split}
\gamma_j(t)&=f_{\ell_j}(t)-f_{\ell_{j-1}}(t)\\
&=\frac{\beta_c}{\ell_j^3}
  \sum_{a=1}^3n_a\int_0^1\sum_{e\in F_{j,a}}E_e(s,t)\,ds.
\end{split}
\tag{TF2}
\]
This is the already proved exact cutting identity. Ordinary GKS gives the additional field sign
\[
\begin{split}
\gamma_j'(t)
&=\frac{\beta_c}{\ell_j^3}
  \sum_an_a\int_0^1\sum_{e=\{x,y\}}\sum_{z\in D_{j,a,s}}
       \operatorname{Cov}_{D,s,t}(\sigma_x\sigma_y,\sigma_z)\,ds
\ge0.
\end{split}
\tag{TF3}
\]
All terms here are finite and analytic at fixed j. The assertion concerns the total increment gamma_j. We do not assert that the explicit and collective pieces alpha_j and kappa_j separately have nonnegative field derivatives.

Let
\[
D_L(t)=P(t)-f_L(t).
\]
The previous positive telescoping identity gives
\[
D_L(t)=\sum_{j\ge1}\gamma_j(t),\qquad D_L(0)=0.
\tag{TF4}
\]
The positive Stieltjes measures d gamma_j therefore sum to dD_L. This can be justified first on intervals [u,v] by (TF4) at the two endpoints, using monotone convergence for the nonnegative differences, and then by uniqueness of measures. Equivalently, finite-box magnetizations converge at positive field and (TF3) telescopes to M(t)-f_L'(t). No derivative of an uncontrolled infinite sum is assumed.

## 3. The joint pressure-production probability

Fix h>0. Define a probability on [0,1] times the nonnegative integers by
\[
\begin{aligned}
\mathbb W_{h,L}(du,\{0\})
 &=\frac{h f_L'(hu)}{P(h)}\,du,\\
\mathbb W_{h,L}(du,\{j\})
 &=\frac{h\gamma_j'(hu)}{P(h)}\,du,\qquad j\ge1.
\end{aligned}
\tag{TF5}
\]
All densities are nonnegative. The total mass is one by (TF4). More precisely, the two marginals are
\[
\boxed{
\mathbb W_{h,L}([0,u]\times\mathbb N_0)=\frac{P(uh)}{P(h)},
\qquad
\mathbb W_{h,L}([0,1]\times\{0,\ldots,J\})
       =\frac{f_{2^JL}(h)}{P(h)}.
}
\tag{TF6}
\]
The second is exactly the old dyadic scale probability (RC32)--(RC33). The first, and the joint realization by actual magnetic insertions in (TF3), are the present refinement. For j=0 the measure records magnetic production inside the smallest isolated box; j>=1 records production restored by the corresponding bonds.

### 3.1 Uniform control of the field marginal

Concavity of M, with M(0)=0, gives M(ut)>=uM(t) for 0<=u<=1. Integration and monotonicity yield
\[
\frac{hM(h)}2\le P(h)\le hM(h),
\qquad
u^2P(h)\le P(uh)\le uP(h).
\tag{TF7}
\]
For the lower pressure comparison, write P(uh)=u int_0^h M(uv) dv. The upper comparison is convexity of P and P(0)=0. The density of the field marginal consequently satisfies
\[
\boxed{
u\le\frac{hM(uh)}{P(h)}\le2,\qquad 0<u\le1.
}
\tag{TF8}
\]
In particular,
\[
\boxed{
\sum_{j\ge1}\int_0^{\lambda h}\gamma_j'(t)\,dt
=D_L(\lambda h)\le P(\lambda h)\le\lambda P(h).
}
\tag{TF9}
\]
This estimate is uniform in L and h. It pays every early-field insertion, near or far, on every cut graph simultaneously. It does not use a current-survival estimate or a comparison of those graphs with a homogeneous positive-field covariance.

The family of field marginals is automatically compact, and every limit has a density bounded above by 2. Nothing here identifies a unique limiting pressure power: several subsequential functions u -> P(uh)/P(h) may still occur.

### 3.2 What collapse would now force

Put R_P(h)=P(h)^(-1/3) and L(h)=ceil(r R_P(h)), with a fixed r>0. Suppose along a sequence h->0 that
\[
\operatorname{Var}_{\mu}\left(
h\sum_x f(x/R_P(h))\sigma_x\right)\longrightarrow0
\tag{TF10}
\]
for every fixed nonnegative compact smooth f. The already proved actual-state comparison (RC28) implies, for every fixed J,
\[
\frac{f_{2^JL(h)}(h)}{P(h)}\longrightarrow0.
\tag{TF11}
\]
Using the two marginals in (TF6), for every fixed lambda in (0,1) and J,
\[
\boxed{
\liminf_{h\to0}
\mathbb W_{h,L(h)}([\lambda,1]\times\{J+1,J+2,\ldots\})
\ge1-\lambda.
}
\tag{TF12}
\]
Thus the pressure production forced by collapse cannot hide at vanishing fractions of the terminal field. Its scale coordinate must escape while a fixed fraction remains at fields comparable to h. This is a consequence conditional on collapse, not a contradiction to it.

## 4. Paying near insertions at a fixed terminal radius

Fix a lattice radius rho>=1, independent of the intermediate field t. For e={x,y}, set
\[
N_e(\rho)=\{z:\min(|z-x|,|z-y|)\le\rho\}.
\]
Split each covariance sum in (TF3) into z in N_e(rho) and its complement, and integrate only over lambda h<=t<=h. Denote the resulting total contributions by N_L^(lambda,rho)(h) and T_L^(lambda,rho)(h). They are nonnegative, and
\[
\boxed{
D_L(h)-D_L(\lambda h)
=\mathcal N_L^{\lambda,\rho}(h)
 +\mathcal T_L^{\lambda,\rho}(h).
}
\tag{TF13}
\]
The classification uses actual magnetic insertion sites. It is not the earlier inverse-matrix explicit/collective split.

The GHS estimate used in session 2's interface-current note is
\[
0\le\operatorname{Cov}_{D,s,t}(\sigma_x\sigma_y,\sigma_z)
\le m_y(t)C_t(x,z)+m_x(t)C_t(y,z).
\tag{TF14}
\]
Here m and C are the actual means and connected covariance on the same finite weakened graph. GKS and GHS compare these quantities with the original state as
\[
m_x(t)\le M(t),\qquad
0\le C_t(x,z)\le G_{D,s,0}(x,z)\le G(x-z).
\]
Summing (TF1) over a three-dimensional ball gives C rho^2. Thus the near sum per edge is at most C rho^2 M(t). Integrate in t, sum the crossing areas, and use sum_(j>=1) 2^(-j)=1:
\[
\boxed{
0\le\mathcal N_L^{\lambda,\rho}(h)
\le C\frac{\rho^2}{L}\,[P(h)-P(\lambda h)].
}
\tag{TF15}
\]
The constant includes beta_c and is independent of the box, s, t, L, h, and rho. This is an application of the prior near-insertion estimate with a fixed terminal radius; it is not a new correlation inequality.

There are two useful choices. Taking rho to be a sufficiently small fixed multiple of sqrt(L) pays any desired fixed fraction of the terminal-window pressure. Alternatively, for a fixed lambda, set
\[
\rho_{\lambda,h}=\left\lceil P(\lambda h)^{-1/6}\right\rceil.
\tag{TF16}
\]
For small h, (TF7) gives
\[
\rho_{\lambda,h}^2\le C\lambda^{-2/3}P(h)^{-1/3},
\qquad
\frac{\mathcal N_L^{\lambda,\rho_{\lambda,h}}(h)}{P(h)}
\le\frac{C\lambda^{-2/3}}{L P(h)^{1/3}}.
\tag{TF17}
\]
Moreover, throughout the terminal window,
\[
R_P(t)\le\lambda^{-2/3}R_P(h),
\qquad
\left\lceil P(t)^{-1/6}\right\rceil\le\rho_{\lambda,h}.
\tag{TF18}
\]
Thus L>=lambda^(-2/3) R_P(h) also guarantees L>=R_P(t) on the entire window. The earlier requirement involving fields with arbitrarily larger pressure lengths has disappeared from this sufficient criterion.

## 5. A susceptibility-weighted current identity with a finite clock

### 5.1 Keep the original current prior

On one of the finite cut graphs, at t>0, let
\[
\chi_x(t)=\sum_{z\in D}C_t(x,z)=\partial_t m_x(t)>0,
\qquad
\pi_{x,t}(z)=\frac{C_t(x,z)}{\chi_x(t)}.
\tag{TF19}
\]
This is the actual connected-susceptibility probability on insertion sites. Strict positivity of chi_x follows already from C_t(x,x)>0 at finite couplings and field.

We use the exact finite-graph current identity IC5--IC6 from session 2's [interface-current.md](https://github.com/TheorySwampland/ising-model-cache/blob/f307c1393ebfc9eb2462b236aa8788f599befbc0/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/interface-current.md), blob 747ec2d6725a20d52edf0047a87ac8f7e7595919, read in full in the preceding batch. For distinct x,y,z,
\[
\operatorname{Cov}_t(\sigma_x\sigma_y,\sigma_z)
=m_y(t)C_t(x,z)a_t(x,z;y)
 +m_x(t)C_t(y,z)a_t(y,z;x).
\tag{TF20}
\]
Here a_t(x,z;y) is the expectation of
\[
\frac{m_y^{D\setminus T}(t)}{m_y^D(t)}\in[0,1]
\tag{TF21}
\]
under the actual two-current xz,empty cluster law conditioned on the x-cluster T being ghost-free. The numerator is the fresh deleted-graph magnetization at the same field and couplings. It is zero when y is deleted. When C_t(x,z)=0 the term is set to zero. Neither the current prior nor the deleted graph is replaced by its homogeneous counterpart.

Only far sites are used below, so the labels x,y,z are distinct. The positive-field identity, including its cavity weighting, is an inherited input; it is not derived from a zero-field connection probability alone.

Define the actual weighted far survival by
\[
\begin{aligned}
d_{e,x}(\rho,t)
 &=\sum_{z\notin N_e(\rho)}\pi_{x,t}(z)a_t(x,z;y),\\
d_{e,y}(\rho,t)
 &=\sum_{z\notin N_e(\rho)}\pi_{y,t}(z)a_t(y,z;x),\\
\overline d_e(\rho,t)&=\tfrac12(d_{e,x}+d_{e,y})\in[0,1].
\end{aligned}
\tag{TF22}
\]
Both the probability of having a far insertion and its actual deletion survival are retained. This differs from the spatial suprema delta used in (RC41)--(RC42).

### 5.2 Reflection identifies the clock

Reflection exchanges the two bridge endpoints, while keeping the graph and uniform field fixed. Consequently
\[
m_x(t)=m_y(t)=:m_e(t),\qquad
\chi_x(t)=\chi_y(t)=m_e'(t).
\]
Sum (TF20) over the far sites. The result is the exact identity
\[
\boxed{
\sum_{z\notin N_e(\rho)}
\operatorname{Cov}_t(\sigma_x\sigma_y,\sigma_z)
=2m_e(t)m_e'(t)\,\overline d_e(\rho,t).
}
\tag{TF23}
\]
Thus the finite measure driving far response on this edge is
\[
\overline d_e(\rho,t)\,d[m_e(t)^2].
\tag{TF24}
\]
At zero field the finite free graph has m_e(0)=0. Therefore d[m_e(t)^2]/m_e(h)^2 is a probability on (0,h]. There is no atom at zero, and its total mass is finite without a field-integrability assumption. For h>0, GKS gives m_e(h)>=tanh h>0, so this normalization is legitimate.

The clock in (TF24) must not be confused with the field marginal of the pressure-production law (TF5). A bare magnetization-square clock can put much more weight near zero than the pressure clock. The factor overline d_e, the cut geometry, and the scale weights are what recover the actual pressure production. Estimate (TF9) applies to that actual production, not to an unthinned magnetization-square clock.

### 5.3 The full probability on cuts, fields, and current insertions

For an even cube side ell, define the endpoint boundary-square average
\[
\overline b_\ell(h)
=\frac1{3\ell^2}\sum_an_a\int_0^1
     \sum_{e\in F_a}m_e(s,h)^2\,ds,
\qquad
\mathcal B_L^{\partial}(h)
=\sum_{j\ge1}2^{-j}\overline b_{2^jL}(h).
\tag{TF25}
\]
The symbol B^partial denotes boundary magnetization squares, not a Binder cumulant. It obeys
\[
0<\tanh^2h\le\mathcal B_L^{\partial}(h)\le M(h)^2.
\tag{TF26}
\]
Construct a probability Q_(h,L) as follows.

1. Choose a scale j>=1, a rectangle and copy, its coupling s, and one bridge e, with density proportional to
\[
\frac{2^{-j}}{3\ell_j^2}m_e(s,h)^2\,ds.
\]
The normalization is B_L^partial(h); summing copies gives the factors n_a in (TF25).
2. On that graph and edge choose t in (0,h] with law d[m_e(s,t)^2]/m_e(s,h)^2.
3. Choose either orientation (x,y) or (y,x) with probability one half. From its first endpoint choose z with law pi_(x,t).
4. When z is far and C_t(x,z)>0, sample the original ghost-free current cluster from (TF20). Draw an independent uniform number U in [0,1], and retain the sample when U<=m_y^(D\\T)(t)/m_y^D(t). For nonfar sites no current sample is needed; the event below is declared false there.

All choices involve finite graphs. The countable scale mixture is a probability by (TF25)--(TF26). The last auxiliary draw merely realizes the actual ratio in (TF21) as a thinning probability; it adds no geometric estimate.

Let A_(lambda,rho) be the event that t>=lambda h, z is outside N_e(rho), and the last sample is retained. Define
\[
p_{h,L}^{\lambda,\rho}
=\mathbb Q_{h,L}(A_{\lambda,\rho})\in[0,1].
\]
Tonelli's theorem and (TF23) now give
\[
\boxed{
\mathcal T_L^{\lambda,\rho}(h)
=\frac{3\beta_c}{L}
   \mathcal B_L^{\partial}(h)\,p_{h,L}^{\lambda,\rho}.
}
\tag{TF27}
\]
This is an equality, with the full endpoint boundary attenuation and actual susceptibility-weighted current survival. In particular its right side is bounded by 3 beta_c M(h)^2/L.

For comparison, GHS gives t m_e'(t)<=m_e(t), and the average in (TF22) is at most the corresponding orientation-averaged spatial supremum. Applying those two bounds to (TF24) recovers the upper-bound mechanism in (RC41). Neither bound is needed in (TF27). For rho=rho_(lambda,h), the late-window far event is also contained in the adaptive-radius far event of (RC41), by (TF18).

## 6. A sufficient criterion only on the terminal field window

Rearrange (TF13) and drop the nonnegative f_L(lambda h). Equations (TF15) and (TF27) prove, for every finite L and every h>0,
\[
\boxed{
f_L(h)\ge
\left(1-C\frac{\rho^2}{L}\right)
   [P(h)-P(\lambda h)]
-\frac{3\beta_c}{L}
   \mathcal B_L^{\partial}(h)p_{h,L}^{\lambda,\rho}.
}
\tag{TF28}
\]
The bound remains valid when the coefficient in parentheses is negative; it is useful when rho^2/L is small. Dividing by P(h) and using (TF7) gives the simpler version
\[
\frac{f_L(h)}{P(h)}
\ge1-\lambda-C\frac{\rho^2}{L}
-\frac{3\beta_c\mathcal B_L^{\partial}(h)
                         p_{h,L}^{\lambda,\rho}}{L P(h)}.
\tag{TF29}
\]

Here is one concrete sufficient hypothesis, which is still unproved. For one fixed lambda in (0,1), assume
\[
\boxed{\quad
\mathcal B_L^{\partial}(h)
       p_{h,L}^{\lambda,\rho_{\lambda,h}}
\le C_*P(h)^{2/3},
\qquad L\ge\lambda^{-2/3}P(h)^{-1/3}.
\quad}
\tag{TF30?}
\]
It is enough to establish this along a chosen small-field sequence, and only at the L values used below. No estimate at t<lambda h is part of this hypothesis.

Take L=ceil(r P(h)^(-1/3)), with r a sufficiently large fixed number. By (TF17), (TF29), and (TF30?),
\[
\liminf_{h\to0}\frac{f_L(h)}{P(h)}
\ge1-\lambda-\frac{C\lambda^{-2/3}+3\beta_cC_*}{r}>0.
\tag{TF31}
\]
For example lambda=1/4 and a sufficiently large r give a lower bound of 1/2. This pays the same positive fixed-bump variance consequence as (RC27)--(RC29). On the already existing endpoint record fields A(h)=A_*(h), the prior subquadratic source-pressure bound and the Lee--Yang lower inequality then give a non-Gaussian field subsequence exactly as in (RC30)--(RC31).

The sufficient input (TF30?) is weaker in its scope than a pointwise survival bound for every insertion site, every intermediate field, and every separate scale. Its left side is a single explicit average under the original cut, susceptibility, and current laws. The field, coupling, and spatial correlations in that average are retained. It is not replaced by the product of their separate averages.

There is also a criterion without choosing the special radius (TF16). At L=ceil(r R_P(h)), choose rho=floor(a_0 sqrt(L)), with a sufficiently small fixed a_0>0. Then the near term in (TF29) costs at most C a_0^2+o(1). Any bound
\[
\limsup_{h\to0}
\frac{3\beta_c\mathcal B_L^{\partial}(h)
                     p_{h,L}^{\lambda,\rho}}{L P(h)}
<1-\lambda-Ca_0^2
\tag{TF32?}
\]
would already imply noncollapse. This only asks for a strict fractional budget, and need not imply the stronger surface-order upper bound (TF30?). It too remains unproved.

## 7. Paid truncations to finitely many cut graphs

The exact current expression admits useful truncations before its missing estimate is attacked.

### 7.1 Large dyadic scales

Let S_(h,L)^(lambda,rho;J) be the unnormalized expression B_L^partial p in (TF27), restricted to j<=J. Its omitted tail satisfies
\[
0\le
\mathcal B_L^{\partial}p_{h,L}^{\lambda,\rho}
       -S_{h,L}^{\lambda,\rho;J}
\le2^{-J}M(h)^2.
\tag{TF33}
\]
This follows immediately from the positive clock representation and sum_(j>J)2^(-j)=2^(-J). It is the current-weighted version of the previously proved coarse pressure tail, not a new improvement of its decay.

For epsilon>0 choose
\[
J(h,L,\epsilon)=\max\left\{0,
\left\lceil\log_2\frac{3\beta_cM(h)^2}
                              {\epsilon L P(h)}\right\rceil\right\}.
\tag{TF34}
\]
Then the omitted contribution to the pressure is at most epsilon P(h). The largest retained cube has side bounded by
\[
2^JL\le2\max\left\{L,
                  \frac{3\beta_cM(h)^2}{\epsilon P(h)}\right\}.
\tag{TF35}
\]
If J=0, no current graphs are retained and the whole far contribution is already paid by the tail estimate. No positive-field infinite current measure is needed for this finite truncation.

### 7.2 The nearly restored bridge endpoint

One can also remove s in [1-delta,1], for 0<=delta<=1. On each edge the complete field-integrated response is at most m_e(s,h)^2<=M(h)^2, by (TF14) integrated using reflection, or by the earlier (RC17). Hence the omitted terminal-window far response is at most
\[
\frac{3\beta_c\delta M(h)^2}{L}.
\tag{TF36}
\]
Take
\[
\delta(h,L,\epsilon)
=\min\left\{1,\frac{\epsilon L P(h)}{3\beta_cM(h)^2}\right\}.
\tag{TF37}
\]
This costs at most epsilon P(h). The retained graphs have s<=1-delta, so every retained interface is weakened by an explicit amount. That amount can tend to zero; no fixed subcritical surface gap is being claimed. If delta=1, the entire coupling interval is paid and no remaining estimate is necessary at that h,L.

Let S_(h,L)^(lambda,rho;J,delta) denote the expression restricted to both j<=J and s<=1-delta. Combining the two positive tails with (TF29) gives the finite certificate
\[
\boxed{
\frac{f_L(h)}{P(h)}
\ge1-\lambda-C\frac{\rho^2}{L}-2\epsilon
 -\frac{3\beta_c}{L P(h)}
       S_{h,L}^{\lambda,\rho;J,\delta}.
}
\tag{TF38}
\]
The current integral in this certificate is confined to fields [lambda h,h], finitely many explicitly sized free rectangles, and couplings bounded away from 1 by the displayed, possibly shrinking gap. A bound making its right side positive would be a genuine finite-graph route to pressure noncollapse. We have not proved that bound.

The number of scales and maximum box size in (TF34)--(TF35) may still grow. In particular their physical extent can reach the old longer length M(h)^2/P(h). Neither truncation supplies tightness at the pressure length.

## 8. The precise witness forced by pressure collapse

Under (TF10), f_L(h)/P(h)->0 at every fixed physical r. Positivity gives f_L(lambda h)<=f_L(h), so (TF13), (TF15), and (TF27) imply
\[
\liminf_{h\to0}
\frac{3\beta_c\mathcal B_L^{\partial}(h)
                         p_{h,L}^{\lambda,\rho}}{L P(h)}
\ge1-\lambda-
    \limsup_{h\to0}C\frac{\rho^2}{L}.
\tag{TF39}
\]
For rho=rho_(lambda,h), choose r large. The right side is then a fixed positive number. After the paid truncations, the same statement loses at most 2 epsilon. Thus collapse would force substantial far current production at comparable fields on the retained finite weakened graphs.

In terms of the probability Q_(h,L), (TF39) requires a surviving-event probability of at least order
\[
\frac{L P(h)}{\mathcal B_L^{\partial}(h)}
\ge\frac{L P(h)}{M(h)^2}.
\tag{TF40}
\]
This scale can tend to zero. Positivity of the event at each finite mesh, or a small absolute error for a single scalar observation channel, does not contradict such a requirement. What is needed is an upper bound on this same weighted event, or on its product with the actual boundary-square budget, at the scale in (TF30?) or (TF32?).

The insertion distance in (TF16) is of order the square root of the pressure length in lattice units. It is mesoscopic; it is not a fixed nonzero distance in the pressure-rescaled coordinates. The boxes carrying it may have escaped to much larger scales. These two distinct spatial facts should not be conflated with a macroscopic four-point separation theorem.

## 9. Adding the concurrently paid weak-coupling removal

Session 2's [interface-survival.md](https://github.com/TheorySwampland/ising-model-cache/blob/6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/interface-survival.md), blob 99ec672de3493f47d0716d21b351471a46c41d42, proves (IS14): the whole weak-coupling band, of width a fixed small multiple of the inverse component size, has cost at most C kappa P(h). Its half-rectangle length is one half of the parent length ell_j used here; rotations identify the three gluing stages. Changing fixed constants therefore gives, on our path,
\[
\boxed{
\text{pressure production with }s\le\kappa/\ell_j
\le C\kappa\min\{hM(h),M(h)^2/L^2\}
\le C'\kappa P(h).
}
\tag{TF41}
\]
The statement includes every field and every insertion site, so it also pays the restriction of our terminal-window far integral.

For these complete finite rectangles there is a short direct check of the needed scalar bound. Ordinary GHS and the original-state comparison give, uniformly in s,
\[
m_e(s,h)\le h\sum_zG_{D,s,0}(x,z)
\le C h\ell_j^2,
\qquad m_e(s,h)\le M(h).
\]
The area-to-volume factor, times the coupling width kappa/ell_j, bounds one level by
\[
C\kappa\min\{M(h)^2/\ell_j^2,h^2\ell_j^2\}.
\]
Split its geometric sum at ell=sqrt(M(h)/h) to obtain (TF41). This check uses the finite component diameter. The concurrent source's more informative half-graph boundary inequality (IS10), proved using Ding--Song--Sun, is not needed for this scalar check and is not being claimed here.

Let S_(h,L)^(lambda,rho;J,delta,kappa) further restrict the current expression in (TF38) to s>=kappa/ell_j. Empty coupling intervals contribute zero. The combined certificate is
\[
\boxed{
\frac{f_L(h)}{P(h)}
\ge1-\lambda-C\frac{\rho^2}{L}-2\epsilon-C'\kappa
 -\frac{3\beta_c}{L P(h)}
     S_{h,L}^{\lambda,\rho;J,\delta,\kappa}.
}
\tag{TF42}
\]
It retains finitely many graphs, comparable fields t/h in [lambda,1], a lower coupling cutoff kappa/ell_j, and the explicit upper cutoff 1-delta. The current weights are still precisely those of (TF20)--(TF24). All removed parts have been paid; the last displayed current expression still has no sufficient upper estimate.

The concurrent scale-dependent field threshold P(t)=ell^(-3) has a different advantage: it pays all fields whose pressure lengths exceed the active child size with a total error C L^(-3), retaining more of the small-field range than a fixed-ratio truncation. It does not by itself restrict all retained t/h away from zero. Equations (TF9), (TF18), and (TF42) offer the fixed-ratio alternative when a comparable-field estimate is easier to attack. Neither version resolves the surviving current geometry.

One obstruction in that source is particularly relevant: at s=0, a ghost-free x-to-z cluster in one child cannot enter the other child, so a_t(x,z;y)=1 for the reflected y whenever the connected covariance is nonzero. Arbitrarily distant z are possible. Thus uniform pointwise survival decay on the entire coupling interval would be false. The actual boundary weights and the paid weak band must be kept.

## 10. Source record and next estimate

The completed deductions use the following paid inputs.

* [magnetic-interface-01.md](magnetic-interface-01.md), (RC15)--(RC24), supplies the actual reflected-box path, exact positive scale sum, and original large-scale tail. Its (RC28)--(RC31) supplies the conditional implication from a positive free-box pressure fraction to a nonzero fixed-bump variance and, on the existing pressure records, a non-Gaussian tangent. Those implications are not reclassified as new here.
* Session 2, [interface-current.md](https://github.com/TheorySwampland/ising-model-cache/blob/f307c1393ebfc9eb2462b236aa8788f599befbc0/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/interface-current.md), blob 747ec2d6725a20d52edf0047a87ac8f7e7595919, read in full in the preceding batch: IC5--IC7 supplies the actual ghost-free current/cavity identity and IC15 supplies its near-insertion mechanism. This note retains the complete cavity factor and changes its averaging and field clock.
* Ordinary GKS/GHS, the original-state infrared bound, critical continuity, and positive-field pressure differentiability are the existing model inputs used throughout those notes. In particular the pressure comparisons (TF7) are proved here directly from the already available monotonicity and concavity of M.
* Session 2's [checkerboard-noise.md](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/checkerboard-noise.md), blob 00eab15265aeb2b34fc650e7377b71e7638e280f, and [retained-entropy-flow.md](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/retained-entropy-flow.md), blob a45a68fb6ea2df94cdc35b9ad7b6d9d65143d606, were read in full this batch for route selection. Their local source channels are complementary context, not premises of the current estimate or a payment of (TF30?).
* Concurrent session 2, [interface-allocation.md](https://github.com/TheorySwampland/ising-model-cache/blob/6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/interface-allocation.md), blob d921ea22a9fabf6c24a10d4c42e2d9a6638458b9, and the interface-survival note cited in Section 9, both read in full before publication: the common hierarchical gluing mechanism is explicitly credited in both units; IS14 supplies the weak-coupling payment adopted in (TF41). The overlap in covariance weighting, early-field removal, and strong/large-scale strips is stated at the beginning. The finite pressure-amplitude diagnostic in that source is not assumed away here.
* Concurrent session 2, [uniform-fiber-source.md](https://github.com/TheorySwampland/ising-model-cache/blob/6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/uniform-fiber-source.md), blob 62a734213f75a7a5557aa0cb9da791eac0f5d11d, was also read in full. Its public arbitrary-field entrywise covariance input upgrades ordinary separator fibers, but is not used to assign GHS or a signed matrix comparison to hard moment-conditioned fibers. It is not a premise of (TF5)--(TF40).

The immediate remaining task is now a terminal-field current average on specified finite weakened graphs. It can exploit attenuation of the boundary magnetizations, suppression of susceptibility-weighted deletion survival, or a relation between them. Taking independent maxima discards precisely that relation. A successful bound must retain the original source sites, current law, graph deletion, and field weights.

The companion [interface-boundary-01.md](interface-boundary-01.md), (HB9)--(HB21), supplies a concrete conditional route through the first mechanism. Its even-sector inverse inequality bounds the whole cut pressure by the isolated half's actual boundary magnetization-square budget when the actual half-field surface covariance norm lies below its explicit spectral threshold. Since our retained current expression is a positive restriction of that cut pressure, such estimates need only be paid on the retained finite graphs in (TF42), with the same weights. The half-surface spectral and magnetic bounds are still unproved for those critical graphs; the companion's finite-graph counterexample prevents removing the spectral condition by a universal argument.

The positive production law and its early-field truncation are unconditional. The survival estimates marked with question marks are not. No conclusion about fixed pure-power normalization, whole-sequence uniqueness, rotation invariance, or special conformal covariance has been drawn from these reductions.
