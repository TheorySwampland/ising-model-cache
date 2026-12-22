# The fifth FK-color sector is negligible in the enhanced stress vector

Date: 2026-10-28 (America/Los_Angeles). Ninth exploration batch,
starting from `main@cda7b232ea2e2dd6aaf430f2127e4e5f292209d8`.
The complete unit entry and repository guide were read. These are
exploratory author derivations, without independent certification or
a literature-priority claim.

**Tenth-batch continuation.** [FK colors in the retained source](fk-color-retained-source.md)
pays the nonlinear mean-source transfer at the enhanced scale, using
distinct-cluster covariance bounds and the actual vector's exact contact
identity. Its retained projections can remain nonlocal. The fifth-color
removal below now applies in the same retained magnetic-source gate;
joint local-even sources have a separate pressure-corrected transfer,
without a claimed fifth-color deletion. [Signed color charges](stress-vector-color-charge.md)
exhibits the precise obstruction to automatic per-bond gradient cancellation.

## 1. The additional reduction and its scope

The fixed cubic/quintic vector $\mathcal A_j$ in
[the Boolean chain-defect reduction][vector] has FK-color degrees
one, three, and five. Its fifth-color component has a paid
derivative-enhanced magnetic-source insertion:

\[
\boxed{
\sup_{z\in K}\left|
\mathbb E_0\!\left[
R b_R\sum_{x\in I}g(x/R)\mathcal A_j^{[5]}(x)
                  e^{X_R(z)}\right]\right|
\le C_K\frac{\chi(R)^2}{R^5}=O(R^{-1}).}
\tag{VC1}
\]

Every fixed magnetic-source derivative is included, with arbitrary
fixed signed Schwartz tests and compact complex source sets. The
normalization may be any one satisfying the original same-mesh M0
premise; it need not equal the actual variance normalization. The
proof uses the full budget $b_R^2R^3\chi(R)\le C_M$.

The third-color component has the weaker bound
$C_K\chi(R)/R^2$. This is bounded under the infrared estimate and
vanishes under a prospective target-power M0 premise with
$\Delta_\sigma>1/2$. That additional premise is not established here.
Unconditionally, the enhanced vector response is reduced to its
first and third color sectors.

The color components are observables on the original joint
spin/FK space. Their conditional projections onto the **entire spin
configuration** give equivalent spin observables for every spin
source, but need not be local. No quasilocal matching theorem is
applied to those projected records. The quantitative estimate is
for original linear magnetic sources; joint thermal sources or a
nonlinear retained-mean source would require a separate argument.

## 2. Original FK colors and a fixed observable

Let $\mu$ be the original critical nearest-neighbor Ising free state,
and let $\mathbb P_0$ be its Edwards--Sokal law with physical bond
parameter $p=1-e^{-2\beta_c}$. Conditional on the physical FK bonds
$\omega$, cluster signs $\varepsilon_C$ are independent fair signs.
Write $\mathbb E_0$ for the joint expectation. Begin in a finite free
graph; the infinite-volume limit is taken below.

If a bounded odd spin record $F$ has fixed support $S$, its exact
color expansion is

\[
F=\sum_{q\ \mathrm{odd}}F^{[q]},\qquad
F^{[q]}=\sum_{\substack{B\subset\mathcal C_S(\omega)\\|B|=q}}
a_B(\omega)\prod_{C\in B}\varepsilon_C,
\qquad |a_B(\omega)|\le\|F\|_\infty.
\tag{VC2}
\]

Here $\mathcal C_S$ is the set of physical clusters meeting $S$,
and $a_B$ is the fair-color Walsh coefficient of the same fixed
spin function. The partition of $S$ can depend on bonds far from
$S$. In particular $F^{[q]}$ is not asserted to be a local spin
function. It is a fixed observable; its coefficients are not
recomputed after inserting a source.

For a spin monomial on $k$ distinct sites, the color degree is the
number of clusters visited an odd number of times, hence at most
$k$. This proves that the polynomial $\mathcal A_j$ has only
degrees one, three, and five. Fair-color orthogonality also gives

\[
\mathbb E_0[F^{[q]}\Phi_R(f_1)\cdots\Phi_R(f_p)]=0,
\qquad p<q.
\tag{VC3}
\]

Repeated spatial or source labels are allowed. Thus the fifth
sector is exactly absent from magnetic moments through order four,
and the third sector is absent through order two. VC1 controls the
remaining entire source response as well.

## 3. Complete-cluster deletion with the field retained

The new cross-unit input is the complete-cluster deletion identity
and inequality in session 7's
[sign-score response][ss], SS1--SS7, read at the starting commit
(blob `e0ac25c58b09a36874951ce3c3f744cc725fd3e2`). Its hard-spin
specialization is stated and proved here to keep the source law
explicit. The signed/complex coefficient comparison follows the
same mechanism as SS21 and SS27--SS28.

For a nonnegative site field $h$, set
$H_C=\sum_{y\in C}h_y$. The physical-bond marginal is the original
FK edge weight multiplied by the complete factors
$\prod_C2\cosh H_C$. Given the bonds, the cluster colors remain
independent, with mean $\tanh H_C$. Equivalently, a physical cluster
connects to a plus ghost with probability $\tanh H_C$, independently
of the other physical clusters conditional on $\omega$.

Reveal an entire physical cluster containing a marked vertex.
Every physical edge crossing from that cluster to its complement
is closed. In the hard-spin model those edge factors are constants
once the cluster is fixed. Its factor $2\cosh H_C$ and ghost status
also depend only on the revealed cluster. The outside law is
exactly the same magnetic FK law on the induced complementary
graph with free boundary and with the original field there. It is
stochastically dominated by the law on the original graph.

Inductively reveal the clusters of marked vertices $y_1,\ldots,y_q$.
If a later mark lies in a previously revealed cluster, the distinct
cluster event fails. Otherwise apply the induction hypothesis on
the complement, then use domain monotonicity for each remaining
one-point ghost probability. This yields

\[
\boxed{
\mathbb E_h\!\left[
\mathbf1_{\{C(y_1),\ldots,C(y_q)\ {\rm distinct}\}}
\prod_{i=1}^q\tanh H_{C(y_i)}\right]
\le\prod_{i=1}^q m_h(y_i),}
\qquad m_h(y)=\mu_h\sigma_y.
\tag{VC4}
\]

The distinctness event itself is not increasing; monotonicity is
used only for the one-point events after the deletion induction.
No positively biased color has been replaced by a fair color.

Original hard-spin GHS gives the pointwise comparison

\[
0\le m_h(y)\le\sum_vG(y-v)h_v,
\qquad G(v)=\mu(\sigma_0\sigma_v),\qquad h\ge0.
\tag{VC5}
\]

Indeed the magnetic Hessian decreases along a nonnegative field
ray, and its zero-field value is $G$. This is the original
ferromagnetic spin law, not a signed or nonlinear-observable tilt.

## 4. Signed and complex sources have a positive color envelope

Let

\[
X_R(z)=b_R\sum_y\left(\sum_{\ell=1}^n z_\ell f_\ell(y/R)\right)
                   \sigma_y,
\qquad |z|_1\le T,
\qquad h_y=|b_R|T\sum_\ell|f_\ell(y/R)|.
\tag{VC6}
\]

The tests are fixed real Schwartz functions. For each cluster put
$t_C=b_R\sum_{y\in C,\ell}z_\ell f_\ell(y/R)$, so
$|t_C|\le H_C$. Conditional fair-color expectation is exact:

\[
\mathbb E_0[e^{X_R}F^{[q]}\mid\omega]
=\sum_{|B|=q}a_B(\omega)
       \prod_{C\in B}\sinh t_C
       \prod_{C\notin B}\cosh t_C.
\tag{VC7}
\]

The Taylor series imply
$|\sinh t_C|\le\sinh H_C$ and
$|\cosh t_C|\le\cosh H_C$ for every complex $t_C$.
Take absolute values of the fixed coefficients in VC7. Dividing
by the positive product of coshes identifies the actual magnetic
physical-bond law at field $h$. Choose one deterministic
representative in $S$ for each selected cluster; dropping the
representative restriction only enlarges the positive sum. VC4--VC5
then give

\[
\boxed{
|\mathbb E_0[e^{X_R(z)}F^{[q]}]|
\le Z(h)\|F\|_\infty
\sum_{\substack{A\subset S\\|A|=q}}
           \prod_{y\in A}(Gh)(y),
\qquad Z(h)=\mu e^{\sum_yh_y\sigma_y}.}
\tag{VC8}
\]

This proves the complex-source estimate directly. It does not
differentiate a signed inequality. Fixed source derivatives follow
after bounding VC8 on a slightly larger compact complex set and
applying Cauchy's formula.

For a polynomial given as a finite sum of spin monomials, one may
apply VC8 to each monomial separately and sum its absolute
coefficients. That gives a smaller constant than treating the
whole support as a single arbitrary record.

## 5. M0 pays the enhanced sum

Write

\[
\chi(R)=\sum_{|x|_\infty\le R}G(x),\qquad
\rho_R=\frac{\chi(R)}{R^2}.
\tag{VC9}
\]

The original positive-bump comparison and M0 give
$b_R^2R^3\chi(R)\le C_M$. The adopted infrared bound gives
$\chi(R)\le CR^2$. The original signed magnetic exponential
envelope pays $Z(h)\le C_{K,M}$ for VC6.

We also need the uniform convolution estimate

\[
\sup_y(Gh)(y)\le C_K|b_R|\chi(R).
\tag{VC10}
\]

This follows from the already recorded Schwartz sliding bound in
[scalar improvement annuli][annuli], B5.6--B5.7. There is an
elementary covariance version that does not require a radial
monotonicity assumption: the normalized self-convolution of the
indicator of a radius-$R$ cube is a nonnegative positive-definite
tent, at least a fixed constant on the radius-$R$ cube and supported
in the radius-$2R$ cube. Convolving it with the positive-definite
covariance $G$ gives another positive-definite function, whose
maximum is at zero. Thus the mass of $G$ in any translated
radius-$R$ cube is at most $C\chi(2R)$. Fixed-ratio susceptibility
comparison, by the block-variance tiling argument of CQ33, replaces
$\chi(2R)$ by $C\chi(R)$. Summing fixed physical cubes against a
Schwartz envelope proves VC10.

For a deterministic mask $|\eta_{R,x}|\le1$ and a fixed Schwartz
weight $g$, combine VC8--VC10 with
$\sum_x|g(x/R)|\le C_gR^3$. Every fixed local odd record satisfies

\[
\begin{split}
&\sup_{z\in K}\left|
\mathbb E_0\!\left[
R b_R\sum_x\eta_{R,x}g(x/R)F_x^{[q]}e^{X_R(z)}\right]\right|\\
&\qquad\le C_{F,g,K,M}R^4|b_R|^{q+1}\chi(R)^q\\
&\qquad\le C_{F,g,K,M}
 R^{(5-3q)/2}\chi(R)^{(q-1)/2}
\le C_{F,g,K,M}R^{(3-q)/2}.
\end{split}
\tag{VC11}
\]

The middle line retains the actual susceptibility. In particular,

\[
q=5:\quad C\frac{\chi(R)^2}{R^5}
                  =C\frac{\rho_R^2}{R},
\qquad
q=3:\quad C\frac{\chi(R)}{R^2}=C\rho_R.
\tag{VC12}
\]

These inequalities and all fixed source derivatives hold for the
parity mask in VC1. If $g$ depends polynomially on the source
parameters, work on an enlarged compact set; the same proof applies.
The conformal cutoff family is uniform when $g=v_jH_z$, by its
source-weighted Schwartz bounds.

For a general fixed odd record, only finitely many color degrees
occur, so summing VC11 proves an $O(R^{-1})$ bound for its entire
color sector of degree at least five. The estimate uses one
enhanced insertion; exponentiating that insertion is not asserted.

At every fixed mesh, the profiles are absolutely summable. Finite
profile truncation therefore converges uniformly in the spin
configuration for the source exponent. On finite free graphs the
proof is exact. Under increasing free-volume FK coupling, the
partition of each fixed finite marked set converges to its actual
infinite-volume partition: any connection in the limit has a finite
path, and only finitely many marked pairs are involved. This pays
the bounded local color observables and their source moments. The
uniform envelopes above then pass the displayed estimates to the
prescribed infinite-volume critical state and to Schwartz sums.

## 6. The fifth-color part of the actual polynomial vector

Use $\mathcal A_j=V_{j,3}-\kappa_{\beta_c}V_{j,5}$ from VD18.
For a quintic monomial $\sigma_Q$ on five distinct sites, color
degree five occurs precisely when those sites occupy five distinct
physical clusters. Therefore

\[
\begin{split}
\mathcal A_j^{[5]}(u)
=-\frac{\kappa_{\beta_c}}2
\sum_{\substack{A\subset N\\|A|=5}}\sum_{v\in A}
\Big[&\mathbf1_{\mathrm{dist}(Q_{u,A,v}^{+})}
                        \sigma_{Q_{u,A,v}^{+}}\\
&-\mathbf1_{\mathrm{dist}(Q_{u,A,v}^{-})}
                        \sigma_{Q_{u,A,v}^{-}}\Big],
\end{split}
\tag{VC13}
\]

where

\[
Q_{u,A,v}^{\pm}
=\{u+v\pm e_j\}\cup\{u+w:w\in A\setminus\{v\}\},
\]

and $\mathrm{dist}(Q)$ means distinct physical FK clusters for the
five sites of $Q$. The moved spin has the opposite lattice parity
from the other four, so all five sites are distinct. The sum has
60 signed monomials before cancellations and absolute coefficient
sum $30\kappa_{\beta_c}\le30$. Apply VC8 to each quintic monomial,
then VC12, to obtain VC1 with an explicit finite combinatorial
budget. The cubic part has no fifth-color component.

Consequently the polynomial vector insertion in VD26 may be
replaced by

\[
R b_R\sum_{u\in I,j}v_j(u/R)H_z(u/R)
             (\mathcal A_j^{[1]}(u)+\mathcal A_j^{[3]}(u))
\tag{VC14}
\]

in the original magnetic experiment, with error $O(R^{-1})$ and
every fixed source derivative. This is additional to the
$O(a^{1/3})$ finite-contact error in VD12; it does not improve that
separate error.

Under the explicit prospective normalization
$b_R=cR^{\Delta_\sigma-3}$, the same M0 inequality gives
$\rho_R\le C R^{1-2\Delta_\sigma}$. Hence for
$\Delta_\sigma>1/2$, VC12 also removes the third color. More
generally the condition $\rho_R\to0$ suffices. Neither condition
is proved here for the actual critical normalization. Under the
unconditional budgets the third color is only bounded, although its
linear and quadratic magnetic moments vanish exactly by VC3.

## 7. Spin projection and the remaining obstacle

If a spin-only observable is desired, define

\[
F^{\sharp[q]}(\sigma)
=\mathbb E_0[F^{[q]}(\omega,\sigma)\mid\sigma].
\tag{VC15}
\]

Conditioning here is on the entire spin configuration. The
conditional physical-bond law has independent open bonds with
probability $p$ on equal-spin edges and closed bonds on unequal-spin
edges. Tilting by any spin-measurable source does not change that
conditional bond law. Thus, exactly,

\[
\mu[e^X F^{\sharp[q]}]=\mathbb E_0[e^X F^{[q]}].
\tag{VC16}
\]

For every source considered above, VC15 gives the same response
functional and the same bounds. The projected observable is bounded
and translation covariant but can be nonlocal; the finite-spin
support of the original record does not imply locality of its
cluster-partition projection. Conditioning only on the spins in
$S$ would not justify VC16 for general exterior sources.

The first and third colors therefore define a precise remaining
source-response space. No bounded-support contact representation,
oscillation norm, or quantitative descendant theorem is assigned to
their spin projections. The pure-divergence obstruction in VD25
concerns the original finite polynomial and is not automatically
an obstruction for these nonlocal projections. The new result pays
the fifth and all higher colors in the enhanced magnetic response;
it leaves the remaining low-color signed stress response and the
full conformal-limit problem open.

## Sources

- [Session 7 sign-score response][ss], SS1--SS7, SS15--SS21,
  SS27--SS32, read at the stated commit: complete-cluster deletion
  with the magnetic factors retained, and the positive-color
  comparison for complex sources. That note treats the actual
  quartic law and a different bulk normalization; this note uses
  its hard-spin mechanism with one extra magnetic derivative factor.
- [Scalar improvement annuli][annuli], B5.6--B5.7: the already
  established original Schwartz convolution envelope.
- [Combined contact quotient][quotient], CQ32--CQ33: fixed-bump and
  fixed-ratio susceptibility comparisons.
- [Boolean chain-defect reduction][vector], VD13--VD22 and VD26:
  the actual radius-two cubic/quintic vector and enhanced insertion.

[ss]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/sign-score-response.md
[annuli]: scalar-improvement-annuli.md
[quotient]: combined-contact-quotient.md
[vector]: stress-vector-chain-defect.md
