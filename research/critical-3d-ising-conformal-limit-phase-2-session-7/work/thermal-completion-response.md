# Actual quartic thermal response and calibrated positive completions

**Ninth-batch continuation.** [conditional-completion-transport.md](conditional-completion-transport.md), CK32–CK37, proves by fixed-subbox GKS tiling that \(F_L(\beta_c(g),h_L)/h_L^2\to\infty\) for every \(h_L\to0\), at fixed \(g\). Taking \(h_L=L^{-1/2}\) and \(N_L=\lceil(5/2+\zeta)\log L/\log(g/A)\rceil\), the roots below satisfy \(|\widehat\beta_L-\beta_c(g)|\le C_gL^{-2-\zeta}\), with full physical moment errors \(O(L^{-\zeta}(1+\log L)^{p/2})\). This replaces the earlier \(9/2+\zeta\) vanishing-source alphabet coefficient. [completion-critical-threshold.md](completion-critical-threshold.md) treats the distinct infinite susceptibility threshold and proves a one-sided order limit.

Date: 2026-10-28, America/Los_Angeles. Eighth exploration batch.
The unit ENTRY was read in full. These are author derivations, without
independent review or a claim of literature priority.

The new estimate is a lower thermal response for the **actual quartic
model**, uniform in the finite free graph and in sufficiently strong
hardening. It retains bounded physical sources and every radial
fluctuation. Combined with the complete quadrature approximation, it
constructs genuine finite pressure-calibration roots at the full
approximation order. It does not identify a completion's infinite-volume
critical temperature to that order.

## 1. Statement and conventions

Let \(G=(V,E)\) be a finite simple free graph of maximum degree at most
\(D\), with \(D\ge1\). Every unordered present edge has physical coupling
\(\beta\). Fix
\[
 0<b<B<\infty,\qquad H<\infty,\qquad
 b\le\beta\le B,\qquad 0\le h_x\le H.
 \tag{TC1}
\]
The quartic law is
\[
 d\mu_{g,\beta,\mathbf h}(\phi)\propto
 \exp\left\{\beta\sum_{\{x,y\}\in E}\phi_x\phi_y
       +\sum_xh_x\phi_x-g\sum_x(\phi_x^2-1)^2\right\}\prod_xd\phi_x.
 \tag{TC2}
\]
Write \(r_x=|\phi_x|\), \(s_x=\operatorname{sign}\phi_x\), and use
the zero-field magnetic pressure increment
\[
 P_{g,G}(\beta,\mathbf h)
 =\log\mathbb E_{\mu_{g,\beta,\mathbf0}}
                 e^{\sum_xh_x\phi_x},\qquad
 F_{g,G}(\beta,h)=|V|^{-1}P_{g,G}(\beta,h\mathbf1).
 \tag{TC3}
\]
The derivative in \(\beta\) always changes every present physical
edge and leaves \(g,\mathbf h\), and the free graph fixed.

**Theorem TC-T.** There are constants \(g_0,M,c>0\), depending only
on \(D,b,B,H\), such that, for all \(g\ge g_0\),
\[
 \boxed{
 \partial_\beta P_{g,G}(\beta,\mathbf h)
 \ge c\left[P_{g,G}(\beta,\mathbf h)-M\sum_xh_x^2\right].}
 \tag{TC4}
\]
In particular,
\[
 \boxed{
 \partial_\beta F_{g,G}(\beta,h)
 \ge c[F_{g,G}(\beta,h)-Mh^2].}
 \tag{TC5}
\]
The right sides may be negative. They are useful when the interacting
pressure exceeds the one-site quadratic scale. No GHS assertion about
a generated sign action or a finite-amplitude completion is used.

There is also a zero-field correlation version. For every nonempty
even set \(A\) of distinct sites,
\[
 \partial_\beta\mathbb E\prod_{x\in A}s_x
       \ge c|A|\,\mathbb E\prod_{x\in A}s_x,\qquad
 \partial_\beta\mathbb E\prod_{x\in A}\phi_x
       \ge c|A|\,\mathbb E\prod_{x\in A}\phi_x.
 \tag{TC6}
\]
For \(w\ge0\), put \(X_w=\sum_xw_x\phi_x\) and
\(V_{g,G}(w)=\mathbb E X_w^2\). The diagonal terms have nonnegative
thermal derivative by physical GKS, so TC6 implies
\[
 \boxed{
 \partial_\beta V_{g,G}(w)
 \ge 2c\left[V_{g,G}(w)-M\|w\|_2^2\right].}
 \tag{TC7}
\]
Increasing \(M,g_0\) and decreasing \(c\) if necessary makes the same
constants work in these assertions.

The new proof extends the marked Ising parity argument PH1--PH15 in
session 6's
[pressure calibration note][ph] to the actual quartic model. The
essential additional step is a uniform radial estimate after revealing
both the FK bonds and **all physical-source marks**. An unconditional
radial tail bound would not justify that step.

## 2. Radial association and the retained radial response

For fixed \(r\), the conditional signs form an ordinary Ising model
with pair couplings \(K_{xy}=\beta r_xr_y\) and fields \(z_x=h_xr_x\).
Denote its counting partition function by \(Z_I(\beta,r,\mathbf h)\),
and set
\[
 \nu_{\mathbf h}(dr)
 =\frac{Z_I(\beta,r,\mathbf h)\prod_x\rho_g(dr_x)}
        {\int Z_I(\beta,r,\mathbf h)\prod_x\rho_g(dr_x)},\qquad
 p_r(\mathbf h)=
 \log\frac{Z_I(\beta,r,\mathbf h)}{Z_I(\beta,r,\mathbf0)}.
 \tag{TC8}
\]
Here \(\rho_g(dr)\) is the normalized positive quartic radial prior.
Absolute-value FKG for this physical model is a published input
[GPPS, Proposition B.2]. The following direct log-partition calculation
also gives the precise comparison used here and works for any positive
radial prior for which the integrals exist.

Let
\[
 A_x(s)=\beta\sum_{u\sim x}r_us_xs_u+h_xs_x.
\]
For distinct \(x,y\), differentiating the finite Ising partition
function gives
\[
 \partial_{r_x}\partial_{r_y}\log Z_I
 =\beta\mathbf1_{\{x,y\}\in E}\langle s_xs_y\rangle
                        +\operatorname{Cov}(A_x,A_y)\ge0.
 \tag{TC9}
\]
The inequality is ordinary Ising GKS at nonnegative pair couplings and
fields: every coefficient in \(A_x,A_y\) is nonnegative. Thus the radial
density has the lattice condition relative to its product prior, and
\(\nu_{\mathbf h}\) is associated. Compact radial cutoffs, followed
by quartic-tail dominated convergence, justify its use for the
unbounded increasing functions below. For a finite positive radial
alphabet the same lattice condition is obtained by restriction.

The ratio between the two radial laws in TC8 is increasing. Indeed,
\[
 \partial_{r_x}p_r(\mathbf h)
 =\beta\sum_{u\sim x}r_u
       [\langle s_xs_u\rangle_{\mathbf h}
                      -\langle s_xs_u\rangle_{\mathbf0}]
       +h_x\langle s_x\rangle_{\mathbf h}\ge0.
 \tag{TC10}
\]
Field GKS proves both signs. The increasing tilt and radial FKG give
\(\nu_{\mathbf h}\succeq\nu_{\mathbf0}\). This is an order on the
absolute values at different nonnegative fields; it is not an order
between distinct symmetric zero-field spin laws.

The zero-field conditional energy
\[
 e_0(r)=
       \sum_{\{x,y\}\in E}r_xr_y
                        \langle s_xs_y\rangle_{\beta,r,\mathbf0}
 \tag{TC11}
\]
is increasing in every radius, again by ordinary GKS. Therefore the
exact physical pressure derivative satisfies
\[
 \begin{split}
 \partial_\beta P_{g,G}(\beta,\mathbf h)
 &=\mathbb E_{\nu_{\mathbf h}}\partial_\beta p_r(\mathbf h)
       +\mathbb E_{\nu_{\mathbf h}}e_0(r)
       -\mathbb E_{\nu_{\mathbf0}}e_0(r)\\
 &\ge\mathbb E_{\nu_{\mathbf h}}
                                  \partial_\beta p_r(\mathbf h).
 \end{split}
 \tag{TC12}
\]
The discarded radial term has been assigned its sign. It is not
silently set to zero.

## 3. A local thermal inequality at fixed radii

Use the ordinary zero-field FK measure at \(K_{xy}=\beta r_xr_y\).
For an even set \(A\), let \(\mathcal E_A\) be the increasing event
that every cluster contains an even number of marks from \(A\), and
write
\[
 G_A(r)=\langle s_A\rangle_{\beta,r,\mathbf0}
                       =\mathbb P_r(\mathcal E_A).
 \tag{TC13}
\]
Fix numbers \(0<\ell<u<\infty\). Call the star at \(x\) good when
every radius in \(\{x\}\cup N_G(x)\) lies in \([\ell,u]\).
Put
\[
 t_*=\tanh(b\ell^2),\qquad
 q_*=e^{-2Bu^2},\qquad
 \rho_*=\min\{t_*,q_*\},\qquad
 c_*=\ell^2t_*q_*\rho_*^{D-1}>0.
 \tag{TC14}
\]
There is no restriction on the radii outside a good star.

For an edge \(e=\{x,y\}\), the ordinary FK conditional opening
probability is between \(\tanh K_e\) and \(1-e^{-2K_e}\).
Conditional covariance at that edge, followed by association of the
outside-edge marginal, yields
\[
 \operatorname{Cov}_r(\mathbf1_{\mathcal E_A},\omega_e)
 \ge \tanh K_e\,e^{-2K_e}
              \mathbb P_r(e\text{ is pivotal for }\mathcal E_A).
 \tag{TC15}
\]
The outside association term is nonnegative because both conditional
expectations are increasing in the outside record.

If \(x\in A\), reveal all edges not incident to \(x\). Whenever
\(\mathcal E_A\) can be obtained by inserting its incident edges,
every odd marked outside cluster has a neighbor of \(x\), and the
number of such clusters is odd. Choose one incident edge to each
of them, open those chosen edges, and close every other edge at
\(x\). Designate one chosen edge \(e_*\). Once the other at most
\(D-1\) edges have this pattern, \(e_*\) is pivotal.
On a good star, the conditional probability of each specified open
or closed edge is at least \(\rho_*\), including after any partial
exposure. Hence
\[
 \sum_{e\ni x}\mathbb P_r(e\text{ pivotal for }\mathcal E_A)
 \ge \rho_*^{D-1}G_A(r)
          \quad\text{if the star at }x\text{ is good}.
 \tag{TC16}
\]
If a marked vertex is isolated, \(G_A(r)=0\); this is consistent
with TC16.

The exact derivative is
\[
 \partial_\beta G_A(r)
 =\sum_{e=\{x,y\}}
       \frac{2r_xr_y}{1-e^{-2K_e}}\,
       \operatorname{Cov}_r(\mathbf1_{\mathcal E_A},\omega_e).
 \tag{TC17}
\]
Every term is nonnegative. On a good star its incident coefficient
after TC15 is at least \(2\ell^2t_*q_*\).
Summing TC16 over good marked vertices charges an edge at most
twice. Consequently,
\[
 \boxed{
 \partial_\beta G_A(r)
 \ge c_*\sum_{x\in A}
              \mathbf1_{\{\text{star at }x\text{ good}\}}\,G_A(r).}
 \tag{TC18}
\]
This is the part of the Ising parity argument that survives without
any global upper or lower bound on the radii.

## 4. Revealing source marks still leaves uniformly good radial stars

### 4.1. The exact marked representation

At fixed \(r\), put \(z_x=h_xr_x\) and \(t_x=\tanh z_x\). The
finite positive-source expansion is
\[
 e^{p_r(\mathbf h)}
 =\prod_x\cosh z_x\,\Xi_r(\mathbf t),\qquad
 \Xi_r(\mathbf t)=\sum_{A\subseteq V}t_A G_A(r).
 \tag{TC19}
\]
Odd sets contribute zero, and \(t_A=\prod_{x\in A}t_x\).
There is one binary source mark per physical site, regardless of
how large the field series of the physical amplitude would be.

Expand the zero-field conditional Ising measure through its FK
representation as in BO11. The joint law of \(r,\omega,A\) in
TC19, normalized by the physical positive-field partition function,
has weight proportional to
\[
 \begin{split}
 &2^{k(\omega)}\mathbf1_{\mathcal E_A}(\omega)
       \prod_x e^{-g(r_x^2-1)^2}\,dr_x\\
 &\qquad{}\times
       \prod_{e=\{x,y\}:\omega_e=0}e^{-\beta r_xr_y}
       \prod_{e=\{x,y\}:\omega_e=1}2\sinh(\beta r_xr_y)
       \prod_{x\notin A}\cosh(h_xr_x)
       \prod_{x\in A}\sinh(h_xr_x).
 \end{split}
 \tag{TC20}
\]
Its radial marginal is exactly \(\nu_{\mathbf h}\). Its mark
marginal conditional on \(r\) is proportional to \(t_A G_A(r)\).
A record with \(h_x=0\) and \(x\in A\) has zero weight and is simply
excluded from conditional statements.

### 4.2. A bound conditional on every positive-weight record

Let \(\pi_{\omega,A,\mathbf h}\) be the conditional radial law in
TC20. The proof of BO13 extends to these laws. The only extra
logarithmic derivatives satisfy, for \(r>0\),
\[
 0\le r\partial_r\log\cosh(hr)\le Hr,\qquad
 0\le r\partial_r\log\sinh(hr)\le Hr+1.
 \tag{TC21}
\]
The latter uses \(z\coth z\le z+1\); it is uniform as \(h\downarrow0\).

For every integer \(p\ge1\),
\[
 \boxed{
 \sup_{\omega,A,\mathbf h,x}
       \mathbb E_{\pi_{\omega,A,\mathbf h}}r_x^{2p}
 \le\left[1+\frac{2p+D+DB+H}{4g}\right]^p.}
 \tag{TC22}
\]
Here and below a supremum over records includes only records of
positive weight.

To verify the bound, integrate the derivative of \(r_x^{2p-1}\)
times the conditional density. The endpoints at zero and infinity
vanish. An open physical edge contributes at most
\(\beta r_xr_y+1\), a closed one contributes
\(-\beta r_xr_y\), and TC21 adds at most \(Hr_x+1\).
Let \(M_p=\max_x\mathbb E r_x^{2p}\). If \(M_p\le1\) there is
nothing to prove. Otherwise Hölder at a maximizing site gives
\[
 4g(M_p^{1+1/p}-M_p)
 \le(2p+D)M_p^{1-1/p}+(DB+H)M_p.
 \tag{TC23}
\]
For the source term use
\(\mathbb E r_x^{2p-1}\le M_p^{1-1/(2p)}\le M_p\).
With \(v=M_p^{1/p}\), the positive root of
\(4gv^2-(4g+DB+H)v-(2p+D)\le0\) is at most the bracket in
TC22. This proves the claim.

For explicit fixed constants take
\[
 \begin{split}
 M&=1+\frac{2+D+DB+H}{4},\\
 u&=\sqrt{8(D+1)M},\qquad \ell=\tfrac12,\\
 K&=\sqrt{16D(D+1)M},\qquad T=DBK.
 \end{split}
 \tag{TC24}
\]
For \(g\ge1\), TC22 at \(p=1\) gives
\[
 \pi_{\omega,A,\mathbf h}
       (\exists y\in\{x\}\cup N_G(x):r_y>u)\le\tfrac18,
 \qquad
 \pi_{\omega,A,\mathbf h}
       (\exists y\sim x:r_y>K)\le\frac1{16(D+1)}.
 \tag{TC25}
\]
On the complement of the second event, condition on all other
radii. The one-site law stochastically dominates the law on \(r>0\)
proportional to \(e^{-g(r^2-1)^2-Tr}\): every open-edge factor and
both source factors in TC20 are increasing, and the total
closed-edge linear coefficient is at most \(T\).
This is the one-dimensional increasing-density-ratio comparison
used in BO16.

Restricting its denominator to \(1\le r\le1+g^{-1/2}\) gives
\[
 \pi_{\omega,A,\mathbf h}(r_x<\tfrac12)
 \le\frac1{16(D+1)}
       +\frac{\sqrt g}{2}\exp(9+2T-9g/16).
 \tag{TC26}
\]
Choose \(g_0\) so that the last term is at most
\(1/[16(D+1)]\) for all \(g\ge g_0\).
A union bound on the star and TC25 now imply
\[
 \boxed{
 \inf_{\omega,A,\mathbf h,x}
       \pi_{\omega,A,\mathbf h}
       (\ell\le r_y\le u\ \text{for all }y\in\{x\}\cup N_G(x))
 \ge\tfrac34.}
 \tag{TC27}
\]
We will use the weaker constant \(1/2\). The constants are
independent of the marked set, its cardinality, and the graph.

The same calculation applies at zero field with a factor
\(\prod_{x\in A}r_x\) in place of the source factors: its extra
radial logarithmic derivative is at most one per site.
It also applies with no such factor. These two versions will pay
the physical and sign correlation statements.

## 5. Completing the pressure and correlation proof

Let \(\mathbb P_{\rm mark}\) denote TC20's normalized law. Differentiate
TC19 in \(\beta\), apply TC18, and average over \(\nu_{\mathbf h}\).
The good-star estimate TC27 is conditional on the entire
\((\omega,A)\), so it can be applied without losing the source marks:
\[
 \begin{split}
 \mathbb E_{\nu_{\mathbf h}}\partial_\beta p_r(\mathbf h)
 &\ge c_*\sum_x
       \mathbb P_{\rm mark}(x\in A,\text{ star at }x\text{ good})\\
 &\ge \frac{c_*}{2}\,
                         \mathbb E_{\rm mark}|A|.
 \end{split}
 \tag{TC28}
\]
An unconditional probability of a good star would not imply the
second line.

At fixed \(r\), the mean mark count has the exact identity
\[
 \begin{split}
 \mathbb E(|A|\mid r)
 &=\sum_x t_x\partial_{t_x}\log\Xi_r\\
 &=\sum_x\frac{\tanh z_x}{1-\tanh^2z_x}
       [m_x(r,\mathbf z)-\tanh z_x]\\
 &\ge p_r(\mathbf h)-\sum_x z_x\tanh z_x
 \ge p_r(\mathbf h)-\sum_xh_x^2r_x^2.
 \end{split}
 \tag{TC29}
\]
The bracket on the second line is nonnegative by the positive
expansion TC19, or by field/coupling monotonicity. Use
\(\tanh z/(1-\tanh^2z)=\sinh z\cosh z\ge z\), and then
convexity along the source ray:
\(\sum_x z_xm_x\ge p_r(\mathbf h)\).
Zero fields are handled by continuity.

The radial source tilt itself has the entropy identity
\[
 \mathbb E_{\nu_{\mathbf h}}p_r(\mathbf h)
       -P_{g,G}(\beta,\mathbf h)
   =D(\nu_{\mathbf h}\Vert\nu_{\mathbf0})\ge0.
 \tag{TC30}
\]
The radial marginal of TC20 is \(\nu_{\mathbf h}\), so TC22
also yields \(\mathbb E_{\nu_{\mathbf h}}r_x^2\le M\).
Average TC29, use TC30, and substitute in TC28 and TC12.
This proves TC4 with \(c=c_*/2\), and proves TC5.

For the sign correlation in TC6, its exact radial derivative is
\[
 \partial_\beta\mathbb E_{\nu_{\mathbf0}}G_A(r)
 =\mathbb E_{\nu_{\mathbf0}}\partial_\beta G_A(r)
               +\operatorname{Cov}_{\nu_{\mathbf0}}(G_A(r),e_0(r)).
 \tag{TC31}
\]
Both functions in the covariance are increasing, so that covariance
is nonnegative. Apply TC18 and the zero-field version of TC27
conditional on \(\omega\) and \(\mathcal E_A\).
This gives the first statement of TC6. For the physical monomial,
replace \(G_A(r)\) by \(r_A G_A(r)\), where
\(r_A=\prod_{x\in A}r_x\). It is still increasing. In its first
derivative term the weighted conditional radial law has the extra
factor \(r_A\), exactly the version covered after TC27. This proves
the second statement of TC6.

For \(x\ne y\), the second statement reads
\(\partial_\beta\langle\phi_x\phi_y\rangle\ge
2c\langle\phi_x\phi_y\rangle\).
Physical GKS gives
\(\partial_\beta\langle\phi_x^2\rangle\ge0\), and TC22 bounds
the diagonal by \(M\). Expanding the nonnegative-source variance
proves TC7. The distinct-mark condition in TC6 has not been extended
silently to arbitrary multiplicities.

Finally TC5 can be integrated without differentiating an
infinite-volume pressure:
\[
 \boxed{
 F_{g,G}(\beta_2,h)-Mh^2
 \ge e^{c(\beta_2-\beta_1)}
                      [F_{g,G}(\beta_1,h)-Mh^2],
 \qquad b\le\beta_1\le\beta_2\le B.}
 \tag{TC32}
\]
Its thermodynamic-pressure version follows by taking free-box limits.
Neither a pressure exponent nor a derivative of the infinite critical
curve is used.

## 6. A completion can be calibrated at the full approximation order

Let \(F^{[N]}_{g,G}(\beta,h)\) be the physical pressure of the exact
positive \(N\)-amplitude completion RC3. The uniform-order theorem
in [uniform-quadrature-completion.md](uniform-quadrature-completion.md),
UQ19, supplies constants \(A,C\), independent of \(N\), such that
\[
 \left|\frac{F^{[N]}_{g,G}(\beta,h)}
                    {F_{g,G}(\beta,h)}-1\right|
       \le C\frac{\epsilon_N(g)}h,\qquad
 \epsilon_N(g)=(A/g)^N,
 \tag{TC33}
\]
on a fixed bounded positive source interval with
\(h\ge C\epsilon_N(g)\). All \(g\) below are increased past the
common hardening threshold so \(A/g<1\).
The version using the previously proved PC28 is identical with
\(C_Ng^{-N}\) in place of \(\epsilon_N\), at fixed \(N\).
The comparison includes the complete physical source action.

Fix \(\beta_0\) inside \([b,B]\), and assume the directly checkable
finite condition
\[
 F_0:=F_{g,G}(\beta_0,h)\ge4Mh^2.
 \tag{TC34}
\]
Let \(\eta=C\epsilon_N/h\), with \(C\) large enough for TC33.
Assume \(\eta\) is sufficiently small and
\(\beta_0\pm8\eta/c\in[b,B]\).

**Theorem TC-C.** There is a unique coupling in \([b,B]\)
\(\widehat\beta_{G,h}^{[N]}\) satisfying
\[
 \boxed{
 F^{[N]}_{g,G}(\widehat\beta_{G,h}^{[N]},h)=F_0,\qquad
 |\widehat\beta_{G,h}^{[N]}-\beta_0|
       \le C'\frac{(A/g)^N}{h}.}
 \tag{TC35}
\]
The constants are uniform in graph, \(N\), and large \(g\).
No uniform bound on the smallest or largest quadrature node is
asserted or used.

To prove existence, apply TC32 about \(\beta_0\). For
\(0\le s\le1/c\),
\[
 F_{g,G}(\beta_0-s,h)\le e^{-cs/4}F_0,\qquad
 F_{g,G}(\beta_0+s,h)\ge e^{cs/4}F_0.
 \tag{TC36}
\]
For the first inequality, the pressure ratio is at most
\(1/4+(3/4)e^{-cs}\le e^{-cs/4}\).
For the second, it is at least
\(1/4+(3/4)e^{cs}\ge e^{3cs/4}\); the displayed weaker exponent
suffices. TC34 is used in both bounds.

Choose \(s=8\eta/c\). The lower-temperature comparison obeys
\((1+\eta)e^{-cs/4}<1\), and the upper one obeys
\((1-\eta)e^{cs/4}>1\), for small positive \(\eta\).
Combining TC33 with TC36 brackets \(F_0\) by the two actual
completion pressures. Continuity gives a root.

For uniqueness, the completion is an ordinary scalar ferromagnet
with a finite even one-site measure, so its physical monomials
satisfy GKS by the doubled-variable argument in RC Section 7.
Every coefficient in
\(\partial_\beta\mathbb E e^{h\sum_x\phi_x}\) is nonnegative.
When \(h>0\) and the graph has an edge, its second coefficient
contains a strictly positive edge-product variance. Thus
\(\partial_\beta F^{[N]}_{g,G}(\beta,h)>0\).
Condition TC34 rules out an edgeless graph, since then the uniform
field second-moment bound gives
\(F_{g,G}(\beta_0,h)\le Mh^2/2\).
The root is therefore unique. Finite implicit differentiation gives
its smooth dependence on the continuous parameters wherever TC34
and the interval conditions hold.

This theorem calibrates the physical pressure of the completion by
changing its **actual nearest-neighbor coupling**. It does not
calibrate a truncated sign action, an output tilt, or an auxiliary
Ising temperature. The zero-field completion at that coupling
retains its exact reflection positivity.

## 7. Explicit critical finite-box schedules and the remaining tube

The finite condition TC34 can be met at the actual quartic critical
coupling without a scaling exponent. Fix \(g\ge g_0\), set
\(\beta_0=\beta_c(g)\), and let \(G_L\) be the free cube of radius
\(L\). Put
\[
 n_L=|G_L|,\qquad
 V_L=\operatorname{Var}_{g,\beta_c(g),G_L}
                       \left(\sum_{x\in G_L}\phi_x\right).
 \tag{TC37}
\]
The inherited critical estimates give \(V_L\le C L^5\), while
critical susceptibility divergence and free-volume GKS imply
\(V_L/n_L\to\infty\) at every fixed \(g\).
For the latter assertion, retain a fixed finite correlation
neighborhood about each site well inside the cube, then first
enlarge the cube and finally that neighborhood. No rate of
divergence is needed.

Use the actual variance source \(h_L=V_L^{-1/2}\), which eventually
lies in \((0,H]\) for every fixed \(H>0\). Symmetry and the
positive even exponential series give
\[
 \frac{F_{g,G_L}(\beta_c(g),h_L)}{h_L^2}
 \ge\frac{\log(1+h_L^2V_L/2)}{n_Lh_L^2}
 =\frac{V_L}{n_L}\log(3/2)\longrightarrow\infty.
 \tag{TC38}
\]
Thus TC34 holds for all sufficiently large \(L\), without a
Taylor-remainder estimate at the varying source.

For any \(\zeta>0\), choose
\[
 N_L=
 \left\lceil
 \frac{(9/2+\zeta)\log L}{\log(g/A)}
 \right\rceil .
 \tag{TC39}
\]
The actual finite pressure roots exist and obey
\[
 \boxed{
 |\widehat\beta_{G_L,h_L}^{[N_L]}-\beta_c(g)|
       \le C_g L^{-2-\zeta}.}
 \tag{TC40}
\]
They use \(2N_L=O_g(\log L)\) positive physical spin values and
exactly match the finite quartic critical pressure at \(h_L\).
This is a changing finite alphabet and a finite pressure
calibration, not a claim about the infinite-volume critical point
of any fixed alphabet.

### A full physical source ledger at the calibrated coupling

There is a useful quantitative consequence before any thermodynamic
limit. In \(G_L\), let \(\chi_{0,L}\) be the largest row sum of the
physical covariance at \(\beta_c(g)\), and let \(w\ge0\) be a
nonzero envelope. At large \(g\), \(\chi_{0,L}\le C L^2\).
Let \(h_i\) be a fixed collection of physical source profiles with
\(|h_i|\le w\), and normalize by \(V_{g,G_L}(w)^{1/2}\) at the
actual critical coupling.

The finite quartic pair-coupling response used in HF49 gives a
relative covariance bound and fixed normalized moment errors
\(C_k|\delta\beta|\chi_{0,L}\), as long as that quantity is small.
It follows from the actual GKS/GHS/Lebowitz matrix resolvent;
the perturbed endpoint need not itself be critical or RP.
The uniform complex-source completion comparison UQ23--UQ25 at that
perturbed endpoint has error \(C_k|G_L|\epsilon_N\), with the
same normalizer: the preceding relative covariance estimate pays
its source Gaussian envelope. Therefore
\[
 \boxed{
 |\Delta m_k|
 \le C_k\left[
       L^3\epsilon_N+
       \frac{\epsilon_N}{h}\chi_{0,L}\right]
 \le C_k\epsilon_N[L^3+L^2/h].}
 \tag{TC41}
\]
This compares the physical completion at TC35's coupling with the
physical quartic model at \(\beta_c(g)\) in the same finite graph.
The statement concerns fixed mixed moments with a positive
envelope. The complex-source formulation gives the corresponding
fixed finite-dimensional law comparison. At the variance source,
the sharper ledger is
\(\epsilon_N[L^3+\chi_{0,L}\sqrt{V_L}]\).
Its worst-case upper bound is \(C\epsilon_N L^{9/2}\);
TC39 therefore makes it \(O(L^{-\zeta})\).

If a source defined only by a power of the box radius is preferred,
the earlier sufficient choice \(h_L=L^{-p}\), \(p>5/2\), also
works. Then \(h_L^2V_L\to0\), the left side of TC38 is at least
\(V_L/(4n_L)\) eventually, and one replaces \(9/2+\zeta\) in TC39
by \(p+2+\zeta\).

One may now use the actual quartic boundary capture to compare with
the infinite critical field. For example, with observation scale
\(n=\lceil a^{-1}\rceil\), take \(L=n^2\), use \(h_L=V_L^{-1/2}\) and
TC39, and extend the completion field by zero outside \(G_L\).
Normalize both fields by the infinite critical quartic variance of
one fixed positive physical bump. The boundary cost \(n/L\)
vanishes, TC41 pays the temperature and complete-action errors,
and the uniform source Gaussian bounds pay Schwartz tails and
the weighted Hermite tightness argument of UQ30--UQ35.
Thus these **pressure-calibrated finite physical completions**
and the infinite critical quartic field are tight, have the same
possible full \(\mathcal S'\) limits, and their fixed mixed
Schwartz moments agree along the full real-mesh family.
No sitewise-sign projection is needed in this statement.

The explicit schedule is deliberately at fixed \(g\). If \(g\)
changes with \(L\), the finite pressure criterion TC34 must still
be verified or supplied; a fixed-\(g\) susceptibility-divergence
argument is not uniform in that moving parameter.

A fixed source also gives a less costly variant at fixed \(g\).
Critical susceptibility divergence implies
\(\mathcal P_g(h)/h^2\to\infty\) for the thermodynamic critical
quartic pressure: at any fixed finite cube the quadratic Taylor
coefficient is \(V_L/(2n_L)\), and tiling larger cubes with that
cube and restoring their positive connecting bonds gives
\(\mathcal P_g(h)\ge F_{g,G_L}(\beta_c(g),h)\).
First take \(h\downarrow0\), then \(L\to\infty\).
Choose one sufficiently small \(h_*(g)>0\) such that
\(\mathcal P_g(h_*)\ge8Mh_*^2\). Thermodynamic convergence makes
TC34 hold for every sufficiently large cube at this same source.
TC35 then has error \(C_g\epsilon_N\), and TC41 has error
\(C_{g,k}\epsilon_N L^3\). Thus \(N_L\) with \(3+\zeta\) in place
of \(9/2+\zeta\) suffices for this fixed-source pressure
calibration and the corresponding full-field comparison.
The variance-source version above additionally sends the
calibrating physical field to zero.

## 8. What remains unpaid

TC4 and TC7 pay actual finite thermal denominators. In particular,
when \(V_{g,G}(w)\ge2M\|w\|_2^2\), TC7 gives
\(\partial_\beta V_{g,G}(w)\ge cV_{g,G}(w)\).
They give no upper bound on the complete softness derivative, no
uniform bound on a variance-calibration tangent, and no control of
the normalized bulk interaction score in QG or BR.

The factor \(1/h\) in TC35 is a paid feature of the available
physical-source comparison. At fixed \(g,N\), its error estimate
ceases to be useful when \(h\downarrow0\). Sending \(N\) to infinity
while choosing \(h\) small gives the changing finite approximants
above, but does not by itself prove
\[
 |\beta_c^{[N]}(g)-\beta_c(g)|=O((A/g)^N).
 \tag{TC42}
\]
For that assertion, one would need a zero-field thermal comparison
or a quantitative relation between a completion's finite pressure
root and its own infinite-volume susceptibility threshold.
The \(O(g^{-2})\) threshold comparison RC33 remains the established
thermal accuracy. UQ37 now makes its constant and hardening threshold
uniform over \(N\ge2\); it does not give the exponential accuracy
in TC42.

Absolute-value stochastic domination in TC10 is also not an order
on the symmetric signs at different zero-field temperatures.
The latter cannot hold for distinct globally spin-flip symmetric
laws, as explained in PC Section 8. No GHS or Lee--Yang property
of the completion is inferred from its positive representation.

These results do not establish a fixed-power normalization,
fixed-strength Ising universality, a non-Gaussian lower bound,
rotation invariance, or the full conformal-limit proposition.

## Sources and dependency scope

- [GPPS] T. S. Gunaratnam, C. Panagiotis, R. Panis and F. Severo,
  *Random tangled currents for \(\varphi^4\): translation invariant
  Gibbs measures and continuity of the phase transition*,
  [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2),
  Proposition B.2 and Lemma 2.13. The published absolute-value
  association and partition-ratio method are not claimed as new.
  TC9--TC12 record the finite free/source specialization explicitly.
- J. Madrid, B. Simon and D. R. Wells,
  *Comparison of Ising Models Under Change of Apriori Measure*,
  [arXiv:2201.10128v1](https://arxiv.org/html/2201.10128v1),
  Theorems 2.1--2.4. The ordinary monomial GKS input applies to
  even scalar priors; RC Section 7 gives the doubled-variable
  derivation for the finite completions.
- Session 6, [pressure-calibrated-hardening.md][ph], PH1--PH17,
  read at the frozen commit below. Its marked-parity pivotal
  argument and conversion of mark count to pressure are the
  starting mechanism. The new step here is the complete
  unbounded radial/source-mark estimate TC20--TC30 and its
  direct actual-quartic consequence. Its PH33--PH35 also retain
  a separate critical pressure tube; they are not an upper bound
  on this unit's projected bulk response.
- [boundary-observable-transfer.md](boundary-observable-transfer.md),
  BO10--BO17: exact amplitude/FK weights and the previously proved
  zero-field conditional radial estimates extended in TC21--TC27.
- [uniform-quadrature-completion.md](uniform-quadrature-completion.md),
  UQ19, UQ23--UQ25 and its full-field construction: complete approximation
  and physical-source errors uniform in quadrature order.
  [positive-completion-comparison.md](positive-completion-comparison.md),
  PC22--PC28, gives the preceding fixed-order pressure comparison.
- [critical-hardening-flow.md](critical-hardening-flow.md), HF49
  and its finite pair-response proof; and
  [quartic-boundary-capture.md](quartic-boundary-capture.md),
  QB3, QB5 and QB14--QB16: the actual critical boundary and
  susceptibility inputs used only in Section 7.
- The same-batch
  [nonlinear-projection-geometry.md](nonlinear-projection-geometry.md)
  independently uses the radial association mechanism for a
  distinct-cluster comparison. Its nonlinear projection results
  are not inputs to the thermal proof above.

Session 5's
[thermal-variance-source-budget.md][tv] was also read at the same
starting snapshot. It controls thermal Laplace sources through
original two- and four-spin response data; those conditional
source budgets are not substituted for TC4 or for an infinite
critical-temperature comparison.

[ph]: https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/pressure-calibrated-hardening.md
[tv]: https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/thermal-variance-source-budget.md
