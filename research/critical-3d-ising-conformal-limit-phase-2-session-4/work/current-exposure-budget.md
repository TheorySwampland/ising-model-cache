# Paid neighbor exposure and mixed-current row budgets

Date: 2026-10-28 (America/Los_Angeles). Continuation baseline: main@532eb5b8.
The unit ENTRY was read in full. This note concerns one component
sampled from the original finite current law, followed by ordered
free exhaustion with the prescribed infinite-state source variance.
It does not use an adaptive deletion union or change the spin
normalization.

## 1. Outcome

**Continuation, 2026-10-29 (UTC), baseline 0c4af499.**
[Physical star decimation](current-star-decimation.md), CDS25--CDS33,
changes the next use of the adjacent budget. The published
occurrence-wise mixed-fourth order transfers an entire normalized
two-edge-star path to the original graph. Its positive thermal surplus
after actual complement-row loss can be summed without a separate
overlap denominator. The same comparison proves
\(\mathcal L_T\ge(2/5)\tanh^4\beta\,E_QR_T\); combining CE's present
coarse exposure constant with the coarse adjacent-budget bounds
therefore cannot certify a positive gain. The sharper surplus average
in CDS27--CDS28 remains open. Separately,
[contact overlap diagrams](contact-overlap-diagram.md), OD12--OD22,
bound KC's actual repeated-contact budget by original-graph spin
correlations without factoring it from the random complement.
The original exposure and row-loss identities below are unchanged.

The missing-neighbor exposure term in [FK cut contacts][KC] can be
paid. A fixed local modification of the two currents preserves a
visited vertex while isolating two specified neighbors. After the
original source marks are charged, this retains a fixed fraction of
KC's original-row reference, with an error of order the square of
the maximum source row. For the critical source the error/reference
ratio is of order at most \(1/\chi_R\), hence tends to zero.

A two-site extension of the newly read [mixed-current budget][MC]
also gives an exact joint-visit identity and an uncontracted
row-loss identity. The former upgrades the exposed-reference
expectation to a fixed-probability lower bound on a positive source
core. The latter charges the induced-row deficit to an explicit
adjacent mixed fourth budget in the original graph.

The free-complement row-retention estimate still requires that
local mixed budget to be small enough. Distinct free-FK-cluster
separation and the repeated-contact overlap budget remain unpaid.
No fixed-time nonlinear response floor is deduced.

## 2. The unchanged finite experiment

Let \(H\) be a finite free ferromagnetic pair Ising graph at zero
field. Fix \(w_i\ge0\), not identically zero, and write

\[
 X=\sum_iw_i\sigma_i,\qquad v=\mu_H X^2>0,\qquad
 c_i=\mu_H(X\sigma_i),\qquad
 d_{ij}=-\kappa_{4,H}(X,X,\sigma_i,\sigma_j),\qquad
 u_i=-\kappa_{4,H}(X,X,X,\sigma_i).
 \tag{CE1}
\]

The law \(Q=Q_{H,w}\) chooses ordered marks \(a,b\) with probability
\(w_aw_bG_H(a,b)/v\), then independent original currents of
boundaries \(a\triangle b\) and the empty set. The complete union
component containing the marked vertex \(a\) is \(C\); \(D=H\setminus C\)
is the actual free induced graph. Repeated marks retain their
marked vertex. All unused current components keep their original
summed weights.

Extend the free \(D\) correlation by zero whenever either index is
absent, and put

\[
 g_{ij}^{D}=\mathbf1_{\{i,j\in D\}}G_D(i,j),\qquad
 r_{ij}=G_H(i,j)-g_{ij}^{D},\qquad I_i=\mathbf1_{\{i\in C\}},
\]
\[
 c_i^D=\sum_jw_jg_{ij}^D,\qquad
 r_i=c_i-c_i^D=\sum_jw_jr_{ij},\qquad
 \delta_C=v-\mu_DX_D^2=\sum_iw_i r_i .
 \tag{CE2}
\]

GKS and free-domain monotonicity give all \(r_{ij},r_i,\delta_C\ge0\);
also \(r_{ii}=I_i\).

For fixed sites \(x,y\), let
\(F_H(h,s,t)=\log\mu_H e^{hX+s\sigma_x+t\sigma_y}\), and use the
restricted source and zero-extended spin directions in \(F_D\).
The exact complete-component switching identity used in MC6 gives

\[
 \frac{\partial_h^2F_H(h,s,t)}v
 =E_Q\exp\{-2\Delta_C(h,s,t)\},\qquad
 \Delta_C=F_H-F_D .
 \tag{CE3}
\]

Indeed, attach a ghost with nonnegative couplings
\(hw_i+s\mathbf1_{i=x}+t\mathbf1_{i=y}\), leaving the two marked
source weights unchanged. On avoidance of the ghost, the component's
internal currents have their original zero-field weights and its
complete complement carries precisely the restricted field. The
same exterior partition ratio appears twice. This is the MC6 proof
with one further nonnegative field coordinate. Finite analyticity
then determines all coefficients at the origin.

The quadratic coefficients give

\[
 E_Qr_{xy}=\frac{d_{xy}}{2v},\qquad
 E_Qr_x=\frac{u_x}{2v},\qquad
 Q(x\in C)=\frac{c_x^2}{v}.
 \tag{CE4}
\]

The last identity is the original visit identity; the first two
also show the needed mixed fourth signs without an additional
monotonicity assertion for higher cumulants.

## 3. An exact two-site joint-visit budget

For any law of two binary spins \(A,B\), with means \(m_A,m_B\)
and covariance \(C_{AB}\), the identity
\((A-m_A)^2=(1-m_A^2)-2m_A(A-m_A)\) gives

\[
 \kappa_4(A,A,B,B)=4m_Am_B C_{AB}-2C_{AB}^2 .
 \tag{CE5}
\]

Apply this under the \(hX\) tilt. At zero field,
\(m_x(h)=c_xh+O(h^3)\) and
\(\operatorname{Cov}_{hX}(\sigma_x,\sigma_y)
=G_H(x,y)-d_{xy}h^2/2+O(h^4)\). Consequently, with \(G=G_H(x,y)\),

\[
 \kappa_{6,H}(X,X,\sigma_x,\sigma_x,\sigma_y,\sigma_y)
 =8Gc_xc_y+4Gd_{xy}.
 \tag{CE6}
\]

At \(h=0\), the quadratic part of \(\Delta_C(0,s,t)\) is
\(I_xs^2/2+r_{xy}st+I_yt^2/2\). Its \(s^2t^2\) coefficient is
\(-[G^2-(g_{xy}^D)^2]/2\), by the zero-field specialization
\(\kappa_4(\sigma_x,\sigma_x,\sigma_y,\sigma_y)=-2G^2\).
Thus the \(s^2t^2\) coefficient of CE3 reads

\[
 \frac{2Gc_xc_y+Gd_{xy}}v
 =E_Q\{G^2-(g_{xy}^D)^2+2r_{xy}^2+I_xI_y\}.
 \tag{CE7}
\]

Using \(G^2-(g_{xy}^D)^2=2Gr_{xy}-r_{xy}^2\) and CE4 cancels
the mixed fourth term and proves the exact identity

\[
 \boxed{\quad
 E_Q r_{xy}^2+Q(x,y\in C)=\frac{2G_H(x,y)c_xc_y}{v}.
 \quad}
 \tag{CE8}
\]

It also holds at \(x=y\), where both terms on the left equal the
one-site visit probability. For any deterministic nonnegative
coefficients \(a_i\), summation gives

\[
 \boxed{\quad
 E_Q\Big(\sum_i a_iI_i\Big)^2
 +E_Q\sum_{i,j}a_ia_jr_{ij}^2
 =\frac2v\operatorname{Var}_{\mu_H}
                 \Big(\sum_i a_ic_i\sigma_i\Big).
 \quad}
 \tag{CE9}
\]

There is no independence assumption between the visit record and
the free-complement kernel.

For distinct sites and finite couplings, \(G<1\). Since
\(r_{xy}=G\) whenever at least one site is removed, CE8 gives

\[
 Q(x,y\in C)
 \le\frac{2Gc_xc_y-G^2(c_x^2+c_y^2)}
          {v(1-G^2)},
 \qquad
 Q(x\in C,\ y\notin C)
 \ge\frac{(c_x-Gc_y)^2}{v(1-G^2)}.
 \tag{CE10}
\]

These bounds can be useful separately. The two-neighbor exposure
proof below does not require any numerical upper bound on the
nearest-neighbor correlation.

## 4. The uncontracted mixed row identity

The original local mixed fourth budget can also charge row loss
at a visited vertex. The precise identity is

\[
 \boxed{\quad
 E_Q[I_x r_y+r_xr_{xy}]=\frac{c_xd_{xy}}v .
 \quad}
 \tag{CE11}
\]

Here is its coefficient proof. Under the \(hX+t\sigma_y\) tilt,
the expansion of the mean of \(\sigma_x\) begins as

\[
 m_x(h,t)=c_xh+Gt-\frac{u_x}{6}h^3
                         -\frac{d_{xy}}2h^2t
       +\text{other terms}.
\]

The identity
\(\partial_s^2F_H(h,0,t)=1-m_x(h,t)^2\) therefore gives

\[
 \kappa_{6,H}(X,X,X,\sigma_x,\sigma_x,\sigma_y)
       =6c_xd_{xy}+2Gu_x .
 \tag{CE12}
\]

The coefficient of \(hts^2\) in the left side of CE3 is
\((3c_xd_{xy}+Gu_x)/v\). In the right side it is

\[
 E_Q\{4r_xr_{xy}+2I_xr_y+
                    2(c_xG-c_x^Dg_{xy}^D)\}.
 \tag{CE13}
\]

For the last term, the needed fourth cumulant is simply
\(\kappa_4(X,\sigma_y,\sigma_x,\sigma_x)=-2c_xG\), also in the
zero-extended \(D\) law. Expanding
\(c_xG-c_x^Dg_{xy}^D=c_xr_{xy}+Gr_x-r_xr_{xy}\) and using CE4
leaves exactly CE11. Contracting CE11 with \(w_y\) recovers
\(E_Q[I_x\delta_C+r_x^2]=c_xu_x/v\), namely MC3. The uncontracted
identity is what will be used here.

On a finite nearest-neighbor lattice graph with edge coupling
\(\beta>0\), put \(\theta=\tanh\beta\), and let \(T\) be a
deterministic set of vertices with their full six neighbors in
\(H\). Write the KC induced-row deficit, restricted to connectors
in \(T\), as

\[
 D_{\mathrm{row},T}(C)=
 \sum_{x\in C\cap T}
 \sum_{\substack{u,v\in N(x)\cap D\\u\ne v}}
       [c_uc_v-c_u^Dc_v^D].
\]

Since \(c_uc_v-c_u^Dc_v^D\le c_ur_v+c_vr_u\), CE11 yields

\[
 \begin{split}
 E_QD_{\mathrm{row},T}
 &\le\frac2v\sum_{x\in T}c_x
        \sum_{v\sim x}d_{xv}
        \sum_{\substack{u\sim x\\u\ne v}}c_u\\
 &\le\frac{10}{\theta}\,\mathcal L_T,\qquad
 \mathcal L_T=\frac1v
          \sum_{x\in T}c_x^2\sum_{v\sim x}d_{xv}.
 \end{split}
 \tag{CE14}
\]

The last step uses nearest-neighbor GKS,
\(\theta c_x\le c_u\le\theta^{-1}c_x\).
This is a bound by an adjacent mixed fourth budget in the
**original** graph. It is not a comparison replacing the actual
\(D\) correlation by \(G_H\). No sufficiently small bound for
\(\mathcal L_T\) is asserted: the full source contraction of
\(d_{xy}\) is the Binder numerator, whereas CE14 weights only
adjacent pairs in a different way.

## 5. A local current modification pays neighbor exposure

Now take \(H\) to be a finite induced subgraph of \(\mathbb Z^3\),
with every present nearest-neighbor coupling equal to \(\beta>0\).
For \(x\) with \(B=x+\{-2,-1,0,1,2\}^3\subset H\), fix two
distinct neighbors \(y,z\) of \(x\).

The graph \(K=B\setminus\{y,z\}\) is connected. Its outer shell
is connected and avoids \(y,z\). Every noncentral interior vertex
can reach that shell by extending one nonzero coordinate; the
center can first use any of its four or more undeleted neighbors
and then extend that coordinate. Fix a spanning tree of \(K\).
It has 122 edges; the full induced cube \(B\) has 300 edges.

Condition on the ordered original marks and on both currents
outside the internal edge set \(E(B)\), assuming
\(\{a,b\}\cap\{y,z\}=\varnothing\). For each current, the required
internal odd set has even cardinality and avoids \(y,z\).
Indeed \(y,z\) have no edge leaving \(B\), and neither is an
original source. The parity sum over \(B\) is even because the
prescribed full source set is even and all exterior parities
already match it outside \(B\).

For each of these two internal odd sets, take its binary
\(T\)-join on the fixed tree. Set the current to 2 plus the
\(T\)-join indicator on every tree edge and to zero on all other
internal edges. This realizes the prescribed parity, connects
every vertex of \(K\), and isolates \(y,z\).

Let

\[
 q_\beta=\min\{1,\beta^2/2,\beta^3/6\},\qquad
 p_\beta=e^{-600\beta}q_\beta^{244}>0 .
 \tag{CE15}
\]

For one current the weight of its chosen internal pattern is at
least \(q_\beta^{122}\); its conditional parity partition function
is at most \(\exp(300\beta)\), the unrestricted sum of all internal
current weights. The two currents remain independent after this
conditioning. The joint pattern therefore has conditional
probability at least \(p_\beta\), uniformly in the exterior
currents, the source marks, and the outer graph.

It remains to check preservation of the marked component.
If \(a\in B\), then \(a\in K\) under the mark exclusion, so the
connected tree joins it to \(x\). If \(a\notin B\) and the old
configuration could have \(x\in C\), the part of an old marked
union path before its first entry into \(B\) belongs to the fixed
exterior current record. Its first vertex in \(B\) lies on the
outer shell, hence in \(K\). The new connected tree joins that
vertex to \(x\). Thus whenever the exterior record could support
the old \(x\in C\) event, the chosen patterns force \(x\in C\)
and \(y,z\notin C\).

Averaging first over the conditional currents and then the
original marks proves

\[
 \boxed{\quad
 Q(x\in C,\ y,z\notin C)
 \ge p_\beta\left[
       Q(x\in C)-\frac{2(w_yc_y+w_zc_z)}v\right].
 \quad}
 \tag{CE16}
\]

The subtraction is the ordinary union bound on the two original
source marks, whose marginals are \(w_ic_i/v\). No artificial
pin, cut source, or modified component law remains in CE16.

### Summing with the original source rows

Let \(T\) be any deterministic set with
\(x+\{-2,\ldots,2\}^3\subset H\) for every \(x\in T\). Define

\[
 R_T(C)=\sum_{x\in C\cap T}
          \sum_{\substack{u,v\sim x\\u\ne v}}c_uc_v,\qquad
 E_T(C)=\sum_{x\in C\cap T}
          \sum_{\substack{u,v\sim x\\u\ne v}}
                         c_uc_v\mathbf1_{\{u,v\in D\}} .
 \tag{CE17}
\]

All neighbor pairs are ordered. \(E_T\) is the exposed reference;
\(R_T-E_T\) is precisely KC's missing-neighbor exposure deficit
for the selected connectors. With
\(M=\max_{w_i>0}c_i\), the mark error in CE16 satisfies

\[
 \begin{split}
 \frac2v\sum_{x\in T}
       \sum_{\substack{u,v\sim x\\u\ne v}}
          c_uc_v(w_uc_u+w_vc_v)
 &=\frac4v\sum_{x\in T}
       \sum_{\substack{u,v\sim x\\u\ne v}}w_uc_u^2c_v\\
 &\le\frac{120\theta^{-2}}v\sum_u w_uc_u^3
 \le120\theta^{-2}M^2 .
 \end{split}
 \tag{CE18}
\]

For the first inequality, a fixed \(u\) occurs at most \(6\cdot5\)
times and the length-two GKS comparison gives
\(c_v\le\theta^{-2}c_u\). The last inequality uses
\(\sum_u w_uc_u=v\). Consequently

\[
 \boxed{\quad
 E_QE_T\ge
 p_\beta\bigl(E_QR_T-120\theta^{-2}M^2\bigr).
 \quad}
 \tag{CE19}
\]

The subtraction can be retained when its bracket is negative;
nonnegativity of \(E_T\) is always available. The constant is
small but fixed. Its size does not depend on the source scale or
an unproved susceptibility bound.

## 6. The original critical source and a probability floor

Return to the prescribed critical nearest-neighbor free state.
Fix nonzero \(f\ge0\), smooth and compactly supported, and set

\[
 V_R=\operatorname{Var}_{\mu}
       \sum_i f(i/R)\sigma_i,\qquad
 w_R(i)=\frac{f(i/R)}{\sqrt{V_R}},\qquad
 \rho_R=\sqrt{\frac{\chi_R}{R^3}} .
 \tag{CE20}
\]

These coefficients are retained unchanged in every finite free
outer box \(H_n\). First fix \(R\), then exhaust \(H_n\), so
\(v_n\to1\). The source comparisons used in KC27--KC29 and [SP]
give

\[
 V_R\asymp_f R^3\chi_R,\qquad
 M_R^2\le C_f\rho_R^2,\qquad
 r_R:=\lim_nE_{Q_{H_n,w_R}}R_{H_n^{(-2)}}
          \asymp_f\frac{\chi_R^2}{R^3},
 \qquad
 \frac{M_R^2}{r_R}\le\frac{C_f}{\chi_R}\longrightarrow0.
 \tag{CE21}
\]

Here \(H_n^{(-2)}\) denotes vertices whose radius-two cube lies
inside \(H_n\), and \(M_R\) is the infinite-state maximum row on
the source support. Removing the outermost two layers does not
change the limit in KC29: the visit identity expresses the
reference as a summable original-row fourth-power sum, whose
tail tends to zero.

Applying CE19 and taking the ordered exhaustion therefore proves,
for all sufficiently large \(R\),

\[
 \boxed{\quad
 \liminf_n E_{Q_{H_n,w_R}}E_{H_n^{(-2)}}
          \ge\frac{p_{\beta_c}}2\,r_R .
 \quad}
 \tag{CE22}
\]

Equivalently the limsup of the exposure deficit is at most
\((1-p_{\beta_c}/2)r_R\). This relative retention holds at every
sufficiently large source scale, whether or not \(r_R\) itself
has a positive lower bound.

### The exposed reference is present with fixed probability

Choose fixed cubes \(Q_0\Subset Q_1\Subset\{f>0\}\), and let
\(T_R=RQ_0\cap\mathbb Z^3\). On \(T_R\) and its fixed lattice
neighborhood, the original rows obey
\(c_x\asymp_f\rho_R\). This follows by summing \(G\) over a
radius of order \(R\) contained in the positive patch of \(f\)
and using the sliding susceptibility comparison. At fixed \(R\),
the same two-sided bound holds in all sufficiently large
finite outer boxes, and \(v_n\ge1/2\).

Let \(N_T=|C\cap T_R|\). CE9 with \(a=\mathbf1_{T_R}\) gives

\[
 E_QN_T^2
 \le\frac2v\sum_{x,y\in T_R}G_H(x,y)c_xc_y
 \le C_f\rho_R^2R^3\chi_R
 =C_f\chi_R^2 .
 \tag{CE23}
\]

Also \(E_QR_{T_R}\asymp_f R^3\rho_R^4
=\chi_R^2/R^3\), while
\(0\le E_{T_R}\le R_{T_R}\le C_f\rho_R^2N_T\).
Equations CE19 and CE23 imply, after taking \(R\) sufficiently
large and then the finite outer box sufficiently large,

\[
 E_QE_{T_R}\ge a_{f,\beta_c}\frac{\chi_R^2}{R^3},
 \qquad
 E_QE_{T_R}^2\le A_f\left(\frac{\chi_R^2}{R^3}\right)^2 ,
 \tag{CE24}
\]

where \(a_{f,\beta_c}>0\) and \(A_f<\infty\) are fixed.
Paley--Zygmund yields constants \(b_{f,\beta_c},q_{f,\beta_c}>0\)
and \(R_0<\infty\) such that

\[
 \boxed{\quad
 \liminf_{n\to\infty}
 Q_{H_n,w_R}\left(
 E_{T_R}(C)\ge b_{f,\beta_c}\frac{\chi_R^2}{R^3}
            \right)\ge q_{f,\beta_c},
 \qquad R\ge R_0 .
 \quad}
 \tag{CE25}
\]

Thus the paid exposure is not supported only on a vanishing
probability of very large components. CE25 concerns one component
of the unchanged original law, not a selected member of a long
history.

Session 6's [mass-record-density][MD], MD23, supplies for each
fixed \(1<s<3/2\) a fixed \(c_s>0\), \(C_s<\infty\) and

\[
 \#\{1\le j\le N:\chi_{2^j}\ge c_s2^{3j/2}\}
 \ge\delta_sN-C_s,\qquad
 \delta_s=\frac43\frac{3/2-s}{2-s}.
 \tag{CE26}
\]

On those radii CE25 has the fixed positive threshold
\(b_{f,\beta_c}c_s^2\). In particular each prescribed lower
dyadic density \(0<\delta<2/3\) admits one fixed positive
threshold and the same positive probability floor after choosing
one \(s>1\) with \(\delta_s>\delta\). No exact density-\(2/3\)
threshold, bounded gaps, or all-radius positive threshold is
asserted.

## 7. What remains after exposure is paid

KC's singleton certificate may restrict its connectors to any
deterministic \(T\): simply discard the other physical cut-bond
channels in its lower comparison. The complement remains the
actual \(D=H\setminus C\).

For its free FK law, write
\(m_a=\sum_{i\in a}w_i\), and
\[
 A_D(u,v)=E_{\phi_D}
   [m_{K(u)}m_{K(v)}\mathbf1_{\{K(u)\ne K(v)\}}].
\]
Define \(D_{\mathrm{sep},T}\) by summing
\(c_u^Dc_v^D-A_D(u,v)\) over the same surviving ordered neighbor
pairs of \(x\in C\cap T\). KC19 proves these terms nonnegative.
The exact local contact sum is

\[
 S_T(C)=
 \sum_{x\in C\cap T}
 \sum_{\substack{u,v\in N(x)\cap D\\u\ne v}}A_D(u,v)
 =E_T(C)-D_{\mathrm{row},T}(C)-D_{\mathrm{sep},T}(C).
 \tag{CE27}
\]

Combining the new estimates gives the explicit reduction

\[
 \boxed{\quad
 E_QS_T\ge
 p_\beta\bigl(E_QR_T-120\theta^{-2}M^2\bigr)
 -\frac{10}{\theta}\mathcal L_T
 -E_QD_{\mathrm{sep},T}.
 \quad}
 \tag{CE28}
\]

The first term is now paid at the original critical reference
scale. CE14 moves the row-loss question to the original adjacent
mixed fourth quantity \(\mathcal L_T\); the displayed upper
bound alone does not prove it small enough. The distinct-cluster
term retains both parts of KC19, including the free-FK covariance
with connectivity. Isolating \(y,z\) in the two *currents* in
Section 5 does not isolate them in the independently sampled
free FK law on \(D\), and does not prove that they occupy distinct
source-carrying FK clusters.

The quadratic overlap \(O_T\) from KC14--KC16 likewise remains
unpaid. CE8 controls original joint visits, but \(O_T\) also
contains two contacts with the same random pair of free \(D\)
clusters. Its weights depend on the very component being
conditioned on; the original joint-visit bound cannot be
factored from that induced-domain observable. CE25 therefore
does not by itself pay a fixed-time interaction-pressure floor.

The newly read [native-hit-attribution][HA] gives exact mixed
losses for a current sampled in its actual domain and bounds
first-hit attribution along a deletion history. Its sparse
predictable-selection and postselection costs do not supply
the missing original-graph local mixed budget, free-FK
separation, or overlap bound. No growing union has been
substituted for the component used here.

The concurrent [quartic-source-cluster-intrusion][QSI] pays a
different local comparison: at fixed quartic coupling it controls
a finite observed edge set under one raw two-source current and
its amplitude/sprinkled-FK coupling, then proves source-cluster
intrusion and local decoupling for the stated endpoint regimes.
Its observation sets are fixed in the estimates; constants are
not uniform over a growing source window. That source cluster and
its radial-penalty complement are not CE's original Ising
sourced-plus-vacuum component and free induced complement.
QSI3/QSI21/QSI29 therefore supply neither the source-row estimate
in CE28, a lower distinct-free-cluster contact bound, nor the
quadratic overlap budget. The local coupling-interpolation method
is relevant, but no theorem from that different law is adopted here.

## 8. Limits and source ledger

All new identities, current modifications, and expectation
bounds are first finite-graph statements. The original source
has finite support at each fixed \(R\). The critical applications
use only convergence of finite spin correlations and the
summable reference established in KC, with liminf statements
where no limiting component construction is needed. Neither
finiteness nor uniqueness of an infinite complete-current
component is assumed. The source-scale limit follows the
outer free exhaustion.

- [MC][MC], read in full at
  e04d90de706a4a82e89c797d242ee8eb73fbcca2, blob
  d24c1c9f0dea1c8f44e537f83c8ed39f482915c4:
  MC5--MC12 gives the finite nonuniform-field component identity
  and the repeated-spin coefficient method. CE8 and the
  uncontracted CE11 are derived explicitly above; contracting
  CE11 recovers its already proved MC3.
- [HA][HA], read in full at the same fixed commit, blob
  077fe0bd176659dad31585e92283404849afbabb:
  used to retain the precise distinction between the original
  component and a history-selected component. Its first-hit
  attribution theorem is not used as a lower contact bound.
- [QSI][QSI], read in full, including proof and scope, at
  581647a3f1438600ed03cb349662f6169a96bf9d, blob
  fc736076a8d774d30cebad7926dfa966c60c0910:
  used only for the preceding local-law and observation-scale
  distinction; no quartic-current result is transferred to CE.
- [KC][KC], KC17--KC29 and KC35: the three contact deficits,
  the original-row reference, its critical scale, and the
  positive-density reference corollary. Unchanged finite FK
  proofs are not rechecked here.
- [SP][SP], the original variance, source-row, and sliding
  susceptibility comparisons used in CE21--CE24.
- [MD][MD], read in full at
  1b5a50ee7d692275cce2f1408241dd0b99da4908, blob
  6a8fe833e166e06dbfb56d5fa54e2ded3726c8a6:
  only the finite-prefix mass-record theorem MD23 and its
  density-below-\(2/3\) consequence MD2 are adopted.

The local modification and its weighted endpoint payment,
the joint-visit and uncontracted mixed identities, and their
fixed-probability exposed-reference consequence are the new
derivations in this continuation. They do not resolve the
original positive Binder, full-law uniqueness, pure-power
normalization, or conformal-covariance obligations.

[MC]: https://github.com/TheorySwampland/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/mixed-current-budget.md
[HA]: https://github.com/TheorySwampland/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-hit-attribution.md
[QSI]: https://github.com/TheorySwampland/ising-model-cache/blob/581647a3f1438600ed03cb349662f6169a96bf9d/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-source-cluster-intrusion.md
[KC]: fk-cut-contact.md
[SP]: spatial-pressure-response.md
[MD]: https://github.com/TheorySwampland/ising-model-cache/blob/1b5a50ee7d692275cce2f1408241dd0b99da4908/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/mass-record-density.md

