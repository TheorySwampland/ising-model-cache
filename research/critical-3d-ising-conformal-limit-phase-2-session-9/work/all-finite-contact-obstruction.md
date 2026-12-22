# The specific U obstruction extends to every finite contact block at generic coupling

Date: 2026-10-28 (America/Los_Angeles). Session 9, sixth exploratory batch. Baseline: main at c2dee357a8aec69ab20467a588e44bd14622b964; the preceding own-unit batch is published at 759aefbf. The full local ENTRY.md was reread. Other units remained read-only. These are author-level exploratory derivations, without an additional independent review or a literature-priority claim.

**Result and critical limitation.** The earlier specific-$U$ obstruction was restricted to contacts centered in the seven-site star. This note removes that restriction at generic coupling: outside a countable set of algebraic parameters $z=e^{-4\beta}\in(0,1)$, the actual record $U$ cannot equal a multiple of the spin modulo **any finite collection** of local heat-bath contacts and lattice translation differences. The contact centers, multiplier supports, and difference supports may be arbitrarily large, provided a proposed identity uses only finitely many spins.

The countable exceptional set has not been excluded at $z_c=e^{-4\beta_c}$. **No obstruction at the exact critical coupling is claimed.** The theorem concerns exact identities of local functions; it does not contradict the inherited qualitative magnetic matching of each fixed bounded odd record or give a lower bound for residuals when the contact block grows.

The new ingredient is a uniform geometric calculation on $\mathbb Z^2\times C_L$ for every integer $L\ge5$:

\[
\frac{\mathfrak L_L(U)}{\mathfrak L_L(\sigma_0)}
-\frac{\mathfrak L_\infty(U)}{\mathfrak L_\infty(\sigma_0)}
=-\frac{16}{3}t^{4L-2}+O(t^{4L}),
\qquad t=e^{-2\beta}.
\tag{AF1}
\]

Here the two $\mathfrak L$ are stabilized formal plus-boundary Ising functionals, as constructed in the preceding note. There is no convergence assumption on the series. The proof below handles the partition normalization through cumulants, rather than enumerating larger and larger minus configurations. The existing $L=5$ coefficient certificate is not rerun.

**Seventh-batch continuation.** [Growing contact replacement](growing-contact-replacement.md)
shows that every centered local record, including $U-\lambda\sigma_0$,
is uniformly approximable by finite contact sums at the actual critical
coupling. Thus this exact nonmembership result does not imply an
unrestricted uniform approximation gap. The new quantitative coefficient
barrier applies to the spin channel and other nonzero magnetic amplitudes;
it does not resolve the exact critical exception or the zero-amplitude
combination $U-\lambda_U\sigma_0$.

## 1. The observable and the enlarged exact dictionary

Write

\[
N=\{\pm e_1,\pm e_2,\pm e_3\},\qquad
\mathcal A=\{\pm2e_1,\pm2e_2,\pm2e_3\},
\]
\[
\mathcal D=\{\varepsilon e_i+\eta e_j:
  1\le i<j\le3,\ \varepsilon,\eta\in\{-1,1\}\}.
\]

For the original six-neighbor Ising specification,

\[
m_x=\tanh\!\left(\beta\sum_{v\in N}\sigma_{x+v}\right),
\qquad q_x=1-m_x^2,\qquad G_x=\sigma_x-m_x.
\tag{AF2}
\]

The actual radius-two record is

\[
U=\frac13q_0\left(\sum_{y\in\mathcal A}\sigma_y
                      -\sum_{y\in\mathcal D}\sigma_y\right).
\tag{AF3}
\]

Let $\mathcal C_{\mathrm{fin},\beta}$ be the vector space of all finite sums

\[
\sum_j G_{x_j}g_j,
\tag{AF4}
\]

where each $g_j$ is a function of finitely many spins and is independent of $\sigma_{x_j}$. The contact centers and the supports of the $g_j$ are unrestricted finite sets. This space is a linear span; multiplying a contact by an arbitrary function of its center spin is not permitted.

Let $\mathcal D_{\mathrm{fin}}$ be the span of all finite local translation differences

\[
\tau_vF-F,\qquad v\in\mathbb Z^3,
\tag{AF5}
\]

with $F$ depending on finitely many spins. Equivalently, one may use sums of nearest-neighbor differences: a finite translation telescopes along a lattice path, at the expense of a finite enlargement of support.

The enlarged question is whether, for a finite $\beta>0$ and a real $\lambda$,

\[
U_\beta-\lambda\sigma_0
\in\mathcal C_{\mathrm{fin},\beta}+\mathcal D_{\mathrm{fin}}.
\tag{AF6}
\]

This is strictly broader than the fixed-star question of
[specific-contact-obstruction.md](specific-contact-obstruction.md).

## 2. Formal connected clusters and a geometric energy bound

Set

\[
\mathbb G_\infty=\mathbb Z^3,\qquad
\mathbb G_L=\mathbb Z^2\times(\mathbb Z/L\mathbb Z),
\qquad L\ge5.
\tag{AF7}
\]

Use the third coordinate for the periodic direction. A finite minus-spin set decomposes into connected polymers. The activity of a polymer $P$ in the plus-boundary expansion is

\[
t^{|\partial P|},\qquad
|\partial P|=6|P|-2e(P).
\tag{AF8}
\]

Two polymers are incompatible if they overlap or are adjacent. The formal logarithm of the finite partition function is the connected incompatibility-cluster sum. This is an algebraic identity for a finite polynomial with constant term one.

The stabilized formal construction in Lemma UC1 of the preceding note applies verbatim to every fixed $L$. The only change in its elementary volume bound is

\[
|\partial P|\ge4\sqrt{|P|/L}
\quad\text{on }\mathbb G_L.
\tag{AF9}
\]

Indeed the projection to $\mathbb Z^2$ has at least $|P|/L$ sites, and every edge of the projection boundary yields a graph boundary edge. Together with connectedness, this bounds the range of every fixed-energy connected cluster meeting a fixed source set. Thus all local source coefficients stabilize, and the resulting $\mathfrak L_L$ is translation invariant and satisfies the exact local conditional identities. No analytic cluster-expansion theorem is required.

For a connected incompatibility cluster $\Gamma=(P_1,\ldots,P_m)$, possibly with repeated polymers, define

\[
E(\Gamma)=\sum_{j=1}^m|\partial P_j|,
\qquad V(\Gamma)=\bigcup_jP_j.
\tag{AF10}
\]

The union is a connected vertex set. A useful strict union bound is

\[
E(\Gamma)\ge|\partial V(\Gamma)|+2(m-1).
\tag{AF11}
\]

To prove it, order the polymers along a spanning tree of the incompatibility graph. If a new polymer is disjoint from the preceding union but adjacent to it, merging removes at least two boundary edges. If it overlaps, the identity

\[
|\partial A|+|\partial B|
=|\partial(A\cup B)|+|\partial(A\cap B)|
  +2|E(A\setminus B,B\setminus A)|
\]

gives a saving of at least two, since a nonempty finite intersection has positive even boundary. Iteration proves (AF11). Every nonempty finite polymer on either graph has boundary at least six.

### Layer lemma

If a finite set $V\subset\mathbb G_L$ meets all $L$ periodic layers, then

\[
|\partial V|\ge4L.
\tag{AF12}
\]

Each nonempty layer has a finite nonempty projection in $\mathbb Z^2$ and hence at least four transverse boundary edges. Consequently a connected cluster with $E(\Gamma)<4L$ omits a layer. Its occupied layers form a consecutive cyclic interval of some length $w\le L-1$.

In this case,

\[
E(\Gamma)\ge4w+2m\ge4w+2.
\tag{AF13}
\]

There are at least four transverse boundary edges per occupied layer and at least two vertical boundary edges, because an occupied vertical column also meets an empty layer. Attaining the final lower bound $4w+2$ in (AF13) is possible only for a **single polymer consisting of one straight vertical interval**: (AF11) forces $m=1$, and four transverse boundary edges force every occupied layer to be a singleton. Connectedness then puts those singletons in the same vertical column.

The same lower bound holds for a finite connected set on $\mathbb Z^3$ occupying $w$ third-coordinate layers.

### Comparison below energy 4L

A cylinder cluster with $E<4L$ therefore has a unique lift to $\mathbb Z^3$ once the lift of one marked site is fixed. The lift preserves polymer boundaries, incompatibilities, and cluster coefficients. Conversely, a $\mathbb Z^3$ cluster of energy below $4L$ occupies at most $L-1$ layers, so projection gives an injective, adjacency-preserving cylinder cluster.

For a connected source cumulant, the contributions agree whenever all marked sites lift to their original representatives in $\mathbb Z^3$. The only additional cylinder terms below $4L$ are clusters for which some marked sites lift to different periodic images. Call these **wrapping marked clusters**. This refers to the displacement of the marks in the lift; their union still omits a layer. Clusters meeting every periodic layer have already been excluded by (AF12).

The statement includes repeated polymers and the denominator corrections in the formal logarithm. At the minimal energy in (AF13), only the one-polymer term survives, and its connected-cluster coefficient is exactly one.

## 3. Separate the linear outer-spin part before comparing graphs

Put

\[
n_x=\frac{1-\sigma_x}{2},\qquad
M_{\mathbb G}=\mathfrak L_{\mathbb G}(\sigma_0)
=1+O(t^6).
\]

Let $s_y=1$ on $\mathcal A$ and $s_y=-1$ on $\mathcal D$. Since $\sum_y s_y=-6$, translation invariance gives the exact identity

\[
\boxed{
\frac{\mathfrak L_{\mathbb G}(U)}{M_{\mathbb G}}
=-2\mathfrak L_{\mathbb G}(q_0)
-\frac{2}{3M_{\mathbb G}}
 \sum_{y\in\mathcal A\cup\mathcal D}
 s_y\,\operatorname{Cov}_{\mathfrak L_{\mathbb G}}(q_0,n_y).
}
\tag{AF14}
\]

For example, writing $p=\mathfrak L(n_y)$ and
$\mathfrak L(q_0n_y)=p\mathfrak L(q_0)+\operatorname{Cov}(q_0,n_y)$,
the terms linear in the common $p$ combine into
$-2(1-2p)\mathfrak L(q_0)=-2M_{\mathbb G}\mathfrak L(q_0)$.

This identity is material. Shorter paths connecting only outer spins cannot supply a discrepancy in (AF14). The apparent boundary-to-boundary terms at order $4L-4$ cancel with the spin normalization because $U$ is linear in those outer spins when the neighbor configuration is fixed at all plus.

### Exact neighbor-occupation expansion

The conditional variance is a symmetric function of the six $n_v$, $v\in N$. Its unique multilinear expansion is

\[
q_0=\sum_{A\subset N}c_{|A|}(t)n_A,\qquad
n_A=\prod_{v\in A}n_v,
\]
\[
c_k(t)=\sum_{j=0}^k(-1)^{k-j}\binom{k}{j}
                    Q_{|6-2j|}(t),
\tag{AF15}
\]

where

\[
Q_0(t)=1,\qquad
Q_h(t)=\frac{4t^h}{(1+t^h)^2}\quad(h=2,4,6).
\]

Here $Q_h(t)$ is the scalar value at absolute neighbor-spin sum $h$; the record $q_0$ on the left side of (AF15) is the conditional variance at the origin. The only orders needed are

\[
c_1(t)=4t^4+O(t^6),\qquad
c_2(t)=4t^2+O(t^4),\qquad
c_k(t)=O(1)\quad(3\le k\le6).
\tag{AF16}
\]

These follow directly from the displayed finite difference. More explicitly, the constant terms for $k=3,4,5,6$ are $1,-4,10,-20$.

For any distinct marked sites, define their formal occupation cumulant by differentiating the logarithm of the local source generating function. Its polymer expansion consists of connected clusters whose union contains all the marks. Products of cumulants give the ordinary moment-cumulant partition formula. In particular,

\[
\operatorname{Cov}(n_A,n_y)
=\sum_{\substack{\pi\text{ a partition of }A\cup\{y\}\\
                 \{y\}\notin\pi}}
     \prod_{B\in\pi}\kappa(n_v:v\in B).
\tag{AF17}
\]

Thus the block containing $y$ must also contain a neighbor mark. Every other nonempty block costs at least $t^6$. Formula (AF17) accounts explicitly for disconnected marked components; the connected-cluster expansions of its factors account for their partition denominators.

## 4. Complete classification of the first discrepancy

Write $\delta$ for cylinder minus lattice. All energies and all powers in (AF15) are even.

### 4.1. The spin amplitude and the conditional variance

A one-mark cumulant has no wrapping marked cluster: fix the lift of that single mark, and all clusters of energy below $4L$ correspond bijectively. Hence

\[
\delta M=O(t^{4L}).
\tag{AF18}
\]

A wrapping block made only of neighbor marks must contain at least two marks. Their original third coordinates lie in $\{-1,0,1\}$, so a nontrivial lift has vertical span at least $L-2$ and occupies at least $L-1$ layers. Its energy is at least $4L-2$.

In a moment of $n_A$, any additional cumulant block costs at least six, so such a partition cannot contribute to $\delta\mathfrak L(q_0)$ below order $4L$. If the wrapping block contains all of $A$, then:

- For $|A|=2$, the additional factor $c_2=O(t^2)$ raises the order to at least $4L$.
- For $|A|\ge3$, energy $4L-2$ would require equality in the layer lemma. A straight vertical interval contains at most two of the six distinct neighbor sites. Equality is therefore impossible, and the even energy is at least $4L$.

The one-mark and empty-mark terms cause no earlier difference. Consequently

\[
\delta\mathfrak L(q_0)=O(t^{4L}).
\tag{AF19}
\]

### 4.2. Disconnected terms in the covariance

Consider a term of (AF17). If a wrapping block does not contain $y$, it consists only of neighbor marks and costs at least $4L-2$; the separate block containing $y$ costs at least six. Its total order is already above $4L$.

If the wrapping block contains $y$, the largest possible difference between the original third coordinates of $y$ and a neighbor mark is three. The layer lemma therefore gives energy at least $4L-6$. Any further block adds at least six, making the total order at least $4L$ even before the factor $c_{|A|}$.

Thus every discrepancy below order $4L$ in
$\operatorname{Cov}(q_0,n_y)$ must come from one connected cluster containing **all** the marks $A\cup\{y\}$. This conclusion does not assume that a raw minus configuration itself has only one component; it follows after all cumulant and denominator cancellations.

### 4.3. Outer marks other than the two axial poles

If $y\notin\{2e_3,-2e_3\}$, its third coordinate differs from every neighbor's by at most two. A wrapping marked cluster then occupies at least $L-1$ layers and has energy at least $4L-2$.

For $|A|=1$, $c_1=O(t^4)$ raises its order above $4L$; for $|A|=2$, $c_2=O(t^2)$ raises it to at least $4L$. For $|A|\ge3$, equality at energy $4L-2$ would require a straight vertical interval containing at least three neighbor marks, which is impossible. Hence

\[
\delta\operatorname{Cov}(q_0,n_y)=O(t^{4L}),
\qquad y\notin\{2e_3,-2e_3\}.
\tag{AF20}
\]

### 4.4. The two surviving straight paths

Take $y=2e_3$. To attain the smaller span $L-3$, the neighbor set $A$ must contain $-e_3$, whose relevant lift is $(L-1)e_3$. The minimal occupied layer interval is

\[
2,3,\ldots,L-1.
\tag{AF21}
\]

It contains no other neighbor site, even modulo $L$: the other neighbors are in layer zero or one. If $|A|\ge2$, an additional occupied layer is needed, and the energy is at least $4L-2$. The factor $c_2$ raises that to $4L$ for two marks. For three or more marks, equality at $4L-2$ again would force a straight interval containing three neighbor sites, so the energy itself is at least $4L$.

The sole contribution below $4L$ therefore has $A=\{-e_3\}$. Its smallest possible energy is $4L-6$. By (AF11)--(AF13), equality forces exactly one polymer,

\[
P_+=\{2e_3,3e_3,\ldots,(L-1)e_3\}
\quad\text{on }\mathbb G_L.
\tag{AF22}
\]

It has $L-2$ vertices and $L-3$ internal edges, so
$|\partial P_+|=6(L-2)-2(L-3)=4L-6$.
The corresponding one-polymer cumulant coefficient is one. Multiplication by the leading $4t^4$ in $c_1$ gives

\[
\delta\operatorname{Cov}(q_0,n_{2e_3})
=4t^{4L-2}+O(t^{4L}).
\tag{AF23}
\]

If the incompatibility cluster had at least two polymers, (AF11) would add at least two to its energy and its order would be at least $4L$. A transverse excursion also prevents equality in the layer lemma. This excludes both sources of competing terms.

Reflection gives exactly the same contribution from $y=-2e_3$, with the reflected polymer $P_-$. No other outer site contributes at this order.

Combining (AF18)--(AF23) in (AF14), and using $M^{-1}=1+O(t^6)$, proves

\[
\boxed{
\delta\left(\frac{\mathfrak L(U)}{M}\right)
=-\frac23(4+4)t^{4L-2}+O(t^{4L})
=-\frac{16}{3}t^{4L-2}+O(t^{4L}).
}
\tag{AF24}
\]

For $L=5$ this is the previously certified coefficient. Here the layer argument proves it for every $L\ge5$, without an enumeration whose size grows with $L$.

## 5. Consequence over the rational parameter field

Use $z=t^2=e^{-4\beta}$. The values of $m_x$ and $q_x$ are rational functions of $z$, because the neighbor-spin sum belongs to $\{-6,-4,-2,0,2,4,6\}$.

### Theorem AF1: no rational identity of any finite range

Over $\mathbb Q(z)$,

\[
\boxed{
U\notin
\mathcal C_{\mathrm{fin},\mathbb Q(z)}
+\mathcal D_{\mathrm{fin},\mathbb Q(z)}
+\mathbb Q(z)\sigma_0.
}
\tag{AF25}
\]

**Proof.** Suppose a finite identity existed. Collect the supports of $U$, the spin, all contact factors including their six-neighbor stencils, and both sides of every translation difference in one finite set $K$.

Choose an integer $L\ge5$ greater than the third-coordinate span of $K$. Projection to $\mathbb G_L$ is then injective on $K$. Every declared contact still has its six original neighbors, and its multiplier remains independent of its center spin. Every declared difference is still a difference of translates. Both formal functionals therefore annihilate all the proposed contact and difference terms.

They would force the same rational coefficient $\lambda(z)$ to satisfy

\[
\lambda(z)=\frac{\mathfrak L_\infty(U)}{M_\infty}
           =\frac{\mathfrak L_L(U)}{M_L}.
\]

This contradicts (AF24), whose first nonzero term is
$-\frac{16}{3}z^{2L-1}$. The formal functionals extend over
$\mathbb Q((z))$, so possible poles of the proposed rational coefficients at zero cause no difficulty. ∎

This argument is independent of a cubic symmetry reduction or the earlier 133-column construction. A proposed identity may use nonsymmetric multipliers and currents. Enlarging its finite support merely moves the first separating coefficient to a later, still finite order.

## 6. Actual finite couplings and the countable exceptional set

The field statement alone does not rule out an identity with arbitrary real coefficients at one specially chosen coupling. Finite-dimensional rank gives the precise actual-parameter consequence.

For integers $r\ge2$, let

\[
K_r=\{x:|x|_1\le r\},\qquad S_r=K_{r-1}.
\]

Use all contacts $G_x\sigma_A$ with $x\in S_r$ and $A\subset K_r\setminus\{x\}$, and all Walsh translation differences whose two supports lie in $K_r$. Add the spin column. Evaluating these columns on every configuration in $\{-1,1\}^{K_r}$ gives a finite rational matrix $A_r(z)$. Let

\[
B_r(z)=[A_r(z)\ \ U(z)].
\tag{AF26}
\]

One may restrict to the odd sector, but no symmetry reduction is needed. Multiplying the entire matrix by the common positive factor
$3(1+z)^2(1+z^2)^2(1+z^3)^2$ gives integer-polynomial matrices with unchanged ranks for $z>0$. This factor clears the actual heat-bath denominators and the factor $1/3$ in $U$.

Theorem AF1 implies

\[
\operatorname{rank}_{\mathbb Q(z)}B_r
=1+\operatorname{rank}_{\mathbb Q(z)}A_r.
\tag{AF27}
\]

Let $r_r$ denote the generic rank of $B_r$ after denominator clearing. Define the nonzero integer polynomial

\[
P_r(z)=
\sum_{\substack{I,J\\ |I|=|J|=r_r}}
\det(B_r)_{I,J}(z)^2,
\qquad
\mathcal E_r=\{z\in(0,1):P_r(z)=0\}.
\tag{AF28}
\]

Each $\mathcal E_r$ is a finite set of algebraic numbers. The sum of squares is simply an exact finite definition; no large polynomial or matrix rank is evaluated in this note. Outside $\mathcal E_r$, the augmented matrix has its generic rank, while every larger-than-generic minor of $A_r$ vanishes identically. Thus the desired membership is impossible for arbitrary real coefficients.

Every finite identity of the form (AF6) is contained in one of these dictionaries for sufficiently large $r$. Define

\[
\mathcal E_{\mathrm{fin}}=\bigcup_{r=2}^\infty\mathcal E_r.
\tag{AF29}
\]

### Theorem AF2: simultaneous obstruction for all finite dictionaries

The set $\mathcal E_{\mathrm{fin}}\subset(0,1)$ is countable and consists entirely of algebraic numbers. For every finite $\beta>0$ with $e^{-4\beta}\notin\mathcal E_{\mathrm{fin}}$, and every real $\lambda$,

\[
\boxed{
U_\beta-\lambda\sigma_0
\notin\mathcal C_{\mathrm{fin},\beta}
       +\mathcal D_{\mathrm{fin}}.
}
\tag{AF30}
\]

In particular, every transcendental value of $e^{-4\beta}$ is covered. The theorem allows arbitrary real coefficients and arbitrary finite support in an attempted identity; the exceptional set is independent of that attempted support.

The rank-drop sets are sufficient exceptional sets, not asserted membership loci. An identity need not exist at any of their points. Their union need not be finite or nondense, and this proof supplies no interval that excludes all of it.

## 7. Scope, provenance, and the remaining critical question

The earlier seven-site theorem remains sharper for that particular dictionary: its exceptional set is finite with an explicit degree/count bound. The new theorem addresses a different limitation by allowing every finite contact block and every finite local current. Its substantive proof input is the arbitrary-$L$ coefficient (AF24).

The inherited formal plus-boundary construction and local conditional identities are from [specific-contact-obstruction.md](specific-contact-obstruction.md), Lemma UC1. The original contact/difference interpretation of $U$ is from [contact-representatives.md](contact-representatives.md). The existing finite-star reduction and counts remain as recorded in [combined-contact-quotient.md](combined-contact-quotient.md); none of their enumerations or numerical explorations is used as proof evidence here.

The session-10 [six-neighbor-appell.md](https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-10/work/six-neighbor-appell.md), read at the stated main baseline, supplies useful exact local coefficient signs but is not an assumption of the present theorem. Exploratory searches for a small parameter-independent dual on a boundary subsystem did not produce a positive-temperature certificate and are not part of the result. No new executable certificate is needed for the layer and cumulant proof above.

**Critical status remains explicit:** the argument does not prove $e^{-4\beta_c}\notin\mathcal E_{\mathrm{fin}}$, or even exclude it from the earlier fixed-star exceptional set. It also gives no support-uniform lower bound for approximate contact representations. The known qualitative magnetic matching of fixed odd local records concerns normalized limits and remains fully compatible with failure of exact finite local identities. Any use in the scalar response still needs the appropriate quantitative approximation or matching rate, and the original conformal-limit problem remains open.
