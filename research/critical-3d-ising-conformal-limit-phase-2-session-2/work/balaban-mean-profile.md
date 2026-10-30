# Homogeneous far fields pay the old mean-profile budget

Date: 2026-10-30 (UTC). New derivation after the e452aaf batch.
The complete unit ENTRY and root guide were read. The original
zero-source chart, scores and retained flags are unchanged.
This note closes the mean-profile and exceptional-path estimates
for a specified family of actual changed laws: homogeneous magnetic
fields, including their infinite-volume thermodynamic limits. It
does not close arbitrary far nonlinear reweighting.

## 1. What is new

The Gaussian edge-flow estimate is available with a homogeneous
magnetic field because that field is absorbed into the identical
single-site measure in the original reflection-positive model.
Its constant does not depend on the field. This is a different
use of the public Gaussian-domination input from comparing a
finite source tilt with a global pressure budget.

Consequently the old zero-source score has a joint exponential
moment under the actual homogeneous-field law, at a cost of only
2|h|n^3 per target cell. This gives a direct exceptional-path bound
on arbitrary finite cell sets. It has no total far-source-volume
factor, no thin-cylinder restriction and no inverse critical
magnetization modulus.

There is also an exact answer to BTU's boundary-profile question
for these same changed exteriors. On a finite raw region Omega,
the original zero-interior-source mean profile has exponential
moment at most exp(2|h||Omega|) times its original Gaussian-flow
bound. Thus on a fixed coarse buffer its cost is bounded per
target cell whenever |h|m^3 is bounded. No exterior is replaced
by the original zero-field exterior.

The complete marked activities below remain joint positive
submeasures of the actual law. Their estimates do not imply
factorization or a signed connected logarithm for the full
changed critical state.

## 2. A field-independent Gaussian-flow input

Let beta=beta_c. On a periodic cubic torus Lambda_L whose side
is an even reflection-compatible length, let
\[
 \mu_{L,h}(\sigma)
 =Z_{L,h}^{-1}
   \exp\!\left\{\beta\sum_{\{u,v\}}\sigma_u\sigma_v
                       +h\sum_{u\in\Lambda_L}\sigma_u\right\},
 \qquad h\in\mathbb R.
 \tag{BMP1}
\]
All physical bonds, spin values and the inverse temperature are
the original ones. The field is dimensionless, so its coefficient
is h rather than beta h.

Write
rho_h(d sigma)=e^{h sigma}
(delta_{-1}+delta_{+1})(d sigma). Apart from a configuration-
independent constant, BMP1 is the difference-square interaction
\[
 \prod_u\rho_h(d\sigma_u)\,
 \exp\!\left\{-\frac{\beta}{2}
              \sum_{\{u,v\}}(\sigma_u-\sigma_v)^2\right\}.
 \tag{BMP2}
\]
The measure rho_h is positive, identical at all sites, and has
every Gaussian moment. It need not be even.

Fröhlich--Simon--Spencer, Section 2, Theorem 2.1, permits this
single-site measure. The paper's general measure setup explicitly
includes a constant magnetic tilt of a sphere measure; neither
rotation invariance nor an even single-site measure is required
for this bound. Its reflection/chessboard argument acts on the
spatial copies of the measure, and those copies remain identical
in BMP2.

More explicitly, its Gaussian domination says that a real site
shift v cannot increase
\[
 Z_{L,h}(v)
 =\int\prod_u\rho_h(d\sigma_u)
 \exp\!\left\{-\frac{\beta}{2}
       \sum_{\{u,v\}}[(\sigma_u-v_u)-(\sigma_v-v_v)]^2\right\}.
\]
An additive constant in v changes no bond; the constant-shift
partition function equals Z_{L,h}(0). The usual finite reflection
comparison therefore gives Z_{L,h}(v)<=Z_{L,h}(0), with h unchanged
on both sides.

Orient each undirected edge once. Expanding the square and
projecting a real edge flow j onto gradient flows yields
\[
 \boxed{\quad
 \mu_{L,h}\exp\!\left\{
          \sum_{e=(u,v)}j_e(\sigma_v-\sigma_u)\right\}
 \le
 \exp\!\left\{\frac1{2\beta}\sum_e j_e^2\right\}.
 \quad}
 \tag{BMP3}
\]
For the projection step, choose v so that beta grad v has the
same divergence as j. The linear spin functional is unchanged,
and the squared norm of beta grad v is no larger than that of j.
This also explains why the estimate does not control a spatially
constant magnetization source: such a source is not the
divergence of an edge flow.

For each fixed h, choose any subsequential local weak limit of
these periodic laws and call it mu_h. Every finitely supported
flow satisfies BMP3 in that limit. All finite quantities below
are functions of finitely many spins, so the same passage applies.
At h=0, the inherited critical uniqueness identifies this state
with the precise original free state mu. No uniqueness claim for
an arbitrary inhomogeneous-field Gibbs specification is needed.
The estimates are uniform over the selected periodic limits.

The field-independence is specific to a homogeneous field. A
spatially varying field would change the site measures separately
and need not be preserved by the reflection comparison. Nor is a
general factor exp(F_x b_x) an identical single-site measure.

## 3. The original detail vector under the changed law

Keep n=2^N, m=n+1, and one original zero-source chart J,p,s,K.
For a finite family I in one of the original 64 flow colors,
write its normalized complete detail vector as
\[
 Y_{x,jk}=\tau_J^{-1/2}2^{-sj}Z_{x,jk},\qquad
 Z_{x,jk}=n^{-1/2}q_{x,jk}\cdot B_x,\qquad
 \tau_J=C_\tau2^{-(2s-1)J},\quad s>\tfrac12.
 \tag{BMP4}
\]
The range j>=J is the original finite face-detail range. Let
H_x=sum_{j,k}Y_{x,jk}^2.

BE17--BE19 supplied an edge flow for each coefficient in BMP4.
At a fixed cell the normalized flow Gram matrix has operator norm
at most one and trace at most one. The enlarged supports for
different cells of one flow color are disjoint. Thus the joint
Gram matrix A_I has
\[
 A_I\succeq0,\qquad \|A_I\|_{\rm op}\le1,\qquad
 \operatorname{Tr}A_I\le|I|.
\]
This is a deterministic property of the same flows; it does not
change when the probability law changes from mu to mu_h.

Apply BMP3 to the linear combination of those flows with independent
standard Gaussian coefficients. The elementary Gaussian integral
and -log(1-2t a)<=-a log(1-2t), for 0<=a<=1, give
\[
 \boxed{\quad
 \mu_h e^{t\sum_{x\in I}H_x}
 \le\det(I-2tA_I)^{-1/2}
 \le(1-2t)^{-|I|/2},\qquad 0\le t<\tfrac12 .
 \quad}
 \tag{BMP5}
\]
There is no pressure normalizer A_X in BMP5. The homogeneous field
can occupy the whole infinite lattice.

## 4. The old zero-source score still has a local field cost

Let S be the ordinary separator record and tau the original
open-cell interior spins. The score is still the old function
\[
 \widetilde V_x(S)=K_{x,0}^{S}(H_x),\qquad
 b_x(S)={\bf1}\{\widetilde V_x(S)>K\}.
 \tag{BMP6}
\]
Here K_{x,0}^{S} is the exact original zero-field interior kernel.
The flag is not recomputed with h. Under mu_h, the actual interior
kernel K_{x,h}^{S} has the exact density
\[
 \frac{dK_{x,h}^{S}}{dK_{x,0}^{S}}(\sigma_{Q_x})
 =\frac{\exp(h\sum_{i\in Q_x}\sigma_i)}
        {K_{x,0}^{S}\exp(h\sum_{i\in Q_x}\sigma_i)}.
 \tag{BMP7}
\]
Both this density and its reciprocal are at most exp(2|h|n^3).
This is a complete-measure comparison, not a covariance statement.

For the family I, the conditional cell kernels are a product.
Conditional Jensen followed by the density comparison gives
\[
 \begin{split}
 \exp\!\left(t\sum_{x\in I}\widetilde V_x(S)\right)
 &\le\left(\bigotimes_{x\in I}K_{x,0}^{S}\right)
                              e^{t\sum_{x\in I}H_x}\\
 &\le e^{2|h|n^3|I|}
       \left(\bigotimes_{x\in I}K_{x,h}^{S}\right)
                              e^{t\sum_{x\in I}H_x}.
 \end{split}
 \tag{BMP8}
\]
Integrate over the actual separator marginal of mu_h, then use
BMP5. The result is
\[
 \boxed{\quad
 \mu_h\exp\!\left(t\sum_{x\in I}\widetilde V_x\right)
 \le
 \left[e^{2|h|n^3}(1-2t)^{-1/2}\right]^{|I|},
 \qquad 0\le t<\tfrac12.
 \quad}
 \tag{BMP9}
\]
The factor is linear in the target count. In particular no large
factor is inserted inside t by comparing conditional means
pointwise. The comparison is made after Jensen, at the level of
the full conditional exponential.

For later use choose t=1/4 and set
\[
 q_b(h)=\sqrt2\,\exp\{2|h|n^3-K/4\}.
 \tag{BMP10}
\]
Then mu_h(b_I=1)<=q_b(h)^{|I|} for every one-flow-color family.
If q_b(h)<1, choosing a largest flow color gives, for every finite
cell family Lambda,
\[
 \mu_h(b_\Lambda=1)\le q_b(h)^{|\Lambda|/64}.
 \tag{BMP11}
\]
Neither straightness nor bounded transverse width is required.
All constants refer to the unchanged score and threshold.

## 5. The old retained chart under the actual homogeneous-field law

Use exactly BPC's zero-source local risk and retained flag:
\[
 \ell_x(\tau)=K_{D_x,0}^{\tau,{\rm free}}(b_x=1),\qquad
 c_x(\tau)={\bf1}\{\ell_x(\tau)>\delta\},\qquad
 D_x=N_r^\infty(\{x\}).
 \tag{BMP12}
\]
The actual separator kernel conditional on tau under mu_h is
the ordinary massive pair kernel K_h^tau. Its source h merely
adds a real site field. The inherited mass and relative output
estimates hold uniformly in such fields.

Let w_n=3n^2+3n+1 and
v_{n,r}=w_n(2r+1)^3, an upper bound on the number of separator
spins in the local risk patch. Write
\[
 s_{n,r}=\epsilon_n+\eta_{n,r},\qquad
 \epsilon_n=432\beta^2\chi n^2\rho^{m-2},\qquad
 \eta_{n,r}=432\beta^2\chi n^2\rho^{mr-2},
 \quad \chi=105,\quad\rho=2895/2956,
\]
and define
\[
 a_{h,n,r}=s_{n,r}+2|h|v_{n,r}.
 \tag{BMP13}
\]
The zero- and h-field free patch laws have complete density ratios
bounded by exp(2|h|v_{n,r}). Apply the same ordinary relative
localization as BPC6 and the same separated-output factorization
as BPC7, now to K_h^tau. For every one-parity-color family I,
\[
 e^{-a_{h,n,r}|I|}\prod_{x\in I}\ell_x(\tau)
 \le K_h^\tau(b_I=1)
 \le e^{a_{h,n,r}|I|}\prod_{x\in I}\ell_x(\tau).
 \tag{BMP14}
\]
No hard posterior receives a DSS inequality. BMP14 is proved in
the ordinary separator first; the product of flags appears only
as its output event.

Every original flow color lies within one parity color. Let
nu_{int,h} be the actual interior marginal of mu_h. On the event
c_I=1, the product in BMP14 exceeds delta^{|I|}. Integrate the
lower bound over that event, then enlarge its separator event:
\[
 \nu_{{\rm int},h}(c_I=1)
 \le[\delta^{-1}e^{a_{h,n,r}}q_b(h)]^{|I|}.
 \tag{BMP15}
\]
This retains the true strong interior marginal. Set
\[
 q_c(h)=\delta^{-1}e^{a_{h,n,r}}q_b(h),\qquad
 q_g(h)=\delta e^{a_{h,n,r}}.
 \tag{BMP16}
\]
The upper side of BMP14 also gives
K_h^tau(b_I=1)<=q_g(h)^{|I|} whenever c_x(tau)=0 for x in I.
These bounds hold for every subset of one flow color.

Consequently, if q_c(h)<1 and q_g(h)<1, the same positive
generating-polynomial argument as BPC20--BPC21 pays the composite
old exceptional flag d_x=c_x vee b_x:
\[
 \begin{split}
 \mu_h(d_I=1)
 &\le[q_g(h)+(1-q_g(h))q_c(h)]^{|I|},\\
 \boxed{\quad
 \mu_h(d_\Lambda=1)\le Q_h^{|\Lambda|},\qquad
 Q_h=[q_g(h)+(1-q_g(h))q_c(h)]^{1/64}.
 \quad}
 \end{split}
 \tag{BMP17}
\]
For the first line condition on tau. The only required bad b
flags are those where c=0; apply BMP14 on that subset, then
expand q_g^{-sum c} into its positive factorial moments.
Finally choose a largest flow color in Lambda. This proves the
second line for arbitrary finite shapes in the actual joint law.

Take the original balanced
delta=exp[-K/1024+(log2)/256]. At fixed r, if K tends to infinity
and |h|n^3=o(K), then a_{h,n,r}=o(K), q_c and q_g both tend to zero.
If |h|m^3 remains bounded, the sharper asymptotic is
\[
 -\log Q_h=K/65536+O(1)+o(1)
 \tag{BMP18}
\]
at K=kappa log n, fixed r and n tending to infinity. The constant
term contains the fixed chart constants; q_c is exponentially
smaller than q_g in K. More generally q_g determines the leading
rate provided |h|v_{n,r}=o(K) and q_c=o(q_g).

## 6. Complete positive components, with their exact normalization

For a finite connected family C, let 0<=H_C<=1 be any common
selection, including halo and maximality requirements. Let
M_C(sigma,dt) be any positive output kernel with mass at most one,
including the complete raw outputs, retained labels and sourced
interior reconstruction. Define the actual joint submeasure
\[
 {\mathsf B}_{C,h}(dt)
 =\mu_h\!\left[
        \prod_{x\in C}d_x\,H_C(\sigma)M_C(\sigma,dt)\right].
 \tag{BMP19}
\]
Its mass is at most Q_h^{|C|}. The same assertion applies jointly
to disjoint components inside one mu_h expectation: replace C by
their union in BMP17, without multiplying their laws.

On the 26-neighbor coarse graph, the connected-set count is at
most 676^{k-1} at size k through a root. Thus
\[
 \sum_{\substack{C\ni0\\C\ {\rm connected}}}
 e^{\alpha|C|}\|{\mathsf B}_{C,h}\|_{\rm TV}
 \le\frac{t_h}{1-676t_h},
 \qquad t_h=e^\alpha Q_h,\quad676t_h<1.
 \tag{BMP20}
\]
The mass uses the true homogeneous-field normalization; the
conditional output kernel is not changed to a zero-source kernel.
BMP20 controls complete positive activities, not their connected
logarithms or an arbitrary independently normalized hard halo.

## 7. Direct payment of BTU's original boundary mean profile

Let Omega be any finite raw domain containing every target
interior Q_x and its adjacent separator faces for x in I. Let
Pi_h be the actual exterior marginal of mu_h. Keep the original
zero-interior-source profile from BTU17:
\[
 {\cal M}_{\Omega,I}(\xi)
 =\left\|\gamma_\Omega^{\xi,0}Y_I\right\|_2^2.
 \tag{BMP21}
\]
The original conditional kernel gamma^{xi,0} remains in this
definition even though the ambient law is mu_h. Jensen and the
ordinary field-density comparison on the single domain Omega give
\[
 \begin{split}
 e^{t{\cal M}_{\Omega,I}(\xi)}
 &\le\gamma_\Omega^{\xi,0}e^{t\|Y_I\|^2}\\
 &\le e^{2|h||\Omega|}
                 \gamma_\Omega^{\xi,h}e^{t\|Y_I\|^2}.
 \end{split}
\]
Integrating over Pi_h uses its exact DLR kernel gamma^{xi,h}.
BMP5 therefore proves
\[
 \boxed{\quad
 \log\int e^{t{\cal M}_{\Omega,I}}d\Pi_h
 \le2|h||\Omega|-\tfrac12|I|\log(1-2t),
 \qquad0\le t<\tfrac12 .
 \quad}
 \tag{BMP22}
\]
This is an actual changed-exterior bound, not the replacement
Pi_h=Pi_0 and not a worst-boundary claim. It bypasses the
profile-law Renyi divergence criterion of BTU25; that divergence
itself need not be small.

For Omega=C_{N_R(I)}, its raw volume is at most
m^3(2R+1)^3|I|. Hence BTU21's input, at 0<lambda<1/4, is paid by
\[
 \log\int e^{2\lambda{\cal M}_{\Omega,I}}d\Pi_h
 \le B_{h,R,\lambda}|I|,\qquad
 B_{h,R,\lambda}
 =2|h|m^3(2R+1)^3-\tfrac12\log(1-4\lambda).
 \tag{BMP23}
\]
If |h|m^3 is bounded, this is the sought constant per-cell
profile budget. When a straight tube and BTU's operator condition
are being used, it can be inserted directly into BTU21--BTU22.
For the homogeneous-field law alone, BMP9--BMP17 already give
stronger arbitrary-shape conclusions without the tube calculation.

A finite additional real energy V is also allowed with its
explicit oscillation cost. For
mu_{h,V}=e^V mu_h/mu_h(e^V), put
B_V=sup V-inf V<infinity. Then
\[
 \begin{split}
 \mu_{h,V}(d_\Lambda=1)&\le e^{B_V}Q_h^{|\Lambda|},\\
 \log\int e^{t{\cal M}_{\Omega,I}}d\Pi_{h,V}
 &\le B_V+2|h||\Omega|
                         -\tfrac12|I|\log(1-2t).
 \end{split}
 \tag{BMP24}
\]
The exterior in the second line is the actual marginal of the
fully tilted law. This consequence follows from its global exact
density ratio; it does not remove B_V. A finite inhomogeneous
field deviation v_i from h has B_V<=2 sum_i|v_i|. A family of
local deviations or nonlinear insertions with total oscillation
O(|I|) therefore retains a per-target budget, wherever supported.
An arbitrarily large far nonlinear volume is not covered by this
observation.

## 8. Physical schedules and scope

For the existing logarithmic threshold K_n=kappa log n+O(1),
fixed r and R, and any homogeneous field family satisfying
|h_n|m^3=O(1), BMP17 pays arbitrary original composite paths and
BMP20 pays their rooted connected sum for all sufficiently large
n. The low-resolution source approximation remains that of the
same fixed zero-source chart; its error is not altered by
redefining the flags.

For a homogeneous physical field
h_a=H a^{3-Delta_phi}, 1/2<Delta_phi<1, and
n_a comparable to a^{-zeta}, one has
\[
 |h_a|m_a^3=O(a^{3-\Delta_\phi-3\zeta})\longrightarrow0
 \quad\hbox{if}\quad3-\Delta_\phi-3\zeta>0.
 \tag{BMP25}
\]
Thus the far homogeneous-field component has no total-volume
penalty on the same mesoscopic window previously used for local
physical source costs. This statement does not say that a general
Schwartz test source is homogeneous; such spatial variation still
requires a separate comparison or propagation argument.

The new closure is restricted but exact: the original mean-profile
budget and old retained/composite flags are controlled under a
genuine infinite-volume magnetic perturbation. No quantitative
critical one-arm upper bound, arbitrary-boundary high-detail
smoothness estimate, or full-law uniqueness of a changed critical
interaction has been supplied.

Far bounded nonlinear factors can change the single-site and
spatial reflection structure. Their actual exterior mean-profile
budget remains open. The same applies to an unrestricted
inhomogeneous source with no paid deviation budget. These are the
remaining interfaces to the general exceptional-region
integration problem.

## Sources and derivation record

* Fröhlich, Simon and Spencer,
  [Infrared bounds, phase transitions and continuous symmetry
  breaking (1976)](https://math.caltech.edu/SimonPapers/65.pdf),
  Section 2, Theorem 2.1 and its general single-site measure setup.
  The use of a homogeneous magnetic tilt is within that setup.
  The primary paper was opened during this continuation; its
  general measure example and approximation argument were checked.
* [conditional-fluctuation.md](conditional-fluctuation.md), CF13:
  the original edge-flow normalization and identification of the
  zero-field periodic limit with the prescribed critical state.
* [balaban-exceptional-response.md](balaban-exceptional-response.md),
  BE17--BE19: the deterministic detail-flow Gram construction and
  the 64 support colors.
* [balaban-posterior-chart.md](balaban-posterior-chart.md), BPC5--BPC7
  and BPC20--BPC21: the unchanged zero-source local risk, ordinary
  uniform-field separator comparisons and positive polynomial
  combination of retained and hidden flags.
* [balaban-tube-response.md](balaban-tube-response.md), BTU17--BTU25:
  the original mean profile, its actual exterior marginal and the
  previously unpaid changed-law profile budget.

BMP8--BMP25 are the new local-field transfer, actual-law component
bounds and boundary-profile payment derived here. They are
author derivations, not an independent review of the inherited
mass certificate or a proof of the original conformal-limit
proposition.

