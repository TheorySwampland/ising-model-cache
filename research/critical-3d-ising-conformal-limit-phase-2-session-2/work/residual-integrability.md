# Sparse exceptional clusters and local conditional color integration

Date: 2026-10-26 (America/Los_Angeles). Forward exploration from main `669f471ef4ad4ad8e336b5ae7449b3077b67608b`. The complete unit `ENTRY.md` was read. This note develops the actual replica construction of [conditional-paths.md](conditional-paths.md); it is not an independent review of earlier work.

## 1. Result and exact scope

The root-cluster uniform-integrability target CP14 remains open. A different useful conclusion is available: large disagreement clusters occupy a uniformly sparse exceptional set, with **all fixed moments of its local density** controlled. This permits a mesoscopic separation into local conditional color integrals and exceptional colors, and makes the original field stable under arbitrary bounded changes on the exceptional dimers.

The main estimates are, for a deterministic coarse set B and its graph-distance n enlargement B^(+n),

\[
V_B:=\sum_C|C\cap B|^2,
\qquad
\boxed{\mathbb E\exp\{\beta V_B/|B|\}\le\sqrt2,}
\tag{RI1}
\]

\[
E_n:=\bigcup_{C:|C|>n}C,
\qquad
\boxed{|E_n\cap B|\le\frac{V_{B^{(+n)}}}{n+1}.}
\tag{RI2}
\]

Thus, for a cube B_R with R>=n, every fixed r>=1 satisfies

\[
\boxed{\|\,|E_n\cap B_R|\,\|_{L^r}
 \le C_{r,\beta}\frac{|B_R|}{n+1}.}
\tag{RI3}
\]

The constants are uniform over compatible tori. The same assertions hold in an auxiliary infinite-volume coupling whose one-copy marginal is the prescribed critical free state; that coupling is constructed below without asserting passage of the entire-record conditional posterior.

At a pure-power normalization b_a=c a^(3-Delta), any bounded change of the original spins on E_n has smeared-field L^r error O(a^(-Delta)/n). Choosing n comparable to a^(-gamma), Delta<gamma<1, sends this error and the physical diameter of each remaining color cluster to zero. For the actual pressure-inverse normalization, the classical lower pressure bound already used in RS3 gives b_a<=C a^(9/4). The fixed choice n comparable to a^(-7/8) then makes both quantities O(a^(1/8)), without any pressure exponent assumption.

These statements do not prove that the averaged absolute conditional susceptibility has a uniform spatial tail. They also do not provide an iterative RG closure: the retained geometry and background remain globally correlated, and the retained record is extensive. The local source functional is conditional on that record.

## 2. The quadratic color susceptibility has an exponential moment

Use precisely the finite joint law CP2--CP9, including its inverse conditional partition function. Conditional on q, the two tau fields are independent samples from the original dimer posterior. Conditional on q and their disagreement set D, the disagreement spins delta form a zero-field Ising model with doubled couplings. Sample its free FK bonds omega. Write C for the open components, with absent vertices having an empty cluster, and let epsilon_C be their independent fair colors.

It is convenient to include the agreement spins eta in the geometric/background record

\[
\mathcal G=(q,D,\eta,\omega).
\]

Given G, the epsilon_C remain independent and fair, and delta_z=epsilon_C on C. For a real deterministic finitely supported source t, put

\[
Y_t=\sum_z t_z\delta_z,
\qquad
V(t)=\mathbb E[Y_t^2\mid\mathcal G]
     =\sum_C\left(\sum_{z\in C}t_z\right)^2.
\tag{RI4}
\]

The original Gaussian domination, transferred to the exact replica difference in CP17, is

\[
\mathbb E e^{sY_t}\le
 \exp\left\{\frac{s^2\|t\|_2^2}{8\beta}\right\}.
\tag{RI5}
\]

For lambda>=0, conditional Jensen gives exp(lambda V(t))<=E[exp(lambda Y_t^2)|G]. If Z is an independent standard real Gaussian, Gaussian integration and (RI5) give

\[
\begin{aligned}
\mathbb E e^{\lambda V(t)}
&\le\mathbb E e^{\lambda Y_t^2}
 =\mathbb E_Z\mathbb E e^{\sqrt{2\lambda}ZY_t}\\
&\le\mathbb E_Z
       \exp\left\{\frac{\lambda\|t\|_2^2}{4\beta}Z^2\right\}
 =\left(1-\frac{\lambda\|t\|_2^2}{2\beta}\right)^{-1/2},
\end{aligned}
\tag{RI6}
\]

valid for 0<=lambda<2 beta/||t||_2^2. Nonnegative integrands justify the integrations. The zero source is treated separately.

Taking t=1_B and lambda=beta/|B| proves (RI1). In particular

\[
\Pr(V_B\ge u|B|)\le\sqrt2 e^{-\beta u},
\qquad
\|V_B\|_{L^r}
 \le\frac{|B|}{\beta}
       \bigl(\sqrt2\,\Gamma(r+1)\bigr)^{1/r}
\quad(r\ge1).
\tag{RI7}
\]

The moment bound follows by integrating the exponential tail; replacing that tail by its minimum with one can only improve it. The sharper first moment E V_B<=|B|/(8 beta) follows separately from CP18. No exact-variance Gaussian assertion is made.

Equation (RI1) controls the sum of squared occupancies of **all** clusters in B. CP20 controlled only the largest individual occupancy. In particular the susceptibility density V_(T_L)/L^3 has uniformly bounded exponential moments, even though uniform integrability of the root-cluster size is still not known.

## 3. Sparse exceptional occupancy in every fixed moment

Let n>=1 be an integer. If a connected cluster C has more than n vertices and meets B, a connected subtree of n+1 vertices can be grown from any root in C cap B. Every vertex of that subtree is at graph distance at most n from B. Hence

\[
|C\cap B^{(+n)}|\ge n+1
\quad\hbox{whenever }C\cap B\ne\varnothing,\ |C|>n.
\]

For each such cluster,

\[
|C\cap B|\le |C\cap B^{(+n)}|
 \le\frac{|C\cap B^{(+n)}|^2}{n+1}.
\]

Summing proves the deterministic inequality (RI2). Consequently

\[
\|\,|E_n\cap B|\,\|_{L^r}
 \le C_{r,\beta}\frac{|B^{(+n)}|}{n+1}.
\tag{RI8}
\]

For the coarse cube B_R in sup norm, graph enlargement is contained in B_(R+n). If R>=n, the volume ratio |B_(R+n)|/|B_R| is uniformly bounded, proving (RI3). The same argument works with shortest torus distances, including wrapping; it never requires an unproved independent-site estimate.

Translation invariance and CP10 also give the one-site density bound

\[
\Pr(0\in E_n)=\Pr(X_L>n)
 \le\frac1{8\beta(n+1)}.
\tag{RI9}
\]

The passage from this first-moment density bound to (RI3) is substantive. Arbitrary long-range dependence of exceptional indicators would prevent obtaining (RI3) by raising (RI9) to a power. Here connectedness and the exponential quadratic-color estimate provide that step.

## 4. An infinite-volume augmentation with the actual original marginal

This section is only needed to apply the sparse-exception estimate directly to the prescribed infinite critical field. It does not identify the full-record posterior limit left open in CF17/CL20.

At beta=beta_c, take any sequence of compatible tori tending locally to Z^3. Regard their exact joint laws of (q,D,eta,omega,delta) as laws on finite-alphabet coordinates indexed by vertices and nearest-neighbor edges. Compactness gives a local weakly convergent subsequence. Reconstruct each original fine-spin copy locally by

\[
\tau=\eta+\delta,\qquad
\tau'=\eta-\delta,\qquad
p_z=(-1)^{z_1}\tau_z,
\qquad
\sigma_{x_z^-}=q_z+p_z,\quad
\sigma_{x_z^+}=q_z-p_z.
\tag{RI10}
\]

Each finite-volume copy has the original Ising marginal. Critical uniqueness, already used in CF13--CF16, therefore identifies each limiting copy with the prescribed infinite-volume free critical state.

All limiting open clusters are finite almost surely. Indeed the event |C_z|>=j has a finite witness contained in the graph ball of radius j-1 about z: a connected set of j vertices. Thus its probability passes under local weak convergence. For every M,

\[
\mathbb E\min(|C_z|,M)
 =\sum_{j=1}^M\Pr(|C_z|\ge j)
 \le\frac1{8\beta_c}.
\tag{RI11}
\]

Monotone convergence gives E|C_z|<=1/(8 beta_c), and hence Pr(|C_z|=infinity)=0. A countable union over z excludes any infinite cluster.

The conditional coloring identity also survives. For a fixed finite connected vertex set C, the event that C is an entire open component is determined by its internal and incident boundary edges. In every finite joint law, on that event, flipping delta on C leaves (q,D,eta,omega) unchanged and preserves the law. This is a local identity, so it passes to the limit. Applying the identity to any finite collection of distinct finite components shows that their colors are uniform on all sign assignments, conditionally on G. Since every component is finite, this identifies the complete countable color family as conditionally independent fair signs.

The finitely supported source estimate (RI5) passes directly under local weak convergence, since the corresponding exponential is a bounded function of finitely many delta coordinates. Therefore (RI1)--(RI8) hold again in the infinite augmentation. Alternatively, for each fixed n and finite B, exceptional occupancy is itself local: |C_z|>n can be checked inside the radius-n graph ball.

**Scope of this construction.** The two limiting copies both have the correct original marginal. Their conditional independence given the entire infinite q record is not inferred from finite conditional independence. Thus 2 Pr(w in C_z) in this augmentation is a replica covariance, but is not declared equal to the actual infinite-posterior averaged conditional covariance. The construction suffices for the exact color representation and the field-stability theorem below, which require only one correct marginal.

## 5. Exact local conditional color integration

Augment G by the colors of all components larger than n:

\[
\mathcal R_n=\sigma\bigl(\mathcal G,
                 \{\epsilon_C:|C|>n\}\bigr).
\tag{RI12}
\]

Under this retained record, the original first copy still has independent fair colors on the components of size at most n. Its conditionally centered tau field is

\[
\tau_z-\mathbb E[\tau_z\mid\mathcal R_n]
 =\delta_z^{\le n}:=
   \delta_z\mathbf1_{\{|C_z|\le n\}}.
\tag{RI13}
\]

The formula uses the empty-cluster convention when z is absent from D. For a finitely supported source h the conditional logarithmic source functional is exactly

\[
\boxed{
\mathcal W_n(h)
 =\log\mathbb E\!\left[
       e^{\sum_z h_z\delta_z^{\le n}}\mid\mathcal R_n\right]
 =\sum_{C:|C|\le n}\log\cosh\!\left(\sum_{z\in C}h_z\right).
}
\tag{RI14}
\]

Only finitely many terms are nonzero. Each cluster has graph diameter at most n-1, so every conditional connected source response has this finite range. For original fine-spin sources g, the corresponding cluster source is h_z=(-1)^(z_1)(g_(x_z^-)-g_(x_z^+)); the retained contribution is fixed under R_n.

### Analytic radius and response budget

For a complex source with ||h||_infinity<rho/n, rho<pi/2, every cluster argument stays inside the disk |z|<rho, where the branch of log cosh z vanishing at zero is analytic. Thus the conditional source functional has a volume-independent analytic radius rho/n in the uniform source norm.

Let kappa_r(epsilon) denote the r-th cumulant of one fair plus/minus sign. At zero source,

\[
\partial_{h_{z_1}}\cdots\partial_{h_{z_r}}
       \mathcal W_n(0)
 =\kappa_r(\epsilon)
   \mathbf1\{z_1,\ldots,z_r\hbox{ lie in one cluster }C, |C|\le n\}.
\tag{RI15}
\]

Odd responses vanish. For every r>=2, summing absolute responses over the other labels and averaging gives

\[
\boxed{
\sum_{z_2,\ldots,z_r}
 \mathbb E\left|
 \partial_{h_{z_1}}\cdots\partial_{h_{z_r}}\mathcal W_n(0)
 \right|
 \le\frac{|\kappa_r(\epsilon)|}{8\beta}\,n^{r-2}.
}
\tag{RI16}
\]

Indeed the left side equals |kappa_r| E[|C_(z1)|^(r-1) 1_(|C_(z1)|<=n)] and CP10 or RI11 supplies the first moment. This is a concrete local conditional response budget, with its loss in n displayed.

### Gaussian source control survives geometric deletion

For any collection of components selected measurably from G, deleting all other colors can only decrease the conditional product of coshes for a real source. Therefore

\[
\mathbb E e^{s\sum_z t_z\delta_z^{\le n}}
 \le e^{s^2\|t\|_2^2/(8\beta)},
\qquad
\mathbb E e^{s\sum_z t_z\delta_z^{> n}}
 \le e^{s^2\|t\|_2^2/(8\beta)}.
\tag{RI17}
\]

The selection must be geometry-measurable; a color-dependent selection need not satisfy this statement. These linear fields already vanish under the usual pressure normalization by their Gaussian domination. The arbitrary bounded modification theorem below is stronger because it allows changes with no color cancellation at all.

### A localized coupling with unchanged one-copy marginals

In the exact finite replica law, leave the first copy unchanged and replace the second copy's color -epsilon_C by +epsilon_C on every cluster with |C|>n. Both one-copy conditional marginals given q remain pi^q: each component color is still independent and fair for either single copy. The new pair agrees on large clusters and has disagreement only on components of size at most n. Its copies are generally no longer conditionally independent given q.

The same color operation preserves both original one-copy marginals in the infinite augmentation. The joint coupling changes only on E_n, so its field-level cost is controlled by the next section. This is an exact coupling construction, not a replacement of the original conditional covariance by the truncated kernel.

## 6. Arbitrary bounded exceptional-region modification preserves the field

Work in the infinite augmentation at beta_c. Let sigma-tilde be any random fine-spin field with values in [-1,1] which agrees with the original sigma outside dimers indexed by E_n. Its choices on E_n may depend on the entire augmented configuration. They need not be independent, centered, or compatible with an Ising Gibbs law.

For an arbitrary positive normalizer b_a put

\[
\Phi_{a,b}(f)=b_a\sum_x\sigma_x f(ax),
\qquad
\widetilde\Phi_{a,b}(f)=b_a\sum_x\widetilde\sigma_x f(ax).
\tag{RI18}
\]

Fix s>3 and q_s(f)=sup_x (1+|x|)^s |f(x)|. For 0<a<=1 and 1<=n<=ceil(1/a),

\[
\boxed{
\|\widetilde\Phi_{a,b}(f)-\Phi_{a,b}(f)\|_{L^r}
 \le C_{r,s,\beta_c}\,
       \frac{b_a a^{-3}}{n+1}\,q_s(f),
\quad r\ge1.
}
\tag{RI19}
\]

**Proof.** Partition the coarse lattice into cubes of side R_a=ceil(1/a). On each cube B_k, (RI8) gives || |E_n cap B_k| ||_r<=C_r R_a^3/(n+1), since n<=R_a. The fine physical image of a coarse cube has side lengths bounded above and below by fixed positive constants, including the factor two in the dimer direction. Let w_k be the supremum of |f| over its two fine-spin images. Schwartz decay gives sum_k w_k<=C_s q_s(f), because s>3. The pointwise bound

\[
|\widetilde\Phi_{a,b}(f)-\Phi_{a,b}(f)|
 \le2b_a\sum_{z\in E_n}
       (|f(ax_z^-)|+|f(ax_z^+)|)
\]

and Minkowski's inequality now prove (RI19). Every infinite sum is absolutely convergent, or can first be truncated and then passed by the same bound.

There is also a single random control valid for all tests: use the weight w_s(x)=(1+|x|)^(-s) in the displayed sum. Its L^r norm is bounded by C b_a a^(-3)/(n+1), and multiplication by q_s(f) bounds the error for f. Consequently, when that quantity tends to zero, the error tends to zero in probability uniformly on every bounded subset of Schwartz space. Any already-established S' subsequential limit is preserved. If the original fields have uniform fixed moments, telescoping products and Holder's inequality preserve every mixed Schwartz moment as well.

### Pure-power scale window

For b_a=c a^(3-Delta) with 0<Delta<1, choose

\[
n(a)\asymp a^{-\gamma},\qquad
\Delta<\gamma<1.
\tag{RI20}
\]

Then the field error in every fixed L^r is O(a^(gamma-Delta)), while the physical diameter of every remaining color cluster is at most C a n(a)=O(a^(1-gamma)). The balanced choice gamma=(1+Delta)/2 makes both powers (1-Delta)/2. This applies throughout the original target interval 1/2<Delta<1, without assuming that any such pure-power normalization has a nonzero limit.

### Actual pressure normalization, with no exponent premise

For b_a=P^(-1)(a^3), the actual small-field lower bound P(h)>=A h^(4/3) already adopted and sourced in RS3 implies

\[
b_a\le A^{-3/4}a^{9/4}.
\tag{RI21}
\]

Choose n(a)=floor(a^(-7/8)), with harmless integer adjustments for moderate a. Then

\[
\boxed{
\|\widetilde\Phi_a(f)-\Phi_a(f)\|_{L^r}
 \le C_{r,s,f}a^{1/8},
\qquad
\operatorname{diam}_{\rm physical}(C)\le C a^{1/8}
\quad(|C|\le n(a)).
}
\tag{RI22}
\]

No regular variation or actual critical exponent is used. The pressure-normalized compactness and moment statements already proved in this unit therefore survive every such bounded exceptional-region modification. Zero tangents and multiple tangents remain possible.

## 7. A weaker uniform locality estimate, and the remaining obstruction

In the exact finite tori define

\[
K_L^{\le n}(w-z)=2\Pr(w\in C_z,\ |C_z|\le n),
\qquad
K_L^{>n}=K_L-K_L^{\le n}.
\tag{RI23}
\]

Both kernels are positive definite and entrywise nonnegative, by their independent-color representations. The first has range at most n-1. Using (RI9) and CP10 gives, with B_beta=1/(4 beta),

\[
\|K_L^{>n}\|_{\ell^\infty}
 \le\frac{B_\beta}{n+1},
\qquad
\|K_L^{>n}\|_{\ell^1}\le B_\beta.
\tag{RI24}
\]

Consequently, for every p>1,

\[
\boxed{
\|K_L-K_L^{\le n}\|_{\ell^p}
 \le B_\beta(n+1)^{-(1-1/p)}.
}
\tag{RI25}
\]

This yields a uniform approximation by finite-range kernels in every ell^p norm strictly above one. In particular the Hilbert--Schmidt norm of the covariance error divided by the square root of the volume is O(n^(-1/2)). Equivalently, connectedness plus CP10 gives K_L(r)<=C/(1+|r|), and the bounded ell^1 mass then controls its ell^p spatial tail. These are actual finite-posterior statements, with no independent-site model substituted.

The missing endpoint is exactly

\[
\|K_L^{>n}\|_{\ell^1}
 =2\mathbb E[X_L\mathbf1_{\{X_L>n\}}].
\tag{RI26}
\]

The local density and the ell^p bounds above do not force this quantity to vanish uniformly. Rare large clusters may occupy a vanishing fraction of sites yet carry a finite fraction of the susceptibility. For the infinite augmentation one has analogous replica-color kernels, without identifying them with the infinite full-record posterior.

There is a second explicit limit on the local-color reduction. If

\[
Y_n=\sum_{C:|C|\le n}\epsilon_C a_C,
\quad
V_n=\sum_{C:|C|\le n}a_C^2,
\quad
Q_n=\sum_{C:|C|\le n}a_C^4,
\]

then conditional color moments give the exact annealed fourth cumulant

\[
\boxed{\kappa_4(Y_n)=-2\mathbb E Q_n+3\operatorname{Var}(V_n).}
\tag{RI27}
\]

The first term is the local fair-color cumulant; the second comes from fluctuations of the random conditional covariance. It need not have short range or be small. For a one-site source this becomes theta_n-3 theta_n^2, where theta_n=Pr(z in D, |C_z|<=n)<=1/4, recovering a positive fourth cumulant whenever theta_n>0. Thus finite-range conditional integration and even finite-range annealed two-point covariance do not automatically give a local annealed higher-order action. The retained geometry can correlate separated pairs.

In particular, E W_n(h) and log E exp(W_n(h)) must not be interchanged. The latter contains these geometric cumulants. Controlling the effective law of the retained record, or proving the ell^1 endpoint (RI26), remains additional work.

## 8. Inputs and payoff

The finite input is the exact law CP2--CP9 and its Gaussian estimate CP17, together with CP10. All new estimates are proved above. The infinite augmentation uses critical uniqueness solely to identify its one-copy Ising marginal, as already used in CF13--CF16. The pressure application uses only the classical magnetic lower bound recorded with its primary source in [pressure-record-selection.md](pressure-record-selection.md), Section 1.

The constructive payoff is an explicit auxiliary representation with finite local color fibers after retaining sparse exceptional colors, an all-moment error bound for arbitrary exceptional-region modifications of the original field, and a quantitative locality statement in every ell^p norm above one. The representation retains an extensive random geometric/background record. It is not a controlled iterated block-spin density, a proof of CP14, a nondegeneracy argument, or a solution of the original conformal-limit problem.

No independent audit, simulation, formal verification or claim of literature novelty is made.
