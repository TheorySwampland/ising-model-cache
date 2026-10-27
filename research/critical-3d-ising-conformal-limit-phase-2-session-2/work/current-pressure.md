# Marginal current intersections, magnetic amplitude, and the pure-power range

Date: 2026-10-27 (America/Los_Angeles). Exploration continuation from main `5e7de51cf399f88fe37e7fe1cbe8df2a60bc04ef`. The full unit `ENTRY.md` and repository `AGENTS.md` were read. This note gives a written research derivation, with its published inputs identified below; it is not an independent review, formal verification, or claim of literature novelty. The complete conformal-limit problem remains open.

## 1. Result and mechanism

For the prescribed critical nearest-neighbor Ising free state on Z^3, let G(x)=mu(sigma_0 sigma_x) and let P(h) be its dimensionless magnetic pressure increment. The conclusion derived here is

\[
\boxed{\limsup_{h\downarrow0}\frac{P(h)}{h^{4/3}}=+\infty.}
\tag{CP1}
\]

Equivalently, no finite A and positive h_0 can satisfy P(h)<=A h^(4/3) throughout (0,h_0). This is an unbounded-amplitude statement. It does not assert a limit of the ratio, a strictly different power, or existence of a critical exponent.

There is also a direct necessary restriction for the exact goal, with no pressure-power assumption. If its fixed pure-power fields converge on the full mesh with the required finite moments and a non-Gaussian limit, then

\[
\boxed{\frac12<\Delta_\sigma<\frac34.}
\tag{CP36}
\]

For Delta_sigma>3/4 the previously established substantial correlation scales force a divergent second moment along a mesh sequence. At Delta_sigma=3/4, a bounded second moment for one positive bump already implies (CP2); the current argument then forces every positive compact marginal, and consequently the whole limit, to be Gaussian. Section 10 supplies these estimates and the passage from positive marginals to the whole field. This necessary range does not negate the original existential proposition.

The proof is by contradiction. The putative upper pressure bound, the already derived arbitrary-source comparison, and the Duminil-Copin--Panis lower correlation estimate give

\[
c(1+|x|)^{-3/2}\le G(x)\le C(1+|x|)^{-3/2}.
\tag{CP2}
\]

This is BL3--BL4 of [boundary-load.md](boundary-load.md). Under (CP2), a dimension-three version of the intersection argument below makes the fourth cumulant of every compactly smeared field normalized by R^(-9/4) tend to zero. The same putative pressure bound, together with the variance lower bound in BL19, gives a uniformly strictly negative fourth cumulant by LY4 of [pressure-scaling.md](pressure-scaling.md). These two conclusions are incompatible.

The new external input that permits the dimension-three argument is the qualitative multi-current mixing theorem of Panis. The annuli may be arbitrarily far apart; a quantitative mixing rate is unnecessary. We do not infer a current intersection estimate from bubble divergence alone, and do not apply a long-range Ising theorem to the nearest-neighbor graph.

## 2. Published inputs and exact graph scope

Throughout the proof below beta=beta_c, distance is the maximum norm, and B_r is the corresponding lattice box. A current with source set {x,y} has law P^{xy}; if x=y the source set is empty. A list of superscripts denotes independent currents, in the listed order. Infinite-volume laws are the free limits of finite-volume current laws.

The following are the precise imported inputs.

1. **Actual nearest-neighbor mixing in d>=3.** Panis, [arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2), Theorem 2.5, equation (2.8): given s, n, and epsilon>0, some N>=n makes

   \[
   |\mathbb P^{x_1y_1,\ldots,x_ty_t,\varnothing,\ldots,\varnothing}(E\cap F)
   -\mathbb P(E)\mathbb P(F)|\le\varepsilon
   \tag{CP3}
   \]

   uniformly for 1<=t<=s, x_i in B_n, y_i outside B_N, E measurable on edges with both endpoints in B_n, and F measurable on edges with both endpoints outside B_N. The theorem includes beta_c and proves the dimension-three case in Section 5. We use s=4, t=2 only. Its uniformity in the remote endpoints is essential.

2. **Current identities on the actual graph.** Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), equations (3.11)--(3.14), Corollary A.2, and Proposition A.3. All equation and lemma numbers in this note refer specifically to arXiv version 4; earlier author PDFs have different numbering. These switching and partial-monotonicity statements apply on finite ferromagnetic graphs and then to the critical free limits; they are not restricted to dimension four. The formulas actually used appear below. The backbone chain rule and its depleted-current estimate are the graph statements used in the proof of their Lemma 4.4, equations (4.21)--(4.22). We supply the dimension-three geometry and estimates instead of importing that lemma's dimension-four conclusion.

3. **Annular counting.** Lemma 4.2 of the same paper: for any sequence ell_(k+1)>=2 ell_k, if every u in a nonempty finite set X sees X in at least m of the annuli u+Ann(ell_k,ell_(k+1)), then |X|>=2^(m/5). This is a deterministic metric statement, with no dimension-four hypothesis.

4. **Previously paid pressure bridge.** Theorem 1.3/(1.13) of Duminil-Copin--Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), together with MMS, gives BL5--BL6. The derivations in boundary-load, source-growth, and pressure-scaling give (CP2), uniform source bounds, and the positive variance used in Section 8. These earlier notes are read-only inputs here.

The marginal theorem for an explicit long-range interaction in Panis, arXiv:2309.05797v2, is not an input. Nor is the dimension-four conclusion of Aizenman--Duminil-Copin Theorem 1.3. The transfer needed here is proved in Sections 3--7.

## 3. A uniform local annulus event under (CP2)

We first work conditionally on (CP2), independently of the pressure hypothesis that will later supply it. Constants in Sections 3--7 can depend on its two comparison constants. Put

\[
D_1=\operatorname{supp}(\mathbf n_1+\mathbf n_3),\qquad
D_2=\operatorname{supp}(\mathbf n_2+\mathbf n_4),
\]

under P^{0x,0z,empty,empty}. Each D_i has a source at 0 and its other source outside the annulus of interest. Let C_i(v) denote its full-graph cluster of v.

For a large integer r choose, with integer ceilings,

\[
n=r^3,\quad m=n^3,\quad M=m^2,\quad N=M^3,
\quad R=R(r)=N^3.
\tag{CP4}
\]

Thus R is comparable to r^162. Let I(r,R) be the following event: in the induced annulus Ann(r,R)=B_R\setminus B_(r-1), each D_i has exactly one cluster joining the inner and outer boundaries, and these two crossing clusters intersect. This event depends only on the four currents on edges with both endpoints in that annulus.

We prove that some r_* and c_*>0 satisfy

\[
\boxed{\mathbb P^{0x,0z,\varnothing,\varnothing}
   (I(r,R(r)))\ge c_*}
\tag{CP5}
\]

for every r>=r_* and every x,z outside B_(2R(r)). All constants are uniform in these endpoints.

### 3.1 Intersections in the middle annulus

The one- and two-marked-point current identities from Proposition A.3 are

\[
\mathbb P^{0x,\varnothing}(v\leftrightarrow0)
 =\frac{G(v)G(x-v)}{G(x)},
\tag{CP6}
\]

and

\[
\mathbb P^{0x,\varnothing}(v,w\leftrightarrow0)
\le\frac{G(v)G(w-v)G(x-w)+G(w)G(v-w)G(x-v)}{G(x)}.
\tag{CP7}
\]

Because |x|>2R and |v|,|w|<=M<=R, (CP2) bounds each ratio G(x-v)/G(x) above and below by positive constants. The same holds with z replacing x. Define

\[
Z=|C_1(0)\cap C_2(0)\cap\operatorname{Ann}(m,M)|.
\]

Independence of the two doubled currents and (CP6) imply

\[
\mathbb EZ\ge c\sum_{v\in\operatorname{Ann}(m,M)}G(v)^2
\ge c\log(M/m).
\tag{CP8}
\]

The power 3/2 in dimension three is used here: a shell contains order k^2 sites and G^2 has order k^(-3). From (CP7),

\[
\begin{aligned}
\mathbb EZ^2
&\le C\sum_{v,w\in\operatorname{Ann}(m,M)}
  G(v-w)^2\bigl(G(v)^2+G(w)^2\bigr)\\
&\le C\left(\sum_{v\in\operatorname{Ann}(m,M)}G(v)^2\right)
       \left(\sum_{u\in B_{2M}}G(u)^2\right)\\
&\le C\log(M/m)\log(2+M).
\end{aligned}
\tag{CP9}
\]

Since M is comparable to m^2, Cauchy--Schwarz gives P(Z>0)>=p_*>0 uniformly in r,x,z.

### 3.2 Making that intersection annulus measurable

For one pair, write D=supp(n+n') under P^{0x,empty} and choose the oriented current backbone Gamma from 0 to x. The graph-level backbone estimates used here are:

\[
\mathbb P(\Gamma\text{ visits }v\text{ and then }w)
\le \frac{G(v)G(w-v)G(x-w)}{G(x)},
\tag{CP10}
\]

and, for any two finite vertex sets A,B,

\[
\mathbb P(A\leftrightarrow B\text{ in }D\setminus\Gamma)
\le\sum_{v\in A,w\in B}G(v-w)^2.
\tag{CP11}
\]

In (CP11) vertices of Gamma are removed. Conditional on the backbone the remaining first current is sourceless with depleted couplings. Switching against the independent sourceless current and then Griffiths' inequality gives the displayed square bound. These are the finite-graph statements identified in item 2 above, followed by their critical free limits.

Consider four failure events for this pair:

* F_1: after first reaching the boundary of B_n, Gamma returns to B_r;
* F_2: D\setminus Gamma crosses Ann(n,m);
* F_3: D\setminus Gamma crosses Ann(M,N);
* F_4: after first reaching the boundary of B_R, Gamma returns to B_N.

Nearest-neighbor paths hit every intervening boundary. Equations (CP10)--(CP11), the boundary count |partial B_s|<=Cs^2, and (CP2) give

\[
\begin{array}{ll}
\mathbb P(F_1)\le C n^2r^2 n^{-3}=Cr^2/n,
&\mathbb P(F_2)\le C n^2m^2m^{-3}=Cn^2/m,\\[2mm]
\mathbb P(F_3)\le C M^2N^2N^{-3}=CM^2/N,
&\mathbb P(F_4)\le C R^2N^2R^{-3}=CN^2/R.
\end{array}
\tag{CP12}
\]

For the two backbone estimates the remaining far-source ratio is bounded uniformly, as before. These inequalities apply to both doubled currents. By (CP4), the total failure probability is at most C/r.

For completeness, the relevant deterministic geometry is as follows. When F_1 and F_4 fail, the backbone portion from its last visit to the inner boundary before reaching n to its first visit to the outer boundary is a crossing within Ann(r,R). Other backbone pieces in the annulus lie either inside B_n or outside B_N. A second crossing component that avoids this main piece would have to travel from the inner region past m, or from the outer region inside M, through a component avoiding the backbone. That would force F_2 or F_3. Thus the local crossing cluster is unique.

Moreover, any vertex v in the full source cluster with m<=|v|<=M belongs to that local crossing cluster. To see this, follow a path from v to its first backbone vertex. If it exits Ann(r,R), or first hits an inner or outer backbone piece, its portion avoiding the backbone crosses Ann(n,m) or Ann(M,N). On the complement of F_2 and F_3 it therefore stays in the annulus and hits the main piece. This also shows that an intersection counted by Z belongs to both local crossing clusters when all eight failure events are absent.

Consequently

\[
\mathbb P(I(r,R))\ge\mathbb P(Z>0)-C/r.
\]

Choose r_* so that C/r_*<=p_*/2 and set c_*=p_*/2. This proves (CP5), including its uniform constants and annular measurability.

## 4. Separated annuli with exponentially small avoidance probability

Set c_0=c_*/2 and q=1-c_0. We construct deterministic radii

\[
r_1<R_1<r_2<R_2<\cdots,
\qquad R_j=R(r_j),\qquad r_{j+1}-1\ge2R_j,
\tag{CP13}
\]

with r_1>=max(r_*,2). Given R_(j-1), apply (CP3) with n=R_(j-1)+1, four currents, and epsilon_j=c_0 q^(j-1). Choose r_j larger than the supplied N+1 and at least 2R_(j-1)+1. Then put R_j=R(r_j). Every radius is finite. No bound on its growth is claimed.

Fix K, and x,z outside B_(2R_K). Let I_j=I(r_j,R_j). For any S subset of {1,...,K}, set A_S=intersection_(j in S) I_j^c. If j=max S and |S|=k, the earlier events are measurable inside B_(R_(j-1)+1), while I_j is measurable outside the mixing box. The sources meet the exact hypotheses of (CP3). Hence

\[
\mathbb P(A_S)
\le(1-c_*)\mathbb P(A_{S\setminus\{j\}})
   +c_0q^{j-1}.
\tag{CP14}
\]

Induction yields

\[
\boxed{\mathbb P^{0x,0z,\varnothing,\varnothing}(A_S)
\le q^{|S|}.}
\tag{CP15}
\]

Indeed j>=k makes the error at most c_0 q^(k-1), and 1-c_*+c_0=q. For a singleton, (CP5) already gives the bound. This also proves uniformity in the final sources and K; the radii were selected independently of them.

Now consider four sourced currents with law P^{0x,0z,0y,0t}, where x,z are outside B_(2R_K), while y,t can be anywhere. Let

\[
T_0=C_{\mathbf n_1+\mathbf n_3}(0)
     \cap C_{\mathbf n_2+\mathbf n_4}(0),\qquad
N_0(T_0,K)=\sum_{j=1}^K
  \mathbf1\{T_0\cap\operatorname{Ann}(r_j,R_j)\ne\varnothing\}.
\tag{CP16}
\]

For S subset of {1,...,K}, let B_S mean that T_0 misses the union of those annuli. The source-removal inequality in Corollary A.2 gives

\[
\mathbb P^{0x,0z,0y,0t}(B_S)
\le\mathbb P^{0x,0z,\varnothing,\varnothing}(B_S)
\le\mathbb P^{0x,0z,\varnothing,\varnothing}(A_S)
\le q^{|S|}.
\tag{CP17}
\]

The middle inclusion uses uniqueness in I_j: the source paths force an annulus crossing, so its unique crossing cluster belongs to the full source cluster. Corollary A.2 applies to the deterministic union of annuli; we are not assuming general stochastic monotonicity of current events.

Choose a sufficiently small fixed delta>0. If N_0<=floor(delta K), some set of K-floor(delta K) annuli is missed. Thus

\[
\mathbb P^{0x,0z,0y,0t}\{N_0\le\lfloor\delta K\rfloor\}
\le {K\choose\lfloor\delta K\rfloor}
     q^{K-\lfloor\delta K\rfloor}
\le C e^{-cK}.
\tag{CP18}
\]

The last step follows by choosing delta with H(delta)+(1-delta)log q<0, where H is binary entropy. Constants absorb finitely many small K. This is the required many-annulus estimate with an unspecified spatial rate.

## 5. Returning to the original two-current four-point function

Let the four external sites x,y,z,t have pairwise distances greater than 4R_K. Under P^{xy,zt,empty,empty}, put

\[
T=C_{\mathbf n_1+\mathbf n_3}(x)
       \cap C_{\mathbf n_2+\mathbf n_4}(z),\qquad
Q(u)=\frac{G(u-x)G(u-y)G(u-z)G(u-t)}{G(x-y)G(z-t)}.
\tag{CP19}
\]

For the truncated four-spin function U_4, the original two-current identity and its source-cluster comparison are

\[
\begin{aligned}
|U_4(x,y,z,t)|
&=2G(x-y)G(z-t)\,
\mathbb P^{xy,zt}\{x\leftrightarrow z
                  \text{ in }\mathbf n_1+\mathbf n_2\}\\
&\le2G(x-y)G(z-t)\,
\mathbb P^{xy,zt,\varnothing,\varnothing}(T\ne\varnothing).
\end{aligned}
\tag{CP20}
\]

This is the exact place where the original two-current quantity is replaced by independent doubled clusters; an equality for that replacement is not assumed.

Switching separately within pairs (1,3) and (2,4) gives, for an event F depending only on their two summed currents,

\[
\mathbb P^{xy,zt,\varnothing,\varnothing}(u\in T,F)
=Q(u)\mathbb P^{ux,uz,uy,ut}(F).
\tag{CP21}
\]

On the right, each pair connects its external sources through u, so T is equally the intersection of the two clusters of u. This identity applies to the annular occupation event centered at u.

For every u, at least one of x,y and at least one of z,t lies outside u+B_(2R_K). Relabel within each pair if necessary. Translation of (CP18) then gives

\[
\mathbb P^{ux,uz,uy,ut}
   \{N_u(T,K)\le\lfloor\delta K\rfloor\}\le Ce^{-cK}.
\tag{CP22}
\]

To use the deterministic counting lemma, interlace the radii into the sequence

\[
\ell_1=r_1-1,\ \ell_2=R_1,\ \ell_3=r_2-1,\ \ell_4=R_2,\ldots.
\]

Adjacent lengths increase by at least a factor two. With half-open consecutive annuli B_(ell_(k+1))\setminus B_(ell_k), each selected annulus is exactly B_(R_j)\setminus B_(r_j-1). If the closed-inner-boundary convention Ann(ell_k,ell_(k+1)) is used for the cited lemma, its consecutive-annulus counts can only be larger, so the same implication applies. Thus the integer endpoint convention is consistent: if a nonempty finite set X has |X|<2^(delta K/5), some u in X has N_u(X,K)<delta K. Combining this implication, (CP21), and (CP22) bounds the probability of a nonempty intersection smaller than 2^(delta K/5) by

\[
Ce^{-cK}\sum_u Q(u).
\tag{CP23}
\]

For larger intersections, Markov's inequality and (CP6) give

\[
\mathbb P\{|T|\ge2^{\delta K/5}\}
\le2^{-\delta K/5}\mathbb E|T|
=2^{-\delta K/5}\sum_uQ(u).
\tag{CP24}
\]

The sum is finite under (CP2): its distant summands have order |u|^(-6) in three dimensions. In particular T is almost surely finite, so the counting lemma's finiteness requirement is met.

Consequently a deterministic epsilon(L) decreasing to zero satisfies

\[
\boxed{
|U_4(x,y,z,t)|\le\varepsilon(L)
\sum_{u\in\mathbb Z^3}
 G(u-x)G(u-y)G(u-z)G(u-t)
}
\tag{CP25}
\]

whenever all pairwise external distances exceed L. For example, take K(L)=max{K:4R_K<L}; (CP20), (CP23), and (CP24) supply epsilon(L)<=C(e^(-cK(L))+2^(-delta K(L)/5)), after enlarging it at small L. Since every R_K is finite and R_K tends to infinity, K(L) tends to infinity. This pays the full transfer of the improved tree estimate under (CP2), without an assumed mixing rate or an assumed converse bubble criterion.

## 6. Smearing the improved tree estimate

Let f be a fixed real smooth function supported in B_A, and for integers R>=1 set

\[
Y_R(f)=R^{-9/4}\sum_x f(x/R)\sigma_x.
\tag{CP26}
\]

We show, under (CP2), that

\[
\boxed{\kappa_4(Y_R(f))\longrightarrow0.}
\tag{CP27}
\]

Only a fourth-cumulant statement is needed; we do not need to import a theorem identifying all limits as Gaussian.

First, the total tree diagram for four labels in B_(AR) obeys

\[
\sum_{x_1,\ldots,x_4\in B_{AR}}\sum_u\prod_{i=1}^4G(u-x_i)
=\sum_u\left(\sum_{x\in B_{AR}}G(u-x)\right)^4
\le C_A R^9.
\tag{CP28}
\]

For |u|<=2AR the inner sum is at most CR^(3/2), with O(R^3) such u. Outside that box it is at most CR^3|u|^(-3/2), whose fourth power sums to at most CR^12 R^(-3). This proves (CP28).

Fix an integer L. The contribution to the normalized fourth cumulant from configurations with every pairwise distance greater than L is, by (CP25)--(CP28), at most C_f epsilon(L) in absolute value.

For the remaining configurations, use positivity of the four-spin correlation and the Lebowitz sign to obtain

\[
0\le-U_4(x_1,x_2,x_3,x_4)
\le\sum_{\text{three pairings}}
  G(x_i-x_j)G(x_k-x_l).
\tag{CP29}
\]

Consider one close pair, |x_1-x_2|<=L. Its contribution from the matching (12)(34), before normalization, is at most

\[
C R^3\chi_L\,R^{9/2}=C\chi_L R^{15/2},
\qquad \chi_L=\sum_{x\in B_L}G(x).
\]

For each crossed matching, there are at most CR^3(L+1)^3 choices of x_1,x_2, and each of the remaining two correlation sums is at most CR^(3/2). Its contribution is at most C(L+1)^3R^6. After multiplying by R^(-9), summing over the six possible close pairs, and bounding the fixed f weights, the entire collision contribution is bounded by

\[
C_f\bigl(\chi_L R^{-3/2}+(L+1)^3R^{-3}\bigr).
\tag{CP30}
\]

For fixed L this tends to zero, including repeated spin labels. Hence limsup_R |kappa_4(Y_R(f))|<=C_f epsilon(L). Sending L to infinity proves (CP27). No continuum contact term or exchange of two uncontrolled limits is used.

## 7. Conditional current conclusion and its precise strength

Sections 3--6 prove the following implication for the actual critical nearest-neighbor model:

> If its critical two-point function is uniformly comparable to (1+|x|)^(-3/2), then every compactly smeared R^(-9/4) field has fourth cumulant tending to zero.

Both sides concern the original free state. The proof uses source-conditioned current laws only inside exact identities for that state. Its new quantitative local estimate is (CP12); its long-distance conclusion is qualitative because Panis' dimension-three mixing theorem is qualitative. There is no rate for epsilon(L).

The unconditional bubble lower bound from correlation-scale is weaker than the two-sided hypothesis (CP2). In particular, an estimate sum_(B_R)G^2>=c log R does not provide the uniform far-source ratios or the second-moment-to-first-moment comparison in (CP8)--(CP9). No conclusion in this note treats those missing bounds as automatic.

## 8. Contradiction with a bounded pressure amplitude

Suppose that P(h)<=A h^(4/3) for every 0<h<=h_0. The pressure/source estimate and Duminil-Copin--Panis implication BL3--BL4 then give (CP2), so (CP27) applies.

Choose f>=0 smooth and compactly supported, with f>=1 on B_1. BL19 gives

\[
v_R=\mathbb EY_R(f)^2\ge v_0>0
\tag{CP31}
\]

for all large R. PS5, with the elementary extension of the small-h pressure bound to all h>=0, gives a finite K independent of R such that

\[
\log\mathbb E e^{tY_R(f)}\le K|t|^{4/3}
\qquad(t\in\mathbb R).
\tag{CP32}
\]

Each fixed-R variable is a bounded nonnegative weighted Ising sum and has the Lee--Yang property. Substituting p=4/3 into the already derived inequality LY4 gives

\[
\boxed{
-\kappa_4(Y_R(f))\ge\frac{81}{512}\frac{v_R^4}{K^3}
\ge\frac{81}{512}\frac{v_0^4}{K^3}>0.
}
\tag{CP33}
\]

This contradicts (CP27). Thus the assumed uniform upper pressure amplitude is impossible, proving (CP1). In quantifier form: for every A<infinity and every h_0>0, there is h in (0,h_0) with P(h)>A h^(4/3).

Two further actual-model consequences are immediate. Since P(h)<=h M(h), where M=P' at positive h,

\[
\limsup_{h\downarrow0}\frac{M(h)}{h^{1/3}}=+\infty.
\tag{CP34}
\]

For the prescribed pressure normalization b_a=P^(-1)(a^3), choose h_j decreasing to zero with P(h_j)/h_j^(4/3) tending to infinity, and set a_j=P(h_j)^(1/3). Then

\[
\boxed{\liminf_{a\downarrow0}\frac{b_a}{a^{9/4}}=0,}
\qquad
\frac{b_{a_j}}{a_j^{9/4}}
=\left(\frac{P(h_j)}{h_j^{4/3}}\right)^{-3/4}\longrightarrow0.
\tag{CP35}
\]

This normalization statement does not show collapse of pressure-normalized fields: their covariance may grow faster than the comparison scale. No bounded standardized boundary mean or wired-load quantile is proved.

## 9. Consequences for the research route

The endpoint premise BL3 remains a valid mathematical premise for the earlier implications, but the argument above excludes it for the target model. Accordingly its noncollapse package cannot be used as an attainable endpoint hypothesis for that model. A pressure upper bound with p<4/3 is not excluded by this argument; the unresolved gap between its upper and lower spatial exponents remains.

The gain is an actual-model exclusion: the classical h^(4/3) lower pressure scale must have an unbounded amplitude along some sequence. The proof does not establish a divergent limit, a power improvement, pressure-scale noncollapse, the existence of a fixed pure-power field normalization, uniqueness of tangents, or special conformal covariance. Section 10 restricts the possible exponent if the target pure-power limit exists.

The direction suggested by this calculation is to retain the distinction between geometric marginality and magnetic marginality. Uniform G~r^(-3/2) supplies marginal current intersections and a vanishing fourth cumulant; a bounded magnetic h^(4/3) amplitude would simultaneously impose a nonvanishing fourth cumulant at the matching scale. Resolving more general pressure exponents requires additional information linking the nonuniform spatial scales to the magnetic scale, rather than only the unconditional divergence of the bubble.

## 10. A direct necessary exponent range for the original goal

This section uses no magnetic pressure upper bound. Consider exactly the fields in [the unit problem](../input/problem.md), with fixed c_Phi>0 and fixed Delta in (1/2,1):

\[
\Phi_a(f)=c_\Phi a^{3-\Delta}\sum_x f(ax)\sigma_x.
\tag{CP37}
\]

Suppose they have the original full-mesh distributional and finite-moment convergence to a random tempered distribution Phi. The following two cases exhaust Delta>=3/4.

### 10.1 Exponents above 3/4 violate the required second moments

CS26--CS28 of [correlation-scale.md](correlation-scale.md) give an unbounded sequence of integers n_j and a constant c_1>0 such that

\[
\operatorname{Var}(S_{B_{2n_j}})\ge c_1 n_j^{9/2}.
\tag{CP38}
\]

That note proves a stronger positive logarithmic density statement; only the unbounded sequence is needed here. Fix a nonnegative compact smooth psi with psi>=1 on B_2. At a_j=1/n_j, nonnegative two-point correlations imply

\[
\begin{aligned}
\operatorname{Var}\Phi_{a_j}(\psi)
&\ge c_\Phi^2 n_j^{-2(3-\Delta)}
          \operatorname{Var}(S_{B_{2n_j}})\\
&\ge c_2 n_j^{\,2\Delta-3/2}.
\end{aligned}
\tag{CP39}
\]

If Delta>3/4 this diverges. It contradicts the target's convergence of the second moment of the single fixed Schwartz test psi to a finite number. Thus every Delta>3/4 is excluded even without using non-Gaussianity, pointwise Schwinger functions, or conformal covariance.

### 10.2 At 3/4, a bounded bump variance supplies (CP2)

Now set Delta=3/4. The assumed second-moment convergence gives

\[
\sup_{R\ge R_0}
\operatorname{Var}\Phi_{1/R}(\psi)<\infty
\tag{CP40}
\]

for the same positive bump and integer R. Since psi>=1 on B_2, positivity gives V_(2R):=Var(S_(B_(2R)))<=C R^(9/2). On the other hand, restricting the first spin label to B_R and its displacement to B_R gives

\[
V_{2R}\ge |B_R|\chi_R.
\]

Therefore

\[
\boxed{\chi_R\le C R^{3/2}\qquad(R\ge1).}
\tag{CP41}
\]

Constants absorb the finitely many small radii and the fixed c_Phi. This is an all-radius estimate, obtained from the required full-mesh moment bound; it is not inferred from a favorable subsequence.

For g(n)=G(ne_1), MMS on the l1 ball of radius n yields chi_n>=c n^3 g(n), hence g(n)<=C(1+n)^(-3/2). It follows that

\[
H_{4n}=\sum_{k=0}^{4n}(k+2)g(k)\le C n^{1/2}.
\]

The published Duminil-Copin--Panis inequality BL5 now gives

\[
g(n)\ge\frac{c}{\chi_{4n}+nH_{4n}}
\ge c' n^{-3/2}.
\tag{CP42}
\]

Applying both MMS comparisons transfers these matching axis bounds to every lattice direction, proving (CP2) without a pressure premise. Thus Sections 3--6 apply to the endpoint fields.

### 10.3 The endpoint limit is a Gaussian random distribution

For every nonnegative compact smooth f, put X_R=Phi_(1/R)(f)=c_Phi Y_R(f). Equation (CP27) gives kappa_4(X_R)->0. The required second moments give v_R=E X_R^2->v_f<infinity.

The fixed-mesh Lee--Yang product, as recorded in LY1--LY3 of pressure-scaling and CN17 of [conditional-nonlinearity.md](conditional-nonlinearity.md), gives

\[
\frac{v_Rt^2}{2}+\frac{\kappa_4(X_R)t^4}{24}
\le\log\mathbb E e^{tX_R}
\le\frac{v_Rt^2}{2}
\qquad(t\in\mathbb R).
\tag{CP43}
\]

The upper inequality also bounds E exp(2tX_R) uniformly for fixed t. Hence exp(tX_R) is uniformly integrable. Distributional convergence of X_R to Phi(f) and that uniform integrability pass its expectation to the limit. Letting R tend to infinity in (CP43) gives

\[
\mathbb E e^{t\Phi(f)}=e^{v_f t^2/2}.
\tag{CP44}
\]

Every such positive compact marginal is therefore centered Gaussian, allowing zero variance.

This implies Gaussianity of the whole field, rather than just of selected marginals. For any nonnegative compact f_1,...,f_k, every positive linear combination is another admissible nonnegative test. The joint moment-generating function of (Phi(f_i)) is finite everywhere by Holder and the Gaussian one-dimensional marginals. It is analytic near the origin. Its cumulant polynomials of order greater than two vanish on the positive coefficient orthant, because those combinations are Gaussian, and therefore vanish identically. The vector is jointly Gaussian.

Every real compact smooth f is a difference of two nonnegative compact smooth functions: choose a nonnegative compact eta equal to one on supp(f) and A>=||f||_infinity, and write f=(f+A eta)-A eta. Applying the joint statement to all such summands proves Gaussianity of arbitrary finite vectors of compact test evaluations. Finally, compact smooth functions are dense in Schwartz space; continuity of each tempered distribution makes their evaluations converge almost surely under deterministic Schwartz approximations. Gaussian finite-dimensional laws are closed under these weak limits. Thus Phi is a Gaussian random tempered distribution.

That conclusion contradicts precisely the non-Gaussian requirement in the original problem. No pressure upper estimate, noncollapse assumption, or exact continuum scale/conformal identity was used in this endpoint argument.

### 10.4 Quantifier boundary

Combining (CP39) and (CP44) proves (CP36): if the original non-Gaussian full-mesh, all-moment pure-power limit exists, its exponent must lie strictly between 1/2 and 3/4. This excludes the specified candidate exponents Delta>=3/4. It does not negate the existential original proposition, which permits exponents below 3/4, and it does not construct or identify an exponent in the remaining interval.

Only this new note was written by this continuation. Earlier unit notes, other units, and frozen sources were read only.
