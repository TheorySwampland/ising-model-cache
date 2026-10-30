# Integrating the edge skeleton after hard face elimination

Date: 2026-10-30 (Asia/Shanghai). Forward exploration from main
976572e071455ab92ea5c0dc8cb0996f9274673a, following this unit's
e452aaf074acf517e4fafc26c3fc84aec0c2c291 batch. The complete ENTRY
and root guide were read. This is an author derivation using the
already adopted ordinary-separator estimates, not a new audit of
those estimates or a claim of a solved critical scaling limit.

## 1. Result

The real edge integral left in BFC32 can be performed, with all
generated interactions retained, when its small face action pays
one additional factor of the edge population per coarse cell.
There is no need to assign a pair-model inequality to the edge
marginal after the faces have been integrated.

Instead, lift the edge action to the original massive separator
pair kernel. Each bounded real potential has an exact positive
activation representation. An activation retains its complete raw
edge values; conditional on all activations, the remaining spins
have the original ordinary pair law with raw pins. A weighted
coupling of these activation coordinates gives a uniform contraction.
The resulting edge marginal has a unique weak-perturbation Gibbs
construction and a complete local pressure action on the original
interior record tau.

At the BFC balanced chart, a sufficient logarithmic schedule is
K=kappa_0 log n+O(1), with kappa_0>2048 for fixed positive cap U.
The negative face amplitudes remain unrestricted, including hard
suppression. This condition is conservative. A different face-risk
threshold changes the power through the actual BFC action norm.

This theorem concerns factors restricted to the new face-risk
chart. It does not discard BFC31's residual from the old tau-only
chart. It also proves no complex zero-free domain after edge
averaging. All edge probabilities and the pressure interpolation
below use real potentials.

## 2. Geometry, potentials and the ordinary comparison input

Use the BFC geometry with m=n+1, n>=2. Let I_m be the union of
the open cell interiors, Sigma_m its separator, E_m the sites
having at least two coordinates in m Z, and F_m=Sigma_m minus E_m.
Write tau for the I_m spins and zeta for the E_m spins. The
ownership cube of x is mx+{0,...,n}^3. It contains

\[
w_E=3n+1
\tag{BEI1}
\]

edge sites. The original separator kernel K^tau is an ordinary
ferromagnetic pair kernel. Its E_m marginal is K_E^tau.

For each connected cell union C in the BFC log series, put

\[
\begin{gathered}
A_C=N_\ell^\infty(C),\qquad d_C=\operatorname{diam}_\infty A_C,
\qquad
S_C=E_m\cap\{\hbox{ownership cells in }A_C\},\\
u_C=\|\Phi_C\|_\infty,\qquad
|S_C|=w_E|A_C|,\qquad
\operatorname{supp}\Phi_C\subset(\tau,\zeta)|_{A_C}.
\end{gathered}
\tag{BEI2}
\]

The raw support S_C may deliberately be larger than the minimal
edge dependence of Phi_C. This avoids separate cases for potentials
depending only on tau. The fixed ell includes the local coefficient
rule, its chart mask and all incident retained face fields.

Assume, for a spatial rate alpha>0,

\[
\epsilon_\alpha:=
\sup_x\sum_{C:x\in A_C}e^{\alpha d_C}u_C<\infty.
\tag{BEI3}
\]

BFC22 supplies this quantity uniformly in every retained record
and every physical coefficient profile in its stated range:

\[
\epsilon_\alpha
\le (2\ell+1)^3e^{2\alpha\ell}B_\alpha,\qquad
B_\alpha=
\frac{t e^{\alpha+1}}{1-36t e^{\alpha+1}},
\quad
t=\max\{1,e^U-1\}\sqrt{\delta_F},
\quad
t e^{\alpha+1}<1/43.
\tag{BEI4}
\]

For a finite family of these potentials, denoted by P, the exact
edge partition increment is

\[
Z_P^\tau
=K_E^\tau\exp\left(\sum_{C\in P}\Phi_C(\tau,\zeta)\right)
=K^\tau\exp\left(\sum_{C\in P}\Phi_C(\tau,\sigma_E)\right).
\tag{BEI5}
\]

For the finite original face factor set Lambda, take
P={C:C subset Lambda}. Grouping the absolutely convergent BFC
series by its finite cell unions makes this a finite family.
Each Phi_C itself retains all cluster orders.

The ordinary raw-pin comparison used here is BNK8--BNK9.
There is a nonnegative envelope

\[
\mathsf J(i,j)=\mathbf1_{\{i=j\}}
 +\beta_c\sum_{\substack{k\in\Sigma_m\\k\sim j}}R(i,k),
\qquad
\rho=2895/2956,\quad \chi=105,\quad\Delta=6,
\tag{BEI6}
\]

where R is the symmetric ordinary-pair covariance envelope from
BM3. Adding, deleting or changing a raw pin at j changes the
complete marginal on a finite raw target T in TV by at most
sum_(i in T) J(i,j). Every intermediate law is an induced ordinary
pair graph with arbitrary real fields and raw pins. The bound
therefore holds uniformly in the retained record and in ordinary
raw boundary conditions.

Let o(i) be the ownership cell of i. If a>0 and
rho exp(a/m)<1, the elementary distance inequality
||o(i)-o(j)||_infinity<=1+||i-j||_infinity/m and BM3 give

\[
\begin{split}
\sup_j\sum_i e^{a\|o(i)-o(j)\|_\infty}\mathsf J(i,j)
&\le {\cal J}_a,\\
\sup_i\sum_j e^{a\|o(i)-o(j)\|_\infty}\mathsf J(i,j)
&\le {\cal J}_a,\\
{\cal J}_a
&:=1+\frac{\beta_c\Delta\chi\,e^{a(1+1/m)}}
                      {1-\rho e^{a/m}}.
\end{split}
\tag{BEI7}
\]

For example, sum the covariance shells with their factor
exp(a distance/m), and then use the at-most-Delta possible
neighbors of the pin. Using a whole row tail for each shell
only enlarges this bound. The same constant applies on every
deleted finite graph and after common pins.

For 0<a<alpha define

\[
\begin{gathered}
P_3(v)=\sup_{r\ge0}(r+1)^3e^{-vr},\\
\epsilon_{a,2}
:=\sup_x\sum_{C:x\in A_C}|A_C|e^{a d_C}u_C
\le P_3(\alpha-a)\epsilon_\alpha.
\end{gathered}
\tag{BEI8}
\]

The inequality uses |A_C|<=(d_C+1)^3. No exponential
bound in support volume is being inferred from BFC's diameter
norm.

## 3. An exact positive activation representation

Fix tau and real Phi_C. For 0<=s<=1 write

\[
\begin{gathered}
h_{C,s}(\zeta)=\exp\{s(\Phi_C(\tau,\zeta)+u_C)\}-1,
\qquad
0\le h_{C,s}\le z_C:=e^{2u_C}-1,\\
e^{s\Phi_C}=e^{-s u_C}(1+h_{C,s}),\qquad
z_C\le2e^{2\epsilon_\alpha}u_C .
\end{gathered}
\tag{BEI9}
\]

Expand the product of 1+h over an arbitrary finite potential
family. An activated coordinate C records every raw spin on S_C.
Several activated coordinates may overlap, provided their raw
values agree. Their joint unnormalized weight is

\[
\left[\prod_{C\in{\cal F}}h_{C,s}(\omega_{S_C})\right]
K^\tau(\sigma_{S_C}=\omega_{S_C},\ C\in{\cal F}).
\tag{BEI10}
\]

Summing activations and raw values gives the positive lifted
partition function. The exact scalar exp(-s sum_C u_C) then
recovers BEI5. Scalar cancellation is not approximated.

Given all other activated coordinates, let P_raw be the union
of their raw pins. The conditional update of C is

\[
\gamma_C
=\frac{\delta_{\rm vacant}
 +h_{C,s}(\omega)K^\tau(d\omega_{S_C}\mid P_{\rm raw})}
 {1+K^\tau(h_{C,s}\mid P_{\rm raw})}.
\tag{BEI11}
\]

Other activation factors are already fixed by their own raw
values and cancel from this conditional ratio. Thus the law
inside BEI11 is always an ordinary pair conditional law. In
particular, h_C is not treated as a change in its pair couplings.
The occupied probability is at most z_C/(1+z_C).

The formula extends to every consistent raw-mark record, even
if some other coordinate's h vanishes on that record. On
positive-weight records it agrees with the actual conditional
law. This extension makes the comparison below unambiguous.

## 4. A column contraction for all generated potentials

The elementary normalization inequality

\[
\left\|
\frac{\delta_0+hP}{1+P(h)}
-\frac{\delta_0+hQ}{1+Q(h)}
\right\|_{\rm TV}
\le2z\,\|P-Q\|_{\rm TV},\qquad 0\le h\le z,
\tag{BEI12}
\]

follows by adding and subtracting one normalized submeasure.
Both denominators are at least one, and the unnormalized
L1 difference is at most 2z times TV(P,Q).

To compare two consistent outside marked records, keep their
identical coordinates, remove the other pins from the first
record and then add those from the second. Common overlaps
agree, so every intermediate raw pin assignment is consistent.
Each differing coordinate D is charged at most twice on S_D.
Combining BEI6 and BEI12 gives the influence majorant

\[
c_{CD}
=4z_C\sum_{i\in S_C}\sum_{j\in S_D}\mathsf J(i,j),
\qquad C\ne D.
\tag{BEI13}
\]

There is no incompatibility graph or shape-size cutoff in this
bound. Overlap is paid by the diagonal term of J.

Let v be any positive coarse weight with
v(x)<=exp(a||x-y||_infinity)v(y), and set
m_v(C)=sum_(i in S_C)v(o(i)). For i in S_C,

\[
m_v(C)\le w_E|A_C|e^{a d_C}v(o(i)).
\tag{BEI14}
\]

Apply BEI8--BEI9 first to the sum over target C, and BEI7
afterwards to the ordinary influence column. This proves

\[
\begin{split}
\sum_Cm_v(C)c_{CD}
&\le\kappa\,m_v(D),\\
\boxed{\quad
\kappa=8w_Ee^{2\epsilon_\alpha}{\cal J}_a
                       \epsilon_{a,2}<1 .
\quad}
\end{split}
\tag{BEI15}
\]

Explicitly, the rooted target sum is bounded by
2w_E e^(2 epsilon_alpha) epsilon_(a,2) v(o(i)).
The remaining sum over i of J(i,j)v(o(i)) is at most
J_a v(o(j)); summing j in S_D finishes the calculation.
This accounts for the single factor w_E in the contraction.

For completeness, use a common-coordinate heat bath and a
maximal coupling of its two updates. Its finite state space
is connected through the all-vacant state. In a stationary
coupling the disagreement probabilities satisfy
d_C<=sum_D c_CD d_D+b_C, where b_C is the discrepancy of
the two kernels on one common record. Multiplication by
m_v and BEI15 give

\[
\sum_Cm_v(C)d_C
\le\frac1{1-\kappa}\sum_Cm_v(C)b_C.
\tag{BEI16}
\]

If potentials are removed, the corresponding coordinates
are forced vacant and b_C<=z_C; all other b_C vanish.
All estimates are uniform in s in [0,1]. No complex
activation measure or analyticity assertion is used.

## 5. Complete output locality for the lifted edge model

Let L_P^tau be the ordinary separator kernel tilted by
exp(sum_(C in P) Phi_C). Its E marginal is precisely the
edge law in BEI5. Conditional on the activated marks,
every other spin is decoded by the ordinary pair kernel.

For a finite target T, the removal-then-addition comparison
of its raw pins costs at most
2 sum_(C differing) sum_(i in T,j in S_C) J(i,j).
Use the weight
v_T(x)=sum_(i in T) exp(-a||x-o(i)||_infinity), and BEI7.
Consequently, if a family B of potentials is removed,

\[
\|L_P^\tau|_T-L_{P\setminus B}^\tau|_T\|_{\rm TV}
\le\frac{2{\cal J}_a}{1-\kappa}
       \sum_{C\in B}m_{v_T}(C)z_C .
\tag{BEI17}
\]

This is a complete joint-spin comparison; no output
alphabet cardinality appears.

Write

\[
{\cal V}_a=\sum_{x\in\mathbb Z^3}e^{-a\|x\|_\infty},
\qquad
{\cal T}_a(k)=\sum_{\|x\|_\infty>k}e^{-a\|x\|_\infty}.
\tag{BEI18}
\]

Suppose T lies in ownership cells A, and retain only
potentials whose A_C is contained in N_R(A). Put
k=floor(R/2). A removed potential either has d_C>k,
or has every support cell at distance greater than k
from A. Rooting the first case at a target support cell
and using BEI3 pays e^(-alpha k); summing the second
case pays the lattice shell T_a(k). More explicitly,

\[
\begin{split}
\sum_{C:A_C\not\subset N_R(A)}m_{v_T}(C)z_C
&\le |T|\,{\cal F}_R,\\
{\cal F}_R
&:=2w_Ee^{2\epsilon_\alpha}\epsilon_\alpha
\left[{\cal T}_a(k)+{\cal V}_a e^{-\alpha k}\right].
\end{split}
\tag{BEI19}
\]

For the second case, replace the count of raw edge sites
in any support cell by w_E and use
sum_(C:x in A_C)z_C<=2e^(2epsilon_alpha)epsilon_alpha.
For the first case use the same rooted estimate with
e^(alpha d_C) inserted before the diameter tail.

Equations BEI17--BEI19 already show exponential canonical
factor locality for every finite target, uniformly in
tau. They compare the full real normalized laws.

## 6. A finite local computation and arbitrary raw boundaries

Take a nonempty finite cell set A and any raw target
T in E_m whose ownership cells lie in A. Keep all
potentials with A_C subset N_R(A). On the ordinary
separator ownership patch N_(2R+1)(A), use its exact
internal pair bonds and its actual retained interior
fields, but omit the separator bonds crossing the
patch boundary. Tilt this finite ordinary pair law by
the kept potentials. Call the resulting target law
L_(A,R)^tau.

Every raw spin used by these kept potentials belongs
to the edge set in N_R(A), of cardinality at most
w_E |A|(2R+1)^3. Its distance to the outside of the
larger ownership patch is at least m(R+1).
The BCL9--BCL13 two-field argument therefore gives
a relative ordinary-density error bounded by

\[
\delta_{A,R}
=72\beta_c^2\chi\,w_E|A|(2R+1)^3
                         \rho^{m(R+1)-2}.
\tag{BEI20}
\]

That argument applies to any finite raw target,
not only to the union of cell faces: it counts
its adjacent bonds by 6 times its cardinality.
All spins in the target are kept before taking
the relative ratio.

Multiplication by the common positive weight
exp(sum Phi_C) preserves the relative comparison
before normalization, regardless of its total
amplitude. Normalizing gives density ratio bounds
exp(plus or minus 2 delta_(A,R)); their TV cost is
at most min(1,4 delta_(A,R)). There is no exponential
factor in the number of kept potentials.

For T subset S_A, where S_A is the full edge set
in ownership cells A, combine this with BEI17:

\[
\begin{gathered}
\boxed{\quad
\|L_P^\tau|_T-L_{(A,R)}^\tau|_T\|_{\rm TV}
\le\min\{1,\ |A|{\cal L}_R\},
\quad}\\
{\cal L}_R=
\frac{2{\cal J}_a w_E}{1-\kappa}{\cal F}_R
+288\beta_c^2\chi\,w_E(2R+1)^3
                              \rho^{m(R+1)-2}.
\end{gathered}
\tag{BEI21}
\]

For finite P, intersect the kept family with P.
The local computation sees retained data only in
N_(2R+2)(A). This includes the neighboring interior
fields of its ordinary patch.

The same estimate holds for any finite induced
separator volume containing the larger patch,
with any raw boundary values. Indeed the contraction
uses the same ordinary envelope after raw pins.
Remove all potentials except those kept locally;
their functions then have no external raw arguments.
The remaining ordinary marginal has the relative
comparison BEI20 to the same free patch.

Uniform summability in BEI3 permits the finite-volume
nonlinear specifications to be defined by limits of
finite potential families. The omitted interactions
meeting a finite free volume have summable sup norms.
Applying BEI21 and then sending R to infinity shows
that every raw-boundary exhaustion has the same
finite edge output. Any infinite DLR state is an
average of such boundary kernels and has that same
edge output. Given all edge spins, the auxiliary
face law is the ordinary product of finite BFC face
kernels, so its full output is fixed as well.
Thus the lifted weak-potential separator law is
unique for each fixed tau. Its E_m marginal is the
required unique edge integration law.

This uniqueness concerns the auxiliary model
K^tau tilted by the small Phi action. It is not
arbitrary-boundary uniqueness for the original
hard face constraints.

## 7. A complete local pressure action on tau

For finite P, differentiate its genuine real partition
function along s Phi:

\[
\begin{split}
\log Z_P^\tau&=\sum_{C\in P}d_C^\tau,\\
d_C^\tau&=\int_0^1
       L_{P,s}^\tau(\Phi_C)\,ds .
\end{split}
\tag{BEI22}
\]

This finite identity contains every nonlinear pressure
term. No independent-potential factorization is used.

For each C, define d_(C,R)^tau by replacing the kernel
in BEI22 with the finite computation of Section 6,
using A=A_C and the same s-scaled kept potentials.
It is a function of tau in N_(2R+2)(A_C), and

\[
|d_C^\tau|\le u_C,\qquad |d_{C,R}^\tau|\le u_C,
\qquad
|d_C^\tau-d_{C,R}^\tau|
\le2u_C\min\{1,|A_C|{\cal L}_R\}.
\tag{BEI23}
\]

Here BEI15--BEI21 are uniform in s, so their integration
costs no extra factor.

Put

\[
\begin{gathered}
\Psi_{C,0}=d_{C,0},\qquad
\Psi_{C,R}=d_{C,R}-d_{C,R-1}\quad(R\ge1),\\
\operatorname{supp}_\tau\Psi_{C,R}
\subset N_{2R+2}(A_C),\\
\boxed{\quad
\log Z_P^\tau=\sum_{C\in P}\sum_{R\ge0}\Psi_{C,R}(\tau).
\quad}
\end{gathered}
\tag{BEI24}
\]

This is a labelled potential representation. It is
acceptable for several labels to share a support.
Its telescoping identity is exact for every retained
record. In particular, all dependence of Phi_C on
the new face-risk mask remains inside the action.

The explicit bounds are

\[
\|\Psi_{C,0}\|_\infty\le u_C,\qquad
\|\Psi_{C,R}\|_\infty
\le2u_C|A_C|({\cal L}_R+{\cal L}_{R-1})\quad(R\ge1).
\tag{BEI25}
\]

For b with 0<b<a/8 and 4b<m|log rho|, define the
coarse diameter norm by summing these labelled
supports through a retained ownership cell. Since
the enlarged support has diameter at most d_C+4R+4,
and a root in it is within 2R+2 of some cell of A_C,

\[
\begin{split}
\mathfrak N_b(\Psi)
&:=\sup_x\sum_{\substack{C,R\\x\in N_{2R+2}(A_C)}}
e^{b\,\operatorname{diam}N_{2R+2}(A_C)}
                    \|\Psi_{C,R}\|_\infty\\
&\le125e^{4b}\epsilon_\alpha\\
&\quad+2e^{4b}\epsilon_{b,2}
\sum_{R\ge1}(4R+5)^3e^{4bR}
                    ({\cal L}_R+{\cal L}_{R-1})<\infty.
\end{split}
\tag{BEI26}
\]

This is an explicit norm for the complete added
tau-only interaction. The ordinary original tau
reference remains the strong retained law from BIL;
it is not included in the small increment Psi.

To see the scale dependence, fix alpha>a>0,
b<a/8 and a contraction gap kappa<=kappa_bar<1.
Take n sufficiently large that J_a is uniformly
bounded and m|log rho| has a fixed gap above 4b.
The lattice shell satisfies
T_a(k)<=C_a(k+1)^2 exp(-a k).
The series in BEI26 then gives

\[
\boxed{\quad
\mathfrak N_b(\Psi)
\le C_{\alpha,a,b,\ell,\bar\kappa}
\left[\epsilon_\alpha
      +w_E^2\epsilon_\alpha^2
      +w_E\rho^{m-2}\epsilon_\alpha\right],
\quad \epsilon_\alpha\le1.
\quad}
\tag{BEI27}
\]

The second term comes from activation propagation;
the third comes from the relative ordinary patch
replacement. The constants do not depend on the
number or shape of the inserted face factors,
the retained record, or their negative magnitudes.

For a direct finite pressure error, truncating the
radius telescoping at R=H gives

\[
\left|\log Z_P^\tau-\sum_{C\in P}d_{C,H}^\tau\right|
\le2{\cal L}_H\sum_{C\in P}u_C|A_C|.
\tag{BEI28}
\]

If P consists of C subset Lambda, root at an arbitrary
cell of each nonempty C to obtain
sum_(C in P)u_C|A_C|<=|Lambda|epsilon_(0,2).
Thus BEI28 is a volume-explicit pressure budget.
It is separate from the conditional edge-output
budget BEI21.

## 8. Infinite coefficient profiles and exact reconstruction

The formulas have a consistent infinite-profile
interpretation. BFC supplies Phi_C as a local function
for every finite connected C. BEI3 holds uniformly.
Every finite local computation in Section 7 contains
only finitely many C whose A_C fits in its patch,
and hence stabilizes along face-factor exhaustions.
BEI26 makes its limiting labelled action summable.
The canonical edge law is the unique weak-potential
law of Section 6 projected to E_m.

For finite Lambda, the complete original spin law
with the new-chart face factors is exactly

\[
\boxed{
\begin{split}
\mu_{\Lambda,z}(d\tau,d\zeta,dS_F)
&=\frac{Z_\Lambda^\tau}
        {\int Z_\Lambda^\tau\,\nu_{\rm int}(d\tau)}
       \nu_{\rm int}(d\tau)\\
&\quad\times
\frac{\exp(\sum_{C\subset\Lambda}\Phi_C(\tau,\zeta))}
     {Z_\Lambda^\tau}\,K_E^\tau(d\zeta)\,
K_{\Lambda,z}^{\tau,\zeta}(dS_F).
\end{split}}
\tag{BEI29}
\]

The first line uses the exact tau-only action BEI24.
The second line first samples the exact integrated
edge marginal, then uses the complete BFC face
kernel. In particular the auxiliary ordinary face
spins used to prove edge mixing are not substituted
for the physically tilted face output.

For an infinite fixed local coefficient rule, define
the full fixed-tau conditional kernel by composing
the canonical edge law with the BFC canonical face
kernel. It is also the limit of the actual finite
face-factor kernels. To verify this for a finite
output H, first restrict face factors to N_R(A),
where A consists of its incident face cells and the
ownership cells of any target edge spins. BFC26
bounds the error uniformly in zeta by

\[
e^{2B_\alpha|A|}e^{-\alpha(R+1)}.
\tag{BEI30}
\]

The resulting complete bounded output function uses
edge and retained values only in N_(R+ell)(A).
Apply BEI21 to that edge target, then let the finite
factor family exhaust. Finally send the edge radius
and R to infinity. This also gives explicit finite
local approximants with the sum of the BFC face
error and the BEI21 edge error. The exponential
target-size prefactor in BEI30 is retained.

The composed kernel satisfies the original finite
hard-face DLR equations in its canonical sense.
Every designated hard factor is respected because
it is respected by its conditional BFC face kernel.
No assertion is made that arbitrary hard raw face
boundaries select this same state.

An infinite global critical tau Gibbs state remains
a separate retained-flow choice. The local kernel
and complete added action do not choose or contract
that critical state. Finite laws always use the
actual normalized retained marginal in BEI29.

## 9. Schedules and the remaining old-chart residual

At fixed ell, alpha and U, BFC's balanced choice
delta_F=sqrt(q_0), K=kappa_0 log n+O(1), gives
epsilon_alpha=O(n^(-p)), with

\[
p=\kappa_0/2048
\quad\hbox{for fixed }U.
\tag{BEI31}
\]

More generally, U_n<=u_0 log n+O(1) changes this to
p=kappa_0/2048-u_0. If p>1, BEI15 eventually has
any fixed contraction gap, and BEI27 tends to zero:

\[
\mathfrak N_b(\Psi)
=O\!\left(n^{-p}+n^{2-2p}
                     +n^{1-p}\rho^n\right)=o(1).
\tag{BEI32}
\]

The requirement p>1 pays the edge population n;
it is a sufficient bound, not an optimized threshold.
The fixed multiplier in K is compatible with a
polylogarithmic response resolution satisfying
K tau_J to zero. None of these estimates identifies
an original critical exponent or amplitude.

For another risk chart use BEI4 and BEI15 directly.
The companion [chart transfer](balaban-chart-transfer.md)
proves the old-to-new conditional bridge. With its
theta=delta_0 exp(s_(n,r)), the balanced choice is
delta_F=theta^(1/5). BCT8--BCT9 then give both the
conditional edge-risk parameter and the face parameter
theta^(1/10). At fixed positive U the face-action norm
is n^(-kappa_0/10240+o(1)), so the present contraction
and vanishing-action conclusion follow when
kappa_0>10240. BEI31's denominator 2048 is not reused
for this different risk chart.

BCT17 additionally pays the new edge-risk flags
under the actual old signed/hard law and every
local gated hybrid between the old and new profiles.
Thus the retained tail is no longer known only
under the original unmodified edge marginal.

The old-profile identity BFC31 still contains
K_(face good)(W_(face bad)). BCT21--BCT26 retain this
residual exactly and provide its complete positive
output masses, exact real pressure comparison,
and one-way relative entropy, including the hard
endpoint. The theorem here supplies the complete
local Phi action and its edge integration for the
face-good reference. The residual bounds do not
factor disconnected coefficients or make the
residual pressure increments spatially local.
Its complete connected logarithm, the changed
old-bad interior regions, and critical retained-flow
closure remain distinct tasks.

## Source and derivation record

- [BFC](balaban-suppression-continuation.md), BFC4,
  BFC19--BFC22, BFC26--BFC32: exact face factorization,
  complete real/complex face action, canonical full
  face outputs, and the edge integral addressed here.
- [BM](balaban-separator-mass.md), BM3 and BM16:
  ordinary pair covariance envelope, uniform in all
  real fields, raw boundaries and induced subgraphs.
- [BNK](balaban-nonlinear-kernel.md), BNK8--BNK11:
  complete raw-pin decoder comparison.
- [BCL](balaban-core-localization.md), BCL7--BCL13:
  the two-field relative density comparison on a
  buffered raw target.
- [BSN](balaban-signed-canonical.md), Sections 9--10:
  earlier overlapping raw-mark representation and
  the removal-before-addition comparison. The
  variable-support weighted contraction BEI15 is
  derived here, rather than borrowed from its
  fixed one-cell amplitude criterion.
- [BIL](balaban-interface-locality.md): the exact
  strong original tau interaction, kept as reference.
- [BCT](balaban-chart-transfer.md), BCT8--BCT9,
  BCT17 and BCT21--BCT26: the companion conditional
  chart balance, actual signed/hard edge-risk tail,
  complete residual masses, pressure and information
  budgets used to locate the remaining interface.

The ordinary mass and raw-pin inputs ultimately use
the already recorded FSS coupling certificate and
Ding--Song--Sun finite-pair correlation theorem.
No new external theorem beyond those adopted inputs
is needed for the positive lift, finite heat-bath
coupling, real pressure interpolation or telescoping
construction above. These arguments close the real
new-chart edge integral with its full decoder.
The old-chart residual's connected local logarithm
and the original non-Gaussian conformal-limit
proposition remain open.
