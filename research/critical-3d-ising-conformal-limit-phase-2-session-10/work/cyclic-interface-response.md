# Cyclic interfaces: exact positive gain, a many-bond obstruction, and the source-scale remainder

Date: 2026-10-28 (America/Los_Angeles). Sixth exploration batch, frozen baseline
`ising-model-cache/main@d544628bd040d602f735c20fbd9ace3ccf9d4d3a`.
The root `AGENTS.md` and this unit's `ENTRY.md` were read in full.
Other units were read-only. Status: author derivation, with one new
exact finite calculation; no independent-review or literature-novelty
claim.

**Seventh-batch continuation.**
[collective-response-flow.md](collective-response-flow.md) derives
the mixed-source coupling-curvature identity and applies it to the
actual reflection cut. Its aggregation gate is convex in a single
bond's binary-tilt coordinate, while the square-correlation loss is
concave there. Simultaneously changing disjoint bonds introduces a
four-spin response channel of indefinite sign; a homogeneous cycle
at the exact critical coupling makes that channel strictly negative.
The collective response cannot be replaced by an unproved sum of
single-edge positive curvature terms.

## 1. Results and the boundary they establish

Write `V=mu X^2` and `D=-kappa_4(X)` for a finite nonnegative spin
source in a free, zero-field, pair-ferromagnetic Ising model. Source
coefficients stay fixed when edges are added.

1. Adding a bond **inside an already connected graph** has the exact
   positive decomposition

   \[
   D_+-D_-=\alpha\ell+3(V_+-V_-)^2,
   \qquad \ell\ge0.
   \tag{CI1}
   \]

   The response `ell` is an explicit six-spin moment expression, with
   products of at most three ordinary moments. Its sign is the
   infinitesimal form of inherited Ursell monotonicity [CJN]. This
   gives a positive, same-source ledger for arbitrary cyclic
   interfaces, with the intermediate graph laws retained.

2. If two independent interacting blocks are joined by **two physical
   bonds**, a loop term occurs in the exact formula. It can be paid
   completely, giving the stronger interface inequality

   \[
   \boxed{D_{A\cup B}\ge D_A+D_B+3\big(V_{A\cup B}-V_A-V_B\big)^2.}
   \tag{CI2}
   \]

   With distinct ports and internally connected blocks, the joined
   graph contains a genuine cycle. Section 3 displays an exact
   nonnegative decomposition of the loop remainder. This is not the
   old single-bridge formula applied without its independence
   hypothesis.

3. CI2 has no count-independent extension to arbitrary interfaces.
   A homogeneous connected two-row ladder, joined from its two rows,
   gives both an analytic family and an exact rational finite witness.
   The interface retains a positive fraction of the joined model's
   actual source variance while the normalized fourth deficit tends
   to zero. The analytic family permits every retained bond to equal
   the original `beta_c`; it is still a different graph and source
   geometry from the full critical cubic-lattice problem.

4. On the prescribed original three-dimensional source, the explicit
   quadratic gains from any sequence of individual microscopic bonds
   sum to at most `6 t_c M_R^2=o(B_R)`. For two-bond joins, the bound is
   `12 t_c M_R^2=o(B_R)`. Consequently the new finite positive formula
   identifies, but does not lower-bound, the collective response
   `sum alpha_e ell_e` that would have to carry a scale-independent
   gain. This conclusion keeps the actual infinite-state source
   normalization; no variance is restored by rescaling a pruned graph.

The new session-3 current-deletion and pin results were read at the
frozen baseline. Their precise relation to these statements is in
Section 7. They do not already provide the missing bounded-interface
or fixed-time original-component floor.

## 2. One bond on an arbitrary graph: the positive cyclic ledger

### 2.1. Setup and inherited signs

Let `mu` be a finite zero-field pair-Ising law with nonnegative
couplings, and let

\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\qquad
v=\mu X^2,\quad D=3v^2-\mu X^4.
\tag{CI3}
\]

For a vertex `x`, and a pair of distinct vertices `u,v`, write

\[
\begin{aligned}
c_x&=\mu(\sigma_xX),\\
d_x&=-\kappa_4(\sigma_x,X,X,X)
       =3vc_x-\mu(\sigma_xX^3),\\
Y&=\sigma_u\sigma_v,\quad g=\mu Y,\\
h&=\operatorname{Cov}_\mu(Y,X^2),\\
\ell&=6v\operatorname{Cov}_\mu(Y,X^2)
                         -\operatorname{Cov}_\mu(Y,X^4).
\end{aligned}
\tag{CI4}
\]

Repeated source occurrences in `X^k` are retained. Ordinary spin
monomials can subsequently be reduced by `sigma_x^2=1`; cumulant
occurrences cannot first be discarded.

Let `r(s)=mu_s Y`, where `mu_s` is tilted by `exp(sX)`. Spin-flip
symmetry gives

\[
r'(0)=r'''(0)=0,\quad r''(0)=h,\quad r''''(0)=-\ell.
\tag{CI5}
\]

To check the last equality, differentiate
`mu(Y exp(sX))/mu exp(sX)` four times at zero. Its fourth derivative is

\[
\mu(YX^4)-6v\mu(YX^2)+(6v^2-\mu X^4)g.
\]

The following bounds all refer to the **same current graph**:

\[
\boxed{
\begin{gathered}
0\le h=2c_uc_v-D(u,v;X,X)\le2c_uc_v,\\
0\le\ell
   =4(c_ud_v+c_vd_u)-u_6(u,v,X,X,X,X)
   \le16v c_uc_v,\\
2c_x^3\le d_x\le2vc_x.
\end{gathered}}
\tag{CI6}
\]

Here `D(u,v;X,X)=-u_4(u,v,X,X)>=0`.
For the first line, GKS gives `h>=0`; the moment-cumulant identity and
the zero-field fourth-Ursell sign give the upper bound.
For the second line, increasing the coupling of `u,v`, including from
zero when the edge is absent, differentiates the source deficit as

\[
\partial_{J_{uv}}D=-\partial_s^4\mu_s(\sigma_u\sigma_v)|_{s=0}
                 =\ell.
\tag{CI7}
\]

Thus `ell>=0` is an application of [CJN, Theorem 1], contracted with
the nonnegative source. This is inherited monotonicity, not a new
claim about the sign of positive-field fourth cumulants. The displayed
sixth-Ursell identity follows by differentiating
`r(s)=Cov_s(sigma_u,sigma_v)+mu_s sigma_u mu_s sigma_v` four times.
The zero-field sign `u_6>=0` and the Lebowitz bound `d_x<=2vc_x`
give its stated upper bound.

For completeness, the lower bound on `d_x` is ordinary GHS in the
positive field induced by the pin `sigma_x=+`. Indeed binary
conditioning and spin-flip symmetry give

\[
\kappa_{3,\mu(\cdot\mid\sigma_x=+)}(X,X,X)
=-d_x+2c_x^3\le0.
\tag{CI8}
\]

This remains true when `x` has positive source weight: its pinned
constant disappears from cumulants of order at least two. These
GHS/Lebowitz inputs are the ones already used in [FP] and [NG].

### 2.2. Exact finite addition

Increase the coupling of `u,v` by a finite `J>=0`, set

\[
\tau=\tanh J,\qquad
\alpha=\frac{\tau}{1+\tau g},
\qquad
\frac{d\mu_+}{d\mu}=\frac{1+\tau Y}{1+\tau g}.
\tag{CI9}
\]

No separation assumption is needed; the old graph can have arbitrary
cycles and can already contain this bond. If
`F(s)=log mu exp(sX)`, then exactly

\[
F_+(s)-F(s)=\log(1+\tau r(s))-\log(1+\tau g).
\tag{CI10}
\]

Twice and four times differentiating at zero, using CI5, yields

\[
\boxed{
\delta v=\alpha h,\qquad
\delta D=\alpha\ell+3\alpha^2h^2
         =\alpha\ell+3(\delta v)^2.}
\tag{CI11}
\]

Every quantity on the right is evaluated before adding this bond.
The two summands are separately nonnegative. In particular the
inequality `delta D>=3(delta v)^2` is a finite-increment consequence
of CJN plus the exact binary tilt; bare deficit monotonicity would
only say `delta D>=0`.

Add `m` bonds, one by one, to a fixed starting graph. Keep the same
coefficients `w` throughout, and attach a subscript `e` to the current
graph immediately before the `e`th addition. Then

\[
\boxed{
\begin{aligned}
D_{\rm final}-D_{\rm start}
 &=\sum_{e=1}^m\alpha_e\ell_e
                    +3\sum_{e=1}^m(\delta v_e)^2,\\
V_{\rm final}-V_{\rm start}&=\sum_{e=1}^m\delta v_e,\\
D_{\rm final}-D_{\rm start}
 &\ge\frac3m(V_{\rm final}-V_{\rm start})^2.
\end{aligned}}
\tag{CI12}
\]

The last line is Cauchy-Schwarz. The decomposition depends on the
chosen edge order, but its total is exact. It must not be replaced by
a sum of responses all evaluated in the final graph: no monotonicity
of the individual `ell_e` under unrelated edge additions is used or
proved here.

## 3. Two physical bonds between independent interacting blocks

### 3.1. The cyclic partition factor

Let `A,B` be disjoint finite zero-field ferromagnetic graphs, with
sources `X_A,X_B` carrying the original nonnegative coefficients.
Start from `mu_A tensor mu_B`. Choose ports `a_1,a_2` in `A` and
`b_1,b_2` in `B`, and add the bonds `(a_j,b_j)` with
`tau_j=tanh J_j`, `j=1,2`. Port repetitions within one block are
allowed; if both pairs are distinct and both blocks connect their
ports, the two bonds create a cycle.

Use the block versions of CI4 and set

\[
\begin{gathered}
g_A=\mu_A(\sigma_{a_1}\sigma_{a_2}),\quad
g_B=\mu_B(\sigma_{b_1}\sigma_{b_2}),\quad
p=\tau_1\tau_2,\quad Z=1+p g_Ag_B,\\
h_A=\operatorname{Cov}_A(\sigma_{a_1}\sigma_{a_2},X_A^2),\quad
\ell_A=-\left.\frac{d^4}{ds^4}
                 \mu_{A,s}(\sigma_{a_1}\sigma_{a_2})\right|_{s=0},
\end{gathered}
\tag{CI13}
\]

and similarly for `B`. If a pair of ports coincides, its product is
one and `h=ell=0`; this case does not require introducing a self-edge.
Let `p_j(s)=mu_(A,s) sigma_(a_j)`, `q_j(s)=mu_(B,s) sigma_(b_j)`,
and let `r_A(s),r_B(s)` be the respective port-pair expectations.
The exact partition factor is

\[
\begin{aligned}
L(s)&=1+\tau_1p_1(s)q_1(s)+\tau_2p_2(s)q_2(s)
                                      +p r_A(s)r_B(s),\\
F_{A\cup B}(s)&=F_A(s)+F_B(s)+\log L(s)-\log Z.
\end{aligned}
\tag{CI14}
\]

This follows by expanding the two physical factors
`(1+tau_1 sigma_(a_1)sigma_(b_1))(1+tau_2 sigma_(a_2)sigma_(b_2))`
under the independent block law. The denominator `Z` is the exact
zero-field loop normalization, not an omitted constant close to one.

For `z_j=c_(a_j)c_(b_j)`, differentiation gives

\[
\boxed{
\Delta:=V_{A\cup B}-V_A-V_B
=\frac{2(\tau_1z_1+\tau_2z_2)
                  +p(g_Bh_A+g_Ah_B)}{Z}\ge0.}
\tag{CI15}
\]

The fourth derivative of `p_jq_j` is
`-4(d_(a_j)c_(b_j)+c_(a_j)d_(b_j))`. The fourth derivative of
`r_A r_B` is `-g_B ell_A-g_A ell_B+6h_Ah_B`. Hence

\[
\boxed{
D_{A\cup B}-D_A-D_B=3\Delta^2+\frac{\mathcal R}{Z},}
\tag{CI16}
\]

where exactly

\[
\mathcal R=
4\sum_{j=1}^2\tau_j
 (d_{a_j}c_{b_j}+c_{a_j}d_{b_j})
+p(g_B\ell_A+g_A\ell_B-6h_Ah_B).
\tag{CI17}
\]

The last product is the genuine adverse loop term. Treating the second
bond as though the blocks were still independent would omit it and
would also use the wrong normalization.

### 3.2. A complete nonnegative payment of the loop

Define the nonnegative pinned cubic responses and pair deficits

\[
K_x=d_x-2c_x^3\ge0,\qquad
Q_A=2c_{a_1}c_{a_2}-h_A=D_A(a_1,a_2;X_A,X_A)\ge0,
\tag{CI18}
\]

with `Q_B` defined similarly. All signs follow from CI6--CI8 in the
respective independent block. There is the following exact
decomposition:

\[
\boxed{
\begin{aligned}
\mathcal R={}&p(g_B\ell_A+g_A\ell_B)\\
&+4\sum_{j=1}^2\tau_j(c_{b_j}K_{a_j}+c_{a_j}K_{b_j})\\
&+8\sum_{j=1}^2\tau_j z_j(c_{a_j}-c_{b_j})^2\\
&+12p(z_1-z_2)^2
  +4\tau_1(4-3\tau_2)z_1^2
  +4\tau_2(4-3\tau_1)z_2^2\\
&+6p(h_AQ_B+h_BQ_A+Q_AQ_B).
\end{aligned}}
\tag{CI19}
\]

Every displayed term is nonnegative for `0<=tau_j<1`.
Here is a direct verification, not a new sign assumption.
Substituting `d_x=K_x+2c_x^3` into CI17 gives the first pinned terms
plus `8 sum tau_j z_j(c_(a_j)^2+c_(b_j)^2)`. Split the latter into
`8 sum tau_j z_j(c_(a_j)-c_(b_j))^2+16 sum tau_j z_j^2`.
Next,

\[
4c_{a_1}c_{a_2}c_{b_1}c_{b_2}-h_Ah_B
=h_AQ_B+h_BQ_A+Q_AQ_B.
\tag{CI20}
\]

The remaining quadratic expression is

\[
\begin{aligned}
16\tau_1z_1^2+16\tau_2z_2^2-24p z_1z_2
={}&12p(z_1-z_2)^2\\
&+4\tau_1(4-3\tau_2)z_1^2
 +4\tau_2(4-3\tau_1)z_2^2.
\end{aligned}
\tag{CI21}
\]

Equations CI20--CI21 prove CI19. Together with CI16 they prove CI2.
The result permits arbitrary internally interacting blocks and
arbitrary nonnegative source weights. It neither assumes Gaussian
block sources nor replaces their pin responses by the block Binder
ratio.

### 3.3. A cyclic merge certificate with fixed source normalization

Suppose a finite physical subgraph is constructed by binary joins of
disjoint components, using at most two actual bonds at each join.
Internal leaf graphs are arbitrary zero-field ferromagnets. Applying
CI16--CI19 at each join gives

\[
D_{\widehat H}\ge\sum_aD_{H_a}+3\sum_{j\in\mathrm{joins}}\Delta_j^2,
\qquad
V_{\widehat H}=\sum_aV_{H_a}+\sum_j\Delta_j.
\tag{CI22}
\]

This permits cycles generated at every two-bond join. Restoring other
physical nonnegative couplings gives `D_H>=D_(Hhat)` by inherited CJN.
In the full graph's source units the certificate is therefore

\[
\frac{D_H}{V_H^2}\ge
\sum_a\frac{D_{H_a}}{V_H^2}
+3\sum_j\left(\frac{\Delta_j}{V_H}\right)^2.
\tag{CI23}
\]

The denominator is `V_H`, never a renormalized leaf variance. This
extends [NG, NG12--NG13] from one-bond joins. It does not assert that
an arbitrary cubic-lattice graph admits such a construction retaining
its full source variance.

## 4. Why a many-bond interface needs a complexity or collective term

### 4.1. A connected homogeneous ladder family

Let `A_n,B_n` be two free chains of length `n`. All their bonds have
the same `t=tanh beta`, with fixed `0<t<1/2`. Add the `n` nearest-
neighbor rungs to form the `2 by n` ladder `H_n`. This is a connected
cubic-lattice subgraph with `n-1` independent cycles. Use the same
raw source `S_n=sum_(x in H_n) sigma_x` before and after the join.

Let `V_n,D_n` denote its variance and fourth deficit in the ladder,
and `V_n^0,D_n^0` those in the two separate chains. By GKS, the
within-row correlations do not decrease, while each rung correlation
in the ladder is at least `t`. Thus

\[
V_n-V_n^0\ge2nt.
\tag{CI24}
\]

For any graph of maximum degree three, the elementary high-temperature
path bound gives

\[
\sum_yG(x,y)\le C_t:=1+\frac{3t}{1-2t}.
\tag{CI25}
\]

Indeed a source-parity subgraph contains a simple path between its
two source vertices. Removing that path leaves an even subgraph;
summing it by the full even partition function bounds `G(x,y)` by
the sum of `t^(path length)` over simple paths. There are at most
`3 times 2^(k-1)` such paths of length `k>=1` from a given vertex.
This proves CI25 directly and gives

\[
2n\le V_n\le2n C_t,
\qquad
\frac{V_n-V_n^0}{V_n}\ge\frac{t}{C_t}>0.
\tag{CI26}
\]

The normalized fourth deficit nevertheless satisfies

\[
\boxed{\quad\frac{D_n}{V_n^2}=O_t(n^{-1}),\qquad
0\le\frac{D_n-D_n^0}{V_n^2}=O_t(n^{-1}).\quad}
\tag{CI27}
\]

Here is a finite-matrix proof of the required `D_n=O_t(n)`. A column
state is `s=(a,b) in {+1,-1}^2`. With a complex field parameter `z`
near zero, put

\[
\begin{aligned}
u_z(a,b)&=\exp[\tfrac\beta2ab+\tfrac z2(a+b)],\\
T_z((a,b),(a',b'))
 &=\exp[\beta(aa'+bb')+\tfrac\beta2(ab+a'b')
                 +\tfrac z2(a+b+a'+b')].
\end{aligned}
\tag{CI28}
\]

Then `Z_n(z)=u_z^T T_z^(n-1) u_z` is exactly the ladder partition
function with field `z` at every site. The positive matrix `T_0` has
a simple Perron eigenvalue, with strict separation in modulus from
its other eigenvalues. On a sufficiently small complex disk this
eigenvalue `lambda(z)` and its projection are analytic, and the
remaining spectral part is uniformly exponentially smaller. The
boundary coefficient `a(z)=u_z^T P(z)u_z` is nonzero near zero because
`a(0)>0`. Consequently

\[
\log Z_n(z)=(n-1)\log\lambda(z)+\log a(z)+O_t(q^n),
\qquad q<1,
\tag{CI29}
\]

uniformly on a smaller disk. Cauchy's derivative estimate bounds the
fourth derivative of the error by `O_t(q^n)`. Thus the fourth source
cumulant is `O_t(n)`. Its negative is nonnegative by the zero-field
Ursell sign, and `D_n^0<=D_n` by CJN, proving CI27.

Divide every source coefficient by `sqrt(V_n)`, in **both** graphs.
Equations CI26--CI27 give a fixed positive variance gain with a
vanishing normalized nonlinear gain, in a connected model with
growing cyclic interface. In particular no fixed positive constant
`c`, independent of interface size, can make

\[
D_{\rm join}-D_{\rm cut}\ge c(V_{\rm join}-V_{\rm cut})^2
\tag{CI30}
\]

hold for all such interfaces.

This analytic construction also permits `beta=beta_c`: the inherited
certified bound [FL, FL9--FL10] gives `t_c<1/4<1/2`. No fitted
critical temperature is used. It is a statement about a narrow
subgraph with its own normalized source, **not** a counterexample to
the original three-dimensional source family or to the original
non-Gaussian scaling-limit question. Its role is to rule out a
general interface theorem based only on ferromagnetism, connectivity,
physical bond strength, and fractional variance gain.

### 4.2. One exact finite witness

The new [cyclic-interface-response.py](cyclic-interface-response.py)
computes the moments of the `2 by 32` ladder with `t=1/5`, and of
its two separate rows. It uses a four-state transfer recursion with
integer Boltzmann factors `5+sigma_x sigma_y`, followed by exact
`Fraction` arithmetic. The recurrence retains the first four powers
of the running spin sum: adding column sum `s` changes the `k`th
weighted moment by `sum_(j=0)^k binom(k,j) s^(k-j) M_j`.
These are exact partition sums; there is no sampling or floating-
point sign test.

The raw gap in CI2's proposed many-bond extension is exactly

\[
\begin{aligned}
&(D_{32}-D_{32}^0)-3(V_{32}-V_{32}^0)^2\\
&=-\frac{
10436213353384782944102952757255021434861336034655304174042597740365710387132462336
}{
5762925936749184923646106699281658623974788913102429432910867035388946533203125
}<0.
\end{aligned}
\tag{CI31}
\]

For readability, after dividing the source by `sqrt(V_32)`, the
values are approximately:

| Quantity in joined variance-one units | Value |
| --- | ---: |
| Cut variance | 0.7592708026416475 |
| Variance gain | 0.2407291973583525 |
| Cut fourth deficit | 0.03405189090491396 |
| Joined fourth deficit | 0.09161553790915085 |
| Fourth-deficit gain | 0.0575636470042369 |
| Three times squared variance gain | 0.1738516393823899 |
| Difference between the preceding two quantities | -0.116287992378153 |

All exact fractions, including the normalized quantities, are in
[cyclic-interface-response.json](cyclic-interface-response.json).
The script was run once for this new question and reported
`exact strict violation certified`. No unchanged checker was rerun.
The rational parameter `1/5` is not asserted to equal `t_c`; the
separate analytic family above covers `t=t_c`.

## 5. The original diffuse source: where the positive gain must live

Return to the prescribed fixed nonzero nonnegative smooth compact
profile in the infinite critical free state:

\[
w_{R,x}=\frac{f(x/R)}{\sqrt{\mu(\sum_y f(y/R)\sigma_y)^2}},
\quad X_R=\sum_xw_{R,x}\sigma_x,\quad \mu X_R^2=1,
\quad B_R=-\kappa_4(X_R).
\tag{CI32}
\]

Use the all-site supremum

\[
M_R=\sup_{x\in\mathbb Z^3}\mu(\sigma_xX_R),\quad
W_R=\sum_xw_{R,x},\quad
\eta_R=m_c(W_R\|w_R\|_\infty).
\tag{CI33}
\]

The inherited estimates [SN, SN47--SN48; NS, NS8; PE, PE12--PE13]
give

\[
M_RW_R\le C_f,\quad \eta_R\longrightarrow0,\quad
B_RW_R^2\ge\frac3{8\eta_R^2},\quad
\frac{M_R^2}{B_R}\le C_f\eta_R^2\longrightarrow0.
\tag{CI34}
\]

The supremum in CI33 is over all sites, including possible bond
endpoints outside the support of `f`. Its uniform convolution bound
is the one explicitly recorded in [NS, NS8]; no estimate limited to
source-supported sites is substituted here.

Take a finite free outer graph containing the source support, with
all its eventual bonds at most `beta_c`. Start from any deterministic
subgraph on the same vertices and add a finite list of missing
physical bonds once, or more generally increase each coupling by at
most `beta_c`. Intermediate laws remain zero-field ferromagnets, and
GKS bounds every intermediate `c_x` by the original infinite-state
value in CI33. By CI6 and CI11,

\[
0\le\delta v_e\le2t_c M_R^2,
\qquad \sum_e\delta v_e\le1.
\tag{CI35}
\]

It follows uniformly in the number of bonds and the outer graph that

\[
\boxed{
0\le3\sum_e(\delta v_e)^2\le6t_cM_R^2=o(B_R).
}
\tag{CI36}
\]

For a construction by disjoint-component two-bond joins, each total
join gain is at most `4t_c M_R^2`, by applying CI35 to its two
successive bonds. The variance increments telescope, so

\[
\boxed{
0\le3\sum_j\Delta_j^2\le12t_c M_R^2=o(B_R).
}
\tag{CI37}
\]

These bounds apply even when the components are large and without
requiring a particular adjacent-cube forest geometry. They concern
the explicit square terms, not the entire fourth-deficit gain and
not the leaf deficits in CI23. In particular they do not contradict
the positivity of CI19.

The other term in the exact edge ledger is

\[
\boxed{
\mathcal L_R:=\sum_e\alpha_e\ell_e
=D_{\rm final}-D_{\rm start}-3\sum_e(\delta v_e)^2\ge0.
}
\tag{CI38}
\]

CI36 says that if an edge restoration captures a nonnegligible
fraction of the original fourth deficit, its positive `mathcal L_R`
captures that same fraction up to `o(B_R)`. It does **not** prove an
absolute lower bound on `mathcal L_R`. For individual terms, CI6
also gives the useful finite upper bound

\[
0\le\alpha_e\ell_e\le16t_c M_R^2,
\tag{CI39}
\]

since every intermediate source variance is at most one. Hence a
bounded number of microscopic interaction responses is itself
negligible relative to `B_R`. A successful lower certificate must
retain an increasing, quantitatively correlated collection of these
responses, or use a different collective interface that has already
paid its normalization and source costs.

All statements are first finite-graph identities. At fixed `R`, free
outer-box exhaustion preserves their uniform bounds; the scale limit
comes last. No infinite edge-order limit, infinite current-component
law, or interchange of that law with `R->infinity` is required.

## 6. A concrete three-replica source cut

The surviving `ell` channel is not merely a formally named derivative.
From CI4,

\[
\ell=
6\mu(X^2)\mu(YX^2)-\mu(YX^4)
+\mu(Y)\mu(X^4)-6\mu(Y)\mu(X^2)^2\ge0.
\tag{CI40}
\]

Thus with three independent replicas of the **same current graph**,
an explicit affine expectation representing it is

\[
\ell=\mathbb E_{\mu^{\otimes3}}
\left[
6(X^{(1)})^2Y^{(2)}(X^{(2)})^2
-Y^{(1)}(X^{(1)})^4
+Y^{(1)}(X^{(2)})^4
-6Y^{(1)}(X^{(2)})^2(X^{(3)})^2
\right].
\tag{CI41}
\]

This is a target-valid three-replica inequality, contracted with a
specified nonnegative source. Expanding `X^k` retains all repeated
marks and ordinary parity reductions. The sign is inherited CJN;
the explicit lift and its role in CI11--CI38 are the present
interface application. The relation is not a new positive-field
fourth-cumulant sign.

There are two practical limitations. First, a relaxation must enforce
this cut on the correct intermediate graph law. All lower bounds on
`ell_e` cannot be evaluated under the final law without a further
comparison. Second, CI38 supplies no source-independent lower floor:
even exact retention of `mathcal L_R/B_R` could leave both quantities
vanishing. The full positive decomposition CI19 is not labeled a
three-copy affine observable; its factored channel products can have
higher moment degree.

## 7. Current source synchronization and changed-law scope

The following four session-3 files were read in full at the frozen
baseline. They guide what is and is not gained by the interface
formula.

- **[CD], current-deletion-flow.md**, blob
  `0ae5a0a09841b5935e54526a91f59498410af8b6`, CD26--CD38: after
  `N_R=ceil(W_R^2 eta_R)` genuine successive current-component
  deletions, the free-complement variance is small while the
  restricted source put back in the original law retains variance
  `1-o(1)`. The union has order-one fixed-field interaction-removal
  pressure, and an explicitly separate restricted-source pin
  experiment detects it. This is a growing union, not one original
  marked component. The supplied construction does not compress
  that interaction cost to boundedly many components or physical
  interface bonds. CI36--CI39 make no such compression either.

- **[CB], native-collision-bridge.md**, blob
  `84a54cddcdbe17bed5fad85e57677c14871147bd`, CB1--CB16: revealing
  the complete exterior odd-edge configuration of a cubic box
  produces area-order many actual interior odd sources, and the
  averaged inverse multi-point normalization costs exponentially
  in the area. Its CB19--CB22 short-port bounds keep the full
  conditional port hypothesis. Therefore CI2 cannot be applied to
  such a revealed box just because a marked path has two visible
  ports. The independent block laws, remaining sources, and actual
  interface used here must first be justified; the unmarked
  background components cannot be discarded.

- **[PC], pin-complement-scale.md**, blob
  `b97ed9c8972cbc72b98e83f78a745e52eafdd878`, PC1, PC21--PC32:
  the original independent pin path approximates the true
  complement interaction-pressure likelihood with explicitly paid
  error on horizons `T_R^3 M_R+T_R^2 mathfrak b_R ->0`. The source
  coefficients are unchanged, and the direct-source loss is paid
  separately. The theorem does not lower-bound the one-component
  pressure at fixed time. Our graph-restoration ledger likewise
  keeps the same coefficients and records every changed graph; no
  pin law or current law is silently substituted.

- **[SY], pin-synergy-scale.md**, blob
  `376d109eedcbc8479d034eca2ac64519590084f4`, SY20--SY39: the
  positive-pin fourth driver has a paid nonnegative damping budget,
  but its positive and negative parts both occur in the proven
  growing iid prefix. This excludes a global one-sign pin
  acceleration shortcut. CI7 and CI40 only use zero-field coupling
  monotonicity, so their nonnegative sign does not contradict or
  replace that signed positive-field driver.

None of these source readings was an independent audit, and no
inherited checker was repeated. The comparison identifies a useful
next target: obtain a lower estimate for a genuinely collective
zero-field response in CI38, or another interface response that
captures the original source variance and retains a nonlinear
surplus. The two-bond theorem supplies a finite positive building
block; the ladder family and CI36--CI39 specify why repeated finite
positivity alone does not furnish the required amplitude.

The original scale-uniform positive Binder floor, fixed pure-power normalization,
full-law uniqueness, OS reconstruction, and conformal obligations
remain unresolved.

### Publication source synchronization

At frozen `main@9d328408537c028a3687382f527a8eb20de97dbd`, the new
session-4 [two-channel-deletion.md](https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/two-channel-deletion.md)
(blob `2c4a81c6ee3b3a10f53f30d75dfbf14cd0034ec9`, DG4--DG30) supplies
a directly relevant collective sufficient certificate, with both cut
and source partition functions paid. Its actual induced-free-graph
quantity is `Gamma=[a^T(T^T G_C T)d-q tr(T^T G_C T G_D)]_+/(1+2b)`,
where `b=tr(T^T G_C T G_D)`, `0<=T<=J_cut`, and the two positive
source channels are sub-sources of the unchanged surviving source.
It lower-bounds free-deletion variance and interaction pressure; a
positive average under the unchanged original single-component
current law would imply fixed-time response. That average remains
unproved, and DG29--DG30 require internal free susceptibility of
order at least `R^3/chi_R` with positive current-law probability.
Thus this advances the collective finite-interface criterion beyond
CI's bounded-bond formula without supplying the missing scale-uniform
positive Binder floor. The same publication's formation-curvature
stopping law and whole-time response-site isolation do not localize
response to `O(W_R)` visits; its new thermal-source comparison is an
upper response bound. The current status and directly relevant
statements were read, including the complete DG hypothesis and
derivation. No previous proof or checker was rerun for this scope
comparison.

## Sources and exact adoption

- **[CJN]** F. Camia, J. Jiang, C. M. Newman,
  *Monotonicity of Ursell functions in the Ising model*,
  [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2),
  equations (4)--(6) and Theorem 1. The finite, zero-field,
  pair-ferromagnetic assumptions and repeated-mark convention were
  read in the preceding batches. The inherited theorem supplies
  CI7, the alternating signs in CI6, and monotonicity on restoring
  edges. No new reading or checking of the unchanged theorem was
  undertaken here.
- **[GHS/Lebowitz]** J. L. Lebowitz, *GHS and other inequalities*,
  Commun. Math. Phys. **35** (1974), 87--92,
  [primary PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf).
  The ordinary nonnegative-field mixed third-cumulant sign and
  zero-field fourth pairing bounds are inherited in the scope
  already recorded by [FP], [NG], and [SN].
- **[FP]** Own [field-removal-pin-certificate.md](field-removal-pin-certificate.md):
  the same zero-field pin/GHS relation used in CI8. No old local
  certificate is claimed anew.
- **[NG]** Own [nonlinear-scale-transfer.md](nonlinear-scale-transfer.md),
  NG2--NG13: exact single-bridge gain and its original merge-tree
  application. CI14--CI21 handle the new cyclic two-bond term;
  CI24--CI31 concern a connected cyclic obstruction.
- **[SN]** Own [six-neighbor-appell.md](six-neighbor-appell.md),
  SN47--SN48 and source list: original fixed-profile normalization,
  all-site source rows, and inherited relative error budgets.
- **[FL]** Session 1,
  [interface-boundary-02.md][FL], FL9--FL10; the inherited certified
  rational Watson-integral bound implies `t_c<1/4`. It was not
  recomputed here.
- **[PE]** Session 3, [pin-evolution.md][PE], PE12--PE13:
  original critical magnetization continuity and the quantitative
  Binder-relative estimate used in CI34.
- **[NS]** Session 3, [native-separator.md][NS], NS8: the uniform
  source-convolution supremum over all sites, not only source
  support.
- **[CD], [CB], [PC], [SY]** The four current session-3 manuscripts
  linked below, with the frozen blobs and adopted scope given in
  Section 7. Their current-component and pin experiments are not
  relabeled as the edge interpolation used here.

[FL]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/interface-boundary-02.md
[PE]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-evolution.md
[NS]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-separator.md
[CD]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/current-deletion-flow.md
[CB]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-collision-bridge.md
[PC]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-complement-scale.md
[SY]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-synergy-scale.md
