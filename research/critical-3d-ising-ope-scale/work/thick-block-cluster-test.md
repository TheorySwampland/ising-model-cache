# A joint thick-block cluster test with a paid finite-response budget

Status: a new exact FK split and a scale-uniform bound for its two positive parts, followed by a pointwise obstruction inside the actual three-dimensional critical thick-block geometry. The test treats the complete response \(\mathcal T_\lambda=L-H\); it does not discard the nonlinear conditional mean. It does not prove a positive lower bound in (BT27), or a negative averaged native response.

All sources and the native exit distribution are those of the unperturbed critical state. The pinned backend is unchanged. Its SQ input is \(F_x\asymp h_R\) on the near cell, its threefold buffer, and its exit neighbors, together with \(v_R\asymp h_R\) for the prescribed broad far source. The cluster configuration used below lies in the full nearest-neighbor lattice; no boundary bonds are removed from the underlying Ising graph.

## 1. The full block response after the conditional square cancels

Keep the same positive unit-mass remote source
\[
M=M_R=\sum_a w_a\sigma_a,\qquad w_a\ge0,\qquad \sum_aw_a=1,
\]
and put \(v=\langle M^2\rangle_0\), \(s=\lambda/v\), with fixed \(0<\lambda<1\). For the prescribed uniform inner-cell law and its native exit distribution, write
\[
U=\sum_{x\in\tau}\frac{\mu_x}{F_x}\sigma_x,
\qquad W=U_{\rm out}=\sum_{z\in\partial_{\rm out}\Omega}
\frac{\omega_z}{F_z}\sigma_z,
\qquad D=W-U.
\tag{TC1}
\]
Thus \(\langle UM\rangle_0=\langle WM\rangle_0=1\). The coefficients \(\mu,F,\omega\) stay frozen under
\(d\mu_u\propto e^{uM^2/2}d\mu_0\).

For \(V=E[U\mid\mathscr F_{\Omega^c}]\) and
\(b=\operatorname{Var}(U\mid\mathscr F_{\Omega^c})\), the exact block decomposition gives
\[
L=\frac{E_0b-E_sb}{s},\qquad
H=\frac{E_s[(V-W)V]-E_0[(V-W)V]}s.
\]
Combining before estimating cancels the two appearances of \(V^2\):
\[
\boxed{\quad
\mathcal T_\lambda=L-H
=\frac{\langle DU\rangle_s-\langle DU\rangle_0}{s}.
\quad}
\tag{TC2}
\]
This is why the following FK calculation uses a linear two-point observable. A proof based on two interiors sampled conditionally on the same exterior would carry an inverse block partition function. Its nonlinear square disappears in (TC2); it cannot be retained as an additional nonnegative contribution.

First work in a finite free volume. Let \(\phi_u\) be the free \(q=2\) FK law for the actual Ising couplings at tilt \(u\). Besides the original nearest-neighbor bonds, its graph contains the remote pair couplings \(u w_aw_b\). Given its clusters, their spin signs are independent and uniform. For a frozen linear source \(X=\sum_x x_x\sigma_x\), define its mass on a cluster \(C\) by
\[
X_C=\sum_{x\in C}x_x,
\qquad A_{XY}(\omega)=\sum_CX_CY_C.
\tag{TC3}
\]
Then \(E[XY\mid\omega]=A_{XY}(\omega)\), including when one source is signed. The finite-volume FK identities below hold for arbitrary frozen coefficients. When the coefficients are those of the infinite-volume native sources, their finite-volume crossed gains need not equal one: first pass these unnormalized identities to the free thermodynamic limit, and only then use the unit gains in (TC10). All sources have finite support and bounded magnitude at each fixed \(R\).

The FK observables also depend on connectivity outside that support, so boundedness alone is not the limit argument. Free FK measures on increasing volumes admit a monotone coupling. Connectivity among the finitely many source vertices then converges to connectivity in the union: every connection in the union has a finite witnessing path, whose edges all appear in a sufficiently large volume. Thus the cluster sums, the connection indicators, and their products converge boundedly. At fixed \(R\), their uniform coefficient bounds also permit dominated convergence in the finite \(u\)-integrals below. No assumption about infinite clusters is needed.

## 2. A remote edge changes both signs and the old cluster law

Fix two remote sites \(a,b\). Let \(I_{ab}=\mathbf1_{\{a\leftrightarrow b\}}\). If their old clusters \(C_a,C_b\) are distinct, put
\[
J_{XY}^{ab}(\omega)=X_{C_a}Y_{C_b}+X_{C_b}Y_{C_a};
\]
set this quantity to zero when they are connected. Conditional spin summation gives
\[
E[XY\sigma_a\sigma_b\mid\omega]
=I_{ab}A_{XY}+J_{XY}^{ab}.
\]
Consequently the exact response in the actual Ising law is
\[
\boxed{\quad
\operatorname{Cov}_u(XY,\sigma_a\sigma_b)
=\operatorname{Cov}_{\phi_u}(A_{XY},I_{ab})
 +E_{\phi_u}J_{XY}^{ab}.
\quad}
\tag{TC4}
\]
The first term is essential. It is the change of the old cluster distribution, not a second direct joining of \(C_a,C_b\).

For an explicit finite-edge check, add an increment \(j\ge0\) to this coupling and write \(t=\tanh j\), \(p=\phi_u(I_{ab})=\langle\sigma_a\sigma_b\rangle_u\). The increment can be represented by a parallel added bond even if the pair already has a coupling. Projecting the enlarged FK law back to all old bonds gives exactly
\[
\frac{d\phi_{u;j}^{\rm old}}{d\phi_u}(\omega)
=\frac{1+tI_{ab}(\omega)}{1+tp}.
\tag{TC5}
\]
Indeed an already connected pair contributes \(e^j\), whereas two independent cluster signs contribute \(\cosh j\). The common factor \(\cosh j\) cancels. Given disconnected old clusters, their new sign correlation is \(t\). Therefore
\[
\boxed{\quad
\langle XY\rangle_{u;j}-\langle XY\rangle_u
=\frac{t}{1+tp}
\left[\operatorname{Cov}_{\phi_u}(A_{XY},I_{ab})
      +E_{\phi_u}J_{XY}^{ab}\right].
\quad}
\tag{TC6}
\]
This also verifies (TC4) by differentiation at \(j=0\). Treating the old FK law as unchanged would omit the covariance in both formulas.

The full perturbation still uses the original many-spin \(M_R\). Since
\(M^2/2\) has off-diagonal coefficients \(w_aw_b\), integration of (TC4) yields
\[
\boxed{\displaystyle
\mathcal T_\lambda
=\frac1s\int_0^s\sum_{a<b}w_aw_b
\left[\operatorname{Cov}_{\phi_u}(A_{DU},I_{ab})
      +E_{\phi_u}J_{DU}^{ab}\right]du.
}
\tag{TC7}
\]
There is no additional factor two. Equation (TC6) tests one coupling direction of this same tilt; it does not replace the readout by two spins.

## 3. Both positive response budgets are uniformly paid

For positive sources \(X,Y\), \(A_{XY}\) is increasing under FK edge opening. When two clusters \(C,C'\) merge, its increment is
\[
X_CY_{C'}+X_{C'}Y_C\ge0.
\]
Also \(I_{ab}\) is increasing and \(J_{XY}^{ab}\ge0\). FK association thus gives
\[
\operatorname{Cov}_{\phi_u}(A_{XY},I_{ab})\ge0,
\qquad E_{\phi_u}J_{XY}^{ab}\ge0.
\tag{TC8}
\]
For completeness, the usual FK association input applies with the long remote bonds as well: the random-cluster density is proportional to a product of edge weights times \(2^{k(\omega)}\). The graphic rank is submodular, so the component count \(k\) is supermodular; its density is log-supermodular. FKG gives (TC8). Alternatively all statements follow first on the finite graph and then by the same free-volume limit. No nearest-neighbor property of the added remote edges is required.

Define the two nonnegative averaged responses
\[
\begin{split}
\mathfrak C_{XY}(s)
&=\frac1s\int_0^s\sum_{a<b}w_aw_b
  \operatorname{Cov}_{\phi_u}(A_{XY},I_{ab})\,du,\\
\mathfrak J_{XY}(s)
&=\frac1s\int_0^s\sum_{a<b}w_aw_b
  E_{\phi_u}J_{XY}^{ab}\,du.
\end{split}
\tag{TC9}
\]
For each pair \((X,Y)=(U,U)\) and \((W,U)\), both initial crossed gains equal one. The proved positive-source finite-tilt bound (Q4) in [quadratic-tilt-response](quadratic-tilt-response.md) therefore gives
\[
\boxed{\qquad
0\le\mathfrak C_{XY},\mathfrak J_{XY},\qquad
\mathfrak C_{XY}+\mathfrak J_{XY}
=\frac{\langle XY\rangle_s-\langle XY\rangle_0}{s}
\le\frac1{1-\lambda}.
\qquad}
\tag{TC10}
\]
This pays each part separately, uniformly in \(R\), the size of the thick block, and the free volume. One may also apply the bound before taking the limit while retaining the infinite-volume coefficients: free-volume GKS gives \(F_X^{\Lambda},F_Y^{\Lambda}\le1\) for these positive sources and \(v_\Lambda\le v\). The general version of (Q4) is then at most \(s/(1-\lambda)\). No finite-volume unit-gain assertion is required. Bounding the cluster masses separately by \(O(h_R^{-1})\) would instead lose a factor \(h_R^{-2}\).

The complete response is the difference of these paired budgets:
\[
\boxed{\quad
\mathcal T_\lambda
=(\mathfrak C_{WU}-\mathfrak C_{UU})
 +(\mathfrak J_{WU}-\mathfrak J_{UU}).
\quad}
\tag{TC11}
\]
Each displayed difference belongs to
\([-(1-\lambda)^{-1},(1-\lambda)^{-1}]\); by applying (TC10) to their sums, \(|\mathcal T_\lambda|\le(1-\lambda)^{-1}\) as well. This is a joint estimate on \(L-H\), not a sign assertion for \(L\). The budget is constant order for fixed \(\lambda\). It contains no factor tending to zero with \(R\) and supplies no positive lower bound.

## 4. A genuine thick-cube configuration defeats pointwise joining positivity

The attempted further step is to compare the two direct joining terms pointwise, using that a cluster reaching the far support must leave the near buffer. For the native weights this would require
\(J_{WU}^{ab}\ge J_{UU}^{ab}\), at least for the relevant remote pair. This assertion fails inside the actual critical lattice at arbitrarily large SQ radii.

Translate one cell to
\[
\tau=\{0,\ldots,r-1\}^3,\qquad
\Omega=\{-r,\ldots,2r-1\}^3.
\tag{TC12}
\]
Integer roundings below affect only fixed constants. For large \(r\), take two disjoint rectangular subblocks
\[
\begin{split}
B_1&=[r/4,3r/4]\times[r/8,3r/8]\times[r/4,3r/4],\\
B_2&=[r/4,3r/4]\times[5r/8,7r/8]\times[r/4,3r/4],
\end{split}
\tag{TC13}
\]
intersected with \(\mathbb Z^3\). Each has at least \(c r^3\) vertices. On the far-facing exit plane \(x_1=2r\), use the two corresponding patches
\[
\begin{split}
\Pi_1&=\{2r\}\times[r/8,3r/8]\times[r/4,3r/4],\\
\Pi_2&=\{2r\}\times[5r/8,7r/8]\times[r/4,3r/4].
\end{split}
\]
Each patch has at least \(c r^2\) vertices. Because \(\omega\) is a probability distribution, each contains a point \(z_i\) with
\[
\omega_{z_i}\le C r^{-2}.
\tag{TC14}
\]
This uses no pointwise harmonic-measure theorem. The two choices and all sets below are deterministic functions of the original source geometry and gains, selected before sampling FK edges.

Join \(B_i\) to \(z_i\) by its straight \(x_1\)-directed lattice segment. The two segments lie in disjoint \(x_2\) bands and meet no other exit vertex. Continue each segment one step farther in the \(+x_1\) direction before turning. Both corridors are then outside the entire exit shell. They can proceed to the far source in disjoint lower and upper \(x_3\) planes and enter its bounding box from the left. Their lengths are \(O(R)\). In the concrete geometry of [stopped-scale-response](stopped-scale-response.md), the near and far boxes are separated along \(x_1\) by a fixed multiple of \(R\), so these routes fit in a fixed enlarged box of side \(O(R)\).

To retain all of \(M_R\), enclose its support in its original far rectangular box and split that box by an \(x_2\)-coordinate median of the source mass into two disjoint connected rectangular sets \(Q_1,Q_2\). The fixed smooth source has \(w_a\le CR^{-3}\), so an entire coordinate layer has mass at most \(C/R\). The cut can therefore be chosen with
\[
m_i:=\sum_{a\in Q_i}w_a\ge1/3,\qquad m_1+m_2=1
\tag{TC15}
\]
for all sufficiently large \(R\). Each corridor enters the corresponding box; disjoint coordinate planes and distinct entry bands keep the two connected vertex sets
\(\mathcal C_i=B_i\cup\text{corridor}_i\cup Q_i\)
disjoint. Their only exit-shell vertices are \(z_1,z_2\), respectively. Adjacent vertices from different sets cause no problem: the edge between them will be prescribed closed.

Specify a finite FK event \(\mathcal E_R\) by opening a spanning tree of each \(\mathcal C_i\) and closing every edge from \(\mathcal C_i\) to its complement. Choose each tree to include a spanning tree of \(B_i\). Other edges are unrestricted. On \(\mathcal E_R\), the two sets are exactly two distinct FK clusters in the full nearest-neighbor graph. The full lattice, its six incident couplings at near sites, the thick killed domain, and the native starting distribution remain unchanged.

The SQ gain comparison and uniform \(\mu_x=r^{-3}\) give, on this event,
\[
U_{\mathcal C_i}\ge \frac c{h_R},\qquad
W_{\mathcal C_i}=\frac{\omega_{z_i}}{F_{z_i}}
\le\frac C{r^2h_R}.
\tag{TC16}
\]
Consequently, for large \(r\),
\[
D_{\mathcal C_i}=W_{\mathcal C_i}-U_{\mathcal C_i}
\le-\frac c{h_R}.
\]
For any \(a\in Q_1\), \(b\in Q_2\), the direct joining increment in (TC7) is therefore
\[
\boxed{\quad
J_{DU}^{ab}
=D_{\mathcal C_1}U_{\mathcal C_2}
 +D_{\mathcal C_2}U_{\mathcal C_1}
\le-\frac c{h_R^2}.
\quad}
\tag{TC17}
\]
This tests the actual coefficients of the complete response. It does not merely find a negative conditional-variance entry.

All readout sites lie in these two clusters. Pairs within one cluster give zero direct joining term, so the same negative direction persists after summing the coefficients of the original many-spin far square:
\[
\boxed{\quad
\sum_{a<b}w_aw_bJ_{DU}^{ab}
=m_1m_2\bigl(D_{\mathcal C_1}U_{\mathcal C_2}
             +D_{\mathcal C_2}U_{\mathcal C_1}\bigr)
\le-\frac c{h_R^2}.
\quad}
\tag{TC18}
\]
Thus requiring a cluster to cross the exit shell does not give it enough native exit mass. A cluster can carry a positive fraction of the inner cell while passing through just one low-weight exit.

There is also an exact finite-tilt reading at a fixed old configuration in \(\mathcal E_R\). Its two relevant cluster signs \(\varepsilon_1,\varepsilon_2\) satisfy
\(M=m_1\varepsilon_1+m_2\varepsilon_2\). The full original tilt becomes, apart from a constant,
\(\exp(s m_1m_2\varepsilon_1\varepsilon_2)\). Hence the change of the conditional spin expectation of \(DU\) is
\[
\tanh(s m_1m_2)
\bigl(D_{\mathcal C_1}U_{\mathcal C_2}
     +D_{\mathcal C_2}U_{\mathcal C_1}\bigr)<0.
\tag{TC19}
\]
The law of the old bonds must simultaneously be reweighted by
\(E[e^{sM^2/2}\mid\omega]\). Formula (TC19) alone is therefore not an averaged finite-response inequality; (TC7) or (TC11) is still required.

## 5. Positive probability is not positive macroscopic weight

At the original nearest-neighbor critical coupling, let
\(p_c=1-e^{-2\beta_c}\in(0,1)\). The conditional FK probability of an edge being open is \(p_c\) if its endpoints are already connected without that edge, and \(p_c/(2-p_c)\) otherwise. Thus any specified finite open/closed pattern has positive probability bounded below by a fixed constant to the number of its specified edges.

The event above specifies at most \(CR^3\) edges: two far boxes, two positive-volume near pieces, and two corridors of length \(O(R)\). It follows that
\[
\phi_0(\mathcal E_R)\ge e^{-C R^3}>0.
\tag{TC20}
\]
This lower bound does not establish that the event is small. A separate upper bound does: at least \(cr^3\) distinct edges of a specified tree inside the near blocks must be open, and each has conditional open probability at most \(p_c<1\). Sequential conditioning therefore gives
\[
\boxed{\qquad
e^{-C R^3}\le\phi_0(\mathcal E_R)\le e^{-c r^3}.
\qquad}
\tag{TC21}
\]
One could also use the prescribed closed separating surfaces for an \(e^{-c r^2}\) upper bound. These are statements at \(u=0\), sufficient to refute the proposed pointwise joining comparison at the actual critical state. No uniform probability statement over the tilted interval is claimed: at \(u>0\), additional remote bonds crossing the proposed clusters would also need to be accounted for.

The gain normalization cannot compensate for this particular event's rarity at the base state. The unit-mass source has at most \(CR^3\) sites, so GKS and Cauchy--Schwarz give
\[
v_R=\sum_{a,b}w_aw_bG(a,b)\ge\sum_aw_a^2\ge cR^{-3}.
\]
The SQ upper comparison \(v_R\le Ch_R\) implies \(h_R^{-2}\le CR^6\). Since \(U_*,W_*\le C/h_R\), where these are the sums of the positive source coefficients, the full direct term is bounded in absolute value by \(C U_*(U_*+W_*)\le C h_R^{-2}\). Consequently
\[
E_{\phi_0}\!\left[
\mathbf1_{\mathcal E_R}
\left|\sum_{a<b}w_aw_bJ_{DU}^{ab}\right|\right]
\le C R^6e^{-cr^3}\longrightarrow0
\quad\text{when }r=\rho R,\ \rho>0\text{ is fixed}.
\tag{TC21a}
\]
This uses the actual gain-normalized response, not a substituted product of near and far variances. It is only a base-state estimate, not a bound on the witness under the full tilted interval.

The negative direct increment therefore does not refute a positive expectation in (BT27), and this explicit event does not supply a positive-weight family of negative normalized responses. It only refutes a deterministic cluster-by-cluster boundary-mass domination in the required thick geometry.

## 6. The remaining reweight budget

The omitted term cannot be assigned a sign by association. In fact
\[
A_{DU}=A_{WU}-A_{UU},
\]
and both summands are increasing. Each of their covariances with \(I_{ab}\) is nonnegative, but their difference has no resulting order. If
\(U_*\) and \(W_*\) are the sums of the positive coefficients in \(U,W\), then
\[
-U_*^2\le A_{DU}\le U_*W_*,\qquad
U_*,W_*\asymp h_R^{-1}.
\]
The exact Bernoulli covariance identity consequently gives the elementary single-direction bound
\[
\left|\operatorname{Cov}_{\phi_u}(A_{DU},I_{ab})\right|
\le U_*(U_*+W_*)\,p_u(1-p_u)
\le C h_R^{-2}p_u(1-p_u),
\quad p_u=\phi_u(I_{ab}).
\tag{TC22}
\]
This rough upper bound supplies no normalized \(o_R(1)\) error. It does not prove a lower bound on the actual reweight response, and it must not be compared directly with the pointwise increment (TC17) on a rare event. For example the factor \(p_u\) itself can be small. The much better bound for the integrated, source-weighted responses is already paid by (TC10): each positive reweight part and each positive direct part is at most \((1-\lambda)^{-1}\). This uniform budget still gives neither a vanishing error nor a favorable sign for their differences.

The attempted proof was to combine the block conditional terms first, then use FK cluster joining and the native exit geometry to prove that the result increases under the remote tilt. Equations (TC4)–(TC11) pay the exact law change and its uniform response size. Equations (TC17)–(TC19) show that the proposed pointwise comparison is false on genuine positive-volume near clusters in the full critical lattice. The surviving issue is an averaged balance between direct joining and reweighting for these prescribed native coefficients; no estimate proving that balance positive, or bounded away from zero, is obtained here.

The criticality input is precisely the existence of arbitrarily large SQ windows and the comparisons used in (TC16). The FK identities and budget (TC10) hold at other temperatures too. At fixed \(\beta<\beta_c\), none of them restores the original separated-source physical weight once \(R\gg\xi(\beta)\), as established in [critical-scale-weight](critical-scale-weight.md). The same \(M_R\) is retained throughout this test; simultaneous dilation of near and far scales has not been turned into an iteration. No ordered-side argument is used.

The companion [thick-block-budget](thick-block-budget.md) quantifies the original conditional-variance and conditional-mean responses jointly, including the cancellation forced along a hypothetical vanishing-Binder subsequence. The two notes leave the same (BT27) lower bound unpaid.

Run `uv run python script/verify_thick_block.py` from this unit for an independent exact check of (TC4)–(TC7). It enumerates spin and FK laws separately on one filled finite cube, including the projected old-bond density. The arbitrary positive coefficients, rational coupling and overlapping test supports are explicitly identified as an algebra audit; they are not substituted for the critical native geometry in the proofs above.
