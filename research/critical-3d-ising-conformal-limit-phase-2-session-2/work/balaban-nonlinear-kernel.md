# A complete spin kernel for the uncut positive insertion model

Date: 2026-10-28 (America/Los_Angeles). Forward derivation from main
63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d, after this unit's
1ea8efde0e28fa41e1b2ce3ea51363e964b1cf6c batch. The complete ENTRY
was reread. The argument uses the new BPG comparison developed in
this batch; it is not an independent audit of its inherited input.

## 1. Result and conditional object

BPG gives an activity-weighted coupling of the complete raw-marked
insertion family and an exact local action for its full positive
pressure. Here that comparison is transferred to **all separator
spin outputs**, including spins outside the inserted cores.

For a fixed retained interior record, changing positive factors far
from a target changes its full spin marginal by an exponentially
small amount. A finite free separator patch then computes the target
marginal with an additional relative error, without a bound on
insertion-component size. The estimates are uniform over the true
retained record and allow fixed positive amplitudes under the BPG
activity condition.

As a result, finite positive-factor exhaustions converge to one
canonical infinite hidden kernel, independently of the exhaustion.
It satisfies the nonlinear finite-range DLR specification. This is
not a claim of uniqueness among all DLR states with arbitrary raw
boundary conditions: the supplied construction starts from the
original unique ordinary pair kernel and activates its factors.
The strong retained marginal is still a separate exact object.

Keep the ordinary separator of period m=n+1, the original interior
record tau, and its pair kernel K^tau. The original zero-source flag
b_x has raw support Gamma_x, with

\[
 |\Gamma_x|\le6n^2,\qquad
 \Gamma_x\subset mx+[0,m]^3,\qquad
 \sup_j\#\{x:j\in\Gamma_x\}\le8.
 \tag{BNK1}
\]

The original local retained-good set is G(tau). For every finite
I contained in this set, K^tau(b_I)<=Q^{|I|}. Fix a global coefficient
field with

\[
 0\le z_x(\tau)\le Z_*\mathbf1_{\{x\in G(\tau)\}},
 \qquad
 K_{\Lambda,z}^{\tau}(dS)
 =\frac{\prod_{x\in\Lambda}(1+z_xb_x(S))K^\tau(dS)}
             {K^\tau\prod_{x\in\Lambda}(1+z_xb_x)}.
 \tag{BNK2}
\]

The set Lambda is finite for now. Coefficients may vanish. For local
retained computations assume additionally that each z_x(tau) is
measurable in a fixed coarse radius ell. Deterministic coefficients
times the original good-chart indicator are included with its actual
local radius. No source-dependent flag is introduced.

## 2. The marked-family comparison being used

Use the BPG all-shape coordinates: a finite connected coarse shape D
is either vacant or occupied with its full raw assignment on Gamma_D.
Occupied shapes are mutually compatible at coarse distance at least
two. The exact weight is

\[
 z^{I(\mathcal F)}
 \prod_{D\in\mathcal F}b_D(\omega_D)\,
 K^\tau(\sigma_{\Gamma_D}=\omega_D,\ D\in\mathcal F).
 \tag{BNK3}
\]

Conditioned on this marked family, all remaining raw spins have the
original ordinary pair law with precisely those raw pins. The
nonselected flags have not been conditioned to be good. Summing both
the marks and the family returns exactly BNK2.

Write

\[
 \begin{gathered}
 \epsilon=432\beta_c^2\chi n^2\rho^{m-2},\qquad
 t=Z_*Qe^{2\epsilon},\qquad
 \Delta=6,\quad\chi=105,\quad\rho=2895/2956,\\
 A_1(q)=\frac{q}{(1-676q)^2},\qquad
 \theta_\alpha=\rho e^{\alpha/m},\\
 H_\alpha=
 24\beta_c^2\Delta^2(8)\chi n^2
 e^{\alpha(1+2/m)}
 \frac{\theta_\alpha^{m-2}}{1-\theta_\alpha},\qquad
 \kappa_\alpha=2(27+H_\alpha)A_1(te^\alpha).
 \end{gathered}
 \tag{BNK4}
\]

Throughout impose

\[
 \alpha>0,\qquad
 \theta_\alpha<1,\qquad te^\alpha<1/676,\qquad
 \kappa_\alpha<1.
 \tag{BNK5}
\]

These are precisely the BPG15--BPG16 conditions, with alpha used
for the spatial rate to avoid confusion with a lattice spacing.
In particular alpha<m|log rho|. For any positive coarse weight
v satisfying v(x)<=e^{alpha||x-y||}v(y), put
m_v(D)=sum_{x in D}v(x). BPG24--BPG25 produce a coupling when some
allowed shapes are removed, with

\[
 \sum_Dm_v(D)\Pr(X_D\ne X'_D)
 \le\frac1{1-\kappa_\alpha}
            \sum_{D\ {\rm removed}}m_v(D)t^{|D|}.
 \tag{BNK6}
\]

The coordinates include their complete raw marks. The target activity
t^{|D|} is paid before summing influence, so there is no maximum
shape-size constant in this estimate.

For reference, define

\[
 \begin{split}
 B_\infty&=\frac{t}{1-676t},&
 T_j&=B_\infty(676t)^j,\\
 \mathcal V_\alpha&=\sum_{y\in\mathbb Z^3}e^{-\alpha\|y\|_\infty},&
 \mathcal T_\alpha(j)&=\sum_{\|y\|_\infty>j}
                                      e^{-\alpha\|y\|_\infty},\\
 \mathcal Q_k&=
 \frac{B_\infty\mathcal T_\alpha(\lfloor k/2\rfloor)
               +\mathcal V_\alpha T_{\lfloor k/2\rfloor}}
      {1-\kappa_\alpha}.
 \end{split}
 \tag{BNK7}
\]

BPG27--BPG28 bound the forcing in BNK6 after removing shapes not
contained in a target k-neighborhood. This is the only marked-family
input used below; no mass estimate is applied to a hard-flag posterior.

## 3. An ordinary raw-pin decoder comparison

Let R(i,j) denote the common symmetric ordinary-pair covariance
envelope on the separator, valid after every raw pin. Its row tail is
bounded by chi rho^d in graph distance, hence also in ambient
ell-infinity distance. Define a nonnegative pin-influence majorant

\[
 \mathsf J(i,j)
 =\mathbf1_{\{i=j\}}
    +\beta_c\sum_{\substack{k\in\Sigma_m\\k\sim j}}R(i,k).
 \tag{BNK8}
\]

For any common finite set of raw pins, adding one pin at j, removing
it, or changing its value has target-marginal TV cost at most
sum_{i in F}J(i,j), for every finite raw target F. Here a pin addition
or removal compares the pinned law to the corresponding mixture.

For a value change, keep j separate and compare the remaining two
ferromagnetic pair laws. Their fields differ by at most 2 beta_c at
each neighbor of j. The monotone coupling and field interpolation
bound the disagreement probability at an unpinned i by
beta_c sum_{k~j}R(i,k). At i=j use the trivial bound one. Adding or
removing the pin is a mixture of these two value choices. The finite
proof passes to the original infinite ordinary kernel by its uniform
raw-boundary convergence. Every intermediate model remains a pair
model with raw pins.

The same endpoint count gives

\[
 \sum_j\mathsf J(i,j)\le J_0:=1+\beta_c\Delta\chi,\qquad
 \sum_{\|i-j\|_\infty\ge d}\mathsf J(i,j)
       \le\beta_c\Delta\chi\rho^{d-1}\quad(d\ge1).
 \tag{BNK9}
\]

Indeed each endpoint k has at most Delta neighbors j, and a j at
distance d has its neighbors at distance at least d-1.

Let o(i) be the unique ownership cell of a raw separator site i.
If d=||o(i)-y||_infinity>=2, the face box geometry gives distance
at least m(d-1) from i to Gamma_y. For d<=1 use the full row bound
in BNK9. Therefore, with lambda=|log rho|,

\[
 \sum_{j\in\Gamma_y}\mathsf J(i,j)
 \le C_{\rm spin,\alpha}
            e^{-\alpha\|o(i)-y\|_\infty},\qquad
 C_{\rm spin,\alpha}=J_0e^{\alpha+\lambda}.
 \tag{BNK10}
\]

For d>=2, multiply the second bound in BNK9 by e^{alpha d} and
use alpha<=lambda m. The cases d=0,1 are covered by the same
constant. The estimate charges the whole face support at once;
it does not multiply the decoder cost by n^2.

## 4. From complete marked cores to every raw spin

Fix two finite compatible marked families. Keep their identical
occupied coordinates and raw values as common pins. Remove all
remaining pins from the first family, then add the remaining pins
of the second family. Every intermediate conditional law is an
ordinary pair kernel. Pins within either one family are disjoint.
Pins from the two different families may overlap, but the removal
before addition order prevents a conflicting intermediate assignment.

Each differing coordinate is charged at most twice. Using BNK8 and
then BNK10, the two conditional full-spin decoders obey

\[
 \begin{split}
 \|K^\tau(\cdot\mid X)|_F-K^\tau(\cdot\mid X')|_F\|_{\rm TV}
 &\le
 2\sum_{D:X_D\ne X'_D}\sum_{i\in F}\sum_{j\in\Gamma_D}
                                                    \mathsf J(i,j)\\
 &\le2C_{\rm spin,\alpha}
          \sum_Dm_{v_F}(D)\mathbf1_{\{X_D\ne X'_D\}},\\
 v_F(y)&=\sum_{i\in F}e^{-\alpha\|y-o(i)\|_\infty}.
 \end{split}
 \tag{BNK11}
\]

The right side may be capped by one. The weight v_F has the required
exponential Lipschitz property. A maximal coupling of each finite
target marginal makes this a bound on the complete output, not only
on single-spin means.

Let A=o(F) be the finite set of ownership cells of the target. Remove
all positive factors outside N_k(A), or equivalently forbid every
insertion shape not contained there. For each i in F, any forbidden
shape also fails containment in N_k(o(i)); hence the BPG forcing
bound applies separately to each summand in v_F. Couple the marked
families by BNK6 and then their ordinary decoders by BNK11. This proves

\[
 \boxed{
 \|K_{\Lambda,z}^{\tau}|_F
       -K_{\Lambda\cap N_k(A),z}^{\tau}|_F\|_{\rm TV}
 \le\min\{1,\ 2C_{\rm spin,\alpha}|F|\mathcal Q_k\}.
 }
 \tag{BNK12}
\]

The candidate volume Lambda is absent from the bound. The target F
may contain unselected bad spins, unmarked separator spins, and
spins on arbitrary insertion cores. All retained interior spins are
fixed in this comparison; adding them to the output costs nothing.

There is also a comparison of two finite factor patterns that agree
in N_k(A): restrict each to that common pattern and use the triangle
inequality. With a common upper activity bound t,

\[
 \|K_{\Lambda,z}^{\tau}|_F-K_{\Lambda',z'}^{\tau}|_F\|_{\rm TV}
       \le\min\{1,\ 4C_{\rm spin,\alpha}|F|\mathcal Q_k\}.
 \tag{BNK13}
\]

Using this two-step comparison avoids an unnecessary extension of
the BPG reference kernels to a differently weighted outside support.

## 5. A canonical infinite positive-factor kernel

Fix tau and one possibly infinite coefficient field obeying BNK2
and BNK5. Let Lambda_j exhaust all coarse cells. For every fixed
finite raw target F, two sufficiently late cutoffs agree on N_k(o(F)).
Equation BNK13 makes their marginals Cauchy in TV, with a bound that
tends to zero as k tends to infinity. Thus

\[
 K_z^\tau|_F=\lim_{j\to\infty}K_{\Lambda_j,z}^{\tau}|_F
 \tag{BNK14}
\]

exists and does not depend on the exhaustion. Finite-target limits
are consistent because the finite-factor kernels were consistent
probability measures. They define one probability law on the
countable separator spin space. The convergence is uniform in tau
and in coefficient fields with the stated common bounds.

The finite-range nonlinear conditional weight in a fixed raw domain
Omega contains only the original pair terms and factors whose face
supports meet Omega. Once an exhaustion contains those factors,
K_{Lambda_j,z} has exactly that conditional law. Its finite state
space and finite boundary dependence allow this identity to pass to
the limit. Consequently K_z^tau satisfies the nonlinear DLR equations.

The construction supplies a canonical state selected by activating
factors on the original ordinary kernel. It does not by itself show
that all arbitrary raw-boundary approximations converge to that
state. Such boundaries need not preserve the original good-chart
activity bound near their cuts. No assertion of that stronger
uniqueness is needed in BNK14.

The estimates also pass to the limit. In particular

\[
 \|K_z^\tau|_F-K_{N_k(A),z}^{\tau}|_F\|_{\rm TV}
       \le\min\{1,\ 2C_{\rm spin,\alpha}|F|\mathcal Q_k\}.
 \tag{BNK15}
\]

The kernel is measurable in the retained record, as a limit of the
original measurable finite-factor kernels. It remains an exact
conditional module; no choice of an infinite reweighted critical
retained state is supplied by this construction.

## 6. A completely finite local calculation

The restricted finite-factor kernel in BNK15 still starts from the
global ordinary pair measure. A second localization removes that
dependence with a relative comparison.

Put B=N_k(A), choose an integer h>=1, and take the ownership patch
D=N_h(B). Let

\[
 T=F\cup\Gamma_B,\qquad
 |T|\le|F|+6n^2|B|,\qquad
 \operatorname{dist}_1(T,\Sigma_m\setminus U_D)\ge mh.
 \tag{BNK16}
\]

The distance for Gamma_B is BCL5. For F it follows from its ownership
cells belonging to B: every outside ownership cell is at coarse
distance at least h+1 from each such cell.

On U_D retain every original interior field and internal separator
edge, but omit the separator edges crossing its boundary. Tilt this
finite ordinary free kernel by the factors in B, with their original
flags and original retained-good indicators. Let

\[
 L_{F;k,h}^{\tau,z}
 =\left[
 \frac{\prod_{x\in B}(1+z_xb_x)\,K_{D}^{\tau,0}}
      {K_D^{\tau,0}\prod_{x\in B}(1+z_xb_x)}
 \right]_F,\qquad
 \delta_{F;k,h}
 =72\beta_c^2\chi(|F|+6n^2|B|)\rho^{mh-2}.
 \tag{BNK17}
\]

This is a full finite normalized spin distribution. All inserted
components and their interactions are included. The superscript zero
means a free separator boundary, not removal of the retained fields.

BCL9--BCL13 apply verbatim to the raw target T, with its displayed
distance and cardinality. Its ordinary raw density differs from that
of the free patch by a ratio in [exp(-delta),exp(delta)]. Multiplying
both laws by the same positive product on Gamma_B preserves this
unnormalized comparison. Normalizing once more gives

\[
 e^{-2\delta_{F;k,h}}\le
   \frac{d(K_{B,z}^{\tau})_T}{d(L_{T;k,h}^{\tau,z})}
       \le e^{2\delta_{F;k,h}}.
 \tag{BNK18}
\]

Here L_T denotes the same finite-patch law before projecting to F.
In particular its full-target TV cost is at most
min(1,exp(2 delta)-1). There is no factor exp(U|B|) in this error:
the comparison of raw densities was relative before the positive
weight was inserted.

Combining with BNK15 proves the complete local kernel approximation

\[
 \boxed{
 \|K_z^\tau|_F-L_{F;k,h}^{\tau,z}\|_{\rm TV}
 \le 2C_{\rm spin,\alpha}|F|\mathcal Q_k
           +\min\{1,e^{2\delta_{F;k,h}}-1\}.
 }
 \tag{BNK19}
\]

For a finite original factor set Lambda, intersect B with Lambda in
the product and use the same larger patch and error bound. Thus this
estimate covers the actual finite nonlinear law as well as the
canonical infinite one.

Choose h=k+ell+1. The finite computation then depends only on the
retained fields and coefficient data in

\[
 N_{2k+\ell+2}(A).
 \tag{BNK20}
\]

The extra neighboring interior layer supplies the boundary fields;
the same radius includes the local retained dependence of all
coefficients. If two retained records agree there, their local
approximants are identical. A second triangle inequality therefore
also gives uniform continuity of the canonical hidden kernel in
the retained record, on this fixed local chart.

The finite patch marginals for different targets are approximations
to the same exact kernel BNK14. They need not themselves be the
marginals of one new approximate infinite spin law. A sequential
decoder would require conditional estimates after all of its raw
prefixes; the original good-chart activity bound is not silently
reused for those altered conditionals.

## 7. Quantitative range and retained averaging

If 676t<=exp(-alpha), kappa_alpha<=kappa_bar<1, and
m|log rho|>=alpha, BPG39 gives

\[
 \mathcal Q_k\le C_{\alpha,\bar\kappa}B_\infty
                        (k+1)^2e^{-\alpha k/2}.
 \tag{BNK21}
\]

Moreover |B|<=|A|(2k+1)^3. With h=k+ell+1, the second error in
BNK19 is bounded by a constant times
(|F|+n^2|A|(k+1)^3)rho^{m(k+ell+1)-2} once this quantity is small.
The complete local error is exponentially small in coarse radius
at each fixed scale satisfying BNK5.

Every comparison is uniform in tau. Consequently it can be integrated
against any one common retained probability law eta, including the
actual retained marginal of a finite nonlinear model. For example

\[
 \left\|
 \eta(d\tau)K_z^\tau|_F
    -\eta(d\tau)L_{F;k,h}^{\tau,z}
 \right\|_{\rm TV}
 \le\sup_\tau\left[
  2C_{\rm spin,\alpha}|F|\mathcal Q_k
                +\min\{1,e^{2\delta_{F;k,h}}-1\}\right].
 \tag{BNK22}
\]

For a finite positive model its true retained law is proportional
to Z_Lambda^tau nu_int(d tau), with any other specified common
retained weight included. BPG supplies an exact local action for
that factor Z. Replacing the retained law itself still needs the
corresponding pressure error; BNK22 does not remove this obligation.

## 8. A shrinking physical collar without a core cutoff

Let a_lat decrease to zero, write L_a=log(1/a_lat), and choose
n(a_lat)=Theta(L_a) dyadically. Keep ell and the chart buffer fixed.
Assume a fixed alpha>0, a uniform gap in BNK5, and eventually
676t_n<=e^{-alpha}. The BPG logarithmic-threshold schedule supplies
these conditions for a fixed finite positive fugacity bound, since
t_n tends to zero and H_alpha is O(n^2 rho^n).

For a target in a fixed bounded physical window, the elementary
counts |F|=O(a_lat^-3) and |A|<=|F| suffice. Take

\[
 k_a=\left\lceil\frac{2(3+\epsilon)}{\alpha}L_a\right\rceil,
 \qquad h_a=k_a+\ell+1,\qquad\epsilon>0.
 \tag{BNK23}
\]

The first error in BNK19 is at most a_lat^{epsilon-o(1)}. Its second
error tends to zero faster than every fixed power, since m h_a is
of order L_a^2. The extra physical collar has width

\[
 a_{\rm lat}(n+1)(2k_a+\ell+2)
             =O(a_{\rm lat}L_a^2)\longrightarrow0.
 \tag{BNK24}
\]

Thus the full nonlinear spin output in a whole physical window,
under its same actual retained law, has a finite local computation
with vanishing error and a shrinking collar. No insertion-size
cutoff is imposed.

If one wants the kernel error to beat every polynomial without
choosing a separate precision for each moment, take instead
k_a=ceil(L_a^2), h_a=k_a+ell+1. Then

\[
 {\rm TV\ error}=o(a_{\rm lat}^q)\quad\hbox{for every fixed }q>0,
 \qquad
 {\rm collar}=O(a_{\rm lat}L_a^3)\longrightarrow0.
 \tag{BNK25}
\]

For a complete output function O_a with
||O_a||_infinity<=C a_lat^-p, the expectation difference is at most
twice that supremum times the TV error. Hence BNK25 transfers every
fixed finite polynomially bounded spin-output moment. In particular,
for compactly supported fixed test functions and a fixed exponent
Delta, products of the finite lattice sums
a_lat^{3-Delta}sum_x sigma_x f(a_lat x) have such a deterministic
polynomial bound. This is an approximation statement at any prescribed
normalization; it neither identifies the critical exponent nor proves
existence, uniqueness, or non-Gaussianity of a scaling limit.

## 9. Scope and next obstruction

The BPG all-shape estimate has now been connected to the actual
nonlinear hidden spin law, not only its auxiliary insertion family
or pressure. Its finite positive-factor exhaustion has one coherent
limit, and complete finite outputs have explicit local approximants.
The same exact strong retained law is carried through the comparison.

The activity condition comes from the original fixed good chart.
An arbitrary new raw boundary or a newly chosen nonlinear source may
not preserve it. The separate BAG theorem has a smaller amplitude
range but gives arbitrary-raw-boundary hidden-kernel uniqueness
without any good-chart rarity. The two scopes are different.

Critical propagation of the retained law, removal of the extra
retained coordinates, and the original full conformal-limit
proposition remain open. None is inferred from the conditional
canonical kernel or its local pressure action.

## Source and derivation record

* [balaban-core-propagation.md](balaban-core-propagation.md),
  BPG15--BPG28: the new complete raw-marked all-shape coupling,
  its spatial column norm, and forbidden-shape forcing;
  BPG36--BPG42: the exact uncut pressure action and its scope.
* [balaban-marked-locality.md](balaban-marked-locality.md), ML1:
  the common ordinary-pair covariance envelope under real fields
  and raw pins.
* [balaban-core-localization.md](balaban-core-localization.md),
  BCL5 and BCL9--BCL13: buffer geometry and relative raw-output
  localization before any positive weight is normalized.
* [balaban-amplitude-geometry.md](balaban-amplitude-geometry.md):
  the distinct arbitrary-boundary, rarity-free amplitude regime.

The complete spin-decoder comparison, canonical factor-exhaustion
limit, local finite patch, and physical-collar consequences are derived
here. No new external correlation theorem is imported.
