# Universal source-moment closure for the actual full overlap

Twenty-second exploration batch for phase-2-session-1. Date: 2026-10-29 UTC. Starting remote main and preceding own batch: 32083393201365103a4f30769edec0cf21c25e83. The root repository guide and the unit ENTRY.md were reread in full. These are author derivations in a continuing exploration, without an independent review or a literature-priority claim.

The actual random-domain identity from AV yields a graph-independent bound on every rooted conditional fourth moment. Thus the auxiliary fourth norm used in the finite-edge recurrence EI is always controlled by the raw odd response, not only on forests. A second application gives convexity and positive-source Minkowski for that raw response. These facts do not provide the missing uniform response comparison on the fixed critical cubic lattice.

## 1. Original source and exact conditional domain

Work on any finite free zero-field ferromagnetic pair-Ising graph with finite nonnegative couplings. All original source coefficients are nonnegative:
\[
X_w=\sum_iw_i\sigma_i,\quad w_i\ge0,\qquad C=EX_w^2>0.
\]
For two independent original replicas write \(X'_w=\sum_iw_i\tau_i\), \(q_i=\sigma_i\tau_i\), and
\[
\begin{gathered}
T_w(q)=E[X_wX'_w\mid q],\qquad M_w(q)=E[X_w^2\mid q],\\
N(w)=ET_w(q)^2,\qquad F(w)=-\tfrac12\kappa_4(X_w),\\
A_u(q)=E[X_w\sigma_u\mid q]\ge0,\qquad
\alpha_u=EX_w\sigma_u,\\
\mathcal T_u=-\kappa_4(X_w,X_w,X_w,\sigma_u),\qquad
k_u=E[q_uT_w(q)A_u(q)].
\end{gathered}
\tag{UM1}
\]
The complete original overlap is observed here. A source parameter \(w\) changes the observable, not this original probability law.

At fixed \(q\), the two sign domains \(D_\pm(q)=\{i:q_i=\pm1\}\) carry independent free zero-field Ising models with the original couplings doubled. Put
\[
Y_\pm=\sum_{i\in D_\pm}w_i\sigma_i,\qquad
C_\pm=E_qY_\pm^2,\qquad
F_\pm(q;w)=-\tfrac12\kappa_{4,q}(Y_\pm).
\]
Empty domains and zero restricted sources contribute zero. Then
\[
M_w=C_++C_-,\qquad T_w=C_+-C_-.
\]
The physical identity and the actual-domain total-cumulance identity are
\[
N-F=\operatorname{Var}M_w,\qquad
\boxed{\quad
3N=F+2E(F_++F_-).
\quad}
\tag{UM2}
\]
These are the identities already derived in AV22–AV23 of [overlap-balance-20.md](overlap-balance-20.md).

For clarity, the second equality follows without any independent current representation. Conditional source means vanish, so
\[
\kappa_4(X_w)=E[-2(F_++F_-)]+3\operatorname{Var}M_w.
\]
Combine this with \(N-F=\operatorname{Var}M_w\). The random domain and its \(2J\) law remain the actual conditional ones throughout.

## 2. A universal rooted fourth-moment bound

Let \(D_u(q)\) be the sign domain containing \(u\). Conditional independence of the domains gives
\[
A_u(q)=E^{\,D_u(q),2J}[X_{w,D_u(q)}\sigma_u].
\]
The inherited single-overlap-query physical inequality, applied inside this finite free domain, is
\[
F_{D_u(q)}(w)\ge A_u(q)^4.
\]
It applies to an arbitrary positive restricted source and does not require a tree or an upper coupling bound. Consequently, pointwise in the original overlap,
\[
\boxed{\quad
A_u(q)^4\le F_{D_u(q)}(w)\le F_+(q;w)+F_-(q;w).
\quad}
\tag{UM3}
\]
The last step uses nonnegativity of the other domain's physical fourth deficit.

Averaging and using UM2 yields
\[
\boxed{\quad
\mathcal B:=\max_u EA_u^4
\le\frac{3N-F}{2}\le\frac32N.
\quad}
\tag{UM4}
\]
This holds on every finite original ferromagnetic graph. It strengthens the scope and constant of the forest-only estimate EI19: that earlier estimate remains valid, while its forest pairing proof is no longer needed as a hypothesis for the scalar finite-edge recurrence.

For later source bookkeeping there is also a weighted statement. In each domain, the inherited pinned-GHS bound is
\(\mathcal T_u^{D}\ge2(A_u^D)^3\). Euler's identity gives
\(\sum_{u\in D}w_u\mathcal T_u^D=2F_D\). Hence
\[
\boxed{\quad
\sum_uw_uA_u(q)^3\le F_+(q;w)+F_-(q;w),\qquad
\sum_uw_uEA_u^3\le\frac{3N-F}{2}.
\quad}
\tag{UM5}
\]
The maximum in UM4 cannot be replaced by an unweighted sum over arbitrary query roots by this argument.

## 3. Raw rooted second moments from the mixed response

AV21 gives another exact original-law identity:
\[
3k_u=\frac{\mathcal T_u}{2}+H_u.
\tag{UM6}
\]
Here \(H_u\) is the actual agreement-domain rooted fourth deficit averaged under the original relative overlap law conditioned on \(q_u=+1\). It is not an expectation under an independent original-current law.

Pinned GHS in that free conditional domain gives
\[
H_u\ge2EA_u^3.
\]
The expectation on the right can be under the unconditioned original overlap because \(A_u(q)\) is invariant under the global overlap flip. Cauchy–Schwarz then gives
\((EA_u^2)^2\le(EA_u)(EA_u^3)=\alpha_uEA_u^3\). Thus
\[
\boxed{\quad
(EA_u^2)^2
\le\frac32\alpha_uk_u-\frac14\alpha_u\mathcal T_u.
\quad}
\tag{UM7}
\]
The formula also holds when \(\alpha_u=0\): nonnegativity of \(A_u\) and its zero mean force \(A_u=0\) almost surely. No division by a root correlation is required.

In particular, any already paid mixed certificate
\[
k_u\le\frac L2\mathcal T_u
\]
automatically implies
\[
\boxed{\quad
(EA_u^2)^2\le\frac{3L-1}{4}\alpha_u\mathcal T_u.
\quad}
\tag{UM8}
\]
Likewise a scalar certificate \(N\le LF\) gives
\[
\boxed{\quad
\max_uEA_u^4\le\frac{3L-1}{2}F.
\quad}
\tag{UM9}
\]
These are useful closures for new model classes where the mixed or scalar bound is paid directly, without a marked Gram representation. They do not prove those still-needed upper certificates on a general graph.

The same calculation gives the universal lower comparison
\[
3k_u\ge\frac{\mathcal T_u}{2}+2EA_u^3
\ge\frac{\mathcal T_u}{2}+2\alpha_u^3.
\tag{UM10}
\]
Its direction is opposite to the unresolved general upper bound on \(k_u/\mathcal T_u\).

## 4. Positive-source coefficient and convexity structure

For a fixed graph the quantities \(F(w)\), \(N(w)\), and \(F_\pm(q;w)\) are homogeneous quartic polynomials in \(w\). The overlap law in the expectation does not depend on \(w\).

The inherited repeated-label Lebowitz inequality makes every coefficient of each \(F_\pm(q;w)\) nonnegative. Equation UM2 therefore proves the coefficientwise statement
\[
\boxed{\quad
3N(w)-F(w)=2E[F_+(q;w)+F_-(q;w)]
\quad\text{has nonnegative coefficients}.
\quad}
\tag{UM11}
\]
This is stronger than a scalar inequality on nonnegative sources. It permits differentiating an explicitly coefficientwise comparison, as used in the companion leaf-source argument. It does not say that \(N-F=\operatorname{Var}M\) has nonnegative coefficients.

There is also a useful unsymmetrized coefficient fact. Define
\[
B_{ab}(q)=E[\sigma_a\sigma_b\mid q],\qquad
\rho_{ab}(q)=E[\sigma_a\tau_b\mid q]=q_aB_{ab}(q).
\]
For an arbitrary finite ferromagnetic graph, \(\rho_{ab}\) is increasing in all overlap coordinates, including \(a,b\). If the marked signs disagree it is zero. With both signs plus it is a positive free-domain correlation increasing with domain enlargement; with both signs minus it is the negative of such a correlation and increases when the minus domain shrinks. Flipping a marked coordinate crosses only from a nonpositive value to zero, or from zero to a nonnegative value. These facts are GKS in the actual induced domain.

The original overlap law is lattice-FKG by LI5, and \(E\rho_{ab}=E[\sigma_a\tau_b]=0\). Thus
\[
\boxed{\quad
E[\rho_{ab}\rho_{cd}]\ge0
\quad\text{for every four marks, including repetitions}.
\quad}
\tag{UM12}
\]
This is entrywise positivity. The matrix with \(c,d\) as its two indices at fixed \(a,b\) has not been proved positive semidefinite on general graphs.

Next apply the inherited frozen 3.3.2 positive-source convexity to the original physical \(F\) and separately to the restricted source in each actual domain. Restriction is a linear map, so each \(F_\pm(q;\cdot)\) is convex on the nonnegative source cone. Their average has the same property. By UM2,
\[
\boxed{\quad
N(\cdot)\ \text{and}\ 3N(\cdot)-F(\cdot)
\ \text{are convex on the nonnegative source cone}.
\quad}
\tag{UM13}
\]
For a signed direction \(h\), the corresponding local curvature statement is
\[
3D^2N(w)[h,h]
=D^2F(w)[h,h]
+2E\,D^2(F_++F_-)(w)[h,h]
\ge D^2F(w)[h,h]\ge0
\]
whenever the source path remains in that cone.

Homogeneity now gives positive-source Minkowski:
\[
\boxed{\quad
N(w+v)^{1/4}\le N(w)^{1/4}+N(v)^{1/4}
\qquad(w,v\ge0).
\quad}
\tag{UM14}
\]
Indeed, for \(a=N(w)^{1/4}>0\), \(b=N(v)^{1/4}>0\), convexity of the unit sublevel set applied to
\((w+v)/(a+b)=[a/(a+b)]w/a+[b/(a+b)]v/b\) proves the claim. Zero sources follow directly. Positivity for nonzero sources follows from \(N\ge F\ge\sum_iw_i^4\).

This is an application of the inherited physical convexity and the actual-domain identity. It is not a claim of signed-source norm structure, marked-matrix positivity, or convexity of every partially observed response. In particular, conditional centering under a spin projection does not make the full-overlap derivative of \(N\) vanish.

## 5. Closing the finite-edge recurrence with one scalar ratio

Increase an original coupling between distinct \(u,v\) by \(j\ge0\). Use the same original positive source before and after the change. Write
\[
z=E e^{j\sigma_u\sigma_v},\qquad k=\tanh(2j),
\]
and let a subscript \(+\) denote the new graph.

The exact same-output update EI7–EI12 and the positive current-numerator comparison EI16 give
\[
\sqrt{N_+}\le\frac{e^j}{z}
\left(\sqrt N+2k\sqrt{\mathcal B}\right),\qquad
F_+\ge z^{-2}F.
\tag{UM15}
\]
These are adopted finite-strength identities and bounds; their original-source normalization and overlap law are preserved. UM4 removes the need to propagate a second norm:
\[
\boxed{\quad
n_+\le e^j\left[
n+2\tanh(2j)\sqrt{\frac{3n^2-1}{2}}
\right],\qquad n=\sqrt{N/F}\ge1.
\quad}
\tag{UM16}
\]
The right-hand side is increasing in \(n\). Hence an arbitrary starting graph with the single certificate \(N\le LF\) gives
\[
\boxed{\quad
N_+\le
e^{2j}
\left[\sqrt L+\sqrt{2(3L-1)}\,\tanh(2j)\right]^2F_+.
\quad}
\tag{UM17}
\]
No forest or separate rooted fourth-moment hypothesis is required of that starting graph.

Since \(\sqrt{(3n^2-1)/2}\le\sqrt{3/2}\,n\),
\[
n_+\le e^j[1+\sqrt6\tanh(2j)]n
\le e^{(1+2\sqrt6)j}n.
\]
For any sequence of nonnegative coupling increases with total mass \(S\), this gives
\[
\boxed{\quad
N_{\mathrm{final}}
\le L_{\mathrm{initial}}
e^{(2+4\sqrt6)S}F_{\mathrm{final}}.
\quad}
\tag{UM18}
\]
The finite-step product
\(L_{\mathrm{initial}}e^{2S}\prod_\ell[1+\sqrt6\tanh(2j_\ell)]^2\)
is another valid bound. Iterating UM16 retains its sharper subtraction of one.

If the initial graph is a free forest with original edge cap \(J_*\), FT supplies \(L_{\mathrm{initial}}=e^{2J_*}\). Thus UM18 improves the former coarse EI exponent \(2J_*+18S\) to
\(2J_*+(2+4\sqrt6)S\), and extends the scalar starting interface to any already paid cyclic graph.

The total extra coupling \(S\) is still a required cost. It diverges when one restores all omitted fixed-strength edges in growing cubic boxes. No uniform cubic comparison follows from UM18 alone, and no scalar inequality has been differentiated to infer a marked coefficient comparison.

## 6. Coarsening with arbitrary hidden source marks

The global monotonicity of \(\rho_{ab}\) also removes the visible-mark restriction from the coefficientwise coarsening interface ST17. For a coordinate record \(q_I\), allow all four labels to be anywhere in the original graph, and set
\[
\rho^I_{ab}=E[\rho_{ab}(q)\mid q_I],\qquad
R^I_{ab,cd}=E[\rho^I_{ab}\rho^I_{cd}].
\]
Lattice-FKG implies stochastic monotonicity of the hidden conditional law in the fixed coordinates: changing a fixed coordinate upwards gives an increasing likelihood ratio on the others. Together with monotonicity of \(\rho_{ab}\) itself, this makes \(\rho^I_{ab}\) increasing in \(q_I\), without requiring \(a,b\in I\).

For \(I\subseteq J\), the conditional marginal of \(q_{J\setminus I}\) given \(q_I\) is associated. The tower identity therefore gives
\[
\boxed{\quad
R^J_{ab,cd}-R^I_{ab,cd}
=E\,\operatorname{Cov}(\rho^J_{ab},\rho^J_{cd}\mid q_I)
\ge0.
\quad}
\tag{UM19}
\]
At the empty record the coefficient is zero, since \(E\rho_{ab}=0\). In particular all these partial-record coefficients are nonnegative. Independent random reveal masks preserve the inequalities by averaging, and masks ordered by their coordinate probabilities may be coupled by inclusion.

For an actual Gaussian record \(Y_i=\sqrt{s_i}\,q_i+Z_i\), with \(s_i\ge0\) and independent standard Gaussian noise, the posterior is
\[
\mu(dq\mid Y)\ \propto\ \mu(dq)
\exp\!\left(\sum_i\sqrt{s_i}Y_iq_i\right).
\]
It remains lattice-FKG. Conditional covariance of the increasing functions \(\rho_{ab},\rho_{cd}\) is nonnegative, giving the upper bound below. The posterior mean is increasing in each \(Y_i\), because its derivative is
\(\sqrt{s_i}\operatorname{Cov}(\rho_{ab},q_i\mid Y)\ge0\).
The output \(Y\) is associated: it is an increasing coordinate map of the independent product of the associated \(q\) law and the Gaussian-noise law. Thus its two posterior means have nonnegative covariance. Together,
\[
\boxed{\quad
0\le
R^{Y}_{ab,cd}:=E[E(\rho_{ab}\mid Y)E(\rho_{cd}\mid Y)]
\le R^{\mathrm{full}}_{ab,cd}.
\quad}
\tag{UM20}
\]
Adding independent Gaussian observation increments preserves this coefficient order. Conditional on the previous record, the new output is again an increasing map of a lattice-FKG posterior and independent noise; its posterior means are increasing. The same conditional covariance argument applies. The combined Gaussian records are equivalent to the single record with the sum of their coordinate strengths.

These conclusions use the actual posterior with all original correlations retained. They do not replace it with a product spin law. They also hold with coordinate pins already included, by conditioning first.

For any of these records \(\mathcal Y\), put
\[
T_{\mathcal Y}=E[X_wX'_w\mid\mathcal Y],\qquad
S_{u,\mathcal Y}=E[X_w\tau_u\mid\mathcal Y],\qquad
\widehat k_{u,\mathcal Y}=E[T_{\mathcal Y}S_{u,\mathcal Y}].
\]
The identity \(\partial_{w_u}E T_{\mathcal Y}^2=4\widehat k_{u,\mathcal Y}\) follows from replica exchange symmetry. Contracting UM19–UM20 with nonnegative source coefficients proves
\[
\boxed{\quad
0\le\widehat k_{u,\mathcal Y}\le k_u,\qquad
E T_{\mathcal Y}^2\le N
\quad\text{for every original root, observed or hidden}.
\quad}
\tag{UM21}
\]
At the complete record \(S_{u,\mathrm{full}}=q_uA_u\), so the mixed response agrees with UM1. At an empty record it is zero, so the hard-root lower bound \(\alpha_u^3\) is not asserted for a hidden root.

Finally \(A_{u,\mathcal Y}=E[X_w\sigma_u\mid\mathcal Y]=E[A_u(q)\mid\mathcal Y]\). Jensen transfers UM8–UM9 to its second and fourth raw moments, regardless of root visibility, whenever the full-record upper certificates were paid. These are upper comparisons and source-derivative identities; they supply no positive lower bound on the partially observed odd-minus-even physical contrast.

## 7. Scope and provenance

All conclusions concern finite original free zero-field pair-Ising ferromagnets. The domain identities and convexity statements use the complete original overlap; Section 6 states the separate partial-coordinate and Gaussian upper comparisons. Fixed finite-coordinate response upper bounds can be carried through a specified finite-volume exhaustion when their constants have already been controlled; no varying-source scaling-limit exchange or uniform critical amplitude is supplied here.

The actual domain identity is AV22–AV23 and the rooted identity is AV21 of [overlap-balance-20.md](overlap-balance-20.md). The source single-query physical bound and pinned-GHS rooted inequality retain the provenance in AR18, AV12, and BD6 of [overlap-balance-19.md](overlap-balance-19.md) and [overlap-decoration-18.md](overlap-decoration-18.md). The \(2J\) domain models satisfy their original finite free zero-field hypotheses.

The fixed-pair cumulant positivity and positive-source convexity are inherited from Sections 1 and 7 of frozen [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7. Those inputs were adopted with explicit provenance in prior work and have not been re-audited here. UM13–UM14 are their applications to the actual full-overlap response.

The overlap lattice-FKG input is LI5 of [overlap-source-18.md](overlap-source-18.md). UM19 extends ST17 of [overlap-triangle-19.md](overlap-triangle-19.md) to hidden marks by applying that same conditional association to the globally increasing cross-replica kernel itself. UM20–UM21 give its Gaussian and mixed-source consequences. Finite-edge updates, conditional Lebowitz bounds, and the current-numerator partition comparison are EI7–EI16 of [overlap-source-17.md](overlap-source-17.md), with the original current switching citation retained there. FT's initial scalar bound is in [overlap-source-16.md](overlap-source-16.md).

The root contributor developed UM3–UM10, the convexity application, the hidden-mark/Gaussian coarsening consequences and the scalar recurrence closure, and shared them with the other continuations during their development. The root and the signal-geometry contributor both identified the increasing \(\rho_{ab}\) representation and its coefficient positivity while developing the leaf proof. This is joint theorem development. No independent review, numerical example scan, replacement posterior, or new external theorem is used.

The general upper comparisons \(N\le LF\) and \(k_u\le(L/2)\mathcal T_u\), the original critical cubic positive signal floor, fixed positive-time observation margin, fixed pure-power field normalization, and the complete conformal scaling-limit problem remain open in their stated generality.
