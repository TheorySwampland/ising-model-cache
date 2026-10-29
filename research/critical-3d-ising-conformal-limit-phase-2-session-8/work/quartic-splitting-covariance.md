# Quartic splitting covariance: replica rotation, bridges, and the remaining cycle geometry

Date: 2026-10-28, America/Los_Angeles. Ninth exploration batch.
Starting repository revision: 534333a2609094e7afb9df3a50a9d7817a4a6dd9.
The preceding AQS note was published in
ee7b1254488cc5b0127ad6350232ca9352404b52.
Status: author derivations, with inherited inputs identified explicitly;
not independently reviewed or formally certified. No literature novelty
claim is made.

## 1. Result and scope

This advances the total-current variables \(Y_u\) from
[augmented-quartic-splitting.md](augmented-quartic-splitting.md), abbreviated
AQS. Fix \(g>0\), the prior
\(\rho_g(dt)\propto e^{-g(t^2-1)^2}dt\), and the actual critical coupling
\(\beta_c(g)\) in dimension three. The identities below are finite-graph
identities for this physical model. The constants are independent of the
finite volume; the same algebra also applies at other positive couplings.

There is a corrected two-mark quantity \(T_{uv}\), using source
allocations \((x+u+v+y,u+v)\), for which:

1. An exact replica rotation represents
   \(T_{uv}-Y_uY_v\) as a covariance in a positive, explicitly specified
   measure with the total current fixed.
2. \(T_{uv}=Y_uY_v\) whenever a unit-current bridge separates \(u,v\).
   This permits arbitrary cycles elsewhere.
3. With bounded degrees at bridge endpoints, that covariance decays
   exponentially in the number of separating bridges, including when
   arbitrary cyclic components lie between them.
4. If the relevant occupied component is a forest, the covariance is
   nonnegative, so \(Y_uY_v\le T_{uv}\).

After averaging, these give a physical two-point/four-point kernel plus
an explicit error supported on source-connected double-connection or
bridge-scarcity events. AQS moments pay the weights in that error.
This is a spatial covariance estimate on an actual class of current
geometries. It does not establish that those geometries predominate at
criticality.

The remaining gap is the cyclic geometry of the total current. A
nearest-neighbour theta graph below shows precisely why the elementary
FKG proof valid on forests does not extend automatically through the
source-parity constraint. No assertion is made that association fails
on every cyclic graph, or that another proof cannot handle it.

### Inputs and sources

We use the raw-current weights, total-current density identity, global
degree moments, and bounds on \(Y_u\) proved in AQS; their unchanged
proofs are not rechecked here. The only switching input used to bound
the new two-mark quantity is GPPS,
[arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2),
Theorem 3.12/Corollary 3.15, with the full source multiplicities retained.
The Wick upper bound is QCP4. The association argument uses the FKG
lattice inequality of
[Fortuin–Kasteleyn–Ginibre, CMP 22 (1971), 89–103](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf);
the required lattice conditions are verified below. The replica
rotation, bridge factorization, and transfer estimate are derived here.

## 2. The corrected total-current two-mark quantity

All four sites \(x,y,u,v\) are distinct. Write \(A=\delta_x+\delta_y\).
The base law is
\[
 \mathbb P=\mathsf P^{xy}\otimes\mathsf P^0,\qquad
 N=n_1+n_2,\qquad \mu_0=\operatorname{Law}_{\mathbb P}(N).
 \tag{QSC1}
\]
For a fixed total current \(N\), let
\[
 W_0(N)=\sum_{n_1+n_2=N}w^{xy}(n_1)w^0(n_2),
\]
\[
 W_u(N)=\sum_{n_1+n_2=N}w^{xu}(n_1)w^{uy}(n_2),\qquad
 W_v(N)=\sum_{n_1+n_2=N}w^{xv}(n_1)w^{vy}(n_2),
\]
\[
 W_{uv}(N)=\sum_{n_1+n_2=N}w^{xuvy}(n_1)w^{uv}(n_2).
 \tag{QSC2}
\]
Each weight vanishes unless its own source-parity constraints hold.
The source sums in the last line are multiplicity sums. On the support
of \(W_0\), define
\[
 Y_u=W_u/W_0,\qquad Y_v=W_v/W_0,\qquad T_{uv}=W_{uv}/W_0.
 \tag{QSC3}
\]
The first two agree with AQS21. Directly summing the weights gives
\[
 \mathbb E_{\mu_0}T_{uv}
 =:k_{uv}
 =\frac{G(u,v)\langle\varphi_x\varphi_u\varphi_v\varphi_y\rangle}
        {G(x,y)}.
 \tag{QSC4}
\]
Consequently QCP's Wick bound implies
\[
 k_{uv}\le\mathcal K_{uv}:=
 G(u,v)^2+
 \frac{G(u,v)}{G(x,y)}
       \big(G(x,u)G(v,y)+G(x,v)G(u,y)\big).
 \tag{QSC5}
\]

For comparison with AQS's augmented spaces, set
\(C=A+2\delta_u+2\delta_v\). GPPS changes allocation \((C,0)\) to
\((x+u+v+y,u+v)\) on the event that the two designated new labels
\(u_*,v_*\) are connected. Thus \(T_{uv}\) is the conditional expectation,
given \(N\) under the base raw law, of
\[
 q(d_u(n_1))q(d_v(n_1))\,
 \rho^{C,0}_{n_1,n_2}(u_*\leftrightarrow v_*),
 \qquad q(m)=M_{m+2}/M_m.
 \tag{QSC6}
\]
The event in (QSC6) is different from requiring both marks to connect
to \(y\). No equality with \(Y_uY_v\) is presumed. The moment-ratio
monotonicity used in AQS gives the useful pointwise bounds
\[
 0\le Y_z(N)\le Q_z(N):=q(d_z(N)),\qquad
 0\le T_{uv}(N)\le Q_u(N)Q_v(N).
 \tag{QSC7}
\]

## 3. An exact positive measure after rotating two replicas

Take independent single-site variables \(\phi,\chi\) with prior
\(\rho_g\), and rotate
\[
 s=(\phi+\chi)/\sqrt2,\qquad t=(\phi-\chi)/\sqrt2.
 \tag{QSC8}
\]
Their joint prior \(\widetilde\rho_g\) has density proportional to
\[
 \exp\left\{
 -\frac g2(s^4+t^4)-3g s^2t^2+2g(s^2+t^2)
 \right\}.
 \tag{QSC9}
\]
It is even in each coordinate and symmetric under \(s\leftrightarrow t\).
Let \(\widetilde\rho_g^+\) be the law of \((|s|,|t|)=(a,b)\), and put
\[
 \widetilde M_{r,\ell}
 =\int a^r b^\ell\,\widetilde\rho_g^+(da\,db).
\]
These positive mixed moments are finite for all nonnegative indices.

For fixed \(N\) with \(W_0(N)>0\), introduce edge counts
\[
 0\le j_e\le N_e,\qquad \partial j=\{x,y\}.
\]
Define a probability measure \(\Pi_N\) on \(j\) and positive amplitudes
\((a_z,b_z)\) by the weight
\[
 \prod_e\binom{N_e}{j_e}
 \prod_z
 a_z^{d_z(j)+A_z}
 b_z^{d_z(N)-d_z(j)}
 \prod_z\widetilde\rho_g^+(da_z\,db_z),
 \tag{QSC10}
\]
restricted to the displayed parity condition. All amplitude exponents
are even. Set
\[
 B_z=(a_z^2-b_z^2)/2.
 \tag{QSC11}
\]

**Proposition 1 (rotated covariance identity).**
\[
 Y_u(N)=\Pi_N[B_u],\qquad
 Y_v(N)=\Pi_N[B_v],\qquad
 T_{uv}(N)=\Pi_N[B_uB_v].
 \tag{QSC12}
\]
In particular,
\[
 T_{uv}(N)-Y_u(N)Y_v(N)
       =\operatorname{Cov}_{\Pi_N}(B_u,B_v).
 \tag{QSC13}
\]

*Proof.* Remove the common factor
\(c(N)=\prod_e\beta^{N_e}/N_e!\) from all four weights. Their remaining
integrals have common edge polynomial
\[
 \prod_{zw}(\phi_z\phi_w+\chi_z\chi_w)^{N_{zw}}
 =\prod_{zw}(s_zs_w+t_zt_w)^{N_{zw}}.
\]
The source factors are respectively
\(\phi_x\phi_y\), \(\phi_x\chi_y\phi_u\chi_u\),
\(\phi_x\chi_y\phi_v\chi_v\), and
\(\phi_x\phi_y\phi_u\chi_u\phi_v\chi_v\).

Now \(\phi_z\chi_z=(s_z^2-t_z^2)/2\). Terms containing
\(s_xt_y\) or \(t_xs_y\) vanish by a global flip of one rotated
coordinate. Exchange of \(s,t\) shows that the four source integrals
reduce, with the same normalization, to
\[
 s_xs_y,\quad s_xs_yB_u,\quad s_xs_yB_v,\quad
 s_xs_yB_uB_v.
\]
Expanding the edge polynomials and integrating the coordinate signs
leaves exactly the positive measure (QSC10). Division by its
normalizer proves (QSC12). \(\square\)

This is a fixed-total-current representation. Its colour counts are
the rotated counts \(j\), not the original \(n_1\), and
\(\widetilde\rho_g\) is not a product of two scalar quartic priors.

## 4. Exact factorization at a unit-current bridge

The occupied support graph has an edge wherever \(N_e>0\).
The current multigraph has \(N_e\) copies of that edge.
A *unit-current bridge* is a bridge of the support graph with \(N_e=1\);
equivalently it is a bridge of the current multigraph.

**Proposition 2 (unit bridge identity).** If a unit-current bridge
separates \(u,v\), then
\[
 \boxed{\qquad Y_u(N)Y_v(N)=T_{uv}(N).\qquad}
 \tag{QSC14}
\]
The identity also holds when \(u,v\) lie in different occupied components.

*Proof.* For any support bridge \(e\), delete it and let \(S\) be either
side of the cut. The parity constraint in (QSC10) fixes
\[
 j_e\equiv\sum_{z\in S}A_z\pmod2.
 \tag{QSC15}
\]
Also \(\partial N=\{x,y\}\), so the right side has the same parity as
\(N_e\). If \(N_e=1\), the only possible rotated count is \(j_e=1\).
The edge contributes a fixed amplitude power at each endpoint.
Every remaining factor in (QSC10) lies on just one side of the cut.
The two sides therefore become independent, with no residual random
separator variable. Equation (QSC13) gives (QSC14).

Different occupied components factor directly in (QSC10). At most one
component contains the sources \(x,y\). A component without sources is
symmetric under exchange of the two rotated coordinates, so its
one-point \(B\)-expectation is zero. Hence the same identity holds for
different components. \(\square\)

This proof does not require a forest away from the separating edge.
It also identifies the exact source-pairing operation that is harmless:
the colour crossing the cut is forced, rather than freely re-sampled.

If \(u,v\) are connected and no unit-current bridge separates them,
the edge version of Menger's theorem gives two edge-disjoint \(u\)-\(v\)
paths in the current multigraph. Denote this event by
\(u\Leftrightarrow_N v\). Thus the defect in (QSC13) is supported on
double-connection geometries, apart from the zero defect between
different components.

## 5. Quantitative decay through multiple bridges

A support bridge with \(N_e>1\) leaves a random separator count. It
still gives contraction when the incident degrees are bounded.
The constants can be stated using a finite mixed-moment catalogue.
For an integer \(D\ge1\), define
\[
 \mathcal I_D=\{(r,\ell):r,\ell\in2\mathbb N_0,\ r+\ell\le D+1\},
\]
\[
 m_D=\min_{\mathcal I_D}\widetilde M_{r,\ell},\qquad
 M_D=\max_{\mathcal I_D}\widetilde M_{r,\ell},
\]
\[
 L_D=\frac12\max_{\mathcal I_D}
       \frac{\widetilde M_{r+2,\ell}+\widetilde M_{r,\ell+2}}
            {\widetilde M_{r,\ell}},\qquad
 \theta_D=1-(m_D/M_D)^4.
 \tag{QSC16}
\]
Including \((0,0)\) ensures \(0<m_D\le1\le M_D<\infty\).
Thus \(0\le\theta_D<1\).

**Proposition 3 (bridge-count covariance decay).** Suppose \(b\ge1\)
support bridges separate \(u,v\), and the degrees \(d_z(N)\) are at
most \(D\) at \(u,v\) and at both endpoints of these selected bridges.
Then
\[
 \left|T_{uv}(N)-Y_u(N)Y_v(N)\right|
       \le4L_D^2\theta_D^{\,b-1}.
 \tag{QSC17}
\]
The selected bridges need not be consecutive in the full bridge
decomposition. Arbitrary cyclic components and additional bridges may
lie between them; no degree bound is imposed on those interiors.

*Proof.* Order the selected bridges \(e_1,\ldots,e_b\) from \(u\) to
\(v\). Their removal divides the relevant connected component into
blocks. Write \(J_i=j_{e_i}\). Each \(J_i\) ranges over the chain
\[
 \{k:0\le k\le N_{e_i},\ k\equiv N_{e_i}\pmod2\}.
\]
After summing all interior colours and integrating amplitudes, the
law of \(J_1,\ldots,J_b\) is a one-dimensional positive transfer law.
Source parity fixes the parities above independently of the values
within each chain.

Consider an intermediate block with boundary variables \(J_i=r\)
and \(J_{i+1}=s\). In its transfer weight \(K_i(r,s)\), changing \(r,s\)
alters the mixed-moment factors at at most two boundary vertices.
The allowed interior colour assignments remain the same, since the
parities of \(r,s\) remain fixed. All other factors are unchanged.
Therefore there is a positive \(C_i\), independent of \(r,s\), such that
\[
 m_D^2C_i\le K_i(r,s)\le M_D^2C_i.
 \tag{QSC18}
\]
If the boundary vertices coincide, only one factor changes; the
weaker two-factor bounds still apply. Binomial weights of the bridge
counts can be assigned to adjacent one-variable messages.

Every transition after incorporating a positive right message \(h\)
has the form
\[
 P_i(r,s)=
 \frac{K_i(r,s)h(s)}{\sum_tK_i(r,t)h(t)}.
\]
Equation (QSC18) implies, for any two rows,
\[
 P_i(r,s)\ge(m_D/M_D)^4P_i(r',s).
 \tag{QSC19}
\]
Hence its total-variation contraction coefficient is at most
\(\theta_D\). This remains true for arbitrarily biased boundary
messages.

Conditioned on the separator counts, different blocks are independent.
The conditional expectation of \(B_z\) at any vertex of degree at most
\(D\), conditioned further on all incident colours, has absolute value
at most \(L_D\) by (QSC16). The same bound survives all subsequent
averaging. Consequently the covariance of \(B_u,B_v\) reduces to the
covariance of two functions, bounded by \(L_D\), of \(J_1,J_b\).
Composing \(b-1\) transitions and using the oscillation bound proves
(QSC17). \(\square\)

This estimates the covariance defect in an intrinsic graph distance:
the number of separating bridges. Euclidean separation alone does not
force that number to be large.

## 6. A coefficientwise inequality on forest supports

**Proposition 4 (forest association).** If the occupied component
containing \(u,v\) is a forest, then
\[
 \operatorname{Cov}_{\Pi_N}(B_u,B_v)\ge0,
 \qquad
 W_u(N)W_v(N)\le W_0(N)W_{uv}(N).
 \tag{QSC20}
\]

*Proof.* On a tree every edge is a support bridge. Equation (QSC15)
therefore fixes the parity of each \(j_e\) separately. The admissible
colour counts form a product of finite chains. After integrating the
amplitudes, their weight is
\[
 \prod_e\binom{N_e}{j_e}
 \prod_z
 \widetilde M_{d_z(j)+A_z,\ d_z(N)-d_z(j)}.
 \tag{QSC21}
\]
For fixed \(D_z=d_z(N)\) and \(A_z\), the function
\[
 r\longmapsto
 \widetilde M_{r+A_z,D_z-r}
 =\int a^{A_z}b^{D_z}(a/b)^r\,\widetilde\rho_g^+(da\,db)
\]
is log-convex on its allowed interval, by Hölder. A log-convex
function of a sum has a log-supermodular weight in its summands.
The edge binomial factors depend on single coordinates only.
Thus (QSC21) satisfies the FKG lattice condition on this product of
chains.

It remains to check monotonicity of the conditional \(B\)-means.
The one-site amplitude density, after multiplying by \(a^r b^\ell\),
has
\[
 \partial_a\partial_b\log f(a,b)=-12gab\le0.
 \tag{QSC22}
\]
It therefore satisfies the continuous FKG lattice condition for the
order \(a\) increasing, \(b\) decreasing. One can obtain this
continuous version by restricting to compact rectangles, discretizing
the positive density, applying the finite FKG inequality, and taking
limits; the quartic tails pay the unbounded moments used here.

Increasing an incident colour count by two tilts this one-site law
by \((a/b)^2\). Both this ratio and \(B=(a^2-b^2)/2\) increase in the
competitive order. Its conditional \(B\)-mean consequently increases.
The tilt is used only when the old exponent of \(b\) is at least two,
so its moments are finite. Given all edge colours, the amplitude pairs
at different vertices are independent. Hence
\[
 \operatorname{Cov}_{\Pi_N}(B_u,B_v)
 =\operatorname{Cov}_{\text{colour law}}
       \big(\Pi_N[B_u\mid j],\Pi_N[B_v\mid j]\big)\ge0
\]
by the just established FKG inequality. \(\square\)

This theorem includes arbitrary edge multiplicities on the forest.
It establishes a genuine restricted case of the candidate
coefficientwise inequality; it is not a use of Ising switching for the
quartic weights.

## 7. Averaged spatial error bounds for the actual current laws

Write \(a_u=G(x,u)G(u,y)/G(x,y)\), as in AQS. The envelope and density
identity imply the following useful extension of AQS's overlap bound:
for every \(p>1\),
\[
 \mathbb E_{\mu_0}(Y_uY_v)^p
       \le C_p\min\{a_u,a_v\}.
 \tag{QSC23}
\]
Indeed,
\[
 (Y_uY_v)^p\le
 Y_uQ_u^{p-1}Q_v^p,
\]
and integration with \(Y_u=a_u\,d\mu_u/d\mu_0\) gives
\[
 a_u\,\mathbb E_{\mathsf P^{xu,uy}}
                 [Q_u^{p-1}Q_v^p]\le C_pa_u.
\]
AQS's all-vertex moment bounds pay this expectation uniformly.
Interchanging \(u,v\) proves (QSC23).

Let \(\mathcal D_{xy;u,v}\) be the event that \(x,y,u,v\) lie in the
same occupied component of \(N\), and that \(u\Leftrightarrow_N v\)
in the current multigraph. Then
\[
 \boxed{\quad
 \mathbb E_{\mu_0}Y_uY_v
 \le \mathcal K_{uv}
 +C_p^{1/p}\min\{a_u,a_v\}^{1/p}
       \mu_0(\mathcal D_{xy;u,v})^{1-1/p}.
 \quad}
 \tag{QSC24}
\]
To prove this, note first that \(Y_uY_v=0\) unless both sites belong to
the source component: otherwise the colour decomposition in \(W_u\)
or \(W_v\) is impossible. Outside \(\mathcal D_{xy;u,v}\), Proposition 2
therefore gives \(Y_uY_v\le T_{uv}\). On the exceptional event, retain
the nonnegative \(Y_uY_v\) term and discard \(T_{uv}\). Equations
(QSC4)–(QSC5) and Hölder with (QSC23) give (QSC24).

There is also a quantitative bridge-scarcity version. Fix a
deterministic finite vertex set \(K\) containing \(u,v\), and let
\(\mathcal H_{K,b}\) be the event that \(u,v\) are connected but fewer
than \(b\) separating support bridges have both endpoints in \(K\).
Let
\[
 \mathcal R_{K,D}=\{\max_{z\in K}d_z(N)>D\},\qquad
 \varepsilon_{K,b,D}=\mu_0(\mathcal H_{K,b}\cup\mathcal R_{K,D}).
\]
The same argument, now using Proposition 3 on the good event, gives
\[
 \mathbb E_{\mu_0}Y_uY_v
 \le\mathcal K_{uv}+4L_D^2\theta_D^{b-1}
 +C_p^{1/p}\min\{a_u,a_v\}^{1/p}
       \varepsilon_{K,b,D}^{\,1-1/p}.
 \tag{QSC25}
\]
AQS already pays the degree part: for every integer \(m\ge1\),
\[
 \mu_0(\mathcal R_{K,D})\le |K|C_mD^{-m}.
 \tag{QSC26}
\]
The sourceless member of the pair has the analogous elementary moment
bound, and \((r+s)^m\le2^{m-1}(r^m+s^m)\) bounds its sum with the
two-source member. No degree estimate is being asserted after
conditioning on bridge endpoints chosen from complete current counts.
The cap is imposed on the entire deterministic set \(K\), which is why
the union bound in (QSC26) is valid.

### 7.1 What the physical correlation kernel contributes

The spin part of (QSC25) has the expected scale-separated form. For
example, suppose \(0<\epsilon\le1/2\) and
\[
 \left|\frac{G(u,v)}{G(x,v)}-1\right|\le\epsilon,\quad
 \left|\frac{G(u,y)}{G(x,y)}-1\right|\le\epsilon,\quad
 \left|\frac{G(v,y)}{G(x,y)}-1\right|\le\epsilon.
\]
Writing \(\tau=G(x,v)/G(x,u)\), direct division of (QSC5) by \(a_ua_v\)
gives
\[
 \mathcal K_{uv}\le a_ua_v(1+4\epsilon+12\tau).
 \tag{QSC27}
\]
Thus the corrected two-mark term produces the appropriate leading
product, with correlation-ratio errors. The new graph-dependent terms
in (QSC24)–(QSC25) are distinct from those spin estimates.

For an annular mixture \(U=\sum_u w_uY_u\), with \(w_u\ge0\) and
\(\sum_u w_ua_u=1\), AQS's diagonal bound and (QSC25) imply
\[
 \operatorname{Var}_{\mu_0}(U)
 \le B\sum_u w_u^2a_u
 +\sum_{u\ne v}w_uw_v
       \big(\mathcal K_{uv}-a_ua_v+\mathcal E_{uv}\big),
 \tag{QSC28}
\]
where \(\mathcal E_{uv}\) is the explicit bridge/concentration error in
(QSC25), with the sets and parameters chosen for that pair. This is
an obtained finite-volume bound. No claim that its geometric error
vanishes at criticality is included.

## 8. Why the forest association proof stops at cycles

The positive representation (QSC10) remains valid on arbitrary graphs.
What fails in the proof of Proposition 4 is the product-of-chains
structure after parity projection.

A concrete nearest-neighbour example has three internally disjoint
paths joining \(x\) and \(y\). One embedding in \(\mathbb Z^3\) is
\[
 x=(0,0,0),\qquad y=(1,1,0),
\]
\[
 P_1:x,(1,0,0),y,\qquad
 P_2:x,(0,1,0),y,
\]
\[
 P_3:x,(0,0,1),(1,0,1),(1,1,1),y.
 \tag{QSC29}
\]
Set \(N_e=1\) on these paths and zero elsewhere. Then
\(\partial N=\{x,y\}\). An admissible \(j\) is obtained by colouring
exactly one of the three paths red, or all three red. In particular,
the configuration with only \(P_1\) red and the one with only \(P_2\)
red are both admissible. Their coordinatewise meet has no red path,
and their join has two red paths. Both violate \(\partial j=\{x,y\}\).

Thus the admissible support is not a sublattice. Applying the finite
FKG theorem to the positive-quadrant density before parity projection
does not prove association after projection. Exploratory small-graph
calculations suggested the unrestricted inequality
\(W_uW_v\le W_0W_{uv}\), but they are not used as evidence of a theorem.
No counterexample to that unrestricted inequality is claimed here.

The bridge contraction proof avoids this issue by allowing arbitrary
cyclic blocks and controlling only their finite boundary count
variables. It gives no decay within a large block with no separating
bridges.

## 9. Exact remaining gap

The new results replace the previously unsupported simultaneous-mark
identification by the correct covariance (QSC13), prove an exact
factorization across unit-current bridges, and give an explicit
spatial error (QSC17) through multiple bridges. They also prove the
desired coefficientwise sign on forest supports.

To turn these results into critical annular concentration, one still
needs control of the source-connected double-connection probability
in (QSC24), or of the bridge-scarcity term in (QSC25), strong enough
after the normalization by \(a_ua_v\). Alternatively, a valid
association argument for the cyclic parity-projected measure
\(\Pi_N\) would remove the upper error altogether. The theta graph
identifies the hypothesis missing from the elementary FKG approach;
it does not decide whether such an alternative argument exists.

All graph-factorization and transfer statements here are proved in
finite volume. No passage of a global bridge event through an
infinite-volume weak limit is assumed. A volume-uniform geometric
estimate would let the resulting annular \(L^2\) bounds pass to the
total-current density limits from AQS, but that geometric estimate
has not been established. Actual quartic local-IIC uniqueness and
separated-end mixing therefore remain open.
