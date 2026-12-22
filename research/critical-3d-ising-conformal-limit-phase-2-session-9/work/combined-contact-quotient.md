# A combined contact quotient and a paid boundary predictor for scalar response

Date: 2026-10-28 (America/Los_Angeles). Session 9, fourth exploratory batch. Baseline: `main@64f94979ed2fff7b8623f0e20c02447b33f4c6db`.

**Status.** The overlap reduction, finite quotient bounds, finite-family obstructions, and weak boundary-projection estimates below are proved. The finite counts are deterministic integer enumerations, independent of the coupling. No floating-point rank is used in a proof, and no numerical value is substituted for the exact critical coupling. The particular radius-two record $U$ is not proved to have a nonzero residual in the combined quotient. These are author-level exploratory derivations. The full local `ENTRY.md` was read before this continuation; other units remained read-only.

**Fifth-batch continuation.** The [specific-record obstruction](specific-contact-obstruction.md)
now separates $U$ from the spin in this combined dictionary over
$\mathbb Q(e^{-4\beta})$, using exact stabilized formal functionals on
$\mathbb Z^3$ and a period-five cylinder. A finite polynomial-matrix
argument excludes matching at every finite coupling outside an explicitly
defined exceptional set of at most $2442$ algebraic parameter values.
The exact critical parameter has not been excluded from that set; the
critical $U$ question and larger-block dictionaries remain open.

**Sixth-batch extension.** The [all-finite contact obstruction](all-finite-contact-obstruction.md)
now treats every finite block at generic coupling, using an arbitrarily
long periodic cylinder as a dual test of any proposed finite identity.
Its countable algebraic exceptional set still may contain the exact
critical parameter. The growing-block approximation rates below remain
distinct from that exact-identity obstruction.

The two increments are separate but useful together:

1. An exact reduction really handles **both** nonlinear heat-bath contacts and translation differences. For the seven-site star, its odd cubic quotient has dimension at least $3087$. Explicit finite families contain records that cannot be made into a spin multiple through that entire dictionary.
2. The actual scalar response can use a growing boundary predictor for its retained odd record, with error controlled by

   \[
   b_R^2R^3\chi(Cr),
   \]

   rather than a Poisson coefficient norm or the number of sites in the block. At variance normalization this is at most $C\chi(Cr)/\chi(R)\le Cr^2/R$.

**Seventh-batch continuation.** [Growing contact replacement](growing-contact-replacement.md)
upgrades the static predictor comparison to a strong second-moment bound
$C b_R^2R^3\chi(Cr)$. It pays $r=o(R^{2/3})$ for distribution-valued
replacement and one entire-source insertion, with a distinct full nonlinear
window $r\le C\chi(R)^{1/3}$. It also gives uniform finite-contact closure
at the actual critical coupling and a quantitative coefficient-cost barrier
for nonzero magnetic amplitude. The historical finite quotient and its
scope below are retained.

## 1. Inherited tools and the fixed dictionary

Write

\[
m_x=\tanh\left(\beta\sum_{y\sim x}\sigma_y\right),\qquad
q_x=1-m_x^2,\qquad G_x=\sigma_x-m_x.
\tag{CQ1}
\]

The preceding [contact-representatives note](https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/contact-representatives.md) proves the following finite conditional statement. If $S\subset\mathbb Z^3$ is finite, $K=S^+=S\cup\partial S$, and

\[
\Pi_SF=E[F\mid\sigma_{S^c}],\qquad
\mathcal N_S=\operatorname{span}\{G_xg:x\in S,
\ g\text{ a function on }K\text{ independent of }\sigma_x\},
\]

then

\[
\ker\Pi_S=\mathcal N_S.
\tag{CQ2}
\]

Here and below the coupling is any fixed finite $\beta>0$. The conditional map is the actual nearest-neighbor Ising specification. Its range on functions on $K$ is the complete function space on the boundary. The finite heat-bath Poisson argument proving (CQ2) is inherited; it is not a new mixing or spectral-gap estimate. The contact space is a vector space, not an ideal under multiplication by arbitrary observables.

Let $\mathcal D_K^{\rm odd}$ be the span of all odd Walsh monomial translation differences whose two monomials have support in $K$. It includes every difference of odd functions with both translates supported in $K$. By the inherited translation-orbit characterization of finite Walsh divergences, it also equals the intersection with the algebra on $K$ of the global space of finite translation differences. The contact multipliers here are still restricted to functions on $K$; no assertion is made about the union of all growing contact dictionaries.

The general conditional-observable and FKG tools used later are inherited methods, already used in the [retained scalar response](https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/retained-scalar-response.md) and its cited original metric-response notes. The new use below is a susceptibility budget for this unit's radius-two representative inside its actual scalar-response pairing.

## 2. Exact removal of common interiors from difference generators

Use the translation convention under which $\tau_vF$ has support $\operatorname{supp}F+v$. For each nonzero shift that can occur inside $K$, set

\[
I_v=K\cap(K-v),\qquad C_v=S\cap(S-v).
\tag{CQ3}
\]

Thus $I_v$ is the allowed support of the untranslated source, and $C_v$ consists of sites that are contact centers before and after translation. Every nearest neighbor of a site in $C_v$ belongs to $I_v$: if $x,x+v\in S$, both $y\sim x$ and $y+v\sim x+v$ belong to $K$.

Let $\Pi_{C_v}^{I_v}$ mean conditional averaging over $C_v$, keeping all spins in $I_v\setminus C_v$ fixed. All interactions incident to $C_v$ are present inside $I_v$, so this is an unambiguous finite Ising conditional expectation. Spins in $I_v\setminus C_v$ that do not interact with $C_v$ are simply retained arguments.

### Proposition CQ1: common-interior reduction

For every function $F$ on $I_v$,

\[
(I-\tau_v)F
\equiv (I-\tau_v)\Pi_{C_v}^{I_v}F
\pmod{\mathcal N_S}.
\tag{CQ4}
\]

Define the smaller, coupling-independent source space

\[
\mathcal D_{K,\mathrm{red}}^{\rm odd}
=\operatorname{span}\{(I-\tau_v)F:
F\text{ odd and supported in }I_v\setminus C_v\}.
\tag{CQ5}
\]

Then, for every finite $\beta>0$,

\[
\boxed{\mathcal N_S^{\rm odd}+\mathcal D_K^{\rm odd}
=\mathcal N_S^{\rm odd}+\mathcal D_{K,\mathrm{red}}^{\rm odd}.}
\tag{CQ6}
\]

**Proof.** Apply the finite heat-bath decomposition behind (CQ2) to $F-\Pi_{C_v}^{I_v}F$, while retaining $I_v\setminus C_v$ as parameters. It is a finite sum of $G_xg_x$, with $x\in C_v$, $g_x$ independent of $\sigma_x$, and all supports contained in $I_v$. Both this contact and its translate by $v$ belong to $\mathcal N_S$, because $x,x+v\in S$ and $I_v,I_v+v\subset K$. This proves (CQ4). Global spin flip commutes with the conditional map, so odd sources stay odd. Expanding the boundary function $\Pi_{C_v}^{I_v}F$ in Walsh monomials proves the forward inclusion in (CQ6). The reverse inclusion is immediate from (CQ5). ∎

The coefficients of the conditional map can depend on $\beta$. The **list of reduced source supports** does not. No coefficient bound or numerical inversion is required for (CQ6).

## 3. Exact enumeration for the seven-site star

Now fix

\[
S=\{0,\pm e_1,\pm e_2,\pm e_3\},\qquad
K=\{x\in\mathbb Z^3:|x|_1\le2\}.
\tag{CQ7}
\]

There are seven interior sites and eighteen boundary sites. The full cubic group $\Gamma$ consists of all $48$ signed coordinate permutations. It preserves $S,K,\mathcal N_S,\mathcal D_K$, and the conditional map.

The $128$ nonzero shifts in $K-K$ have the following exact classes. The shift in the first column lists absolute coordinates in decreasing order.

| Shift type | Multiplicity | $\lvert I_v\rvert$ | $\lvert C_v\rvert$ | Reduced source size |
| --- | ---: | ---: | ---: | ---: |
| $(1,0,0)$ | 6 | 12 | 2 | 10 |
| $(1,1,0)$ | 12 | 12 | 2 | 10 |
| $(2,0,0)$ | 6 | 7 | 1 | 6 |
| $(1,1,1)$ | 8 | 6 | 0 | 6 |
| $(2,1,0)$ | 24 | 4 | 0 | 4 |
| $(3,0,0)$ | 6 | 2 | 0 | 2 |
| $(2,1,1)$ | 24 | 4 | 0 | 4 |
| $(2,2,0)$ | 12 | 3 | 0 | 3 |
| $(3,1,0)$ | 24 | 2 | 0 | 2 |
| $(4,0,0)$ | 6 | 1 | 0 | 1 |

Before identifying opposite shifts, this gives $38002$ odd monomial difference generators, or $10162$ after the exact common-interior reduction.

To calculate the dimension after cubic averaging, make one vertex for each cubic orbit of a Walsh monomial occurring in a difference. Join the two vertices of each difference. Distinct orbit averages are linearly independent, and the differences in each connected component span a space of dimension equal to its number of vertices minus one. Therefore this graph calculation is exact integer linear algebra, not a numerical rank test.

| Generator space | Cubic monomial vertices | Components | Dimension after cubic averaging |
| --- | ---: | ---: | ---: |
| Full differences | 961 | 485 | 476 |
| Reduced differences | 259 | 126 | 133 |

The boundary has $2^{18}=262144$ individual spin configurations and $6456$ cubic configuration orbits. Global spin flip fixes $16$ of those orbits, containing $608$ individual configurations in total. The other $6440$ orbits form $3220$ opposite pairs. Hence the space $\mathcal H$ of odd cubic boundary functions has dimension

\[
\dim\mathcal H=3220.
\tag{CQ8}
\]

The companion standard-library script `work/combined-contact-enumeration.py` produces all these counts and the compact result file `work/combined-contact-counts.json`. It enumerates supports, signed coordinate permutations, odd subsets, graph components, and boundary orbits. It never substitutes a coupling or computes a floating-point rank.

## 4. A large quotient after contacts and differences are both removed

Let

\[
W_\beta=\Pi_S(\mathcal D_K^{\rm odd,\Gamma})
=\Pi_S(\mathcal D_{K,\mathrm{red}}^{\rm odd,\Gamma})
\subset\mathcal H.
\tag{CQ9}
\]

The superscript $\Gamma$ denotes the invariant part, equivalently cubic averaging. Proposition CQ1 and the integer dimension calculation give

\[
\dim W_\beta\le133
\quad\text{for every finite }\beta>0.
\tag{CQ10}
\]

Conditional expectation identifies the invariant odd observable quotient by contacts with $\mathcal H$: every boundary function is its own conditional expectation, and (CQ2) describes the kernel. Removing differences then gives $\mathcal H/W_\beta$. Consequently,

\[
\boxed{
\dim\frac{\mathcal A_K^{\rm odd,\Gamma}}
{(\mathcal N_S+\mathcal D_K)\cap\mathcal A_K^{\rm odd,\Gamma}}
\ge3220-133=3087.
}
\tag{CQ11}
\]

After also removing the spin class, its dimension is at least $3086$. This bound does not need a proof that the spin class is nonzero; allowing one further line always lowers dimension by at most one. At criticality the spin class is nonzero by the preceding contact note's normalized-bump argument.

This is a statement about the **combined** dictionary. It allows every nonlinear contact multiplier in the declared finite algebra, together with every allowed lattice difference. It is not obtained by applying the earlier separate-dictionary obstructions to a sum of spaces.

### The precise metric for quantitative certificates

Equip boundary functions with the uniform inner product over **individual** configurations:

\[
\langle f,g\rangle_\partial
=2^{-18}\sum_{\eta\in\{-1,1\}^{\partial S}}f(\eta)g(\eta).
\tag{CQ12}
\]

Put $M_\beta=\Pi_S\sigma_0$ and

\[
V_\beta=W_\beta+\operatorname{span}\{M_\beta\},
\qquad \dim V_\beta\le134.
\tag{CQ13}
\]

For an odd cubic boundary record $F$, define

\[
\delta_\beta(F)=\operatorname{dist}_\partial(F,V_\beta)
=\inf_{\lambda,N,D}
\|\Pi_S(F-\lambda\sigma_0-N-D)\|_\partial,
\tag{CQ14}
\]

where $N\in\mathcal N_S^{\rm odd}$ and $D\in\mathcal D_K^{\rm odd}$. The optimization can be restricted to cubic functions: averaging over the group preserves these spaces and is an orthogonal projection for (CQ12), so noninvariant components cannot improve the distance. The conditional image of every contact is zero.

### Proposition CQ2: an explicit family of 263 records of degree at most five

For each cubic orbit $\mathcal O$ of a boundary subset of odd cardinality at most five, define its Walsh orbit average

\[
F_{\mathcal O}(\eta)=\frac1{|\mathcal O|}
\sum_{A\in\mathcal O}\prod_{x\in A}\eta_x.
\tag{CQ15}
\]

These are explicit, odd, cubic, and bounded by one. There are $2$ orbits of degree one, $31$ of degree three, and $230$ of degree five, hence $263$ records. For every finite $\beta>0$, at least one satisfies

\[
\boxed{
\delta_\beta(F_{\mathcal O})^2\ge
\frac{263-134}{48\cdot263}
=\frac{43}{4208}>0.
}
\tag{CQ16}
\]

**Proof.** Distinct Walsh orbit averages are orthogonal under (CQ12), and
$\|F_{\mathcal O}\|_\partial^2=1/|\mathcal O|\ge1/48$.
Let $e_{\mathcal O}=\sqrt{|\mathcal O|}F_{\mathcal O}$ and let $P_\beta$ project onto $V_\beta$. Then

\[
\sum_{\mathcal O}\delta_\beta(F_{\mathcal O})^2
=\sum_{\mathcal O}\frac1{|\mathcal O|}
\bigl(1-\|P_\beta e_{\mathcal O}\|^2\bigr)
\ge\frac{263-\dim V_\beta}{48}.
\]

Divide by $263$. ∎

The family is independent of $\beta$; the member guaranteed by the proposition can depend on $\beta$. In particular it gives an exact finite-family obstruction at $\beta_c$, without identifying $\beta_c$ numerically. It does not assert that every member, or a preselected member, works.

### Proposition CQ3: a stronger gap from 4096 bounded sign records

Order the $3220$ nonfixed boundary orbit pairs deterministically, for example by the smallest bit mask in the pair. For the $j$-th pair, let $E_j$ equal $+1$ on its chosen cubic orbit, $-1$ on the opposite orbit, and zero elsewhere. Its squared norm is

\[
p_j=\|E_j\|_\partial^2
=\frac{2|\mathcal O_j|}{2^{18}}.
\tag{CQ17}
\]

Thus the correct weights are the orbit-pair sizes, not a uniform measure on orbit representatives. The integer counts give

\[
\sum_jp_j=1-\frac{608}{262144}=\frac{8173}{8192},
\qquad p_{\max}\le\frac{96}{262144}=\frac3{8192}.
\tag{CQ18}
\]

Let $H_{\ell j}=(-1)^{\langle\ell,j\rangle_2}$, with $0\le\ell<4096$, $0\le j<3220$, using the binary dot product on twelve bits. These are $3220$ distinct columns of the order-$4096$ Sylvester-Hadamard matrix. Define

\[
F_\ell=\sum_{j=0}^{3219}H_{\ell j}E_j.
\tag{CQ19}
\]

Every $F_\ell$ is odd and cubic, is supported on the eighteen boundary sites, and satisfies $|F_\ell|\le1$. For every finite $\beta>0$,

\[
\boxed{
\max_{0\le\ell<4096}\delta_\beta(F_\ell)^2
\ge\frac{7771}{8192}.
}
\tag{CQ20}
\]

**Proof.** Hadamard column orthogonality removes cross terms in the average squared residual:

\[
\begin{aligned}
\frac1{4096}\sum_\ell\delta_\beta(F_\ell)^2
&=\sum_j\|(I-P_\beta)E_j\|_\partial^2\\
&=\sum_jp_j-\sum_jp_j\|P_\beta e_j\|_\partial^2,
\qquad e_j=E_j/\sqrt{p_j}.
\end{aligned}
\]

Since the $e_j$ form an orthonormal basis of $\mathcal H$,

\[
\sum_jp_j\|P_\beta e_j\|^2
\le p_{\max}\operatorname{tr}P_\beta
\le\frac{3\cdot134}{8192}.
\]

Subtract this from $8173/8192$, obtaining $7771/8192$. The maximum is at least the average. ∎

This is an explicit **family** certificate. Its quantifier is
$\forall\beta>0\ \exists\ell$, followed by the optimization over every $\lambda,N,D$ in (CQ14). There is no claim of one specified $\ell$ working at every coupling.

### Relation to the actual Gibbs norm

The uniform boundary norm chooses a transparent canonical finite metric. It can also provide a positive bound in the actual Gibbs norm. For any Gibbs state of the same finite-coupling specification, the finite-energy bound is

\[
\mu(\sigma_x=\pm1\mid\sigma_{\{x\}^c})
\ge p_\beta:=\frac1{1+e^{12\beta}}.
\]

Iterating conditional probabilities gives $\mu(\sigma_{\partial S}=\eta)\ge p_\beta^{18}$ for each boundary pattern. Therefore

\[
\|h\|_{L^2(\mu_{\partial S})}
\ge(2p_\beta)^9\|h\|_\partial.
\tag{CQ21}
\]

Conditional Jensen and (CQ14) imply

\[
\inf_{\lambda,N,D}\|F-\lambda\sigma_0-N-D\|_{L^2(\mu)}
\ge(2p_\beta)^9\delta_\beta(F).
\tag{CQ22}
\]

Consequently (CQ16) and (CQ20) also produce positive microscopic $L^2(\mu)$ gaps, with the displayed finite-energy factor. These gaps concern a fixed finite algebra, and do not conflict with the inherited magnetic-normalized matching of every fixed odd local record.

## 5. What the finite result does not decide for U

The previous note's actual radius-two representative is

\[
U_0=\frac13q_0\left[
\sum_i(\sigma_{2e_i}+\sigma_{-2e_i})
-\sum_{i<j}\sum_{\varepsilon,\eta=\pm1}
\sigma_{\varepsilon e_i+\eta e_j}\right].
\tag{CQ23}
\]

The dimension and family arguments do **not** decide whether
$U-\lambda\sigma_0\in\mathcal N_S+\mathcal D_K$
for some $\lambda$. They prove that a universal finite-dictionary linearization of all odd cubic records fails very substantially, including within an explicit family of records of degree at most five. They do not substitute another record for the response record $U$.

The exact overlap reduction makes the specific test tractable: its boundary matrix has $3220$ odd cubic coordinates and at most $133$ difference columns. The conditional image of a monomial is a boundary monomial times one of $128$ seven-spin conditional moments. If $n_u=\sum_{v\sim u,\,v\ne0}\eta_v$, those moments follow by conditioning on the center spin:

\[
\begin{split}
Z_\pm(\eta)&=\prod_{u\sim0}2\cosh[\beta(n_u\pm1)],\\
\Pi_S(\sigma_0^\epsilon\sigma_L)
&=\frac{Z_+\prod_{u\in L}\tanh[\beta(n_u+1)]
+(-1)^\epsilon Z_-\prod_{u\in L}\tanh[\beta(n_u-1)]}
{Z_++Z_-}.
\end{split}
\tag{CQ24}
\]

An exact certificate for $U$ could use these rational functions of $e^{2\beta}$, with a symbolic or certified interval argument covering the exact critical coupling. No such $U$-specific certificate is claimed in this batch. Exploratory floating calculations are not included in the proof or the integer result file.

## 6. A susceptibility bound for block innovations in response pairings

This part uses the original critical, translation-invariant, spin-flip-symmetric free state. Write $G(x)=\mu[\sigma_0\sigma_x]$ and

\[
\chi(r)=\sum_{|x|_\infty\le r}G(x).
\tag{CQ25}
\]

For a bounded local record $O$, put

\[
\delta_i(O)=\frac12\sup_{\sigma_{i^c}}
|O(\sigma_i=1)-O(\sigma_i=-1)|,
\qquad \Omega(O)=\sum_i\delta_i(O).
\tag{CQ26}
\]

Let $S_r$ be a fixed-shape box of radius $r$, large enough to contain the support of $O$, and define the translated innovation

\[
I_{x,r}=\tau_x(O-\Pi_{S_r}O).
\tag{CQ27}
\]

The argument below also works when $O$ depends on the boundary of the conditioning block: only its interior coordinate oscillations enter the conditional covariance.

### The conditional covariance estimate

For any finite ferromagnetic Ising measure $\nu$, with arbitrary real external fields, FKG implies

\[
|\operatorname{Cov}_\nu(A,B)|
\le\sum_{i,j}\delta_i(A)\delta_j(B)
\operatorname{Cov}_\nu(\sigma_i,\sigma_j).
\tag{CQ28}
\]

For completeness, put $L_A=\sum_i\delta_i(A)\sigma_i$ and similarly $L_B$. The four functions $L_A\pm A,L_B\pm B$ are increasing. Adding the two FKG inequalities with equal signs gives the lower bound
$\operatorname{Cov}(A,B)\ge-\operatorname{Cov}(L_A,L_B)$;
adding the inequalities with opposite signs gives the upper bound. This proves (CQ28). It applies in each block conditional measure, even when the boundary fields have mixed signs.

Let

\[
c_{ij}^{S}(\eta)=\operatorname{Cov}_{S}^{\eta}(\sigma_i,\sigma_j).
\]

These conditional covariances are nonnegative and at most one. The conditional mean of a spin is increasing in every boundary spin. The covariance decomposition and FKG in the original state therefore give

\[
0\le\mu[c_{ij}^{S}]
=G(i-j)-\operatorname{Cov}_\mu(\Pi_S\sigma_i,\Pi_S\sigma_j)
\le G(i-j).
\tag{CQ29}
\]

The last step averages conditional covariances in the original state; it does not assert a pointwise domination for every fixed boundary condition.

### Proposition CQ4: weak block replacement with a susceptibility cost

Let

\[
X_R=(\Phi_R(f_1),\ldots,\Phi_R(f_n)),\qquad
\Phi_R(f)=b_R\sum_xf(x/R)\sigma_x,
\]

with fixed real Schwartz profiles $f_j$. For $\mathcal F\in C_b^2(\mathbb R^n)$, fixed compact smooth $h$, and a coordinate $j$,

\[
\boxed{
\left|\mu\left[\partial_j\mathcal F(X_R)
b_R\sum_xh(x/R)I_{x,r}\right]\right|
\le C_{\mathcal F,\mathbf f,h}\,\Omega(O)\,
b_R^2R^3\chi(Cr).
}
\tag{CQ30}
\]

The constant is independent of $R,r$, with $r$ at least the fixed support radius and $r\le R$. A useful unsimplified bound is

\[
\begin{split}
|\text{left pairing}|\le b_R^2
\sum_x|h(x/R)|\sum_{i\in\operatorname{supp}O}\delta_i(O)
\sum_{z\in S_r}\sum_k
&|f_k((x+z)/R)|\\[-2mm]
&\cdot\|\partial_k\partial_j\mathcal F\|_\infty\,G(z-i).
\end{split}
\tag{CQ31}
\]

**Proof.** Conditional centering writes the pairing at a fixed $x$ as the expectation of
$\operatorname{Cov}_{x+S_r}(\tau_xO,\partial_j\mathcal F(X_R))$.
For a site $x+z$ in that block, the coordinate oscillation of the second factor is at most

\[
|b_R|\sum_k|f_k((x+z)/R)|
\|\partial_k\partial_j\mathcal F\|_\infty.
\]

Apply (CQ28), average using (CQ29), and multiply by the outer field coefficient. This is (CQ31). There are $O(R^3)$ source centers and the fixed support shifts lie in a fixed enlargement of the radius-$r$ susceptibility sum, giving (CQ30). ∎

The profiles $f_j$ need not have compact support: the estimate uses their supremum norms, and compactness of $h$ bounds the number of source centers. Schwartz sums follow by finite truncation and absolute lattice summability at each fixed $R$; the entire-source extension uses the adopted uniform envelope. No Poisson inverse, block spectral gap, uniform boundary mixing estimate, or lower bound for a local operator coefficient is used.

## 7. The actual normalization and the scalar-response application

Keep the original fixed positive reference bump $\rho$:

\[
V_R=\mu\left[\left(\sum_x\rho(x/R)\sigma_x\right)^2\right],
\qquad b_R=V_R^{-1/2}.
\tag{CQ32}
\]

The positive-bump and translated-box comparison already used in this unit gives

\[
V_R\asymp R^3\chi(R).
\tag{CQ33}
\]

One can retain fixed dilation constants instead. Indeed a positivity cube gives $V_R\ge cR^3\chi(cR)$, while compact support gives $V_R\le CR^3\chi(CR)$. Susceptibilities at any two fixed dilations are comparable by tiling a larger box with finitely many translates of a smaller one, applying the covariance Cauchy-Schwarz inequality to the box sums, and using their displacement multiplicities. This needs only translation invariance, positive definiteness, and $G\ge0$; no susceptibility exponent is being assumed.

Thus the main contact budget is

\[
\boxed{
C\,b_R^2R^3\chi(Cr)
\le C\frac{\chi(Cr)}{\chi(R)}.
}
\tag{CQ34}
\]

This form should be retained when more information about the actual susceptibility becomes available. For an unconditional conservative rate, use the original-model bounds already adopted in [retained-scalar-response, §5](https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/retained-scalar-response.md), from [Duminil-Copin--Panis, (1.6)--(1.7)](https://arxiv.org/html/2404.05700v2#S1.E7):

\[
\frac{c}{(1+|x|)^2}\le G(x)\le\frac C{1+|x|}.
\]

They imply $\chi(R)\ge cR$, $\chi(r)\le Cr^2$, and hence

\[
|\text{pairing in (CQ30)}|\le C\Omega(O)\frac{r^2}{R}.
\tag{CQ35}
\]

In particular $r_R=o(\sqrt R)$ is admissible for these $C_b^2$ response pairings. This improves the previous sufficient radius restriction from the direct strong-field concentration bound, which costs $\sqrt{r^3/R}$. It is a weaker topology with a better paid radius range; it is not a new strong $L^2$ bound.

### Applying it to the retained scalar response

For (CQ23), $\|U\|_\infty\le6$ and $\Omega(U)\le24$: the eighteen boundary coordinates contribute at most $6$, and the six nearest-neighbor coordinates on which $q_0$ depends contribute at most $18$. Thus these constants stay bounded as the conditioning radius grows. Define the canonical odd cubic boundary predictor

\[
U^{(r)}=\Pi_{S_r}U,
\qquad \|U^{(r)}\|_\infty\le6.
\tag{CQ36}
\]

For each fixed $r$, its inherited remote-spin amplitude equals $\lambda_U$, since $U-U^{(r)}$ is an exact finite contact sum. No uniform matching theorem for arbitrary growing local records is being inferred from that fixed-$r$ observation.

The earlier exact $B-U$ decomposition has weak pairing error
$O(b_R^2R^3+R^{-2}\sqrt M)$.
Combining it with (CQ30), and using the actual normalization $M=1$, yields the concrete continuation of the scalar identity:

\[
\begin{split}
\operatorname{Cov}(P_{w,R},\mathcal F(X_R))
={}&\operatorname{Cov}(D_{w,R},\mathcal F(X_R))\\
&+\sum_j\mu\left[\partial_j\mathcal F(X_R)
b_R\sum_x(wf_j)(x/R)U_x^{(r)}\right]\\
&+O\left(R^{-1}+\frac{\chi(Cr)}{\chi(R)}\right).
\end{split}
\tag{CQ37}
\]

For $r=o(\sqrt R)$, the additional error vanishes. The even scalar core is exactly the same unresolved quantity. The new predictor is an actual finite conditional observable on a growing boundary; this step does not make it a linear boundary-spin combination.

### One Ward factor under a prospective target power

The bounded-cylinder proof itself also applies to a prescribed power $b_R=cR^{\Delta-3}$. Before assuming any field limit, it gives

\[
R\,|\text{pairing in (CQ30)}|
\le C\Omega(O)\,r^2R^{2\Delta-2}.
\tag{CQ38}
\]

For every target $\Delta<1$, this tends to zero whenever

\[
r_R=o(R^{1-\Delta}).
\tag{CQ39}
\]

This pays one additional derivative factor for this **weak contact replacement** at the proposed power. It does not establish that power normalization or the needed limiting Ward identity. At actual variance normalization the corresponding condition is $R\chi(Cr)/\chi(R)\to0$, which is not supplied by the conservative bounds above.

## 8. Entire cylinders: a slightly different paid radius range

The preceding susceptibility bound was proved for bounded second derivatives. For entire source cylinders, the [analytic scalar-response note](https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/analytic-scalar-response.md) supplies the uniform exponential envelope at actual variance normalization. That envelope gives a useful extension without asserting a new correlation inequality for arbitrary signed exponential tilts.

Let $L_R(z)=\sum_k z_k\Phi_R(f_k)$, with $z$ in a fixed compact complex set. For each fixed $p>1$, Hölder's inequality gives

\[
\boxed{
\left|\mu\left[e^{L_R(z)}b_R\sum_xh(x/R)I_{x,r}\right]\right|
\le C_p\Omega(O)
e^{C|b_R|r^3}b_R^2R^3 r^{2+1/p}.
}
\tag{CQ40}
\]

**Proof.** Inside one conditional block, the variation of $e^{L_R}$ under changing one block spin is bounded by its local source coefficient times
$\exp(\max\operatorname{Re}L_R)$.
The maximum differs from any actual internal value by at most $C|b_R|r^3$, so its exponential is at most
$e^{C|b_R|r^3}\Pi_{S_r}e^{\operatorname{Re}L_R}$.
Apply (CQ28) separately to real and imaginary parts. After averaging, each resulting term contains

\[
\mu[c_{iz}^{S_r}e^{\operatorname{Re}L_R}]
\le\mu[e^{p\operatorname{Re}L_R}]^{1/p}
\mu[(c_{iz}^{S_r})^{p/(p-1)}]^{1-1/p}
\le C_pG(z-i)^{1-1/p}.
\]

The first factor is paid by the adopted exponential envelope; the second uses $0\le c\le1$ and (CQ29). Summing the upper bound
$G(z)^{1-1/p}\le C(1+|z|)^{-1+1/p}$
over the block costs $Cr^{2+1/p}$. The exterior sum contributes the usual $b_R^2R^3$. ∎

At actual variance normalization, $b_R\le CR^{-2}$. Hence, for every fixed $\gamma<1/2$, choosing $p$ so that $\gamma(2+1/p)<1$ makes (CQ40) tend to zero uniformly for $r\le R^\gamma$. The exponential prefactor is bounded because $R^{-2}r^3\to0$. For the cylinder $\mathcal F(X)=e^{z\cdot X}$, a coordinate derivative $\partial_j\mathcal F(X)$ contributes the bounded factor $z_j$, so the same estimate applies. Derivatives with respect to a source parameter $z_j$ instead insert the field $\Phi_R(f_j)$; every fixed finite collection of those derivatives is controlled by Cauchy estimates on a larger fixed complex ball, using the same uniform analytic envelope.

The general condition $r=o(\sqrt R)$ from (CQ35) is **not** claimed for all entire cylinders using this Hölder argument. Letting $p$ grow with $R$ would require control of the associated envelope constants. The distinction is deliberate.

## 9. Scope and reproducibility

The combined finite quotient is much larger than the magnetic scaling channel. The frozen fixed-local-odd theorem, already adopted in this unit's [matched scalar-response note](https://github.com/TheorySwampland/ising-model-cache/blob/64f94979ed2fff7b8623f0e20c02447b33f4c6db/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/matched-scalar-response.md), still says that every **fixed** odd local record has qualitative all-finite-$L^p$ projection onto the spin field at the declared normalization. The finite quotient gaps do not contradict that result. They show that the macroscopic null space is strictly richer than this one finite exact contact-and-difference dictionary.

The exact finite-family obstructions apply to the fixed seven-site contact block and its declared local multipliers. They do not obstruct an identity using contacts centered in arbitrary larger blocks. They also do not determine the coefficient or residual of the particular $U$, and they do not settle the even scalar response, a quantitative magnetic matching rate, operator completeness, or the original conformal-limit problem.

The boundary-predictor result has a different role: it constructs an actual growing-support family that can replace the retained record inside the scalar response with a quantified error. The useful condition is the susceptibility ratio in (CQ34); the displayed power restrictions are sufficient consequences of already adopted bounds.

From the repository root, reproduce the integer certificate with:

```sh
uv --cache-dir /tmp/session9-uv-cache run python research/critical-3d-ising-conformal-limit-phase-2-session-9/work/combined-contact-enumeration.py
```

The script writes `work/combined-contact-counts.json` beside its own file, using its `__file__` location rather than the working directory. The integer JSON and deterministic enumeration script are the only artifacts needed for the finite proof. The script uses the Python standard library. The displayed count-to-dimension and trace arguments explain exactly how those integers imply the theorems; no numerical critical coupling, matrix tolerance, floating-rank conclusion, or unrecorded optimization is used.
