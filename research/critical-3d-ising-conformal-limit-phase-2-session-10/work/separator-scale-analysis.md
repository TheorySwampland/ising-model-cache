# Critical separator angles degenerate at growing scale

Date: **2026-10-30 (UTC)**. Read baseline:
`6a41cfee1244e2ca767db896370cc0484056e14f`.

This note continues the actual conditional separator problem in
[block-capture-hierarchy.md](block-capture-hierarchy.md), especially
BC17--BC18 and the finite free-prism certificate BC40. It uses two
freshly consulted primary inputs and new analytic deductions. The
finite companion calculation is
[separator-scale-certificate.py](separator-scale-certificate.py), with
its exact report in
[separator-scale-certificate.json](separator-scale-certificate.json).
No previous checker or growing critical partition sum was rerun.

## 1. Outcome and precise scope

For the original nearest-neighbour Ising model on the cubic lattice at
its exact critical coupling, let a growing cube be split into its two
central half-cubes. Keep every original bond, including all bonds
across the split, and condition on an arbitrary actual exterior spin
record. If `c_R(tau)` is the maximal correlation between the complete
two halves under this conditional law, then

\[
\boxed{\qquad \lim_{R\to\infty}\inf_\tau c_R(\tau)=1.\qquad}
\tag{SA1}
\]

The infimum is over **all** exterior spin boundary records, not only
typical records or a selected adverse boundary condition. The same
limit holds for free parent cubes. Thus a fixed conditional separator
angle `c<1`, including the proposed `1/2` gate, cannot persist along
this family of critical central splits. BC40 remains a valid finite
free-prism statement; its extrapolation to every growing parent is
the step ruled out here.

The mechanism is quantitative before passage to finite parents. For
two aligned `L by L` planar spin sums at normal separation `h` in the
original infinite critical law, their individual variances are at
least order `L^(5/2)`, while the variance of their difference is at
most order `h L^2`. Their correlation is therefore

\[
 \operatorname{Corr}(S_{L,0},S_{L,h})
 \ge 1-\frac{C_{\rm IR}h}{B_{\lfloor L/2\rfloor}}
 \ge 1-\frac{C h}{\sqrt L}
 \quad\text{for sufficiently large }L.
\tag{SA2}
\]

Here `B_n` is an explicitly defined weighted axis susceptibility;
its square-root lower growth is derived below without assuming a
critical exponent. Critical uniqueness transfers fixed planar
probes into sufficiently large parents uniformly over their entire
exterior record space. This transfer gives SA1 but **no rate in the
parent radius `R`**, because no quantitative critical boundary
magnetization decay is imported.

An exact projection identity then shows that a bounded number of
full-child alternating updates cannot produce a fixed contraction
for all observables at growing scale. A viable replacement must
track the source's spectral mass on slow separator modes, change
the update geometry, or allow a growing sweep count. Section 7
gives a precise source-dependent alternative and an exact physical
four-spin example with three distinct separator channels.

## 2. Primary inputs and normalization

Write `mu_c` for the original infinite critical law at zero field,
and put

\[
 G(x)=\mathbb E_{\mu_c}(\sigma_0\sigma_x),\qquad
 g(n)=G(ne_1),\qquad
 A_n=\sum_{k=1}^n k g(k),\qquad B_n=1+A_n.
\tag{SA3}
\]

The following are the only non-elementary inputs used here.

1. **Duminil-Copin--Panis lower bound and MMS inequalities.**
   [*New lower bounds for the (near) critical Ising and phi-four
   models' two-point functions*, arXiv:2404.05700v1](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf),
   Theorem 1.3, equation (1.12), gives constants `c_1>0,N_1` such
   that, in dimension three,

   \[
    g_\beta(n)\ge
    \frac{c_1}{\chi_{4n}(\beta)+n\sum_{k=1}^{2n}k g_\beta(k)},
    \qquad N_1\le n\le L(\beta),\quad\beta\le\beta_c.
   \tag{SA4}
   \]

   Here `chi_r` sums the infinite-volume two-point function on the
   radius-`r` cube. At criticality the sharp length in Definition
   1.1 is infinite. Footnote 1 states the two MMS consequences used
   below: `g(n)` decreases, and
   `g(||x||_1) <= G(x) <= g(||x||_infinity)`.

2. **Infrared Gaussian domination.**
   Aizenman--Duminil-Copin--Sidoravicius,
   [*Random Currents and Continuity of Ising Model's Spontaneous
   Magnetization*](https://www.unige.ch/~duminil/publi/Ising3d.pdf),
   Proposition 1.3, equation (1.16), bounds each nonzero Fourier
   mode on a periodic torus. With constants absorbing the fixed
   Hamiltonian convention, its consequence for a finitely supported
   real `f` satisfying `sum_x f_x=0` is

   \[
    \operatorname{Var}_{\mu_c}\!\left(\sum_x f_x\sigma_x\right)
    \le C_{\rm IR}\int_{[-\pi,\pi]^3}
       \frac{|\widehat f(k)|^2}{D(k)}\frac{dk}{(2\pi)^3},
    \qquad D(k)=\sum_{j=1}^3(1-\cos k_j).
   \tag{SA5}
   \]

3. **Critical uniqueness.**
   Corollary 1.5 and Appendix B, Proposition B.1 of the same
   Aizenman--Duminil-Copin--Sidoravicius paper give zero critical
   spontaneous magnetization and uniqueness of the Gibbs state.
   Consequently the finite plus-boundary magnetization

   \[
    m_+(d)=\mathbb E_{[-d,d]^3,\beta_c}^{+}\sigma_0
       \ \downarrow\ 0.
   \tag{SA6}
   \]

In SA5 the zero Fourier mode vanishes identically for the test
functions in question. For fixed support, critical uniqueness makes
the periodic finite-volume laws converge to `mu_c`; the nonzero-mode
Gaussian bound therefore passes to this law. The integrable
multiplier in the application below also permits the Fourier sums
to converge to the displayed integral. No numerical value of
`C_IR`, `c_1`, or `N_1` is claimed.

The free infinite-volume law used in SA4 and the original law used
here agree by critical uniqueness. This does not identify an
isolated **finite** free child with its marginal under an actual
parent law.

## 3. A weighted axis susceptibility grows at least as a square root

For `r>=1`, the radius-`r` cubic shell has `24r^2+2<=26r^2`
vertices. The MMS upper comparison therefore gives

\[
 \chi_{4n}
 \le1+26\sum_{r=1}^{4n}r^2g(r)
 \le1+104n A_{4n}.
\tag{SA7}
\]

For any decreasing nonnegative sequence, its weighted average with
weights `k` decreases as the truncation point grows. Hence

\[
 A_{4n}\le
 \frac{\sum_{k=1}^{4n}k}{\sum_{k=1}^{n}k}\,A_n
 =\frac{4(4n+1)}{n+1}\,A_n
 \le16 A_n,
 \qquad B_{4n}\le16B_n.
\tag{SA8}
\]

Combining SA7--SA8 bounds the denominator of SA4 entirely in terms
of `B_n`:

\[
 \chi_{4n}+n A_{2n}
 \le1+105n A_{4n}
 \le105n B_{4n}
 \le1680nB_n.
\tag{SA9}
\]

Set `kappa=c_1/1680>0`. At criticality SA4 applies at every
`n>=N_1`, and SA9 implies

\[
 n g(n)B_n\ge\kappa.
\tag{SA10}
\]

Since `B_n-B_(n-1)=n g(n)`, this is a discrete growth inequality:

\[
 \begin{split}
 B_n^2-B_{n-1}^2
 &=n g(n)(B_n+B_{n-1})\ge\kappa,\\
 B_n^2
 &\ge B_{N_1-1}^2+\kappa(n-N_1+1)
 \ge1+\kappa(n-N_1+1),\qquad n\ge N_1.
 \end{split}
\tag{SA11}
\]

We may replace `N_1` by an integer at least one. In particular,
`B_n >= c sqrt(n)` eventually, with a positive but unspecified
constant. This is a lower bound on a weighted sum. It is **not** a
pointwise claim `G(x)>=c |x|^(-3/2)` and assumes neither existence
nor value of an anomalous exponent.

## 4. Planar variance versus normal contrast

Let `Q_L` be an `L by L` square of lattice points in the two tangent
coordinates, and for an integer `h>=1` define

\[
 S_{L,0}=\sum_{z\in Q_L}\sigma_{(0,z)},\qquad
 S_{L,h}=\sum_{z\in Q_L}\sigma_{(h,z)},\qquad
 V_L=\operatorname{Var}_{\mu_c}(S_{L,0}),\qquad
 C_{L,h}=\operatorname{Cov}_{\mu_c}(S_{L,0},S_{L,h}).
\tag{SA12}
\]

Translation invariance gives the same variance `V_L` for both sums.
For displacement `r=(r_1,r_2)` with `||r||_1=k<=floor(L/2)`,
the number of ordered pairs of square sites at that displacement is
`(L-|r_1|)(L-|r_2|)>=L^2/4`. There are `4k` such displacements.
The MMS lower comparison and the diagonal pairs imply

\[
 V_L\ge L^2+
 \frac{L^2}{4}\sum_{k=1}^{\lfloor L/2\rfloor}4k g(k)
 =L^2 B_{\lfloor L/2\rfloor}.
\tag{SA13}
\]

By SA11, `V_L>=c L^(5/2)` eventually. Nonnegative correlations
allow the omitted displacements to be discarded.

For arbitrary finitely supported tangent weights `a_z`, the normal
contrast has coefficient function `f=(delta_0-delta_h) tensor a`.
Apply SA5, use `D(q,k_perp)>=1-cos q`, and integrate in the normal
momentum first. The elementary Fejer identity gives

\[
 \begin{split}
 \int_{-\pi}^{\pi}
   \frac{|1-e^{ihq}|^2}{1-\cos q}\frac{dq}{2\pi}
 &=2\int_{-\pi}^{\pi}
       \left|\sum_{j=0}^{h-1}e^{ijq}\right|^2\frac{dq}{2\pi}
 =2h,\\
 \operatorname{Var}_{\mu_c}
   \left(\sum_z a_z(\sigma_{(0,z)}-\sigma_{(h,z)})\right)
 &\le2 C_{\rm IR}h\sum_z a_z^2.
 \end{split}
\tag{SA14}
\]

Taking `a=1_(Q_L)` yields

\[
 2(V_L-C_{L,h})
 =\operatorname{Var}_{\mu_c}(S_{L,0}-S_{L,h})
 \le2 C_{\rm IR}h L^2.
\tag{SA15}
\]

The zero-sum property essential to SA5 holds for this contrast, even
though either individual planar sum has nonzero total coefficient.
Dividing SA15 by SA13 proves SA2.

Let `c_layer(L,h)` be the maximal correlation of the two finite
planar spin records under their actual joint marginal in `mu_c`.
Their linear sums are admissible centered test functions, so

\[
 c_{\rm layer}(L,h)
 \ge\operatorname{Corr}(S_{L,0},S_{L,h})
 \ge1-\frac{C_{\rm IR}h}{B_{\lfloor L/2\rfloor}}.
\tag{SA16}
\]

Thus the angle tends to one for fixed `h`, and also when
`h=h_L=o(sqrt(L))`. Two infinite half-space spin records separated
by any fixed finite distance consequently have maximal correlation
one: increasingly large finite planar sums already approach this
supremum. None of these planar records carries an isolated free
boundary law.

## 5. Transfer uniformly over every actual exterior record

For definiteness take the even-sided cube
`Lambda_R={-R+1,...,R}^3`, split it into
`A_R=Lambda_R intersect {x_1<=0}` and
`B_R=Lambda_R intersect {x_1>=1}`, and keep all original nearest-
neighbour bonds. Let `mu_R^tau` be its finite conditional Gibbs law
given exterior spins `tau`, and let `c_R(tau)` be BC17's maximal
correlation between the two complete records.

Choose centered tangent squares in the planes `x_1=0,h`, and assume
every site in their union has a translated radius-`d` cube contained
in `Lambda_R`. For example, `R>=L+h+d+2` suffices. Write
`m=m_+(d)` and `N=L^2`.

Attractive heat-bath coupling can couple the plus law, minus law,
every fixed boundary law, and the infinite marginal between the
same two extremal configurations. One construction uses the same
uniform random variables for their single-site heat-bath updates;
for the infinite marginal, first sample its boundary record and
then use its finite DLR conditional law. At a probe site, the
probability that the two extremal spins disagree is at most `m`.
Indeed the plus magnetization in `Lambda_R` at that site is no
larger than `m_+(d)`, by comparison with its contained radius-`d`
cube. Consequently, for probe sites `x,y`, uniformly over `tau`,

\[
 \left|\mathbb E_R^\tau\sigma_x\right|\le m,
 \qquad
 \left|\mathbb E_R^\tau(\sigma_x\sigma_y)-G(y-x)\right|
 \le4m.
\tag{SA17}
\]

For the product bound, its value changes by at most two, and it can
change only if the coupled configurations disagree at `x` or `y`.
This proves the displayed constant without requiring the product
itself to be increasing.

Summing SA17 and subtracting the conditional means gives

\[
 \begin{split}
 \operatorname{Cov}_\tau(S_{L,0},S_{L,h})
    &\ge C_{L,h}-5mN^2,\\
 \operatorname{Var}_\tau(S_{L,0}),\
 \operatorname{Var}_\tau(S_{L,h})
    &\le V_L+4mN^2.
 \end{split}
\tag{SA18}
\]

Here the mean product has absolute value at most `m^2N^2<=mN^2`.
The covariance of these increasing sums is also nonnegative under
every boundary field, by FKG. Since a linear correlation is at most
the maximal correlation,

\[
 \begin{split}
 c_R(\tau)
 &\ge
 \frac{[C_{L,h}-5mN^2]_+}{V_L+4mN^2}\\
 &\ge1-\frac{V_L-C_{L,h}+9mN^2}{V_L}\\
 &\ge
 \boxed{\ 1-
   \frac{C_{\rm IR}h+9L^2m_+(d)}{B_{\lfloor L/2\rfloor}}\ }.
 \end{split}
\tag{SA19}
\]

The positive part in the first line handles a possible negative
preliminary lower bound; the second line is still valid in that
case. Both conditional variances are positive by finite energy.

To prove SA1, fix any `epsilon>0` and set `h=1`. First choose a
**fixed** `L` large enough that
`C_IR/B_floor(L/2)<epsilon/2`. Next use SA6 to choose a **fixed**
`d` such that `9L^2 m_+(d)/B_floor(L/2)<epsilon/2`. Every
sufficiently large parent admits these probes at that depth, and
SA19 gives `c_R(tau)>=1-epsilon` for every `tau` simultaneously.
The upper bound is one. This establishes the infimum limit, not
only a supremum limit.

For a finite nearest-neighbour parent only its immediately adjacent
exterior spins affect the conditional law. All assignments of this
finite collar are covered. In particular, the conclusion covers
every version of the actual infinite-volume conditional experiment
defined by the Gibbs specification. The free parent law is also
between the same plus and minus laws, so the identical proof applies
to growing free parents while retaining their internal cross bonds.

The order of choices matters. SA19 alone does not justify setting
`L` proportional to `R` while discarding the boundary term. Without
a rate for `m_+(d)`, it gives neither `1-c_R=O(R^(-1/2))` nor a
critical mixing exponent. It does give a useful scale requirement:
to retain the planar error order `h/sqrt(L)`, it suffices to place
the probes at depth `d(L)` with

\[
                  9L^2m_+(d(L))\le C_{\rm IR}h.
\tag{SA20}
\]

Such depths exist for each fixed `L,h`; their growth has not been
bounded here.

## 6. The angle forces a growing number of exact two-child sweeps

Fix any one finite conditional experiment above. Let `P_A,P_B`
resample the complete children and let `P` resample the full parent,
all in the same physical law and at the same exterior record.
Thus `P_A` retains `B`, and `P_B` retains `A`. On the conditionally
mean-zero subspace set

\[
 E=P_A-P,\qquad F=P_B-P,\qquad K=EFE,
 \qquad c=\|FE\|=c_R(\tau).
\tag{SA21}
\]

The finite conditional law has full support. The two retained sigma
algebras meet only in constants, so `c<1` at each finite size. The
positive operator `K` on `range(E)` has largest eigenvalue `c^2`.
If `v` is a unit top eigenvector, then

\[
 \|(FE)^k v\|^2
 =\|FEK^{k-1}v\|^2=c^{4k-2}.
\tag{SA22}
\]

Together with BC18's upper bound this proves the **exact** norm
identity for every finite conditional experiment,

\[
\boxed{\quad\|(P_BP_A)^k-P\|_{2\to2}=c_R(\tau)^{2k-1},
       \qquad k\ge1.\quad}
\tag{SA23}
\]

For a target operator error `eta` in `(0,1)`, a necessary sweep
count is therefore

\[
 k\ge\frac12+
       \frac{\log(1/\eta)}{2[-\log c_R(\tau)]}.
\tag{SA24}
\]

If SA19 gives `c_R(tau)>=1-epsilon`, with `0<epsilon<1`, then
`-log(1-epsilon)<=epsilon/(1-epsilon)` yields the weaker but more
explicit necessary condition

\[
 k\ge\frac12+
   \frac{1-\epsilon}{2\epsilon}\log(1/\eta).
\tag{SA25}
\]

By SA1, every fixed sweep count has error tending to one uniformly
over all exterior records. When the probes satisfy SA20,
`epsilon<=2 C_IR h/B_floor(L/2)`; for sufficiently large `L` and
fixed target error the required count is at least order
`sqrt(L)/h`. This uses the probe scale `L`, and does not assert a
power-law lower bound in the possibly much larger parent size `R`.

Any deterministic word made solely from these two exact child
projections reduces, after removing consecutive repetitions, to an
alternating word. A bounded-length word consequently cannot repair
the same uniform contraction problem. This is a statement about
this update family and operator norm. It does not exclude useful
overlapping blocks, explicitly represented slow variables, or
contraction for selected physical sources.

## 7. A source-dependent spectral gate remains available

For a specified source `S`, set `f=(P_A-P)S` and let `nu_f` be its
spectral measure for `K` in SA21. Projection algebra gives the exact
identity

\[
 \begin{split}
 \|((P_BP_A)^k-P)S\|^2
 &=\langle f,K^{2k-1}f\rangle\\
 &=\int_0^1\lambda^{2k-1}\,d\nu_f(\lambda).
 \end{split}
\tag{SA26}
\]

For any `gamma` in `(0,1)`,

\[
 \|((P_BP_A)^k-P)S\|^2
 \le \nu_f((1-\gamma,1])
       +(1-\gamma)^{2k-1}\|f\|^2.
\tag{SA27}
\]

This separates a concrete unresolved quantity, the source's weight
on nearly conserved separator modes, from the sweep error on the
remaining spectrum. A small upper bound on that weight can give
source capture even when the operator norm tends to one. Applying
SA26--SA27 record by record and averaging the **original exterior
marginal** is legitimate; no exterior law is replaced.

This source weight has not been controlled for the growing original
critical sources required by the unit. In particular, the planar
sum used above proves existence of a slow direction and does not
prove that a desired source is orthogonal to it. A spectral
projection onto slow modes is an operator in the conditional
Hilbert space; it need not be a sigma algebra or an implementable
physical block update. An algorithm that carries these channels
must separately certify their construction and cost.

### A new exact physical example with three separator channels

Take an original four-spin square with vertices
`A={0,1}`, `B={2,3}` and edges `01,23,02,13`, all at the same
coupling. Its exact high-temperature weight is
`product_(ij)(1+t sigma_i sigma_j)`, where `t=tanh(beta)`.
For a two-spin side record `x=(x_1,x_2)`, its joined marginal is

\[
 \pi(x)=\frac{1+r x_1x_2}{4},\qquad
 r=\frac{t+t^3}{1+t^4}.
\tag{SA28}
\]

This is the **joined** marginal; replacing `r` by the isolated
free-edge value `t` would change the experiment. The reversible
conditional kernel from one side to the other is

\[
 T(x,y)=
 \frac{(1+t y_1y_2)(1+t x_1y_1)(1+t x_2y_2)}
      {4(1+t^3x_1x_2)}.
\tag{SA29}
\]

Its centered orthogonal channels and canonical correlations are

| Channel | Function of the side record | Correlation |
| --- | --- | --- |
| Symmetric odd | `x_1+x_2` | `lambda_+=t/(1-t+t^2)` |
| Antisymmetric odd | `x_1-x_2` | `lambda_-=t/(1+t+t^2)` |
| Centered even | `x_1 x_2-r` | `lambda_0=t^2/(1+t^2+t^4)` |

For `0<t<1` they satisfy `lambda_+>lambda_->lambda_0>0`.
Indeed, writing `D=(1-t+t^2)(1+t+t^2)=1+t^2+t^4`,

\[
 \lambda_+-\lambda_-=\frac{2t^2}{D},\qquad
 \lambda_--\lambda_0=\frac{t(1-t)^2}{D},\qquad
 \frac{d}{dt}\frac{t}{1\pm t+t^2}
    =\frac{1-t^2}{(1\pm t+t^2)^2}>0.
\tag{SA30}
\]

Thus throughout the unit's current enclosure
`2043/10000 <= t <= 1/4`, the full canonical correlation is at most
`4/13`. On the exact orthogonal complement of the symmetric odd
channel it is at most `4/21`. A source equal to channel `j` on the
retained `B` side has exact residual variance fraction

\[
       \frac{\|(P_BP_A)^kS_j\|^2}{\|S_j\|^2}
             =\lambda_j^{4k-2}.
\tag{SA31}
\]

The new checker performs the physical 16-state sum and verifies
these formulas using exact rational arithmetic at both enclosure
endpoints and at `t=9/40`, for each of the three channels and
`k=1,2,3,4`: 36 exact scan identities. The whole-interval bounds
follow from the algebraic order and monotonicity in SA30, not from
sampling the interval. The checker additionally verifies shell and
overlap counts, finite extreme-ray checks for SA8, the coefficient
bound used in SA9, and the Fejer Laurent identity for gaps up to
64. Their all-scale proofs are given in Sections 3--4.

This example makes the source-dependent gate concrete, but supplies
no large-scale conditional fast-sector gap. In particular, it
does not turn removal of one finite odd channel into a proof that
a bounded number of channels suffices at every critical separator.

## 8. Consequences for the unit and the remaining gap

The unqualified growing-scale constant-angle route through BC18
is now closed for central half-cube splits in the exact original
critical model. This is stronger than failing to prove an angle
bound or finding an unfavorable exterior example: all actual
boundary records eventually have nearly perfectly correlated
planar observables. The finite BC40 success cannot supply a
scale-independent angle for that geometry.

The present obstruction concerns conditional Hilbert-space angles.
The free-surface response in
[free-surface-response-gate.md](free-surface-response-gate.md) and
the averaged precision quantities in
[averaged-precision-spectrum.md](averaged-precision-spectrum.md)
refer to different laws and operators. Their finite certificates
remain valid. Any use of them to establish a separator contraction
must now accommodate the slow planar channels and the boundary
transfer term in SA19.

No claim here changes the exterior-predictable variance
`q=Var(E[S|outside])` in BC31. The entire analysis of
SA21--SA27 acts on the conditionally centered source and leaves
that original exterior variance untouched. No Binder lower bound,
non-Gaussian scaling limit, or conformal-invariance theorem follows.

The most concrete remaining replacement is to certify SA27 for the
actual growing source and original exterior marginal, with a
controlled representation of its slow-mode component. A second
option is to change the block geometry so that the planar contrast
witness does not force a near-unit angle, while paying the cost of
any overlap or additional variables. A quantitative depth estimate
for SA6 would sharpen the parent-size obstruction and sweep cost,
but would not restore a scale-uniform angle for the central split.

Continuation (2026-10-29, America/Los_Angeles):
[RK](separator-rank-obstruction.md) now proves that every fixed
canonical-correlation index tends to one uniformly over exterior
records; a fixed-rank correction therefore cannot repair bounded
sweeps in operator norm. [SSC](source-separator-capture.md) gives
actual source-overlap inequalities and proves persistence of a
specified positive planar source unconditionally. Under the requested
two-point limit, it also finds substantial slow mass for positive
isotropic profiles, after explicitly paying the exterior plateau.
Thus the slow sector cannot generally be treated as irrelevant to
the source. Growing overlap or a growing representation remains a
different, still unproved capture route.
