# Original-graph diagrams for repeated FK cut contacts

Date: 2026-10-29 (UTC). Continuation baseline:
main@0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12.
The unit ENTRY was reread in full. These are exploratory author
derivations, not independent review or a priority claim.

## 1. Result and scope

The quadratic contact budget in [KC](fk-cut-contact.md) samples a
free FK configuration on the actual complement of one original
sourced-plus-vacuum current component. It cannot be factored from
that component. This note gives an unconditional upper bound for
the budget by a diagram in the undeleted graph.

The first step reveals one FK cluster, using the free conditional
law on its complement. It bounds two distinct, source-weighted
clusters by a product of original weighted three-point connection
kernels. The second step pays the two current visits with CE8.
Cluster signs and Cauchy--Schwarz then replace those three-point
kernels by explicit original two-point and mixed-fourth data.

The resulting finite certificate needs no independence of the
current component and the induced-domain FK law. Its critical
upper bound is of order \(\chi_R(1+\log R)\). This gives a
quantitative Binder lower bound if the first-contact retention
premise is paid, but does not give a uniform Binder floor. A
sharper weighted FK three-point bound would improve this
particular route. Such a bound is stated as an additional
premise, not imported from Bernoulli percolation.

## 2. The finite original experiment

Let \(H\) be a finite nearest-neighbor subgraph of \(\mathbb Z^3\)
with coupling \(\beta>0\) on every present edge and zero field.
Keep a nonnegative, nonzero source
\[
 X=\sum_z w_z\sigma_z,\quad
 v=\mu_HX^2,\quad
 G_{xy}=\mu_H(\sigma_x\sigma_y),\quad
 c_x=\mu_H(X\sigma_x),\quad K=-\kappa_{4,H}(X).
 \tag{OD1}
\]
Vertices outside the source support have weight zero.
No restricted source will be renormalized.

The original probability \(Q=Q_{H,X}\) chooses the ordered source
pair \(a,b\) with weight \(w_aw_bG_{ab}/v\), then a current with
sources \(a,b\) and an independent sourceless current. Let \(C\)
be their complete source component and \(D=H\setminus C\).
Repeated source marks and their zero-source interpretation are
retained as in CS/CE.

Given \(C\), sample the free FK-Ising measure \(\phi_D\).
For an FK cluster \(A\subset D\), put \(m_A=\sum_{z\in A}w_z\).
Let \(T\) be a deterministic set of possible connector vertices.
With \(\theta=\tanh\beta\), define
\[
 n_T(A,B)=\sum_{x\in C\cap T}
       \mathbf1_{\{N_H(x)\cap A\ne\varnothing\}}
       \mathbf1_{\{N_H(x)\cap B\ne\varnothing\}},
 \qquad A\ne B,
\]
\[
 \begin{aligned}
 I_T(C)&=E_{\phi_D}\sum_{A\ne B}m_Am_B\theta^2n_T(A,B),\\
 O_T(C)&=E_{\phi_D}\sum_{A\ne B}m_Am_B\theta^4n_T(A,B)^2,\\
 \mathcal K_T(C)&=E_{\phi_D}\sum_{A\ne B}m_Am_B
            \frac{\theta^2n_T(A,B)}{1+\theta^2n_T(A,B)}.
 \end{aligned}
 \tag{OD2}
\]
The pairs are ordered. These are exactly KC's singleton
quantities, with connectors restricted to \(T\).
The unchanged normalized cut comparison gives
\[
 \mathcal K_T(C)\le
   \operatorname{Var}_{\mu_H}\!\left(\sum_{z\in D}w_z\sigma_z\right)
       -\operatorname{Var}_{\mu_D}\!\left(\sum_{z\in D}w_z\sigma_z\right)
 \le v-v_D,
 \quad
 E_Q\mathcal K_T\ge\frac{i_T^2}{i_T+o_T},
 \tag{OD3}
\]
where \(i_T=E_Q I_T\), \(o_T=E_Q O_T\), and
\(v_D=\mu_D(\sum_{z\in D}w_z\sigma_z)^2\).

## 3. Two distinct clusters can be bounded after revealing one

For any free graph \(L\subset H\), define its weighted
three-point connection kernel
\[
 T_L(x,y)=
 E_{\phi_L}\!\left[m_{\mathcal C_L(x)}
                       \mathbf1_{\{x\leftrightarrow y\}}\right]
 =\sum_{z\in L}w_z\,\phi_L(x,y,z\text{ in one cluster}).
 \tag{OD4}
\]
It is symmetric, nonnegative, and increasing when vertices or
couplings are added, with the original source coefficients kept.
An absent endpoint gives value zero.

For four endpoints in \(L\), let
\[
 \begin{split}
 B_L(u,u';z,z')=
 E_{\phi_L}\big[
 m_{\mathcal C_L(u)}m_{\mathcal C_L(z)}
 \mathbf1_{\{u\leftrightarrow u',\,z\leftrightarrow z',\,
                         u\not\leftrightarrow z\}}\big].
 \end{split}
\]
Then
\[
 \boxed{\quad
 B_L(u,u';z,z')\le T_L(u,u')T_L(z,z')
                       \le T_H(u,u')T_H(z,z').
 \quad}
 \tag{OD5}
\]

To prove the first inequality, reveal the complete cluster
\(A=\mathcal C_L(u)\), including its closed boundary. Conditional
on that cluster, the remaining bonds have precisely the free FK
law on \(L\setminus A\). Hence the left side is
\[
 E_{\phi_L}\!\left[
 m_A\mathbf1_{\{u'\in A,\ z,z'\notin A\}}
                      T_{L\setminus A}(z,z')\right].
\]
Free-domain monotonicity bounds the last kernel by \(T_L(z,z')\).
The remaining expectation is at most \(T_L(u,u')\).
This argument also covers repeated endpoints: if they force both
clusters to coincide, the left side is zero.

The product in OD5 is an upper bound after conditioning on the
first cluster. It is not a claim that two clusters in one
configuration are independent.

## 4. The actual overlap budget reduces to an original diagram

Put
\[
 L_H(x,y)=
   \sum_{u\in N_H(x)}\sum_{u'\in N_H(y)}T_H(u,u').
 \tag{OD6}
\]
Expanding \(n_T(A,B)^2\) and replacing each neighbor-existence
indicator by its sum of individual neighbor indicators gives,
for every fixed \(C\),
\[
 O_T(C)\le
 \theta^4\sum_{x,y\in T}\mathbf1_{\{x,y\in C\}}L_H(x,y)^2.
 \tag{OD7}
\]
Indeed every term before applying OD5 is a kernel
\(B_D(u,u';z,z')\), with \(u,z\) neighbors of \(x\) and
\(u',z'\) neighbors of \(y\). The four neighbor sums factor after
OD5. Repeated connectors \(x=y\) and repeated neighbor choices
remain included; overcounting only enlarges the upper bound.

CE8, which was proved for the same original current law, says
\[
 Q(x,y\in C)
 =\frac{2G_{xy}c_xc_y}{v}-E_Q r_{xy}^2,\qquad
 r_{xy}=G_{xy}
        -\mathbf1_{\{x,y\in D\}}G_D(x,y).
 \tag{OD8}
\]
Consequently
\[
 \boxed{
 \begin{aligned}
 o_T
 &\le\theta^4\sum_{x,y\in T}L_H(x,y)^2
       \left(\frac{2G_{xy}c_xc_y}{v}-E_Qr_{xy}^2\right)\\
 &\le\frac{2\theta^4}{v}
          \sum_{x,y\in T}G_{xy}c_xc_y L_H(x,y)^2 .
 \end{aligned}}
 \tag{OD9}
\]
All dependence between \(C\) and the free FK model on \(D\)
has been paid before the original visit identity is used.

There is a convenient nearest-neighbor simplification. If
\(u\sim x\) and \(u'\sim y\), opening those two physical bonds
turns \(\{u,u',z\text{ connected}\}\) into
\(\{x,y,z\text{ connected}\}\). FK positive association and the
single-edge conditional lower bound \(\theta\) imply
\[
 T_H(u,u')\le\theta^{-2}T_H(x,y).
 \tag{OD10}
\]
If the bonds coincide only one is needed; the displayed weaker
bound is still valid. Since the maximum degree is \(\Delta=6\),
\[
 L_H(x,y)\le\Delta^2\theta^{-2}T_H(x,y).
 \tag{OD11}
\]
Thus
\[
 \boxed{\qquad
 o_T\le\frac{2\Delta^4}{v}
         \sum_{x,y\in T}c_xc_yG_{xy}T_H(x,y)^2 .
 \qquad}
 \tag{OD12}
\]
The apparent coupling factors cancel because \(O_T\) already
contains \(\theta^4\). No coupling is set to zero in this
comparison of original FK kernels.

## 5. A bound using only original spin correlations

Write \(d_{xy}=-\kappa_{4,H}(X,X,\sigma_x,\sigma_y)\ge0\).
The kernel in OD4 obeys
\[
 \boxed{
 T_H(x,y)^2\le
 \min\!\left\{
 c_x^2,\ c_y^2,\ 
 G_{xy}\big[vG_{xy}+2c_xc_y-d_{xy}\big]\right\}.}
 \tag{OD13}
\]

The first two bounds follow from OD4 and symmetry. For the last,
Cauchy--Schwarz gives
\[
 T_H(x,y)^2\le G_{xy}\,
 E_{\phi_H}\!\left[
       m_{\mathcal C_H(x)}^2\mathbf1_{\{x\leftrightarrow y\}}\right].
 \tag{OD14}
\]
Expanding the cluster mass squared produces the event that
\(x,y,z,z'\) all belong to one FK cluster. Conditional independent
cluster signs show that its probability is at most
\(\mu_H(\sigma_x\sigma_y\sigma_z\sigma_{z'})\).
This remains true with coincident indices: a connected cluster
contains an even total number of the four marked factors.
After summing the nonnegative source coefficients,
\[
 E_{\phi_H}\!\left[
       m_{\mathcal C_H(x)}^2\mathbf1_{\{x\leftrightarrow y\}}\right]
 \le\mu_H(X^2\sigma_x\sigma_y)
 =vG_{xy}+2c_xc_y-d_{xy}.
 \tag{OD15}
\]
This proves OD13. No three-point product inequality is needed.

Define the entirely original-graph quantity
\[
 \mathcal D_T(H)=\frac1v\sum_{x,y\in T}c_xc_yG_{xy}
       \min\!\left\{c_x^2,c_y^2,\,
              G_{xy}[vG_{xy}+2c_xc_y-d_{xy}]\right\}.
 \tag{OD16}
\]
Equations OD12--OD13 give the paid overlap bound
\[
 \boxed{\quad o_T\le 2\Delta^4\,\mathcal D_T(H).\quad}
 \tag{OD17}
\]
The mixed fourth term can be retained with its favorable sign.
A coarser version involving only two-point data is
\[
 \mathcal D_T(H)\le
   \sum_{x,y\in T}c_xc_yG_{xy}^3
       +\frac2v\sum_{x,y\in T}c_x^2c_y^2G_{xy}^2 .
 \tag{OD18}
\]
The minimum in OD16 is useful at short distances. For example,
at \(x=y\), \(d_{xx}=2c_x^2\) and the exact summand is
\(c_x^4/v\), not the larger diagonal term \(c_x^2\) allowed by
the coarser OD18.

## 6. A finite Binder certificate with the overlap paid

The unchanged current variance-loss identity from MC gives
\[
 E_Q(v-v_D)=\frac{K}{2v}.
 \tag{OD19}
\]
Combining it with OD3 and OD17 proves
\[
 \boxed{\quad
 K\ge
 \frac{2v\,i_T^2}{i_T+2\Delta^4\mathcal D_T(H)}.
 \quad}
 \tag{OD20}
\]
Zero denominators are interpreted as zero. The first-contact
quantity is still the one sampled in the actual complement.

For comparison with the earlier deficit decomposition, let
\[
 S_T(C)=\sum_{x\in C\cap T}
       \sum_{\substack{u,z\in N_H(x)\cap D\\u\ne z}}
 E_{\phi_D}\!\left[
 m_{\mathcal C_D(u)}m_{\mathcal C_D(z)}
                 \mathbf1_{\{u\not\leftrightarrow z\}}\right].
 \tag{OD21}
\]
KC21 gives \(i_T\ge a_T:=\theta^2E_QS_T/9\). The right side
of OD20 is increasing in \(i_T\), so
\[
 K\ge
   \frac{2v\,a_T^2}{a_T+2\Delta^4\mathcal D_T(H)}.
 \tag{OD22}
\]
This replaces KC32's separate unknown quadratic-overlap
expectation by explicit original spin data. It does not pay
the first-contact retention premise. CE pays exposure only;
retained free rows and distinct-cluster contact are still
needed for a useful \(a_T\).

The new [current star decimation](current-star-decimation.md)
is a different sufficient route. It retains thermal covariance
within an existing FK cluster, which OD2 discards. Its physical
interpolation avoids a separate cluster-pair overlap premise,
at the cost of a path-integrated local mixed-fourth budget.
Neither certificate is silently substituted for the other.

## 7. Critical scale of the original diagram

Use the prescribed compact smooth nonnegative source
\(w_{R,x}=f(x/R)/\sqrt{\operatorname{Var}(S_f)}\), normalized
in the infinite-volume critical free state. Let \(T_R\) be a
fixed positive-profile core contained in a fixed multiple of
the radius-\(R\) box. Set
\(\rho_R=\sqrt{\chi_R/R^3}\), and first exhaust by free finite
graphs \(H\), keeping these coefficients.

The already adopted SP/KC estimates give, at fixed scale,
\[
 c_x\le C_f\rho_R\quad(x\in T_R),\qquad
 r_R:=\lim_H E_Q R_{T_R}(C)
          \asymp_f\frac{\chi_R^2}{R^3},\qquad
 v_H\longrightarrow1 .
 \tag{OD23}
\]
Here \(R_{T_R}\) is KC22's original-row reference restricted
to the core. Define
\(\mathcal B_L=\sum_{|z|\le L}G(z)^2\).
The three-dimensional infrared bound gives
\[
 \sum_{|z|\le C_fR}G(z)^3\le C_f(1+\log R),\qquad
 \mathcal B_{C_fR}\le C_f\sqrt{\chi_R}.
 \tag{OD24}
\]
For the second estimate split at
\(L=\sqrt{\chi_{C_fR}}\): inside \(L\), the infrared bound
sums \(G^2\) to at most \(CL\); outside, use
\(G^2\le(C/L)G\). Fixed-ratio susceptibility comparison
replaces \(\chi_{C_fR}\) by \(C_f\chi_R\).
The endpoint choices \(L<1\) or \(L>C_fR\) are absorbed by
the same bound and the infrared estimate \(\chi_R\le CR^2\).

OD18, \(|T_R|\le C_fR^3\), and OD23 yield
\[
 \begin{aligned}
 \mathcal D_{T_R}
 &\le C_f\left[
      \chi_R(1+\log R)
       +\frac{\chi_R^2}{R^3}\mathcal B_{C_fR}\right]\\
 &\le C_f\chi_R(1+\log R).
 \end{aligned}
 \tag{OD25}
\]
All quantities here are limits of finite original-spin
expressions. The bound is uniform in sufficiently large outer
boxes. No limiting infinite current component is required.

For example, if for some fixed \(\varepsilon>0\) the remaining
first-contact condition
\(\liminf_H E_QS_{T_R}\ge\varepsilon r_R\) holds along specified
scales, OD22 gives there
\[
 \boxed{\qquad
 B_R\ge c_{f,\varepsilon}
       \frac{\chi_R^3}{R^6(1+\log R)} .
 \qquad}
 \tag{OD26: conditional retention}
\]
The same data inserted in KC31 gives a corresponding fixed-time
magnetic response lower bound. OD26 is not an unconditional
improvement of the already existing Binder bounds: its retained
contact premise remains additional. Even with
\(\chi_R\asymp R^2\), this coarse diagram estimate pays only a
logarithmically vanishing floor. It therefore does not close the
uniform-amplitude problem.

## 8. The sharper three-point input that this route would use

One sufficient improvement would be a scale-uniform weighted
bound, in the original graph,
\[
 T_H(x,y)^2\le A\,G_{xy}c_xc_y .
 \tag{OD27: additional premise}
\]
It would give directly
\[
 o_T\le\frac{2\Delta^4A}{v}
                  \sum_{x,y\in T}c_x^2c_y^2G_{xy}^2.
 \tag{OD28: conditional}
\]
Under the same first-contact retention condition as OD26, the
critical consequence is
\[
 B_R\ge c_{f,\varepsilon,A}\,
       \frac{\chi_R^2}{R^3(1+\mathcal B_{C_fR})}.
 \tag{OD29: conditional}
\]
Thus a positive lower bound for the corresponding original
replica-overlap ratio, together with OD27 and retained contact,
would pay this certificate. None of these extra premises is
deduced from the positive-density reference alone.

For clarity, a uniform unweighted inequality
\[
 \phi_H(x,y,z\text{ connected})^2
       \le A\,G_{xy}G_{xz}G_{yz}
 \tag{OD30: stronger additional premise}
\]
would imply OD27: sum its square-root bound with weights \(w_z\)
and use
\(\sum_z w_z\sqrt{G_{xz}G_{yz}}\le\sqrt{c_xc_y}\).
OD30 is not assumed in OD5--OD26.

The primary source [EGPS], Section 4.6.1, explicitly distinguishes
the proved Bernoulli three-point bound from its unavailable
FK-Ising counterpart, then uses an even four-point spin bound
instead. Its Proposition 4.11 and proof are valid through cluster
signs and the Lebowitz inequality; OD14--OD15 uses that elementary
even-point mechanism on the actual finite graph. Neither
Bernoulli BK nor a conjectured FK three-point inequality has been
inserted into the overlap calculation.

## 9. Sources and remaining scope

- [FK cut contact](fk-cut-contact.md), KC13--KC24 and KC28--KC35:
  the normalized singleton-cut experiment, the saturation
  inequality, the first-contact deficits and the critical
  original-row reference. Their unchanged proofs are adopted.
- [Current exposure budget](current-exposure-budget.md), CE8:
  the exact original two-site current-visit identity, including
  repeated sites. It is applied only after the induced FK law
  has been bounded by OD5.
- Session 3, [mixed current budget][MC], MC3--MC15, read in full
  in the preceding continuation: the same original-current
  variance-loss normalization used in OD19.
- [Spatial pressure response](spatial-pressure-response.md):
  the original-source row bound, infrared input and fixed-ratio
  susceptibility comparison used in OD23--OD25.
- [EGPS], Section 4.6.1 and Proposition 4.11/proof, opened at
  the precise needed scope in this continuation; Section 5.4's
  current/FK coupling and the limited BK-type statements were
  also inspected. No high-dimensional estimate, full BK
  inequality or FK three-point product bound is adopted.

The new contribution is the conditioned cluster-revelation
reduction of the actual quadratic contact budget to original
spin data, and its explicit finite and critical consequences.
The full Ising conformal-limit proposition, a uniform Binder
floor, and a sufficient retained-contact bound remain open.

[MC]: https://github.com/TheorySwampland/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/mixed-current-budget.md
[EGPS]: https://arxiv.org/html/2510.23423v2
