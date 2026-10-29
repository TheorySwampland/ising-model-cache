# Complete marked interaction on a massive separator

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`53cf77c3a579a643986171e287003d2462717fa8`. The complete unit ENTRY
was reread. This is an author derivation, not an independent audit
or a solution of the original conformal-limit problem.

## 1. Result and conditional object

Condition on all original open-cell interior spins and integrate
the intervening separator. Its pair graph has the uniform
arbitrary-field mass estimate established in
[balaban-separator-mass.md](balaban-separator-mass.md). This note
uses that estimate to control **complete local output marks**, not
only linear spin responses or total exceptional mass.

For separated hidden-spin supports, a double field interpolation
bounds the four-weight cross-ratio of their raw configurations.
The bound is independent of the probability of an individual
configuration. Positivity then transfers it to arbitrary local
nonnegative likelihoods, including hard rare labels. For an
arbitrary number of separated cores, the total logarithmic
factorization error is at most an exponentially small constant
times their total microscopic support size.

For a family with bounded support and sufficiently small weighted
interdependence, more is possible. After arbitrary local hard
mark constraints, a finite heat-bath comparison gives ratio
locality for another output mark. Ordered conditional mark
probabilities then yield an exact complete many-mark interaction
relative to the exact one-mark marginals. Its exponential-diameter
norm is small, with no alphabet-cardinality or rare-label penalty.

All statements are conditional on the retained interior record.
Averaging that record keeps its true possibly critical law. No
product replacement of that law is made, and overlapping mark
supports are outside the separated-core theorem.

## 2. The paid mass input

Let \(D\) be any finite subgraph of the original separator
\(\Sigma_m\), \(m\ge3\). Its degree is at most
\(\Delta=6\), its bonds satisfy \(0\le J_e\le\beta_c\), and
its real site fields \(h\) are arbitrary. Fixed interior spins
contribute such fields and cause no restriction on their size or
sign. Denote the corresponding hidden law by \(\mu_h\).

The separator-mass estimate gives a common symmetric nonnegative
envelope \(\mathcal G_D(u,v)\), valid for covariances on every
vertex-deleted subgraph and at every real field, with
\[
 \operatorname{Cov}(\sigma_u,\sigma_v)\le\mathcal G_D(u,v),
 \qquad
 \sum_{v:d_D(u,v)\ge r}\mathcal G_D(u,v)
      \le\chi\rho^r,\quad r\ge0,
 \quad
 \chi=105,\quad \rho=2895/2956<1.
 \tag{ML1}
\]
One explicit common envelope is the sum of all simple-path
weights \(\prod_{e\in\gamma}\tanh\beta_c\), with diagonal
one, in the fixed potential graph. The path count in BM12--BM15
of that note supplies the displayed row and tail bound. It
dominates all deleted-graph zero-field correlations; the adopted
arbitrary-field Ding--Song--Sun comparison then gives (ML1).
Ambient lattice distance may replace graph distance in its tail,
giving a weaker valid bound.

No mass certificate is rerun here. In particular the only
correlation inequality applied after pins is the already paid
ordinary-pair-graph statement. A hard output-label posterior is
not assigned that inequality.

For a fixed finite family of observed supports, the conclusions
below pass to the infinite separator kernel. BM16 and its
following conditional-kernel construction give convergence of
finite hidden-volume marginals uniformly over their raw exterior.
Each fixed raw atom retains positive probability by finite energy.
The finite marginal ratios and their mark pushforwards therefore
pass to the limit with the same constants. This is the kernel
selected by conditioning the original state on its complete
interior record, since the hidden specification is unique.

## 3. A raw cross-ratio from two bounded field changes

Take disjoint supports \(A,B\subset D\) with distance at least
two, so no original edge joins them. Fix raw configurations
\(a,a'\) on \(A\) and \(b,b'\) on \(B\). All one-support
energies cancel in the four-weight cross-ratio. If
\(H=D\setminus(A\cup B)\), its logarithm is
\[
 \begin{aligned}
 \mathcal R(a,a';b,b')
 &=\log\frac{\mu_h(a,b)\mu_h(a',b')}
                    {\mu_h(a,b')\mu_h(a',b)}\\
 &=\log Z_H(h^{a,b})+\log Z_H(h^{a',b'})
       -\log Z_H(h^{a,b'})-\log Z_H(h^{a',b}).
 \end{aligned}
 \tag{ML2}
\]
The notation \(\mu_h(a,b)\) means the exact joint marginal mass.
Changing the raw \(A\)-assignment changes a hidden field by
\[
 \delta_Ah_u=\sum_{x\in A:x\sim u}J_{xu}(a_x-a'_x),
 \qquad
 |\delta_Ah_u|\le2\sum_{x\in A:x\sim u}J_{xu},
 \tag{ML3}
\]
and similarly for \(B\). Interpolate these two field changes
independently over \([0,1]^2\). The mixed derivative of
\(\log Z_H\) is
\(\sum_{u,v}\delta_Ah_u\delta_Bh_v
\operatorname{Cov}_{H,h_{s,t}}(\sigma_u,\sigma_v)\).
By (ML1),
\[
 \boxed{
 |\mathcal R(a,a';b,b')|\le K(A,B),
 \qquad
 K(A,B)=4\sum_{\substack{x\in A,u\notin A\\x\sim u}}
             \sum_{\substack{y\in B,v\notin B\\y\sim v}}
       J_{xu}J_{yv}\mathcal G_D(u,v).
 }
 \tag{ML4}
\]
Edges in these sums are oriented out of their support. Since
\(A,B\) have no direct edge, the actual interpolation endpoints
lie in \(H\). Using the full common envelope in (ML4) only
enlarges the deleted-graph bound. The constant is symmetric and
uniform in every other raw spin pin and every background field.

Let \(\partial_EA\) denote the edges leaving \(A\), and set
\(r=d_D(A,B)\ge2\). A vertex can receive at most \(\Delta\)
edges from \(B\), and each endpoint pair in (ML4) has distance
at least \(r-2\). Thus
\[
 K(A,B)\le4\beta_c^2\Delta\chi
    \min\{|\partial_EA|,|\partial_EB|\}\rho^{r-2}
 \le4\beta_c^2\Delta^2\chi
    \min\{|A|,|B|\}\rho^{r-2}.
 \tag{ML5}
\]

The oscillation, as \(a\) varies, of
\(\log[\mu_h(a\mid b)/\mu_h(a\mid b')]\) is at most
\(K(A,B)\). Normalization makes this logarithmic ratio straddle
zero. Consequently
\[
 e^{-K(A,B)}\le
 \frac{\mu_h(a\mid b)}{\mu_h(a\mid b')}
 \le e^{K(A,B)}.
 \tag{ML6}
\]
This is a relative estimate even when \(\mu_h(a\mid b')\) is
very small. Its proof never divides a covariance estimate by
that small probability.

## 4. Positive output weights and simultaneous factorization

Average (ML6) first over \(b'\), then against arbitrary
nonnegative functions \(F(\sigma_A)\) and \(G(\sigma_B)\).
Whenever both one-support expectations are nonzero,
\[
 \boxed{
 e^{-K(A,B)}\mu_h(F)\mu_h(G)
 \le\mu_h(FG)
 \le e^{K(A,B)}\mu_h(F)\mu_h(G).
 }
 \tag{ML7}
\]
The functions can be indicators of arbitrarily rare hard labels,
complete nonlinear source factors, or densities of positive
output kernels. Their supremum norms and the inverse of their
expectations do not enter the error. If a one-support expectation
vanishes, both sides vanish and the measure inequality still
holds without writing a ratio.

Let \(A_1,\ldots,A_M\) be pairwise disjoint with mutual distance
at least two, and abbreviate \(K_{ij}=K(A_i,A_j)\). Successively
apply (ML7) to \(A_i\) and the union of preceding supports.
The corresponding boundary sum is at most
\(\sum_{j<i}K_{ij}\). Therefore
\[
 \boxed{
 \left|\log\frac{\mu_h(\prod_{i=1}^MF_i)}
                       {\prod_{i=1}^M\mu_h(F_i)}\right|
       \le\sum_{i<j}K_{ij}.
 }
 \tag{ML8}
\]
Every preceding product remains an actual local nonnegative
function; no correlation theorem is assigned to its tilted law.

The same argument gives an inequality of complete measures. If
\(\mathsf M_i(\sigma_{A_i},dt_i)\) are local positive finite
kernels, define
\[
 \mathsf W(dt_1\cdots dt_M)=
          \mu_h\left[\bigotimes_i\mathsf M_i(\sigma_{A_i},dt_i)\right],
 \qquad
 \mathsf w_i(dt_i)=\mu_h[\mathsf M_i(\sigma_{A_i},dt_i)].
 \tag{ML9}
\]
Then
\[
 e^{-\sum_{i<j}K_{ij}}\bigotimes_i\mathsf w_i
 \le\mathsf W
 \le e^{\sum_{i<j}K_{ij}}\bigotimes_i\mathsf w_i.
 \tag{ML10}
\]
One proof first obtains the pointwise bound for the complete raw
support configurations by the chain rule, then applies the
product of the positive output kernels. This proves the
measure inequality on the entire output sigma-algebra, not only
on rectangles. Independent auxiliary randomization is permitted
inside each kernel. A shared public auxiliary can first be
conditioned on, provided the resulting kernels are local products.

## 5. A total-support bound with no component-count loss

Suppose every two supports have distance at least \(R\ge2\).
Because the supports are disjoint, the total multiplicity at a
vertex \(v\) of all edges entering it from any \(A_j\),
\(j\ne i\), is at most \(\Delta\). Summing the exact boundary
form of (ML4), rather than separately summing the coarser (ML5),
gives
\[
 \begin{aligned}
 \sum_{j\ne i}K_{ij}
 &\le4\beta_c^2\Delta\chi|\partial_EA_i|\rho^{R-2}\\
 &\le4\beta_c^2\Delta^2\chi|A_i|\rho^{R-2},
 \end{aligned}
 \tag{ML11}
\]
and hence
\[
 \boxed{
 \sum_{i<j}K_{ij}
 \le2\beta_c^2\Delta^2\chi\rho^{R-2}
                              \sum_i|A_i|.
 }
 \tag{ML12}
\]
Arbitrarily large cores are allowed in this total-support estimate.
There is no extra number-of-cores factor.

For cell-core sets \(C_i\), take
\(A_i=\bigcup_{z\in C_i}\Gamma_z\), where \(\Gamma_z\) is the
ordinary adjacent separator face set. Then
\(|A_i|\le6n^2|C_i|\). If those supports are separated by
microscopic distance \(R\), (ML8)--(ML12) give
\[
 \left|\log\frac{\mu_h(\prod_iF_i)}{\prod_i\mu_h(F_i)}\right|
 \le\epsilon_{n,R}\sum_i|C_i|,
 \qquad
 \epsilon_{n,R}=12\beta_c^2\Delta^2\chi n^2\rho^{R-2}.
 \tag{ML13}
\]
For example, coarse \(\ell^\infty\) distance at least \(s\ge2\)
between the core cell sets ensures
\(R\ge(n+1)(s-1)\), by their face bounding boxes. This is an
explicit microscopic separation budget, independent of mark
rarity and valid for the complete output weight.

## 6. Complete raw-core control after hard local marks

The next result requires small interdependence, beyond the
total-support bound for arbitrary large cores. Let
\(X_i=\sigma_{A_i}\), and integrate all other hidden spins.
Multiply its complete raw-core density by arbitrary local
nonnegative weights \(f_i(X_i)\), each nonzero somewhere. A
hard mark restriction is an allowed \(f_i\). The resulting
state space is the product of the local supports of the \(f_i\).

In a conditional law of \(X_i\), every other raw core is fixed.
The factors \(f_j\) then cancel, and the factor \(f_i\) cancels
from its four-weight cross-ratio. Pinning those raw cores only
deletes more vertices from the massive hidden graph. Thus (ML4)
continues to control the conditional projective oscillation.
The total-variation interdependence coefficients obey
\[
 c_{ij}\le C_{ij}:=\tanh(K_{ij}/4),\quad i\ne j,
 \qquad C_{ii}=0.
 \tag{ML14}
\]
Indeed two normalized positive measures with logarithmic
density-ratio oscillation at most \(K\) have TV at most
\(\tanh(K/4)\). To see the constant, bound the density ratio
between \(u\) and \(v\), with \(v/u\le e^K\) and mean one;
its maximal possible TV is
\((v-1)(1-u)/(v-u)\). Maximizing this expression gives
\((e^{K/2}-1)/(e^{K/2}+1)\). Zeros of a common local weight
are simply omitted from both measures' common support.

Put \(\kappa=\sup_i\sum_j C_{ij}\), and suppose \(\kappa<1\).
The finite comparison matrix is
\[
 \mathcal D=(I-C)^{-1}=I+C+C^2+\cdots.
 \tag{ML15}
\]
If two choices of local weights differ only at site \(j\), there
is a coupling of their complete raw-core laws satisfying
\[
 \Pr\{X_i\ne X_i'\}\le\mathcal D_{ij}.
 \tag{ML16}
\]
For a general discrepancy vector \(b\), the bound is
\(\Pr\{X_i\ne X_i'\}\le(\mathcal Db)_i\), where \(b_i\)
bounds the variation of the two conditional kernels at the same
outside raw record.

Here is a finite proof sufficient for the applications. Run
random-scan single-core heat baths for the two finite measures,
coupling each update maximally. A stationary coupling exists on
their finite product state space. At stationarity its disagreement
probabilities satisfy \(d\le Cd+b\). Iterate this inequality;
\(C^rd\to0\) because \(\kappa<1\), giving \(d\le\mathcal Db\).
If only one local weight changes, take \(b_j\le1\) and all other
\(b_i=0\). Disjoint allowed supports at that one site cause no
problem. No pair-model inequality was used on the hard-mark
posterior: only the already proved conditional cross-ratio and
finite coupling were used.

For bounded raw-core observables \(U_i,U_j\), changing the local
weight at \(j\) by \(e^{tU_j}\) changes its conditional kernel
by at most \(|t|\operatorname{osc}(U_j)/4\). Differentiating the
comparison consequence gives the connected response bound
\[
 |\operatorname{Cov}(U_i,U_j)|
 \le\tfrac14\operatorname{osc}(U_i)
                \operatorname{osc}(U_j)\mathcal D_{ij}.
 \tag{ML17}
\]
It is uniform in all other local real source weights and hard
local labels. The diagonal bound is also valid. This is a
connected-response theorem for the full raw-core law.

## 7. Ratio locality of an output mark after other hard marks

Total variation alone would lose a rare-label denominator. The
following relative estimate avoids that loss. Set
\[
 s_i=\sum_{k\ne i}K_{ik},\qquad s_0=\sup_i s_i,
 \qquad E_{ik}=1-e^{-K_{ik}}\ (k\ne i),\quad E_{ii}=0,
 \qquad
 L_{ij}=e^{s_0}(E\mathcal D)_{ij}.
 \tag{ML18}
\]
Fix any nonnegative target likelihood \(F_i(X_i)\) that is
nonzero on the current allowed local support.
All local weights at other cores may already impose arbitrary
hard marks. The conditional raw-core kernel at \(i\), with its
fixed local weight, is denoted \(p_i(dx_i\mid x_{-i})\). Define
\[
 g_i(x_{-i})=\int F_i(x_i)p_i(dx_i\mid x_{-i}).
 \tag{ML19}
\]
By (ML4)--(ML6), changing only \(x_k\) changes
\(\log g_i\) by at most \(K_{ik}\). Therefore
\[
 0<m_i:=\inf g_i\le g_i\le m_ie^{s_i},
 \qquad
 \operatorname{osc}_k g_i\le m_ie^{s_i}(1-e^{-K_{ik}}).
 \tag{ML20}
\]
The infimum is over a finite raw-core product support. It can be
very small; its value is never estimated.

Change only the local mark weight at \(j\ne i\), possibly to
or from no observation. Use the coupling (ML16). The difference
of the two expectations of \(g_i\) is at most
\(m_ie^{s_i}\sum_k E_{ik}\mathcal D_{kj}\), by coordinate
telescoping. Each expectation is at least \(m_i\). Since the
conditional kernel at \(i\) is unchanged, each expectation also
equals the corresponding expectation of \(F_i\). It follows that
\[
 \boxed{
 |\log\mu_f(F_i)-\log\mu_{f'}(F_i)|\le L_{ij}.
 }
 \tag{ML21}
\]
The factor \(m_i\) has canceled. The estimate is uniform in the
rarity, alphabet, and nonlinear form of the target mark and all
other local constraints. The direct marked influence coefficient
is not silently set equal to the raw coefficient \(C_{ij}\):
the resolvent in (ML18) retains transmission through other cores.

For completeness, the simpler additive marked comparison gives
TV influence at most \(\mathcal D_{ij}\). Its off-diagonal row
sum is at most \(\kappa/(1-\kappa)\); thus \(\kappa<1/2\)
also gives an ordinary contraction bound directly for finite
output-mark conditional laws. The stronger relative estimate
(ML21) is what permits complete log weights below.

## 8. An exact many-mark action with a small diameter norm

Place core anchors \(z_i\) at distinct sites of \(\mathbb Z^3\)
and use the metric \(d(i,j)=\|z_i-z_j\|_\infty\). More generally
one may use a metric with a fixed polynomial ball-count bound.
For \(a>0\), assume
\[
 s_a:=\sup_i\sum_{j\ne i}e^{a d(i,j)}K_{ij}<\infty,
 \qquad
 \kappa_a:=\sup_i\sum_{j\ne i}e^{a d(i,j)}C_{ij}<1.
 \tag{ML22}
\]
The triangle inequality makes these weighted row norms
submultiplicative. Since \(C_{ij}\le K_{ij}/4\),
\(s_a<4\) is sufficient for the second condition. Equations
(ML15) and (ML18) yield
\[
 \ell_a:=\sup_i\sum_j e^{a d(i,j)}L_{ij}
       \le\frac{e^{s_0}s_a}{1-\kappa_a}.
 \tag{ML23}
\]

Take local output channels \(M_i(dt_i\mid X_i)\), conditionally
independent given the raw cores. They can be deterministic hard
labels. Let \(P\) be their true joint law, and \(\pi_i\) its
exact one-mark marginal. A finite positive kernel can also be
handled by absorbing its nonzero total mass into the local
weight \(f_i\) and then normalizing the channel. All preceding
bounds survive that operation.

Choose any ordering of the finite core family. For integer
\(r\ge0\), let \(H_i(r)=\{j<i:d(i,j)\le r\}\), and let
\(q_{i,r}\) be the density of the conditional law of \(T_i\)
given \(T_{H_i(r)}\), relative to \(\pi_i\). There are no
previous anchors at distance zero, so \(q_{i,0}=1\). Define
\[
 \Psi_{i,r}(t_i,t_{H_i(r)})
      =\log q_{i,r}(t_i\mid t_{H_i(r)})
        -\log q_{i,r-1}(t_i\mid t_{H_i(r-1)}),
 \qquad r\ge1.
 \tag{ML24}
\]
Adding one newly conditioned mark is exactly a change of one
local nonnegative likelihood. Applying (ML21) successively to
the marks in that shell gives
\[
 \|\Psi_{i,r}\|_\infty
       \le\sum_{j<i:d(i,j)=r}L_{ij}
       \le\ell_a e^{-ar}.
 \tag{ML25}
\]
The bounds are uniform over every supported output record. For
general standard Borel output kernels the same statement holds
for densities and their essential suprema relative to the
one-mark reference measures; finite hidden alphabets ensure
those component densities exist. A mark of zero one-mark mass
is omitted. Separated raw supports give product support for all
nonzero local marks, so no incompatible cross-core hard fiber
is introduced by this step.

The probability chain rule and the radius telescope give the
**exact complete action**
\[
 \boxed{
 \frac{dP}{d\bigotimes_i\pi_i}(t)
      =\exp\left\{\sum_i\sum_{r\ge1}\Psi_{i,r}(t)\right\}.
 }
 \tag{ML26}
\]
For finite families each telescope terminates. Every generated
many-mark term is represented; a pair truncation or finite source
Taylor expansion has not been used.

The permitted support of \(\Psi_{i,r}\) is
\(\{i\}\cup H_i(r)\), of diameter at most \(2r\). For a fixed
anchor \(z_k\), at most \((2r+1)^3\) such anchors \(i\) can
have \(k\) in this support. Thus, for \(0<b<a/2\),
\[
 \boxed{
 \sup_k\sum_{i,r:k\in\{i\}\cup H_i(r)}
  e^{b\operatorname{diam}(\{i\}\cup H_i(r))}
                 \|\Psi_{i,r}\|_\infty
 \le\ell_a\sum_{r\ge1}(2r+1)^3e^{-(a-2b)r}.
 }
 \tag{ML27}
\]
In particular this complete interaction norm tends to zero when
\(s_a\to0\) with a fixed \(a\). The exact one-mark marginals
may remain highly concentrated or have very large alphabets;
they form the strong one-core reference and are not approximated.
The norm is an exponential-diameter norm. It is not an absolute
Walsh coefficient norm, an exponential-support-volume norm, or
a claim of an analytic complex-fugacity cluster expansion.

## 9. Explicit scale and support dependence

Here is one sufficient geometric condition for (ML22). Suppose
each cell-core set \(C_i\) lies within coarse \(\ell^\infty\)
distance \(L\) of its anchor \(z_i\), with \(|C_i|\le B\),
and use its face support \(A_i=\bigcup_{z\in C_i}\Gamma_z\).
Write \(m=n+1\), and suppose the microscopic supports have
mutual separation at least \(R\ge2\). For endpoints \(u,v\)
of outgoing edges from \(A_i,A_j\),
\[
 d(i,j)\le2(L+1)+2/m+d_D(u,v)/m.
 \tag{ML28}
\]
Summing the exact common-envelope boundary kernel as in (ML11),
now with the exponential weight, gives, when
\(\rho e^{a/m}<1\),
\[
 \boxed{
 s_a\le24\beta_c^2\Delta^2\chi n^2 B\,
 e^{2a(L+1)+2a/m}
 \frac{(\rho e^{a/m})^{R-2}}{1-\rho e^{a/m}}.
 }
 \tag{ML29}
\]
To obtain the last fraction, bound the envelope in each distance
shell by \(\chi\rho^r\) and sum from \(r=R-2\). Endpoint
multiplicity over all other disjoint cores is again at most
\(\Delta\); no number-of-cores factor is inserted.

For a family of individual coarse cells whose anchors have
mutual coarse distance at least two, take \(B=1\), \(L=0\),
and \(R=m\). At any fixed \(a>0\), for sufficiently large
\(n\), (ML29) is \(O_a(n^2\rho^n)\). Therefore the full
conditional marked action (ML26) has a small exponential-
diameter norm, uniformly in the number of cells, retained
interior record, all real hidden fields, and every local output
alphabet or rare label.

For larger cores the displayed \(B,L,R\) dependence must be
kept. Arbitrarily large or interlaced cores need not have a
small row norm even though the total-support factorization
estimate (ML12)--(ML13) still holds. Disjointness and a positive
separation are also essential: neighboring response marks can
share separator spins, producing the hard compatibility that
the earlier local-fiber note records. Such a family must be
merged into a larger strong core or treated with its overlaps
explicitly.

## 10. Averaging the true retained-interior law

Let \(\tau\) denote all original open-cell interior spins, with
their true zero-source marginal \(\nu_U\). The conditional
separator law \(\mu_\tau\) has exactly the real-field form used
above. For fixed local likelihoods, (ML8) and any deterministic
bound \(S\ge\sum_{i<j}K_{ij}\) give
\[
 e^{-S}\int\prod_i\mu_\tau(F_i)\,\nu_U(d\tau)
 \le E_\mu\prod_iF_i
 \le e^S\int\prod_i\mu_\tau(F_i)\,\nu_U(d\tau).
 \tag{ML30}
\]
This is the usable interface to actual-law exceptional activities.
The right-hand integrand is a product of conditional activities,
but the integral is against their common actual retained law.
It is not the product of their separately averaged masses.

For instance, take each \(F_i\) to be the event that a fixed
cell core \(C_i\) is bad in the zero-source response record.
It depends only on \(A_i=\Gamma_{C_i}\). With the actual BE
joint bound and (ML13),
\[
 \int\prod_i\mu_\tau(F_i)\,\nu_U(d\tau)
 \le\bigl(qe^{\epsilon_{n,R}}\bigr)^{\sum_i|C_i|},
 \tag{ML31}
\]
where \(q\) is the common BE exceptional factor. An allowed
original real-field source gives its stated \(A_X\) factor and
uses the corresponding true sourced retained-interior law and
conditional separator kernels. The bad-event definition remains
fixed at zero source. A general nonlinear source that changes
the hidden model away from a pair graph is not covered merely
by possessing a finite \(A_X\).

The companion core-localization construction can replace each
conditional activity by one depending only on a finite interior
buffer, with its own relative error added to (ML13). The present
note does not replace \(\nu_U\) by a local product law. Its
critical strong interaction remains the object to propagate
at the next scale.

## Source and derivation record

* [balaban-separator-mass.md](balaban-separator-mass.md), BM3 and
  BM12--BM16: the uniformly massive original separator graph,
  all-real-field covariance control, and its common path envelope.
  Its critical-coupling certificate and Ding--Song--Sun input are
  adopted with their recorded provenance, not independently
  rechecked.
* [balaban-interface-locality.md](balaban-interface-locality.md),
  BIL2--BIL4: the exact conditional pair model after retaining all
  original interior spins, and the distinction between complete
  many-spin action and a diameter-weighted potential norm.
* [balaban-exceptional-response.md](balaban-exceptional-response.md),
  BE13a--BE18: the fixed-zero-source local exceptional labels and
  their actual-law joint bound used only in (ML31).

The double-field cross-ratio, complete marked factorization,
simultaneous support bound, finite hard-mark comparison, relative
marked locality, and complete small many-mark action are derived
above. The result does not assert a mass theorem for a hard
posterior, an unconditional product marked law, or a constructive
critical fixed point.
