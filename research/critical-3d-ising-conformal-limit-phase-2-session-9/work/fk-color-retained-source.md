# FK colors in the retained mean-source stress equation

Date: 2026-10-28 (America/Los_Angeles). Tenth exploration batch,
starting from `main@0b0279a3e709174b94e363dde490f7096df736fb`.
Preceding own-unit publication:
`b2c4eaf1beab10d122b1e41e585ef6ad4ede2864`.
The complete entry and repository guide were reread. These are
author-level exploratory derivations, without independent review,
formal certification, or a priority claim.

**Eleventh-batch continuation.** [The current-dipole reduction](stress-vector-current-dipole.md)
provides an exact original rooted-current mark, a paid growing
source-collision collar, and an explicit three-difference representative
after averaging the two original-source parity identities.
[The two-source current formula](two-source-current-stress.md) instead
combines the full tensor before estimating its conditional colors and
evaluates the literal endpoint collisions. These are alternative
interfaces to CB25; neither supplies its remaining signed estimate.

## 1. The source interface is now paid

The preceding [FK-color reduction][VC] removes the fifth color of
the actual enhanced stress vector against original linear magnetic
sources. The [retained-source theorem][DS] gives a different useful
formulation with nonlinear mean source $Y_a=K_I X_a$. A color
projection onto spins or retained spins need not be local, so those
two source formulations were not previously identified.

This note pays that identification. Two local degree-$q$ color
records can correlate only when $q$ distinct physical FK clusters
join their supports. Complete-cluster deletion gives a product of
original two-point functions for this event. The resulting $L^2$
bound is logarithmic at color three and summable at colors five
and above. Combined with an exact conditional-source fluctuation
estimate, it transfers their **enhanced** responses to $Y_a$.

For a general first-color record that argument is insufficient.
For the actual stress vector, its exact contact/linear-spin identity
supplies a separate bridge for the whole record. Subtracting the
already transferred higher colors pays its first-color projection
too. Every actual color sector can therefore be placed in one
retained mean-source equation. The fifth vanishes there, the third
retains its susceptibility budget, and the first and retained tensor
still require the signed stress estimate.

## 2. Original joint law and fair-color projections

Let $\mathbb P_0$ be the original zero-field Edwards--Sokal law of
the prescribed critical free hard-spin model. Its spin marginal is
$\mu$. Given the physical bonds $\omega$, write
$\sigma_x=\varepsilon_{C(x)}$, with independent fair cluster colors.
For a fixed local spin record $F$, its degree-$q$ color projection is

\[
F_x^{[q]}=\sum_{\substack{\mathcal C\subset\mathcal C(\omega)\\
                         |\mathcal C|=q}}
       f_x(\mathcal C;\omega)\prod_{C\in\mathcal C}\varepsilon_C.
\tag{CB1}
\]

Only clusters meeting the fixed support of $F_x$ occur. Coefficients
are bounded functions of its induced cluster partition; they may
depend on distant bonds through connectivity. Every local spin
record has a finite Walsh expansion, so the number of possible
terms and the sum of their coefficient magnitudes are bounded by
a constant depending only on $F$.

These are orthogonal projections in the full joint $L^2$ space:

\[
\mathbb E_0[F_x^{[q]}H_y^{[r]}]=0\quad(q\ne r).
\tag{CB2}
\]

The identity follows first conditionally on the complete bond record.
No independence of the local partitions at $x$ and $y$ is asserted.
For odd $F$ only odd color degrees occur, and every positive-degree
projection has zero mean.

Fix $I$ and $J=I^c$ as before, $K=\mu[\,\cdot\mid\sigma_J]$ and
$\nu=\mu|_J$. Define the actual retained projection

\[
\overline F_x^{[q]}(\eta)=
           \mathbb E_0[F_x^{[q]}\mid\sigma_J=\eta].
\tag{CB3}
\]

This is a bounded retained function, but it is not claimed local,
quasilocal, or a color projection intrinsic to the decimated law.
The complete sum satisfies
$\sum_q\overline F_x^{[q]}=KF_x$ exactly.

## 3. Distinct physical clusters give a product bound

For pairs $(u_i,v_i)$, $1\le i\le q$, let $\mathcal D$ be the event
that $u_i$ is connected to $v_i$ for every $i$ and that their $q$
clusters are distinct. Then

\[
\boxed{\quad
\mathbb P_0(\mathcal D)
\le\prod_{i=1}^q G(u_i,v_i),\qquad
G(u,v)=\mu(\sigma_u\sigma_v).
\quad}
\tag{CB4}
\]

Here is the finite free-graph proof. Reveal the entire physical
cluster of $u_1$, including its closed edge boundary. On $\mathcal D$
it contains $v_1$ and excludes every other specified endpoint.
Conditional on this revealed cluster, the remaining bond law is
free FK on the induced complement. Apply the same argument
recursively to the remaining pairs. Free-domain monotonicity
bounds each remaining connection probability by the corresponding
one in the original graph. Averaging the first cluster leaves
precisely its connection probability $G(u_1,v_1)$. This proves
CB4 by induction.

The distinctness restriction is enforced before the domain
comparison; it is not treated as an increasing event. No FK BK
inequality is used. Coincident endpoints within a pair have
$G(u_i,u_i)=1$ and cause no change. Coincidences incompatible
with distinct clusters make the event empty. Free-box exhaustion
passes the bound to the original infinite-volume joint law; the
cluster connections and eventual mergers are determined by
finite paths under the increasing free FK coupling.

If a degree-$q$ color set contributes to both $F_x^{[q]}$ and
$H_y^{[q]}$, each of its clusters meets both finite supports.
Choose a representative from each support and enumerate the finite
possible matchings. CB4 therefore gives

\[
\left|\mathbb E_0[F_x^{[q]}H_y^{[q]}]\right|
\le C_{F,H,q}
\sum_{\substack{u_1,\ldots,u_q\in\operatorname{supp}F_x\\
                 v_1,\ldots,v_q\in\operatorname{supp}H_y}}
                  \prod_{i=1}^qG(u_i,v_i).
\tag{CB5}
\]

Repeated enumerations only enlarge the constant. The already adopted
original critical infrared estimate $G(u,v)\le C/(1+|u-v|)$,
with finite support shifts absorbed, implies

\[
\left|\mathbb E_0[F_x^{[q]}H_y^{[q]}]\right|
\le\frac{C_{F,H,q}}{(1+|x-y|)^q}.
\tag{CB6}
\]

These are bounds on original joint-law color records, including
their nonlocal bond dependence. Conditioning on the whole retained
configuration is not used to prove an infrared inequality.

## 4. A logarithmic third-color norm and summable higher colors

Let $g$ be a fixed Schwartz function and $|\eta_x|\le1$ any
deterministic mask. Put

\[
\mathcal Y_a^{[q]}(g,\eta)
=\frac{b_a}{a}\sum_x\eta_xg(ax)F_x^{[q]},\qquad
\overline{\mathcal Y}_a^{[q]}(g,\eta)
=\mathbb E_0[\mathcal Y_a^{[q]}(g,\eta)\mid\sigma_J].
\tag{CB7}
\]

For $R=a^{-1}\ge1$, summing CB6 gives

\[
\begin{split}
\|\mathcal Y_a^{[3]}\|_2
&\le C |b_a|a^{-5/2}\sqrt{\log(2+a^{-1})},\\
\|\mathcal Y_a^{[q]}\|_2
&\le C_q |b_a|a^{-5/2},\qquad q>3.
\end{split}
\tag{CB8}
\]

The same bounds hold for the retained projections by conditional
contraction. To see the borderline spatial sum explicitly, split
$|x-y|\le R$ from its complement. For $q=3$, the first part of
the convolution of $(1+|x-y|)^{-3}$ with $|g(ay)|$ is bounded by
$C\|g\|_\infty\log(2+R)$. The second is at most
$CR^{-3}\sum_y|g(ay)|\le C_g$. A final sum over $|g(ax)|$ costs
$C_gR^3$. For $q>3$ the kernel itself is summable. Masks do not
change these estimates. They are uniform on bounded Schwartz
families and all real meshes.

For comparison, orthogonal projection and the original odd-field
moment envelope give only

\[
\|\mathcal Y_a^{[1]}\|_2\le
\left\|\frac{b_a}{a}\sum_x\eta_xg(ax)F_x\right\|_2
\le C a^{-1}
\tag{CB9}
\]

under M0, for a fixed local odd $F$. That bound will not pay the
generic first-color source change below.

## 5. The exact conditional source fluctuation

Retain the common original normalization and the previously adopted
M0 consequence

\[
X_a(z)=\Phi_a(H_z)=b_a\sum_xH_z(ax)\sigma_x,\qquad
Y_a(z)=KX_a(z),\qquad |b_a|\le C_Ma^{13/6}.
\tag{CB10}
\]

Magnetic parameters range over arbitrary fixed complex compact sets.
Conditional on $J$, set

\[
D_a=X_a-Y_a=\sum_{x\in I}t_x(\sigma_x-m_x),\qquad
t_x=b_aH_z(ax),\qquad
s_a=\sum_{x\in I}|t_x|^2\le C_Kb_a^2a^{-3}.
\tag{CB11}
\]

The integrated spins are independent. Their centered exponential
series, or the bounded-variable conditional exponential estimate,
gives uniformly in the retained record

\[
|Ke^{D_a}-1|\le C_Ks_a,
\qquad K|e^{D_a}-1|^2\le C_Ks_a.
\tag{CB12}
\]

For the second assertion, expand exactly
$K|e^{D_a}-1|^2=Ke^{D_a+\overline D_a}-Ke^{D_a}
-Ke^{\overline D_a}+1$. Each centered conditional transform is
$1+O(s_a)$, uniformly on the compact source set. The nonnegative
left side is then bounded by $Cs_a$. This proof includes complex
sources and uses their conditional centering.

Since $Y_a$ is retained-measurable and conditional Jensen gives
$\nu e^{2\operatorname{Re}Y_a}\le\mu e^{2\operatorname{Re}X_a}$,
the original magnetic exponential bound proves

\[
\boxed{\quad
\|e^{X_a}-e^{Y_a}\|_{L^2(\mu)}
\le C_K |b_a|a^{-3/2}.
\quad}
\tag{CB13}
\]

No scalar pressure subtraction is needed for this particular
$L^2$ difference. Its usefulness depends on the size of the
insertion paired with it; it cannot replace DS's pressure correction
for a raw tensor of $a^{-2}$ norm.

## 6. All higher colors transfer to the nonlinear mean source

The exact retained projection CB3 and Cauchy--Schwarz give

\[
\begin{split}
&\left|\mathbb E_0[\mathcal Y_a^{[q]}e^{X_a}]
       -\nu[\overline{\mathcal Y}_a^{[q]}e^{Y_a}]\right|\\
&\hspace{25mm}\le
\|\mathcal Y_a^{[q]}\|_2\|e^{X_a}-e^{Y_a}\|_2.
\end{split}
\tag{CB14}
\]

Thus, with $\ell_a=\log(2+a^{-1})$,

\[
\boxed{\begin{split}
q=3:\quad& C_Kb_a^2a^{-4}\sqrt{\ell_a}
                     =O(a^{1/3}\sqrt{\ell_a}),\\
q\ge5:\quad& C_Kb_a^2a^{-4}=O(a^{1/3}).
\end{split}}
\tag{CB15}
\]

These rates pay the nonlocality of CB3. We have not inserted that
projection into a local-record norm or assumed that its conditional
mean-source response obeys the linear-source color inequality.
Every fixed magnetic-source derivative satisfies the same bounds
by Cauchy estimates. If $g$ depends polynomially on the finite
source parameters, the conclusion remains unchanged on their
fixed compacts.

Combining CB15 with VC11 gives the actual retained response bounds

\[
\begin{split}
\left|\nu[\overline{\mathcal Y}_a^{[3]}e^{Y_a}]\right|
&\le C_K\frac{\chi(R)}{R^2}
           +C_Ka^{1/3}\sqrt{\ell_a},\\
\left|\nu[\overline{\mathcal Y}_a^{[q]}e^{Y_a}]\right|
&\le C_K(a+a^{1/3}),\qquad q\ge5,
\quad R=a^{-1}.
\end{split}
\tag{CB16}
\]

There are only finitely many color degrees for a fixed record. The
third-color response is bounded, not proved to vanish under ordinary
M0. Target-power M0 with $\Delta_\sigma>1/2$ would make its
susceptibility term vanish, as recorded in VC.

Original color-$q$ records are exactly orthogonal to products of
fewer than $q$ linear magnetic fields. Their retained counterparts
need not be exactly orthogonal to fewer than $q$ copies of the
nonlinear $Y_a$. CB15 does prove the corresponding **asymptotic**
orthogonality for their enhanced insertions, with the displayed
error. This follows by taking the fixed derivatives at zero source.

## 7. The actual first color has an additional structural bridge

For a generic first-color record, CB9 and CB13 yield only
$C_K|b_a|a^{-5/2}$, which ordinary M0 does not make small.
The stress polynomial has more structure. Use the exact notation
of [the chain-defect reduction][VD]:

\[
U_j=-a_1V_{j,1}+c_{\beta_c}\mathcal A_j+\mathcal C_j,
\qquad
\mathcal A_j=V_{j,3}-\kappa_{\beta_c}V_{j,5},\quad
c_{\beta_c}>0.
\tag{CB17}
\]

$U_j$ is a fixed bounded retained odd local record and
$\mathcal C_j$ is its specified finite original contact sum. For
the parity-$I$ enhanced sums of these records, three estimates
apply.

First, if $\mathcal U_a=(b_a/a)\sum_Ig(ax)U_j(x)$, the odd-record
envelope gives $\|\mathcal U_a\|_2\le C a^{-1}$. Its retained
measurability and the **first**, sharper inequality in CB12 imply

\[
\left|\mu[\mathcal U_a e^{X_a}]
       -\nu[\mathcal U_a e^{Y_a}]\right|
\le C_K b_a^2a^{-4}.
\tag{CB18}
\]

Here $\nu(|\mathcal U_a|e^{\operatorname{Re}Y_a})\le Ca^{-1}$
by Holder and the original envelopes. Unlike CB14, the conditional
source fluctuation is averaged before estimating the insertion.

Second, VD21 reindexes the enhanced linear term exactly:

\[
\frac{b_a}{a}\sum_{x\in I}g(ax)V_{j,1}(x)
=-\Phi_a^I(\mathscr D_{j,a}g),
\quad
\mathscr D_{j,a}g(r)=\sum_{v\in N}
       \frac{g(r-av+ae_j)-g(r-av-ae_j)}{2a}.
\tag{CB19}
\]

The discrete derivative family has uniformly bounded Schwartz
seminorms. The ordinary masked magnetic field on the right has
bounded $L^2$, so its source change is at most
$C_K|b_a|a^{-3/2}$ by CB13. This step uses no qualitative matching
and leaves no inverse mesh factor outside a matching error.

Third, the original contact identity used in VD12 applies to both
$e^{X_a}$ and $e^{Y_a}$. For the latter, every one-site source
increment remains bounded by $C|b_a|$ times a fixed translated
Schwartz envelope. Therefore

\[
\left|\mu\!\left[
 \frac{b_a}{a}\sum_{x\in I}g(ax)\mathcal C_j(x)e^{X_a}
                       \right]\right|
+\left|\mu\!\left[
 \frac{b_a}{a}\sum_{x\in I}g(ax)\mathcal C_j(x)e^{Y_a}
                       \right]\right|
\le C_Kb_a^2a^{-4}.
\tag{CB20}
\]

Solving CB17 for $\mathcal A_j$ and combining CB18--CB20 gives

\[
\left|\mu[\mathcal Y_a^{\mathcal A}e^{X_a}]
       -\nu[K\mathcal Y_a^{\mathcal A}e^{Y_a}]\right|
\le C_K(b_a^2a^{-4}+|b_a|a^{-3/2})=O(a^{1/3}).
\tag{CB21}
\]

The full $\mathcal A_j$ has precisely colors one, three, and five.
Subtract the color-three and color-five source changes from CB21,
using CB15. The actual first color consequently obeys

\[
\boxed{\quad
\left|\mathbb E_0[\mathcal Y_a^{\mathcal A,[1]}e^{X_a}]
       -\nu[\overline{\mathcal Y}_a^{\mathcal A,[1]}e^{Y_a}]
\right|
\le C_Ka^{1/3}\sqrt{\ell_a}.
\quad}
\tag{CB22}
\]

This is a source-transfer estimate for one specified polynomial
vector, not a descendant estimate and not a generic first-color
theorem. It uses its exact retained/contact/linear-spin identity.
All fixed magnetic-source derivatives are retained throughout.

## 8. One retained equation for the remaining stress

Set $g_j=v_jH_z$ and sum CB7 over the three components of
$\mathcal A_j$, with mask $\mathbf1_I$. Denote the resulting
retained fields by $\overline{\mathcal Y}_a^{I,[q]}$. Define

\[
J_{v,H}=\left(\frac12-3a_1\right)\operatorname{div}(vH)
-\frac{\omega+\beta_c\alpha_{\rm ax}}2H\operatorname{div}v.
\tag{CB23}
\]

Keep DS's scalar conditional pressure
$c_a=\nu[\log Ke^{X_a}-Y_a]$ and its magnetic directional derivative
$c_{a,J}$. Multiplying the original stress residual by $e^{-c_a}$
does not change whether it tends to zero. DS pays the tensor
replacement by $O(a^{1/3})$, and it gives

\[
e^{-c_a}\mu[\Phi_a(J)e^{X_a}]
=\nu[(Y_a(J)+c_{a,J})e^{Y_a}]+O(b_a^2a^{-2}).
\tag{CB24}
\]

For the enhanced vector, $|c_a|\le C_Kb_a^2a^{-3}$ and its
full odd-record norm is $O(a^{-1})$. Thus adding the same pressure
factor to CB21 or CB22 costs at most $C_Kb_a^2a^{-4}$. All
individual color norms are bounded by the full norm because they
are orthogonal projections of the full enhanced field.

The original remaining gate VD28, or F9.4 in the handoff, is
therefore equivalent to

\[
\boxed{\begin{split}
&\nu\!\left[
 \left(C_a^I+c_{\beta_c}
       \big(\overline{\mathcal Y}_a^{I,[1]}
           +\overline{\mathcal Y}_a^{I,[3]}\big)\right)e^{Y_a}
                                                   \right]\\
&\qquad-\nu[(Y_a(J_{v,H_z})+c_{a,J_{v,H_z}})e^{Y_a}]
\longrightarrow0.
\end{split}}
\tag{CB25}
\]

The fifth color has now been removed in this **same retained mean
source**. The error in bringing the color sectors to that source is
$O(a^{1/3}\sqrt{\ell_a})$; the pre-existing unamplified parity
matching error in VD28 remains qualitative. Both trace-contact
amplitudes $\omega$ and $\beta_c\alpha_{\rm ax}$ are preserved.
The pressure derivative is small but has not been silently dropped.

The third term in CB25 has the bound in CB16. A susceptibility
deficit would remove it, but would not identify the first-color
descendant or control $C_a^I$. For conformal vector fields cut off
at radius $L$, the source-weighted profiles $v_LH_z$ form a bounded
Schwartz family. All color-transfer errors are consequently uniform
in $L\ge1$. The tensor retains DS's separate cutoff cost and its
stated sufficient SCT window $L=o(a^{-1/9})$; the present source
bridge does not enlarge that window.

## 9. Joint local-even sources: transfer without a high-color deletion

The companion [joint retained-stress theorem][JW] pays a centered
conditional logarithm for the larger source

\[
X_a=\Phi_a(H_z)+\sum_\beta s_\beta\mathcal E_a^{F^\beta}(h_\beta),
\qquad Y_a=KX_a,\qquad
c_a=\nu(\log Ke^{X_a}-Y_a).
\tag{CB26}
\]

The even records are fixed and local. Their source parameters stay
inside the original small Laplace neighborhood with the stated
Holder reserve. Magnetic parameters remain on arbitrary fixed
complex compacts. JW proves $c_a=O(a)$ and, with
$W_a=\log Ke^{X_a}-Y_a-c_a$, the exponentially weighted
$L^p$ estimate $W_a=O(a^2)$ at every fixed moment order.
Conditional Jensen keeps the original joint envelope for $Y_a$.

The original conditional dependency-graph source bound also gives
$K|e^{X_a-Y_a}-1|^2\le Ca$: local-even coefficients are $O(a^2)$,
so their squared sum is $O(a)$. Therefore the analogue of CB13 is
$\|e^{X_a}-e^{Y_a}\|_2\le C a^{1/2}$. Combining it with CB8, and
then inserting the scalar $e^{-c_a}$, proves

\[
\begin{split}
&\left|e^{-c_a}\mathbb E_0[\mathcal Y_a^{[q]}e^{X_a}]
       -\nu[\overline{\mathcal Y}_a^{[q]}e^{Y_a}]\right|\\
&\qquad\le
\begin{cases}
C |b_a|a^{-2}\sqrt{\ell_a}=O(a^{1/6}\sqrt{\ell_a}),&q=3,\\
C |b_a|a^{-2}=O(a^{1/6}),&q\ge5.
\end{cases}
\tag{CB27}
\]

The extra scalar-pressure error is bounded by
$Ca\|\mathcal Y_a^{[q]}\|_2$, hence is smaller than the terms
displayed in CB27. This statement uses only original-law $L^2$
covariances; it does not apply VC's positive color estimate to the
jointly tilted experiment.

The special full-vector bridge survives as well. For its retained
$\mathcal U_a$, JW's weighted $W_a$ bound gives

\[
\left|e^{-c_a}\mu[\mathcal U_ae^{X_a}]
             -\nu[\mathcal U_ae^{Y_a}]\right|
=\left|\nu[\mathcal U_ae^{Y_a}(e^{W_a}-1)]\right|
\le Ca.
\tag{CB28}
\]

The exactly reindexed CB19 field costs $O(a^{1/2})$. Each
contact in CB20 now sees a one-site source increment bounded by
$C(b_a+a^2)$ times a Schwartz envelope, under both $X_a$ and
$Y_a$. Its enhanced response is consequently at most
$C(b_a^2a^{-4}+|b_a|a^{-2})=O(a^{1/6})$. Substituting these
three estimates in CB17, then subtracting CB27, proves for the
actual first color

\[
\boxed{\quad
\left|e^{-c_a}\mathbb E_0[
               \mathcal Y_a^{\mathcal A,[1]}e^{X_a}]
       -\nu[\overline{\mathcal Y}_a^{\mathcal A,[1]}e^{Y_a}]
\right|\le C a^{1/6}\sqrt{\ell_a}.
\quad}
\tag{CB29}
\]

The scalar pressure is essential here: multiplying an enhanced
record of size $a^{-1}$ by the unremoved $O(a)$ pressure is not a
vanishing estimate. All fixed source derivatives of CB27--CB29
are paid on the prescribed domains.

The same projections can be used with JW's quadratic retained
source $Z_a=Y_a+A_{a,2}$, where $A_{a,2}=\kappa_2^K(X_a)/2$
and $P_{a,3}=\nu\kappa_3^K(X_a)/6$. Put $P_{a,2}=\nu A_{a,2}$.
The centered quadratic field has weighted $L^p$ size $O(a^2)$,
so pairing $e^{-P_{a,2}}e^{Z_a}-e^{Y_a}$ with any actual retained
color sector costs at most $Ca^2\|\overline{\mathcal Y}_a^{[q]}\|_2
\le Ca$. Also $c_a=P_{a,2}+P_{a,3}+O(a^5)$ by JW12.
It follows that, for every actual color $q=1,3,5$,

\[
\left|e^{-P_{a,3}}\mathbb E_0[
                   \mathcal Y_a^{\mathcal A,[q]}e^{X_a}]
       -\nu[\overline{\mathcal Y}_a^{\mathcal A,[q]}e^{Z_a}]
\right|\le C a^{1/6}\sqrt{\ell_a}.
\tag{CB30}
\]

The magnetic-only rate remains $O(a^{1/3}\sqrt{\ell_a})$ by
using the finer magnetic quadratic budgets in this same argument.
Thus the color projections and the full tensor may also share
JW's quadratic source action and its scalar cubic pressure.

This establishes joint-source **transfer**, not fifth-color
vanishing in the presence of thermal sources. VC's removal and
the reduced two-color gate CB25 still concern the magnetic-only
experiment. A thermal source can carry several cluster colors;
its response cannot be deleted by the original linear-magnetic
orthogonality rule. The joint formulation must retain all three
colors unless a separate response estimate is proved.

## 10. What has and has not been reduced

The proof of CB4 uses the same complete physical-cluster deletion
mechanism credited in VC to current session-7 work, specialized to
zero field and two support sets. The original infrared, M0 and
odd-field envelopes are inherited at their previously recorded
scope. The source-transfer estimates and the special first-color
combination are the new derivations.

The companion [color-charge note][VQ] shows why the spatial-vector
symmetry does not itself supply a universal per-bond source-gradient
gain: low-color cluster charges can be nonzero on explicit bond
records. That algebraic fact is compatible with CB25 and with the
possibility of signed cancellation after actual critical averaging.

No new covariance bound is claimed in an extensively tilted or
decimated law. CB3 remains potentially nonlocal. No first-color
matching rate, signed stress cancellation, virial exclusion or full
conformal limit is obtained. The advancement is that the previously
distinct linear-source color and retained-source tensor interfaces
are now joined by explicit vanishing errors.

[VC]: stress-vector-color-reduction.md
[VD]: stress-vector-chain-defect.md
[DS]: retained-source-linearization.md
[VQ]: stress-vector-color-charge.md
[JW]: joint-retained-stress-source.md
