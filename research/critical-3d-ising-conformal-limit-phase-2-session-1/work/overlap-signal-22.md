# Visible allocation after hiding a source-free forest layer

Twenty-third exploration batch for phase-2-session-1. Date: 2026-10-28 (America/Los_Angeles). Starting published main: 7650dbc0ddb3a30da3bbbcfeb27668dcecea7990. The root guide and unit ENTRY.md were read in full. This is author theorem development, without an independent review or a literature-priority claim.

The main new signal estimate pays the loss from unobserved forest vertices using their exact precision matrix. If the hidden vertices are mutually nonadjacent, carry no source, and have degree at most \(d\), their removal loses at most a factor \(d\) of the optimized original signal. This is independent of the number of hidden vertices and of the depth, volume, and degree of the observed forest.

Together with the existing exact triangle-to-star extension, the estimate gives
\[
\delta_X\le3\mathcal A_{\mathrm{original}}
\]
for arbitrary positive sources on any forest of edge and triangle blocks. The new Gaussian parity theorem of [retained-response-22.md](retained-response-22.md), combined with the already paid full lifted response, then gives a positive actual Gaussian observation window on this cyclic class. Only the original edge-coupling upper bound enters the uniform time. All original vertices are observed; the auxiliary star centers are not.

The hidden-layer condition is substantive. A fixed-degree tree with arbitrarily many hidden branching levels can have a positive original physical deficit and vanishing optimized signal on all source leaves. An exact family at the end makes this distinction without numerical examples.

## 1. Original source and allocation

Start with a finite free zero-field ferromagnetic forest \(T=(V,E)\), with finite nonnegative edge couplings. Remove zero edges and work componentwise when needed. Fix
\[
X=\sum_{i\in V}w_i\sigma_i,\qquad
w_i\ge0,\quad w\ne0,\quad
C=EX^2,
\]
\[
G_{ij}=E\sigma_i\sigma_j,\quad
K_{ij}=G_{ij}^2,\quad
g_i=EX\sigma_i,\quad h_i=g_i^2/C,\quad
F=-\tfrac12\kappa_4(X),\quad \delta_X=F/C^2.
\tag{VS1}
\]
For an available vertex set \(I\), define the original diagonal capacity
\[
\mathcal A_I
=\max_{D_uK_{II}D_u\preceq I}
\sum_{i\in I}u_i^2h_i^2,\qquad u_i\ge0.
\tag{VS2}
\]
The variance \(C\), source coefficients, and original spin law are the same for all observation sets. The normalization in VS1 is a dimensionless diagnostic; it does not replace the fixed pure-power field normalization in the original problem.

The inherited SG3–SG13 cone formula and CM22–CM27 tree potential theorem give
\[
\mathcal A_V=h^{\mathsf T}K^{-1}h,\qquad
\mathcal A_I=h_I^{\mathsf T}K_{II}^{-1}h_I,
\qquad K^{-1}h\ge0.
\tag{VS3}
\]
The observed-subset identity in VS3 holds on the original tree even when some source lies outside \(I\). The source restriction used below is an additional hypothesis needed to control how much this capacity decreases.

FC17–FC25 further give, when all forest vertices are available,
\[
\delta_X\le\mathcal A_V.
\tag{VS4}
\]
The task is to pay VS4 after specified vertices are hidden, rather than assume that observing the source support is sufficient.

## 2. Exact Schur loss for a hidden layer

Write \(V=I\sqcup H\), and suppose:

1. Every hidden vertex has zero original source weight: \(w_a=0\) for \(a\in H\).
2. No two hidden vertices are joined by a positive-coupling edge.
3. Every hidden vertex has at most \(d\) positive-coupling neighbors, where \(d\ge1\) is fixed.

There is no degree bound on visible vertices and no restriction on how many hidden vertices attach to one visible vertex.

Put
\[
L=K^{-1},\qquad v=Lh\ge0.
\]
For arbitrary \(H\), completing the precision-matrix square gives
\[
\begin{aligned}
h^{\mathsf T}Lh
&=h_I^{\mathsf T}
 \bigl(L_{II}-L_{IH}L_{HH}^{-1}L_{HI}\bigr)h_I\\
&\quad+
\bigl(L_{HH}h_H+L_{HI}h_I\bigr)^{\mathsf T}
L_{HH}^{-1}
\bigl(L_{HH}h_H+L_{HI}h_I\bigr).
\end{aligned}
\]
The Schur complement in the first line is \(K_{II}^{-1}\), while the vector in the second line is \(v_H\). Hence
\[
\boxed{\quad
\mathcal A_V-\mathcal A_I
=v_H^{\mathsf T}L_{HH}^{-1}v_H.
\quad}
\tag{VS5}
\]
This is an exact capacity loss, not a comparison of two different source laws.

The tree precision has off-diagonal entries only on its edges. The independent-layer hypothesis therefore makes \(L_{HH}\) diagonal:
\[
L_{aa}=1+\sum_{j\sim a}
\frac{\theta_{aj}^4}{1-\theta_{aj}^4},
\qquad \theta_{aj}=\tanh J_{aj}.
\tag{VS6}
\]
Consequently
\[
\mathcal A_V-\mathcal A_I
=\sum_{a\in H}\frac{v_a^2}{L_{aa}}.
\tag{VS7}
\]
The disappearance of all cross-hidden terms is exactly where this geometric hypothesis enters.

### The original source bounds each local loss

Fix a hidden vertex \(a\) with \(g_a>0\). For each neighbor \(j\), let
\[
S_{j\to a}
=\sum_{x\text{ in the branch beyond }j}w_xG_{jx},
\qquad b_j=\theta_{aj}S_{j\to a},\qquad
\beta_j=b_j/g_a.
\]
Since \(w_a=0\), \(g_a=\sum_jb_j\), so \(\beta_j\ge0\) and \(\sum_j\beta_j=1\). The CM25 branch-source expansion gives
\[
v_a
=\frac1C\sum_{j\sim a}
\frac{1-\theta_{aj}^2}{1+\theta_{aj}^2}\,
b_j(g_a-b_j)
=h_a\sum_{j\sim a}c_j\beta_j(1-\beta_j),
\qquad
c_j=\frac{1-\theta_{aj}^2}{1+\theta_{aj}^2}.
\tag{VS8}
\]
This uses the original positive source, not an arbitrary nonnegative vector \(h\).

If the degree of \(a\) is \(d_a\ge1\), then
\[
0\le\frac{v_a}{h_a}
\le\sum_j\beta_j(1-\beta_j)
=1-\sum_j\beta_j^2
\le1-\frac1{d_a}
\le1-\frac1d.
\tag{VS9}
\]
If \(g_a=0\), all source branch sums vanish and \(v_a=0\); that vertex contributes nothing. An isolated hidden vertex also has zero contribution. In particular a hidden degree-one vertex contributes no loss at all.

Because \(L_{aa}\ge1\), VS7–VS9 imply
\[
\begin{aligned}
\mathcal A_V-\mathcal A_I
&\le\left(1-\frac1d\right)
\sum_{a\in H}h_av_a\\
&\le\left(1-\frac1d\right)h^{\mathsf T}v
=\left(1-\frac1d\right)\mathcal A_V.
\end{aligned}
\]
The second inequality uses \(h,v\ge0\), already paid by the actual tree source theorem. Therefore
\[
\boxed{\quad
\frac1d\,\mathcal A_V\le\mathcal A_I\le\mathcal A_V,
\qquad
\delta_X\le d\,\mathcal A_I.
\quad}
\tag{VS10}
\]
The constants are independent of the number and location of the hidden vertices, the forest depth, all visible degrees, and all finite couplings.

### A sharper source-specific coefficient

The proof retains a useful exact refinement. Set
\[
\eta_a(X)=
\frac{\sum_{j\sim a}c_j\beta_j(1-\beta_j)}
     {1+\sum_{j\sim a}\theta_{aj}^4/(1-\theta_{aj}^4)}
\]
when \(g_a>0\), and set \(\eta_a=0\) otherwise. Let
\(\eta_*(X)=\max_{a\in H}\eta_a(X)\), with the empty maximum equal to zero. Then
\[
\boxed{\quad
\mathcal A_I
=\mathcal A_V-\sum_{a\in H}\eta_a(X)h_av_a
\ge[1-\eta_*(X)]\mathcal A_V,
\qquad
\eta_*(X)\le1-\frac1d.
\quad}
\tag{VS11}
\]
For example, if only one branch beyond a hidden vertex contains source, its \(\beta\)-profile is concentrated at one coordinate and its exact loss vanishes. A very strong incident edge also increases the denominator in \(\eta_a\). The uniform factor \(d\) need not be the best constant for a fixed original source.

## 3. An observed branching skeleton is sufficient on a forest

There is also a loss-free geometric sufficient condition for the reverse comparison itself. It does not assert that every removed vertex makes zero capacity loss.

For each source-containing component of the original forest, take the minimal subtree connecting its positive source support. Retain every source vertex and every vertex of degree at least three in this subtree. Call this finite set \(B\). Assume \(B\subseteq I\).

Summing out a zero-source pendant branch multiplies the conditional partition function at its attachment by a constant independent of the attachment spin. A chain of zero-source degree-two vertices can be summed out exactly: the effective edge correlation is the product of the original \(\tanh J_e\)'s along the chain. Thus the joint marginal on \(B\) is a free zero-field ferromagnetic forest, with the same law of \(X\), the same \(C,F,\delta_X\), and the same correlations \(G_{xy}\) at retained vertices.

Apply FC25 to that reduced forest, now observing all its vertices. The cone variational formula makes capacity monotone under enlargement of the available set. Hence
\[
\boxed{\quad
B\subseteq I\quad\Longrightarrow\quad
\delta_X\le\mathcal A_B\le\mathcal A_I.
\quad}
\tag{VS12}
\]
It is not necessary to observe every original degree-two vertex or every zero-source side branch. The branching vertices in the source-connecting skeleton are the relevant additional sites in this sufficient condition. Hiding many such branching vertices is different, as Section 6 demonstrates.

## 4. Exact original-law consequence for triangle blocks

Let the original finite graph \(H_{\mathrm o}=(V_{\mathrm o},E_{\mathrm o})\), after deleting zero edges, have only single-edge and triangle biconnected blocks. Their articulation arrangement is unrestricted. All original sources remain nonnegative and arbitrary on \(V_{\mathrm o}\).

The exact star–triangle extension ST4–ST7 in [overlap-triangle-19.md](overlap-triangle-19.md) replaces each positive triangle by a new center \(a\), joined to its three original vertices. If the isolated original triangle correlations are \(g_{12},g_{13},g_{23}\), its three star edge correlations are
\[
\lambda_1=\sqrt{\frac{g_{12}g_{13}}{g_{23}}},
\quad
\lambda_2=\sqrt{\frac{g_{12}g_{23}}{g_{13}}},
\quad
\lambda_3=\sqrt{\frac{g_{13}g_{23}}{g_{12}}}.
\tag{VS13}
\]
They lie in \((0,1)\) for finite positive triangle couplings. The original triangle factor equals, up to a spin-independent factor, the star factor summed over its center. Replacing all blocks therefore produces a genuine free forest \(\widetilde T\) whose full marginal on \(V_{\mathrm o}\) is exactly the original Ising law. Zero-edge degenerate triangles are retained as their remaining forest edges instead.

Give the new centers source weight zero. They are mutually nonadjacent and have degree three. Two independent copies of \(\widetilde T\) restrict to the same original two-replica law, and the source \(X\) depends only on the original vertices. In particular the original capacity is exactly the capacity of that visible subset in the lifted forest; no auxiliary center is observed.

VS10, applied to the full lifted forest, now gives
\[
\boxed{\quad
\delta_X
\le\mathcal A_{\widetilde V}
\le3\mathcal A_{V_{\mathrm o}}.
\quad}
\tag{VS14}
\]
This holds without any fixed coupling cap or positive lower bound, as long as every coupling in each finite model is finite. For a fixed graph and source, VS11 can replace three by \(1/[1-\eta_*(X)]\).

The inverse source potential on the visible set remains nonnegative by CM27 on the lifted forest. Thus the exact original optimum is
\[
\mathcal A_{V_{\mathrm o}}
=h_{V_{\mathrm o}}^{\mathsf T}
K_{V_{\mathrm o}V_{\mathrm o}}^{-1}h_{V_{\mathrm o}},
\]
with the SG9 diagonal allocation. This is also consistent with the earlier CP cactus theorem. The new assertion is the paid reverse physical-deficit comparison after hiding the centers, not a new inverse-sign theorem.

### A full lifted variance bound using only the original upper cap

Suppose now that every original positive edge coupling is at most \(J_*<\infty\). Define
\[
\lambda_*=\sqrt{\tanh(2J_*)},\qquad
K_0=\operatorname{atanh}\lambda_*,
\qquad
L_\triangle=3e^{4K_0}.
\tag{VS15}
\]
If the original graph has no positive edges, the independent-spin constant one can be used instead.

ST15 proves \(g_{ij}\le\tanh(2J_*)=\lambda_*^2\) for each isolated triangle. Since \(\lambda_i\lambda_j=g_{ij}\), at most one of its star edges has \(\lambda_i>\lambda_*\). All original bridge edges are also weak in this sense. Therefore, after deleting the weak lifted edges, every remaining component is a star centered at an original vertex and contains at most three vertices along any simple path.

The already proved ST-B path estimate applies to the **complete lifted overlap**, with no upper bound on the exceptional strong star edges:
\[
\widetilde N
:=
E\!\left[E(XX'\mid\widetilde q)^2\right]
\le L_\triangle F.
\]
The exact full-response physical identity then yields
\[
\operatorname{Var}\widetilde m
\le(L_\triangle-1)\delta_X
\le3(L_\triangle-1)\mathcal A_{V_{\mathrm o}},
\qquad
\widetilde m=E[X^2/C\mid\widetilde q].
\tag{VS16}
\]
No positive lower original edge bound is needed. An arbitrarily small triangle coupling can produce an arbitrarily large but finite star coupling; the strong-component path estimate is precisely what pays this situation.

Projection onto the original overlap also gives \(N_{\mathrm o}\le\widetilde N\). Since the original optimized signal is the squared norm of a projection of \(XX'/C\), one obtains the two-sided diagnostic
\[
\frac13\delta_X
\le\mathcal A_{V_{\mathrm o}}
\le N_{\mathrm o}/C^2
\le L_\triangle\delta_X.
\tag{VS17}
\]

## 5. A positive Gaussian window on the original cyclic graph

Take the exact original optimizer \(u_*\) on \(V_{\mathrm o}\), and observe only
\[
Y_i(t)=\sqrt t\,u_{*,i}\sigma_i\tau_i+Z_i,
\qquad i\in V_{\mathrm o},
\tag{VS18}
\]
with independent standard Gaussian noises. Extend the allocation by zero on the hidden centers when viewing the same experiment on \(\widetilde T\). The prior allocation condition is unchanged, because its only nonzero block is the original \(K_{V_{\mathrm o}V_{\mathrm o}}\).

The actual overlap law on the lifted forest is a zero-field pair-Ising forest with edge correlations \(\lambda_e^2\). The likelihood in VS18 adds fields on original vertices and zero fields at hidden centers. FC6–FC14 apply at every finite observation outcome, with no upper coupling cap, and imply
\[
\operatorname{Cov}\!\left(
D_{u_*}\widetilde q\mid Y(t)=y
\right)\preceq I
\tag{VS19}
\]
after extension by zero. This is a statement about the actual posterior of this exact extension. Its restriction is the actual original posterior covariance. There is no claim that the marginal original overlap is itself a pair-Ising tree.

The function \(\widetilde m(\widetilde q)\) is even, and the full lifted overlap law is centrally symmetric. The new parity theorem QP10 and its source interface QP12 from [retained-response-22.md](retained-response-22.md) therefore apply. The complete parity proof was read for this joint application. Set
\[
c_*=e^2-e,\qquad
B_\triangle=3(L_\triangle-1).
\]
The tower property identifies the conditional source in the lifted and original experiments:
\[
E[\widetilde m\mid Y(t)]
=E[X^2/C\mid Y(t)].
\]
VS16 supplies the paid source-dependent terminal variance. Thus
\[
\boxed{\quad
\operatorname{Var}E[X^2/C\mid Y(t)]
\le c_*B_\triangle t^2e^{-2t}\mathcal A_{V_{\mathrm o}},
\qquad 0\le t\le1.
\quad}
\tag{VS20}
\]
The odd source remains the same \(XX'/C\), so its original linear-projection bound is \(t\mathcal A_{V_{\mathrm o}}/(1+t)\). Subtracting the two actual responses gives
\[
\begin{aligned}
\Delta_t^{\mathrm G}
&:=E\!\left[E(XX'/C\mid Y(t))^2\right]
-\operatorname{Var}E[X^2/C\mid Y(t)]\\
&\ge
\left[\frac{t}{1+t}
-c_*B_\triangle t^2e^{-2t}\right]
\mathcal A_{V_{\mathrm o}}.
\end{aligned}
\tag{VS21}
\]
In particular,
\[
\boxed{\quad
\Delta_t^{\mathrm G}\ge\frac14t\,\mathcal A_{V_{\mathrm o}},
\qquad
0<t\le t_\triangle:=
\frac{1}{1+12(e^2-e)(L_\triangle-1)}.
\quad}
\tag{VS22}
\]
The time depends only on the original finite upper cap \(J_*\). It is independent of the number, size, depth, or arrangement of triangle blocks, the original source support and weights, all articulation degrees, and the whole-spin covariance norm. It permits arbitrary positive sources on all original vertices, including every triangle interior relative to any selected backbone.

The unchanged original Gaussian physical interface gives \(\delta_X\ge\Delta_t^{\mathrm G}\). All even, odd, signal, and physical-deficit quantities belong to one original experiment. No new latent observation was added to obtain the positive difference.

This cyclic extension is a joint consequence of the new hidden-layer signal estimate and the independently developed same-batch Gaussian parity mechanism, together with the existing exact ST extension and full lifted variance bound. It is not obtained by summing a finite total-coupling perturbation cost over triangles.

## 6. Why bounded hidden degree alone is insufficient

The independent-layer hypothesis in Section 2 cannot be replaced by a bound on the maximum degree of the hidden induced forest. There is an exact fixed-degree family in which all source sites are observed but their optimized signal vanishes.

Choose a fixed integer \(b\ge2\) and a fixed \(0<\theta<1\) such that
\[
b\theta^2>1,\qquad b\theta^4<1.
\tag{VS23}
\]
Equivalently, \(\theta\) can be chosen in the nonempty interval
\((b^{-1/2},b^{-1/4})\). Use the free \(b\)-ary tree of depth \(R\), with every edge correlation equal to \(\theta\), source equal to the sum of its \(n_R=b^R\) leaf spins, and available set equal to these same leaves. All internal vertices are hidden. The maximum degree \(b+1\) and the original coupling \(J=\operatorname{atanh}\theta\) are fixed.

Two leaves whose last common ancestor is \(k\) levels above them have correlation \(\theta^{2k}\). From any fixed leaf, there are \((b-1)b^{k-1}\) leaves at that separation. Consequently the source covariance and squared-covariance row sums are exactly
\[
\chi_R^{\mathrm{leaf}}
=1+(b-1)\theta^2\sum_{k=0}^{R-1}(b\theta^2)^k,
\]
\[
B_R^{\mathrm{leaf}}
=1+(b-1)\theta^4\sum_{k=0}^{R-1}(b\theta^4)^k.
\tag{VS24}
\]
The original variance is \(C_R=n_R\chi_R^{\mathrm{leaf}}\), and every available normalized source factor equals
\(h_i=\chi_R^{\mathrm{leaf}}/n_R\).
The constant vector is the positive eigenvector of the leaf \(K\) with eigenvalue \(B_R^{\mathrm{leaf}}\). Hence its positive inverse potential gives the exact original diagonal optimum
\[
\mathcal A_{\mathrm{leaf},R}
=\frac{(\chi_R^{\mathrm{leaf}})^2}
       {n_RB_R^{\mathrm{leaf}}}
\asymp (b\theta^4)^R
\longrightarrow0.
\tag{VS25}
\]

The original root source correlation is
\(M_R=(b\theta)^R\). Directly from VS24,
\[
\frac{M_R^2}{C_R}
\longrightarrow
\frac{b\theta^2-1}{(b-1)\theta^2}>0.
\tag{VS26}
\]
Make the root available only for the following comparison, without changing the original law or source. The unit allocation at that root is admissible, so the full-vertex capacity is at least \((M_R^2/C_R)^2\). The existing forest response theorem FT26 gives
\[
\liminf_{R\to\infty}\delta_{X_R}
\ge e^{-2J}
\left[\frac{b\theta^2-1}{(b-1)\theta^2}\right]^2>0.
\tag{VS27}
\]
Thus no constant depending only on a fixed coupling and a fixed maximum degree can bound \(\delta_{X_R}/\mathcal A_{\mathrm{leaf},R}\) when arbitrarily many branching levels are hidden.

This strengthens the earlier missing-hub star boundary by keeping the entire original degree bound fixed. It does not refute the forest Gaussian theorem, VS10, or VS22: their paid available-set hypotheses differ. In particular the hidden vertices in this family contain adjacent internal levels, so VS7's diagonal precision reduction is unavailable.

## 7. A genuinely cyclic growing-mode family

For completeness, the positive cyclic window above can coexist with an unbounded collective spin covariance in a fixed-degree family.

Fix \(J_0>0\). Replace every edge of a rooted \(b\)-ary backbone tree by a triangle: retain the backbone edge, introduce one new original vertex, and join it to both endpoints, with all three couplings equal to \(J_0\). Different triangles share only the backbone articulation vertices. All these vertices are original and available. Put source weight one on the depth-\(R\) backbone leaves and zero elsewhere.

Let \(t=\tanh J_0\). Summing out the additional triangle vertex gives the exact effective backbone edge correlation
\[
\rho=\frac{t+t^2}{1+t^3}\in(0,1).
\tag{VS28}
\]
Choose a fixed \(b\) with \(b\rho^2>1\). The source marginal on the backbone is exactly the corresponding free tree source. The original root is an available vertex, so the recurrence used in FC32–FC34 yields
\[
\mathcal A_{V_{\mathrm o},R}
\ge
\left[\frac{b\rho^2-1}{(b-1)\rho^2}\right]^2>0,
\qquad
\|G_{V_{\mathrm o},R}\|_{\mathrm{op}}\longrightarrow\infty.
\tag{VS29}
\]
For the covariance assertion it is enough to use the source-leaf all-ones Rayleigh quotient; it grows like \((b\rho^2)^R\). The maximum original degree is bounded by \(2(b+1)\), and all original couplings equal the same \(J_0\).

Combining VS22 with VS29 gives a depth-uniform positive actual Gaussian response at every fixed \(t_{\mathrm{obs}}\in(0,t_\triangle]\), on graphs with an unbounded number of cycles and unbounded collective covariance. Their total added coupling relative to a spanning tree grows with the number of triangles, so a bound requiring a fixed total added coupling does not cover this family uniformly.

This family has a nonvanishing root source factor. It is not a realization of the fixed critical cubic compact-source family: SG26–SG28 in [overlap-signal-13.md](overlap-signal-13.md) already give its separate \(O(R^{-1})\) individual-factor bound. The all-scale collective signal floor for that compact-source family remains unproved; the Poisson-source envelope is not being substituted for the compact-source argument.

## 8. Provenance and remaining boundary

The exact cone allocation and optimizer are SG3–SG13 of [overlap-signal-13.md](overlap-signal-13.md). The original tree branch-source potential, inverse precision, and arbitrary-subset inverse positivity are CM22–CM27 of [overlap-signal-14.md](overlap-signal-14.md). Their complete needed proofs were read. The general cactus inverse theorem CP1–CP33 of [overlap-signal-15.md](overlap-signal-15.md) was also read while identifying the signal route; its inverse-sign conclusion is not a new result of this batch.

The full-vertex reverse comparison is FC17–FC25 of [retained-response-21.md](retained-response-21.md). The full forest response bound is FT13–FT26 of [overlap-source-16.md](overlap-source-16.md). The exact triangle marginal, short-strong-component path estimate, and complete lifted bound are ST4–ST16 of [overlap-triangle-19.md](overlap-triangle-19.md); their needed proofs were read for this extension.

The exact hidden-layer Schur loss, its source-dependent payment, the resulting visible reverse comparison, and the fixed-degree hidden-depth obstruction are developed here. The Gaussian parity theorem QP3–QP12 was developed by the forest-window contributor in the same batch. The root contributor coordinated its application to the visible signal estimate, and the signal contributor used the existing ST full lifted bound to remove any need for a uniform latent-edge cap in VS15–VS22. These are coordinated proof developments, not independent audits.

The original full-overlap and Gaussian source interfaces remain the frozen GA inputs adopted in the linked manuscripts. No independent-current law is substituted for the overlap law, and no arbitrary cyclic posterior is assumed to have the conditional covariance bound VS19.

The exact extension is specific to forests of edge and triangle blocks. A general source-bearing cycle of length at least four does not automatically have an exact hidden-forest representation preserving every original spin. General multi-contact cyclic blocks and the fixed critical cubic model remain outside VS22. A visible capacity bound alone would not replace that model's missing actual posterior covariance and source-variance budgets.

No critical compact-source all-scale signal floor, fixed pure-power amplitude, full real-spacing field limit, full Schwartz mixed-moment convergence, complete OS structure, or Möbius/SCT covariance has been obtained here. The source, probability law, and original problem's quantifiers remain unchanged.
