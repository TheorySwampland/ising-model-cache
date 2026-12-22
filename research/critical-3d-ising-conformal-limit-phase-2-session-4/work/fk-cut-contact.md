# Physical FK contacts in one original current-component deletion

Date: 2026-10-29 (UTC). Continuation baseline:
`main@9d328408`. The complete own ENTRY was reread. This is an
exploratory author derivation, with no literature-priority or independent-
verification claim. Other units were read only.

## 1. Outcome

**Continuation, 2026-10-29 (UTC), baseline 0c4af499.**
[Contact overlap diagrams](contact-overlap-diagram.md), OD12--OD22,
now bound this note's actual quadratic contact budget by an explicit
diagram in the original graph. The finite Binder certificate then
needs only the retained first-contact mass and the size of that
diagram; the available critical bound still has a logarithmic loss
and does not produce a uniform Binder floor.
[Physical star decimation](current-star-decimation.md), CDS25--CDS28,
is an alternative: it retains the full thermal covariance in
KC17--KC19 and sums positive original thermal surplus after actual
complement-row loss through a fully normalized physical path.
This route does not need a separate distinct-cluster or overlap
premise, but its original-current surplus average remains unpaid.

The two-channel bound [DG][DG] weakens the entire physical cut to pay
its partition function. Its resulting certificate requires a large
susceptibility inside the induced deleted region. The present finite
comparison retains arbitrarily many cut crossings in a normalized FK
experiment instead. It also supplies a simpler lower experiment in
which every deleted vertex is used only as a connector between two
**distinct** free FK clusters of the surviving graph. This local
criterion contains no internal covariance or susceptibility of the
deleted region.

For a deterministic deleted set `C`, let `D=H minus C`, and let `a`
range over the free FK clusters of `D`. Their source masses are `m_a`.
On the prescribed nearest-neighbor lattice put `theta=tanh beta_c`,
and let `n_C(a,b)` count vertices of `C` adjacent to both clusters
`a,b`. The local contact certificate is

\[
 \mathcal K_C=
 E_{\phi_D}\sum_{a\ne b}m_am_b
       \frac{\theta^2 n_C(a,b)}{1+\theta^2 n_C(a,b)}.
 \tag{KC1}
\]

The sum is over **ordered** distinct cluster pairs. The finite theorem
is

\[
 \boxed{
 \operatorname{Var}_{\mu_H}X_D-
 \operatorname{Var}_{\mu_D}X_D\ge\mathcal K_C\ge0.}
 \tag{KC2}
\]

All weights on `D` are the original source coefficients. No vertex is
pinned, no edge outside the original graph is introduced, and no source
normalization is changed. The proof accounts for the FK probability
law through ordered heatbath conditionals; it does not omit a cut
partition function.

An explicit first-contact/overlap bound and a decomposition of the
missing contact mass are proved below. Averaging the original-state
reference term under the unchanged current law gives precisely the
scale `chi_R^2/R^3`. The estimates needed to retain a fixed fraction
of that reference and control its overlap remain open. Thus KC2 does
not itself supply fixed-time capture or a Binder floor.

## 2. Finite laws and the source

Let `H` be a finite free zero-field Ising graph with finite couplings
`J_e>=0`, and let

\[
 X=\sum_i w_i\sigma_i,\qquad w_i\ge0,
 \qquad 0<v=\mu_HX^2\le1.
 \tag{KC3}
\]

Fix a vertex set `C`, put `D=H minus C`, and define

\[
 F=X_D=\sum_{i\in D}w_i\sigma_i,\quad
 v_D=\mu_DF^2,\quad
 \delta v_C=\mu_HF^2-v_D,\quad
 J_C(t)=\log\mu_H e^{tF}-\log\mu_D e^{tF}.
 \tag{KC4}
\]

The subscript `D` always means its induced **free** graph. In
particular `mu_D` is not the original spin law conditioned on a
current event or on boundary spins. Zero-field GKS gives
`0<=delta v_C<=v<=1`.

Write

\[
 p_e=1-e^{-2J_e},\qquad
 \theta_e=\frac{p_e}{2-p_e}=\tanh J_e.
 \tag{KC5}
\]

The free FK measure on any induced graph has weight proportional to
`2^(number of clusters) product_e p_e^(omega_e)(1-p_e)^(1-omega_e)`.
Conditional independent fair signs on its clusters give the Ising
law. This is the standard Edwards--Sokal representation [ES][ES];
the finite formulas used here follow directly by summing the joint
weight

\[
 \prod_e\left[(1-p_e)\mathbf1_{\{\omega_e=0\}}+
 p_e\mathbf1_{\{\omega_e=1\}}
             \mathbf1_{\{\sigma_x=\sigma_y\}}\right]
 \tag{KC6}
\]

over either spins or bonds.

For any bond configuration, let

\[
 \Psi_F(\omega)=\sum_{K\text{ cluster of }\omega}
                  \left(\sum_{i\in K\cap D}w_i\right)^2.
 \tag{KC7}
\]

Cluster signs show that `E_phi Psi_F=Var_mu F`. The function `Psi_F`
is increasing in the bonds: merging clusters of nonnegative masses
`r,s` increases it by `2rs`. This monotonicity is why the present
comparison is restricted to nonnegative source coefficients.

## 3. A normalized comparison retaining repeated cut crossings

Independently sample the free FK configurations on `C` and `D`.
On every actual edge crossing between them, independently add a
Bernoulli bond with parameter `theta_e`. Call this product law `rho_C`.
Then

\[
 \boxed{\qquad \rho_C\preceq_{\rm st}\phi_H.\qquad}
 \tag{KC8}
\]

Here is the complete finite comparison. In the free FK measure, the
conditional open probability of an edge, given all other bonds, is
`p_e` if its endpoints are already connected, and `theta_e` otherwise.
For an internal edge under `rho_C`, the same rule uses connectivity
inside its own side only. For a cut edge under `rho_C`, the
conditional probability is the constant `theta_e`. Given two ordered
configurations, a connection inside one side in the smaller
configuration remains a full-graph connection in the larger one.
Thus every full-FK heatbath conditional is at least its product-law
counterpart. Coupling single-edge heatbath updates with the same
uniform random numbers preserves the order, starting from all bonds
closed. On the finite graph the chains converge to their respective
stationary laws. Zero-coupling edges can simply be removed. This
proves KC8.

The comparison is between **normalized** probability laws. It is
not a claim that adding independent cut bonds gives the full FK law;
the latter also changes the internal bond distributions. KC8 pays
that change in the direction needed for a lower bound.

For fixed internal FK configurations, collapse each `C` cluster to
a vertex `alpha` and each `D` cluster to a vertex `a`. The cut bonds
give an independent bipartite graph with edge probabilities

\[
 q_{\alpha a}=1-
   \prod_{e\text{ joining }\alpha\text{ to }a}(1-\theta_e).
 \tag{KC9}
\]

Different collapsed edge events depend on disjoint physical bonds,
so their independence is exact conditional on the internal clusters.
Put `m_a=sum_(i in a) w_i`. KC7--KC8 give the all-crossings bound

\[
 \boxed{
 \delta v_C\ge\mathcal L_C^{\rm all}
 :=E_{\phi_C\otimes\phi_D}
   \sum_{a\ne b}m_am_b\,\mathbf P_q(a\longleftrightarrow b).}
 \tag{KC10}
\]

The connectivity event retains arbitrary alternating paths and repeated
crossings of the physical cut. Indeed, for each sampled configuration, the
increase of `Psi_F` is exactly the sum over initially distinct
`D` clusters which become connected. Averaging gives KC10.
In particular `0<=mathcal L_C^{all}<=delta v_C<=1`.

There is a useful explicit lower bound using only two cut crossings.
For distinct `a,b`, the events that a particular `alpha` connects to
both have probabilities `q_(alpha a) q_(alpha b)` and are independent
as `alpha` varies. Therefore

\[
 \begin{split}
 \mathbf P_q(a\longleftrightarrow b)
 &\ge1-\prod_\alpha(1-q_{\alpha a}q_{\alpha b})\\
 &\ge\frac{z_{ab}}{1+z_{ab}},
 \qquad z_{ab}=\sum_\alpha q_{\alpha a}q_{\alpha b}.
 \end{split}
 \tag{KC11}
\]

The last line uses `product(1-r)<=exp(-sum r)<=1/(1+sum r)`.
Requiring `a!=b` pays the bypass exactly: a cut path whose two
ends already lie in the same free cluster produces no source
variance gain.

## 4. Singleton connectors require no covariance inside C

For a simpler lower experiment, keep all internal bonds of `C`
closed. Retain the original free FK law on `D` and the independent
cut bonds with probabilities `theta_e`. This law is itself
stochastically below `rho_C`, by coupling it with the same cut bonds.
Consequently KC10--KC11 remain lower bounds when each vertex
`x in C` is used as its own connector.

For a nearest-neighbor subgraph of the prescribed lattice, every
positive coupling is `beta_c`; set `theta=tanh beta_c`. Given the
FK clusters on `D`, put

\[
 d_a(x)=|\{u\in a:u\sim x\}|,\qquad
 q_{xa}=1-(1-\theta)^{d_a(x)},
\]
\[
 n_C(a,b)=|\{x\in C:d_a(x)>0,\ d_b(x)>0\}|.
 \tag{KC12}
\]

Two distinct cluster contacts at the same vertex use disjoint cut
edges. A specified such connector is successful with probability
`q_xa q_xb>=theta^2`; different vertices use disjoint cut edges.
It follows that

\[
 \begin{split}
 \delta v_C
 &\ge E_{\phi_D}\sum_{a\ne b}m_am_b
       \left[1-\prod_{x\in C}(1-q_{xa}q_{xb})\right]\\
 &\ge E_{\phi_D}\sum_{a\ne b}m_am_b
       [1-(1-\theta^2)^{n_C(a,b)}]\\
 &\ge E_{\phi_D}\sum_{a\ne b}m_am_b
       \frac{\theta^2 n_C(a,b)}{1+\theta^2 n_C(a,b)}
       =\mathcal K_C.
 \end{split}
 \tag{KC13}
\]

This proves KC2. All probabilities in this argument concern actual
cut edges. The comparison does not wire `C` or pin its vertices.
There is no use of `G_C`, no internal-susceptibility lower bound,
and no globally weakened cut normalizer. Many short connectors can
contribute while their repeated use of the same cluster pair is
automatically saturated.

The internal-edge deletion is only a lower experiment. KC13 does
not say that internal connections of the true deleted region are
irrelevant, nor that its full interaction pressure is exhausted by
these local contacts.

## 5. First contact and repeated-contact budgets

For the singleton expression set `z_ab=theta^2 n_C(a,b)` and define

\[
 I_C=E_{\phi_D}\sum_{a\ne b}m_am_bz_{ab},\qquad
 O_C=E_{\phi_D}\sum_{a\ne b}m_am_bz_{ab}^2.
 \tag{KC14}
\]

Both are finite in every finite experiment. The first counts
contacts with multiplicity; the second retains repeated contacts
to the same pair of clusters. Cauchy--Schwarz on the space of the
FK configuration and its ordered cluster pair gives

\[
 \boxed{\qquad
 \mathcal K_C\ge\frac{I_C^2}{I_C+O_C}.
 \qquad}
 \tag{KC15}
\]

The quotient is zero if its denominator is zero. To see the
inequality, use `z=sqrt(z/(1+z)) sqrt(z(1+z))` under the positive
measure with weight `m_a m_b`. This also explains why a large
first-contact sum alone is insufficient: its multiple counting must
be paid by `O_C`. The same argument applies to the general
two-step kernel `z_ab` of KC11, with both internal FK laws averaged.

For any probability law of `C`, including its original current law,
a second application of Cauchy--Schwarz gives

\[
 E\mathcal K_C\ge
 \frac{(E I_C)^2}{E(I_C+O_C)}.
 \tag{KC16}
\]

There is no independence assumption between `C` and its induced
free FK law in KC16. The latter is sampled conditional on the
chosen vertex set.

## 6. What prevents the first-contact lower bound?

### 6.1 An exact distinct-cluster deficit

Keep `C,D,F` fixed. Write

\[
 c_u^D=\mu_D(F\sigma_u),\quad
 \Psi=\sum_a m_a^2,\quad
 A_D(u,v)=E_{\phi_D}
       [m_{K(u)}m_{K(v)}\mathbf1_{\{u\not\leftrightarrow v\}}],
 \tag{KC17}
\]

where `K(u)` is the cluster of `u`. Conditional on the FK
configuration, independent cluster signs give

\[
 E[F^2\sigma_u\sigma_v\mid\omega]
 =\Psi\mathbf1_{\{u\leftrightarrow v\}}+
   2m_{K(u)}m_{K(v)}\mathbf1_{\{u\not\leftrightarrow v\}}.
\]

Subtracting `v_D G_D(u,v)` proves

\[
 \operatorname{Cov}_{\mu_D}(F^2,\sigma_u\sigma_v)
 =2A_D(u,v)+
   \operatorname{Cov}_{\phi_D}(\Psi,
                            \mathbf1_{\{u\leftrightarrow v\}}).
 \tag{KC18}
\]

Let
`d_D(u,v)=-kappa_(4,mu_D)(F,F,sigma_u,sigma_v)>=0`.
Nonnegativity is the standard zero-field Lebowitz inequality,
summed with the nonnegative coefficients of `F`. The elementary
fourth-cumulant expansion in KC18 yields

\[
 \boxed{
 A_D(u,v)=c_u^Dc_v^D-\frac12d_D(u,v)
 -\frac12\operatorname{Cov}_{\phi_D}
          (\Psi,\mathbf1_{\{u\leftrightarrow v\}}).}
 \tag{KC19}
\]

The last covariance is nonnegative by FK positive association
[FKG][FKG]: both `Psi` and the connection event are increasing.
The finite FK weight satisfies the FKG lattice condition because
cluster count is supermodular and the single-edge factors cancel
in that condition. Thus KC19
recovers the upper bound `A_D(u,v)<=c_u^D c_v^D`, but supplies
no reverse inequality. The two explicit nonnegative deficits are
the mixed fourth deficit and the covariance between cluster
source variance and the pre-existing connection. This proof uses
only cluster signs; no auxiliary interaction is introduced even
for differentiation.

### 6.2 The actual local contact sum

Let `N_D(x)` be the surviving physical neighbors of `x in C`, and
put

\[
 S_C=\sum_{x\in C}\sum_{\substack{u,v\in N_D(x)\\u\ne v}}A_D(u,v).
 \tag{KC20}
\]

For a fixed FK configuration and connector `x`, its contribution to
the neighbor-pair sum is
`sum_(a!=b) d_a(x)d_b(x)m_a m_b`. Its contribution to
`I_C/theta^2` is the same sum with `d_a d_b` replaced by
`1_(d_a>0,d_b>0)`. Since `sum_a d_a(x)<=6`, for two distinct
clusters with nonzero contacts one has `1<=d_a(x)d_b(x)<=9`.
Consequently

\[
 \boxed{\qquad
 \frac{\theta^2}{9}S_C\le I_C\le\theta^2 S_C.
 \qquad}
 \tag{KC21}
\]

This identifies a finite sum of local distinct-cluster contacts,
with every geometric multiplicity paid.

### 6.3 Three explicit losses relative to the original rows

Let `c_u=mu_H(X sigma_u)` be the row in the original, undeleted
finite graph, and define the reference

\[
 R_C=\sum_{x\in C}\sum_{\substack{u,v\in N_H(x)\\u\ne v}}c_uc_v.
 \tag{KC22}
\]

There are exactly three nonnegative losses:

\[
 \begin{split}
 D_C^{\rm exposure}
 &=\sum_{x\in C}
   \sum_{\substack{u,v\in N_H(x),\ u\ne v\\
                    \{u,v\}\not\subset D}}c_uc_v,\\
 D_C^{\rm row}
 &=\sum_{x\in C}
   \sum_{\substack{u,v\in N_D(x)\\u\ne v}}
                       (c_uc_v-c_u^Dc_v^D),\\
 D_C^{\rm separation}
 &=\sum_{x\in C}
   \sum_{\substack{u,v\in N_D(x)\\u\ne v}}
                       (c_u^Dc_v^D-A_D(u,v)).
 \end{split}
 \tag{KC23}
\]

The first accounts for neighbor pairs which are not both outside
the deleted set. The second is nonnegative by zero-field GKS,
including the restriction of the source coefficients. The third
is the sum of the two deficits in KC19. With
`D_C^tot=D_C^exposure+D_C^row+D_C^separation`, the identity is

\[
 \boxed{\qquad S_C=R_C-D_C^{\rm tot}.\qquad}
 \tag{KC24}
\]

Finite energy supplies the successful-connector factor `theta^2`
once distinct clusters reach the two surviving neighbors. It does
not bound the losses in KC23 or produce those distinct clusters.
Likewise, QD's small directly removed source norm does not by
itself pay the row loss in this boundary-weighted sum.

## 7. The reference scale in the unchanged current experiment

Now draw `C` from the original source-weighted sourced-plus-vacuum
current law `Q_(H,X)` of [PF3][PF], including repeated source
marks and the full marked component. The switching visit identity
[PF12][PF] gives `Q(x in C)=c_x^2/v`. Applying it only to the
original-row reference, whose coefficients no longer depend on
`C`, gives the exact formula

\[
 \boxed{
 E_QR_C=\frac1v\sum_{x\in H}c_x^2
       \sum_{\substack{u,v\in N_H(x)\\u\ne v}}c_uc_v.}
 \tag{KC25}
\]

This factorization is not applied to `S_C`, `I_C`, or the deficits:
their free-domain correlations depend on the retained component.

For a nearest-neighbor edge at coupling `beta_c`, GKS gives
`G(i,u)>=G(i,x)G(x,u)>=theta G(i,x)`; summing the original source
shows

\[
 \theta c_x\le c_u\le\theta^{-1}c_x\qquad(u\sim x).
 \tag{KC26}
\]

Thus at a vertex with all six lattice neighbors the inner sum in
KC25 lies between `30 theta^2 c_x^2` and
`30 theta^(-2)c_x^2`. The upper bound holds also at a boundary
vertex, with missing neighbors omitted.

Use the prescribed critical source and infinite-state normalization

\[
 X_R=\frac{\sum_i f(i/R)\sigma_i}{\sqrt{V_R}},\qquad
 V_R=\operatorname{Var}_{\mu}\sum_i f(i/R)\sigma_i,
 \quad \rho_R=\sqrt{\chi_R/R^3},
 \tag{KC27}
\]

where `f` is fixed, smooth, compactly supported, nonnegative and
nonzero. The existing [SP2/SP7][SP] estimates give
`V_R asymp_f R^3 chi_R` and

\[
 c_x\le\frac{C_f\rho_R}{1+|x|_\infty/R}.
\]

There is also a positive patch on which `c_x>=c_f rho_R`.
Indeed, choose a fixed ball on which `f` is bounded below. For
`x` in a smaller concentric ball, the source sum includes a ball
of radius proportional to `R` around `x`. The sliding infrared
comparison in SP2 bounds that ball's susceptibility below by a
constant times `chi_R`. Dividing by `sqrt(V_R)` proves the
claim on at least `c_f R^3` sites. Therefore

\[
 \boxed{\qquad
 \sum_{x\in\mathbb Z^3}c_x^4
 \asymp_f R^3\rho_R^4=\frac{\chi_R^2}{R^3}.
 \qquad}
 \tag{KC28}
\]

The upper bound uses
`sum_x(1+|x|/R)^(-4)<=C R^3` in three dimensions.

At fixed `R`, exhaust by finite free graphs `H_n`, keeping the
infinite-state source coefficients. Their rows increase to `c_x`
and their variances increase to one. The right side of KC25
converges by dominated summation using KC26 and the summable
bound in KC28. Thus

\[
 \lim_{n\to\infty}E_{Q_{H_n,X_R}}R_C
 \asymp_f\frac{\chi_R^2}{R^3}.
 \tag{KC29}
\]

This is a paid reference scale. No assertion that the local contact
sum retains a positive fraction of it is made.

## 8. Fixed-time implication and the exact missing estimates

The positive even-moment comparison and GHS bound already proved
in [DG15--DG16][DG] apply to KC4. Inserting KC2 gives

\[
 J_C(t)\ge
 \log\left(1+\frac{t^2}{2}e^{-t^2v_D/2}\mathcal K_C\right)
 \ge\log(1+a_t\mathcal K_C),\qquad
 a_t=\frac{t^2e^{-t^2/2}}2.
 \tag{KC30}
\]

This step pays the actual magnetic partition function of `D`;
the FK stochastic comparison has already paid the cut probability
law. Since `0<=mathcal K_C<=delta v_C<=1`, concavity of
`x ->1-(1+a_t x)^(-2)` on `[0,1]` gives, using the inherited
current component identity of [QD23][QD],

\[
 \boxed{
 1-\frac{\operatorname{Var}_{\mu_{tX}}X}{v}
 \ge b_t E_Q\mathcal K_C
 \ge b_t\frac{(E_Q I_C)^2}{E_Q(I_C+O_C)},
 \qquad b_t=1-(1+a_t)^{-2}>0.}
 \tag{KC31}
\]

As in DG, no direct-source subtraction is needed in this lower
bound. The original source-removal pressure is nonnegative.
The same statement holds with either more detailed certificate in
KC10--KC11 or KC13 in place of `mathcal K_C`.

For clarity, one sufficient finite geometric criterion is the
following. Suppose, in the actual current law,

\[
 E_QD_C^{\rm tot}\le(1-\varepsilon)E_QR_C,
 \quad E_QR_C\ge r_0>0,
 \quad E_QO_C\le L[(E_QI_C)+(E_QI_C)^2],
 \tag{KC32: unpaid}
\]

for specified `epsilon>0`, `r_0>0`, and finite `L>=0`. Put
`a=theta^2 epsilon r_0/9`. Equations KC21, KC24 and KC31 then
give the explicit response floor

\[
 \boxed{
 1-\frac{\operatorname{Var}_{\mu_{tX}}X}{v}
 \ge b_t\frac{a}{1+L+La},\qquad t>0.}
 \tag{KC33}
\]

Indeed `i=E_QI_C>=a`, while the ratio in KC31 is at least
`i/(1+L+Li)`, an increasing function of `i`. These premises concern
the actual local contact deficits and their repeated use of the
same FK cluster pair. They do not assume a fourth-deficit floor,
a covariance comparison with an undeleted FK law, or independence
of current components.

For the original critical source, first take the finite free
exhaustion at fixed `R,t`. The finite-source MGFs and variances
converge, so KC31 gives

\[
 1-\operatorname{Var}_{\mu_{tX_R}}X_R
 \ge b_t\limsup_{n\to\infty}
           E_{Q_{H_n,X_R}}\mathcal K_C.
 \tag{KC34}
\]

A lower bound for the ratio in KC31 along any exhaustion
subsequence gives the corresponding lower bound in KC34. Then
`R` may increase. No infinite-volume complete current component
is assumed finite or constructed in this passage.

### 8.1 A paid reference on positive-density dyadic scales

Session 6's [mass-record-density, MD2 and MD23][MD], read in full
at the fixed commit linked below, strengthens the earlier
[susceptibility-history-records, SH4][SH] for the same original
critical nearest-neighbor free state. For every fixed
`1<s<3/2`, MD23 supplies constants `c_s^*>0` and `C_s<infinity`
such that the number of indices `1<=j<=N` with
`chi_(2^j)>=c_s^* 2^(3j/2)` is at least
`delta_s N-C_s`, for every `N>=1`, where
`delta_s=(4/3)(3/2-s)/(2-s)`. No regular-variation or pure-power
premise enters that result.

Define `r_R=lim_n E_(Q_(H_n,X_R)) R_C`, whose existence and scale
are given by KC29. Let `a_f>0` be the lower comparison constant
in `r_R>=a_f chi_R^2/R^3`. Applying it to MD23, and absorbing
finitely many small radii into the additive constant, gives
`r_(f,s)=a_f(c_s^*)^2>0` and `C_(f,s)<infinity` such that

\[
 \boxed{
 \#\{1\le j\le N:r_{2^j}\ge r_{f,s}\}
 \ge\delta_s N-C_{f,s},\qquad
 \delta_s=\frac43\frac{3/2-s}{2-s},\quad
 1<s<\frac32,\quad N\ge1.}
 \tag{KC35}
\]

Since `delta_s` tends to `2/3` as `s` decreases to `1`,
every prescribed `0<delta<2/3` admits one fixed `s` with
`delta_s>delta`, and hence a fixed positive reference threshold
on a set of dyadic indices of lower density at least `delta`.
For each radius in this set, all sufficiently large free outer
boxes satisfy `E_QR_C>=r_(f,s)/2`. Thus the reference-size premise
in KC32 is paid on these actual scales, with a fixed constant for
each chosen density and source profile. The contact-retention and
quadratic contact-overlap estimates in KC32 remain unpaid on them.
No all-radius bound, bounded gaps, or density exactly `2/3` with
one common positive threshold is asserted. When the susceptibility
ratio grows, the repeated-contact term must still be retained
rather than counting the same merging event repeatedly.

## 9. Relation to the earlier mechanisms

KC13 removes the internal-susceptibility premise from this new
sufficient local certificate. It does not assert that the older
DG certificate or its limitation was incorrect, or that either
certificate controls every possible source of deletion pressure.
The present lower comparison discards some feedback from the
change of the internal FK laws; that feedback may also be useful.

The concurrent session-3 [current-deletion-flow][CD] was read in
full at its fixed commit. It proves near-total variance removal
by a growing adaptive union of original current components, with
negligible direct source loss. Here `C` is one component sampled
from the unchanged original law in KC25/KC31. The cascade union
is not substituted for it. Neither the cascade theorem nor its
large union pressure supplies the contact-deficit or overlap
bounds in KC32 for this one-component experiment.

The subsequent [native-screening-geometry][SG], SG3 and
SG18--SG26, strengthens that union geometry: independent original
odd-current probes with both sources in a mesoscopic box hit the
adaptive union locally with high probability, while their source
endpoints survive; the union also has local content, coverage and
hole bounds. These positive conclusions concern the growing union.
No selection of boundedly many components with a controlled
comparison to KC25's original component law is proved, and the
source-conditioning event has mass of order `chi_ell/chi_R`, which
can vanish. SG12 does apply deterministically to any deleted set,
including one `C`, but its direction is an obstruction: small local
content cannot produce a large variance loss. Neither that bound
nor the union's native-current intersections controls the retained
source rows and distinct free-FK-cluster neighbor contacts of
KC17--KC24, or the quadratic repeated-contact budget of KC32.
Thus contact retention and overlap remain unpaid here.

The classical FK representation, positive association, and
ordered heatbath comparison are inputs, with the needed finite
comparison proved in Section 3. The additions are their use as
a lower bound for the physical current-component cut, the
singleton contact and overlap certificates, and the explicit
original-row deficit decomposition. No fixed-time response floor,
positive Binder amplitude, or full conformal-limit claim is made
without the displayed geometric premises.

### Continuation — 2026-10-28 (America/Los_Angeles)

[Current exposure budget](current-exposure-budget.md), CE19--CE28,
now pays the missing-neighbor exposure loss for one component of
the unchanged original current law. It retains a fixed fraction of
the original-row reference at every sufficiently large scale and,
on a positive source core, gives a fixed probability of exposed
reference at least `c_f chi_R^2/R^3`, in the ordered free exhaustion.
Together with KC35, this supplies a fixed positive exposed-reference
threshold on dyadic sets of every prescribed lower density below
`2/3`. CE14 also charges induced-row loss to an original adjacent
mixed fourth budget; the needed smallness of that budget remains
unpaid. Distinct free-FK-cluster separation and quadratic contact
overlap likewise remain unpaid, so no fixed-time response floor
is concluded.

### Sources and reading scope

- [Edwards--Sokal][ES], the original joint spin/bond representation:
  the joint law and its cluster-sign conditional were read. KC6
  records the complete finite identity needed here, and KC8 is
  proved from the normalized one-edge conditionals.
- [Fortuin--Kasteleyn--Ginibre][FKG], Proposition 1, statement and
  lattice condition read: positive association of increasing
  observables under the finite FK law, used in KC19.
- [PF][PF], PF3 and PF12: the unchanged marked source-current law
  and its visit identity. This is the only factorization used to
  obtain KC25.
- [QD][QD], QD17--QD23: pure interaction removal and the exact
  current pressure factor. No pin-law approximation is needed for
  KC31.
- [DG][DG], DG15--DG16: the positive-source pressure comparison
  and its paid magnetic normalizer. The present FK cut bound is
  separate from DG's weakened-cut Gaussian determinant.
- [SP][SP], SP2 and SP7: the original critical variance and
  susceptibility comparisons and the all-location source row.
- [Session-6 SH][SH], read in full at
  `69d1536acfc2ee943bdc5aaec412ed5f2b7e5203`, blob
  `4c19736b33f600e1bc1d1c208953879679452b04`: the original
  susceptibility-history and sliding comparisons SH3/SH7 are
  inputs to MD. Its earlier density-below-`1/2` theorem SH4 is
  superseded in KC35 by the stronger MD23. Its other normalization
  and response consequences are not needed here.
- [Session-6 MD][MD], read in full at
  `1b5a50ee7d692275cce2f1408241dd0b99da4908`, blob
  `6a8fe833e166e06dbfb56d5fa54e2ded3726c8a6`: the unconditional
  finite-prefix dyadic mass-record bound MD23, with the
  density-below-`2/3` conclusion MD2, is adopted in KC35.
  Its bubble-growth and peak--valley consequences are not used.
- [Concurrent CD][CD], read in full at
  `d544628bd040d602f735c20fbd9ace3ccf9d4d3a`, only for the precise
  distinction from its growing adaptive deletion union. No new
  theorem from CD is needed in the finite proofs above.
- [Concurrent SG][SG], read in full, including its proofs and
  scopes, at `f76b3397dc11a6b3e66f22441d6054db5b4dd5e0`, blob
  `93fef8cfe3b02203e7658cda8f04e4bf637461f3`: used to distinguish
  its deterministic local-content obstruction SG12 and the paid
  adaptive-union geometry SG18--SG26 from KC32's unpaid
  one-original-component contact and overlap premises. No theorem
  from SG is required in the finite proofs above.

[ES]: https://doi.org/10.1103/PhysRevD.38.2009
[FKG]: https://doi.org/10.1007/BF01651330
[PF]: pin-component-feedback.md
[QD]: quenched-deletion-pressure.md
[DG]: two-channel-deletion.md
[SP]: spatial-pressure-response.md
[SH]: https://github.com/TheorySwampland/ising-model-cache/blob/69d1536acfc2ee943bdc5aaec412ed5f2b7e5203/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/susceptibility-history-records.md
[MD]: https://github.com/TheorySwampland/ising-model-cache/blob/1b5a50ee7d692275cce2f1408241dd0b99da4908/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/mass-record-density.md
[CD]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/current-deletion-flow.md
[SG]: https://github.com/TheorySwampland/ising-model-cache/blob/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-screening-geometry.md
