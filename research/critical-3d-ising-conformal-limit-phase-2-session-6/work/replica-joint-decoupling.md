# Joint replica white noise and conditioning on complete spin replicas

Date: 2026-10-28, America/Los_Angeles. Ninth exploration batch,
starting at main cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
The root guide and complete unit entry were reread by the research
lead. Other research units remain read-only. These are author
derivations, without independent review or a literature-priority
claim.

## 1. Result and original normalization

Let \(\sigma^{(1)},\ldots,\sigma^{(r)}\) be a fixed finite number
of independent copies of the prescribed critical nearest-neighbor
Ising free state. Keep the actual two-point function and cube sums
\[
 G(x)=E\sigma_0\sigma_x,\qquad
 \chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
 B_R=\sum_{|x|_\infty\le R}G(x)^2,\qquad
 Q_R=\frac{\chi_R^2}{R^3B_R}.
 \tag{RJ1}
\]
For every unordered replica pair \(e=\{a,b\}\), \(a<b\), define
\[
 \mathcal O_R^e(f)=
 \frac1{\sqrt{R^3B_R}}
 \sum_xf(x/R)\sigma_x^{(a)}\sigma_x^{(b)}.
 \tag{RJ2}
\]
These are actual products of the original spin replicas. No overlap
posterior or replacement spin measure is introduced.

Assume the original signal-collapse condition
\[
                         Q_R\longrightarrow0.
 \tag{RJ3}
\]
By session 1's SC8, this is equivalent to slow variation of \(B_R\).
The preceding RO theorem then selects a unit Gaussian white-noise
limit for each individual pair. The new statement is joint:
\[
 \boxed{
 (\mathcal O_R^e)_{e\in\binom{[r]}2}
 \ \Longrightarrow\
 (W^e)_{e\in\binom{[r]}2},
 \quad
 E W^e(f)W^{e'}(g)=
 {\bf1}_{\{e=e'\}}\int fg .}
 \tag{RJ4}
\]
Convergence holds in the finite product of
\(\mathcal S'(\mathbb R^3)\), along all real \(R\to\infty\),
and for every fixed mixed Schwartz moment. All the limiting
white noises are independent, including pairs that share a replica.
Their finite-lattice overlap fields are not asserted independent.

There is also a conditional, or quenched, consequence. Fix a finite
set of base replicas and consider any fixed collection of pairs,
each containing at least one additional independent replica.
Condition on the **complete spin configurations** of the base replicas.
For each bounded continuous function of the observed overlap fields,
its conditional expectation converges in \(L^2\) to its expectation
under the independent white-noise law. The same is true for every
fixed polynomial in Schwartz probes. Section 5 gives the precise
statement and proof by duplicating only the additional replicas.

In particular an overlap becomes asymptotically independent of
arbitrary bounded observables of either one of its full constituent
replicas, even when those observables vary with \(R\).
A further four-cycle operator argument proves simultaneous
factorization against products of arbitrary individually
\(L^2\)-bounded one-replica observables. Consequently all the
overlap white noises are jointly independent of all constituent
magnetic scaling fields along any subsequence on which those
magnetic fields actually converge with the stated moment bounds.
Section 7 proves this extension.

Neither statement asserts that conditioning on all complete
constituent replicas produces a constant conditional overlap law:
their configurations determine the overlap exactly. Nor is there
uniform independence from arbitrary nonseparable, scale-dependent
joint functions of those complete configurations.

## 2. A finite covariance-matrix cycle budget

The needed inputs from RO are the zero-field Ising Wick upper bound,
the actual sliding infrared estimate, the bubble growth comparison,
and the already proved one-pair white-noise theorem.
None is being re-proved as a new result.

Fix \(L<\infty\) and let \(D_R\) be the lattice cube
\(\{|x|_\infty\le LR\}\). Write
\[
 \mathbf G_R=(G(x-y))_{x,y\in D_R},\qquad
 A_R=(R^3B_R)^{-1/2}.
 \tag{RJ5}
\]
The matrix is positive semidefinite because it is a covariance
matrix. It has nonnegative entries. The row-sum bound gives
\(\|\mathbf G_R\|_{\rm op}\le\chi_{2LR}\).
RO11, summed on annuli outside radius \(R\), gives
\(\chi_{cR}\le C_c\chi_R\) for each fixed \(c\ge1\).
Similarly RO4 gives \(B_{cR}\le C_cB_R\). Therefore
\[
 \|\mathbf G_R\|_{\rm op}\le C_L\chi_R,\qquad
 \operatorname{tr}(\mathbf G_R^2)
 =\sum_{x,y\in D_R}G(x-y)^2
 \le C_LR^3B_R.
 \tag{RJ6}
\]
All fixed-factor comparisons include harmless integer rounding.

For every integer \(\ell\ge2\), positivity of the eigenvalues yields
\[
 \begin{split}
 A_R^\ell\operatorname{tr}(\mathbf G_R^\ell)
 &\le
 A_R^\ell\|\mathbf G_R\|_{\rm op}^{\ell-2}
                   \operatorname{tr}(\mathbf G_R^2)\\
 &\le C_{L,\ell}Q_R^{(\ell-2)/2}.
 \end{split}
 \tag{RJ7}
\]
For \(\ell=2\), the last factor is one. In coordinate form,
the left side is the normalized sum of the cycle weight
\[
 A_R^\ell
 \sum_{x_1,\ldots,x_\ell\in D_R}
 G(x_1-x_2)G(x_2-x_3)\cdots G(x_\ell-x_1).
 \tag{RJ8}
\]
Multiplying the summand by bounded nonnegative profiles at
the \(\ell\) vertices costs only their sup norms. Repeated
spatial sites remain in the sum. No pointwise scaling exponent,
angular covariance, or replacement kernel has been used.

Cauchy--Schwarz gives \(Q_R\le C\), so the same budgets are
uniformly finite even before imposing (RJ3).
The small parameter in the joint theorem is specifically
\(\sqrt{Q_R}\), rather than smallness of a magnetic Binder deficit.

## 3. Replica Wick diagrams give the upper bound

Take \(m\) overlap occurrences with labels
\(e_1,\ldots,e_m\in\binom{[r]}2\), and initially take their
profiles \(f_1,\ldots,f_m\) nonnegative, smooth and supported
in the fixed physical cube of radius \(L\). Independence of
the original replicas gives the exact expression
\[
 E\prod_{j=1}^m\mathcal O_R^{e_j}(f_j)
 =
 A_R^m\sum_{x_1,\ldots,x_m}
 \left(\prod_{j=1}^mf_j(x_j/R)\right)
 \prod_{a=1}^r
 E\prod_{\{j:a\in e_j\}}\sigma_{x_j}.
 \tag{RJ9}
\]
If some replica is incident to an odd number of occurrences,
its factor vanishes by spin-flip symmetry.
Otherwise every factor is nonnegative and obeys the original
Ising Wick upper bound, including repeated sites:
\[
 E\prod_{j\in I_a}\sigma_{x_j}
 \le
 \sum_{\pi_a\in\mathcal P_2(I_a)}
          \prod_{\{j,k\}\in\pi_a}G(x_j-x_k).
 \tag{RJ10}
\]
There are only finitely many pairing choices, depending on \(m,r\).

For a choice of all the \(\pi_a\)'s, construct a multigraph on
the occurrence labels \(1,\ldots,m\). Each pairing
\(\{j,k\}\in\pi_a\) supplies an edge of replica color \(a\).
Every occurrence has exactly two incident edges, of its two
different replica colors. There are no loops at an occurrence,
because a replica appears only once in its overlap label.
The multigraph is consequently a disjoint union of cycles:
parallel edges form cycles of length two, and all other
components have length at least three.

A two-cycle between \(j,k\) can occur only if
\(e_j=e_k\). Its exact spatial contribution is
\[
 C_R(f_j,f_k):=
 A_R^2\sum_{x,y}f_j(x/R)f_k(y/R)G(x-y)^2
 =E\mathcal O_R^{e_j}(f_j)\mathcal O_R^{e_j}(f_k).
 \tag{RJ11}
\]
Conversely, any pairing of occurrences within each identical
replica-pair label produces exactly one all-two-cycle diagram:
both constituent replica pairings pair the same two occurrences.
There is no additional multiplicity.

Let \(I_e=\{j:e_j=e\}\). Define the corresponding independent
Gaussian Wick polynomial
\[
 \mathcal W_R=
 \prod_e
 \left[
 \sum_{\pi_e\in\mathcal P_2(I_e)}
       \prod_{\{j,k\}\in\pi_e}C_R(f_j,f_k)
 \right],
 \tag{RJ12}
\]
where a bracket is zero if \(|I_e|\) is odd and is one if
\(I_e\) is empty. This is precisely the contribution of all
two-cycle diagrams in the upper bound.

Every remaining diagram has a cycle of length at least three.
Apply (RJ7) to those cycles and retain or bound each two-cycle
using (RJ11). The sums factor across components because their
occurrence variables are disjoint. Under \(Q_R\le1\), every
such term is \(O(\sqrt{Q_R})\); constants may depend on
the fixed occurrence count, support cube and profile norms.
Thus, for all sufficiently large \(R\) on branch (RJ3),
\[
 \boxed{
 0\le E\prod_{j=1}^m\mathcal O_R^{e_j}(f_j)
 \le \mathcal W_R+C_{m,L,\mathbf f}\sqrt{Q_R}.}
 \tag{RJ13}
\]
If a replica has odd incidence, the left side is exactly zero;
the formula remains valid. For arbitrary bounded \(Q_R\),
one can instead retain the finite sum of the individual
powers from (RJ7).

For example, the three different pairs
\(\{1,2\},\{2,3\},\{1,3\}\) have the actual triangle moment
\[
 E[\mathcal O_R^{12}(f)\mathcal O_R^{23}(g)
                         \mathcal O_R^{13}(h)]
 =
 A_R^3\sum_{x,y,z}f(x/R)g(y/R)h(z/R)
                         G(x-y)G(y-z)G(z-x),
 \tag{RJ14}
\]
bounded by \(C\sqrt{Q_R}\).
The algebraic sitewise identity among these three overlaps
therefore does not survive as a nonzero third moment under
their prescribed macroscopic normalization.

## 4. GKS supplies the matching lower bound

An upper Gaussian moment bound alone does not select the
joint law. The lower bound uses the original spin law.

Suppose every replica-pair multiplicity \(|I_e|\) is even.
For a fixed replica \(a\), partition its occurrences into
the incident replica-pair groups \(I_e\), \(a\in e\).
Repeated application of the second GKS inequality gives
\[
 E\prod_{\{j:a\in e_j\}}\sigma_{x_j}
 \ge
 \prod_{\{e:a\in e\}}
        E\prod_{j\in I_e}\sigma_{x_j}.
 \tag{RJ15}
\]
Every factor is nonnegative. The inequality permits
intersecting spatial lists and repeated marks, after the
usual cancellations of even spin powers. All groups have
even occurrence count, so none is forced to vanish by parity.

Multiply (RJ15) over replicas. Each group \(I_e\) appears
twice, once at each endpoint of its label. Summing with the
nonnegative profile weights factorizes over the different
replica-pair groups. Hence
\[
 \boxed{
 E\prod_{j=1}^m\mathcal O_R^{e_j}(f_j)
 \ge
 \prod_e E\prod_{j\in I_e}\mathcal O_R^{12}(f_j).}
 \tag{RJ16}
\]
The pair \(12\) on the right denotes a generic two-replica
law; different brackets are numerical expectations, not
an assertion of finite-scale independence.

The inherited one-pair RO theorem, under (RJ3), gives convergence
of every bracket in (RJ16) to its white-noise Wick moment.
It also gives
\[
 C_R(f,g)\longrightarrow\int f(x)g(x)\,dx.
 \tag{RJ17}
\]
Thus (RJ13) and (RJ16) squeeze the joint moment to the
independent white-noise value whenever every \(|I_e|\)
is even. If some \(|I_e|\) is odd, (RJ12) vanishes,
and (RJ13) squeezes the joint moment to zero.
This covers every occurrence pattern.

### 4.1 Signed profiles, Schwartz tails and the full law

For a compact smooth signed profile \(f\), choose a compact
smooth nonnegative bump \(\eta\) equal to one on its support
and \(c\ge\|f\|_\infty\). Then
\[
 f=f_+-f_-,\qquad f_\pm=(c\eta\pm f)/2\ge0.
 \tag{RJ18}
\]
Expanding a fixed mixed moment into finitely many such terms
extends the preceding result to arbitrary signed compact
smooth profiles. This is an explicit positive decomposition,
not an application of GKS to signed source coefficients.

RO8 and RO15 give, for every fixed \(p\) and sufficiently
large fixed \(M\),
\[
 \sup_R\|\mathcal O_R^e(f)\|_{L^p}
 \le C_{p,M}\,p_M(f),\qquad
 p_M(f)=\sup_x(1+|x|)^M|f(x)|.
 \tag{RJ19}
\]
This also follows for signed profiles by using their absolute
source in the moment bound. For a Schwartz \(f\), truncate
with a smooth cutoff at physical radius \(L\).
The remainder tends to zero in \(p_M\) as \(L\to\infty\).
Hölder and (RJ19) pay the difference of any fixed mixed
moment uniformly in \(R\). This proves convergence of all
mixed Schwartz moments.

Each pair family is already tight in \(\mathcal S'\) by RO.
A finite product of these tight families is tight. Every
finite linear combination of its probes has moments
converging to those of the indicated centered Gaussian
vector, whose law is moment-determinate. Therefore every
subsequential field law has these joint Gaussian probes.
They identify the independent white-noise product law.
This proves (RJ4) along all real \(R\); no special mesh or
subsequence has been chosen.

## 5. Quenched convergence relative to complete base replicas

Fix integers \(b\ge1\), \(s\ge1\).
Call replicas \(1,\ldots,b\) the base and
\(b+1,\ldots,b+s\) the additional replicas. Let
\(\mathcal E\) be a fixed collection of pair labels satisfying
\[
 e\cap\{b+1,\ldots,b+s\}\ne\varnothing
                         \quad(e\in\mathcal E).
 \tag{RJ20}
\]
Thus no observed pair has both endpoints in the base.
Pairs among additional replicas are allowed, as are pairs
sharing an additional replica. Denote the complete base
spin sigma-field by
\[
 \mathscr B=\sigma\{\sigma_x^{(a)}:
                         x\in\mathbb Z^3,\ 1\le a\le b\}.
\]
For a bounded continuous \(H\) on the finite product of
observed distribution fields, put
\[
 h_R=E[H((\mathcal O_R^e)_{e\in\mathcal E})\mid\mathscr B],
 \qquad h_\infty=E H((W^e)_{e\in\mathcal E}).
 \tag{RJ21}
\]
Then
\[
                         \boxed{\|h_R-h_\infty\|_2\to0.}
 \tag{RJ22}
\]
The same statement holds when \(H\) is any fixed polynomial
in finitely many Schwartz probes, despite being unbounded.

To prove this, introduce \(s\) further independent copies
and duplicate only the additional replicas. Each observed
pair \(e\) becomes a cloned pair \(\widetilde e\), keeping
its base endpoints and replacing its additional endpoints
by their clones. Conditional on \(\mathscr B\), the original
and cloned observed arrays are independent and identically
distributed. Therefore
\[
 E|h_R|^2=
 E\!\left[
 H((\mathcal O_R^e)_e)\,
 \overline{H((\mathcal O_R^{\widetilde e})_e)}
 \right].
 \tag{RJ23}
\]
Condition (RJ20) ensures that the original and cloned pair
label sets are disjoint. The joint theorem (RJ4), applied
to the fixed finite collection of all these replicas,
therefore makes their limiting arrays independent.
For bounded continuous \(H\), weak convergence in (RJ4)
gives
\[
 Eh_R\to h_\infty,\qquad E|h_R|^2\to|h_\infty|^2.
\]
For polynomial \(H\), the all-moment part of (RJ4) gives
these same limits. Expanding
\(E|h_R-h_\infty|^2\) proves (RJ22).

In particular, for fixed Schwartz profiles \(f_e\) and
real numbers \(t_e\),
\[
 \boxed{
 E\!\left[
 \exp\!\left(i\sum_{e\in\mathcal E}
                    t_e\mathcal O_R^e(f_e)\right)
 \,\middle|\,\mathscr B\right]
 \ \longrightarrow\
 \exp\!\left(-\tfrac12
                  \sum_{e\in\mathcal E}t_e^2\int f_e^2\right)
 \quad\text{in }L^2.}
 \tag{RJ24}
\]
Several probes on one pair are combined into a single profile;
this retains their within-pair covariance \(\int fg\).
The convergence is in mean square and hence in probability.
Almost-sure convergence of the conditional laws over all
real scales is not asserted.

### 5.1 Stable factorization and magnetic observables of the base

Let \(F_R\) be any \(\mathscr B\)-measurable random variable
with \(\sup_R\|F_R\|_2<\infty\). The conditional expectation
identity and Cauchy--Schwarz give
\[
 \left|
 E[F_RH((\mathcal O_R^e)_e)]-
 (EF_R)\,E H((W^e)_e)
 \right|
 \le\|F_R\|_2\|h_R-h_\infty\|_2\longrightarrow0.
 \tag{RJ25}
\]
This applies to all bounded base observables, including
scale-dependent functions of the entire base configurations.
It also applies to any fixed polynomial of variance-normalized
magnetic probes of the base whose \(L^2\) norm is uniformly
controlled by the original magnetic moment bounds.

Consequently, if some base magnetic fields have an actual
joint subsequential limit with their stated moment control,
the observed overlap fields converge jointly with them to
independent white noises, independent of that base limit.
This is a conditional statement about an already existing
base-field limit. It does not establish a magnetic full-sequence
limit, choose its normalization, or make that field Gaussian.

For \(b=s=1\), (RJ25) gives independence from observables
of either one constituent replica, by exchanging the roles
of the two replicas. It does not permit \(F_R\) to depend
simultaneously on both. In that case the conditional
independent-clone identity (RJ23) no longer applies in the
stated way. Section 7 obtains a different, simultaneous
factorization for products of one-replica observables by
an operator estimate; it does not change this conditioning
restriction.

## 6. Quantitative conditional covariance concentration

There is a finite original-model estimate behind the quadratic
part of this conditional theorem. Take one base replica
\(\sigma\) and one independent partner \(\sigma'\).
For compact bounded real profiles \(f,g\), write
\[
 K_R^\sigma(f,g)=
 E[\mathcal O_R^{12}(f)\mathcal O_R^{12}(g)\mid\sigma]
 =
 A_R^2\sum_{x,y}
 f(x/R)g(y/R)G(x-y)\sigma_x\sigma_y.
 \tag{RJ26}
\]
Its mean is the actual covariance \(C_R(f,g)\), and the
conditional mean of each overlap probe is zero.
The original zero-field four-point GKS/Lebowitz bounds give
\[
 0\le
 \operatorname{Cov}(\sigma_x\sigma_y,\sigma_z\sigma_w)
 \le
 G(x-z)G(y-w)+G(x-w)G(y-z).
 \tag{RJ27}
\]
Expand the variance of (RJ26), take absolute values of
the source coefficients, and bound their sup norms.
Each of the two resulting sums is
\(\operatorname{tr}(\mathbf G_R^4)\), with a sufficiently
large fixed source cube. Thus
\[
 \boxed{
 \operatorname{Var}K_R^\sigma(f,g)
 \le C_{L,f,g}A_R^4
                  \operatorname{tr}(\mathbf G_R^4)
 \le C_{L,f,g}Q_R.}
 \tag{RJ28}
\]
The estimate applies before assuming (RJ3).
In particular,
\[
 \left\|K_R^\sigma(f,g)-\int fg\right\|_2
 \le C_{L,f,g}\sqrt{Q_R}
       +\left|C_R(f,g)-\int fg\right|.
 \tag{RJ29}
\]
For pairs \(12,13\) sharing only their base replica,
conditional independence gives the exact identity
\[
 \begin{split}
 &\operatorname{Cov}\left(
 \mathcal O_R^{12}(f)\mathcal O_R^{12}(g),
 \mathcal O_R^{13}(h)\mathcal O_R^{13}(k)\right)\\
 &\qquad=
 \operatorname{Cov}\left(
 K_R^\sigma(f,g),K_R^\sigma(h,k)\right).
 \end{split}
 \tag{RJ30}
\]
Its absolute value is at most \(C Q_R\), by (RJ28).
These bounds retain a quantitative trace budget for
shared-replica fourth moments.

Concentration of conditional covariances by itself would
not prove (RJ22): a mixture of conditional non-Gaussian
laws can have a Gaussian marginal and the same covariance.
The full cycle-diagram and GKS squeeze is what supplies
the missing higher-order joint information here.

## 7. A four-cycle operator closes simultaneous magnetic independence

The individual quenched statement above is not by itself a
simultaneous independence theorem. The following additional
argument uses four distinct overlap pairs at once.

### 7.1 A centered overlap kernel has vanishing operator norm

Write \(\mu\) for the original full critical spin law, and
let \(H\) be a fixed bounded continuous function of a single
overlap distribution field. It may in particular depend on
finitely many Schwartz probes. Set
\[
 h=EH(W),\qquad
 k_R(s,t)=H(\mathcal O_R(s,t))-h,\qquad
 (K_Rv)(s)=\int k_R(s,t)v(t)\,\mu(dt).
 \tag{RJ31}
\]
The kernel is symmetric in its two spin-configuration inputs,
though it may be complex valued. It is Hilbert--Schmidt on
the complex Hilbert space \(L^2(\mu)\), since it is bounded.
Use the convention
\(\langle u,v\rangle=\int\overline u\,v\,d\mu\).
The adjoint kernel is \(\overline{k_R(t,s)}\), and
\[
 (K_RK_R^*)(s,u)=
 \int k_R(s,t)\overline{k_R(u,t)}\,\mu(dt).
\]
Squaring its Hilbert--Schmidt norm gives the exact trace formula
\[
 \begin{split}
 \operatorname{Tr}[(K_RK_R^*)^2]
 &=
 \int k_R(s_1,s_2)\overline{k_R(s_3,s_2)}
       k_R(s_3,s_4)\overline{k_R(s_1,s_4)}
                         \prod_{i=1}^4\mu(ds_i)\\
 &=E[k_{12}\overline{k_{32}}k_{34}\overline{k_{14}}].
 \end{split}
 \tag{RJ32}
\]
The integral is real and nonnegative by its operator
interpretation, even though its displayed integrand need
not be. Boundedness justifies Fubini.

The four unordered pair labels \(12,23,34,14\) are distinct.
By (RJ4), their overlap fields converge to four independent
white noises. Each limiting centered kernel factor has
mean zero. The expectation in (RJ32) therefore tends to zero.
If \(s_j(K_R)\) are the singular values, then
\[
 \boxed{
 \|K_R\|_{\rm op}^4
 \le\sum_j s_j(K_R)^4
 =\operatorname{Tr}[(K_RK_R^*)^2]\longrightarrow0.}
 \tag{RJ33}
\]
This uses the fourth Schatten norm, not a deduction from
the vanishing average of the kernel.

For any two possibly scale-dependent one-replica functions
\(F_R,G_R\in L^2(\mu)\), it follows that
\[
 \left|\int F_R(s)G_R(t)k_R(s,t)\,\mu(ds)\mu(dt)\right|
 =|\langle\overline{F_R},K_RG_R\rangle|
 \le\|K_R\|_{\rm op}\|F_R\|_2\|G_R\|_2.
 \tag{RJ34}
\]
Thus this factorization is uniform over individually bounded
\(L^2\) norms, although the test \(H\) defining the kernel is fixed.

### 7.2 Edge telescoping on the complete finite replica graph

Let \(\mathcal E\subseteq\binom{[r]}2\), with no base/additional
restriction now. For each \(e\in\mathcal E\), choose a fixed
bounded continuous overlap-field test \(H_e\), set
\(h_e=EH_e(W^e)\), and let \(K_{e,R}\) be its centered kernel
from (RJ31). Let \(F_{a,R}\) be any one-replica functions with
uniformly bounded \(L^2(\mu)\) norms.
Then
\[
 \boxed{
 E\!\left[\prod_{a=1}^rF_{a,R}(\sigma^{(a)})
                 \prod_{e\in\mathcal E}H_e(\mathcal O_R^e)\right]
 -
 \left(\prod_{a=1}^rEF_{a,R}\right)
 \left(\prod_{e\in\mathcal E}h_e\right)
 \longrightarrow0.}
 \tag{RJ35}
\]
Repeated tests on the same replica pair are first combined
into one bounded continuous \(H_e\). Thus \(\mathcal E\)
is a simple graph on replica labels.

To prove the assertion, order its edges and telescope
\(\prod_eH_e-\prod_eh_e\). Each term contains one centered
edge factor \(k_{e,R}\), some earlier actual edge factors,
and constants from the remaining edges. Fix its edge
\(e=\{a,b\}\) and condition on all replicas except \(a,b\).
Every other actual edge factor then either depends only on
\(\sigma^{(a)}\), only on \(\sigma^{(b)}\), or only on the
conditioned configurations. There is no second edge factor
depending on both endpoints.

The resulting endpoint integral is of the form in (RJ34).
Multiplication by the other endpoint edge factors increases
the endpoint \(L^2\) norms by at most their sup norms.
After taking absolute values, the remaining integral contains
the product of \(|F_{c,R}|\), \(c\ne a,b\), under their
independent replica laws. Its expectation is bounded by
\(\prod_{c\ne a,b}\|F_{c,R}\|_1\le
\prod_{c\ne a,b}\|F_{c,R}\|_2\).
Because \(|h_e|\le\|H_e\|_\infty\), summing the telescope
gives the explicit estimate
\[
 \begin{split}
 &\left|
 E\prod_aF_{a,R}\prod_eH_e(\mathcal O_R^e)
 -\prod_aEF_{a,R}\prod_eh_e
 \right|\\
 &\qquad\le
 \left(\prod_a\|F_{a,R}\|_2\right)
 \sum_{e\in\mathcal E}\|K_{e,R}\|_{\rm op}
                  \prod_{\substack{e'\in\mathcal E\\e'\ne e}}
                            \|H_{e'}\|_\infty.
 \end{split}
 \tag{RJ36}
\]
Every operator norm tends to zero by (RJ33). This proves
(RJ35) without a conditional independence assumption for
the finite-scale overlap array.

### 7.3 Joint fields and all mixed magnetic/overlap moments

Suppose \(\mathcal M_R^{(a)}\) is a distribution field
measurable from replica \(a\) alone. Along a common sequence
of real scales, suppose these fields converge to their
actual limits \(\mathcal M^{(a)}\). Their finite-scale
independence implies independence of the magnetic limits.
Apply (RJ35) with vertex characteristic functions of finitely
many magnetic probes and edge characteristic functions of
finitely many overlap probes. Tightness of all the marginal
fields and these joint characteristic functions give
\[
 \boxed{
 \left((\mathcal M_R^{(a)})_{a=1}^r,
                    (\mathcal O_R^e)_{e\in\mathcal E}\right)
 \ \Longrightarrow\
 \left((\mathcal M^{(a)})_{a=1}^r,
                    (W^e)_{e\in\mathcal E}\right),}
 \tag{RJ37}
\]
where the white noises are mutually independent and
independent of the entire magnetic-limit collection.
No Gaussianity of the magnetic limits is used.
If the magnetic fields converge along all real scales,
the same joint convergence holds along all real scales;
otherwise this is a theorem along their actual convergent
subsequence.

For the moment conclusion, assume the magnetic probes have
their original uniform bounds at every fixed moment order
and their moments converge on the chosen subsequence.
The overlap probes have (RJ19). Products of fixed magnetic
and overlap polynomial probes consequently have a uniform
\(L^{1+\epsilon}\) bound, and also higher fixed bounds as
needed, by Hölder over the finitely many factors.
Replace each polynomial vertex or edge test by a continuous
bounded clipping. Formula (RJ35) applies to these clipped
tests. The error from removing a clipping tends uniformly
to zero as its threshold tends to infinity: apply Hölder
to the other factors and the higher-moment tail bound to
the clipped factor. First take \(R\) to the limit, then
remove the finitely many clippings.
This proves the complete mixed-moment factorization
\[
 \boxed{
 \lim_R E\left[
 \prod_a P_a(\mathcal M_R^{(a)})
 \prod_e Q_e(\mathcal O_R^e)\right]
 =
 \prod_a E P_a(\mathcal M^{(a)})
 \prod_e E Q_e(W^e)}
 \tag{RJ38}
\]
for all fixed polynomials of finitely many Schwartz probes.
The magnetic moment hypotheses are satisfied by any of the
already established variance-normalized magnetic subsequential
families with their original moment envelope; existence of a
unique magnetic full-sequence law is not being inferred.

The new simultaneous statement is separable in the constituent
replicas before the edge factors are inserted. It does not
give uniform independence from an arbitrary nonseparable
\(R\)-dependent function of all complete configurations.
For example, a bounded function of the overlap itself is
such a joint function. Conditioning on all its constituent
configurations leaves that overlap deterministic.
This exact finite-lattice fact is consistent with (RJ37),
which concerns the specified macroscopic fields.

## 8. Scope, dependencies and remaining gates

The main new steps are the replica-colored cycle decomposition,
the matching lower bound by GKS, the independent-clone
argument for conditioning on complete base spin replicas,
and the four-cycle operator argument with edge telescoping.
They do not use a joint FKG property for the entire array of
pair overlaps; no such property is assumed.

The single-pair input is
[replica-overlap-normalization.md](replica-overlap-normalization.md),
blob 6afcfc725a445cc3bbcec32325d850c510d7aded.
RO7--RO10 provide the original Ising Wick and replica moment
bounds; RO4 and RO11 give the scale comparisons; RO5 and
Section 5 give the one-pair white-noise limit with all moments.
Its original FKG proof and the signal-collapse equivalence
remain explicitly inherited from session 1's
[non-gaussian-01.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/non-gaussian-01.md),
DG4--DG8, blob 861e8cf8961381178d3d96739c79d89e6382eeb6,
and
[signal-collapse-13.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/signal-collapse-13.md),
SC3--SC8, blob 04d1d49dda92abdc96167e57f76ca23d3dbd62b1.

The four-point inequality (RJ27) is the usual zero-field
GKS/Lebowitz bound, also obtained from the switching identity
in Aizenman--Duminil-Copin,
[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
equations (3.10)--(3.11), with their correlation inequalities
in Section 3.
Only finite ferromagnetic correlation inequalities and their
fixed-source free exhaustion are used; no dimensional
Gaussian-limit theorem is imported.

Session 1's current
[overlap-moment-21.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-moment-21.md),
blob 01453679e15dff5b07deb3c95305100aff1f10cc,
and its source-concentration result were consulted.
Their upper certificates for responses conditioned on the
complete overlap are different from the conditioning on
complete spin replicas here. They are not substituted for
(RJ3). The simultaneous magnetic/overlap closure in Section 7
instead follows from the new joint cycle theorem.

The research lead proposed the four-cycle Schatten-norm
argument and the replica-graph telescope. This continuation
developed the adjoint/conjugation calculation, its uniform
product-observable estimate, and the clipping passage for
mixed magnetic moments. These are joint proof development,
not independent review.

As a direct inherited-premise corollary, original radial mass
regular variation with index \(3/2\) implies (RJ3) by RO34--RO37.
All the joint and conditional white-noise conclusions then
hold. This does not prove that endpoint index for the original
model. At indices strictly above \(3/2\), the earlier mass-history
comparison gives a positive floor for \(Q_R\), so this particular
white-noise theorem does not apply.

The new joint limit concerns replica composites and their
independence from any actual constituent magnetic scaling limits.
It leaves existence and uniqueness of those magnetic limits to
their original hypotheses. Fixed pure-power magnetic normalization,
a positive bounded-time magnetic response, original non-Gaussian
full-law selection, and the complete conformal-limit proposition
remain open.

## Tenth-batch continuation

[Quantitative replica Wick approximation](replica-quantitative-wick.md)
replaces the asymptotic lower argument by a direct GKS
maximum/hybrid diagram estimate. At the actual covariance,
finite even-moment errors are \(O(Q_R)\) and odd errors are
\(O(\sqrt{Q_R})\), with factorial constants for all Schwartz
profiles. Smooth covariance replacement costs \(O(Q_R^{2/3})\).
Four-cycle bounds give \(O(Q_R^{1/4})\) magnetic factorization
for small bounded characteristic overlap sources and arbitrary
individually \(L^2\)-bounded magnetic tests. The branch
\(Q_R\to0\) and magnetic-limit existence remain unproved.
