# Parity-sector association and cyclic quartic current geometries

Date: 2026-10-28, America/Los_Angeles. Tenth exploration batch.
Starting repository revision: cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
The preceding QSC note was published in
632e6fe8f9c0d4ae3abbbc6af4b4994145f82820.
Status: author derivations with explicitly inherited inputs; no
independent audit, numerical certification, or literature-priority claim.

## 1. Results and scope

This continues the corrected fixed-total-current covariance from
[quartic-splitting-covariance.md](quartic-splitting-covariance.md), denoted
QSC. The prior is the actual scalar quartic law
\(\rho_g(dt)\propto e^{-g(t^2-1)^2}dt\), with fixed \(g>0\).
All statements below concern finite graphs and their actual current
weights. They apply at \(\beta_c(g)\), and the fixed-current identities
also hold at every positive coupling.

There are three new conclusions.

1. On every support graph, fixing the rotated red-edge parities gives
   an amplitude measure satisfying the FKG lattice condition in the
   competitive order. Thus every unfavorable corrected two-mark
   covariance comes from mixing the parity sectors, not from the
   amplitudes within a sector.
2. That parity mixture is associated when the source component is a
   cactus and every edge on a cycle has odd total multiplicity.
   Bridges may have arbitrary positive multiplicity. This proves
   \(W_uW_v\le W_0W_{uv}\) on a class with genuine cycles and unbounded
   odd cycle multiplicities.
3. On a unit-current theta graph, the covariance is explicitly
   positive and independent of path subdivision. It rules out
   pointwise covariance decay based only on Euclidean separation and
   bounded current degrees. Its sign is favorable for the averaged
   upper bound, so it does not refute the desired unrestricted
   coefficient inequality or critical averaged mixing.

The remaining general problem is association, or a sufficient weighted
estimate, for the parity-sector mixture on overlapping cycles and
cycles with even-multiplicity edges.

## 2. Fixed total current and the inherited replica identity

Let x,y,u,v be distinct vertices. Set \(A=\delta_x+\delta_y\), and
fix a total current N with \(W_0(N)>0\). In particular
\(\partial N=\{x,y\}\). Use the weights
\[
 W_0=W_{(x+y,0)},\qquad
 W_u=W_{(x+u,u+y)},\qquad
 W_v=W_{(x+v,v+y)},\qquad
 W_{uv}=W_{(x+u+v+y,u+v)}
 \tag{QCA1}
\]
and the ratios
\[
 Y_u=W_u/W_0,\qquad Y_v=W_v/W_0,\qquad T_{uv}=W_{uv}/W_0.
 \tag{QCA2}
\]
All source sums here retain multiplicities.

QSC8--QSC13 gives a positive measure \(\Pi_N\) with rotated amplitudes
\(a_z,b_z>0\) and integer red counts \(0\le j_e\le N_e\),
\(\partial j=\{x,y\}\). Its unnormalized density is
\[
 \prod_e\binom{N_e}{j_e}
 \prod_z a_z^{d_z(j)+A_z}b_z^{d_z(N)-d_z(j)}
              \prod_z\widetilde\rho_g^+(da_z\,db_z),
 \tag{QCA3}
\]
where
\[
 \widetilde\rho_g^+(da\,db)\ \propto\
 \exp\{-\tfrac g2(a^4+b^4)-3ga^2b^2+2g(a^2+b^2)\}\,da\,db.
 \tag{QCA4}
\]
With \(B_z=(a_z^2-b_z^2)/2\), the inherited identity is
\[
 Y_z=\Pi_N B_z,\qquad T_{uv}=\Pi_N(B_uB_v),\qquad
 T_{uv}-Y_uY_v=\operatorname{Cov}_{\Pi_N}(B_u,B_v).
 \tag{QCA5}
\]
Only the new parity decomposition of this measure is analyzed below.
The earlier replica rotation and current-moment estimates are not
reproved.

## 3. Every fixed parity sector is associated

For \(n\ge1\), \(p\in\{0,1\}\), and \(z>0\), define
\[
 f_{n,p}(z)=
 \sum_{\substack{0\le k\le n\\k\equiv p\ (2)}}\binom nk z^k.
 \tag{QCA6}
\]
Both polynomials are strictly positive on \(z>0\).
The homogeneous edge polynomial is
\[
 F_{n,p}(A,B)=B^nf_{n,p}(A/B)
   =\sum_{k\equiv p}\binom nk A^kB^{n-k}.
 \tag{QCA7}
\]

Let \(p_e=j_e\bmod2\), and let \(\mathcal P_N\) be the set of edge
parities with \(\partial p=\{x,y\}\), on the occupied support of N.
Given \(p\in\mathcal P_N\), the allowed counts on different edges have
no further parity constraint. Summing them in QCA3 gives the exact
amplitude density
\[
 \Pi_N^p(da\,db)\ \propto\
 a_xa_y\prod_z\widetilde\rho_g^+(da_z\,db_z)
 \prod_{e=zw}F_{N_e,p_e}(a_za_w,b_zb_w).
 \tag{QCA8}
\]
This is the conditional amplitude law given the complete rotated
edge-parity pattern. It is not the original-current parity history
used in QEC.

**Proposition 1 (association within a parity sector).**
For every graph, N, and admissible p, the law QCA8 is associated in
the order in which every a increases and every b decreases.
In particular,
\[
 \operatorname{Cov}_{\Pi_N^p}(B_u,B_v)\ge0.
 \tag{QCA9}
\]

*Proof.* Introduce increasing coordinates
\[
 \alpha_z=\log a_z,\qquad \gamma_z=-\log b_z.
\]
The logarithm of the one-site density, including the Jacobian, is
\[
 -\tfrac g2(e^{4\alpha}+e^{-4\gamma})
 -3ge^{2\alpha-2\gamma}
 +2g(e^{2\alpha}+e^{-2\gamma})+\alpha-\gamma.
\]
Its only mixed derivative is
\(12ge^{2\alpha-2\gamma}>0\).
The source factor contributes the linear term \(\alpha_x+\alpha_y\).

For an edge e=zw, put
\(t_e=\alpha_z+\gamma_z+\alpha_w+\gamma_w\). Its logarithmic
contribution is
\[
 -N_e(\gamma_z+\gamma_w)+
      \log f_{N_e,p_e}(e^{t_e}).
 \tag{QCA10}
\]
The second derivative of the last function in t is the variance of
k under weights proportional to
\(\binom{N_e}k e^{kt}\mathbf1_{\{k\equiv p_e\}}\). It is
nonnegative. Since t is the sum of the four increasing coordinates,
every mixed derivative of QCA10 is nonnegative. The full positive
density therefore satisfies the FKG lattice inequality.

For completeness, restrict the log coordinates to a compact
rectangle and discretize each coordinate. The pointwise lattice
inequality gives association by the finite FKG theorem. Pass from
the lattice to the continuous rectangle and then exhaust the
coordinate space. Fixed N contributes only a finite-degree
polynomial to the amplitude density, so quartic tails give every
moment required for this passage. The observable
\(B_z=(e^{2\alpha_z}-e^{-2\gamma_z})/2\) is increasing in both
coordinates. Truncating it by increasing bounded clipping functions
and then using its finite second moment proves QCA9. \(\square\)

The same argument permits arbitrary finite real one-site tilts
\(\sum_z t_zB_z\): their logarithms are sums of one-coordinate
functions, and quartic integrability remains valid. This observation
does not assert a spatial decay rate.

### 3.1 The exact remaining parity covariance

Let \(\pi_N\) be the parity marginal of \(\Pi_N\), and set
\[
 b_z(p)=\Pi_N^p B_z,\qquad
 C_{uv}(p)=\operatorname{Cov}_{\Pi_N^p}(B_u,B_v)\ge0.
\]
The total covariance identity now gives
\[
 \boxed{
 T_{uv}-Y_uY_v
 =\sum_{p\in\mathcal P_N}\pi_N(p)C_{uv}(p)
       +\operatorname{Cov}_{\pi_N}(b_u(p),b_v(p)).
 }
 \tag{QCA11}
\]
Consequently
\[
 (Y_uY_v-T_{uv})_+
 \le
 \big[-\operatorname{Cov}_{\pi_N}(b_u,b_v)\big]_+.
 \tag{QCA12}
\]
The second term can also be written exactly as
\[
 \frac12\sum_{p,p'}\pi_N(p)\pi_N(p')
       [b_u(p)-b_u(p')][b_v(p)-b_v(p')].
 \tag{QCA13}
\]
Thus a proof of nonnegative covariance for the parity-sector means
would suffice. Conditional association alone does not prove it:
mixtures of associated laws need not be associated.

## 4. Odd multiplicities give an ordered parity switch

Write \(E_n=f_{n,0}\), \(O_n=f_{n,1}\). The binomial identity gives
\[
 E_n(z)=\frac{(1+z)^n+(1-z)^n}{2},\qquad
 O_n(z)=\frac{(1+z)^n-(1-z)^n}{2}.
 \tag{QCA14}
\]

**Lemma 2.** If n is odd, then \(O_n(z)/E_n(z)\) is increasing on
\((0,\infty)\).

*Proof.* Put
\[
 q(z)=\left(\frac{1-z}{1+z}\right)^n,\qquad
 \frac{O_n(z)}{E_n(z)}=\frac{1-q(z)}{1+q(z)}.
\]
For odd n,
\[
 q'(z)=
 -\frac{2n}{(1+z)^2}
       \left(\frac{1-z}{1+z}\right)^{n-1}\le0,
 \qquad -1<q(z)<1.
 \tag{QCA15}
\]
The asserted monotonicity follows. \(\square\)

Equivalently, when n is odd,
\(F_{n,1}/F_{n,0}\) is increasing in all competitive log
coordinates of its two endpoint amplitudes.
The fixed-parity factors satisfy the lattice inequality by
Proposition 1. The binary factor
\[
 (\alpha_z,\gamma_z,\alpha_w,\gamma_w,\theta)
 \longmapsto
 F_{n,\theta}(a_za_w,b_zb_w),\qquad \theta\in\{0,1\},
 \tag{QCA16}
\]
therefore satisfies the joint lattice inequality, with
\(0<1\) for \(\theta\).

The odd-multiplicity hypothesis is substantive for this construction.
For even n, \(q(z)\) decreases until z=1 and then increases. Hence
\(O_n/E_n\) increases and then decreases; it is not globally monotone.
For example,
\[
 \frac{O_2(z)}{E_2(z)}=\frac{2z}{1+z^2}.
 \tag{QCA17}
\]
Thus simply adjoining an ordered parity bit on an even-multiplicity
edge does not give QCA16. This is a failure of that sufficient
lattice construction, not a counterexample to QCA5 being
nonnegative after the complete parity sum.

## 5. Association on cactus support with odd cycle multiplicities

A finite connected graph is a cactus if each edge belongs to at most
one simple cycle. Its cycles may share articulation vertices.
Every remaining edge is a bridge.

**Theorem 3 (cyclic coefficient inequality).**
Suppose the occupied component of N containing x,y is a cactus and
every edge lying on one of its cycles has odd \(N_e\).
There is no restriction on the positive multiplicity of its bridges.
Then
\[
 \boxed{\quad
 T_{uv}(N)\ge Y_u(N)Y_v(N),
 \qquad W_0(N)W_{uv}(N)\ge W_u(N)W_v(N).
 \quad}
 \tag{QCA18}
\]
More generally, within that component the amplitude measure is
associated in the competitive order, including after arbitrary finite
real one-site tilts in B.

*Proof.* First suppose u,v are in the source component.
For any admissible parity p, the mod-two difference
\(p\mathbin{\triangle}(N\bmod2)\) has no sources.
Every even subgraph of a cactus is a union of its edge-disjoint
cycles: removing the leaves of the block-cut tree, a leaf cycle
can contribute either all its edges or none, and a bridge cannot
belong to an even subgraph. This also proves uniqueness of that
cycle decomposition.

Accordingly, each bridge has fixed parity \(p_e=N_e\bmod2\).
On each cycle C the baseline parities are all one by hypothesis,
so every admissible p has one common bit
\[
 p_e=\theta_C\quad(e\in C),\qquad \theta_C\in\{0,1\}.
 \tag{QCA19}
\]
These cycle bits vary independently as a set of allowed
configurations. This is a statement about the support of the
parity law, not independence under its probability weights.

Sum counts within each parity as in QCA8 and retain the cycle bits.
The resulting joint density is
\[
 a_xa_y\prod_z\widetilde\rho_g^+(da_z\,db_z)
 \prod_{\text{bridges }e=zw}
      F_{N_e,N_e\bmod2}(a_za_w,b_zb_w)
 \prod_{\text{cycles }C}\prod_{e=zw\in C}
      F_{N_e,\theta_C}(a_za_w,b_zb_w).
 \tag{QCA20}
\]
It is a positive density on the product lattice of the amplitude
log coordinates and one binary coordinate per cycle.
Every fixed-parity bridge factor satisfies the lattice condition
by Proposition 1. Every variable-parity cycle factor satisfies it
by Lemma 2. The site densities and source factor satisfy it too.
Their product therefore satisfies the lattice condition.

The finite-lattice approximation and moment passage used in
Proposition 1 proves association of QCA20. Since \(B_u,B_v\) are
increasing, their covariance is nonnegative. Marginalizing the cycle
bits gives the original amplitude marginal of \(\Pi_N\), so QCA5
proves QCA18. One-site B tilts preserve the same lattice condition.

Finally, if u or v is outside the source component, its splitting
weight \(W_u\) or \(W_v\) vanishes by source parity and connectivity,
while \(T_{uv}\ge0\). Thus QCA18 also holds in that case. Other
occupied components need not satisfy the cactus hypothesis.
\(\square\)

The theorem allows arbitrarily many cycles, arbitrary cycle lengths,
and arbitrary odd multiplicities on their edges. No maximum degree
or smallness condition on g is needed for this finite-current
inequality. It includes the forest case and supplies a new cyclic
class. It does not prove that this class has high probability in the
critical total-current measure.

## 6. Exact theta-graph covariance and the absence of pointwise decay

The theta graph that obstructed the elementary support-lattice proof
in QSC does not itself violate QCA18. Its covariance can be computed
exactly.

Let the source component of N consist of three internally
vertex-disjoint paths \(P_1,P_2,P_3\) from x to y. Put \(N_e=1\)
on every edge of those paths and zero on all other edges incident to
the component. Choose u,v among its interior vertices. Write
\[
 m_2=\int t^2\rho_g(dt),\qquad m_4=\int t^4\rho_g(dt),
\]
\[
 q_0=\widetilde M_{2,2}=\frac{m_4-m_2^2}{2},\qquad
 q_1=\widetilde M_{4,0}=\frac{m_4+3m_2^2}{2}.
 \tag{QCA21}
\]
Here \(\widetilde M_{r,s}=\int a^rb^s\,d\widetilde\rho_g^+\).
The displayed identities follow directly from the two-replica
rotation. The actual nondegenerate quartic prior gives
\[
 q_1>q_0>0,\qquad q_1-q_0=2m_2^2.
 \tag{QCA22}
\]

Parity makes the red count constant along each path. At x and y,
an odd number of paths must be red. Thus there are four parity
patterns: each of the three single-red-path patterns, and the
all-red pattern. Every interior vertex contributes
\(\widetilde M_{2,0}=\widetilde M_{0,2}=m_2\), independently of
its path color. The two source vertices contribute \(q_0^2\)
in each single-red pattern and \(q_1^2\) in the all-red pattern.
After cancelling the common interior factor, the exact probabilities
are
\[
 \Pr(\text{only }P_i\text{ red})=\frac{q_0^2}{3q_0^2+q_1^2},
 \qquad
 \Pr(\text{all red})=\frac{q_1^2}{3q_0^2+q_1^2}.
 \tag{QCA23}
\]

At an interior vertex, conditional on its path color, amplitudes
have density proportional to \(a^2\,d\widetilde\rho_g^+\) when
red and \(b^2\,d\widetilde\rho_g^+\) when blue. Hence
\[
 E[B_z\mid\text{red}]
 =\frac{q_1-q_0}{2m_2}=m_2,\qquad
 E[B_z\mid\text{blue}]=-m_2.
 \tag{QCA24}
\]
Given the path colors, amplitudes at distinct vertices are independent.

Put
\[
 r_g=\frac{q_1^2-q_0^2}{q_1^2+3q_0^2}\in(0,1).
 \tag{QCA25}
\]
Equations QCA23--QCA24 give, for every interior z,
\[
 Y_z=m_2r_g.
\]
For distinct interior u,v they give
\[
 T_{uv}=
 \begin{cases}
  m_2^2r_g,&u,v\text{ on different paths},\\
  m_2^2,&u,v\text{ on the same path}.
 \end{cases}
 \tag{QCA26}
\]
In particular,
\[
 \boxed{
 T_{uv}-Y_uY_v=
 \begin{cases}
  m_2^2r_g(1-r_g)>0,&u,v\text{ on different paths},\\
  m_2^2(1-r_g^2)>0,&u,v\text{ on the same path}.
 \end{cases}}
 \tag{QCA27}
\]

These formulas are unchanged by subdividing any path.
For a concrete nearest-neighbor embedding, take
\(x=(0,0,0)\), \(y=(L,0,0)\), and the three paths along
the x-axis and along the parallel lines at offsets \((0,1,0)\)
and \((0,0,1)\), with one edge joining each offset line to x
and to y. Extra ambient lattice edges have count zero.
Choose u on the second path near x-coordinate \(L/3\) and v
on the third near \(2L/3\). Their separation tends to infinity,
while every current degree is at most three and QCA27 is a fixed
positive constant depending only on g.

Consequently no bound
\[
 |T_{uv}(N)-Y_u(N)Y_v(N)|
       \le C_g\,\epsilon(|u-v|),\qquad \epsilon(R)\longrightarrow0,
 \tag{QCA28}
\]
can hold for all actual finite-volume total currents of uniformly
bounded degree. Each displayed N has strictly positive weight at
the actual positive critical coupling in a finite box containing it.

This does not contradict QSC's bridge-distance contraction: these
theta components have no separating bridges. Nor does it obstruct
an averaged covariance estimate. The defect is positive, and the
probability of these long exact configurations is not bounded below.
No positive-probability infinite-volume event fixing every remote
current to zero is used.

## 7. A smaller geometric error in the averaged upper bound

Let \(\mathbb P=\mathsf P^{xy}\otimes\mathsf P^0\), with total-current
law \(\mu_0\), as in QSC. Write
\[
 a_z=\frac{G(x,z)G(z,y)}{G(x,y)},\qquad
 \mathcal K_{uv}=G(u,v)^2+
 \frac{G(u,v)}{G(x,y)}
       [G(x,u)G(v,y)+G(x,v)G(u,y)].
\]
Let \(\mathcal B_{xy;u,v}\) be the event that all four vertices
are in the source component, no unit-current bridge separates u,v,
and neither of the following favorable cases holds:

* the source component is a cactus with odd multiplicity on every
  cycle edge;
* the source component is a unit-current theta graph of Section 6.

Outside this event, QSC's unit-bridge factorization or QCA18/QCA27
gives \(Y_uY_v\le T_{uv}\); if a marked site is outside the source
component, the left side is zero. QSC's unchanged moment bound
\(E(Y_uY_v)^p\le C_p\min(a_u,a_v)\), followed by Hölder, proves
\[
 \boxed{
 E_{\mu_0}Y_uY_v
 \le \mathcal K_{uv}
   +C_p^{1/p}\min(a_u,a_v)^{1/p}
       \mu_0(\mathcal B_{xy;u,v})^{1-1/p},\qquad p>1.
 }
 \tag{QCA29}
\]
This replaces the earlier all-double-connection error by an error
excluding the newly paid cyclic classes.

A sharper algebraic version follows directly from QCA11:
\[
 E_{\mu_0}Y_uY_v
 \le \mathcal K_{uv}+
 E_{\mu_0}
  \big[-\operatorname{Cov}_{\pi_N}(b_u,b_v)\big]_+.
 \tag{QCA30}
\]
It asks only for the unfavorable parity-mixture covariance, not the
absolute covariance, which QCA27 shows need not decay pointwise.

These are finite-volume estimates. Passing a global support-class
event through an infinite-volume local weak limit is not assumed.
A volume-uniform averaged bound for the last error would be useful
for QSC's annular density mixture, but no critical estimate making
it small after magnetic normalization is proved here.

## 8. Remaining question and sources

The amplitude layer within each fixed rotated parity sector is now
paid on arbitrary graphs. The unresolved layer is the probability
law of those parity sectors and the covariance of their conditional
B-means. Overlapping cycles do not provide the independent ordered
cycle coordinates of QCA19, and even total multiplicities do not
provide Lemma 2's monotone parity switch.

The exact theta calculation is a useful distinction: a nonlattice
parity support can still give the favorable coefficient inequality,
while its absolute covariance remains macroscopic under subdivision.
Thus a proof directed at the unfavorable signed parity covariance
can be strictly more relevant than a pointwise decorrelation theorem.

The inherited current construction and fixed-N replica identity are
QSC and [AQS](augmented-quartic-splitting.md).
The correlation-kernel and moment inputs in QCA29--QCA30 retain
their stated assumptions there.
The lattice implication used above is the finite FKG theorem,
[Fortuin--Kasteleyn--Ginibre, *Correlation Inequalities on Some
Partially Ordered Sets*, CMP 22 (1971), Proposition 1](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf);
the new densities' lattice hypotheses and their continuous passage
are verified explicitly.

The GPPS [quartic paper](https://arxiv.org/html/2211.00319v2),
Appendix B.2, transfers a boundary-field Ginibre inequality through
Griffiths--Simon approximation. It is not used as a coefficientwise
association statement after fixing N. Similarly,
[Tokushige's graphical Ginibre proof](https://link.springer.com/article/10.1007/s10955-024-03378-6)
concerns XY currents; no quartic fixed-N conclusion is imported from
it. No literature classification of QCA18 is claimed.

