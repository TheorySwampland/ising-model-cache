# Physical star decimation and positive-surplus compression

Date: 2026-10-29 (UTC).
Continuation baseline: main@0c4af499. The unit ENTRY was read in full.


Continuation (2026-10-30): [Current thermal Palm identities](current-thermal-palm.md),
CTP4--CTP18, gives the exact visit-Palm law and compensated row formulas,
keeps the restricted source in the mixed cumulant envelope, and improves
the surplus bound to the pure interaction loss. CTP19--CTP30 pays a
normalized current-count score for existing positive physical bonds.
Its lower-transfer terms and the zero-bond creation measure remain open;
the original-current surplus floor is not asserted.

This note retains one component of the original sourced-plus-vacuum
current law and the actual free induced complement. It supplies an
alternative to KC's distinct-free-cluster contact certificate.
Every coupling path below is the exact marginal of a physical
subgraph of the original nearest-neighbor graph.

## 1. Result and the remaining requirement

The main certificate is the positive-surplus compression in
CDS27--CDS28. At each visited connector, choose a surviving neighbor
pair with positive original thermal signal after charging its
actual complement row loss. The occurrence-wise cumulant order of
Camia--Jiang--Newman bounds that pair's mixed fourth cancellation
throughout a physical coupling path. Consequently the selected
positive surpluses can be summed:

\[
 \lambda_\beta\mathfrak S_T(C)
       \le\Delta_C^{\rm sur}\le\delta_C.
\]

Every pair multiplicity and the complete partition denominator are
retained, so this certificate requires no separate contact-overlap
estimate. A lower bound on the original-current average of
\(\mathfrak S_T\) is the remaining target; such a bound would
transfer to the original fixed-time response.

The construction integrates out a connector after retaining two
of its original physical cut edges. It creates an exact positive
pair coupling in the actual complement. Its normalized gain
includes both the distinct-cluster contribution of [KC] and the
nonnegative FK covariance discarded in that earlier lower
comparison. A simultaneous collection of these stars gives the
normalized path used by the certificate.

Sections 6--7 also retain a valid unconditional inequality:
the original Binder mass and two local mixed fourth budgets
together dominate [CE]'s paid exposed-reference scale. Section 9
now resolves the limitation of the proposed coarse smallness
route. Its path budget can be bounded by original mixed
coefficients, but CDS32--CDS33 prove that combining that bound
with the coarse CE estimates always gives a nonpositive gain
certificate. The original adjacent tensor has an unavoidable
local hard-spin contribution. The sharper positive surplus,
which keeps the actual complement rows, is not replaced by that
coarse budget.

## 2. The finite original component and the restricted source

Let \(H\) be a finite induced nearest-neighbor graph in
\(\mathbb Z^3\), with coupling \(\beta>0\) on each edge and free,
zero-field Ising law \(\mu_H\). Fix \(w_i\ge0\), not all zero.
Write

\[
 X=\sum_iw_i\sigma_i,\qquad
 v=\mu_HX^2>0,\qquad K=-\kappa_{4,H}(X),\qquad
 c_i=\mu_H(X\sigma_i),\qquad
 M=\max_{w_i>0}c_i .
 \tag{CDS1}
\]

The original law \(Q=Q_{H,w}\) chooses ordered marks with
probability \(w_aw_bG_H(a,b)/v\), then independent currents with
boundaries \(a\triangle b\) and the empty set. Let \(C\) be their
complete marked union component and \(D=H\setminus C\).
Repeated source marks retain their marked vertex.

For each record use the actual induced free law \(\mu_D\) and

\[
 F=X_D=\sum_{i\in D}w_i\sigma_i,\qquad
 v_D=\mu_DF^2,\qquad
 c_i^D=\mathbf1_{\{i\in D\}}\mu_D(F\sigma_i).
 \tag{CDS2}
\]

The source coefficients are restricted, never renormalized.
The two variance losses to distinguish are

\[
 \Delta_C^{\rm int}=\mu_HF^2-v_D,\qquad
 \delta_C=v-v_D,\qquad
 0\le\Delta_C^{\rm int}\le\delta_C,\qquad
 E_Q\delta_C=\frac{K}{2v}.
 \tag{CDS3}
\]

The last identity is the original component identity recorded in
MC2 and CE. All new comparisons will be deterministic given this
one record; there is no history selection or change of \(Q\).

## 3. One two-edge connector: the exact normalized gain

Fix \(x\in C\) and distinct \(u,v\in N_H(x)\cap D\). Delete every
edge involving \(C\) except \(\{x,u\},\{x,v\}\), retaining all
original edges within \(D\). Other vertices of \(C\) are isolated.
For possibly unequal retained couplings \(b_1,b_2\ge0\), set
\(\tau=\tanh b_1\tanh b_2\) and
\(\lambda=\operatorname{arctanh}\tau\). Summing the spin at \(x\)
gives the exact identity

\[
 \sum_{\sigma_x=\pm1}
    e^{\sigma_x(b_1\sigma_u+b_2\sigma_v)}
 =2\cosh b_1\cosh b_2(1+\tau\sigma_u\sigma_v)
 =\frac{2\cosh b_1\cosh b_2}{\cosh\lambda}
                  e^{\lambda\sigma_u\sigma_v}.
 \tag{CDS4}
\]

Thus the \(D\) marginal is \(\mu_D\) tilted by the pair interaction
\(\lambda\sigma_u\sigma_v\). This is a zero-field pair coupling,
not a magnetic field or a pin.

For any observable \(A\), its normalized change under that tilt is

\[
 \mu_{D,\lambda}A-\mu_DA
 =\frac{\tau}{1+\tau G_D(u,v)}
                \operatorname{Cov}_D(A,\sigma_u\sigma_v).
 \tag{CDS5}
\]

Take \(A=F^2\), \(b_1=b_2=\beta\), and write

\[
 \theta=\tanh\beta,\qquad
 \lambda_\beta=\operatorname{arctanh}(\theta^2).
\]

GKS comparison with the original \(H\) proves

\[
 \boxed{\quad
 \Delta_C^{\rm int}\ge
 \frac{\theta^2}{1+\theta^2G_D(u,v)}
      \operatorname{Cov}_D(F^2,\sigma_u\sigma_v)
 =\frac{\theta^2}{1+\theta^2G_D(u,v)}
      [\,2c_u^Dc_v^D-d_D(F,F,u,v)\,],
 \quad}
 \tag{CDS6}
\]

where \(d_D(F,F,u,v)=-\kappa_{4,D}(F,F,\sigma_u,\sigma_v)\ge0\).
The thermal covariance is nonnegative by GKS. Its sign is used;
no claim that its ratio to \(c_u^Dc_v^D\) has a positive floor
is made.

### What this retains from the free FK law

Under the ordinary free FK law on \(D\), let \(m_a=\sum_{i\in a}w_i\),
\(\Psi_F=\sum_a m_a^2\), and

\[
 A_D(u,v)=E_{\phi_D}
       [m_{K(u)}m_{K(v)}\mathbf1_{\{K(u)\ne K(v)\}}].
\]

Independent fair cluster signs give

\[
 \operatorname{Cov}_D(F^2,\sigma_u\sigma_v)
 =2A_D(u,v)+
     \operatorname{Cov}_{\phi_D}
             (\Psi_F,\mathbf1_{\{u\leftrightarrow v\}}).
 \tag{CDS7}
\]

Indeed the conditional expectation of \(F^2\sigma_u\sigma_v\)
is \(\Psi_F\) on connection and \(2m_{K(u)}m_{K(v)}\) on
disconnection. Subtract the product of the two means.
Both terms in CDS7 are nonnegative, the second by FK positive
association because \(w_i\ge0\). KC17--KC19 already derived this
identity; CDS6 uses the full covariance rather than discarding
its second term. The actual free complement and its cluster
mass are retained throughout.

## 4. Many physical stars and their exact pair model

Let \(T\subset H\) be deterministic. For every \(x\in C\cap T\)
choose at most one unordered pair
\(\{u_x,v_x\}\subset N_H(x)\cap D\), with distinct endpoints.
Denote the chosen connector set by \(\Gamma_C\). The choice may
be any deterministic function of \(C,H,w\); later it will maximize
a product of the actual \(D\) rows. No record is discarded or
reweighted by that choice.

Keep all edges internal to \(D\), the two chosen physical cut
edges at each \(x\in\Gamma_C\), and no other edges involving \(C\).
The spins at the chosen connectors are then mutually independent
conditional on the \(D\) spins. Repeated endpoint pairs caused by
different connectors are retained with their multiplicity.

For \(0\le\lambda\le\lambda_\beta\), define the pair model

\[
 \mu_{\lambda,C}(d\sigma_D)=
 \frac{\exp\{\lambda\sum_{x\in\Gamma_C}
                     \sigma_{u_x}\sigma_{v_x}\}}
      {\mu_D\exp\{\lambda\sum_{x\in\Gamma_C}
                     \sigma_{u_x}\sigma_{v_x}\}}
                \,\mu_D(d\sigma_D).
 \tag{CDS8}
\]

It is exactly the \(D\) marginal of that physical subgraph with
each selected cut-edge coupling

\[
 b(\lambda)=
 \operatorname{arctanh}\sqrt{\tanh\lambda}\le\beta .
 \tag{CDS9}
\]

The spin-independent factors from CDS4 cancel in the normalized
law. No estimate of a global cut partition function is used.
A vertex in \(D\) receives at most one new pair-edge incidence
for each of its original neighbors in \(C\). Hence, counting
multiplicity, its original \(D\) degree plus its new pair degree
is at most six. All pair-channel couplings are at most
\(\lambda_\beta<\beta\). The effective pair graph has range two,
but its physical realization uses only original nearest-neighbor
edges.

Put

\[
 v_C(\lambda)=\mu_{\lambda,C}F^2,\qquad
 c_i(\lambda)=\mu_{\lambda,C}(F\sigma_i),\qquad
 d_{uv}(\lambda)=-\kappa_{4,\mu_{\lambda,C}}
                      (F,F,\sigma_u,\sigma_v).
 \tag{CDS10}
\]

These are analytic finite-graph functions of \(\lambda\).
GKS and the physical embedding give, for \(i\in D\),

\[
 c_i^D\le c_i(\lambda)\le c_i,\qquad
 v_D\le v_C(\lambda)\le\mu_HF^2\le v .
 \tag{CDS11}
\]

The upper row uses the original \(X\) on \(H\); enlarging the
restricted nonnegative source to \(X\) only increases it.
No variance normalization is changed at any intermediate time.

## 5. The global gain is normalized without an overlap assumption

Differentiation of the exact denominator in CDS8 gives

\[
 \begin{split}
 v_C'(\lambda)
 &=\sum_{x\in\Gamma_C}
     \operatorname{Cov}_{\mu_{\lambda,C}}
                 (F^2,\sigma_{u_x}\sigma_{v_x})\\
 &=2\sum_{x\in\Gamma_C}
                     c_{u_x}(\lambda)c_{v_x}(\lambda)
       -\sum_{x\in\Gamma_C}d_{u_xv_x}(\lambda)
 \ge0 .
 \end{split}
 \tag{CDS12}
\]

Zero-field mixed fourth nonnegativity holds on each finite
ferromagnetic pair graph here, including the range-two marginal.
It follows either from the standard four-point inequality or
from the component coefficient identity CE4 applied to that
graph.

Define the two explicit nonnegative path budgets

\[
 \mathcal G_C=
 \int_0^{\lambda_\beta}
       \sum_{x\in\Gamma_C}
            c_{u_x}(\lambda)c_{v_x}(\lambda)\,d\lambda,
 \qquad
 \mathcal M_C=
 \int_0^{\lambda_\beta}
       \sum_{x\in\Gamma_C}d_{u_xv_x}(\lambda)\,d\lambda.
 \tag{CDS13}
\]

Then the exact star gain satisfies

\[
 \boxed{\quad
 \Delta_C^\star:=
 v_C(\lambda_\beta)-v_D
 =2\mathcal G_C-\mathcal M_C,\qquad
 0\le\Delta_C^\star\le\Delta_C^{\rm int}\le\delta_C .
 \quad}
 \tag{CDS14}
\]

In particular

\[
 \Delta_C^\star+\mathcal M_C
 =2\mathcal G_C
 \ge2\lambda_\beta
       \sum_{x\in\Gamma_C}c_{u_x}^Dc_{v_x}^D,
 \qquad
 0\le\mathcal M_C\le
       2\lambda_\beta\sum_{x\in\Gamma_C}c_{u_x}c_{v_x}.
 \tag{CDS15}
\]

This accounts for all repeated contacts through the actual
normalized path. It does not sum the initial CDS6 gains.
The same pair may be used more than once, and different pairs
may share vertices or FK clusters. Those effects change
\(c_i(\lambda)\) and \(d_{uv}(\lambda)\), which CDS12 retains.
In particular the zero-time mixed budget cannot replace
\(\mathcal M_C\) without a further comparison.

### Connection with the original fixed-time pressure

For completeness, if \(v\le1\), then
\(0\le\Delta_C^\star\le1\). The positive-source pressure
comparison KC30--KC34, applied to the lower variance certificate
CDS14, gives for the original source tilt and every \(t>0\)

\[
 \boxed{\quad
 1-\frac{\operatorname{Var}_{\mu_{H,tX}}X}{v}
 \ge b_tE_Q\Delta_C^\star,\qquad
 b_t=1-\left(1+\frac{t^2e^{-t^2/2}}2\right)^{-2}>0 .
 \quad}
 \tag{CDS16}
\]

Both the physical interaction-deletion pressure and its magnetic
normalizer are the ones in KC. This transfers a lower bound
for the star gain if one is established; it does not establish
such a bound here.

## 6. Maximal retained pairs and the paid cancellation budget

Assume that every \(x\in T\) has its radius-two cube inside \(H\).
Use CE's exposed reference and row deficit

\[
 E_T(C)=
 \sum_{x\in C\cap T}
 \sum_{\substack{u,v\in N(x)\cap D\\u\ne v}}c_uc_v,
 \qquad
 D_{\mathrm{row},T}(C)=
 \sum_{x\in C\cap T}
 \sum_{\substack{u,v\in N(x)\cap D\\u\ne v}}
                 [c_uc_v-c_u^Dc_v^D].
\]

Choose at every eligible connector one pair maximizing
\(c_u^Dc_v^D\), with a fixed tie rule. If fewer than two
neighbors survive, choose no pair. There are at most thirty
ordered pairs per vertex, so

\[
 \sum_{x\in\Gamma_C}c_{u_x}^Dc_{v_x}^D
 \ge\frac1{30}
       [E_T(C)-D_{\mathrm{row},T}(C)] .
 \tag{CDS17}
\]

This maximization is a pointwise comparison on the one original
record, not a selection of a component from a history.

Let the original-row reference and original adjacent mixed
fourth budget be

\[
 R_T(C)=\sum_{x\in C\cap T}
               \sum_{\substack{u,v\sim x\\u\ne v}}c_uc_v,
 \qquad
 \mathcal L_T=\frac1v\sum_{x\in T}c_x^2
                         \sum_{y\sim x}
                 [-\kappa_{4,H}(X,X,\sigma_x,\sigma_y)] .
 \tag{CDS18}
\]

The already proved CE14 and CE19 state

\[
 E_QD_{\mathrm{row},T}\le\frac{10}{\theta}\mathcal L_T,
 \qquad
 E_QE_T\ge
 p_\beta\bigl(E_QR_T-120\theta^{-2}M^2\bigr),
\]
\[
 p_\beta=e^{-600\beta}
             \min\{1,\beta^2/2,\beta^3/6\}^{244}>0 .
 \tag{CDS19}
\]

Combining CDS15, CDS17 and CDS19 gives

\[
 E_Q\Delta_C^\star+E_Q\mathcal M_C
       +\frac{2\lambda_\beta}{3\theta}\mathcal L_T
 \ge
 \frac{\lambda_\beta p_\beta}{15}
            \bigl(E_QR_T-120\theta^{-2}M^2\bigr).
 \tag{CDS20}
\]

Finally \(E_Q\Delta_C^\star\le E_Q\delta_C=K/(2v)\), so

\[
 \boxed{\quad
 \frac{K}{2v}
 +\frac{2\lambda_\beta}{3\theta}\mathcal L_T
 +E_Q\mathcal M_C
 \ge
 \frac{\lambda_\beta p_\beta}{15}
            \bigl(E_QR_T-120\theta^{-2}M^2\bigr).
 \quad}
 \tag{CDS21}
\]

This finite bound has no new geometric premise. All three terms
on its left are nonnegative fourth-response quantities. The
first uses the original full source, the second the original
adjacent mixed fourth functions, and the third a normalized
physical subgraph path with the actual restricted source.

This remains a valid budget inequality, but the coarse smallness
strategy suggested by it is resolved negatively in Section 9:
CDS31--CDS33 show that the composed original-budget upper bound
and CE's coarse exposure estimate cannot certify a positive gain.
CDS21 does not turn a lower bound on the budget sum into a Binder
lower bound. The surviving target is the actual retained-row
positive surplus in CDS27--CDS28.

## 7. Critical scale and the exact remaining limit

Use the original critical free state and a fixed nonzero smooth
compact nonnegative profile \(f\). Normalize by

\[
 w_R(i)=\frac{f(i/R)}{\sqrt{V_R}},\qquad
 V_R=\operatorname{Var}_\mu\sum_i f(i/R)\sigma_i,\qquad
 X_R=\sum_iw_R(i)\sigma_i.
\]

Let \(T_R=RQ_0\cap\mathbb Z^3\), for a fixed positive source core
as in CE23--CE25. First fix \(R\) and exhaust finite free boxes
\(H_n\). The original source coefficients stay unchanged.
The core reference has the limit

\[
 \mathfrak r_R=\lim_nE_{Q_{H_n,w_R}}R_{T_R}
       \asymp_f\frac{\chi_R^2}{R^3},\qquad
 M_R^2/\mathfrak r_R\le C_f/\chi_R\longrightarrow0 .
 \tag{CDS22}
\]

The deterministic original-graph quantity \(\mathcal L_{R,n}\)
converges to \(\mathcal L_R\), since it uses finitely many spin
correlations at fixed \(R\). The finite original Binder numerator
\(K_{R,n}\) converges to \(B_R=-\kappa_{4,\mu}(X_R)\), and
\(v_n\to1\). Define only the ordered lower expectation

\[
 \mathfrak m_R=
 \liminf_{n\to\infty}
       E_{Q_{H_n,w_R}}\mathcal M_{C,n}.
 \tag{CDS23}
\]

It is finite: CDS15 bounds it by original-row products at the
finitely many chosen core connectors. No limiting full component
or limiting interpolation indexed by that component is asserted.

For sufficiently large \(R\), CDS21 gives

\[
 \boxed{\quad
 \frac{B_R}{2}
 +\frac{2\lambda_{\beta_c}}{3\tanh\beta_c}\mathcal L_R
 +\mathfrak m_R
 \ge
 \frac{\lambda_{\beta_c}p_{\beta_c}}{30}\mathfrak r_R
 \ge c_{f,\beta_c}\frac{\chi_R^2}{R^3}.
 \quad}
 \tag{CDS24}
\]

Thus a small Binder branch cannot simultaneously make both
local mixed budgets small compared with the paid reference.
Section 9 also identifies an unavoidable local contribution in
the original adjacent budget; CDS24 therefore remains a necessary
budget inequality rather than a macroscopic Binder certificate.

By MD23, for every prescribed \(0<\delta<2/3\), one can choose
a fixed positive susceptibility threshold on a set of dyadic
indices of lower density at least \(\delta\). On those radii
the last right side in CDS24 has a fixed positive lower bound.
If \(B_R\to0\) along a subfamily of those radii, the sum of the
other two terms must retain a fixed positive lower bound there.
This does not assert that a particular one of the two budgets
has positive lower density on its own, nor that an arbitrary
vanishing-Binder subsequence must intersect the selected set.

The same ordered free exhaustion applies to CDS16 and to the
positive-surplus choice in CDS28. The remaining scale estimate
is a positive original-current average of \(\mathfrak S_T\),
which would give the needed star-gain expectation. Neither
CDS24's cancellation dichotomy nor the coarse composition
CDS32--CDS33 supplies that estimate.

## 8. Advantages over the earlier sufficient certificates

The point of CDS is its exactly normalized physical experiment.

- The surviving source is coupled through two original physical
  edges per chosen connector. This needs neither the internal
  \(C\) susceptibility nor the global Gaussian cut normalizer
  appearing in the earlier [DG] sufficient certificate.
- The contribution in CDS7 includes the nonnegative covariance
  of source-cluster variance with connectivity discarded by
  [KC]. A distinct-cluster lower bound is not a separate premise
  of CDS12--CDS21 or the positive-surplus certificate.
- A separate contact-overlap estimate is not needed to justify
  the simultaneous enhancement: all pair multiplicities and
  the complete partition denominator are included in CDS8.
  CDS25 pays its mixed fourth comparison with the original graph,
  and CDS27--CDS28 uses that comparison to compress positive
  surpluses. The coarse aggregate version CDS32 is provably
  nonpositive, as shown in CDS33; it is no longer an open
  smallness route.

These are alternative sufficient routes. The new star
certificate is not claimed to dominate the older certificates
numerically, and a large full deletion response need not be
captured by the retained stars. The earlier CE local
modification can leave exposed neighbors with little actual
complement mass; CDS17 explicitly retains their true \(D\)
rows and does not ignore that loss.

The original positive Binder, complete conformal scaling
limit, uniqueness, and pure-power normalization remain open.

## 9. Continuation: mixed tensor order and positive-surplus compression

Date: 2026-10-29 (UTC). The newly read session-6
[relative-fourth-deficit-certificates][RF], Section 4, points to
[physical-defect-anchors][PA], PA4--PA8, and to the published
Camia--Jiang--Newman theorem [CJN]. The primary Theorem 1,
equation (7), is occurrence-wise: on any finite zero-field
ferromagnetic pair graph, each entry of the nonnegative tensor
\(-\kappa_4(\sigma_i,\sigma_j,\sigma_u,\sigma_v)\) is nondecreasing
in each coupling. Repeated sites are explicitly included.
Section 4 supplies the endpoint and repeated-occurrence
extensions. This is the mixed tensor theorem itself; no mixed
coefficient order is inferred from a scalar polynomial inequality.

### A paid original-graph bound for the entire path

For each fixed record, realize \(\mu_{\lambda,C}\) as the
physical subgraph on all vertices of \(H\), using CDS9. Its
couplings are no larger than the original couplings. The
cumulants of the observables supported on \(D\) agree with
those of its exact marginal. Therefore, for every selected pair,

\[
 \boxed{\quad
 0\le d_{uv}(\lambda)
 \le-\kappa_{4,H}(F,F,\sigma_u,\sigma_v)
 \le d^H_{uv}:=-\kappa_{4,H}(X,X,\sigma_u,\sigma_v).
 \quad}
 \tag{CDS25}
\]

The final step expands the two source slots and uses entrywise
tensor positivity together with \(0\le w\mathbf1_D\le w\).
It is valid for a record-dependent \(F\) because the comparison
is made separately at each fixed record. In particular

\[
 \mathcal M_C\le
       \lambda_\beta\sum_{x\in\Gamma_C}d^H_{u_xv_x}.
 \tag{CDS26}
\]

No centered-plus cumulant or arbitrary conditional-field order
is used.

### Positive thermal surplus can be compressed without an overlap cost

Use a new pair choice in this subsection. Define

\[
 s_x(C)=
 \max\!\left(\{0\}\cup
 \{\,2c_u^Dc_v^D-d^H_{uv}:
             u,v\in N_H(x)\cap D,\ u\ne v\,\}\right),
 \qquad
 \mathfrak S_T(C)=\sum_{x\in C\cap T}s_x(C).
 \tag{CDS27}
\]

At each vertex choose a maximizing pair only when \(s_x>0\),
with a fixed tie rule; call the corresponding gain
\(\Delta_C^{\rm sur}\). At every point of this simultaneous
physical path, CDS11 and CDS25 give the individual derivative
lower bound \(2c_u(\lambda)c_v(\lambda)-d_{uv}(\lambda)\ge s_x\).
Thus

\[
 \boxed{\quad
 \lambda_\beta\mathfrak S_T(C)
       \le\Delta_C^{\rm sur}\le\delta_C,\qquad
 E_Q\mathfrak S_T\le\frac{K}{2v\lambda_\beta}.
 \quad}
 \tag{CDS28}
\]

For \(v\le1\), the actual original-source response consequently
obeys
\[
 1-\operatorname{Var}_{\mu_{H,tX}}X/v
       \ge b_t\lambda_\beta E_Q\mathfrak S_T,\qquad t>0 .
\]
The summation is now justified even with repeated endpoint
pairs and shared clusters: the lower bound holds throughout
the fully normalized path, not only at its initial point.

The surplus has the equivalent original-thermal interpretation
\[
 2c_u^Dc_v^D-d^H_{uv}
 =\operatorname{Cov}_H(X^2,\sigma_u\sigma_v)
       -2(c_uc_v-c_u^Dc_v^D).
\]
It retains an original thermal signal after charging the actual
complement row loss. A lower bound on its original-current
average remains open. The new choice does not alter the
maximal-product choice or the valid identities in Section 6.

### Why a coarse reduction to CE's adjacent budget does not close it

For a fixed nonnegative mixed fourth contraction \(q(t)\), vary
one edge through \(t=\tanh J_e\in[0,1]\), holding all other
couplings fixed. Zero-field moments are affine in \(t\) divided
by \(1+gt\), where \(g\ge0\) is that edge's correlation at zero
coupling. Hence
\[
 q(t)=\frac{a+bt+ct^2}{(1+gt)^2}.
\]
Positivity gives \(a\ge0\), and CJN gives
\(q'(0)=b-2ga\ge0\), so \(b\ge0\). Therefore
\[
 \boxed{\qquad q(1)\le t^{-2}q(t),\qquad 0<t\le1. \qquad}
 \tag{CDS29}
\]
Indeed \((a+bt+ct^2)/t^2\) is nonincreasing, and the denominator
at \(t=1\) is no smaller than at \(t\). The limit \(t=1\)
identifies the two spins; all finite-spin moments converge.

For an original edge \(x\sim u\), first increase that edge to
infinity, identify \(\sigma_u=\sigma_x\), and then use CDS29.
For distinct neighbors \(u,v\) of \(x\) this proves
\[
 d^H_{uv}\le
 \theta^{-2}\min\{d^H_{xu},d^H_{xv}\}
 \le\frac1{2\theta^2}\sum_{y\sim x}d^H_{xy}.
\]
The same identification and
\(-\kappa_4(X,X,\sigma_x,\sigma_x)=2c_x^2\), with GKS for the
increased-coupling row, give
\[
 d^H_{xy}\ge2\theta^2c_x^2,\qquad y\sim x .
 \tag{CDS30}
\]

Combining the first comparison with the original visit identity
and CDS26 pays the path budget by CE's original adjacent one:
\[
 \boxed{\quad
 E_Q\mathcal M_C\le
       \frac{\lambda_\beta}{2\theta^2}\mathcal L_T,\qquad
 \mathcal L_T\ge\frac25\theta^4 E_QR_T .
 \quad}
 \tag{CDS31}
\]
The second inequality uses six neighbors and
\(E_QR_T\le30\theta^{-2}v^{-1}\sum_{x\in T}c_x^4\).
Both estimates are unconditional and use only original-graph
mixed coefficients.

For the maximal-product choice of Section 6, the resulting
valid lower bound is
\[
 E_Q\Delta_C^\star\ge
 \frac{\lambda_\beta p_\beta}{15}
        (E_QR_T-120\theta^{-2}M^2)
 -\lambda_\beta\left(\frac2{3\theta}
                      +\frac1{2\theta^2}\right)\mathcal L_T.
 \tag{CDS32}
\]
This particular composed estimate cannot certify a positive
gain. By CDS31, its right side is at most
\[
 \frac{\lambda_\beta}{15}
           (p_\beta-3\theta^2)E_QR_T\le0 .
 \tag{CDS33}
\]
The explicit surgery constant satisfies \(p_\beta\le\theta^2\):
for \(\beta\le1\), use
\(p_\beta\le(\beta^2/2)^{244}\le\beta^2/4\le\tanh^2\beta\);
for \(\beta\ge1\), use
\(p_\beta\le e^{-600\beta}<1/4<\tanh^2\beta\).
Thus the obstruction is to this coarse composition of estimates,
not to the actual star gain or the sharper positive surplus
CDS27--CDS28. A vanishing scalar Binder does not erase the
adjacent tensor's unavoidable local contribution.

All comparisons above are finite and survive the same ordered
exhaustion as Section 7. For fixed \(R,T_R\), the original mixed
coefficients have their ordinary free limits; expectations of
record-dependent surpluses can be retained as liminf statements.
No limiting infinite component is constructed.


## Sources and reading scope

- [CE], CE1--CE28, supplies the original law, exact source-loss
  expectation, uncontracted row-loss identity, local exposure
  payment, and positive-core scale. Its unchanged proofs are
  used rather than re-audited.
- [KC], KC17--KC19 supplies the exact free-FK covariance
  identity in CDS7; KC30--KC34 supplies the original pressure
  consequence in CDS16. The present simultaneous pair
  interpolation is derived independently of KC's overlap
  estimate.
- [MC], read in full at
  e04d90de706a4a82e89c797d242ee8eb73fbcca2, blob
  d24c1c9f0dea1c8f44e537f83c8ed39f482915c4:
  MC2 and its fixed-original-component normalization give CDS3.
- [MD], read in full at
  1b5a50ee7d692275cce2f1408241dd0b99da4908, blob
  6a8fe833e166e06dbfb56d5fa54e2ded3726c8a6:
  only the finite-prefix mass-record theorem and its
  density-below-\(2/3\) conclusion are used.
- [DG] is cited only to state the scope of the alternative;
  its unchanged determinant proof is not rechecked.
- [RF], read in full at
  83b55f921701dceb94bec7b2797b804cd2b8f675, blob
  33cb3c07ebed69343fdbb5f4b0c07fe9ac720fe4, supplied the
  relevant pointer. [PA], PA2--PA9 and its physical coupling
  proof, was read at 89a25c04e947ccdd0e4eee49ca8d233b15c1842e,
  blob 847e93126c2a1233aa90015e703dc692f336c22b. The primary
  [CJN] Theorem 1/(7), its nonnegative contraction (18), and
  Section 4's endpoint/repeated-occurrence proof were read.
  The published occurrence-wise theorem is adopted; its
  combinatorial proof is not claimed as a new result or a
  newly independent audit. CDS25--CDS33 are the applications
  and finite derivations made here.

The two-edge spin sum is elementary. The additions are its
use for one original deleted current component, the
simultaneous bounded-degree physical path, and the local
mixed-response inequality CDS21/CDS24 with CE's already paid
exposure term. No formal certification or literature-priority
claim is made.

[CE]: current-exposure-budget.md
[KC]: fk-cut-contact.md
[DG]: two-channel-deletion.md
[MC]: https://github.com/TheorySwampland/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/mixed-current-budget.md
[MD]: https://github.com/TheorySwampland/ising-model-cache/blob/1b5a50ee7d692275cce2f1408241dd0b99da4908/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/mass-record-density.md
[RF]: https://github.com/TheorySwampland/ising-model-cache/blob/83b55f921701dceb94bec7b2797b804cd2b8f675/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/relative-fourth-deficit-certificates.md
[PA]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-10/work/physical-defect-anchors.md
[CJN]: https://arxiv.org/html/2207.12247v2

