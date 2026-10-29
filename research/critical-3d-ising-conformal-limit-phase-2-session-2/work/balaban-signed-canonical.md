# Exponential canonical locality for a finite signed-amplitude window

Date: 2026-10-29 (UTC). Forward continuation from main
cda7b232ea2e2dd6aaf430f2127e4e5f292209d8. The complete ENTRY and
root guide were reread. This is a new mixed-mark construction
from the adopted BPG/BNK ordinary raw-pin estimates and BSI real
avoidance theorem, without an independent audit of those inputs.

## 1. What is proved

There is a strictly positive negative-amplitude cap independent
of the cell side n for which the full dense signed flag model
has exponential canonical factor locality and an exact complete
local pressure action. Its positive amplitude can remain fixed
and order one as n grows. The negative cap is small, with an
explicit activity criterion; it is not a hard-suppression theorem.

The construction uses the exact positive complementary lift of
a negative factor. A marked connected component can now contain
both original bad flags and complementary good flags. Its bad
part is paid by the original rare chart, while its good part is
paid by a small complementary fugacity. All occupied components
retain their full raw spin values.

The lifted pressure contains an apparently order-one local
constant at each negative site. That constant cancels exactly
before the pressure is localized. BSI then bounds the true
signed increments by their rare bad probability. Clipping to
this small signed interval gives an exponentially summable
action whose norm tends to zero with the original chart
parameter, even at a fixed nonzero negative cap.

For pure suppression, a second representation improves the cap
and the locality rate. One raw-marked coordinate per cell is
enough, with overlapping occupied cores allowed when their raw
values agree. Its influence is paid by the normalized
occupation probability 1-exp(-V), avoiding the connected-animal
factor in the mixed-component criterion. In that one-site
regime the estimates also survive arbitrary raw boundary pins:
a local boundary forcing argument proves strong spatial
mixing on induced separator domains and uniqueness of the
hidden-spin DLR kernel.

## 2. Signed model and an exact complementary lift

Fix the retained interior record tau, the original ordinary
separator pair kernel K=K^tau, and the original retained-good
region G(tau). All flags b_x remain the same zero-source
functions of Gamma_x. The inherited inputs are

\[
\begin{gathered}
m=n+1,\quad n\ge2,\quad
|\Gamma_x|\le6n^2,\quad
\Gamma_x\subset mx+[0,m]^3,\quad
\sup_i\#\{x:i\in\Gamma_x\}\le8,\\
K(b_I)\le Q^{|I|}\quad(I\subset G,\ I\text{ finite}),\\
\epsilon=432\beta_c^2\chi n^2\rho^{m-2},\qquad
\Delta=6,\quad\chi=105,\quad\rho=2895/2956.
\end{gathered}
\tag{BSN1}
\]

For a finite factor set Lambda choose

\[
-V\le a_x(\tau)\le U,\qquad U,V<\infty,\qquad
a_x=0\quad(x\notin G),
\qquad
Z_\Lambda(a)=K\exp\!\left(\sum_{x\in\Lambda}a_xb_x\right).
\tag{BSN2}
\]

The physical signed kernel is the normalization of this
strictly positive weight. Define

\[
\begin{gathered}
v_x=(-a_x)_+,\qquad z_x=e^{|a_x|}-1,\qquad
h_x=
\begin{cases}
b_x,&a_x\ge0,\\
1-b_x,&a_x<0,
\end{cases}\\
e^{a_xb_x}=e^{-v_x}(1+z_xh_x),\\
\widetilde Z_\Lambda
=K\prod_{x\in\Lambda}(1+z_xh_x),\qquad
\boxed{\log Z_\Lambda
=\log\widetilde Z_\Lambda-\sum_{x\in\Lambda}v_x.}
\end{gathered}
\tag{BSN3}
\]

The signed normalized spin law is exactly the normalized
positive lifted weight in BSN3. No flag has been recomputed
under the tilt. The complementary mark h_x=1-b_x is frequent;
the proof will not assign it the original rare-event bound.

The scalar sum in BSN3 is an identity for finite factor sets.
For an infinite profile, no finite value of that scalar sum
or of either infinite partition function is presumed. The
infinite kernel will be defined by normalized finite-factor
limits.

## 3. Mixed connected components retain separate costs

Use the coarse 26-neighbor graph. Expand the positive product
in BSN3 and decompose each selected cell set into its connected
components. A coordinate is indexed by every possible connected
shape D in Lambda. It is vacant, or occupied with the complete
raw assignment omega_D on Gamma_D satisfying h_D=1.
Occupied shapes must have coarse distance at least two.

For an allowed marked family, its exact weight is

\[
z^{I(\mathcal F)}
\left[\prod_{D\in\mathcal F}h_D(\omega_D)\right]
K\!\left(\sigma_{\Gamma_D}=\omega_D,\ D\in\mathcal F\right).
\tag{BSN4}
\]

Summing raw marks and shapes returns exactly tilde Z. In
particular, unselected negative sites have not been conditioned
to be good.

Condition on all other occupied shapes and their raw values.
If D is compatible with them, its vacant weight is one and
its occupied submeasure is

\[
r_D(d\omega)
=z^D h_D(\omega)
K(d\omega_{\Gamma_D}\mid\text{other occupied raw values}).
\tag{BSN5}
\]

Every other hard mark is already determined by those raw
values. Thus the conditional kernel in BSN5 is still the
original ordinary pair kernel with raw pins.

Let D_+ and D_- be the positive and negative sites of D, and
put k_+=|D_+|, k_-=|D_-|. Drop the good-flag restrictions on
D_-. The outside pins are at raw distance at least m from
Gamma_(D_+), so ML's positive raw-output comparison gives

\[
\begin{aligned}
\|r_D\|
&\le
(e^U-1)^{k_+}(e^V-1)^{k_-}
K(b_{D_+}\mid\text{outside raw pins})\\
&\le
\boxed{
\left[(e^U-1)Qe^{2\epsilon}\right]^{k_+}
(e^V-1)^{k_-}.}
\end{aligned}
\tag{BSN6}
\]

For k_+=0 the probability bound is simply one, without a
cross-ratio penalty. This is the point at which the two types
of mark are paid differently.

Set

\[
t_+=(e^U-1)Qe^{2\epsilon},\qquad
t_-=e^V-1,\qquad t=\max\{t_+,t_-\}.
\tag{BSN7}
\]

Then every compatible target shape has occupied submass at
most t^|D|. This is uniform in all supported outside raw
marked families. It does not transfer unconditional bad
rarity to overlapping pins: different occupied shapes are
separated, and the comparison is made in the original pair
law before their flags are normalized.

## 4. Explicit mixed activity condition and canonical locality

For alpha>0 define

\[
\begin{gathered}
\vartheta_\alpha=\rho e^{\alpha/m},\qquad
A_1(q)=\frac{q}{(1-676q)^2},\\
H_\alpha=
24\beta_c^2\Delta^2(8)\chi n^2
e^{\alpha(1+2/m)}
\frac{\vartheta_\alpha^{m-2}}{1-\vartheta_\alpha},\\
\kappa_\alpha=2(27+H_\alpha)A_1(te^\alpha).
\end{gathered}
\tag{BSN8}
\]

Assume

\[
\boxed{
\vartheta_\alpha<1,\qquad
te^\alpha<1/676,\qquad
\kappa_\alpha<1.
}
\tag{BSN9}
\]

Here is why the BPG column comparison applies to the mixed
marks. For compatible shapes D,E, changing one complete raw
E-mark gives the same ordinary-pair four-weight majorant K_DE
as in BPG5. Multiplying by the common nonnegative h_D leaves
the raw ratio unchanged. Along a geometric interpolation of
the occupied subweights, Holder keeps their mass at most
t^|D| by BSN6. For incompatible shapes, a change can instead
force the target coordinate vacant. The same common-vacancy
and removal-before-addition argument therefore gives

\[
C_{DE}
=2t^{|D|}
\left[\mathbf1_{\{D\not\sim E\}}
+\mathbf1_{\{D\sim E\}}\min\{1,K_{DE}\}\right],
\qquad D\ne E.
\tag{BSN10}
\]

If a positive coarse weight w satisfies
w(x)<=exp(alpha||x-y||)w(y), write
m_w(D)=sum_(x in D)w(x). BPG's geometric count depends only
on the support boxes, target submass, and K_DE. None of
those changes here. It gives

\[
\sum_Dm_w(D)C_{DE}\le\kappa_\alpha m_w(E),
\qquad
\sum_Dm_w(D)\Pr(X_D\ne X'_D)
\le\frac{\sum_Dm_w(D)b_D}{1-\kappa_\alpha}.
\tag{BSN11}
\]

For a shape removed by restricting the factor set,
b_D<=t^|D|; the other same-outside kernels agree.
The finite heat bath is irreducible through the empty
family, exactly as for BPG, because all occupied raw marks
can first be removed and then consistently reinserted.

Define the explicit localization tail

\[
\begin{gathered}
B_\infty=\frac{t}{1-676t},\qquad
T_j=B_\infty(676t)^j,\qquad
\mathcal V_\alpha=\sum_{y\in\mathbb Z^3}e^{-\alpha\|y\|_\infty},\\
\mathcal T_\alpha(j)=
\sum_{\|y\|_\infty>j}e^{-\alpha\|y\|_\infty}
=\sum_{\ell>j}(24\ell^2+2)e^{-\alpha\ell},\\
\mathcal Q_k=
\frac{B_\infty\mathcal T_\alpha(\lfloor k/2\rfloor)
+\mathcal V_\alpha T_{\lfloor k/2\rfloor}}
{1-\kappa_\alpha}.
\end{gathered}
\tag{BSN12}
\]

Removing all factors outside N_k(A) costs at most |A| Q_k
on the complete marked output meeting A. The proof is
BPG27--BPG29 with BSN11: a removed connected shape either
has a far cell or has more than floor(k/2) cells.

Given the marked family, the remaining separator spins have
the original ordinary pair law with precisely its occupied
raw pins. This decoder statement is valid for good marks
as well as bad marks. BNK's removal-then-addition pin
comparison therefore gives, for every finite raw target F,

\[
\boxed{
\left\|K_{\Lambda,a}^\tau|_F
-K_{\Lambda\cap N_k(o(F)),a}^\tau|_F\right\|_{\rm TV}
\le
\min\{1,\,2C_{\rm spin,\alpha}|F|\mathcal Q_k\},
\quad
C_{\rm spin,\alpha}
=(1+\beta_c\Delta\chi)e^{\alpha+|\log\rho|}.
}
\tag{BSN13}
\]

The factor set volume is absent. Two profiles agreeing in
N_k(o(F)), with the same upper constants, differ by at
most 4 C_spin,alpha |F| Q_k: restrict each to the common
profile and use the triangle inequality. This avoids
comparing conditional alphabets with different remote signs.

For every infinite coefficient profile obeying BSN2 and
BSN9, the normalized finite-factor kernels consequently
converge on every finite raw output, independently of the
factor exhaustion. The limit is a canonical kernel
K_a^tau. It satisfies the finite-range nonlinear DLR
specification, because each local specification has already
stabilized once all factors touching that domain have been
included. No infinite scalar counterterm is used in this
construction.

This establishes canonical factor locality. Arbitrary-raw-
boundary uniqueness is not asserted by this argument.
The hard constraints in the BSL counterexample lie outside
the finite negative cap here. The one-site regime has the
additional uniform boundary theorem in Section 10.

## 5. Completely finite signed output calculations

For a target F, put A=o(F), B=N_k(A), and choose h>=1.
Use the free ordinary separator kernel on U_(N_h(B)),
retaining its original interior fields, and insert exactly
the signed factors in B. Denote its F-marginal by
L_(F;k,h)^(tau,a). The original raw target
F union Gamma_B is separated from the patch exterior by
at least mh, and has size at most |F|+6n^2|B|.

The relative BCL raw-marginal comparison may be multiplied
by this same positive signed weight and then normalized.
Thus, exactly as in BNK17--BNK19,

\[
\boxed{
\begin{gathered}
\|K_a^\tau|_F-L_{F;k,h}^{\tau,a}\|_{\rm TV}
\le 2C_{\rm spin,\alpha}|F|\mathcal Q_k
+\min\{1,e^{2\delta_{F;k,h}}-1\},\\
\delta_{F;k,h}
=72\beta_c^2\chi(|F|+6n^2|B|)\rho^{mh-2}.
\end{gathered}}
\tag{BSN14}
\]

There is no exponential of the signed factor volume in the
patch error. The comparison is relative before reweighting,
so it applies directly to the actual signed product.
For a finite original factor set, intersect B with that set.
Local retained coefficient dependence must be included in
the patch's retained support.

## 6. Cancel the negative constants before pressure localization

Order the candidate cells lexicographically and let P_x be
the finite prefix through x. In the lifted marked family,
eta_x means that x belongs to its occupied cell union.
The lifted and signed cell increments satisfy the exact
identities

\[
\begin{gathered}
\widetilde A_x
=-\log\widetilde{\mathbb P}_{P_x}(\eta_x=0),\\
C_x
=\log Z_{P_x}-\log Z_{P_x\setminus\{x\}}
=\widetilde A_x-v_x,\qquad
\boxed{\log Z_\Lambda=\sum_{x\in\Lambda}C_x.}
\end{gathered}
\tag{BSN15}
\]

This cancels the negative local constants at the exact finite
pressure level. The action constructed below telescopes C_x,
not the lifted pressure followed by an uncontrolled infinite
subtraction.

The raw-marked vacancy argument gives
tilde P(eta_x=0)>=(1+B_infinity)^(-1). Restricting its
prefix to N_k(x) therefore changes tilde A_x, and hence C_x,
by at most (1+B_infinity) Q_k.

For the finite retained computation, use the ordinary free
patch U_(N_(2k+r+1)(x)), where r is the fixed chart buffer.
Compute the actual signed pressure ratio for the restricted
prefix. Call it C_(x,k)^loc. Equivalently it is the local
lifted ratio minus the exact same v_x. The complete raw
comparison for the two positive sums gives

\[
\begin{gathered}
|C_x-C_{x,k}^{\rm loc}|\le E_k,\qquad
E_k=(1+B_\infty)\mathcal Q_k+2\delta_k,\\
\delta_k=(2k+1)^3\eta_{k+r+1},\qquad
\eta_j=432\beta_c^2\chi n^2\rho^{mj-2}.
\end{gathered}
\tag{BSN16}
\]

Suppose each coefficient a_x(tau), including its sign and
good-chart cutoff, has a fixed retained locality radius ell.
Then C_(x,k)^loc is supported in N_(R_k)(x), where the
conservative radius
R_k=2k+r+ell+2 covers its coefficients and adjacent original
interior fields.

## 7. A rarity-small signed action at a fixed negative cap

For the next refinement assume the BSI real avoidance
condition for the original positive-bad background:

\[
p_0=\delta e^{\eta_r+2\epsilon+27U}
\le p(1-p)^{26},\qquad 0<p<1.
\tag{BSN17}
\]

The positive amplitude in this expression is U, not the
complementary good fugacity. BSI is applied to the actual
signed model of BSN2. It controls every finite prefix and
every intermediate value of its real exponents.

For a positive site integrate its actual bad probability,
bounded by p. For a negative site use BSI's saturated
hardening formula. The resulting signed interval is

\[
\boxed{
C_x\in I_x:=
\begin{cases}
[0,pa_x],&a_x\ge0,\\
[\log(1-p+pe^{a_x}),0],&a_x<0,
\end{cases}
\qquad
c_{\rm s}:=\max\{pU,-\log(1-p+pe^{-V})\}.
}
\tag{BSN18}
\]

Every interval I_x has length at most c_s and contains zero.
This is a bound for the true global signed increment.
It is not asserted for the free-patch law before clipping.

Project C_(x,k)^loc onto I_x and define

\[
d_{x,k}=\operatorname{proj}_{I_x}C_{x,k}^{\rm loc},\qquad
\Psi_{x,0}=d_{x,0},\qquad
\Psi_{x,k}=d_{x,k}-d_{x,k-1}\quad(k\ge1).
\tag{BSN19}
\]

Projection onto the true interval cannot increase the error.
The interval depends only on the local coefficient and fixed
constants, so no support is added. The telescope proves

\[
\boxed{
\begin{gathered}
\log Z_\Lambda(a)=
\sum_{x\in\Lambda}\sum_{k\ge0}\Psi_{x,k}^\tau(a),\qquad
\operatorname{supp}\Psi_{x,k}\subset N_{R_k}(x),\\
\|\Psi_{x,0}\|_\infty\le c_{\rm s},\qquad
\|\Psi_{x,k}\|_\infty
\le\min\{c_{\rm s},E_k+E_{k-1}\}\quad(k\ge1).
\end{gathered}}
\tag{BSN20}
\]

The norm includes every retained record and every permitted
signed coefficient profile. It keeps the full correlated
partition function and all connected component sizes.

An exact exponential action already follows from BSN9 without
BSN17: use the elementary true interval
[min(a_x,0),max(a_x,0)] instead, and replace c_s by max(U,V).
The same projection and telescope prove BSN20. The additional
BSI condition is needed for the rarity-small interval and
vanishing norm, not for existence of a local signed action.

For an exponential-diameter rate b>0, the complete labelled
interaction norm has the bound

\[
\begin{aligned}
\mathfrak N_b(\Psi)
&\le(2R_0+1)^3e^{2bR_0}c_{\rm s}\\
&\quad+\sum_{k\ge1}(2R_k+1)^3e^{2bR_k}
                    \min\{c_{\rm s},E_k+E_{k-1}\}.
\end{aligned}
\tag{BSN21}
\]

At a fixed scale it converges when
4b<min{alpha/2, (1/2)log[1/(676t)], m|log rho|}.
For a uniform quantitative form, assume

\[
\kappa_\alpha\le\bar\kappa<1,\qquad
676t\le e^{-\alpha},\qquad
m|\log\rho|\ge\alpha/2.
\tag{BSN22}
\]

BPG's explicit tail estimate, with the present t, then gives
E_k<=C(B_infinity+eta_(r+1))(k+1)^3 exp(-alpha k/2).
Using min(c,e)<=c^(1-theta)e^theta yields, for
0<theta<1 and 4b<theta alpha/2,

\[
\boxed{
\mathfrak N_b(\Psi)
\le C_{\alpha,b,r,\ell,\bar\kappa,\theta}
\left[c_{\rm s}
+c_{\rm s}^{\,1-\theta}
  (B_\infty+\eta_{r+1})^\theta\right].
}
\tag{BSN23}
\]

This is where the exact cancellation in BSN15 matters.
The complementary activity need not tend to zero with n;
the true signed pressure interval does.
Since
-log(1-p+pe^(-V))<=p(1-e^(-V))/(1-p),
c_s tends to zero with p at fixed U,V.

The finite-radius pressure error is also explicit:

\[
\left|\log Z_\Lambda(a)
-\sum_{x\in\Lambda}d_{x,K}\right|\le|\Lambda|E_K.
\tag{BSN24}
\]

It remains valid under any one common retained averaging.
The actual retained weight is exactly Z_Lambda(a) nu_int,
up to its total normalizer and any other specified common
retained factor. No strong retained interaction has been
removed or replaced.

## 8. One explicit window independent of n

Choose alpha=1. Suppose
rho exp(1/m)<1 and H_1<=1, and impose

\[
t_+\le\frac1{1352e},\qquad
e^V-1\le\frac1{1352e}.
\tag{BSN25}
\]

Then te<=1/1352, so A_1(te)<=4/(1352).
Consequently

\[
\kappa_1\le 56\frac4{1352}=\frac{28}{169}<1,
\qquad
\boxed{V\le V_*:=\log\!\left(1+\frac1{1352e}\right)>0.}
\tag{BSN26}
\]

This is a conservative explicit cap, not an optimized one.
It is independent of n. At the balanced original threshold
K_n=kappa_0 log n+O(1), Q_n tends to zero and H_1 tends to
zero. Hence every fixed finite positive U satisfies BSN25
eventually, together with any fixed V<=V_*.

For the same schedule, BSN17 eventually holds with p=2p_0,
and at fixed U,
p_0=n^(-kappa_0/1024+o(1)). Taking theta=1/2 and any
b<1/16 in BSN23 gives

\[
\mathfrak N_b(\Psi)
\le n^{-\kappa_0/2048+o(1)}
\quad\text{for fixed }U\text{ and }0<V\le V_*,
\tag{BSN27}
\]

with the common fixed locality radii r and ell. The possible
smaller actual norm is not identified here. The statement
exhibits a vanishing complete signed action at a nonvanishing
negative cap. The earlier rarity-free Hamming perturbation
window shrank like n^(-1); this window does not.

## 9. A larger pure-suppression window with overlapping raw marks

For pure suppression, -V<=a_x<=0, connected component
coordinates are unnecessarily restrictive. Keep one coordinate
Y_x per cell. It is vacant, or occupied with the complete raw
assignment omega_x on Gamma_x satisfying h_x=1-b_x=1.
Occupied supports may overlap, but all their common raw
values must agree.

For an occupied cell set I with consistent marks, the exact
lifted weight is

\[
\left(\prod_{x\in I}z_xh_x(\omega_x)\right)
K\!\left(\sigma_{\Gamma_x}=\omega_x,\ x\in I\right).
\tag{BSN28}
\]

This representation sums directly over all site activation
subsets, rather than over their connected components.
Summing its marks gives the same tilde Z as BSN3.
For a given outside marked record, let P be the union of its
occupied raw pins. The target vacant weight is one and its
occupied submeasure is

\[
r_x(d\omega)
=z_xh_x(\omega)
K(d\omega_{\Gamma_x}\mid\sigma_P=\omega_P).
\tag{BSN29}
\]

This remains an ordinary pair conditional law even if P
intersects Gamma_x. Consistency just fixes the overlapping
coordinates. No rare-event estimate is needed. Since
||r_x||<=z_x, its normalized occupied probability is at most

\[
q_x=\frac{z_x}{1+z_x}=1-e^{-v_x},
\qquad q=\sup_xq_x\le1-e^{-V}.
\tag{BSN30}
\]

Consider two outside records differing at y. If
0<||x-y||_infinity<=1, their target laws share a vacant
atom of mass at least 1-q, so their TV distance is at most q.
If ||x-y||>=2, the two raw supports are separated by m.
Keep all common pins fixed and apply ML4 to the unpinned
parts of those supports. Its K_xy bound remains valid on
this deleted graph. The target occupied supports are the
same, since common pins on Gamma_x have not changed.
Geometric interpolation keeps ||r_x||<=z_x and hence
occupied probability at most q. Its TV derivative is at
most q K_xy. Thus

\[
c_{xy}\le q\left[
\mathbf1_{\{0<\|x-y\|_\infty\le1\}}
+\mathbf1_{\{\|x-y\|_\infty\ge2\}}\min\{1,K_{xy}\}\right].
\tag{BSN31}
\]

For general consistent records remove every disagreeing
occupied coordinate, then add the target records. Common
overlaps agree; after removal, every subsequent addition is
consistent with the target record. This costs at most two
single-coordinate changes per disagreement. It justifies
using C_xy=2c_xy on the non-product marked state space.
The finite heat bath is irreducible through the all-vacant
state, so its stationary coupling is legitimate.

There are 26 nearby cells. The single-cell version of the
BPG endpoint count has no e^(-alpha) rooted-animal factor:

\[
\sum_{\|x-y\|_\infty\ge2}
\frac{w(x)}{w(y)}K_{xy}\le e^\alpha H_\alpha.
\tag{BSN32}
\]

Indeed assign the outgoing edges from Gamma_y to y as in
BPG22, use the at-most-eight multiplicity of target face
supports, and compare w(x) to w(y) by
||x-y||<=2+2/m+d_Sigma(u,v)/m. The constant is therefore
the BPG H_alpha multiplied by e^alpha.

The complete site-coordinate column criterion is

\[
\boxed{
\kappa_{\rm site}
=2q e^\alpha(26+H_\alpha)<1,
\qquad \rho e^{\alpha/m}<1.
}
\tag{BSN33}
\]

It has no animal count and no small original chart parameter.
For a removed factor, the same-record discrepancy is at
most q. Summing over removed cells outside N_k(A) gives
the sharper tail

\[
\boxed{
\mathcal Q_k^{\rm site}
=\frac{q\,\mathcal T_\alpha(k)}{1-\kappa_{\rm site}}.
}
\tag{BSN34}
\]

BSN13--BSN14 hold with Q_k replaced by Q_k^site. In
particular the pure-suppression kernel has exponential
canonical factor locality and an exhaustion-independent
infinite limit throughout BSN33.

For this output transfer, overlap within one marked family
does not invalidate the decoder bound. Keep the union of
raw pins supplied by identical coordinates as common pins.
Remove every other pin of the first family and then add
the remaining pins of the second. Each removed or added
raw site belongs to at least one disagreeing coordinate.
Summing its influence over all those coordinate supports
only overcounts repeated sites. The same factor
2 C_spin,alpha therefore bounds the complete target output.
No comparison through inconsistent raw assignments occurs.

The signed pressure cancellation and clipping work unchanged.
The lifted vacancy probability is now at least 1-q, so
the localized signed increment has error

\[
E_k^{\rm site}
=\frac{\mathcal Q_k^{\rm site}}{1-q}+2\delta_k.
\tag{BSN35}
\]

With BSI's small true signed interval, BSN19--BSN21 apply
with this error. If kappa_site has a fixed gap and
m|log rho|>=alpha, its tail is bounded by
C(q+eta_(r+1))(k+1)^3 exp(-alpha k).
Thus the rarity interpolation gives BSN23 with
B_infinity replaced by q and the sharper condition
4b<theta alpha.

As n grows, H_alpha tends to zero. For every

\[
\boxed{V<\log(52/51)}
\tag{BSN36}
\]

one can choose a fixed sufficiently small alpha>0 such that
52(1-e^(-V))e^alpha<1. BSN33 then holds for all sufficiently
large n with a fixed gap. This larger cap is still finite
and small. It does not approach the hard endpoint.

The same one-cell proof also covers both signs when their
absolute amplitudes have a common small cap: use the
corresponding h_x from BSN3 and
q<=1-exp(-max{U,V}). It then pays no rare advantage for
positive sites. The mixed connected-shape construction is
what allows the positive amplitude U to be much larger
while retaining a fixed negative cap.

## 10. Strong spatial mixing in the one-site regime

This section uses only the one-site criterion, not the
mixed-shape criterion alone. It covers pure suppression and
both signs with a sufficiently small common absolute cap.
Write

\[
M=\sup_x|a_x|<\infty,\qquad
z_*=e^M-1,\qquad q=1-e^{-M},\qquad
\kappa_{\rm site}=2q e^\alpha(26+H_\alpha)<1.
\tag{BSN37}
\]

Require rho exp(alpha/m)<1 as before. No rare chart is
needed for this boundary statement, so the coefficients
can be nonzero at any cell. The retained record tau and
the coefficient profile stay fixed when the raw separator
boundary changes. In particular coefficients depending on
tau do not change with that boundary.

### 10.1 Comparable marks at different boundaries

Let D be any finite set of free separator sites, with its
induced ordinary pair graph. All separator sites outside
D are raw pinned. The domain can have holes and need not
be an ownership box. Include every nonlinear factor whose
Gamma_x meets D, and denote their finite center set by
Lambda_D. Factors supported entirely outside D cancel
from its conditional law.

For an exterior assignment xi, write F_x=Gamma_x intersect D
and h_x^xi for the lift mark evaluated with the prescribed
exterior values. A marked coordinate now records only the
raw values on F_x. Its alphabet is thus comparable at
different boundaries. Consistent outside inside-marks
give the explicit conditional update

\[
\gamma_x^\xi
=\frac{\delta_0+r_x^\xi}{1+\|r_x^\xi\|},\qquad
r_x^\xi(d\omega)
=z_xh_x^\xi(\omega)
K_D^{\tau,\xi}(d\omega_{F_x}\mid
                       \text{other occupied inside pins}).
\tag{BSN38}
\]

The occupied mass is at most z_x, and its normalized
probability is at most q. Raw assignments have positive
ordinary pair probability under every finite boundary.

There is a small support issue to address explicitly. An
outside marked record allowed at xi' might have zero
weight at xi because another coordinate's h_y^xi vanishes.
Define BSN38 on every consistent inside raw-mark record,
including those zero-weight records. It agrees with the
true conditional law on the supported reference states.
Its formula still uses only legitimate ordinary raw pins,
so the occupation bound and the influence proof of
BSN31--BSN33 hold on the extension as well. It supplies
exactly the comparison kernels needed between boundaries;
no conditional probability given a zero-probability
nonlinear label event is used.

Both true finite marked laws have heat baths on their
own supported states. Each is irreducible through vacancy.
A stationary maximal update coupling, with the preceding
extension used only in the comparison inequality, gives

\[
\sum_xw(x)\Pr(Y_x\ne Y'_x)
\le\frac{\sum_xw(x)b_x}{1-\kappa_{\rm site}},
\qquad
b_x=\sup_{\text{consistent common inside records}}
             \|\gamma_x^\xi-\gamma_x^{\xi'}\|_{\rm TV}.
\tag{BSN39}
\]

Deleting vertices or adding common raw pins only improves
the inherited covariance majorant. The same spatial
column constant therefore works on every induced D.

### 10.2 Boundary forcing depends only on changed pins

Let B be the changed exterior spin set
{j outside D:xi_j differs from xi'_j}. For a finite D
only finitely many of these sites touch an ordinary edge
of D or enter one of its crossing flags. One can first
use that finite effective set and enlarge it to B in
the estimates below.

Use the ordinary pin majorant from BNK,

\[
\mathsf J(i,j)=\mathbf1_{\{i=j\}}
+\beta_c\sum_{k\sim j}R(i,k),\qquad
\mathcal J_\alpha
=1+\frac{\beta_c\Delta\chi e^{\alpha/m}}
              {1-\rho e^{\alpha/m}}.
\tag{BSN40}
\]

Its field and deleted-graph scope bounds the complete
ordinary F_x-marginal change, with any common inside raw
pins, by sum_(i in F_x,j in B) J(i,j).

If Gamma_x meets B, the mark h_x itself may change.
The two coordinate laws still share vacancy mass at
least 1-q, so the total same-record discrepancy is at
most q. Otherwise the mark is common. For two ordinary
probabilities mu,nu and one common 0<=h<=1,
normalizing delta_0+z h mu and delta_0+z h nu changes
their TV distance by at most 2z times ||mu-nu||_TV.
This follows by adding and subtracting one normalized
submeasure; the unnormalized difference has L1 norm
at most 2z||mu-nu||_TV and both total masses are at least
one. Consequently the safe common bound is

\[
\boxed{
b_x\le
q\,\mathbf1_{\{\Gamma_x\cap B\ne\varnothing\}}
+2z_*\sum_{i\in F_x}\sum_{j\in B}\mathsf J(i,j).
}
\tag{BSN41}
\]

The second term is harmlessly retained even when the
first applies. This bound uses original ordinary-pair
boundary influence; it does not apply DSS directly to
the nonlinear law.

The weighted boundary sum has a volume-free estimate.
For every admissible coarse weight w, Gamma_x containing
i implies ||x-o(i)||_infinity<=1, and
||o(i)-o(j)||_infinity<=1+||i-j||_infinity/m.
The at-most-eight support multiplicity and the symmetric
ordinary envelope therefore give

\[
\begin{gathered}
\sum_xw(x)\mathbf1_{\{\Gamma_x\cap B\ne\varnothing\}}
\le8e^\alpha\sum_{j\in B}w(o(j)),\\
\sum_xw(x)\sum_{i\in F_x}\mathsf J(i,j)
\le8e^{2\alpha}\mathcal J_\alpha\,w(o(j)),\\
\boxed{
\sum_xw(x)b_x\le
A_\alpha\sum_{j\in B}w(o(j)),\qquad
A_\alpha=8\left[qe^\alpha
+2z_*e^{2\alpha}\mathcal J_\alpha\right].}
\end{gathered}
\tag{BSN42}
\]

For the middle line, the remaining weighted column of
J is bounded by mathcal J_alpha: a neighbor k of j
costs exp(alpha/m), and the R distance shells sum to
at most chi/[1-rho exp(alpha/m)]. All these estimates
allow arbitrary additional common raw pins near the
target and arbitrary holes in D.

### 10.3 Complete-output disagreement-set mixing

Given the coupled marked families, first change the
inside raw pins with the boundary xi fixed. Keep common
coordinate pins, remove the other first-family pins,
and add the other second-family pins. As in Section 9,
unions of overlapping pins are paid by overcounting
their disagreeing coordinate supports. Next change
xi to xi' with the second inside pins fixed. Every
intermediate decoder is an ordinary pair law, including
the intermediate inside marks that need not satisfy
the first boundary's nonlinear flags.

For F subset D, apply BSN39--BSN42 with
w_F(x)=sum_(i in F)exp(-alpha||x-o(i)||_infinity).
The inside-mark decoder cost is at most
2 C_spin,alpha sum_x w_F(x) Pr(Y_x differs from Y'_x).
The final ordinary boundary change costs at most
sum_(i in F,j in B)J(i,j). Thus the actual nonlinear
finite-volume kernels obey

\[
\boxed{
\begin{aligned}
\|K_{D,a}^{\tau,\xi}|_F-K_{D,a}^{\tau,\xi'}|_F\|_{\rm TV}
&\le
\frac{2C_{\rm spin,\alpha}A_\alpha}
     {1-\kappa_{\rm site}}
\sum_{i\in F}\sum_{j\in B}
 e^{-\alpha\|o(i)-o(j)\|_\infty}\\
&\quad+\sum_{i\in F}\sum_{j\in B}\mathsf J(i,j).
\end{aligned}}
\tag{BSN43}
\]

The right side may be capped by one. It depends on the
changed boundary subset B, not on the full boundary
area or the volume of D. This is a complete-target
strong spatial mixing bound on arbitrary induced
separator domains.

For a shell form, suppose
dist_infinity(o(F),o(B))>=k>=1. Each ownership cell
contains w_n=3n^2+3n+1<=6n^2 separator sites.
Raw sites whose ownership cells differ by at least k
are at raw sup-norm distance at least m(k-1)+1.
The ordinary row tail then yields

\[
\boxed{
\begin{aligned}
\|K_{D,a}^{\tau,\xi}|_F-K_{D,a}^{\tau,\xi'}|_F\|_{\rm TV}
\le |F|\bigg[
\frac{2C_{\rm spin,\alpha}A_\alpha w_n}
     {1-\kappa_{\rm site}}\mathcal T_\alpha(k-1)
+\beta_c\Delta\chi\,\rho^{m(k-1)}
\bigg].
\end{aligned}}
\tag{BSN44}
\]

At fixed n this tends exponentially to zero, up to its
explicit polynomial shell count. The constants are
uniform in tau, the common real fields, the boundary
assignments, the induced domain, and the permitted
coefficient pattern.

Apply BSN44 in growing ownership boxes. Every two raw
boundary approximations have the same limiting finite
output. Alternatively, any DLR state's local output is
a mixture of these boundary kernels and satisfies the
same uniform comparison. The canonical factor limit
already constructed in Section 9 is a DLR state.
It follows that

\[
\boxed{
\text{Under BSN37, the fixed-tau nonlinear hidden
separator DLR kernel is unique.}
}
\tag{BSN45}
\]

The result also remains valid with arbitrary additional
common raw pins, using the corresponding induced free
domain and the same envelope. This is a conclusion
only for the one-site finite-amplitude regime. The
mixed order-one-positive shape condition BSN9 alone
has not been assigned this boundary theorem.

## 11. Scope and the remaining hard problem

The new window permits dense signed factors: no spatial
sparsity of their centers and no component-size cutoff is
imposed. The locality estimates concern their actual
normalized spin law at each fixed retained record. All
finite pressure identities include every nonlinear term.

There are two separate hypotheses. The mixed activity
criterion proves canonical locality; the BSI real chart
condition supplies the additional rare signed interval
and vanishing action norm. A source changing the original
bad probabilities must pay for its own chart. The arbitrary-
field scope of the original pair envelope alone does not
supply that source chart.

The one-site criterion separately proves arbitrary-boundary
strong spatial mixing and hidden-kernel uniqueness without
using rarity. Its output or pressure norm is rarity-small
only when the additional BSI chart is supplied.

For large negative V the complementary good activity ceases
to be small, and the present criteria fail. At V=infinity
the prefactor and complementary fugacity in BSN3 cannot
be separately used as finite quantities. Neither the
constant cancellation nor BSI's hard denominator lower
bound repairs this failed contraction. The hard canonical
connected action remains open; BSL's surface pressure
theorem still applies in its stated hard regime.

## Source and derivation record

- [BPG](balaban-core-propagation.md), BPG5--BPG29:
  ordinary raw-core cross-ratios, target-activity influence,
  all-shape column comparison and finite factor truncation.
- [BNK](balaban-nonlinear-kernel.md), BNK8--BNK19:
  complete raw-pin decoder, canonical factor-exhaustion
  construction and finite patch replacement.
- [BSI](balaban-signed-insertion.md), BSI9--BSI16:
  actual mixed signed bad probability and saturated real
  negative-insertion cost.
- [BAG](balaban-amplitude-geometry.md):
  the earlier n^(-1) rarity-free nonlinear amplitude window.
- [BSL](balaban-suppression-locality.md):
  separate hard surface-pressure theorem and the distinction
  between canonical locality and arbitrary-boundary uniqueness.

The mixed k_+/k_- submass, finite complementary window,
exact signed cancellation before clipping, rarity-small
signed action, overlapping one-cell representation, and
normalized-occupation column criterion are derived here.
The common inside-mark extension, changed-boundary forcing,
induced-domain strong spatial mixing, and one-site-regime
DLR uniqueness are also proved above.
No complex analyticity or original critical scaling-limit
conclusion is inferred from these real couplings.
